#!/usr/bin/env python3
"""workbench.py: the conversation between the curator and the coordinator, the work in it and its numbers, for a study, a
post-mortem or one question. It reads the base that it keeps of the transcripts, and the live transcript for what is new.

  workbench.py                               what there is, and how to ask for each part
  workbench.py 2026-12-22T08:01 2026-12-22T09:30         who said what, and when, with the work in between
  workbench.py 16e74bff -C 3                 a message with its three neighbours on both sides
  workbench.py 16e74bff..f2236d16            a stretch of one context; the ID of a context gives all of it
  workbench.py --grep 'nine questions' --short --last 10
  workbench.py 2026-12-22 --calls 'Bash(git commit*),Edit(*.md)'         calls, by the patterns of Claude Code's permissions

  workbench.py --at 16e74bff now             the state at each: how full the context was, the model and the effort, and since
                                             the context opened: the tokens spent (input and written), messages, turns
  workbench.py --sum 2026-12-22 --by tool    sums of the coordinator's own work: also --by model, context or day, or none of
                                             them; --by worker: of its workers, by their kind and model. Tokens: input,
                                             written, cached, output. Of calls: the characters of their results, the tokens
                                             that these added to the context (measured for each answer, shared out by
                                             length), and the time that the calls took
  workbench.py --hand 16e74bff --grep POSITIONS          what stood in that context by then: read, loaded, searched, given.
                                             It can't see a file that a program opened by itself, so what it does not
                                             list can still have been read
  workbench.py --rows 2026-12-22T08:01       the rows of the base, one JSON object a line, for a query of your own
  workbench.py --workers 2026-12-22          a row for each worker that ran then, whenever it started, with the
                                             call that launched it: over 100 rows for a busy day
  workbench.py --inside a18717b01acbdde99 --short        a worker or a run (wf_...) in the same form
  workbench.py --brief a18717b01acbdde99     what a worker was told; --report: what it gave back
  workbench.py --file-at explorations/coordinator/PLAN.md 2026-12-22T08:01        a file as main held it then
  workbench.py --raw 16e74bff --next 2       the raw record of an ID, and the two after it, in --limit characters (20000)
  workbench.py --share 12bcb268              a context, or a stretch ID..ID, for a reader who is not to know its date,
                                             model, effort or size; it warns of words that tell them
  workbench.py --check marks.jsonl           the faults of a study's marks (their form: DESIGN.md of the workbench)

  Not for a question:  --read FILE prints a .jsonl of conversation/;  --write DIR brings the base in DIR/workbench up to date
  from the backup in DIR/projects, as the backup does after each push.

A TIME is UTC: a day, 2026-12-22T14:05, with seconds, or "now". TO counts whole: a day to its end, a minute to its last
second. Without TO, the span is the day or the minute that FROM names; without FROM, the whole conversation. An ID is the
first twelve digits, with their dash, of the uuid that the transcript itself gives to the record, as 631d76d4-0faf. So a
search for it finds the same record in the raw transcript, in the base and in a study's marks. To ask, its first eight
digits are enough; write all twelve into a file. Options for the text:

  --who curator|coordinator, --grep REGEX    only messages: of one, or those that hold REGEX in any letter case
  --final                  without the coordinator's texts between two calls, which the phone folds away
  --last N, --first N      so many of what the other options leave
  -C N, -A N, -B N         neighbours around, after or before; "--" stands where rows are left out
  --short                  one line for each row: its first words [...] its last
  --state                  the state at each message of the curator's, and what each block of work added to the context
  --session ID             one session;  --base DIR: the base in this folder alone;  --base none: the raw transcripts alone

A Python script imports this file: load(FROM, TO) gives the contexts, each a list of its rows; states(context),
grown(context), sums(...), workers(...) and view(...) work on them.

THE TEXT. A line that starts with "§" is the script's, and its second word says what it is. Every other line is a word of
the curator's or the coordinator's, whole and unchanged, up to the next "§" line. (A line of theirs that starts with "§"
gets a space before it.) So "grep -v '^§ work'" drops the work.

  § curator ID TIME typed|queued|page   at the time when it was sent. "read TIME" says when it reached the coordinator, if
                                        later: the texts from then on know it. Messages that waited together reach the
                                        coordinator joined; here each stands alone. A comment on a page has its thread
                                        and its place.
  § coordinator ID TIME                 "interim": between two calls, not the turn's end. "after notice": a notice started
                                        the turn, not a message of the curator's.
  § work ID TIME                        a block of tool calls: how long it took, the calls by tool, and what each call was
                                        for: its description, or the tool and its target. [failed], [refused] and
                                        [48K result] mark a call; results from 20K characters. What a call printed is
                                        never shown.
  § context, § event, § report, § notice, § state     a context's opening; a slash command, an interrupt, a restart or an
                                        API error; the first words of a worker's report; a notification; see --state.

Hooks, summaries, the reply "." and the prompts of headless sessions are left out.

THE BASE holds what was measured; what follows from it is computed when it is asked. It lies in workbench/ on the backup
branch. Each row is one JSON object with id, kind, context and ts. The id is that of the raw record, or of a page's
comment, the same in every copy of a transcript; ".2" is the second message in that record. A context has the id of the
record that opened it. An answer, a call and a block can come from one record and share its id, so name the kind too. If two
records of the base ever share twelve digits, the script says so and stops. A session is named by its first twelve digits
too, a worker by the harness's own ID.

  conversation/<start>.<session>.<id>.jsonl    a context: from a session's start, a /clear or a compaction to the next one.
      The first row says what opened it, and counts its records: read, unparsed, left out by kind. summary: the id of a
      compaction's summary. read: when a message reached the coordinator. final, after, via, page, thread: as in the
      text. size, entries, cites: of a report's whole text.
  conversation/<the same name>.md    the same for a person, to read on GitHub: each block of work is folded, and a link
      reaches one message: https://github.com/palimondo/fortress/blob/transcripts-blinded/workbench/conversation/<name>.md#ID
  calls/<the same name>    answer: one answer of the model, with input, written and cached (its input: new, written to the
      cache, read from it), output, chars (the characters that were new to it), stop, model, effort. call: one tool call,
      with block, answer, tool, text (its description), input (a command up to 2,000 characters), asked and size (the
      characters of its input and of its result as the model saw it), took (seconds), failed, the worker that it started
      (agent, run or headless), and what touched.py keeps of the result. given: what the harness put into the context by
      itself.
  workers/<day of start>.jsonl    each agent, workflow agent and headless session: type ("copy": a fork of the
      coordinator), run, title, model, effort, start, end, answers, calls, the four token sums, first and last (the
      context's size at its first and last answer), spent_first and spent_most (input and written of the first answer and
      of the largest), output_last.
  sessions.json    the coordinating sessions with their transcripts, and what was left out of them, with the reason.

The file of a context that has ended never changes. The base is made from the backup, so it holds nothing that the backup
redacts.

THE SOURCES, each record once: the live transcripts; the backup of the branch transcripts-blinded, from its worktree or
else from the branch, with its split and its renamed files; the first container's session, on the branch transcripts. A
/clear starts a transcript of its own, which the cloud session's transcript later takes in; both count as that session.
The standard error names the files read.
"""
import argparse
import collections
import datetime
import fnmatch
import functools
import glob
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import touched  # noqa: E402

PROJECT = '-home-user-fortress'
LIVE = os.path.expanduser('~/.claude/projects/' + PROJECT)
BACKUP = '/home/user/fortress-transcripts-blinded'
BLINDED, FIRST = 'origin/transcripts-blinded', 'origin/transcripts'
COORDINATES_FROM = {'fe616d40': '2026-09-18T09:50'}     # before that, this session ran the blinded microGPT experiments
START = '2026-08-18'
STAMP = re.compile(rb'"timestamp":"(\d{4}-\d\d-\d\dT[\d:.]+Z)"')
LARGE = 20000       # characters of a tool's result that the text marks
IMAGE = 3900        # characters that an image counts for: about its tokens
MB = 1 << 20
# the types of a transcript's records: the first five are read, the others hold nothing for the base
KNOWN = set('''user assistant attachment system queue-operation progress summary mode custom-title last-prompt call-started frame-link
data-flow-records api-request-route atis-latch tools-used derived-from artifact-comment-monitor file-history-snapshot'''.split())


# ---- the files ----

def git(*args):
    return subprocess.run(['git', '-C', HERE, *args], capture_output=True)


def say(text):
    print(text, file=sys.stderr)


class Source:
    """One file of a transcript, on disk or on a branch."""

    def __init__(self, name, path=None, ref=None):
        self.name, self.path, self.ref = name, path, ref
        self.id = re.match(r'[0-9a-f-]+', os.path.basename(name.split('.jsonl')[0])).group(0)
        self.kept = '.until-' in name       # a copy that the backup kept aside before a shorter one took its place
        self.cloud = self.id[14:15] == '5' or not path      # a cloud session's ID is a uuid of version 5
        self.session = self.id              # the cloud session that it belongs to (see coordinating)

    def read(self, start, size):
        with open(self.path, 'rb') as f:
            f.seek(start)
            return f.read(size)

    @functools.cached_property
    def changed(self):
        return os.path.getmtime(self.path) if self.path else 0

    @functools.cached_property
    def head(self):
        return self.read(0, 2 * MB) if self.path else b'"kind":"human"'

    @functools.cached_property
    def first(self):
        """The time of the first record. A branch's file is not read for it."""
        m = STAMP.search(self.read(0, MB // 4)) or STAMP.search(self.head) if self.path else None
        return m.group(1).decode() if m else START

    @functools.cached_property
    def last(self):
        """The time of the last record, or a later one: of the file, or of its last commit."""
        if not self.path:
            return iso(int(git('log', '-1', '--format=%ct', self.ref, '--', ':/' + self.name).stdout or 0))
        found = STAMP.findall(self.read(max(0, os.path.getsize(self.path) - MB), MB))
        return max(found).decode() if found else iso(self.changed)

    def lines(self):
        if self.path:
            with open(self.path, 'rb') as f:
                yield from f
        else:
            yield from git('show', '%s:%s' % (self.ref, self.name)).stdout.split(b'\n')


def folder(root):
    return [Source(os.path.relpath(p, root), p) for p in glob.glob(root + '/*.jsonl') + glob.glob(root + '/*.jsonl.parts/*.jsonl')]


def branch(ref):
    r = git('ls-tree', '-r', '--name-only', '--full-tree', ref, 'projects/%s/' % PROJECT)
    if r.returncode or not r.stdout:
        say('MISSING: the branch %s is not in this clone, so its sessions are left out. '
            'First run: git fetch origin transcripts transcripts-blinded' % ref)
        return []
    return [Source(n, ref=ref) for n in r.stdout.decode().split('\n')
            if re.search(r'/%s/[^/]+\.jsonl(\.parts/\d+\.jsonl)?$' % PROJECT, n)]


def coordinating(files):
    """The files of the sessions that a person typed in. A /clear in a cloud session starts a transcript with an ID of
    another version, which belongs to the cloud session that was at work then."""
    typed = {s.id for s in files if b'"kind":"human"' in s.head}
    files = [s for s in files if s.id in typed]
    for s in files:
        if not s.cloud:
            before = [c for c in files if c.cloud and c.first <= s.first]
            s.session = max(before, key=lambda c: c.last).id if before else s.id
    return files


def all_sources():
    live = folder(LIVE)
    root = os.path.join(BACKUP, 'projects', PROJECT)
    kept = folder(root) if os.path.isdir(root) else branch(BLINDED)
    # the backup of a live file repeats it, unless the live one was cut short: then the two start differently
    starts = {s.id: s.head[:2000] for s in live}
    repeated = {s.id for s in kept if s.path and not s.kept and s.head[:2000] == starts.get(s.id)}
    return live + [s for s in kept if s.kept or s.id not in repeated] + branch(FIRST)


# ---- the records ----

def iso(seconds):
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.%f')[:23] + 'Z'


def seconds(ts):
    return datetime.datetime.fromisoformat(ts.replace('Z', '+00:00')).timestamp()


def text_of(content):
    if isinstance(content, str):
        return content
    return '\n'.join(b.get('text', '') if b.get('type') == 'text' else '[%s]' % b.get('type')
                     for b in content or [] if isinstance(b, dict))


def squash(text):
    return ' '.join(text.split())


def short_id(uuid):
    """The ID of a record in the base: the first twelve digits of its uuid. Random uuids share at most ten, over the 1.68
    million of the transcripts on 2026-12-24."""
    return uuid[:13]


WHOLE = {}      # each ID of the base with the uuid behind it


def only_one(uuid):
    """The ID of a record that gives a row. Stops if another record has the same."""
    if WHOLE.setdefault(short_id(uuid), uuid) != uuid:
        raise SystemExit('workbench.py: two records share the ID %s: %s and %s; it needs more digits' % (short_id(uuid), WHOLE[short_id(uuid)], uuid))
    return short_id(uuid)


ROW = re.compile(r'^  \[(.+?) — (\d{4}-\d\d-\d\dT\d\d:\d\d)[^\]\n]*\]\n((?:      [0-9a-f]{8}\| ?.*\n?)*)', re.M)


def page_comments(text, more):
    """The comments of one read of a page: (id, thread, place, whether it is the coordinator's, time, text). The text that
    the model saw holds the words and the minute, the harness's own data beside it the comment's id and its second."""
    threads = {t.get('id'): list(t.get('comments') or []) for t in more.get('threads') or []} if isinstance(more, dict) else {}
    for part in re.split(r'^(?=Thread [0-9a-f-]{36})', text, flags=re.M)[1:]:
        at, on = re.search(r'\[location\] (.*)', part), re.search(r'\[on text\] (.*)', part)
        place = ' | '.join(filter(None, [at and at.group(1)[:80], on and 'on: ' + on.group(1)[:240]]))
        for m in ROW.finditer(part):
            own, body = m.group(1).startswith('Claude'), re.sub(r'^      [0-9a-f]{8}\| ?', '', m.group(3), flags=re.M).strip()
            known = threads.get(part[7:43]) or []
            c = next((c for c in known if c['created_at'][:16] == m.group(2) and (c.get('role') == 'assistant') == own), None)
            if c:
                known.remove(c)
            if body:
                yield c and only_one(c['id']), short_id(part[7:43]), place, own, c['created_at'] if c else m.group(2) + ':00Z', body


def chars(content):
    """The characters of a record's content, whatever its blocks are."""
    if isinstance(content, str):
        return len(content)
    return sum(len(b) if isinstance(b, str) else IMAGE if b.get('type') == 'image' else len(b.get('text') or '') + chars(b.get('content'))
               for b in content) if isinstance(content, list) else 0


def call_of(name, i):
    """A tool call in its own few words."""
    def first(*keys):
        return next((str(i[x]) for x in keys if i.get(x)), '')

    def short(path):
        return re.sub(r'^/home/user/fortress/(explorations/)?|^/tmp/claude-0/\S*?/scratchpad/', '', path)
    tool = name.split('__')[-1]
    if name in ('Agent', 'Task'):
        what = first('description')
    elif first('description'):
        what = first('description')
    elif name == 'Workflow':
        what = 'Workflow ' + short(first('name', 'scriptPath') or 'inline') + (', resumed' if i.get('resumeFromRunId') else '')
    elif name == 'Bash':
        what = 'Bash ' + first('command')[:80]
    elif name == 'SendMessage':
        what = 'SendMessage %s: %s' % (first('to'), first('summary') or first('message')[:60])
    else:
        what = tool + ' ' + short(first('skill', 'file_path', 'to', 'action', 'delay_minutes', 'at', 'query', 'pattern', 'url', 'task_id', 'message'))[:80]
    return tool, squash(what)


class Reader:
    """Turns the raw records of one session, in the order of its files, into events. 'ts' is the time that an event
    stands at, and 'read' the time of its record."""

    def __init__(self, session, seen, rows, inside=False):
        self.session, self.seen, self.rows, self.inside = session, seen, rows, inside      # inside: a worker's transcript
        self.events, self.waiting, self.taken, self.calls, self.foreign = [], [], {}, {}, set()
        self.clock, self.after, self.id, self.answer, self.new, self.count = '', 'curator', '', {}, 0, collections.Counter()

    def add(self, ts, kind, **more):
        e = dict(id=self.id, kind=kind, ts=ts, read=self.clock)
        e.update(more)
        self.events.append(e)
        if kind == 'context':       # what was counted before this record belongs to the context before
            self.count['records'] -= 1
            e['before'], self.count = counted(self.count), collections.Counter(records=1)
            del e['count']
        return e

    def line(self, raw):
        # No test on the raw line may rest on the order of a record's keys: the harness and the platform change it.
        if not raw.strip():
            return
        try:
            r = json.loads(raw)
        except ValueError:
            self.count['unparsed'] += 1
            return
        kind, ts = r.get('type'), r.get('timestamp')
        if ts and kind not in KNOWN:
            self.count['left', 'unknown type: %s' % kind] += 1
        if not ts or r.get('isSidechain') and not self.inside or kind not in ('user', 'assistant', 'attachment', 'system', 'queue-operation'):
            return
        key = r.get('uuid') or (ts, r.get('operation'), squash(text_of(r.get('content')))[:200])
        if key in self.seen:
            return
        self.seen.add(key)
        self.count['records'] += 1
        # A headless session started without an ID of its own writes its prompt and its answers into this transcript.
        if not self.inside and r.get('parentUuid') in self.foreign or not self.inside and kind == 'user' and r.get('promptSource') == 'sdk' and not (
                r.get('origin') or r.get('isMeta')):
            self.foreign.add(r['uuid'])
            return
        self.clock, self.id = max(self.clock, ts), short_id(r.get('uuid') or '')
        before = len(self.events)
        used = getattr(self, kind.split('-')[0])(r, ts) == 'used' or len(self.events) > before
        if used and r.get('uuid'):
            only_one(r['uuid'])
        elif r.get('uuid'):
            what = (r.get('attachment') or {}).get('type') or r.get('subtype') or (
                'summary' if r.get('isCompactSummary') else 'from the harness' if r.get('isMeta') or kind == 'assistant' else 'other')
            self.count['left', '%s: %s' % (kind, what)] += 1

    def queue(self, r, ts):
        text = text_of(r.get('content')).strip()
        if text.startswith('<'):        # the harness's own
            return
        if r['operation'] == 'enqueue' and text:
            self.waiting = self.waiting[-50:] + [(ts, text)]
        elif r['operation'] == 'remove':        # a running turn took it in; the attachment stands before or after this
            self.taken[squash(text)] = ts
            for e in self.events[-20:]:
                if e.get('via') == 'queued' and squash(e['text']) == squash(text):
                    e['read'] = max(e['read'], ts)

    def sent(self, text, r):
        """The messages that one record holds, each with its time of sending. Those that waited together are joined."""
        found, rest, now = [], text, seconds(r['timestamp'])
        self.waiting = [w for w in self.waiting if now - seconds(w[0]) < 43200]     # an older one is of another message
        for one in self.waiting:
            if rest.startswith(one[1]):
                found.append(one)
                rest = rest[len(one[1]):].strip()
        if rest or not found:
            found = [w for w in self.waiting if squash(w[1]) == squash(text)][-1:]
        self.waiting = [w for w in self.waiting if w not in found]
        if len(found) > 1:
            return found
        sent = iso(r['sentAtMs'] / 1000) if r.get('sentAtMs') else found[0][0] if found else r['timestamp']
        return [(min(sent, r['timestamp']), text)]

    def user(self, r, ts):
        content = (r.get('message') or {}).get('content')
        self.new += chars(content)
        results = [b for b in content if isinstance(b, dict) and b.get('type') == 'tool_result'] if isinstance(content, list) else []
        for b in results:
            self.result(b, ts, r.get('toolUseResult'))
        if results:
            return 'used'
        text, origin = text_of(content).strip(), (r.get('origin') or {}).get('kind')
        if r.get('isCompactSummary'):
            for e in self.events[-20:]:
                if e['kind'] == 'context':
                    e['summary'] = self.id
        if r.get('isCompactSummary') or not text:
            return
        skill = re.match(r'Base directory for this skill: \S*?(\.claude/skills/\S+)', text) if r.get('isMeta') else None
        if skill:
            self.add(ts, 'given', text='skill', size=len(text), paths=[skill.group(1) + '/SKILL.md'])
        command = re.search(r'<command-name>(.*?)</command-name>.*?<command-args>(.*?)</command-args>', text, re.S)
        if self.inside and not origin and not r.get('isMeta') and not text.startswith('<'):
            self.add(ts, 'brief', text=text)
        elif origin == 'human':
            self.after = 'curator'
            found = self.sent(text, r)
            for n, (sent, one) in enumerate(found, 1):
                self.add(sent, 'curator', via='typed', text=one, id=self.id + ('.%d' % n if len(found) > 1 else ''))
        elif command and not r.get('isMeta'):
            name, args = command.group(1), command.group(2).strip()
            if name == '/clear':
                self.add(ts, 'context', count=self.count, text='a /clear')
            elif args or name != '/compact':        # a compaction opens a context
                self.add(ts, 'event', text=(name + ' ' + args).strip() if name != '/model' else name)
        elif text.startswith('[Request interrupted'):
            self.add(ts, 'event', text='the curator stopped the turn')
        elif re.match(r"(<system-reminder>\s*)?(This session's worker process|The container) was restarted", text):
            self.add(ts, 'event', text='restart')
        elif origin or text.startswith('Stop hook feedback'):
            self.after = 'notice'
            self.notice(ts, text, origin)

    def attachment(self, r, ts):
        a = r['attachment']
        size_ = sum(chars(x.get('content')) for x in r.get('rendered') or [] if isinstance(x, dict))
        self.new += size_
        if a.get('type') != 'queued_command':
            if size_:
                paths = ['.claude/skills/%s/SKILL.md' % x.get('name') for x in a['skills'] if isinstance(x, dict)] if isinstance(a.get('skills'), list) \
                    else [touched.relative(a['filename'])] if a.get('filename') else []
                self.add(ts, 'given', text=a['type'], size=size_, paths=paths, sizes=[len(x.get('content') or '') for x in a.get('skills') or [] if isinstance(x, dict)])
            return
        text, origin = text_of(a.get('prompt')).strip(), (a.get('origin') or {}).get('kind')
        if origin != 'human':
            return self.notice(ts, text, origin or 'notice')
        self.waiting = [w for w in self.waiting if w[1] != text]
        self.after = 'curator'
        self.add(a.get('timestamp') or ts, 'curator', read=max(self.clock, self.taken.get(squash(text), '')), via='queued', text=text)

    def notice(self, ts, text, origin):
        if origin == 'peer':
            who = re.search(r'from="([^"]+)"', text)
            body = re.sub(r'<[^>]*>|^Another Claude session sent a message:', '', text.split('The report follows:')[-1])
            entries, cites = touched.records(text)
            self.add(ts, 'report', worker=who.group(1) if who else None, text=squash(body)[:160], size=len(text), entries=entries, cites=cites)
        elif origin:
            m = re.search(r'<summary>(.*?)</summary>', text, re.S)
            said = squash(m.group(1) if m else text)
            if 'wake subscription not registered' not in said:
                self.add(ts, 'notice', size=len(text), text='check-in' if re.match(r'\d+ unread notifications? \(scheduled trigger', said) else said[:130])

    def system(self, r, ts):
        if r.get('subtype') == 'compact_boundary':
            by = (r.get('compactMetadata') or {}).get('trigger')
            self.add(ts, 'context', count=self.count, text='an automatic compaction' if by == 'auto' else 'a compaction by the curator')
            self.new = 0

    def assistant(self, r, ts):
        m = r['message']
        if m.get('model') == '<synthetic>':
            text = squash(text_of(m.get('content')))
            if 'No response requested' not in text:
                self.add(ts, 'event', text=text[:200])
            return
        if self.answer.get('message') != m.get('id'):       # one answer stands in several records, each with its usage
            self.answer = self.add(ts, 'answer', message=m.get('id'), model=re.sub(r'^claude-', '', m.get('model') or '?'),
                                   effort=r.get('effort'), chars=self.new)
            self.new = 0
        self.answer.update(tokens(m.get('usage')), stop=m.get('stop_reason'))
        for b in m.get('content') or []:
            if b.get('type') == 'text' and b['text'].strip():
                self.add(ts, 'coordinator', via='chat', answer=self.answer['id'], text=b['text'].strip(), final=m.get('stop_reason') != 'tool_use', after=self.after)
            elif b.get('type') == 'tool_use':
                name, i = b.get('name') or '?', b.get('input') or {}
                tool, what = call_of(name, i)
                call = self.calls[b.get('id')] = self.add(ts, 'call', answer=self.answer['id'], tool=tool, text=what,
                                                          asked=len(json.dumps(i, ensure_ascii=False)), input=touched.kept(name, i))
                call.update(kind_of_worker(name, i))

    def result(self, b, ts, more):
        text, call = text_of(b.get('content')), self.calls.pop(b.get('tool_use_id'), None)
        if call:
            call.update(touched.brought(call['tool'], text, more), size=chars(b.get('content')), took=round(seconds(ts) - seconds(call['ts']), 1))
            if b.get('is_error'):
                call['failed'] = 'refused' if re.search(r"doesn't want to proceed|[Pp]ermission for this|was denied", text[:400]) else 'failed'
            if call['tool'] in ('Agent', 'Task', 'Workflow') and isinstance(more, dict):     # the worker or the run that it started
                call.update({name: more[key] for key, name in (('agentId', 'agent'), ('runId', 'run')) if more.get(key)})
            m = re.search(r'^session ([0-9a-f-]{36}) turns', text, re.M)        # as skill-writer.sh and its like print it
            if m and call['tool'] == 'Bash':
                call['headless'] = m.group(1)
        if 'BEGIN ARTIFACT COMMENTS' not in text:
            return
        for n, (name, thread, page, own, at, body) in enumerate(page_comments(text, more), 1):
            key = (at, own, body[:40])      # a thread carried over to a new version of the page can come back
            if key not in self.rows:
                self.rows.add(key)
                self.add(at, 'coordinator' if own else 'curator', via='page', thread=thread, page=page, text=body, id=name or '%s.%d' % (self.id, n),
                         **(dict(final=True, after='curator') if own else {}))


def counted(count):
    """The counts of a context's records: read, not parsed, and left out, by kind."""
    left = {x[1]: n for x, n in sorted((x, n) for x, n in count.items() if isinstance(x, tuple))}
    return dict(records=count['records'], unparsed=count['unparsed'], **(dict(left=left) if left else {}))


def tokens(usage):
    """The four token numbers of an answer: new input, written to the cache, read from it, and output."""
    u = usage or {}
    return dict(input=u.get('input_tokens') or 0, written=u.get('cache_creation_input_tokens') or 0,
                cached=u.get('cache_read_input_tokens') or 0, output=u.get('output_tokens') or 0)


def kind_of_worker(name, i):
    if name in ('Agent', 'Task'):
        return dict(worker=' '.join(filter(None, (i.get('subagent_type') or 'worker', i.get('model')))))
    m = re.search(r'--session-id[ =]([0-9a-f-]{36})', i.get('command') or '') if name == 'Bash' else None
    return dict(headless=m.group(1)) if m else {}


def read_files(files, rows=()):
    """The events of the files, session by session."""
    seen, rows, readers = set(), set(rows), {}
    for s in sorted(files, key=lambda s: (s.first, s.name)):
        r = readers.setdefault(s.session, Reader(s.session, seen, rows))
        for raw in s.lines():
            r.line(raw)
    out = {}
    for name, r in readers.items():
        r.events.append(dict(id='', kind='end', ts=r.clock, read=r.clock, before=counted(r.count)))
        since = next((v for x, v in COORDINATES_FROM.items() if name.startswith(x)), '')
        events = [e for e in r.events if e['read'] >= since]
        # a comment that was sent to Claude can also reach the chat as a typed message
        typed = [e for e in events if e['kind'] == 'curator' and e['via'] == 'typed' and 'rtifact comment' in e['text']]
        out[name] = [e for e in events if not (e['kind'] == 'curator' and e['via'] == 'page' and any(
            abs(seconds(e['ts']) - seconds(t['ts'])) < 900 and e['text'][:60] in t['text'] for t in typed))]
    return out


# ---- the base ----

ID = r'[0-9a-f]{8}-[0-9a-f]{4}(\.\d+)?'
ROWS = ('answer', 'call', 'given')       # the kinds that stand in calls/, the others in conversation/


def contexts(events, session, whole=True):
    """The rows of one session, a list for each of its contexts, in order of time. The first row opens the context."""
    parts, counts = [[]], []
    for e in events:
        if e['kind'] in ('context', 'end'):
            counts.append(e['before'])
            if e['kind'] == 'end':
                break
            if parts[-1]:
                parts.append([])
            else:
                counts.pop()
        parts[-1].append(e)
    out = []
    for n, part in enumerate(parts):
        if not any(e['kind'] in ('answer', 'curator') for e in part):
            continue
        name = next((e['id'] for e in part if e['id']), '')
        opened = part[0] if part[0]['kind'] == 'context' else {}
        rows = [dict(id=name, kind='context', context=name, ts=part[0]['read'], session=short_id(session), summary=opened.get('summary'), **(counts[n] if n < len(counts) else {}),
                     text=opened.get('text') or ('a new session' if whole or n else 'an earlier record, which was not read'))]
        rows[0] = {x: y for x, y in rows[0].items() if y is not None}
        block = None
        for e in sorted(part, key=lambda e: e['ts']):
            kind = e['kind']
            if kind == 'context':
                continue
            row = {x: y for x, y in e.items() if x != 'message' and y not in (None, [], '') and not (x == 'read' and kind != 'curator')}
            row = dict(id=row.pop('id'), kind=row.pop('kind'), context=name, **row)
            if kind == 'call':
                if block is None:
                    block = dict(id=e['id'], kind='work', context=name, ts=e['ts'])
                    rows.append(block)
                row['block'] = block['id']
            elif kind in ('curator', 'coordinator', 'event', 'brief') or kind == 'answer' and e.get('stop') not in ('tool_use', None):
                block = None        # a message, an event or a turn's end closes the block; a report or a notice does not
            rows.append(row)
        twice = [x for x, n in collections.Counter((r['kind'], r['id']) for r in rows).items() if n > 1]
        if twice:
            raise SystemExit('workbench.py: two rows of one kind share an id: %s' % twice[:5])
        out.append(rows)
    return out


def sessions_of(a, b, session=''):
    """The contexts that touch a to b, from the raw transcripts. A file before a is read too, until each session's
    context at a has its opening, since the sums of a moment count from there."""
    files = [s for s in coordinating(all_sources()) if s.session.startswith(session)]
    late = iso(seconds(b) + 86400)      # a comment on a page can be read a day after it was written
    wanted = [s for s in files if s.last >= a and s.first <= late] or sorted((s for s in files if s.first <= a), key=lambda s: s.last)[-1:]
    while True:
        found = read_files(wanted)
        earlier = []
        for name in {s.session for s in wanted}:
            before = [s for s in files if s.session == name and s not in wanted and s.first < a]
            if before and not any(e['kind'] == 'context' and e['ts'] < a for e in found.get(name, [])):
                earlier.append(max(before, key=lambda s: s.first))
        if not earlier:
            break
        wanted += earlier
    say('read: ' + (', '.join('%s (%s to %s)' % (re.sub(r'^.*/(?=[0-9a-f]{8}-)|(?<=[0-9a-f]{8})-[0-9a-f-]{27}', '', s.name), s.first[:16], s.last[:16])
                              for s in sorted(wanted, key=lambda s: s.first)) or 'nothing'))
    whole = {name: not any(s.session == name and s not in wanted for s in files) for name in found}
    return [c for name, events in found.items() for c in contexts(events, name, whole[name])]


def clock(row):
    """When the coordinator could know a row: a message of the curator's at its reading."""
    return row.get('read') or row['ts']


def stored(base):
    """The files of the base's contexts, in order of time."""
    return sorted(glob.glob(base + '/conversation/*.jsonl'), key=os.path.basename)


def load(a, b=None, session='', base=None, before=False):
    """The contexts that touch a to b, each a list of its rows in order of time. before: with those read that ended
    before a. base: a folder, to read the base there alone; False, to read the raw transcripts alone. Without it, the
    finished contexts come from the stored base, where there is one, and the others from the raw transcripts."""
    a, b = span(a, b)
    here = os.path.join(BACKUP, 'workbench') if base is None else base
    found, files = [], stored(here) if here else []
    last = {os.path.basename(p).split('.')[1]: p for p in files}        # each session's last context can still grow
    for p in files:
        name = os.path.basename(p).split('.')
        ended = p != last[name[1]]
        following = next((os.path.basename(x) for x in files[files.index(p) + 1:] if os.path.basename(x).split('.')[1] == name[1]), '9')
        if (ended or base) and name[1].startswith(short_id(session)) and name[0] <= b[:16].replace(':', '-') and following[:16] >= a[:16].replace(':', '-'):
            found.append(read_context(p))
    if not base:
        start = max((os.path.basename(p)[:16] for p in last.values()), default='')
        start = start[:13] + ':' + start[14:] + ':00.000Z' if start else a
        if b >= start:
            have = {c[0]['id'] for c in found}
            found += [c for c in sessions_of(max(a, start), b, session) if c[0]['id'] not in have and (not files or c[0]['ts'] >= start or c[0]['text'] != 'an earlier record, which was not read')]
            newest = {}
            for c in found:
                newest.setdefault(c[0]['id'], c)
            found = list(newest.values())
    return sorted((c for c in found if (before or max(map(clock, c)) >= a) and c[0]['ts'] <= b), key=lambda c: c[0]['ts'])


def locate(what, base=None):
    """The context and the row of an ID, or of the first digits of one, eight or more. A page's comment, a joined message
    and a call have their own."""
    if not is_id(what):
        raise SystemExit('workbench.py: an ID is eight digits or more, such as 1a2b3c4d or 1a2b3c4d-5e6f, not ' + what)
    head_, _, n = what.partition('.')
    head_ = short_id(head_)     # a whole uuid is welcome too
    here = os.path.join(BACKUP, 'workbench') if base is None else base
    found = []
    for p in stored(here) if here else []:
        for q in (p, p.replace('/conversation/', '/calls/')):
            if os.path.exists(q):
                with open(q) as f:
                    if '"id": "' + head_ in f.read():
                        found.append(read_context(p))
                        break
    if not base:
        files = stored(here) if here else []
        growing = {os.path.basename(p).split('.')[2] for p in {os.path.basename(p).split('.')[1]: p for p in files}.values()}
        if files and (not found or any(c[0]['id'] in growing for c in found)):       # what a finished context holds needs no raw record
            new = load('now', 'now', before=True)
            found = [c for c in found if c[0]['id'] not in {x[0]['id'] for x in new}] + new
        elif not files:
            t = next((r['timestamp'][:19] for _, _, r in records_from(what)), None)
            found = load(t, t, base=base, before=True) if t else []
    hits = [(c, r) for c in found for r in c if r['id'].startswith(head_) and (r['id'].endswith('.' + n) if n else True) and r['kind'] not in ('answer', 'given')]
    ids = sorted({r['id'] for _, r in hits})
    if not hits:
        raise SystemExit('workbench.py: no row has the ID ' + what)
    if len(ids) > 1:
        raise SystemExit('workbench.py: %s fits several rows: %s' % (what, ', '.join('%s (%s of %s)' % (r['id'], r['kind'], stamp(r['ts'])) for _, r in hits)))
    return hits[0]


def between(found, a, b=None):
    """The rows from a to b, of all the contexts, in order of time."""
    a, b = span(a, b)
    return sorted((r for c in found for r in c if a <= r['ts'] <= b), key=lambda r: r['ts'])


def span(a, b=None):
    """The first and the last instant of FROM to TO."""
    def clean(t):
        if t == 'now':
            return iso(datetime.datetime.now().timestamp())
        t = t.strip().replace(' ', 'T').rstrip('Z')
        if not re.fullmatch(r'\d{4}-\d\d-\d\d(T\d\d(:\d\d(:\d\d(\.\d{1,3})?)?)?)?', t):
            raise SystemExit('workbench.py: a TIME is UTC, such as 2026-12-22 or 2026-12-22T14:05, not ' + t)
        return t
    a, b = clean(a).rstrip('Z'), clean(b or a).rstrip('Z')
    return a + '0000-00-00T00:00:00.000'[len(a):] + 'Z', b + '9999-12-31T23:59:59.999'[len(b):] + 'Z'


# ---- what a script answers from the base ----

def size(answer):
    """How full the context was at an answer: its whole input."""
    return answer['input'] + answer['written'] + answer['cached']


def states(context):
    """Each row of a context with the state at that moment, before the row itself, in the order in which the
    coordinator came to know them. The one dict is changed as it goes: copy what you keep."""
    first = next((r for r in context if r['kind'] == 'answer'), {})
    s = dict(opened=context[0]['ts'], full=None, spent=0, output=0, messages=0, turns=0, answers=0, calls=0,
             model=first.get('model'), effort=first.get('effort'), turn=dict(calls=0, spent=0, output=0))
    for r in sorted(context, key=clock):
        yield r, s
        if r['kind'] == 'curator':
            s['messages'] += 1
            s['turn'] = dict(calls=0, spent=0, output=0)
        elif r['kind'] == 'answer':
            new = r['input'] + r['written']
            s.update(full=size(r), spent=s['spent'] + new, output=s['output'] + r['output'], answers=s['answers'] + 1,
                     turns=s['turns'] + (r.get('stop') not in ('tool_use', None)), model=r['model'], effort=r.get('effort'))
            s['turn'].update(spent=s['turn']['spent'] + new, output=s['turn']['output'] + r['output'])
        elif r['kind'] == 'call':
            s['calls'] += 1
            s['turn']['calls'] += 1


def state_at(found, what):
    """The state at a time, or at a row: for a text or a call, that of the answer that holds it."""
    if isinstance(what, dict):
        for c in found:
            if any(r is what for r in c):
                row = next((r for r in c if r['kind'] == 'call' and r['id'] == what['id']), what)
                aim, moving = row.get('answer', row['id']), states(c)
                for r, s in moving:
                    if r['id'] == aim and r['kind'] == ('answer' if 'answer' in row else row['kind']):
                        if 'answer' in row:
                            next(moving, None)      # s is the state after the answer now
                        return dict(s, now=clock(row))
        return None
    at = span(what)[0]
    s = None
    for r, s in states(max((c for c in found if c[0]['ts'] <= at), key=lambda c: c[0]['ts'], default=[])[:] or [dict(kind='', ts='')]):
        if clock(r) > at:
            break
    return dict(s, now=at) if s and s['opened'] else None


def grown(context):
    """Each call of a context with its share of the context's growth, in tokens. Between two answers the context grows by
    the first one's output and by what is new after it. That new part is measured; a call's share of it goes by the
    characters of its result."""
    answers = [r for r in context if r['kind'] == 'answer']
    after = {x['id']: y for x, y in zip(answers, answers[1:])}
    before = {x['id']: x for x in answers}
    for r in context:
        if r['kind'] == 'call' and r['answer'] in after:
            x, y = before[r['answer']], after[r['answer']]
            yield r, (size(y) - size(x) - x['output']) * r.get('size', 0) / (y.get('chars') or 1)
        elif r['kind'] == 'call':
            yield r, 0


def sums(found, a, b, by=None):
    """The sums from a to b, in all or by tool, model, context or day."""
    a, b = span(a, b)
    out = collections.defaultdict(collections.Counter)
    for c in found:
        share = {r['id']: n for r, n in grown(c)}
        for r in c:
            if not a <= r['ts'] <= b:
                continue
            key = dict(tool=r.get('tool'), model='%s at %s' % (r.get('model'), r.get('effort')) if 'model' in r else None, day=r['ts'][:10],
                       context=c[0]['ts'][:16] + ' ' + c[0]['id']).get(by, 'all')
            if key and r['kind'] == 'call':
                out[key].update(calls=1, failed='failed' in r, seconds=r.get('took', 0), characters=r.get('size', 0), grown=share[r['id']])
            elif key and r['kind'] == 'answer':
                out[key].update(answers=1, turns=r.get('stop') not in ('tool_use', None), **{x: r[x] for x in TOKENS})
            elif key and r['kind'] == 'curator':
                out[key].update(messages=1)
    return out


TOKENS = ('input', 'written', 'cached', 'output')


# ---- the workers ----

def worker_files(root, since=0):
    """The transcripts of the agents and the headless sessions under root, by worker, where one of them changed since."""
    out = collections.defaultdict(list)
    for pattern in ('*/*/subagents/agent-*.jsonl', '*/*/subagents/workflows/*/agent-*.jsonl', '*/*.jsonl', '*/*.jsonl.parts/*.jsonl'):
        for p in glob.glob(os.path.join(root, pattern)):
            at = os.path.relpath(p, root).split('/')
            name = re.match(r'(?:agent-)?([\w-]+)', os.path.basename(p.split('.jsonl')[0])).group(1)
            out['' if 'subagents' in at else at[0], name].append(p)
    return {w: files for w, files in out.items() if any(os.path.getmtime(p) >= since for p in files)}


def worker_row(folder, name, files):
    """One worker's row, or None for a transcript without an answer."""
    meta, answers, calls, times = {}, {}, set(), []
    for p in sorted(files):
        beside = re.sub(r'(\.until-[^/]*)?\.jsonl$', '.meta.json', p)
        if not meta and os.path.exists(beside):
            with open(beside) as f:
                meta = json.load(f)
        with open(p, 'rb') as f:
            for raw in f:
                if b'"assistant"' not in raw and times:
                    found = STAMP.search(raw)
                    times[1:] = [max(times[-1], found.group(1).decode())] if found else times[1:]
                    continue
                try:
                    r = json.loads(raw)
                except ValueError:
                    continue
                if not r.get('timestamp'):
                    continue
                times = [min(times + [r['timestamp']]), max(times + [r['timestamp']])]
                m = r.get('message') if r.get('type') == 'assistant' else None
                if not m or m.get('model') == '<synthetic>':
                    continue
                uses = [b.get('id') for b in m.get('content') or [] if b.get('type') == 'tool_use']
                if meta.get('toolUseId') in uses:       # a copy's transcript opens with the call that launched it
                    answers[m['id']] = None
                elif answers.get(m['id'], {}) is not None:
                    answers[m['id']] = dict(tokens(m.get('usage')), model=re.sub(r'^claude-', '', m.get('model') or '?'), effort=r.get('effort'))
                    calls.update(uses)
    own = [x for x in answers.values() if x]
    if not own:
        return None
    run = next((x.group(1) for p in files for x in [re.search(r'/workflows/([^/]+)/agent-', p)] if x), None)
    kind = 'headless' if folder else 'workflow' if run else 'copy' if meta.get('agentType') == 'fork' else meta.get('agentType') or 'agent'
    row = dict(id=name, kind='worker', type=kind, run=run, folder=folder or None, title=meta.get('description'), phase=meta.get('workflowPhase'),
               model=own[-1]['model'], effort=own[-1]['effort'], start=times[0], end=times[1], answers=len(own), calls=len(calls),
               **{x: sum(y[x] for y in own) for x in TOKENS}, first=size(own[0]), last=size(own[-1]), spent_first=own[0]['input'] + own[0]['written'],
               spent_most=max(x['input'] + x['written'] for x in own), output_last=own[-1]['output'])
    return {x: y for x, y in row.items() if y is not None}


def workers(a, b=None, base=None, found=()):
    """The rows of the workers that ran from a to b, each with the call that launched it, where the contexts show it."""
    a, b = span(a, b)
    if base:
        rows = [r for p in sorted(glob.glob(base + '/workers/*.jsonl')) for r in read_rows(p)]
    else:
        root = os.path.dirname(LIVE)
        own = {s.id for s in coordinating(folder(LIVE))}
        rows = [worker_row(f, name, files) for (f, name), files in worker_files(root, seconds(a)).items() if not (f == PROJECT and name in own)]
    launched = {r[x]: r['id'] for c in found for r in c if r['kind'] == 'call' for x in ('agent', 'run', 'headless') if x in r}
    out = [dict(r, call=launched.get(r['id']) or launched.get(r.get('run'))) for r in rows if r and r['start'] <= b and r['end'] >= a]
    return sorted(out, key=lambda r: r['start'])


def transcripts_of(name):
    """The transcripts of a worker, by its id, or of all the agents of a run."""
    for root in (os.path.dirname(LIVE), os.path.join(BACKUP, 'projects')):
        own = '*/*/subagents/workflows/%s/agent-*.jsonl' % name if name.startswith('wf_') else None
        found = [p for x in ([own] if own else ['*/*/subagents/agent-%s*.jsonl', '*/*/subagents/workflows/*/agent-%s*.jsonl', '*/%s*.jsonl', '*/%s*.jsonl.parts/*.jsonl'])
                 for p in glob.glob(os.path.join(root, x if own else x % name))]
        if found:
            out = collections.defaultdict(list)
            for p in sorted(found):
                out[re.match(r'(?:agent-)?([\w-]+)', os.path.basename(p.split('.jsonl')[0])).group(1)].append(p)
            return out
    raise SystemExit('workbench.py: no transcript of the worker or run ' + name)


def inside(name):
    """The rows inside a worker, or inside each agent of a run, in the form of the base, made from the raw transcript."""
    out = []
    for one, files in transcripts_of(name).items():
        reader = Reader(one, set(), set(), inside=True)
        for p in files:
            with open(p, 'rb') as f:
                for line in f:
                    reader.line(line)
        out += contexts(reader.events, one)
    return out


def brief_and_report(name):
    """What a worker was told, and what it gave back."""
    for one, files in transcripts_of(name).items():
        briefs, report, worked = [], '', False
        for p in files:
            with open(p, 'rb') as f:
                for r in map(json.loads, f):
                    content = (r.get('message') or {}).get('content')
                    if r.get('type') == 'user' and not worked and not r.get('isMeta') and 'tool_result' not in str([b.get('type') for b in content if isinstance(b, dict)] if isinstance(content, list) else ''):
                        briefs.append(text_of(content))
                    elif r.get('type') == 'assistant':
                        for b in content or []:
                            given = b.get('input') or {}
                            if b.get('type') == 'text' and b['text'].strip():
                                report = b['text']
                            elif b.get('name') == 'SubagentHandback':
                                report = given.get('message') or ''
                            elif b.get('name') == 'StructuredOutput':
                                report = json.dumps(given, ensure_ascii=False, indent=1)
                        worked = worked or any(b.get('type') == 'tool_use' and b.get('name') not in ('Agent', 'Task') or b.get('type') == 'text' for b in content or [])
        yield one, '\n\n'.join(briefs), report


# ---- what the coordinator had in hand ----

def in_hand(context, until, found=()):
    """What stood in a context at a moment: (the row, how it came, what it is), in order of time. A text that was read
    stays until the context closes; the harness can drop old results in a very full one."""
    saved = {r['saved']: r for c in found or [context] for r in c if r.get('saved')}
    for r in context:
        if clock(r) > until:
            continue
        if r['kind'] == 'given':
            for n, path in enumerate(r.get('paths') or [r['text']]):
                yield r, 'given by the harness', path + (', %d characters' % (r.get('sizes') or [r['size']])[min(n, len(r.get('sizes') or [0]) - 1)])
        elif r['kind'] == 'call' and not r.get('failed'):
            things, unread = touched.touches(r)
            for x in things:
                if x['how'] in ('read', 'loaded', 'searched', 'named'):
                    what = x.get('path') or '"%s" in %s' % (x['words'], ', '.join(x['places']))
                    if x.get('path') in saved:      # a result that the harness had put into a file
                        what = 'the saved result of %s (%s)' % (saved[x['path']]['id'], saved[x['path']]['text'])
                    yield r, x['how'], what + (' at ' + x['at'] if 'at' in x else '') + (', ' + x['range'] if 'range' in x else '') + (', only its start shown' if r.get('cut') and name_of(r) == 'Bash' else '')
            if unread:
                yield r, 'not understood', '; '.join(unread)
        if r.get('entries'):
            yield r, 'came back', ' '.join(r['entries'].split())
        if r.get('cites') and r['kind'] in ('call', 'report'):
            yield r, 'mentioned', r['cites']


def name_of(r):
    return r.get('tool')


def share(what, base=None):
    """A context, or a stretch ID..ID of one, for a reader who is not to know its date, model, effort or size: the text, and
    the words in it that tell them all the same."""
    a, _, b = what.partition('..')
    c, row = locate(a, base)
    b = b and locate(b, base)
    if b and b[0][0]['id'] != c[0]['id']:
        raise SystemExit('workbench.py: %s is not one stretch of one context' % what)
    a, b = row['id'], b and b[1]['id']
    rows = [r for r in c if r['kind'] not in ROWS]
    ids = [r['id'] for r in rows]
    if not has_ended(c, base):
            raise SystemExit('workbench.py: the context %s has not ended, so a share of it would change' % a)
    first, last = (0, len(rows)) if row['kind'] == 'context' and not b else (ids.index(a), (len(ids) - ids[::-1].index(b)) if b else ids.index(a) + 1)
    text = view([c], rows=rows[first:last], blind=c[0]['ts'])
    told = re.findall(r'\b(?:Opus|Fable|Sonnet|Haiku)(?: \d(?:\.\d)?)?\b|\b20\d\d-\d\d-\d\d\b|\bxhigh\b|\b\d{2,3}K tokens\b', text)
    return text, collections.Counter(told)


def has_ended(c, base=None):
    return max(load(START, 'now', c[0]['session'], base, before=True), key=lambda x: x[0]['ts'])[0]['id'] != c[0]['id'] if base else \
        max(load('now', 'now', c[0]['session'], before=True), key=lambda x: x[0]['ts'])[0]['id'] != c[0]['id']


def file_at(path, t):
    """A file of the repository as main held it at a time, and the commit."""
    top = git('rev-parse', '--show-toplevel').stdout.decode().strip()
    commit = git('rev-list', '-1', '--first-parent', '--before=' + span(t)[0], 'main').stdout.decode().strip()
    return commit, git('-C', top, 'show', '%s:%s' % (commit, path)).stdout.decode('utf-8', 'replace')


# ---- the text, a view of the base ----

def k(n):
    return '?' if n is None else '%.1fM' % (n / 1e6) if abs(n) >= 1e6 else '%dK' % round(n / 1000)


def stamp(ts):
    return ts[:19].replace('T', ' ') + 'Z'


def took(n):
    return '%dh%02dm' % (n // 3600, n % 3600 // 60) if n >= 3600 else '%dm%02ds' % (n // 60, n % 60) if n >= 60 else '%ds' % n


def state_line(s):
    return 'context %s, %s after it opened; %s spent since then; %d messages of the curator\'s and %d turns before; %s at %s' % (
        k(s['full']), took(max(0, seconds(s['now']) - seconds(s['opened']))), k(s['spent']), s['messages'], s['turns'], s['model'] or '?', s['effort'] or '?')


def head(r, blind=None):
    """The head line of a row; blind: the time from which its own is counted."""
    page, how = r.get('via') == 'page', []
    if page:
        how.append('page ' + r['thread'])
    elif r['kind'] == 'curator':
        how.append(r['via'])
    elif r['kind'] == 'coordinator':
        how += ['interim'] * (not r['final']) + ['after notice'] * (r['after'] == 'notice')
    if r['kind'] == 'curator' and seconds(r['read']) - seconds(r['ts']) >= 5:
        how.append('read ' + stamp(r['read'])[0 if r['read'][:10] != r['ts'][:10] else 11:])
    if r['kind'] == 'curator' and r.get('page'):
        how.append('at ' + r['page'])
    if blind:
        return ' '.join(filter(None, ('§', r['kind'], r['id'], '+' + took(max(0, seconds(r['ts']) - seconds(blind))), ', '.join(x for x in how if not x.startswith('read ')))))
    return ' '.join(filter(None, ('§', r['kind'], r['id'],
                                  stamp(r['ts']), ', '.join(how))))


def doing(block, calls):
    """What a block of tool calls was: how long it took and its calls by tool, and what each call was for."""
    said = []
    for c in calls:
        marks = [c.get('failed'), k(c['size']) + ' result' if c.get('size', 0) >= LARGE else None]
        what = (dict(Agent='Agent %s: ' % c.get('worker')).get(c['tool'], '') + c['text']) + ''.join(' [%s]' % m for m in marks if m)
        if said and said[-1][0] == what:
            said[-1][1] += 1
        else:
            said.append([what, 1])
    end = max(seconds(c['ts']) + c.get('took', 0) for c in calls)
    return '%s, %d call%s (%s)' % (took(end - seconds(block['ts'])), len(calls), 's' * (len(calls) > 1),
                                   ', '.join('%s %d' % t for t in collections.Counter(c['tool'] for c in calls).most_common())
                                   ), [w + (' x%d' % n if n > 1 else '') for w, n in said]


def work(block, calls, grew, blind=None):
    """One line for a block of tool calls."""
    much, said = doing(block, calls)
    return '%s %s%s: %s' % (head(block, blind), much, ', context %+dK' % round(grew / 1000) if grew is not None and not blind else '', '; '.join(said))


def marked(text, lines=False):
    """Words as Markdown that GitHub shows whole: "<" stays a character outside code, a fence ends with its message, and
    with lines each line stays one."""
    out, fence = [], ''
    for x in text.split('\n'):
        mark = re.match(r' {0,3}(```+|~~~+)', x)
        if mark and not fence:
            fence = mark.group(1)
        elif fence:
            fence = '' if mark and mark.group(1).startswith(fence) and x.strip() == mark.group(1) else fence
        else:
            x = ''.join(y if n % 2 else y.replace('<', '&lt;') for n, y in enumerate(re.split(r'(`+[^`]+`+)', x))) + '  ' * lines
        out.append(x)
    return '\n'.join(out + [fence] * bool(fence))


def page(context):
    """One context as a page for GitHub, to be read on a phone: each message under a heading, the work folded."""
    calls, out, day = collections.defaultdict(list), [], ''
    for r in context:
        if r['kind'] == 'call':
            calls[r['block']].append(r)
    for r in sorted((r for r in context if r['kind'] not in ROWS), key=lambda r: r['ts']):
        kind, one, date, time, how = (head(r).split(' ', 5) + [''])[1:6]
        if r.get('text') == '.' and kind == 'coordinator' or kind == 'work' and not calls[one]:
            continue
        if date != day:
            day = date
            out.append('## ' + day)
        name = '<a id="%s"></a>%s %s' % (one, kind, time)
        if kind == 'work':
            much, said = doing(r, calls[one])
            out.append('<details><summary>%s %s</summary>\n\n%s\n\n</details>' % (name, much, '\n'.join('- ' + marked(x) for x in said)))
        elif kind in ('curator', 'coordinator'):
            out.append('%s %s <sub>%s</sub>' % ('###' if kind == 'curator' else '####', name, marked(', '.join(filter(None, (one, how))))))
            out.append(marked(r['text'], kind == 'curator'))
        else:
            how = {'context': 'of session %s, opened by ' % r.get('session')}.get(kind, 'from %s: ' % r['worker'] if r.get('worker') else '')
            out.append('<sub>%s %s</sub>' % (name, marked(how + squash(r['text']))))
    return '\n\n'.join(out) + '\n'


def chosen(rows, hits, before=0, after=0):
    """The hits with their neighbours; None where rows are skipped."""
    places = {id(r): n for n, r in enumerate(rows)}
    wanted = sorted({m for h in hits for m in range(max(0, places[id(h)] - before), min(len(rows), places[id(h)] + after + 1))})
    out = []
    for n, m in enumerate(wanted):
        if n and wanted[n - 1] != m - 1 and (before or after):
            out.append(None)
        out.append(rows[m])
    return out


def short(text):
    lines = [x for x in text.split('\n') if x.strip()] or ['']
    first, last = lines[0][:140], lines[-1][-60:] if len(lines) > 1 else ''
    return first + (' [...] ' + last if last else '…' if len(lines[0]) > 140 else '')


def view(found, a=None, b=None, states_too=False, rows=None, blind=None, brief=False):
    """The contexts as text: the rows from a to b, or those given. states_too: with the state at each message of the
    curator's and what each block of work added to the context. brief: one line for each row. blind: a time from which
    every other is counted; no date, model, effort or size of the context stands in the script's lines then."""
    a, b = span(a, b) if a else ('', '9')
    calls, grew, moment = collections.defaultdict(list), {}, {}
    for c in found:
        answers = [r for r in c if r['kind'] == 'answer']
        place = {r['id']: n for n, r in enumerate(answers)}
        for r in c:
            if r['kind'] == 'call':
                calls[r['block']].append(r)
        for r in c if states_too else ():
            if r['kind'] == 'work' and calls[r['id']]:
                x, y = place.get(calls[r['id']][0]['answer']), place.get(calls[r['id']][-1]['answer'], len(answers)) + 1
                if x is not None and y < len(answers):
                    grew[r['id']] = size(answers[y]) - size(answers[x])
        if states_too:
            moment.update({r['id']: state_line(dict(s, now=clock(r))) for r, s in states(c) if r['kind'] == 'curator'})
    rows = sorted((r for c in found for r in c if r['kind'] not in ROWS and a <= r['ts'] <= b), key=lambda r: r['ts']) if rows is None else rows
    out = []
    for r in rows:
        kind = r and r['kind']
        if r is None:
            out.append('--')
        elif kind == 'work':
            if calls[r['id']]:
                line = work(r, calls[r['id']], grew.get(r['id']), blind)
                out.append(short(line) if brief else line)
        elif kind == 'call':
            i = r.get('input') or {}
            out.append('%s %s: %s | %s' % (head(r, blind), r['tool'], r['text'], squash(str(i.get('command') or next(iter(i.values()), '')))[:400]))
        elif kind == 'context':
            out.append('%s opened by %s' % (head(r, blind), r['text']) if blind else '%s of session %s, opened by %s' % (head(r), r['session'], r['text']))
        elif kind in ('report', 'notice', 'event'):
            if blind and kind == 'event' and r['text'].startswith('/'):
                continue
            out.append(head(r, blind) + (' from %s:' % r['worker'] if r.get('worker') else '') + ' ' + r['text'])
        elif kind in ('curator', 'brief') or r['text'] != '.':
            out.append(('\n' if kind == 'curator' and not brief else '') + head(r, blind) + (' ' + short(r['text']) if brief else ''))
            if r['id'] in moment:
                out.append('§ state ' + moment[r['id']])
            if not brief:
                out.append(re.sub(r'^§', ' §', r['text'], flags=re.M))
    return '\n'.join(out).strip('\n') + '\n' if out else ''


def is_call(row, patterns):
    """Whether a call fits one of the patterns, in the form of Claude Code's permissions: Edit, Bash(git commit*), Read(*.md)."""
    i = row.get('input') or {}
    texts = [re.sub(r'^/home/user/fortress/', '', str(y)) for y in i.values()]
    if row['tool'] == 'Bash':
        texts += [x.strip() for x in re.split(r'[;&|\n]+', i.get('command') or '')]
    for tool, _, inner in re.findall(r'([\w*]+)(\(((?:[^()]|\([^()]*\))*)\))?', patterns):
        if fnmatch.fnmatchcase(row['tool'], tool) and (not inner or any(fnmatch.fnmatchcase(x, inner.replace(':*', '*')) for x in texts)):
            return True
    return False


def overview(found):
    """What there is, and the call that shows each part."""
    c = found[-1]
    count = collections.Counter(r['kind'] for x in found for r in x)
    return '\n'.join([
        '%d contexts from %s to %s, in %d sessions' % (len(found), stamp(found[0][0]['ts']), stamp(max(map(clock, c))), len({x[0]['session'] for x in found})),
        '  %d messages of the curator\'s     --who curator' % count['curator'],
        '  %d texts of the coordinator\'s    --who coordinator; --final for those that ended a turn' % count['coordinator'],
        '  %d blocks of work, %d calls       --calls "Bash(git commit*)"' % (count['work'], count['call']),
        '  %d reports, %d notices, %d events' % (count['report'], count['notice'], count['event']),
        'The current context: %s, since %s     workbench.py %s, or --at now' % (c[0]['id'], stamp(c[0]['ts']), c[0]['id']),
        'Its last messages     --last 5', '--help shows every call.']) + '\n'


# ---- marks ----

MARK = dict(id=str, kind=str, made=str, at=list, to=list, values=dict, by=str, brief=str, over=str)
RECORD = {'F': ('FACTS', 'FACTS-history'), 'P': ('POSITIONS', 'POSITIONS-history'), 'R': ('../fortress-gap-ledger', '../fortress-gap-ledger-history')}


def check(paths, base=None):
    """The faults of the marks in these files, one line each: a missing or unknown field, a ref that does not resolve,
    words that do not stand there, an id that comes twice."""
    found = load(START, 'now', base=base)
    talk, rows, order, runs = {}, collections.defaultdict(set), {}, set()
    for c in found:
        for n, x in enumerate(c):
            rows[x['kind']].add(x['id'])
            if x['kind'] not in ROWS:
                talk[x['id']] = x
                order[x['id']] = c[0]['id'], n
    people = {x['id'] for x in workers(START, 'now', base)} if base else set()
    runs = {x.get('run') for x in workers(START, 'now', base)} if base else set()
    marks, faults = [], []
    for path in paths:
        with open(path) as f:
            for n, line in enumerate(f, 1):
                try:
                    marks.append(('%s:%d' % (path, n), json.loads(line)))
                except ValueError as e:
                    faults.append('%s:%d is no JSON: %s' % (path, n, e))
    ids = collections.Counter(m.get('id') for _, m in marks)

    def there(ref):
        head_, _, rest = ref.partition(':')
        ends = ref.split('..')
        if all(re.fullmatch(ID, x) for x in ends) and len(ends) < 3:
            return all(x in talk for x in ends) and (len(ends) == 1 or order[ends[0]][0] == order[ends[1]][0] and order[ends[0]] <= order[ends[1]])
        if head_ in ('call', 'answer'):
            return rest in rows[head_]
        if head_ in ('worker', 'run'):
            return rest in (people if head_ == 'worker' else runs) or not base and bool(rest)
        if head_ == 'commit':
            return not git('cat-file', '-e', rest + '^{commit}').returncode
        if head_ == 'mark':
            return rest in ids
        if head_ == 'file':
            name, _, heading = rest.partition('#')
            name, _, commit = name.rpartition('@')
            text = git('show', '%s:%s' % (commit, name))
            return not text.returncode and (not heading or re.search(r'^#+ ' + re.escape(heading) + r'\s*$', text.stdout.decode('utf-8', 'replace'), re.M) is not None)
        m = re.fullmatch(r'([FPR])-(\d+)', ref)
        if m:
            row = r'\| %s \|' % m.group(2) if m.group(1) == 'R' else r'\b%s\b' % ref
            return any(not git('grep', '-qE', row, 'main', '--', ':/explorations/coordinator/%s.md' % x if '..' not in x else ':/explorations/%s.md' % x[3:]).returncode for x in RECORD[m.group(1)])
        return False
    for where, m in marks:
        bad = ['no ' + x for x in ('id', 'kind', 'made', 'at', 'by', 'brief') if not m.get(x)]
        bad += ['%s is unknown or of the wrong type' % x for x, y in m.items() if x not in MARK or y is not None and not isinstance(y, MARK[x])]
        bad += ['the id comes twice'] * (ids[m.get('id')] > 1)
        if m.get('over') and m['over'] not in ids:
            bad.append('over names no mark in these files: %s' % m['over'])
        if m.get('made') and not re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z', m['made']):
            bad.append('made is no UTC time: %s' % m['made'])
        for point in (m.get('at') or []) + (m.get('to') or []):
            ref = point.get('ref') or ''
            if not there(ref):
                bad.append('the ref does not resolve: %s' % ref)
                continue
            row, words = talk.get(ref) or {}, point.get('words')
            if words and row.get('kind') not in ('curator', 'coordinator'):
                bad.append('words belong to a message only: %s' % ref)
            elif words and row['text'].count(words) < (point.get('nth') or 1):
                bad.append('the words do not stand in %s: %s' % (ref, words[:60]))
            if point.get('ts') and row and point['ts'][:19] != row['ts'][:19]:
                bad.append('%s was at %s, not %s' % (ref, stamp(row['ts']), point['ts']))
        faults += ['%s %s: %s' % (where, m.get('id'), x) for x in bad]
    return len(marks), faults


# ---- the raw records ----

def records_from(one):
    """The raw record of an ID and those after it in its file: (the file, the line's number, the record)."""
    if not is_id(one):
        raise SystemExit('workbench.py: an ID is eight digits or more, such as 1a2b3c4d or 1a2b3c4d-5e6f, not ' + one)
    start = one.partition('.')[0]
    for s in sorted(all_sources(), key=lambda s: -s.changed):
        found = False
        for n, line in enumerate(s.lines(), 1):
            if found or start.encode() in line:
                r = json.loads(line)
                found = found or (r.get('uuid') or '').startswith(start) or ('"id":"' + start).encode() in line      # a page's comment
                if found:
                    yield s, n, r
        if found:
            return


def raw(one, more, limit):
    """Print the raw record of an ID, and the records after it: every long string is cut."""
    n = -1
    for n, (s, line, r) in enumerate(records_from(one)):
        if n > more or limit <= 0:
            break
        text = json.dumps(cut(r, max(200, limit // 10)), ensure_ascii=False, indent=1)
        print('--- %s, line %d\n%s' % (s.path or '%s:%s' % (s.ref, s.name), line, text if len(text) <= limit else text[:limit] + '\n(cut: --limit N shows more)'))
        limit -= len(text)
    if n < 0:
        print('%s: no record in the transcripts that this clone holds' % one)


def cut(v, size):
    if isinstance(v, str):
        return v if len(v) <= size else '%s… (%d characters more)' % (v[:size], len(v) - size)
    if isinstance(v, dict):
        return {x: cut(y, size) for x, y in v.items()}
    return [cut(y, size) for y in v] if isinstance(v, list) else v


# ---- the files of the base ----

def read_rows(path):
    with open(path, newline='\n') as f:
        return [json.loads(x) for x in f]


def read_context(path):
    """One context from its file in conversation/ and the file of the same name in calls/."""
    beside = path.replace('/conversation/', '/calls/')
    rows = read_rows(path)
    return rows[:1] + sorted(rows[1:] + (read_rows(beside) if beside != path and os.path.exists(beside) else []), key=lambda r: (r['ts'], r['kind'] != 'answer'))


def put(path, rows):
    """Write the rows, or a text, if they differ from the file. Says whether they did."""
    data = (rows if isinstance(rows, str) else ''.join(
        json.dumps({x: y for x, y in r.items() if y is not None}, ensure_ascii=False) + '\n' for r in rows)).encode('utf-8', 'replace')
    if os.path.exists(path):
        with open(path, 'rb') as f:
            if f.read() == data:
                return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'wb') as f:
        f.write(data)
    os.replace(path + '.tmp', path)
    return True


@functools.lru_cache(None)
def ids_in(out, name):
    """The IDs of a stored context's rows."""
    found = set()
    for path in ('%s/%s/%s.jsonl' % (out, x, name) for x in ('conversation', 'calls')):
        if os.path.exists(path):
            with open(path) as f:
                found.update(re.findall(r'^\{"id": "([0-9a-f-]+)', f.read(), re.M))
    return found


def sessions_list(files, out):
    """The coordinating sessions with their transcripts, and what was left out of them. A transcript's type is read once."""
    path = out + '/sessions.json'
    old = json.load(open(path)) if os.path.exists(path) else dict(sessions={}, left_out=[])
    known = {t for ts in old['sessions'].values() for t in ts}
    new = {s.id for s in files} - known
    for s in coordinating([s for s in files if s.id in new or s.cloud and s.changed]) if any(s.id in new and (s.cloud or b'"kind":"human"' in s.head) for s in files) else ():
        ts = old['sessions'].setdefault(s.session, [])
        old['sessions'][s.session] = sorted(set(ts) | {s.id})
    old['left_out'] = [dict(session=next((x for x in old['sessions'] if x.startswith(k)), k), before=t, reason='runs of the blinded microGPT experiments, which the curator started in this session')
                       for k, t in COORDINATES_FROM.items()]
    return json.dumps(old, indent=1, sort_keys=True)


def write(root, projects=None):
    """Bring root/workbench up to date from the backup in root/projects."""
    out, mark, projects = os.path.join(root, 'workbench'), os.path.join(root, '.backup.workbench'), projects or os.path.join(root, 'projects')
    began, talk = datetime.datetime.now().timestamp(), os.path.join(out, 'conversation')
    for p in glob.glob(out + '/*/*.tmp') + glob.glob(out + '/*.tmp'):       # of a run that was stopped
        os.remove(p)
    old = sorted(os.path.basename(p)[:-6] for p in glob.glob(talk + '/*.jsonl'))
    since = os.path.getmtime(mark) if old and os.path.exists(mark) else 0
    last = {name.split('.')[1]: name for name in old}       # each session's last context: only it can still change
    minute = {s: name[:13] + ':' + name[14:16] for s, name in last.items()}
    files = folder(os.path.join(projects, PROJECT))
    changed = {s.id for s in files if s.changed >= since}
    newest = seconds(max(minute.values()) + ':00Z') if old else 0
    files = coordinating([s for s in files if s.cloud or s.changed >= newest]) + ([] if any(x.startswith('bdff267d') for x in last) else branch(FIRST))
    own = {s.id for s in files}
    wanted = {s.session for s in files if s.id in changed or not s.path}
    files = [s for s in files if s.session in wanted and s.last >= minute.get(short_id(s.session), '')]
    seen = set()
    for name in old if files else ():       # a comment stands in the context that read it first
        if name not in last.values():
            with open('%s/%s.jsonl' % (talk, name)) as f:
                seen |= {(r['ts'], r['kind'] == 'coordinator', r['text'][:40])
                         for r in map(json.loads, (x for x in f if '"via": "page"' in x))}
    wrote = []
    for session, events in read_files(files, seen).items():
        parts, go_on = contexts(events, session), last.get(short_id(session))
        while go_on and parts and parts[0][0]['id'] != go_on.split('.')[2]:
            parts.pop(0)
        if go_on and not parts:
            raise SystemExit('workbench: the context %s is no longer in the transcripts; nothing written' % go_on)
        for c in parts:
            name = '%s.%s.%s.jsonl' % (c[0]['ts'][:16].replace(':', '-'), short_id(session), c[0]['id'])
            for other in old:       # a finished context is not read again, but its rows stand there
                same = {r['id'].partition('.')[0] for r in c} & ids_in(out, other) if other + '.jsonl' != name else ()
                if same:
                    raise SystemExit('workbench.py: two records share an ID, in %s and %s: %s; nothing written' % (other, name, ', '.join(sorted(same)[:5])))
            for path, rows in (('conversation/' + name, [r for r in c if r['kind'] not in ROWS]), ('calls/' + name, [r for r in c if r['kind'] in ROWS]),
                               ('conversation/' + name[:-1 - len('jsonl')] + '.md', page(c))):
                if put(os.path.join(out, path), rows):
                    wrote.append(path)
    if put(out + '/sessions.json', sessions_list([s for s in folder(os.path.join(projects, PROJECT)) if s.id in changed or s.cloud] + ([] if old else branch(FIRST)), out) + '\n'):
        wrote.append('sessions.json')
    days = collections.defaultdict(dict)
    for (where, name), paths in worker_files(projects, since).items():
        row = worker_row(where, name, paths) if not (where == PROJECT and name in own) else None
        if row:
            days[row['start'][:10]][row.get('folder'), row['id']] = row
    for day, rows in days.items():
        path = '%s/workers/%s.jsonl' % (out, day)
        rows = {**{(r.get('folder'), r['id']): r for r in (read_rows(path) if os.path.exists(path) else [])}, **rows}
        if put(path, sorted(rows.values(), key=lambda r: (r['start'], r['id']))):
            wrote.append('workers/' + day)
    with open(mark, 'w'):
        os.utime(mark, (began, began))
    print('workbench: ' + ('wrote ' + (', '.join(sorted(wrote)) if len(wrote) < 9 else '%d files' % len(wrote)) if wrote else 'no change'))


def table(rows, by=None):
    """The sums as lines: days and contexts in order of time, the others by what they cost."""
    show = {**{x: k for x in TOKENS + ('characters',)}, 'grown': lambda n: '+' + k(n), 'seconds': took}
    for key, c in sorted(rows.items(), key=lambda x: x[0] if by in ('day', 'context') else -(x[1]['written'] or x[1]['grown'] or x[1]['calls'])):
        print('%s: %s' % (key, ', '.join('%s %s' % ({'grown': 'context', 'seconds': 'time'}.get(x, x), show.get(x, str)(c[x])) for x in (
            'messages', 'turns', 'answers', 'calls', 'failed', 'workers', *TOKENS, 'characters', 'grown', 'seconds') if c[x])))


# What each command takes besides what it looks at; anything else beside it is refused, since it would do nothing.
SHOWN = {'who', 'grep', 'calls', 'final', 'last', 'first', 'around', 'after', 'before', 'short', 'state', 'session', 'base'}
TAKES = dict(at={'session', 'base'}, sum={'by', 'session', 'base'}, rows={'session', 'base'}, workers={'session', 'base'}, raw={'next', 'limit'},
             share={'base'}, check={'base'}, hand={'grep', 'session', 'base'}, brief=set(), report=set(), file_at=set(), write=set(),
             inside=SHOWN - {'session', 'base'}, read=SHOWN - {'session', 'base'})
FILTERS = ('who', 'grep', 'calls', 'final')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, usage='workbench.py [COMMAND] [TIME [TIME] | ID | ID..ID | FILE] [OPTIONS]')
    p.format_help = lambda: __doc__     # argparse's own list of the options would name them without a word on them
    p.add_argument('what', nargs='*')
    for name in TAKES:
        p.add_argument('--' + name.replace('_', '-'), action='store_true')
    p.add_argument('--by', choices=('tool', 'model', 'context', 'day', 'worker'))
    p.add_argument('--who', choices=('curator', 'coordinator'))
    for name, meta in (('--grep', 'REGEX'), ('--calls', 'PATTERNS'), ('--session', 'ID'), ('--base', 'DIR')):
        p.add_argument(name, metavar=meta)
    for name in ('--final', '--short', '--state'):
        p.add_argument(name, action='store_true')
    for flags in (('--last',), ('--first',), ('-C', '--around'), ('-A', '--after'), ('-B', '--before'), ('--next',), ('--limit',)):
        p.add_argument(*flags, type=int, metavar='N')
    o = p.parse_args()
    given = {x for x, y in vars(o).items() if y not in (None, False, []) and x != 'what'}
    commands = sorted(given & set(TAKES))
    if len(commands) > 1:
        p.error('give one command: --' + ' or --'.join(commands))
    command = commands[0] if commands else None
    idle = given - {command} - (TAKES[command] if command else SHOWN)
    if idle:
        p.error('%s does nothing with %s' % (', '.join('--' + x for x in sorted(idle)), '--' + command.replace('_', '-') if command else 'the text'))
    if o.calls and (o.who or o.grep or o.final):
        p.error('--calls shows calls, --who, --grep and --final show messages: give one of the two')
    if o.last and o.first:
        p.error('give --last or --first')
    if o.who == 'curator' and o.final:
        p.error('--final is about the coordinator\'s texts, --who curator leaves them out')
    os.nice(10)
    base = False if o.base == 'none' else o.base
    if command and not o.what:
        p.error('--%s needs a TIME, an ID or a FILE' % command.replace('_', '-'))
    if o.write:
        return write(o.what[0])
    if o.raw:
        for one in o.what:
            raw(one, o.next or 0, o.limit or 20000)
    elif o.share:
        for x in o.what:
            text, told = share(x, base)
            sys.stdout.write(text)
            say('the words themselves tell: ' + ', '.join('%s x%d' % t for t in told.most_common(12)) if told else 'no model, effort or date in the words')
    elif o.check:
        n, faults = check(o.what, base)
        print('\n'.join(faults + ['%d marks, %d faults' % (n, len(faults))]))
        sys.exit(bool(faults))
    elif o.file_at:
        if len(o.what) != 2:
            p.error('--file-at PATH TIME')
        commit, text = file_at(*o.what)
        say('main stood at %s then' % commit[:10])
        sys.stdout.write(text)
    elif o.brief or o.report:
        for x in o.what:
            for one, brief, report in brief_and_report(x):
                print('§ %s of %s\n%s\n' % ('brief' if o.brief else 'report', one, brief if o.brief else report))
    elif o.at or o.hand:
        for x in o.what:
            if is_id(x):
                c, row = locate(x, base)
                found, moment = [c], clock(row)
            else:
                found, row, moment = load(x, x, o.session or '', base, before=True), x, span(x)[0]
            if o.at:
                s = state_at(found, row)
                print('%s: %s' % (x, 'at %s, %s' % (stamp(s['now']), state_line(s)) if s else 'nothing before it'))
            for r, how, what in in_hand(max((c for c in found if c[0]['ts'] <= moment), key=lambda c: c[0]['ts'], default=[]), moment) if o.hand else ():
                if not o.grep or re.search(o.grep, what, re.I):
                    print('%s %s %s %s' % (r['id'], stamp(clock(r)), how, what[:1500]))
    else:
        show(p, o, command, base)


def is_id(x):
    return bool(re.fullmatch(r'[0-9a-f]{8}[0-9a-f-]*(\.\d+)?', x)) and not re.match(r'\d{4}-', x)


def show(p, o, command, base):
    """The commands that take a span: the text, the rows, the sums, the workers."""
    a = b = hits = None
    if o.read:
        found = [read_context(x if '/' in x else './' + x) for x in o.what]
    elif o.inside:
        found = [c for x in o.what for c in inside(x)]
    elif o.what and is_id(o.what[0].partition('..')[0]):
        if len(o.what) > 1:
            p.error('give one ID, or ID..ID')
        first, _, last = o.what[0].partition('..')
        c, row = locate(first, base)
        end = locate(last, base) if last else (c, row)
        if end[0][0]['id'] != c[0]['id']:
            p.error('the two IDs stand in two contexts')
        found, rows = [c], [r for r in c if r['kind'] not in ROWS]
        row, end = (next((r for r in rows if r['id'] == x.get('block', x['id']) and r['kind'] == ('work' if x['kind'] == 'call' else x['kind'])), None) for x in (row, end[1]))
        hits = rows if row['kind'] == 'context' and not last else rows[rows.index(row):rows.index(end) + 1]
        a, b = min(r['ts'] for r in c)[:19], max(map(clock, c))[:19]        # a message can have been sent before its context opened
    else:
        if len(o.what) > 2:
            p.error('give FROM and TO, no more')
        a, b = (o.what + o.what)[:2] if len(o.what) == 1 else o.what or (START, 'now')
        found = load(a, b, o.session or '', base)
    if not found:
        raise SystemExit('workbench.py: nothing there')
    if not o.what and not vars(o)['grep'] and not (o.who or o.calls or o.final or o.last or o.first or o.state):
        return sys.stdout.write(overview(found))
    if o.workers or o.by == 'worker':
        rows = workers(a, b, base or (os.path.join(BACKUP, 'workbench') if base is None and stored(os.path.join(BACKUP, 'workbench')) else None), found)
        if o.workers:
            for r in rows:
                print(json.dumps(r, ensure_ascii=False))
            return
        by = collections.defaultdict(collections.Counter)
        for r in rows:
            by['%s, %s at %s' % (r['type'], r['model'], r.get('effort'))].update(workers=1, answers=r['answers'], calls=r['calls'], **{x: r[x] for x in TOKENS})
        return table(by)
    if o.sum:
        return table(sums(found, a, b, o.by), o.by)
    if o.rows:
        for r in between(found, a, b):
            print(json.dumps(r, ensure_ascii=False))
        return
    kinds = [r for r in (between(found, a, b) if a else [r for c in found for r in c]) if r['kind'] == 'call' or r['kind'] not in ROWS]
    rows = [r for r in kinds if (r['kind'] not in ('work', 'call') if o.calls else r['kind'] != 'call')] + ([r for r in kinds if r['kind'] == 'call'] if o.calls else [])
    rows.sort(key=lambda r: r['ts'])
    hits = [r for r in rows if hits is None or any(r is h for h in hits) or o.calls and r.get('block') in {h['id'] for h in hits}]
    if o.calls:
        hits = [r for r in hits if r['kind'] == 'call' and is_call(r, o.calls)]
    elif o.who or o.grep:
        hits = [r for r in hits if r['kind'] in ('curator', 'coordinator') and o.who in (None, r['kind']) and (not o.grep or re.search(o.grep, r['text'], re.I))]
    if o.final:
        hits = [r for r in hits if r.get('final', True)]
    if o.last or o.first:
        messages = hits if o.calls or o.who or o.grep else [r for r in hits if r['kind'] in ('curator', 'coordinator')]
        messages = messages[-o.last:] if o.last else messages[:o.first]
        hits = messages if messages and (o.calls or o.who or o.grep) else [r for r in hits if messages and messages[0]['ts'] <= r['ts'] <= messages[-1]['ts']]
    sys.stdout.write(view(found, rows=chosen(rows, hits, o.before or o.around or 0, o.after or o.around or 0), states_too=o.state, brief=o.short))
    say('shown: ' + (', '.join('%d %s' % (n, x) for x, n in collections.Counter({'curator': 'messages of the curator\'s', 'coordinator': 'texts of the coordinator\'s'}.get(r['kind'], r['kind']) for r in hits).most_common()) or 'nothing'))


if __name__ == '__main__':
    sys.stdout.reconfigure(errors='replace')
    try:
        main()
    except BrokenPipeError:
        os.dup2(os.open(os.devnull, os.O_WRONLY), 1)
