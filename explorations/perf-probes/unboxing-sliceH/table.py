#!/usr/bin/env python3
"""table.py <out-dir> [from] [stat] [first-last]: the table of session.sh's timed runs (time-<prog>-t<n>-<label>-r<round>.txt).
Slice 3's copy of perf-probes/naive-costs/table.py, with slice H's pairs.

Each run's figure is a statistic (stat: min, the default, median or q1), over its steady steps (step >= from,
100 by default), of the step and Adam together, in ms.  first-last, as 4-6, keeps only those rounds.  For each
program and thread count: each label's figure in each round and the median over the rounds; then each pair of
PAIRS, the difference (first - second) inside each round (the runs of a round follow one another), and the
median of those differences, in ms and as a share of the second.  Then each run's losses at steps 1 and 2, its
rc, and the 1-minute load average at its start and end."""
import glob, os, re, statistics, sys, collections

PAIRS = [('LvU', 'Lv'), ('LvU', 'STG'), ('LvU', 'LvN'), ('LvUZ', 'LvU'), ('LvUi', 'LvU'), ('LvUiZ', 'LvUi'),
         ('LvUa', 'Lv'), ('LvUac', 'LvUa'), ('LvU', 'LvUac'), ('LvU', 'F1'), ('LvUi', 'F1'), ('Lv', 'F1'), ('S', 'F1'),
         ('Lv', 'S'), ('LvN', 'F1'), ('STG', 'F1'), ('STG', 'S'), ('LvN', 'LvUi'), ('Uac', 'F1'), ('LvUall', 'LvU'), ('LvUiZ', 'LvUZ'),
         ('F0LvU', 'F0'), ('F0Lv', 'F0'), ('F0LvU', 'F0Lv')]

def stat(xs, how):
    xs = sorted(xs)
    if how == 'min': return xs[0]
    if how == 'q1': return xs[(len(xs) - 1) // 4]
    return statistics.median(xs)

def runfig(path, frm, how):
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
    how = sys.argv[3] if len(sys.argv) > 3 else 'min'
    keep = (lambda r: True)
    if len(sys.argv) > 4:
        lo, hi = map(int, sys.argv[4].split('-')); keep = (lambda r: lo <= r <= hi)
    runs = collections.defaultdict(dict); rows = []; order = []
    for p in sorted(glob.glob(os.path.join(d, 'time-*-r*.txt')), key=os.path.getmtime):
        m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
        if not m or not keep(int(m.group(4))): continue
        fig, l0, l1, rc, losses = runfig(p, frm, how)
        v = m.group(3)
        if v not in order: order.append(v)
        runs[(m.group(1), int(m.group(2)))][(v, int(m.group(4)))] = fig
        rows.append((os.path.basename(p), l0, l1, rc, losses.get(1), losses.get(2)))
    for key in sorted(runs):
        r = runs[key]; rounds = sorted({k[1] for k in r})
        print(f'## {key[0]} at FORTRESS_THREADS={key[1]}: {how} ms of step + Adam over steps >= {frm}, rounds {rounds[0]}-{rounds[-1]}')
        med = {}
        for v in order:
            figs = [r.get((v, i)) for i in rounds]
            ok = [f for f in figs if f is not None]
            if not ok: continue
            med[v] = statistics.median(ok)
            print(f'{v:7s} ' + ' '.join(f'{f:7.2f}' if f is not None else '      -' for f in figs) + f'   median {med[v]:7.2f}')
        for a, b in PAIRS:
            diffs = [r[(a, i)] - r[(b, i)] for i in rounds if r.get((a, i)) is not None and r.get((b, i)) is not None]
            if diffs:
                md = statistics.median(diffs)
                print(f'  {a:6s} - {b:6s}: ' + ' '.join(f'{x:6.2f}' for x in diffs)
                      + f'   median {md:6.2f} ms ({100 * md / med[b]:6.1f}% of {b}); spread {min(diffs):.2f} to {max(diffs):.2f}')
    print('## each run: load (1 minute) at its start and end, rc, losses at steps 1 and 2')
    bad = 0
    for name, l0, l1, rc, a, b in rows:
        ok = (a, b) == ('3.365966947584851', '3.4242727838717717') and rc == 'rc=0'
        bad += not ok
        print(f'{name:34s} {l0} {l1} {rc} {a} {b}{"" if ok else "   <-- NOT THE GOLDENS OR rc"}')
    print(f'## {len(rows)} runs, {bad} not at the goldens or not rc=0; loads {min(x[1] for x in rows if x[1] is not None)} to {max(x[2] for x in rows if x[2] is not None)}')

main()
