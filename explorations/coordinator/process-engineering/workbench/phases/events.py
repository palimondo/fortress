#!/usr/bin/env python3
"""events.py: the lens "events", by a script alone: what was launched, what landed, and which text or program that steers the work was changed.
Each event hangs on the last message or text of the talk before it, so it joins with every other lens by the ID.

  events.py                       what there is, day by day: the events, and how much of the curator's talk was on the way of working
  events.py --lines               the lines of the lens, for: workbench.py --put events - --by "events.py@COMMIT" --on conversation,runs
  events.py FROM TO               the events of a span, in order of time

A line: {"id": the last record of the talk before it, "timestamp": when, "event": "launched" or "landed" or "changed", "of": what, "commit":
the first ten digits, "subject": of the commit, "runId": the run}. "landed" is the commit that brought the gate's summary of a batch, or its
record where there was no such summary yet. "changed" is a commit on what steers: a skill, a hook, the batch's script, manual or roles, CLAUDE.md.
Launches come from the lens "runs". Nothing here is judged.
"""
import bisect, collections, glob, json, os, re, subprocess, sys, functools
REPO = os.path.abspath(__file__).split('/explorations/')[0]
sys.path.insert(0, REPO + '/.claude/skills/coordinator/scripts/annotate')
import blocks as B                                                        # noqa: E402
LENSES = '/home/user/fortress-transcripts-blinded/workbench/'
STEERS = [('the coordinator skill', r'\.claude/skills/coordinator/(SKILL|references)'), ('the coordinator\'s scripts', r'\.claude/skills/coordinator/scripts'),
          ('fortress-repo', r'\.claude/skills/fortress-repo'), ('cloud-container', r'\.claude/skills/cloud-container'), ('a hook', r'\.claude/(hooks|settings)'),
          ('the batch\'s roles', r'coordinator/batch-roles/'), ('the batch\'s script or manual', r'coordinator/climb-batch-workflow'), ('CLAUDE.md', r'^CLAUDE\.md'),
          ('the record landing', r'tools/record-landing'), ('the working protocol', r'(working-protocol|WORKING|PROTOCOL)[\w-]*\.md')]
WAY = {'Budget, sessions and backup', 'Clean conversation and transcript scripts', 'Consolidation of FACTS', 'Coordinator context and token spending',
       'Curator and coordinator working together', 'Failure and decision studies', 'Memory designs and their test', 'Models and reasoning effort',
       'Process engineering workbench', 'Project memory', 'Skills', 'What belongs in FACTS', 'Workflow and gate'}      # the wide topics on how the two work


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True).stdout


@functools.lru_cache(None)
def found():
    T = sorted(B.texts(), key=lambda t: t.ts)
    when = [t.ts for t in T]

    def before(ts):
        return T[max(0, bisect.bisect_right(when, ts) - 1)].id
    out = []
    for f in glob.glob(LENSES + 'runs/*.jsonl'):
        for r in map(json.loads, list(open(f))[1:]):
            t = next((t.ts for t in T if t.id == r['id']), None)
            out.append({'id': r['id'], 'timestamp': t, 'event': 'launched', 'of': r['name'], 'runId': r['runId']})
    calls = {}
    if any(e['timestamp'] is None for e in out):                          # a launch is a call, and the conversation has its time
        want = {e['id'] for e in out if e['timestamp'] is None}
        for f in glob.glob(LENSES + 'conversation/*.jsonl'):
            for l in open(f):
                m = re.search(r'"uuid": ?"([0-9a-f]{8}-[0-9a-f]{4})', l)
                if m and m[1] in want:
                    calls[m[1]] = json.loads(l).get('timestamp')
        for e in out:
            e['timestamp'] = e['timestamp'] or calls.get(e['id'])
    out = [dict(e, id=before(e['timestamp']), call=e['id']) for e in out if e['timestamp']]
    log = git('log', '--reverse', '--since=2026-08-18', '--name-status', '--format=%x01%h%x02%cI%x02%s')
    landed = {}
    for c in log.split('\x01')[1:]:
        head, _, files = c.partition('\n')
        h, ts, subject = head.split('\x02')
        ts = subprocess_utc(ts)
        files = [l.split('\t') for l in files.split('\n') if '\t' in l]
        for l in files:
            m = re.search(r'compile-ladder/climb-batch-([\w.]+)/(gate/summary\.txt|RECORD\.md)$', l[-1])
            if l[0].startswith('A') and m:
                landed.setdefault(m[1], {'id': before(ts), 'timestamp': ts, 'event': 'landed', 'of': 'climb batch ' + m[1], 'commit': h[:10]})
        of = [n for n, p in STEERS if any(re.search(p, l[-1]) for l in files)]
        if of:
            out.append({'id': before(ts), 'timestamp': ts, 'event': 'changed', 'of': ', '.join(of), 'commit': h[:10], 'subject': subject})
    return sorted(out + list(landed.values()), key=lambda e: e['timestamp'])


def subprocess_utc(ts):
    import datetime
    return datetime.datetime.fromisoformat(ts).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def stored():
    """The lens as it lies in the workbench, else made anew."""
    L = [r for f in glob.glob(LENSES + 'events/*.jsonl') for r in map(json.loads, list(open(f))[1:])]
    return sorted(L, key=lambda e: e['timestamp']) or found()


def days():
    import annotations as A
    from marks import Marks
    M, D = Marks(A.lens()), collections.defaultdict(collections.Counter)
    for p in M.points.values():
        if M.who(p['id']) == 'curator' and p.get('topic'):
            way = p['topic'][0] in WAY
            D[M.ts(p)[:10]].update({'way' if way else 'work': 1, 'fault': way and (p['act'] == 'reject' or 'negative' in p['more'])})
    E = collections.defaultdict(list)
    for e in stored():
        E[e['timestamp'][:10]].append(e)
    print('day; the curator\'s points; of 100 on the way of working; faults found there; texts and programs changed; launched; landed')
    for d in sorted(set(D) | set(E)):
        c, n = D[d], D[d]['way'] + D[d]['work']
        name = lambda k: ', '.join(e['of'].replace('climb batch ', '').replace('the record landing after ', 'record ') for e in E[d] if e['event'] == k)
        print('%s %4d %3d%% %4d %3d  %s | %s' % (d, n, 100 * c['way'] // max(n, 1), c['fault'], sum(e['event'] == 'changed' for e in E[d]), name('launched') or '-', name('landed') or '-'))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--lines']:
        parts = B.W.everything()[0]                                       # --put takes no part that goes on
        part = {t.id: parts[t.part] for t in B.texts()}
        for e in found():
            if not part[e['id']].open:
                print(json.dumps(e, ensure_ascii=False))
    elif len(a) == 2:
        for e in stored():
            if a[0] <= e['timestamp'][:len(a[0])] and e['timestamp'][:len(a[1])] <= a[1]:
                print(e['timestamp'][5:16].replace('T', ' '), e['event'], e['of'], e.get('commit', ''), e.get('subject', '')[:110])
    elif not a:
        days()
    else:
        print(__doc__)
