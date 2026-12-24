"""lenses.py: stage 2 of the workbench. A lens is a folder beside conversation/, with a file of the same name for each part
that it says something about. This file holds what all lenses share, and makes the four that a script makes. The commands
are workbench.py's: --put, --check, --stale, --dates and --write.

The first line of a lens's file says what it is. "on" holds the lenses that it was built on, each with the first twelve
digits of git's hash of its file for this part, so that a lens whose ground has changed can be found:

  {"lens": "files", "of": "fe616d40-…", "part": "comp-6359723c-6400", "on": {"conversation": "9c1f…"}, "by": "lenses.py@…",
   "made": "2026-12-24T12:40Z"}

Every other line starts with the ID of the record that it is about: {"id": "631d76d4-0faf", …}; "to" where it is about a
stretch, both ends in it; "words" where it is about some words of a message, with "nth" if they stand there more than once;
"about" with the IDs of other records, in any transcript.

A lens is permanent if workbench/.gitignore names it, else on trial: on this machine only, out of the backup. A script's
lens that is permanent is made anew after each backup; a model's never, and a part that has not ended gets none.

  files    a line for each load: a moment at which a file's text came into the context, read off the calls in the raw
           transcript. id, timestamp, file, version (git's hash of the text), at (a commit that was asked for), tree (the worktree,
           where it lay in another one; "fortress" where the main tree's text was not yet on main), how (read; loaded, a
           skill or a part of one; given, by the harness; searched, where the hits brought lines of the file), part (the
           lines that came, if not all; "filtered" where a pipe cut them further), cut (the harness showed only the start
           of what came back), words (those searched), entries (the entries of the record that came back whole) and
           entries_cut (those that did not). A file that was only listed, named or written has no line. Of a call that
           ran a script or an inline program, whose files its command does not show, the line has "file": null and
           "how": "program": the call's description, in the conversation, says what it was to achieve
  commits  the commits that a message, or a call's description, names: id, hash (as it is written there), commit (all its
           forty digits). Git knows each of them; whether it is the team's or ours, and when it was made, git says too
  runs     which Workflow run was which climb batch: id (of the call that launched it), runId, kind (batch, landing), name
  workers  the sums of each worker, under the part in which it, or the first agent of its run, started: id (of the call that
           launched it, null where that is not known), agentId, or sessionId of a headless session with its folder; from the
           harness's notes agentType ("fork" is a clone of the coordinator), description, workflowPhase, runId; model and
           effort of its last answer; usage, the four numbers of all its answers together; start, end, answers, calls;
           first and last (the size of the context at its first and last answer), spent_first and spent_most (new input of
           the first answer and of the largest), output_last
"""
import bisect
import collections
import datetime
import fcntl
import functools
import glob
import hashlib
import itertools
import json
import mmap
import os
import re
import subprocess
import sys

import conversation
import touched
from conversation import iso, origin, seconds, text_of
from rows import rows_of, short_id

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = '-home-user-fortress'
FIRST = 'origin/transcripts'       # the branch of the first container's session
ID = r'[0-9a-f]{8}-[0-9a-f]{4}(\.\d+)?'
STAMP = re.compile(rb'"timestamp":"(\d{4}-\d\d-\d\dT[\d:.]+Z)"')
RECORD = dict(F='explorations/coordinator/FACTS.md', P='explorations/coordinator/POSITIONS.md', R='explorations/fortress-gap-ledger.md',
              Q='explorations/coordinator/review-queue.md')
SCRIPTS = ('conversation', 'files', 'commits', 'runs', 'workers')
PROGRAM = re.compile(r'python[\d.]*|node|perl|jq|pdftotext|bash|sh|syntax')
NO_TEXT = re.compile(r'[\w.-]*(?:test|gate|junit|harness|build|wait|backup|fortress|seed-worktree|setup|install|chrom|pip)[\w.-]*', re.I)      # these load no file's text
IMAGE = 3900        # characters that an image counts for: about its tokens
PERMANENT = '# Beside the transcripts, only the lenses named here are kept. Any other is on trial, on this machine only.\n/*\n!/.gitignore\n' + ''.join('!/%s/\n' % x for x in SCRIPTS)


def git(*args):
    return subprocess.run(['git', '-C', HERE, *args], capture_output=True)


def say(text):
    print(text, file=sys.stderr)


# ---- the parts ----

Part = collections.namedtuple('Part', 'name of part uuid start end opened full after path open')


def chronology(base):
    """The parts of the conversation in order of time, from the first and the last line of each file. after: the last record
    before the part, which leads to the part before it, as the transcript names it, or in brackets as the filter found it.
    open: the last part of a session that was at work within two days of the newest."""
    out = []
    for path in glob.glob(base + '/conversation/*.jsonl'):
        with open(path, 'rb') as f:
            first = json.loads(f.readline())
            f.seek(max(0, os.path.getsize(path) - (1 << 20)))
            end = STAMP.findall(f.read())[-1].decode()
        out.append(part_of(os.path.basename(path)[:-6], first, end, path))
    out.sort(key=lambda p: p.start)
    newest, last = max((p.end for p in out), default=''), {p.of: p for p in out}
    return [p._replace(open=p is last[p.of] and seconds(newest) - seconds(p.end) < 2 * 86400) for p in out]


def part_of(name, first, end, path=None):
    of, part = name.split('.')
    cut = first.get('compactMetadata') or {}
    return Part(name, of, part, first.get('uuid') or '', first['timestamp'], end, 'an automatic compaction' if cut.get('trigger') == 'auto' else 'a compaction by the curator' if cut else
                'a /clear' if part.startswith('clear') else 'a new session', cut.get('preTokens'), '(%s)' % short_id(first['workbench']['after']) if (first.get('workbench') or {}).get('after') else
                short_id(first.get('logicalParentUuid') or ''), path, path is None)


def lines(path):
    with open(path, newline='\n') as f:
        return [json.loads(x) for x in f]


# ---- the raw transcripts ----

def transcripts(root):
    """The transcripts of the project under root, each as all its files in order: the copies that the backup kept aside when
    a shorter one took their place, then the pieces of the present one."""
    out = collections.defaultdict(list)
    for p in glob.glob('%s/%s/*.jsonl' % (root, PROJECT)) + glob.glob('%s/%s/*.jsonl.parts/*.jsonl' % (root, PROJECT)):
        out[conversation.guid_of(p)].append(p)
    return {g: sorted(files, key=lambda p: ('.until-' not in p, p)) for g, files in out.items()}


@functools.lru_cache(None)
def first_files():
    """The files of the first container's session, which stand on a branch."""
    names = sorted(x for x in git('ls-tree', '-r', '--name-only', '--full-tree', FIRST, 'projects/%s/' % PROJECT).stdout.decode().split('\n')
                   if re.search(r'%s/[^/]+\.jsonl(\.parts/\d+\.jsonl)?$' % PROJECT, x))
    if not names:
        say('MISSING: the branch %s is not in this clone. Run: git fetch origin transcripts' % FIRST)
    return names


@functools.lru_cache(1)
def first_lines():
    return [x for n in first_files() for x in git('show', '%s:%s' % (FIRST, n)).stdout.split(b'\n')]


def find(path, needle):
    """Where the line that holds these bytes starts in a file, or -1."""
    if not os.path.getsize(path):
        return -1
    with open(path, 'rb') as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as m:
        at = m.find(needle)
        return at if at < 0 else m.rfind(b'\n', 0, at) + 1


def from_record(files, uuid):
    """The lines of these files from the record of this uuid on; none if it does not stand there."""
    on = False
    for path in files:
        at = 0 if on else find(path, b'"uuid":"%s"' % uuid.encode())
        if at >= 0:
            on = True
            with open(path, 'rb') as f:
                f.seek(at)
                yield from f


def records(part, following, root):
    """The raw records of a part, each once: from the one that opened it to the one that opens the part that follows."""
    files, opening = transcripts(root).get(part.of), b'"uuid":"%s"' % part.uuid.encode()
    if files:
        source = (x for p in files for x in open(p, 'rb')) if part.part == 'start' else from_record(files, part.uuid)
    else:
        at = 0 if part.part == 'start' else next((n for n, x in enumerate(first_lines()) if opening in x), len(first_lines()))
        source = first_lines()[at:]
    stop = following and b'"uuid":"%s"' % following.uuid.encode()
    for r in conversation.Filter().once(itertools.takewhile(lambda x: not (stop and stop in x), source)):
        if r['timestamp'] >= part.start or part.part == 'start':        # a copy kept aside repeats what stood before the part
            yield r


def chars(content):
    """The characters of a content, whatever its blocks are."""
    if isinstance(content, str):
        return len(content)
    return sum(len(b) if isinstance(b, str) else IMAGE if b.get('type') == 'image' else len(b.get('text') or '') + chars(b.get('content'))
               for b in content) if isinstance(content, list) else 0


def details(found):
    """What the raw records of a part tell beyond the conversation, a dict each: of a call its whole input, the size and the
    time of its result, what that showed (touched.py), and the worker or run that it started; what the harness gave by
    itself; the entries of the record in a report; and of an answer chars, the characters that were new to it."""
    out, calls, new, answer = [], {}, 0, {}
    for r in found:
        kind, more = r['type'], r.get('toolUseResult')
        if kind == 'user':
            content = r['message'].get('content')
            new += chars(content)
            for b in content if isinstance(content, list) else ():
                call = calls.pop(b.get('tool_use_id'), None) if b.get('type') == 'tool_result' else None
                if call:
                    text = text_of(b.get('content'))
                    if len(text) < 300000 and re.search(r'grep|\brg |facts-extract', call['tool'].lower() + str(call['input'].get('command') or '')):
                        call['text'] = text         # its hits are lines of files
                    call.update(touched.brought(text, more), size=chars(b.get('content')), took=round(seconds(r['timestamp']) - seconds(call['ts']), 1), failed=bool(b.get('is_error')))
                    call.update({y: more[x] for x, y in (('agentId', 'agent'), ('runId', 'run')) if isinstance(more, dict) and more.get(x) and call['tool'] in ('Agent', 'Task', 'Workflow')})
            text = text_of(content)
            skill = re.match(r'Base directory for this skill: \S*?(\.claude/skills/\S+)', text) if r.get('isMeta') else None
            if skill:
                out.append(dict(id=short_id(r['uuid']), kind='given', ts=r['timestamp'], what='skill', paths=[skill.group(1) + '/SKILL.md'], sizes=[len(text)]))
            elif origin(r) == 'peer':
                out.append(dict(id=short_id(r['uuid']), kind='report', ts=r['timestamp'], tool='', entries=touched.records(text)))
        elif kind == 'attachment':
            a, size = r['attachment'], sum(chars(x.get('content')) for x in r.get('rendered') or [] if isinstance(x, dict))
            new += size
            skills = [x for x in a['skills'] if isinstance(x, dict)] if isinstance(a.get('skills'), list) else []
            if size and (skills or a.get('filename')):
                out.append(dict(id=short_id(r['uuid']), kind='given', ts=r['timestamp'], what=a['type'], sizes=[len(x.get('content') or '') for x in skills] or [size],
                                paths=['.claude/skills/%s/SKILL.md' % x.get('name') for x in skills] or [touched.relative(a['filename'])]))
            elif a.get('type') == 'queued_command' and origin(a) == 'peer':
                out.append(dict(id=short_id(r['uuid']), kind='report', ts=r['timestamp'], tool='', entries=touched.records(text_of(a.get('prompt')))))
        elif kind == 'assistant' and r['message'].get('model') != '<synthetic>':
            m = r['message']
            if answer.get('message') != m.get('id'):
                answer = dict(kind='answer', message=m.get('id'), chars=new)
                out.append(answer)
                new = 0
            answer.update(id=short_id(r['uuid']))
            for b in m.get('content') or []:
                if b.get('type') == 'tool_use':
                    calls[b.get('id')] = dict(id=short_id(r['uuid']), kind='call', ts=r['timestamp'], tool=(b.get('name') or '?').split('__')[-1], use=b.get('id'), input=b.get('input') or {})
                    out.append(calls[b.get('id')])
    return out


# ---- the files of a lens ----

def lens_file(base, lens, name):
    return '%s/%s/%s.jsonl' % (base, lens, name)


def hash_of(path):
    """The first twelve digits of git's hash of a file, or None without it."""
    if not os.path.exists(path):
        return None
    with open(path, 'rb') as f:
        data = f.read()
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()[:12]


def is_permanent(base, lens):
    try:
        with open(base + '/.gitignore') as f:
            return '!/%s/' % lens in f.read().split('\n')
    except OSError:
        return False


def write_lens(base, lens, part, found, by, on=('conversation',)):
    """Write a lens's file for a part, if it says something else than the one that stands there. Says whether it did."""
    path = lens_file(base, lens, part.name)
    head = dict(lens=lens, of=part.of, part=part.part, on={x: hash_of(lens_file(base, x, part.name)) for x in on}, by=by,
                made=iso(datetime.datetime.now().timestamp())[:16] + 'Z')
    same = lambda h: {x: y for x, y in h.items() if x not in ('by', 'made')}
    if os.path.exists(path):
        old = lines(path)
        if same(old[0]) == same(head) and old[1:] == found:
            return False
    data = ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in [head] + found).encode('utf-8', 'replace')
    return conversation.save(path, data, part.start, part.end)


@functools.lru_cache(None)
def by_script():
    """This script and its commit."""
    return 'lenses.py@' + (git('log', '-1', '--format=%h', '--', HERE).stdout.decode().strip() or 'none')


def stale(base):
    """The files of lenses whose ground has changed since, a line each."""
    now = functools.lru_cache(None)(lambda lens, name: hash_of(lens_file(base, lens, name)))
    for path in sorted(glob.glob(base + '/*/*.jsonl')):
        lens, name = path.split('/')[-2:]
        if lens != 'conversation':
            with open(path) as f:
                for x, y in (json.loads(f.readline()).get('on') or {}).items():
                    if now(x, name[:-6]) != y:
                        yield '%s/%s: %s %s' % (lens, name, x, 'has changed since' if now(x, name[:-6]) else 'is gone')


def set_dates(base):
    """Write every file anew, the oldest part first, with the times of its part's first and last line as its dates. Git
    stores no dates, so this follows a checkout. Gives the number of files."""
    n, parts = 0, chronology(base)
    for folder in sorted(glob.glob(base + '/*/')):
        for part in parts:
            for path in (folder + part.name + '.jsonl', folder + part.name + '.md'):
                if os.path.exists(path):
                    with open(path, 'rb') as f:
                        data = f.read()
                    os.remove(path)
                    n += conversation.save(path, data, part.start, part.end)
    return n


class Lock:
    """The backup's lock, so that two that write at the branch take turns."""

    def __init__(self, base):
        self.path = os.path.join(os.path.dirname(os.path.abspath(base)), '.backup.lock')

    def __enter__(self):
        self.file = open(self.path, 'a')
        fcntl.flock(self.file, fcntl.LOCK_EX)

    def __exit__(self, *_):
        self.file.close()


# ---- what a study found ----

def where_is(base, wanted):
    """The part of each of these IDs, for those that stand in the conversation or in a raw transcript."""
    out, parts = {}, chronology(base)
    for p in parts:
        with open(p.path) as f:
            data = f.read()
        out.update({x: p for x in wanted if x not in out and '"%s-' % x in data and re.search(r'"(uu)?id":"%s-' % x, data)})
    left, raw = {x.encode() for x in wanted if x not in out}, transcripts(os.path.dirname(os.path.abspath(base)) + '/projects')
    for guid in {p.of for p in parts} if left else ():
        for data in (open(p, 'rb').read() for p in raw[guid]) if guid in raw else [b'\n'.join(first_lines())]:
            for m in re.finditer(rb'"uuid":"([0-9a-f]{8}-[0-9a-f]{4})-', data):
                if m.group(1) in left:
                    line = data[data.rfind(b'\n', 0, m.start()) + 1:data.find(b'\n', m.end())]
                    ts = STAMP.search(line).group(1).decode()
                    out.setdefault(m.group(1).decode(), max([p for p in parts if p.of == guid and p.start <= ts], key=lambda p: p.start, default=None))
    return {x: p for x, p in out.items() if p}


def check(base, found):
    """The faults of the lines that a study found, and the lines by part. A line needs the ID of a record of ours; "to",
    "words" and "about" have to fit."""
    bare = lambda x: str(x).partition('.')[0]
    good = [r for r in found if isinstance(r, dict) and re.fullmatch(ID, str(r.get('id')))]
    faults = ['no line with an ID: %s' % json.dumps(r, ensure_ascii=False)[:120] for r in found if r not in good]
    place = where_is(base, {bare(y) for r in good for y in [r['id'], *([r['to']] if 'to' in r else []), *(r.get('about') or [])]})
    contexts, out = {}, collections.defaultdict(list)
    for r in good:
        part = place.get(bare(r['id']))
        if not part:
            faults.append('no record has the ID ' + r['id'])
            continue
        out[part.name].append(r)
        if part.name not in contexts:
            contexts[part.name] = rows_of(lines(part.path), part.of, part.part)
        order = {x['id']: x['ts'] for x in contexts[part.name]}
        text = next((x['text'] for x in contexts[part.name] if x['id'] == r['id'] and x['kind'] in ('curator', 'coordinator')), None)
        if '.' in r['id'] and r['id'] not in order:
            faults.append('no record has the ID ' + r['id'])
        if 'to' in r and (r['to'] not in order or r['id'] not in order or order[r['to']] < order[r['id']]):
            faults.append('%s to %s is no stretch of one part' % (r['id'], r['to']))
        if 'words' in r and (text is None or text.count(r['words']) < (r.get('nth') or 1)):
            faults.append('the words do not stand in %s: %s' % (r['id'], str(r['words'])[:60]))
        faults += ['%s: about names no record: %s' % (r['id'], x) for x in r.get('about') or [] if bare(x) not in place]
    return faults, out


def put(base, lens, found, by, on=('conversation',), read=(), again=False):
    """Store what a study found as a lens, in the files of the parts that its lines are about, and of those that were read
    and gave nothing. All or nothing: gives the faults, and the names of the files that it wrote."""
    parts, faults = {p.name: p for p in chronology(base)}, []
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', lens):
        return ['the name of a lens is one word or several with "-", not ' + lens], []
    if lens in SCRIPTS:
        return ['a script makes the lens %s; take another name' % lens], []
    faults, out = check(base, found)
    faults += ['there is no lens %s to build on' % x for x in on if not os.path.isdir('%s/%s' % (base, x))]
    for x in read:
        name = next((p.name for p in parts.values() if x and p.name.endswith(x) or p.part.partition('-')[2] == x), None)
        if name:
            out[name]
        else:
            faults.append('no part is named ' + x)
    step = lambda text: re.sub(r'@\w+', '', text or '')
    for name in out:
        if parts[name].open:
            faults.append('%s has not ended' % name)
        if os.path.exists(lens_file(base, lens, name)):
            old = lines(lens_file(base, lens, name))
            if step(old[0].get('by')) != step(by):
                faults.append('%s/%s is of another step, %s; take another name' % (lens, name, old[0].get('by')))
            elif old[1:] != out[name] and not again:
                faults.append('%s/%s stands already, with other lines; --again replaces it' % (lens, name))
    return faults, [] if faults else [name for name in sorted(out, key=lambda x: parts[x].start) if write_lens(base, lens, parts[name], out[name], by, on)]


# ---- files: which file came into which context ----

class History:
    """The texts that main held: the version of each path at a time, and the texts themselves."""

    def __init__(self):
        self.of, ct = collections.defaultdict(list), 0
        for line in git('log', '--first-parent', '--raw', '--no-abbrev', '--no-renames', '--format=@%ct', 'main').stdout.decode('utf-8', 'replace').split('\n'):
            if line[:1] == '@':
                ct = int(line[1:])
            elif line[:1] == ':':
                about, path = line.split('\t', 1)
                self.of[path].append((ct, about.split()[3]))
        for path in self.of:
            self.of[path].reverse()
        self.reader, self.texts, self.lines = None, {}, {}

    def at(self, path, ts, later=0):
        """git's hash of a file's text on main at a time, or of the version after it; None if it was not there."""
        there = self.of.get(path) or []
        n = bisect.bisect_right([x[0] for x in there], seconds(ts)) - 1 + later
        return there[n][1] if 0 <= n < len(there) and there[n][1].strip('0') else None

    def expand(self, path, ts):
        """The files that a path with "*" names; none for a path with a variable."""
        if not re.search(r'[$*?]', path):
            return [path]
        like = re.compile(re.escape(path).replace(r'\*', '[^/]*').replace(r'\?', '[^/]'))
        return [] if '$' in path else [p for p in self.of if like.fullmatch(p) and self.at(p, ts)] or [path]

    def text(self, name):
        """The text of a hash, or of COMMIT:PATH, with its hash; None if git has none."""
        if name not in self.texts:
            if not self.reader:
                self.reader = subprocess.Popen(['git', '-C', HERE, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            self.reader.stdin.write(name.replace('\n', ' ').encode() + b'\n')
            self.reader.stdin.flush()
            head = self.reader.stdout.readline().split()
            data = self.reader.stdout.read(int(head[2]) + 1)[:-1] if len(head) == 3 and head[2].isdigit() else b''
            if len(self.texts) > 60:
                self.texts.clear()
            self.texts[name] = (data.decode('utf-8', 'replace'), head[0].decode()) if len(head) == 3 and head[1] == b'blob' else None
        return self.texts[name]


def is_text(call, text):
    """Whether what the Read tool gave back is this text, by its count of lines and of characters."""
    first, n, _ = call['lines']
    part = text.split('\n')[first - 1:first - 1 + n]
    return len(part) == n and sum(len(str(first + m)) + 1 + len(x) for m, x in enumerate(part)) + n - 1 == call.get('size')


def entry_lines(text):
    """The entries of a text of the record, each with the number and the characters of its line."""
    return {('Q-' + m.group(3) if m.group(3) else 'R-' + m.group(2) if m.group(2) else m.group(1)): (n, len(x)) for n, x in enumerate(text.split('\n'), 1)
            for m in [re.match(r'(?:- (?:\*\*)?([FP]-\d+)\b|\| (\d{2,4}) \| |(?:- \*\*)?(\d{3})(?:\.|(?<=\*\*...),))', x)] if m}


def located(path, history, ts, at=None):
    """A path with its place: the version that main held, or the worktree."""
    other = re.match(r'/home/user/(fortress-[\w.-]+)/(.+)', path)
    if other:
        return dict(file=other.group(2), tree=other.group(1))
    if path.startswith(('/', '~')):
        return dict(file=path)
    version = (history.text('%s:%s' % (at, path)) or ('', ''))[1] if at else history.at(path, ts)
    return dict(file=path, **(dict(version=version[:12]) if version else {}), **(dict(at=at) if at else {}))


def files_of(found, history):
    """The lines of the lens "files", from the details of a part."""
    out = []
    for r in found:
        if r['kind'] == 'given' and r['what'] != 'compact_file_reference':      # "was read before …, but the contents are too large"
            for path, size in zip(r['paths'], r['sizes']):
                x = located(path, history, r['ts'])
                text = history.text(x['version']) if x.get('version') else None
                out.append(dict(id=r['id'], timestamp=r['ts'], **x, how='given', **(dict(part='part') if text and size < .95 * len(text[0]) else {})))
        elif r['kind'] in ('call', 'report') and not r.get('failed'):
            out += loads(r, history)
    return list({json.dumps(x, sort_keys=True): x for x in out}.values())


def loads(call, history):
    """The files whose text a call, or a worker's report, brought into the context."""
    out, entries = [], collections.defaultdict(dict)
    for x in (call.get('entries') or '').split():
        entries[RECORD[x[0]]][x.partition('=')[0]] = int(x.partition('=')[2])
    things, unread = touched.touches(call) if call['tool'] else ([], [])
    dark = any(x['how'] == 'named' or x['how'] == 'ran' and not NO_TEXT.fullmatch(x['path'].split('/')[-1]) for x in things) or any(PROGRAM.fullmatch(x) for x in unread)
    for x in things:
        if x['how'] == 'searched':
            out += hits(call, x, history)
        elif x['how'] in ('read', 'loaded') and not x['path'].startswith(('git ', 'commit ')):
            asked = x.get('range') or ''
            places = [RECORD[y] for y in sorted(set(re.findall(r'\b([FPR])-?\d+', asked)))] if x['path'] in ('the record', 'FACTS or POSITIONS') else history.expand(x['path'], call['ts'])
            dark = dark or not places       # a variable that the command does not resolve
            for place in places:
                line = dict(id=call['id'], timestamp=call['ts'], **located(place, history, call['ts'], x.get('at')), how=x['how'])
                if call['tool'] == 'Read' and call.get('lines') and 'version' in line:       # is it what main held?
                    held = [y for y in (history.at(place, call['ts'], later) for later in (0, 1)) if y and is_text(call, history.text(y)[0])]
                    line.update(dict(version=held[0][:12]) if held else dict(tree='fortress'))
                    if not held:
                        del line['version']
                line.update({a: b for a, b in (('part', re.sub(r' of \d+$', '', asked)), ('cut', call.get('cut') and not call.get('lines'))) if b})
                out.append(line)
    if dark:
        out.append(dict(id=call['id'], timestamp=call['ts'], file=None, how='program'))
    for place, came in entries.items():
        line = next((x for x in out if x['file'] == place), None)
        if not line:
            line = dict(id=call['id'], timestamp=call['ts'], **located(place, history, call['ts']), how='read' if call['tool'] else 'given', part='part')
            out.append(line)
        text = history.text(line['version']) if line.get('version') else None
        whole = entry_lines(text[0]) if text else {}
        for name, those in (('entries', [x for x, n in came.items() if n >= whole.get(x, (0, n))[1]]), ('entries_cut', [x for x, n in came.items() if n < whole.get(x, (0, n))[1]])):
            if those:
                line[name] = those
    return out


def hits(call, search, history):
    """The files of which a search brought lines, with these lines. A hit counts if it stands in the file: at its number, or
    where its text does."""
    places = search['places'] if search['places'] != ['the record'] else [*RECORD.values(), 'explorations/coordinator/INDEX.md']
    named = {x['file']: x for x in (located(p, history, call['ts']) for p in places) if not re.search(r'[$*?]', x['file'])}
    came = collections.defaultdict(dict)
    for line in (call.get('text') or '').split('\n'):
        m = re.match(r'((?:/|\.)?[\w.-]+(?:/[\w.-]+)*\.\w+)[:-](?=.)', line)
        there = located(touched.relative(m.group(1)), history, call['ts']) if m else {}
        if there and ('version' in there or there['file'] in named or 'tree' in there):
            named.setdefault(there['file'], there)
            line, files = line[m.end():], [there['file']]
        else:
            files = list(named)
        m = re.match(r'(\d+)[:-]', line)
        for name in files:
            text = text_index(history, named[name].get('version'))
            for n, words in ([(int(m.group(1)), line[m.end():])] if m else []) + [(None, line)]:
                if text and n is None and len(words) > 14:
                    n = text[1].get(words[:40]) or text[1].get(words[:15])
                if n and (text and n <= len(text[0]) and text[0][n - 1].startswith(words[:200]) or not text and len(files) == 1):
                    came[name][n] = bool(text) and len(words) < len(text[0][n - 1])
                    break
            else:
                continue
            break
    return [dict(id=call['id'], timestamp=call['ts'], **named[name], how='searched', part=ranges(those) + ', filtered' * any(those.values()), **(dict(cut=True) if call.get('cut') else {}),
                 words=search['words']) for name, those in came.items()]


def text_index(history, version):
    """The lines of a text, and the number of each by its first characters."""
    text = history.text(version) if version else None
    if not text:
        return None
    if version not in history.lines:
        if len(history.lines) > 60:
            history.lines.clear()
        every = text[0].split('\n')
        history.lines[version] = every, {**{x[:15]: n for n, x in reversed(list(enumerate(every, 1)))}, **{x[:40]: n for n, x in reversed(list(enumerate(every, 1)))}}
    return history.lines[version]


def ranges(numbers):
    """Line numbers in short: 3-9 12-12."""
    out = []
    for n in sorted(numbers):
        if out and out[-1][1] == n - 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ' '.join('%d-%d' % tuple(x) for x in out)


# ---- commits: the snapshots of the repository that the talk names ----

HASH = re.compile(r'(?<![\w/-])[0-9a-f]{7,40}(?![\w-]|\.\w)')


def named_commits(context):
    """What looks like a commit's hash in the messages and the calls' descriptions of these rows, with what git says: (the
    row's ID, the hash as written, the full hash, or "missing" or "ambiguous")."""
    seen = [(r['id'], x) for r in context if r['kind'] in ('curator', 'coordinator') or r['kind'] == 'call' and not r['text'].startswith(r['tool'] + ' ') for x in dict.fromkeys(HASH.findall(r['text']))]
    said = subprocess.run(['git', '-C', HERE, 'cat-file', '--batch-check'], input=''.join('%s^{commit}\n' % x for _, x in seen).encode(), capture_output=True).stdout.decode().split('\n')
    return [(i, x, y.split()[0] if ' commit ' in y else y.split()[-1]) for (i, x), y in zip(seen, said)]


def commits_of(context):
    """The lines of the lens "commits", from the rows of a part."""
    return [dict(id=i, hash=x, commit=y) for i, x, y in named_commits(context) if len(y) == 40]


# ---- runs: which Workflow run was which batch ----

@functools.lru_cache(None)
def batch_names():
    """The names of the runs that a study of 23 December settled by hand, where the launched script does not tell."""
    table = git('show', 'main:explorations/reviews/workflow-redesign-2026-12-23/evidence/05/batches.tsv').stdout.decode()
    return {run: (kind, batch) for batch, kind, run in (x.split('\t')[:3] for x in table.split('\n') if x[:1] not in ('', '#'))}


def runs_of(found, history):
    """The lines of the lens "runs": a launch of the batch script or of the record landing's, with the batch's name."""
    out = []
    for r in found:
        if r['kind'] != 'call' or r['tool'] != 'Workflow' or 'run' not in r:
            continue
        path, (kind, batch) = r['input'].get('scriptPath') or '', batch_names().get(r['run'], (None, None))
        if not batch and '/tmp/' not in path and path.endswith('/record-landing.js'):
            kind, batch = 'landing', (r['input'].get('args') or {}).get('batch')
        elif not batch and '/tmp/' not in path and path.endswith('/climb-batch-workflow.js'):
            for later in (0, 1):        # a batch can be committed just after its launch
                text = history.text(history.at('explorations/coordinator/climb-batch-workflow.js', r['ts'], later) or 'none')
                m = re.search(r"^const BATCH = '([^']+)'", text[0], re.M) if text else None
                if m and m.group(1) != 'none':
                    kind, batch = 'batch', m.group(1)
                    break
        if batch:
            out.append(dict(id=r['id'], runId=r['run'], kind=kind, name='the repair runs before climb batch 1' if batch == 'repair' else
                            ('the record landing after climb batch %s' if kind == 'landing' else 'climb batch %s') % batch))
    return out


# ---- workers: the sums of each ----

def worker_files(root, since=0):
    """The transcripts of the agents and the headless sessions under root, by worker, where one of them changed since."""
    out = collections.defaultdict(list)
    for pattern in ('*/*/subagents/agent-*.jsonl', '*/*/subagents/workflows/*/agent-*.jsonl', '*/*.jsonl', '*/*.jsonl.parts/*.jsonl'):
        for p in glob.glob(os.path.join(root, pattern)):
            at = os.path.relpath(p, root).split('/')
            name = re.match(r'(?:agent-)?([\w-]+)', os.path.basename(p.split('.jsonl')[0]) if '.jsonl.parts/' not in p else at[1]).group(1)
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
                if meta.get('toolUseId') in uses:       # a clone's transcript opens with the call that launched it
                    answers[m['id']] = None
                elif answers.get(m['id'], {}) is not None:
                    answers[m['id']] = dict(usage=m.get('usage') or {}, model=m.get('model') or '?', effort=r.get('effort'))
                    calls.update(uses)
    own = [x for x in answers.values() if x]
    if not own:
        return None
    run = next((x.group(1) for p in files for x in [re.search(r'/workflows/([^/]+)/agent-', p)] if x), None)
    row = dict(id=None, agentId=None if folder else name, sessionId=name if folder else None, folder=folder or None, runId=run, agentType=meta.get('agentType'),
               description=meta.get('description'), workflowPhase=meta.get('workflowPhase'), model=own[-1]['model'], effort=own[-1]['effort'], start=times[0], end=times[1],
               answers=len(own), calls=len(calls), usage={x: sum(y['usage'].get(x) or 0 for y in own) for x in USAGE}, first=full(own[0]), last=full(own[-1]),
               spent_first=spent(own[0]), spent_most=max(map(spent, own)), output_last=own[-1]['usage'].get('output_tokens') or 0)
    return {x: y for x, y in row.items() if y is not None or x == 'id'}


USAGE = ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')
full = lambda answer: sum(answer['usage'].get(x) or 0 for x in USAGE[:3])       # how full the context was
spent = lambda answer: sum(answer['usage'].get(x) or 0 for x in USAGE[:2])
who = lambda r: (r.get('folder'), r.get('agentId') or r.get('sessionId'))


def write_workers(base, projects, since, launched):
    """Bring the lens "workers" up to date with the transcripts that changed since. launched: the call of each agent and run."""
    parts, stored, home = chronology(base), collections.defaultdict(dict), {}
    own = {p.of for p in parts}
    for path in glob.glob(base + '/workers/*.jsonl'):
        name = os.path.basename(path)[:-6]
        for r in lines(path)[1:]:
            stored[name][who(r)] = r
            home.update({x: name for x in (who(r), r.get('runId')) if x})
    fresh = [worker_row(where, name, files) for (where, name), files in sorted(worker_files(projects, since).items()) if not (where == PROJECT and is_ours(name, files, own))]
    changed = set()
    for r in sorted((r for r in fresh if r), key=lambda r: r['start']):
        name = home.get(who(r)) or home.get(r.get('runId')) or max([p for p in parts if p.start <= r['start']] or parts[:1], key=lambda p: p.start).name
        home.update({x: name for x in (who(r), r.get('runId')) if x})
        r['id'] = launched.get(r.get('agentId')) or launched.get(r.get('runId')) or (stored[name].get(who(r)) or {}).get('id')
        stored[name][who(r)] = r
        changed.add(name)
    return ['workers/' + p.name for p in parts if p.name in changed and write_lens(
        base, 'workers', p, sorted(stored[p.name].values(), key=lambda r: (r['start'], who(r)[1])), by_script(), on=())]


# ---- the pass after a backup ----

def is_ours(guid, files, sessions=()):
    """Whether a transcript is the curator's and the coordinator's, not a headless session's: a person typed in it."""
    if guid in sessions:
        return True
    for p in files:
        with open(p, 'rb') as f:
            if b'"kind":"human"' in f.read(2 << 20):
                return True
    return False


def fresh_parts(base, root):
    """What the transcripts under root hold beyond the files of the conversation, as (name, lines). Only the last part of a
    session can grow. A /clear starts a transcript of its own, and the session's takes its records in some hours later: until
    then the parts stand under the new one's GUID."""
    parts = chronology(base) if base else []
    last, names = {p.of: p for p in parts}, {p.part for p in parts if p.of[14] == '5'}
    newest = seconds(max(p.start for p in parts)) if parts else 0
    for guid, files in sorted(transcripts(root).items(), key=lambda x: (x[0][14] != '5', x[0])):      # a cloud session's is of version 5
        if guid[14] != '5' and max(map(os.path.getmtime, files)) < newest or not is_ours(guid, files, last):
            continue
        found, mine = [], [p for p in parts if p.of == guid]
        early = [n for n, p in enumerate(mine) if p.part != 'start' and seconds(mine[-1].start) - seconds(p.start) >= 43200]
        if early:       # from twelve hours before its last part, since a message can have waited so long
            seen = set()
            for p in mine[:early[-1]]:       # a comment stands where it was read first
                with open(p.path) as f:
                    seen.update(re.findall(r'"id":"([0-9a-f-]{36})","created_at"', f.read()))
            found = list(conversation.Filter(seen).parts(from_record([x for x in files if '.until-' not in x], mine[early[-1]].uuid)))
        found = found[next((n for n, (name, _) in enumerate(found) if name == mine[-1].part), len(found)):]
        for name, those in found or conversation.Filter().parts(x for p in files for x in open(p, 'rb')):
            if guid[14] == '5':
                names.add(name)
            if guid[14] == '5' or name not in names and name != 'start':
                yield '%s.%s' % (guid, name), those


def write(root):
    """Bring root/workbench up to date with the backup in root/projects: the conversation, then the permanent lenses that a
    script makes, in each folder the oldest part first. The caller holds the backup's lock."""
    base, mark, projects = root + '/workbench', root + '/.backup.workbench', root + '/projects'
    began, wrote = datetime.datetime.now().timestamp(), []
    since = os.path.getmtime(mark) if os.path.exists(mark) and os.path.isdir(base + '/workers') else 0
    if not os.path.exists(base + '/.gitignore'):
        os.makedirs(base, exist_ok=True)
        with open(base + '/.gitignore', 'w') as f:
            f.write(PERMANENT)
    fresh = list(fresh_parts(base, projects))
    for guid in {conversation.guid_of(x) for x in first_files()} - {p.of for p in chronology(base)}:
        fresh += [('%s.%s' % (guid, name), those) for name, those in conversation.Filter().parts(first_lines())]
    for name, those in sorted(fresh, key=lambda x: x[1][0]['timestamp']):
        if conversation.write(base + '/conversation', *name.split('.'), those):
            wrote.append('conversation/' + name)
    parts = chronology(base)
    twins = {p.part for p in parts if p.of[14] == '5'}
    for p in parts:       # the session's transcript has taken it in since
        if p.of[14] != '5' and p.part in twins:
            for path in (x for lens in SCRIPTS for x in glob.glob('%s/%s/%s.*' % (base, lens, p.name))):
                os.remove(path)
    parts, launched = chronology(base), {}
    gone = any(is_permanent(base, x) and not os.path.isdir('%s/%s' % (base, x)) for x in ('files', 'commits', 'runs'))       # a folder that was deleted comes back
    need = [p for p in parts if gone or 'conversation/' + p.name in wrote or not os.path.exists(p.path[:-len('jsonl')] + 'md')]
    if need:
        import workbench
        history, made = History(), []
        for p in need:
            following = next((q for q in parts if q.of == p.of and q.start > p.start), None)
            found = details(records(p, following, projects))
            for r in found:
                for x in ('agent', 'run'):
                    if x in r:
                        launched.setdefault(r[x], r['id'])      # a run that was resumed belongs to its first launch
            context = rows_of(lines(p.path), p.of, p.part)
            made.append((p, files_of(found, history), commits_of(context), runs_of(found, history), context))
        for lens, at in (('files', 1), ('commits', 2), ('runs', 3)):
            if is_permanent(base, lens):
                os.makedirs('%s/%s' % (base, lens), exist_ok=True)
            for x in made if is_permanent(base, lens) else ():
                if (x[at] or lens == 'files') and write_lens(base, lens, x[0], x[at], by_script()):
                    wrote.append('%s/%s' % (lens, x[0].name))
        for p, *_, context in made:
            if conversation.save(p.path[:-len('jsonl')] + 'md', workbench.page(context).encode('utf-8', 'replace'), p.start, p.end):
                wrote.append('conversation/%s.md' % p.name)
    if is_permanent(base, 'workers'):
        wrote += write_workers(base, projects, since, launched)
    with open(mark, 'w'):
        os.utime(mark, (began, began))
    print('workbench: ' + ('wrote ' + (', '.join(sorted(wrote)) if len(wrote) < 9 else '%d files' % len(wrote)) if wrote else 'no change'))
