"""grow.py: keeps the files of the workbench up to date, after each backup (workbench.py --write).

It looks at what a file ends with and appends what came since. The last line of the conversation's open part names its
record: the script finds that record from the end of the raw transcript, reads what stands after it, and appends its lines.
So does each lens, from its own last line on. A compaction or a /clear closes a part: its lenses get the hash of its file into
their first line, and the next part opens. A part that is closed is not touched again; only the sums of a worker that ends
later still come into the file of the part in which it started.

WHAT SPANS THE SEAM. A little of what stands before it is read again, and gives nothing new: the last lines (RUN_UP), for an
answer that began there and a call whose result came later; and of the twelve hours before, what was put into the queue and
what the curator wrote, for a message that waited. Whether a comment was shown before, the files of the conversation tell.

WHEN A PART IS MADE ANEW, and the script says so: an answer goes on after its last line was written, so that its tokens move to
a later line; the file's date is not that of its last line, since somebody changed it or a checkout did; its last record
stands nowhere; the harness wrote older records into the transcript again, as after a restart; a container was rebuilt, and
the backup keeps an older copy aside. Then nothing but the raw transcript counts, from the part's opening on, or from the
session's start.
"""
import collections
import datetime
import functools
import glob
import json
import mmap
import os
import re

import conversation
import lenses
from conversation import CLEAR, iso, read, seconds
from lenses import MARKS, OPEN, PERMANENT, QUIET, SCRIPTS, STAMP, chronology, is_permanent, lens_file, transcripts
from rows import short_id

RUN_UP = 100        # records that have an ID
WAIT = 43200        # seconds that a message can have waited (conversation.Filter.sent)
UUID = re.compile(rb'"uuid":"([0-9a-f-]{36})"')
QUEUE, HUMAN, SDK = b'"type":"queue-operation"', b'"kind":"human"', b'"promptSource":"sdk"'
named = lambda uuid: b'"uuid":"%s' % uuid.encode()


class Raw:
    """The present transcript of a session, its pieces as one text, with these older copies of it in front. A place in it is
    (piece, start of a line). A line without its end is still being written, and does not count."""

    def __init__(self, files, aside=()):
        self.files, self.maps = [p for p in [*aside, *(x for x in files if '.until-' not in x)] if os.path.getsize(p)], {}

    def piece(self, n):
        """The bytes of a piece, and where its last whole line ends."""
        if n not in self.maps:
            with open(self.files[n], 'rb') as f:
                m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
            self.maps[n] = m, m.rfind(b'\n') + 1
        return self.maps[n]

    def line(self, place):
        m = self.piece(place[0])[0]
        return m[place[1]:m.find(b'\n', place[1]) + 1]

    def after(self, place):
        return place[0], place[1] + len(self.line(place))

    def last(self, needle, before=None):
        """The last line that holds these bytes, before a place."""
        for n in range(before[0] if before else len(self.files) - 1, -1, -1):
            m, end = self.piece(n)
            at = m.rfind(needle, 0, before[1] if before and n == before[0] else end)
            if at >= 0:
                return n, m.rfind(b'\n', 0, at) + 1

    def first(self, needle, since=(0, 0)):
        """The first line that holds these bytes, from a place on."""
        for n in range(since[0], len(self.files)):
            m, end = self.piece(n)
            at = m.find(needle, since[1] if n == since[0] else 0, end)
            if at >= 0:
                return n, m.rfind(b'\n', 0, at) + 1

    def between(self, place, until=None):
        """The lines from a place on, or up to another."""
        n, at = place
        while n < len(self.files) and not (until and (n, at) >= until):
            if at >= self.piece(n)[1]:
                n, at = n + 1, 0
                continue
            line = self.line((n, at))
            yield line
            at += len(line)

    def before(self, place, much=RUN_UP):
        """The lines before a place, with so many records among them, and the place where they start."""
        (n, at), out = place, []
        while much and (n or at):
            if not at:
                n, at = n - 1, self.piece(n - 1)[1]
                continue
            start = self.piece(n)[0].rfind(b'\n', 0, at - 1) + 1
            out.append(self.piece(n)[0][start:at])
            at, much = start, much - (b'"uuid":"' in out[-1])
        return out[::-1], (n, at)

    def waiting(self, place, since):
        """What stands between a moment and a place and has a say in a later message: the queue, and what the curator wrote. If a
        headless session wrote in here, all lines from there on."""
        found, headless, floor = set(), [], (0, 0)
        for needle in (QUEUE, HUMAN, SDK):
            at = self.last(needle, place)
            while at and at >= floor:
                stamp = STAMP.search(self.line(at))
                if stamp and stamp.group(1).decode() < since:
                    if needle == QUEUE:     # it is never written again, as messages are, so it tells how far back the moment lies
                        floor = at
                        break
                elif needle != SDK:
                    found.add(at)
                elif any(map(conversation.is_headless, read([self.line(at)]))):
                    headless.append(at)
                at = self.last(needle, at)
        lines = self.between(min(headless), place) if headless else map(self.line, sorted(found))
        return [x for x in lines if CLEAR.encode() not in x and b'"compact_boundary"' not in x]

    def uuids(self, end):
        """The uuids that stand before a place."""
        return {x.decode() for n in range(end[0] + 1) for x in UUID.findall(self.piece(n)[0], 0, end[1] if n == end[0] else self.piece(n)[1])}

    def goes_back(self, found, start):
        """Whether the harness wrote older records again among these: one stands there twice, or before the place where they start."""
        seen, newest = set(), 0
        for r in found:
            if not r.get('uuid') or not r.get('timestamp'):
                continue
            ts = seconds(r['timestamp'])
            if r['uuid'] in seen or ts < newest - 60 and self.first(named(r['uuid'])) < start:
                return True
            seen.add(r['uuid'])
            newest = max(newest, ts)
        return False


class Later(conversation.Filter):
    """The filter, started in the middle: what it did not read itself, the files tell."""

    def __init__(self, seen, files, comments):
        super().__init__(seen)
        self.files, self.comments = files, comments

    def stands(self, uuid):
        return uuid in self.seen or bool(uuid) and any(lenses.find(p, named(uuid)) >= 0 for p in reversed(self.files))

    def shown(self, comment):
        return comment in self.seen or comment in self.comments()


def aside(files, part):
    """The older copies of a session's transcript in which the opening of a part stands too: each goes to the time in its name."""
    return [p for p in files for m in [re.search(r'\.until-(\d{4}-\d\d-\d\dT\d\d)-(\d\d)', p)] if m and '%s:%s' % m.groups() >= part.start[:16] and lenses.find(p, named(part.uuid)) >= 0]


def dated(path, ts):
    """Whether a file has the date that it was given."""
    return round(os.path.getmtime(path), 3) == round(seconds(ts), 3)


# ---- the conversation ----

def read_on(raw, place, parts, stored, files, whole=False):
    """The open part, the last of these, and those that follow it, as (name, lines), from a place of the transcript on: its file
    holds what stands before. whole: from the opening of the part on, whatever stands there. None if older records come again."""
    before, start = raw.before(place)
    before = list(read(before))
    near = [*before, *read(raw.between(place))]
    if not whole and raw.goes_back(near, start):
        return None
    waiting = list(read(raw.waiting(start, iso(seconds(min(r['timestamp'] for r in near if r.get('timestamp'))) - WAIT))))
    here = {r['uuid'] for r in near if r.get('uuid')}
    keep = [r for r in stored if r['uuid'] not in here]

    @functools.lru_cache(None)
    def comments():
        out = {c['id'] for r in keep for t in (r.get('toolUseResult') or {}).get('threads') or () for c in t['comments']}
        for p in parts[:-1]:
            with open(p.path) as f:
                out.update(re.findall(r'"id":"([0-9a-f-]{36})","created_at"', f.read()))
        return out
    seen = raw.uuids(start) - {r.get('uuid') for r in waiting} if whole else set()
    found = list(Later(seen, files, comments).parts([*waiting, *near]))
    n = next((n for n, (name, _) in enumerate(found) if name == parts[-1].part), 0 if found and found[0][0] == 'start' else None)
    mine = [r for r in found[n][1] if r['uuid'] in here] if n is not None else []
    if stored and {r['uuid'] for r in mine} & {r.get('uuid') for r in before} - {r['uuid'] for r in stored}:
        return None         # what is read again is older than the file's end
    if stored and mine and mine[0]['uuid'] == stored[0]['uuid']:
        mine[0] = stored[0]     # what stands before the opening was known when it was written
    return [(parts[-1].part, keep + mine)] + found[0 if n is None else n + 1:]


def continued(parts, files, since):
    """The last of a session's parts and those that follow it, as (name, lines), and why its file cannot just go on, if so.
    Without parts, the whole session has to be read."""
    part, raw, stored = parts[-1], Raw(files), []
    if since and any(os.stat(p).st_ctime >= since for p in {re.sub(r'(\.jsonl\.parts)/.*', r'\1', p) for p in files if '.until-' in p}):
        return None, 'an older copy of the transcript was kept aside'
    try:
        stored = lenses.lines(part.path)
    except ValueError:
        pass
    place = raw.last(named(stored[-1]['uuid'] + '"')) if stored else None
    if stored and not place:
        return None, 'its last record stands nowhere in the present transcript'
    why = 'its last line is not whole' if not stored else 'its date is not that of its last line' if not dated(part.path, stored[-1]['timestamp']) else None
    found = None if why else read_on(raw, raw.after(place), parts, stored, files)
    if found and found[0][1][:len(stored)] == stored:
        return found, None
    why = why or ('a line that was written had to change' if found else 'the harness wrote older records again')
    opening = (0, 0) if part.part == 'start' else raw.first(named(part.uuid))
    if not opening or aside(files, part):
        return None, why
    return read_on(raw, opening, parts, [], files, whole=True), why


def is_ours(guid, files, sessions=()):
    """Whether a transcript is the curator's and the coordinator's, not a headless session's: a person typed in it."""
    if guid in sessions:
        return True
    for p in files:
        with open(p, 'rb') as f:
            if b'"kind":"human"' in f.read(2 << 20):
                return True
    return False


def news(base, root, parts=None, since=0, whole=()):
    """What the transcripts under root say from the last line of each session on, as (name of a part, its lines, why it cannot just
    go on). whole: the sessions to read from their start. A /clear starts a transcript of its own, and the session's takes its
    records in some hours later: until then the parts stand under the new one's GUID."""
    parts = parts if parts is not None else chronology(base) if base else []
    own, names = collections.defaultdict(list), {p.part for p in parts if p.of[14] == '5'}      # a cloud session's is of version 5
    for p in parts:
        own[p.of].append(p)
    newest = seconds(max(p.start for p in parts)) if parts else 0
    for guid, files in sorted(transcripts(root).items(), key=lambda x: (x[0][14] != '5', x[0])):
        latest = max(map(os.path.getmtime, files))
        if own[guid] and guid not in whole and latest < since or guid[14] != '5' and latest < newest or not is_ours(guid, files, [g for g in own if own[g]]):
            continue
        found, why = continued(own[guid], files, since) if own[guid] and guid not in whole else (None, 'a file was gone' if own[guid] else None)
        for name, those in found or conversation.Filter().parts(x for p in files for x in open(p, 'rb')):
            if guid[14] == '5':
                names.add(name)
            if guid[14] == '5' or name not in names and name != 'start':
                yield '%s.%s' % (guid, name), those, why
            why = None


# ---- the lenses of a script ----

def details_since(part, following, files, one):
    """What the raw records of a part tell from this ID on (lenses.details); None if the end of the transcript does not say."""
    raw = Raw(files)
    place = raw.last(named(one.partition('.')[0]))
    if not place:
        return None
    before, start = raw.before(place)
    near = [*read(before), *read(raw.between(place))]
    if raw.goes_back(near, start):
        return None
    uses = lambda r, kind, x: [b[x] for b in (r.get('message') or {}).get('content') or () if isinstance(b, dict) and b.get('type') == kind]
    asked, early = {x for r in near for x in uses(r, 'tool_use', 'id')}, []
    for x in {x for r in near[len(before):] for x in uses(r, 'tool_result', 'tool_use_id')} - asked:       # its call stands further back
        at = raw.last(b'"id":"%s"' % x.encode(), start)
        early += read([raw.line(at)]) if at else []
    ids = [r.get('uuid') for r in near]
    a = ids.index(part.uuid) if part.part != 'start' and part.uuid in ids else 0
    b = ids.index(following.uuid) if following and following.uuid in ids else None
    return lenses.details(counted(part, early + near[a:b]))


def launches_in(part, following, files):
    """The same of the launches of Workflow runs alone, from the opening of the part on."""
    older = aside(files, part)
    raw, found = Raw([], files[files.index(older[0]):]) if older else Raw(files), []
    at = (0, 0) if part.part == 'start' else raw.first(named(part.uuid))
    end = raw.first(named(following.uuid), at) if at and following else None
    if not at:
        return None
    at = raw.first(b'"name":"Workflow"', at)
    while at and (not end or at < end):
        found.append(raw.line(at))
        for x in re.findall(rb'"id":"(toolu_\w+)"', found[-1]):
            result = raw.first(b'"tool_use_id":"%s"' % x, at)
            found += [raw.line(result)] if result else []
        at = raw.first(b'"name":"Workflow"', raw.after(at))
    return lenses.details(counted(part, found))


def counted(part, found):
    """The raw records that count for a part: each once, none from before its opening."""
    return (r for r in conversation.Filter().once(found) if part.part == 'start' or r['timestamp'] >= part.start)


class Sources:
    """What the lenses of one part are read from, and a method for each that a script makes (lenses.SCRIPTS): it gives the lines
    from the record of an ID on, or all of them, in the order in which they could first be known."""

    def __init__(self, part, following, projects, history):
        self.part, self.following, self.projects, self.history = part, following, projects, history
        self.transcripts = transcripts(projects).get(part.of) or []

    @functools.cached_property
    def whole(self):
        return lenses.details(lenses.records(self.part, self.following, self.projects))

    def details(self, read, *more):
        """The details that a short way gives; the whole part's where it does not go, or where they are there already."""
        found = read(self.part, self.following, self.transcripts, *more) if self.transcripts and 'whole' not in self.__dict__ else None
        return self.whole if found is None else found

    def files(self, one):
        return lenses.files_of(self.details(details_since, one) if one else self.whole, self.history())

    def commits(self, one):
        return lenses.commits_of(lenses.lines(self.part.path), self.part.part)

    def entries(self, one):
        return lenses.entries_of(lenses.lines(self.part.path), self.part.part, self.history())

    def screens(self, one):
        return lenses.screens_of(lenses.lines(self.part.path), self.part.part)

    def runs(self, one):
        return lenses.runs_of(self.details(launches_in), self.history())


def grow_lens(base, lens, part, source, until):
    """Bring a script's lens up to date for one part. until: where the part ended at the pass before. Says what it did."""
    path, stored, found = lens_file(base, lens, part.name), None, None
    if os.path.exists(path):
        try:
            stored = lenses.lines(path) if dated(path, until) else None
        except ValueError:
            pass
        if stored and stored[0]['on'].get('conversation') != OPEN:
            if not part.open and stored[0]['on'].get('conversation') == lenses.hash_of(part.path):
                return None
            stored = None
    same = lambda r: {x: y for x, y in r.items() if x not in ('version', 'tree', 'entries', 'entries_cut')}      # git can know another version by now
    for one in (stored[-1]['id'], None) if stored and len(stored) > 1 else ():
        some = getattr(source, lens)(one)
        at = next((n for n in range(len(some) - 1, -1, -1) if same(some[n]) == same(stored[-1])), None)
        if at is not None:
            found = some[at + 1:]
            break
    if found is None:       # no line yet, or its last one is not what the script finds now
        stored, found = stored if stored and len(stored) == 1 else None, getattr(source, lens)(None)
    if stored and part.open:
        conversation.append(path, conversation.encoded(found, lenses.SPACED), part.start, part.end)
        return '%d lines' % len(found) if found else None
    known = os.path.exists(path)
    if (stored or [None])[1:] + found or lens == 'files':
        return lenses.write_lens(base, lens, part, (stored or [None])[1:] + found, lenses.by_script()) and ('closed' if stored else 'made anew' if known else 'new')
    if known:
        os.remove(path)


# ---- the workers ----

ROW = re.compile(rb'^\{"id": [^,]+, "(?:agentId|sessionId)": "([\w-]+)"(?:, "folder": "([^"]*)")?(?:, "runId": "([\w-]+)")?.*?"end": "([^"]+)"', re.M)


def launch_of(raw, name, use):
    """The ID of the call that launched an agent or a run: by the call's own ID, or by the result that names the worker."""
    calls = [use] if use else []
    for field in (b'agentId', b'runId') if not use else ():
        needle = b'"%s":"%s"' % (field, name.encode())
        at = raw.first(needle)
        while at and not calls:
            line = raw.line(at)
            if b'"toolUseResult":{' in line:
                r = json.loads(line)
                if name in (r['toolUseResult'].get('agentId'), r['toolUseResult'].get('runId')):
                    calls = [b['tool_use_id'] for b in r['message']['content'] if b.get('type') == 'tool_result']
            at = raw.first(needle, raw.after(at))
    for call in calls:
        at = raw.first(b'"id":"%s"' % call.encode())
        r = json.loads(raw.line(at)) if at else {}
        if r.get('type') == 'assistant' and any(b.get('id') == call and b.get('name') in ('Agent', 'Task', 'Workflow') for b in r['message']['content']):
            return short_id(r['uuid'])
    return None


def may_have_ended(files, ended, now):
    """Whether a worker can have ended since the moment that its last line tells, by a look at the end of its transcript."""
    with open(files[-1], 'rb') as f:
        size = f.seek(0, 2)
        f.seek(max(0, size - (1 << 16)))
        last = max((x.decode() for x in STAMP.findall(f.read())), default='')
        if last and (last <= ended or seconds(now) - seconds(last) >= QUIET):
            return last > ended
    raw = Raw([], files)
    for mark in MARKS:
        at = raw.last(mark)
        stamp = at and STAMP.search(raw.line(at))
        if stamp and stamp.group(1).decode() > ended:
            return True
    return False


def grow_workers(base, projects, parts, since, launched):
    """Append to the lens "workers" a line for each worker that has ended since. launched: the call of each, for a base that has
    no workers yet; later the call is looked up. A file that somebody changed is made anew from the transcripts of the workers
    that started in its part."""
    now, by_name, ended, home, redo = iso(clock()), {p.name: p for p in parts}, {}, {}, set()
    for path in glob.glob(base + '/workers/*.jsonl'):
        name = os.path.basename(path)[:-6]
        with open(path, 'rb') as f:
            data = f.read()
        if name not in by_name or since and not dated(path, by_name[name].until) or data[-1:] != b'\n':
            redo.add(name)
            os.remove(path)
            continue
        for worker, folder, run, end in ROW.findall(data):
            one = folder.decode(), worker.decode()
            ended[one] = max(end.decode(), ended.get(one, ''))
            home.update({x: name for x in (one, run.decode()) if x})
    everyone, runs, out, own = lenses.worker_files(projects), {}, collections.defaultdict(list), {p.of for p in parts}
    whole = Raw([], [x for guid, files in transcripts(projects).items() if guid in own for x in files])

    def part_for(one, files):
        run = lenses.run_of(files)
        if one not in home and run and run not in home:
            if not runs:
                for those in everyone.values():
                    runs.setdefault(lenses.run_of(those), []).append(those[0])
            home[run] = part_at(min(filter(None, map(lenses.opened, runs[run])), default=''))
        return home.get(one) or home.get(run) or part_at(lenses.opened(files[0]))

    def part_at(ts):
        return max([p for p in parts if p.start <= ts] or parts[:1], key=lambda p: p.start).name
    for one, files in everyone.items():
        folder, name = one
        at = max(map(os.path.getmtime, files))
        if since and at < since and not since - 3600 < at + QUIET < clock() + 3600 and not (redo and one not in ended and part_for(one, files) in redo):
            continue
        if folder == lenses.PROJECT and is_ours(name, files, own) or ended and not may_have_ended(files, ended.get(one, ''), now):
            continue
        for known, r in lenses.worker_lines(folder, name, files, now):
            if r['end'] > ended.get(one, ''):
                run = lenses.run_of(files)
                key = None if folder else run or name
                if key and key not in launched:
                    launched[key] = launch_of(whole, key, None if run else lenses.notes(files).get('toolUseId')) if ended else None
                r['id'] = launched.get(key)
                out[part_for(one, files)].append((known, name, r))
    for p in parts:
        if p.name in out:
            path, lines = lens_file(base, 'workers', p.name), [r for *_, r in sorted(out[p.name], key=lambda x: x[:2])]
            new = not os.path.exists(path)
            if new:
                lenses.write_lens(base, 'workers', p, [], lenses.by_script(), on=())
            conversation.append(path, conversation.encoded(lines, lenses.SPACED), p.start, p.end)
            yield 'workers/%s: %s' % (p.name, 'made anew' if p.name in redo else 'new' if new else '%d lines' % len(lines))


# ---- the pass after a backup ----

def is_open(path):
    """Whether a lens's file says that its part had not ended."""
    with open(path) as f:
        return '"%s"' % OPEN in f.readline()


def clock():
    return datetime.datetime.now().timestamp()


def write(root):
    """Bring root/workbench up to date with the backup in root/projects: the conversation, then the permanent lenses that a
    script makes, in each folder the oldest part first. The caller holds the backup's lock."""
    base, mark, projects = root + '/workbench', root + '/.backup.workbench', root + '/projects'
    start, since, did, again = clock(), os.path.getmtime(mark) if os.path.exists(mark) else 0, [], []
    if not os.path.exists(base + '/.gitignore'):
        os.makedirs(base, exist_ok=True)
        with open(base + '/.gitignore', 'w') as f:
            f.write(PERMANENT)
    names = lambda lens: {os.path.basename(p)[:-6] for p in glob.glob('%s/%s/*.jsonl' % (base, lens))}
    parts = chronology(base)
    until, broken = {p.name: p.end for p in parts}, names('conversation') - {p.name for p in parts}
    for name in broken:
        os.remove(lens_file(base, 'conversation', name))
    gone = {x.split('.')[0] for x in broken | names('files') - set(until)}       # "files" has a file for each part
    fresh = list(news(base, projects, parts, since, gone))
    for guid in {conversation.guid_of(x) for x in lenses.first_files()} - {p.of for p in parts} | {conversation.guid_of(x) for x in lenses.first_files()} & gone:
        fresh += [('%s.%s' % (guid, name), those, None) for name, those in conversation.Filter().parts(lenses.first_lines())]
    wrote = set()
    for name, those, why in sorted(fresh, key=lambda x: x[1][0]['timestamp']):
        path, data, held = lens_file(base, 'conversation', name), conversation.encoded(those), b''
        again += ['%s: %s' % (name, why)] if why else []
        if os.path.exists(path):
            with open(path, 'rb') as f:
                held = f.read()
        if held and data.startswith(held):
            conversation.append(path, data[len(held):], those[0]['timestamp'], those[-1]['timestamp'])
            did += ['conversation/%s: %d lines' % (name, data.count(b'\n', len(held)))] if len(data) > len(held) else []
        else:
            conversation.save(path, data, those[0]['timestamp'], those[-1]['timestamp'])
            did.append('conversation/%s: %s' % (name, 'made anew' if held else 'new'))
            wrote.add(name)
    parts, launched = chronology(base), {}
    twins = {p.part: p for p in parts if p.of[14] == '5'}
    for p in [p for p in parts if p.of[14] != '5' and p.part in twins]:       # the session's transcript has taken it in since
        parts.remove(p)
        for path in (x for lens in SCRIPTS for x in glob.glob('%s/%s/%s.jsonl' % (base, lens, p.name))):
            if '/workers/' in path:
                lenses.write_lens(base, 'workers', twins[p.part], lenses.lines(path)[1:], lenses.by_script(), on=())
            os.remove(path)
        for lens in lenses.READERS:         # the marks go with their part: nobody reads it a second time
            path, there = lens_file(base, lens, p.name), lens_file(base, lens, twins[p.part].name)
            if os.path.exists(path):
                if not os.path.exists(there):
                    head, *found = lenses.lines(path)
                    head.update(of=twins[p.part].of, on={x: y if y == OPEN else lenses.hash_of(lens_file(base, x, twins[p.part].name)) for x, y in head['on'].items()})
                    conversation.save(there, conversation.encoded([head, *found]), twins[p.part].start, twins[p.part].end)
                os.remove(path)
    made = [x for x in sorted(SCRIPTS, key='files'.__eq__) if x in vars(Sources) and (is_permanent(base, x) or os.path.isdir('%s/%s' % (base, x)))]
    empty = [x for x in made if not names(x)]       # somebody made or emptied the folder, and it is to be filled
    grew = {guid for guid, files in transcripts(projects).items() if max(map(os.path.getmtime, files)) >= since}

    def due(p):
        """The lenses to look at for a part: all while it grows and when it closes, which "files" tells, as the last to be written."""
        path = lens_file(base, 'files', p.name)
        return made if p.name in wrote or (p.of in grew if p.open else not os.path.exists(path) or is_open(path)) else empty
    todo = {p: due(p) for p in parts}
    first = is_permanent(base, 'workers') and not names('workers') and any(name not in {p.of for p in parts} for _, name in lenses.worker_files(projects))
    todo = {p: x for p, x in todo.items() if x or first}
    history = functools.lru_cache(None)(lambda: lenses.History(iso(seconds(min(p.start for p in todo)) - 86400)))
    for lens in made:
        os.makedirs('%s/%s' % (base, lens), exist_ok=True)
    for p in todo:
        source = Sources(p, next((q for q in parts if q.of == p.of and q.start > p.start), None), projects, history)
        for lens in todo[p]:
            how = grow_lens(base, lens, p, source, until.get(p.name, p.end))
            did += ['%s/%s: %s' % (lens, p.name, how)] if how else []
        for r in source.whole if first else ():
            launched.update({r[x]: r['id'] for x in ('agent', 'run') if x in r and r[x] not in launched})      # a run that was resumed belongs to its first launch
    if parts and is_permanent(base, 'workers'):
        did += grow_workers(base, projects, [p._replace(until=until.get(p.name, p.end)) for p in parts], 0 if first else since, launched)
    for p in parts if not since else [p for p in parts if p.name in until and p.end != until[p.name]]:
        for path in glob.glob('%s/*/%s.jsonl' % (base, p.name)):
            conversation.dates(path, p.start, p.end)
    with open(mark, 'w'):
        os.utime(mark, (start, start))
    brief = lambda found: re.sub(r'[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}\.', '', ', '.join(found))
    print('workbench: %s%s' % ('read again, %s; ' % brief(again) if again else '', '%d files' % len(did) if len(did) > 8 else brief(did) or 'no change'))
    return did, again
