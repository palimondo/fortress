#!/usr/bin/env python3
"""walk-table.py <out-dir>: the table of walk-session.sh's runs (walk-<variant>-t<n>-r<round>.txt).

For each thread count and quick check: each variant's ms of the check's second timed step (step2, after
the JIT's warm-up of the first) and its own total seconds, in each round; then each run's start load."""
import glob, os, re, sys, collections

def main():
    d = sys.argv[1]
    rows = collections.defaultdict(dict); loads = []
    for p in sorted(glob.glob(os.path.join(d, 'walk-*-t*-r*.txt'))):
        m = re.match(r'walk-(\w+)-t(\d+)-r(\d+)\.txt', os.path.basename(p))
        v, n, r = m.group(1), int(m.group(2)), int(m.group(3))
        for line in open(p, errors='replace'):
            q = re.match(r'rc=(\d+) secs=(\d+) (\w+) total=(\d+) step2=(\d+)ms threads=\d+ load=([\d.]+)', line)
            if q:
                rows[(n, q.group(3))][(v, r)] = (int(q.group(5)), int(q.group(4)), q.group(1), q.group(6))
    for key in sorted(rows):
        print(f'## {key[1]} at FORTRESS_THREADS={key[0]}: step2 ms (total s) by round, rc, load at start')
        for v in sorted({k[0] for k in rows[key]}, key=lambda x: (x != 'base', x)):
            cells = [f'{rows[key][(v, r)][0]:6d} ({rows[key][(v, r)][1]:3d}) rc={rows[key][(v, r)][2]} {rows[key][(v, r)][3]}'
                     for r in sorted({k[1] for k in rows[key] if k[0] == v})]
            print(f'{v:5s} ' + ' | '.join(cells))

main()
