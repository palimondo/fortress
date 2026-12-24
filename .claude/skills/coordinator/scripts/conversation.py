#!/usr/bin/env python3
"""conversation.py: the curator's words and the coordinator's, filtered out of a transcript. Stage 1 of the workbench.

  conversation.py OUT FILE...       one session into the folder OUT, from all its files in order: the copies that the
                                    backup kept aside (GUID.until-TIME.jsonl.parts/), then the pieces of the present one

It joins the files, takes each record once, keeps the subset below and splits it at each compaction and /clear. It judges
nothing and looks nothing up, so the same raw files give the same bytes. The files are a cache of its answer: delete them,
and it makes them again. Whoever needs more goes by the uuid to the raw transcript.

A part is the file GUID.PART.jsonl. PART says how it opened, and by which record: start, comp-6359723c-6400 (a compaction)
or clear-c9df225a-c3e8 (a /clear), with the first twelve digits of that record's uuid. That record is the first line. Its
time and that of the last line are the file's two dates.

WHAT A LINE KEEPS, under the transcript's own names: type, uuid, timestamp, and
  user        message.content, whole, of a message of the curator's
              the comments on a page, theirs and the coordinator's, each where it was read first: the tool_result with the
              words, and toolUseResult.threads with their ids and times
              of a call that failed, the tool_result with is_error, parentUuid (the call's line) and toolDenialKind
  attachment  queued_command: a message of the curator's that came while a turn ran: its prompt, and when it was sent
  assistant   the text blocks, whole; the tool_use blocks with name and the inputs that say what a call was for or what it
              touched (KEPT); on the last record of an answer its model, effort and the four numbers of usage
  system      compact_boundary: logicalParentUuid, and trigger and preTokens of compactMetadata
One field is ours, workbench, and says what stands in no other: sent, on a message that waited for a turn's end: when it was
sent, and its characters, for each of the messages that then came joined in one record; and after, on the opening of a part
whose link to the part before the transcript lacks: the uuid of the last record before it. A /clear names none, and a few
compactions name in logicalParentUuid a record that stands nowhere.
"""
import datetime
import json
import os
import re
import sys

KEPT = '''description file_path path pattern glob offset limit subagent_type model skill url to summary query action name
scriptPath'''.split()
COMMENT = re.compile(r'^  \[(.+?) — (\d{4}-\d\d-\d\dT\d\d:\d\d)[^\]\n]*\]\n((?:      [0-9a-f]{8}\| ?.*\n?)*)', re.M)
CLEAR = '<command-name>/clear</command-name>'


def text_of(content):
    if isinstance(content, str):
        return content
    return '\n'.join(b.get('text', '') if b.get('type') == 'text' else '[%s]' % b.get('type') for b in content or [] if isinstance(b, dict))


def seconds(ts):
    return datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp()


def iso(moment):
    return datetime.datetime.fromtimestamp(moment, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:23] + 'Z'


def some(d, *names):
    return {x: d[x] for x in names if d.get(x) not in (None, '', [], {})} if isinstance(d, dict) else {}


def origin(d):
    return (d.get('origin') or {}).get('kind')


def is_headless(r):
    """Whether a record is the prompt of a headless session that wrote into this transcript."""
    return r['type'] == 'user' and r.get('promptSource') == 'sdk' and not (r.get('origin') or r.get('isMeta'))


def read(lines):
    """The records of these lines; one that is parsed already goes through."""
    for line in lines:
        try:
            yield line if isinstance(line, dict) else json.loads(line)
        except ValueError:
            if line.strip():
                print('conversation.py: a line that is no JSON: %r' % line[:80], file=sys.stderr)


def pictures_out(content):
    return [b if b.get('type') != 'image' else dict(type='image') for b in content] if isinstance(content, list) else content


def comments(text, threads):
    """The comments in one read of a page: (its data, its thread's part of the text, its own part). The text that the model
    saw holds the words and the minute, the harness's own data beside it the comment's id and its second."""
    known = {t.get('id'): list(t.get('comments') or []) for t in threads}
    for part in re.split(r'^(?=Thread [0-9a-f-]{36})', text, flags=re.M)[1:]:
        for m in COMMENT.finditer(part):
            own, there = m.group(1).startswith('Claude'), known.get(part[7:43]) or []
            c = next((c for c in there if c['created_at'][:16] == m.group(2) and (c.get('role') == 'assistant') == own), None)
            if c:
                there.remove(c)
                yield c, part, m


class Filter:
    """What the lines of one session leave behind. seen: the uuids and the comments' ids that were read before."""

    def __init__(self, seen=None):
        self.seen, self.foreign, self.waiting, self.answer, self.last = set() if seen is None else seen, set(), [], (None, None), [None, None]

    def stands(self, uuid):
        """Whether a record was read before; grow.py, which reads only the end, looks further."""
        return uuid in self.seen

    shown = stands      # the same of a comment

    def once(self, lines):
        """The records that count: none twice, none of a worker's, none of a headless session that wrote in here."""
        for r in read(lines):
            key = r.get('uuid') or (r.get('timestamp'), r.get('operation'), text_of(r.get('content'))[:200])
            if not r.get('timestamp') or r.get('isSidechain') or key in self.seen:
                continue
            self.seen.add(key)
            if r.get('parentUuid') in self.foreign or is_headless(r):
                self.foreign.add(key)
            else:
                yield r
                self.last = [self.last[1], r['uuid']] if r.get('uuid') else self.last

    def parts(self, lines):
        """The parts of the session, each as its name and its lines."""
        name, out = 'start', []
        for r in self.once(lines):
            clear = r['type'] == 'user' and not r.get('isMeta') and CLEAR in text_of(r['message'].get('content'))[:200]
            if clear or r.get('subtype') == 'compact_boundary':
                if out:
                    yield name, out
                name, out = '%s-%s' % ('clear' if clear else 'comp', r['uuid'][:13]), []
            kept = getattr(self, r['type'].split('-')[0], lambda r, out: None)(r, out)
            if kept or clear:
                out.append(dict(some(r, 'type', 'subtype', 'uuid', 'timestamp'), **(kept or dict(message=some(r['message'], 'content')))))
                before = self.last[0] if self.last[1] == r.get('parentUuid') else self.last[1]        # not the /clear's own caveat
                if before and (clear or r.get('subtype') == 'compact_boundary' and not self.stands(r.get('logicalParentUuid'))):
                    out[-1]['workbench'] = dict(after=before)
        if out:
            yield name, out

    def system(self, r, out):
        if r.get('subtype') == 'compact_boundary':
            return dict(some(r, 'logicalParentUuid'), compactMetadata=some(r.get('compactMetadata'), 'trigger', 'preTokens'))

    def queue(self, r, out):
        text = text_of(r.get('content')).strip()
        if r.get('operation') == 'enqueue' and text and not text.startswith('<'):
            self.waiting = self.waiting[-50:] + [(r['timestamp'], text)]

    def attachment(self, r, out):
        a = r['attachment']
        if a.get('type') == 'queued_command' and origin(a) == 'human':
            self.waiting = [w for w in self.waiting if w[1] != text_of(a.get('prompt')).strip()]
            return dict(attachment=some(dict(a, prompt=pictures_out(a.get('prompt'))), 'type', 'prompt', 'timestamp'))

    def user(self, r, out):
        content = r['message'].get('content')
        if origin(r) == 'human':
            sent = self.sent(text_of(content).strip(), r)
            return dict(message=dict(content=pictures_out(content)), **(dict(workbench=dict(sent=sent)) if sent else {}))
        for b in content if isinstance(content, list) else ():
            if b.get('type') == 'tool_result' and b.get('is_error'):
                return dict(some(r, 'parentUuid', 'toolDenialKind'), message=dict(content=[dict(type='tool_result', is_error=True)]))
            text, threads, more = text_of(b.get('content')), {}, r.get('toolUseResult')
            if b.get('type') != 'tool_result' or 'BEGIN ARTIFACT COMMENTS' not in text or not isinstance(more, dict):
                continue
            for c, part, m in comments(text, more.get('threads') or []):
                if not self.shown(c['id']):
                    self.seen.add(c['id'])
                    words, those = threads.setdefault(part[7:43], ([part[:part.find('\n')]] + re.findall(r'^ *\[(?:location|on text)\] .*', part, re.M), []))
                    words.append(m.group(0).rstrip('\n'))
                    those.append(some(c, 'id', 'created_at', 'role'))
            if threads:
                return dict(message=dict(content=[dict(type='tool_result', content='\n'.join(x for words, _ in threads.values() for x in words) + '\n')]),
                            toolUseResult=dict(threads=[dict(id=t, comments=those) for t, (_, those) in threads.items()]))

    def sent(self, text, r):
        """When a message was sent, if it waited: the time and the characters of each that came joined in this record."""
        found, rest, now = [], text, seconds(r['timestamp'])
        self.waiting = [w for w in self.waiting if now - seconds(w[0]) < 43200]     # an older one is of another message
        for one in self.waiting:
            if rest.startswith(one[1]):
                found.append(one)
                rest = rest[len(one[1]):].strip()
        if rest or not found:
            found = [w for w in self.waiting if w[1].split() == text.split()][-1:]
        self.waiting = [w for w in self.waiting if w not in found]
        if len(found) < 2:
            at = min(iso(r['sentAtMs'] / 1000) if r.get('sentAtMs') else found[0][0] if found else r['timestamp'], r['timestamp'])
            found = [(at, text)] if at[:19] != r['timestamp'][:19] else []
        return [[at, len(one)] for at, one in found]

    def assistant(self, r, out):
        m = r['message']
        if m.get('model') == '<synthetic>':
            return
        content = [some(b, 'type', 'text') if b['type'] == 'text' else dict(type='tool_use', name=b.get('name'), input={
            x: y[:300] if isinstance(y, str) and x != 'description' else y for x, y in some(b.get('input'), *KEPT).items() if isinstance(y, (str, int))})
            for b in m.get('content') or [] if b.get('type') == 'tool_use' or b.get('type') == 'text' and b['text'].strip()]
        before = next((n for n in range(len(out) - 1, -1, -1) if out[n].get('message') is self.answer[1]), None) if self.answer[0] == m.get('id') else None
        if before is not None:       # one answer stands in several records, each with its usage: the last one counts
            for d, x in ((out[before], 'effort'), (self.answer[1], 'model'), (self.answer[1], 'usage')):
                d.pop(x, None)
            if not self.answer[1]['content']:
                del out[before]
        self.answer = m.get('id'), dict(content=content, **some(m, 'model'), usage=some(
            m.get('usage'), 'input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens'))
        return dict(message=self.answer[1], **some(r, 'effort'))


def dates(path, first, last):
    """Give a file its two dates. On macOS the first call moves the date of creation back; Linux can set only the other."""
    for ts in (first, last):
        os.utime(path, (seconds(ts), seconds(ts)))


def save(path, data, first, last):
    """Write a file with its dates, if it differs. Says whether it did."""
    if os.path.exists(path):
        with open(path, 'rb') as f:
            if f.read() == data:
                return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'wb') as f:
        f.write(data)
    dates(path + '.tmp', first, last)
    os.replace(path + '.tmp', path)
    return True


def append(path, data, first, last):
    """Add to a file, and give it its dates."""
    if data:
        with open(path, 'ab') as f:
            f.write(data)
    dates(path, first, last)


def encoded(lines, separators=(',', ':')):
    return ''.join(json.dumps(r, ensure_ascii=False, separators=separators) + '\n' for r in lines).encode('utf-8', 'replace')


def write(folder, guid, name, lines):
    return save('%s/%s.%s.jsonl' % (folder, guid, name), encoded(lines), lines[0]['timestamp'], lines[-1]['timestamp'])


def guid_of(path):
    return re.search(r'([0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12})[^/]*\.jsonl', path).group(1)


def main(out, *files):
    def lines():
        for path in files:
            with open(path, 'rb') as f:
                yield from f
    for name, found in Filter().parts(lines()):
        write(out, guid_of(files[0]), name, found)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
