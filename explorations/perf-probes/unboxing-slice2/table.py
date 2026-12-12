#!/usr/bin/env python3
"""table.py <out-dir> [from] [stat] [first-last] [base-label]: the table of session.sh's timed runs
(time-<prog>-t<n>-<variant>-r<round>.txt).  perf-probes/unboxing-slice2: a copy of perf-probes/naive-costs/table.py
whose pairs are taken against the label named last (base by default), and whose pairs of interest are
printed after (PAIRS below).

Each run's figure is a statistic (stat: median, the default, q1 or min), over its steady steps (step >=
from, 100 by default), of the step and Adam together, in ms.  Under load the lower quartile and the minimum
stand for the step's own cost better than the median, which other processes' time slices push up.
first-last, as 4-6, keeps only those rounds.  For each program and thread count: each variant's figure in each round and the
median over the rounds; against base, the difference inside each round (the runs of a round follow one
another) and the median of those differences, in ms and as a share of base.  Then each run's losses at
steps 1 and 2, its rc, and the 1-minute load average at its start and end."""
import glob, os, re, statistics, sys, collections
BASE = 'base'
# the pairs that the plan names (section 3): (a, b) prints the median over the rounds of a - b inside each round
PAIRS = [('f1', 'f1S'), ('f1', 'f1B1'), ('f1S', 'f1ST'), ('f1ST', 'f1STG'), ('f1S', 'f1STG'), ('f1B1', 'f1STG'),
         ('f1', 'f1STG'), ('f1STG', 'f1STGZ'), ('f1', 'f1Z'), ('f1STG', 'f1STGM'), ('f1STGM', 'f1STGMZ'),
         ('f0', 'f0S'), ('f0', 'f0STG'), ('f0S', 'f0STG'), ('f0', 'f1')]

def stat(xs, how):
    xs = sorted(xs)
    if how == 'min': return xs[0]
    if how == 'q1': return xs[(len(xs) - 1) // 4]
    return statistics.median(xs)

def runfig(path, frm, how='median'):
    xs = []; load0 = load1 = rc = None; losses = {}
    for line in open(path, errors='replace'):
        m = re.match(r'step (\d+) loss (\S+) step_us (\d+) adam_us (\d+)', line)
        if m:
            if int(m.group(1)) in (1, 2): losses[int(m.group(1))] = m.group(2)
            if int(m.group(1)) >= frm: xs.append((int(m.group(3)) + int(m.group(4))) / 1000)
        m = re.search(r"machine:.* load '([\d.]+)", line)
        if m: load0 = float(m.group(1))
        m = re.match(r"load after '([\d.]+)", line)
        if m: load1 = float(m.group(1))
        if line.startswith('rc='): rc = line.strip()
    return (stat(xs, how) if xs else None), load0, load1, rc, losses

def main():
    d = sys.argv[1]; frm = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    how = sys.argv[3] if len(sys.argv) > 3 else 'median'
    keep = (lambda r: True)
    global BASE
    if len(sys.argv) > 5: BASE = sys.argv[5]
    if len(sys.argv) > 4 and sys.argv[4] != 'all':
        lo, hi = map(int, sys.argv[4].split('-')); keep = (lambda r: lo <= r <= hi)
    runs = collections.defaultdict(dict); rows = []; order = []
    for p in sorted(glob.glob(os.path.join(d, 'time-*-r*.txt')), key=os.path.getmtime):
        m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
        if not keep(int(m.group(4))): continue
        fig, l0, l1, rc, losses = runfig(p, frm, how)
        v = m.group(3)
        if v not in order: order.append(v)
        runs[(m.group(1), int(m.group(2)))][(v, int(m.group(4)))] = fig
        rows.append((os.path.basename(p), l0, l1, rc, losses.get(1), losses.get(2)))
    for key in sorted(runs):
        r = runs[key]; rounds = sorted({k[1] for k in r})
        print(f'## {key[0]} at FORTRESS_THREADS={key[1]}: {how} ms of step + Adam over steps >= {frm}')
        bases = [r[(BASE, i)] for i in rounds if r.get((BASE, i)) is not None]
        for v in order:
            figs = [r.get((v, i)) for i in rounds]
            ok = [f for f in figs if f is not None]
            line = f'{v:5s} ' + ' '.join(f'{f:7.2f}' if f is not None else '      -' for f in figs)
            line += f'   median {statistics.median(ok):7.2f}' if ok else ''
            print(line)
        for a, b in PAIRS:
            diffs = [r[(a, i)] - r[(b, i)] for i in rounds if r.get((a, i)) is not None and r.get((b, i)) is not None]
            if diffs:
                md = statistics.median(diffs); ma = statistics.median([r[(a, i)] for i in rounds if r.get((a, i)) is not None])
                print(f'  {a:>7s} - {b:<8s} per round: ' + ' '.join(f'{x:6.2f}' for x in diffs) +
                      f'   median {md:6.2f} ms ({100 * md / ma:5.1f}% of {a})')
    print('## each run: losses at steps 1 and 2, rc, load (1 minute) at its start and end')
    for name, l0, l1, rc, a, b in rows:
        print(f'{name:30s} {a} {b} {rc} {l0} {l1}')

main()
