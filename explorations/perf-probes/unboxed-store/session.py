#!/usr/bin/env python3
"""session.py <out-dir> [from]: the table of run.sh session's timed runs (out/time-<prog>-t1-<variant>-r<round>.txt),
for the variants base, S (store.patch) and B (arith.patch).  A copy of the speed probe's session.py
(explorations/perf-probes/microgpt-compiled/session.py at 4db74d73cc), with this probe's variants and pairs.

Each run's figure is the median, over its steady steps (step >= from, 100 by default), of the step and Adam
together, in ms; a second table takes each run's fastest steady step instead, the figure least moved by
other processes on a loaded machine.  For each program: each variant's figure in each round, and the median over the rounds;
then each pair's difference inside each round (the runs of a round follow one another) and the median of
those differences, in ms and as a share of the first of the pair.  Then the load average (1 minute) at the
start and at the end of each run, and its rc."""
import glob, os, re, statistics, sys, collections

KIND = 'median'

def runfig(path, frm):
    xs = []; load0 = load1 = rc = None
    for line in open(path, errors='replace'):
        m = re.match(r'step (\d+) loss \S+ step_us (\d+) adam_us (\d+)', line)
        if m and int(m.group(1)) >= frm: xs.append((int(m.group(2)) + int(m.group(3))) / 1000)
        m = re.search(r"machine:.* load '([\d.]+)", line)
        if m: load0 = float(m.group(1))
        m = re.match(r"load after '([\d.]+)", line)
        if m: load1 = float(m.group(1))
        if line.startswith('rc='): rc = line.strip()
    return ((statistics.median(xs) if KIND == 'median' else min(xs)) if xs else None), load0, load1, rc

def main():
    global KIND
    for KIND in ['median', 'min']:
        table(KIND)

def table(kind):
    d = sys.argv[1]; frm = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    runs = collections.defaultdict(dict); loads = []
    for p in sorted(glob.glob(os.path.join(d, 'time-*-r*.txt'))):
        m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
        fig, l0, l1, rc = runfig(p, frm)
        runs[m.group(1)][(m.group(3), int(m.group(4)))] = fig
        loads.append((os.path.basename(p), l0, l1, rc))
    for prog in sorted(runs):
        r = runs[prog]; rounds = sorted({k[1] for k in r})
        variants = [v for v in ['base', 'S', 'B'] if any((v, i) in r for i in rounds)]
        what = 'median' if kind == 'median' else 'fastest'
        print(f'## {prog} at FORTRESS_THREADS=1: {what} ms of step + Adam over steps >= {frm}')
        med = {}
        for v in variants:
            figs = [r.get((v, i)) for i in rounds]
            ok = [f for f in figs if f is not None]
            med[v] = statistics.median(ok) if ok else None
            print(f'{v:5s} ' + ' '.join(f'{f:7.2f}' if f is not None else '      -' for f in figs)
                  + (f'   median {med[v]:7.2f}' if ok else ''))
        for a, b in [('base', 'S'), ('S', 'B'), ('base', 'B')]:
            if a not in variants or b not in variants: continue
            diffs = [r[(a, i)] - r[(b, i)] for i in rounds if r.get((a, i)) is not None and r.get((b, i)) is not None]
            if diffs:
                md = statistics.median(diffs)
                print(f'{a} - {b} per round: ' + ' '.join(f'{x:6.2f}' for x in diffs)
                      + f'   median {md:6.2f} ms ({100 * md / med[a]:5.1f}% of {a})')
    if kind != 'median': return
    print('## loads (1 minute) at the start and the end of each run, and its rc')
    for name, l0, l1, rc in loads:
        print(f'{name:28s} {l0} {l1} {rc}')

main()
