#!/usr/bin/env python3
"""What stood between the push of one climb batch run and the launch of the next, from the journals' times.

  between-runs.py        reads ../05/agents.tsv and runs.txt beside this file
One line a record landing: the commit stage's end before it, the landing's start, the end of its Land stage (the
record is on main and pushed), the end of its skill fixes and of its push (the skill is on main), its last agent,
and the first agent of the next batch run. Times are UTC, minutes count from the commit stage's end.
"""
import csv, datetime as D, os, re
here = os.path.dirname(os.path.abspath(__file__))
T = lambda s: D.datetime.fromisoformat(s[:19])
batch, land = [], []
for l in open(os.path.join(here, 'runs.txt')):
    m = re.match(r'(\S+)  (batch|landing)\s+(\S*)\s+(wf_\S+)\s+ended (\S+) \((.*?)\)', l)
    if m and '?' not in (m[1], m[5]): (batch if m[2] == 'batch' else land).append((m[1], m[3], m[4], m[5], m[6]))
ends = {}
for r in csv.DictReader(open(os.path.join(here, '../05/agents.tsv')), delimiter='\t'):
    if r['#kind'] != 'batch':
        k = (r['run'], r['label']); ends[k] = max(ends.get(k, ''), r['last'])
for s, n, run, e, last in sorted(land):
    if s < '2026-11-05': continue
    before = [b for b in batch if b[3] < s and b[4] == 'commit']
    nxt = [b for b in batch if b[0] > before[-1][3]] if before else []
    if not before: continue
    before = max(before, key=lambda b: b[3]); nxt = min((b for b in batch if b[0] > before[3]), default=None)
    t0 = T(before[3]); M = lambda t: '%4.0f' % ((T(t) - t0).total_seconds() / 60) if t else '   -'
    print('landing %-4s %s  after the commit stage of %-4s at %s:  starts %s  record on main %s  skill on main %s  ends %s  next run (%s) %s' % (
        n, run, before[1], before[3], M(s), M(ends.get((run, 'land'))), M(ends.get((run, 'push'))), M(e), nxt[1] if nxt else '-', M(nxt[0]) if nxt else '   -'))
