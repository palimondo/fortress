#!/usr/bin/env python3
"""pushes.py: every push of `main` since 19 August 2026, from GitHub's own log, set against the climb batches' landings.

  pushes.py LOG         prints: the pushes by month and the forced ones; for each batch whose code reached GitHub before the
                        commit with its gate's tables, that code; and how long the merge stage (the gather) and the time from
                        its start to the landing's push took
  LOG is a file for the log of GitHub, some 600 KB. If it is not there, it is fetched with gh, in about a minute. Give a path
  under tmp/. The gathers' times are read from the workbench's lens "workers".

Read "pushed earlier" with the titles: a commit that a worker landed by itself, tests run, stands in the list too, since the
script knows only that it lay between two landings. The numbers of REPORT.md are of 26 December 2026, 08:42 UTC.
"""
import collections, datetime, glob, json, os, statistics, subprocess, sys

ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
WORKERS = '/home/user/fortress-transcripts-blinded/workbench/workers/*.jsonl'
CODE = ['ProjectFortress', 'Library', 'bin', 'SpecData', 'build.xml']


def when(s):
    return datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))


def git(*a):
    return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True).stdout


def log_of_github(path):
    if not os.path.exists(path):
        out = subprocess.run(['gh', 'api', '--paginate', 'repos/palimondo/fortress/activity?ref=refs/heads/main&per_page=100',
                              '--jq', '.[] | [.timestamp,.activity_type,.before,.after] | @tsv'], capture_output=True, text=True, check=True).stdout
        with open(path, 'w') as f:
            f.write(out)
    with open(path) as f:
        return [l.rstrip('\n').split('\t') for l in f][::-1]


def main(path):
    log = log_of_github(path)
    print('pushes by month:', dict(collections.Counter(t[:7] for t, *_ in log)))
    print('forced:', ', '.join(t[:16] for t, kind, *_ in log if kind == 'force_push'))
    pushed = {}
    for t, kind, before, after in log:
        if kind != 'branch_creation':
            for c in git('rev-list', f'{before}..{after}').split():
                pushed[c] = when(t)
    landings = []
    for summary in glob.glob(ROOT + '/explorations/compile-ladder/climb-batch-*/gate/summary.txt'):
        first = git('log', '--reverse', '--format=%H %cI', '--diff-filter=A', '--', summary).split('\n')[0].split()
        if first and first[0] in pushed:
            landings.append((when(first[1]), summary.split('/')[-3], first[0]))
    landings.sort()
    code = [l.split('|', 2) for l in git('log', '--no-merges', '--format=%H|%cI|%s', '--after=2026-09-15', 'main', '--', *CODE).splitlines()]
    print(f'\nbatch runs with the tables of a gate: {len(landings)}. Code that reached GitHub before them:')
    start = None
    for t, batch, h in landings:
        low = max(t - datetime.timedelta(hours=12), start or t - datetime.timedelta(hours=12))
        early = [(d, c, s) for c, d, s in code if low < when(d) <= t and c in pushed and (pushed[h] - pushed[c]).total_seconds() > 30]
        if early:
            print(f'  {batch}, landing pushed {pushed[h]:%m-%d %H:%M}')
            for d, c, s in reversed(early):
                print(f'      {c[:10]} pushed {pushed[c]:%m-%d %H:%M}  {s[:90]}')
        start = t
    gathers = {}
    for f in glob.glob(WORKERS):
        for l in open(f):
            d = json.loads(l)
            if str(d.get('description', '')).startswith('gather') and d.get('end'):
                gathers[d['runId'], d['agentId']] = (when(d['start']), when(d['end']))
    spans = []
    for t, batch, h in landings:
        g = [x for x in sorted(gathers.values()) if 0 < (pushed[h] - x[0]).total_seconds() < 9 * 3600]
        if g:
            spans.append(((g[-1][1] - g[-1][0]).total_seconds() / 60, (pushed[h] - g[-1][0]).total_seconds() / 60, batch))
    if spans:
        print(f'\n{len(spans)} runs with a gather in the lens. Median: the gather {statistics.median(s[0] for s in spans):.0f} min, from its start '
              f'to the landing\'s push {statistics.median(s[1] for s in spans):.0f} min')
        print('the longest from start to push:', ', '.join(f'{b} {m:.0f} min' for _, m, b in sorted(spans, key=lambda s: -s[1])[:5]))


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    main(sys.argv[1])
