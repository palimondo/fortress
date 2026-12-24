#!/usr/bin/env python3
"""new_talk.py: has readers mark the talk while it goes on, and stores the marks beside those of the older talk (annotations.py). The step
behind the backup starts it after each turn. It looks whether a stretch of about "size" characters has gathered, or a part has ended, and
reads that stretch in the background, by the same readers and questions as annotate.py. What is left of a part when it ends is read then.

  new_talk.py --state      at a glance: whether it is on, how far the talk is read, what waits, the last runs with their price, what failed
  new_talk.py --start      what the backup's step calls: does nothing if the switch is off, in a headless session, while another one runs, too
                           soon after a failure, or when the day's money is spent
  new_talk.py --run        by hand: the same without these conditions, but never beside another one. --dry says what it would read
  --settings FILE          other settings than new-talk.json beside this script; ANNOTATIONS_BASE in the environment: another workbench

THE SWITCH is "on" in new-talk.json. The other settings: "from", parts that begin at this moment or later are read, and those that were begun;
"size", characters of a stretch; "lanes", sessions at once; "minutes", after which a run is stopped; "dollars a day", by list price, after
which no other run starts on that day (UTC); "readers", which model is small, middle and large; "steps", as in annotate.py. Here "topics"
comes before "again", which is shown the older points on the same topics.

A STRETCH ends before a message of the curator's, where the exchange that follows would make it too long. So its end doesn't depend on what
comes later, and a part that is read as it grows is cut like one that has ended. The first line of a part's marks says how far it is read, and
the next stretch goes on from there. So no message is read twice, and none is passed over.

WHERE IT STANDS. The marks are in the lenses, and nowhere else. A run makes the files of the steps from them, adds the stretch, and stores all
in one go, or nothing. Beside the workbench, in .backup.new-talk/, which can be deleted at any time while nothing runs:
  runs/PART-FIRST/   the answers of the sessions for a stretch, with a log.tsv for each step; the last twenty stay. After a stop, a limit that
                     was hit or a lost proxy the next start takes them up, and only what had no answer is paid again
  base/              the files of the steps, made anew for each stretch
  empty/             where the sessions are started, so that they find no CLAUDE.md
  state.json, run.log, lock
annotations/runs.tsv has a line for each run, the newest first. It goes to the backup's branch with the marks, so it can be read on a phone.
"""
import collections
import datetime
import fcntl
import json
import os
import re
import shutil
import signal
import sys
import tempfile
import threading
import time
import traceback

import annotations as A
import blocks as B
import instruction as I
import marker as K
import marks as Q
import quotes
import reader as R

W = B.W
ROOM = os.path.dirname(os.path.abspath(A.home())) + '/.backup.new-talk'
RUNS = A.home() + '/' + A.lens() + '/runs.tsv'
SETTINGS = B.HERE + '/new-talk.json'
COLUMNS = ('started', 'minutes', 'result', 'dollars', 'characters', 'messages', 'points', 'talk from', 'talk to', 'first', 'last', 'by step')
WAITS = 5, 120          # minutes after the first failure, and at most: it doubles with each one in a row
KEPT = 20               # folders of runs that stay, for whoever wants to see what a reader has answered
OLDER = 80              # older points on the same topics that "again" is shown with 150 new ones
WANTED = {'question', 'request', 'suggest', 'offer', 'promise', 'decide', 'reject', 'retract'}
now = lambda: W.iso(time.time())
short = lambda ts: ts[5:16].replace('T', ' ')


def say(*what):
    print(now()[:19] + 'Z', *what, flush=True)


# ---- the state, and the record of the runs ----

def state(**new):
    """What the last look and the last run left; with new values, stores them. None takes a value away."""
    path, s = ROOM + '/state.json', {}
    if os.path.exists(path):
        with open(path) as f:
            s = json.load(f)
    if new:
        s = {k: v for k, v in {**s, **new}.items() if v is not None}
        A.save(path, json.dumps(s, ensure_ascii=False, indent=1))
    return s


def runs():
    """The runs so far, the newest first, each a dict by COLUMNS."""
    if not os.path.exists(RUNS):
        return []
    with open(RUNS) as f:
        return [dict(zip(COLUMNS, x.rstrip('\n').split('\t'))) for x in list(f)[1:]]


def record(**row):
    lines = ['\t'.join(' '.join(str(r.get(c, '')).split()) for c in COLUMNS) for r in [row, *runs()]]
    A.save(RUNS, '\n'.join(['\t'.join(COLUMNS), *lines]) + '\n')


def spent(folder):
    """{step: dollars} of a stretch, by the sessions' own count at list price."""
    out = collections.OrderedDict()
    for root, _, files in sorted(os.walk(folder)):
        if 'log.tsv' in files:
            with open(root + '/log.tsv') as f:
                out[os.path.basename(root).partition('-')[0].replace('talk', 'read')] = sum(float(x.rstrip('\n').split('\t')[10]) for x in f)
    return out


# ---- what is due ----

Stretch = collections.namedtuple('Stretch', 'part share until')         # until: if the part has more to come, what annotations.py stores of how far it is read; share: None if only the end of the part has to be written down


def ground(parts):
    """The folder of the steps, empty but for the quotes of these parts, and the way to the conversation, whose hash the files name."""
    shutil.rmtree(B.TRIAL, ignore_errors=True)
    os.makedirs(B.TRIAL)
    os.symlink(W.BACKUP + '/workbench/conversation', B.TRIAL + '/conversation')
    quotes.write({n for n, p in enumerate(W.everything()[0]) if p in parts})


def text(part, rows, late, head):
    """The text of a part as the readers get it, and the row at which its unread end begins."""
    whole = R.Share(W.rows(part)[0]['id'], late=(head.get('until'), late))
    return whole, next(n for n, r in enumerate(whole.rows) if r['id'] == rows[0]['id'] and r['kind'] != 'work') if head else 0


def stretches(a, part, *left):
    """The stretches of a part that nobody has read: all if it has ended, else those that are full."""
    whole, start = text(part, *left)
    pieces, known = K.pieces(whole, a['size'], start), W.short_id(W.lines_of(part)[-1]['uuid'])
    for n, s in enumerate(pieces[:-1] if part.open else pieces):
        yield Stretch(part, s, ([r['id'] for r in s.own if r['kind'] != 'work'][-1], known) if part.open or n < len(pieces) - 1 else None)


def look(a):
    """(the stretches to read now, the oldest first; the characters that wait in the open part)."""
    left, waits, full = A.unread(since=a['from']), 0, []
    B.TRIAL += '-none'          # a first look without the quotes, which take some seconds and add little to the length
    ended = [p for p in W.everything()[0] if not p.open and A.first_line(A.lens(), p).get('until') and p not in [x[0] for x in left]]
    for x in left:
        if x[0].open:
            whole, start = text(*x)
            waits = len(whole.text) - whole.at[start]
        full += [x] * (not x[0].open or waits > 0.9 * a['size'])
    B.TRIAL = B.TRIAL[:-5]
    if full:
        ground([x[0] for x in full])
    return [Stretch(p, None, None) for p in ended] + [x for y in full for x in stretches(a, *y)], waits


# ---- a stretch ----

class Older:
    """The points from before a part, for the search for repetitions: the last ones, and those on the topics of the new points."""

    def __init__(self, part, topics):
        M, here = Q.Marks(A.lens()), W.everything()[0].index(part)
        self.all = [dict(p, says=M.gloss(p) or M.words(p)) for p in M.points.values() if not p.get('made') and M.text[B.bare(p['id'])].part < here]
        self.topics = topics

    def __call__(self, points, n):
        mine = {self.topics[p['id']] for p in points if p['id'] in self.topics}
        last = {p['id'] for p in (self.all[-n:] if n > 0 else [])}
        same = [p['id'] for p in reversed(self.all) if p['id'] not in last and (p.get('topic') or ['', ''])[1] in mine and (p['act'] in WANTED or 'standing' in p['more'])][:OLDER]
        keep = last | set(same)
        return [p for p in self.all if p['id'] in keep]


def points(s):
    """The points of a stretch."""
    held = collections.defaultdict(list)
    for r in s.share.own:
        if r['kind'] != 'work':
            t = s.share.records[B.bare(r['id'])]
            held[t.id].append([t.shift[r['id']], t.shift[r['id']] + len(r['text'])])
    return {p['id'] for p in B.stored('marks-talk', s.part) or () if '.' in p['id'] and p['act'] != 'gone' and any(B.over(p['at'], x) for x in held[B.bare(p['id'])])}


def read(a, s, folder):
    """All steps over a stretch, and its marks stored. Gives what the record says of it; a step without an answer ends it with a message."""
    lens = '+'.join(['talk'] + ['%s-talk.%s' % (go, reader) for go, reader, _ in a['steps'] if go in ('extras', 'claims', 'topics', 'again')])
    A.restore(lens, '', s.part)
    out = {}
    if s.share:
        run = dict(out=folder, name='', lanes=a['lanes'], most=a['most'], topics=folder + '/topics.json', stretches=[s.share])
        K.names(run, ['%s=%s' % x for x in a['readers'].items()])
        A.save(run['topics'], json.dumps(A.subjects(), ensure_ascii=False, indent=0))
        os.makedirs(ROOM + '/empty', exist_ok=True)
        for x in lens.split('+') + ['cut-talk.' + reader for go, reader, _ in a['steps'] if go == 'cut']:         # one empty folder for all sessions, since Claude Code makes a folder of transcripts for each that it is started in
            os.makedirs('%s/%s' % (folder, x), exist_ok=True)
            if not os.path.lexists('%s/%s/empty' % (folder, x)):
                os.symlink(ROOM + '/empty', '%s/%s/empty' % (folder, x))
        for go, reader, effort in a['steps']:
            state(step=go)
            say(s.share.name, go)
            if go == 'read':
                run['readings'] = {'talk': dict(reader=reader, effort=effort, cut=a['size'], limit=3 * len(s.share.text) + 60000)}
                T = K.Run(run, 'talk')
                T.go()
                if not T.read:
                    raise RuntimeError('the reader gave no answer: ' + why(folder))
                got = T.read[0][1]
                lost, wrong, his = len(got['unread']), len(got['wrong']), sum(len(B.words_of(B.own(r['text']))) for r in s.share.his())
                bare = sum(n for _, _, n in got['uncovered'])
                out['doubt'] = ['%d messages without a line' % lost] * bool(lost) + ['%d lines refused' % wrong] * (wrong > 5) + ['%d of %d of your words in no point' % (bare, his)] * (bare > 0.35 * his) + ['the answer was cut off'] * (not got['ended'])
                continue
            older = Older(s.part, {x['id']: x['topic'][1] for x in B.stored('topics-talk.' + dict((x, y) for x, y, _ in a['steps'])['topics'], s.part) or ()}) if go == 'again' else None
            if points(s) and K.over(run, go, 'talk', reader, effort, points(s), older):
                raise RuntimeError('the step "%s" got no answer: %s' % (go, why(folder)))
        out.update(points=len(points(s)))
    state(step='store')
    A.join(lens, '', {s.part.name}, until={s.part.name: s.until})
    return out


def why(folder):
    """What the last call that failed has said."""
    said = []
    for root, _, files in os.walk(folder):
        if 'log.tsv' in files:
            with open(root + '/log.tsv') as f:
                said += [x.split('\t') for x in f]
    last = max(said, default=None)
    return (last[9].partition(': ')[2] if last[9].startswith('failed') else 'its answers were not in the form') if last else 'no session was started'


def one(a, s, clock):
    """A stretch with its line in the record. True if it is stored. clock: the deadline, which ends the run."""
    folder, began, stamp = '%s/runs/%s' % (ROOM, s.share.name if s.share else 'end-of-part'), time.time(), now()
    os.makedirs(folder, exist_ok=True)
    before, rows = spent(folder), [r for r in s.share.own if r['kind'] != 'work'] if s.share else []
    state(running=dict(pid=os.getpid(), since=stamp, first=rows[0]['id'] if rows else '', characters=sum(len(r['text']) for r in rows), folder=folder, paid=sum(before.values())))
    result, out = 'stored', {}
    try:
        out = read(a, s, folder)
        result = 'stored; ' + ', '.join(out['doubt']) if out.get('doubt') else 'stored'
    except (Exception, SystemExit) as fault:
        result = 'failed: ' + ('no end after %g minutes, so it was stopped' % a['minutes'] if clock.finished.is_set() else str(fault) or type(fault).__name__)[:300]
        say(traceback.format_exc())
    paid = {k: v - before.get(k, 0) for k, v in spent(folder).items()}
    if rows or result != 'stored':
        record(started=stamp[:16], minutes='%.1f' % ((time.time() - began) / 60), result=result, dollars='%.2f' % sum(paid.values()), characters=sum(len(r['text']) for r in rows), messages=sum(r['kind'] == 'curator' for r in rows), points=out.get('points', ''),
               first=rows[0]['id'] if rows else '', last=rows[-1]['id'] if rows else '', **{'talk from': max(rows[0]['ts'], s.part.start)[:16] if rows else '', 'talk to': rows[-1]['ts'][:16] if rows else '', 'by step': ', '.join('%s %.3f' % x for x in paid.items())})
    say(result, '$%.2f' % sum(paid.values()))
    good, n = result.startswith('stored'), (state().get('failed') or {}).get('n', 0)
    state(running=None, step=None, failed=None if good else dict(n=n + 1, at=now(), why=result[8:]))
    for old in sorted((x.path for x in os.scandir(ROOM + '/runs')), key=os.path.getmtime)[:-KEPT] if good else ():
        shutil.rmtree(old)
    return good


# ---- the run ----

def deadline(minutes):
    """A session that never comes back would hold the lock for good, and nobody would see it."""
    def end():
        clock.finished.set()
        os.kill(os.getpid(), signal.SIGTERM)            # the sessions end, and the run writes down that it failed
        time.sleep(120)
        os._exit(1)
    clock = threading.Timer(60 * minutes, end)
    clock.daemon = True
    clock.start()
    return clock


def pause(failed):
    """The minutes to wait after so many failures in a row, less those that have passed."""
    return min(WAITS[1], WAITS[0] * 2 ** (failed['n'] - 1)) - (time.time() - W.seconds(failed['at'])) / 60


def today():
    """The dollars of the day so far."""
    return sum(float(r['dollars'] or 0) for r in runs() if r['started'][:10] == now()[:10])


def go(a, by_hand):
    os.makedirs(ROOM, exist_ok=True)
    lock = open(ROOM + '/lock', 'w')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return print('it runs already') if by_hand else None
    if not by_hand:
        if os.path.exists(ROOM + '/run.log') and os.path.getsize(ROOM + '/run.log') > 1 << 20:
            os.replace(ROOM + '/run.log', ROOM + '/run.log.1')
        log = open(ROOM + '/run.log', 'a')
        os.dup2(log.fileno(), 1)
        os.dup2(log.fileno(), 2)
    s = state()
    if s.get('running'):            # the lock was free, so that run is dead: a restart of the machine, or somebody killed it
        x = s['running']
        record(started=x['since'][:16], result='failed: it was cut off in the step "%s"; the answers that it had are kept' % s.get('step', ''), first=x['first'], characters=x['characters'], dollars='%.2f' % (sum(spent(x['folder']).values()) - x['paid']))
        s = state(running=None, step=None)
    if not by_hand and s.get('failed') and pause(s['failed']) > 0:
        return state(looked=now())
    if not by_hand and today() >= a['dollars a day']:
        return state(looked=now(), full=now()[:10])
    B.TRIAL = ROOM + '/base'
    todo, waits = look(a)
    state(looked=now(), waits=waits)
    for x in todo:
        if not by_hand and today() >= a['dollars a day']:
            return state(full=now()[:10])
        clock = deadline(a['minutes'])
        good = one(a, x, clock)
        clock.cancel()
        if not good:
            sys.exit(1)


def worry():
    """What is wrong, for the answers of marks.py: '' if nothing is, or the switch is off."""
    with open(SETTINGS) as f:
        a = json.load(f)
    return '. '.join(trouble(a, state(), A.unread(since=a['from']))) if a['on'] else ''


def show(a):
    """The state at a glance."""
    s, L, left = state(), runs(), A.unread(since=a['from'])
    print('Marking new talk is %s (%s). All times are UTC; now it is %s.' % ('ON' if a['on'] else 'OFF', 'new-talk.json', short(now())))
    x = trouble(a, s, left)
    print('TROUBLE: ' + '. '.join(x) + '.' if x else 'ALL WELL.' if a['on'] else 'New talk gets no marks while it is off.')
    if busy(a, s):
        print('A run is at work since %s, at the step "%s": %d characters from %s on.' % (short(s['running']['since']), s.get('step', ''), s['running']['characters'], s['running']['first']))
    for part, rows, *_ in left:
        print('Not read yet: %s to %s, %d messages of the curator\'s, %d characters, %s..%s%s' % (short(max(rows[0]['ts'], part.start)), short(rows[-1]['ts']), sum(r['kind'] == 'curator' for r in rows), sum(len(r['text']) for r in rows), rows[0]['id'], rows[-1]['id'], '. A stretch is read once it has about %d.' % a['size'] if part.open else ', a part that has ended.'))
    if not left:
        print('Everything is read.')
    print('The last look was at %s.' % (short(s['looked']) if s.get('looked') else 'no time so far'))
    for day in list(dict.fromkeys(r['started'][:10] for r in L))[:3]:
        D = [r for r in L if r['started'][:10] == day]
        good = [r for r in D if r['result'].startswith('stored')]
        print('%s: %d stretches, %d characters, $%.2f, %d minutes; %d failed.' % (day, len(good), sum(int(r['characters']) for r in good), sum(float(r['dollars'] or 0) for r in D), sum(float(r['minutes'] or 0) for r in D), len(D) - len(good)))
    for r in L[:8]:
        print('  %s: %s; %s characters%s, $%s%s' % (short(r['started']), r['result'], r['characters'], ' of %s to %s' % (short(r['talk from']), short(r['talk to'])) if r['talk from'] else ' from %s on' % r['first'], r['dollars'], ', %s points in %s minutes' % (r['points'] or 'no', r['minutes']) if r['minutes'] else ''))


def busy(a, s):
    """Whether a run is at work. One that was killed leaves its note until the next look."""
    return bool(s.get('running')) and W.seconds(now()) - W.seconds(s['running']['since']) < 60 * (a['minutes'] + 5)


def trouble(a, s, left):
    """What somebody should look at. What is behind is reckoned from the talk and the marks, not from what the step says of itself: a step that
    never runs says nothing."""
    out = []
    if s.get('failed'):
        out.append('the last %s failed: %s. It goes on by itself%s' % ('run' if s['failed']['n'] == 1 else '%d runs' % s['failed']['n'], s['failed']['why'], ' after the first turn that ends in %d minutes or later' % (pause(s['failed']) + 1) if pause(s['failed']) > 0 else ' after the next turn'))
    if a['on'] and not busy(a, s):
        for part, rows, *_ in left:
            n = sum(len(r['text']) for r in rows)
            if (n > 1.5 * a['size'] or not part.open and W.seconds(now()) - W.seconds(part.end) > 3600) and not s.get('failed'):
                out.append('%d characters from %s on should have been read' % (n, short(max(rows[0]['ts'], part.start))) + (', but the $%d of the day are spent' % a['dollars a day'] if s.get('full') == now()[:10] else ''))
    return out


def main(*what):
    what, file = list(what), SETTINGS
    if '--settings' in what:
        k = what.index('--settings')
        file = what[k + 1]
        del what[k:k + 2]
    with open(file) as f:
        a = json.load(f)
    if what[:1] == ['--state']:
        return show(a)
    if os.environ.get('FORTRESS_HEADLESS'):         # its own sessions have it; they read no settings, so no hook of theirs could start this either
        return
    if what[:1] == ['--start']:
        return go(a, False) if a['on'] else None
    if what == ['--run', '--dry']:
        with tempfile.TemporaryDirectory() as d:
            B.TRIAL = d + '/dry'
            todo, waits = look(a)
        for s in todo:
            print('%s from %s: %s' % (s.part.name, s.share.own[0]['id'], '%d characters' % sum(len(r['text']) for r in s.share.own if r['kind'] != 'work')) if s.share else s.part.name + ': has ended, its first line is to be written')
        return print('%d stretches to read; %d characters, work and all, wait in the open part' % (len([s for s in todo if s.share]), waits))
    if what[:1] == ['--run']:
        return go(a, True)
    sys.exit(__doc__)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
