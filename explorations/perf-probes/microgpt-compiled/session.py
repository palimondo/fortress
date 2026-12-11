#!/usr/bin/env python3
"""session.py <out-dir> [from]: the table of run.sh session's timed runs (out/time-<prog>-t<n>-<variant>-r<round>.txt).

Each run's figure is the median, over its steady steps (step >= from, 100 by default), of the step and
Adam together, in ms.  For each program and thread count: each variant's figure in each round, the
median over the rounds, and against base, the difference inside each round (the runs of a round follow
one another) and the median of those differences, in ms and as a share of base.  Then the load average
(1 minute) at the start and at the end of each run."""
import glob, os, re, statistics, sys, collections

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
    return (statistics.median(xs) if xs else None), load0, load1, rc

def main():
    d = sys.argv[1]; frm = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    runs = collections.defaultdict(dict); loads = []
    for p in sorted(glob.glob(os.path.join(d, 'time-*-r*.txt'))):
        m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
        fig, l0, l1, rc = runfig(p, frm)
        runs[(m.group(1), int(m.group(2)))][(m.group(3), int(m.group(4)))] = fig
        loads.append((os.path.basename(p), l0, l1, rc))
    for key in sorted(runs):
        r = runs[key]; rounds = sorted({k[1] for k in r})
        print(f'## {key[0]} at FORTRESS_THREADS={key[1]}: median ms of step + Adam over steps >= {frm}')
        for v in ['base', 'notx', 'cc']:
            figs = [r.get((v, i)) for i in rounds]
            ok = [f for f in figs if f is not None]
            line = f'{v:5s} ' + ' '.join(f'{f:7.2f}' if f is not None else '      -' for f in figs)
            line += f'   median {statistics.median(ok):7.2f}' if ok else ''
            if v != 'base':
                diffs = [r[('base', i)] - r[(v, i)] for i in rounds if r.get(('base', i)) is not None and r.get((v, i)) is not None]
                base = statistics.median([r[('base', i)] for i in rounds if r.get(('base', i)) is not None])
                if diffs:
                    md = statistics.median(diffs)
                    line += f'   base - {v} per round: ' + ' '.join(f'{x:6.2f}' for x in diffs) + f'   median {md:6.2f} ms ({100 * md / base:4.1f}% of base)'
            print(line)
    print('## loads (1 minute) at the start and the end of each run')
    for name, l0, l1, rc in loads:
        print(f'{name:28s} {l0} {l1} {rc}')

main()
