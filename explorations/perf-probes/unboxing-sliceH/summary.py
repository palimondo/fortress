#!/usr/bin/env python3
"""summary.py <time-dir> <from> [first-last]: the tables of section 1 of REPORT.md (perf-probes/unboxing-sliceH) from
session.sh's timed runs (time-<prog>-t<n>-<label>-r<round>.txt): each variant's minimum and median of step + Adam over
the steps >= <from>, the median over the rounds; then the pairs, each the median over the rounds of (option - base)
inside a round, in ms and as a share of the base's median, with the number of rounds, the range of the differences
and whether they keep one sign.  A copy of perf-probes/unboxing-slice2/summary.py with slice H's labels and pairs."""
import glob, os, re, statistics, sys, collections
d = sys.argv[1]; frm = int(sys.argv[2])
keep = (lambda r: True)
if len(sys.argv) > 3:
    lo, hi = map(int, sys.argv[3].split('-')); keep = (lambda r: lo <= r <= hi)
progs = ['c4', 'c5']
def runfig(path, how):
    xs = []
    for line in open(path, errors='replace'):
        m = re.match(r'step (\d+) loss (\S+) step_us (\d+) adam_us (\d+)', line)
        if m and int(m.group(1)) >= frm: xs.append((int(m.group(3)) + int(m.group(4))) / 1000)
    xs.sort()
    return (xs[0] if how == 'min' else statistics.median(xs)) if xs else None
R = collections.defaultdict(dict)
for p in glob.glob(os.path.join(d, 'time-*-r*.txt')):
    m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
    if not m or m.group(1) not in progs or not keep(int(m.group(4))): continue
    for how in ('min', 'median'):
        R[(how, m.group(1), int(m.group(2)))][(m.group(3), int(m.group(4)))] = runfig(p, how)
labels = ['F0', 'F0Lv', 'F0LvU', 'F1', 'S', 'Lv', 'LvUa', 'LvUac', 'LvU', 'LvUi', 'LvUZ', 'LvUiZ', 'LvUall', 'Uac', 'LvUp', 'LvUZp', 'STG', 'LvN']
cols = [(p, n) for p in progs for n in (1, 4)]
for how in ('min', 'median'):
    print(f'\n{how} of step+Adam over steps >= {frm} (ms), median over the rounds [rounds]')
    print('| variant | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for l in labels:
        cells = []
        for p, n in cols:
            v = [x for (lb, r), x in R[(how, p, n)].items() if lb == l and x is not None]
            cells.append(f'{statistics.median(v):.2f} [{len(v)}]' if v else '-')
        if any(c != '-' for c in cells): print(f'| {l} | ' + ' | '.join(cells) + ' |')
PAIRS = [('LvU', 'Lv', "**the combination's own gain:** (F1+Lv+U) - (F1+Lv)"),
         ('LvU', 'STG', "**against written text:** (F1+Lv+U) - (F1+S+T+G)"),
         ('LvU', 'LvN', "**against the natives:** (F1+Lv+U) - (F1+Lv+N)"),
         ('LvUZ', 'LvU', "Z on U: (F1+Lv+U+Z) - (F1+Lv+U)"),
         ('LvUZ', 'Lv', "U and Z: (F1+Lv+U+Z) - (F1+Lv)"),
         ('LvUZ', 'STG', "U and Z against written text: (F1+Lv+U+Z) - (F1+S+T+G)"),
         ('LvUZ', 'LvN', "U and Z against the natives: (F1+Lv+U+Z) - (F1+Lv+N)"),
         ('LvUa', 'Lv', "U's part a, the arithmetic: (Lv+Ua) - Lv"),
         ('LvUac', 'LvUa', "U's part c, the cells: (Lv+Uac) - (Lv+Ua)"),
         ('LvU', 'LvUac', "U's part r, the reads and writes: (Lv+U) - (Lv+Uac)"),
         ('LvUi', 'LvU', "rule i, the counters in int slots: (Lv+U+i) - (Lv+U)"),
         ('LvUiZ', 'LvUZ', "rule i with Z: (Lv+U+Z+i) - (Lv+U+Z)"),
         ('LvUall', 'LvU', "U on all of the library at RR64: (Lv+U, table all) - (Lv+U)"),
         ('Uac', 'F1', "U's a and c without the layout: (F1+Uac) - F1"),
         ('LvU', 'F1', "the combination on the floor: (F1+Lv+U) - F1"),
         ('LvUZ', 'F1', "U and Z on the floor: (F1+Lv+U+Z) - F1"),
         ('Lv', 'F1', "L on F1: (F1+Lv) - F1"),
         ('S', 'F1', "S on F1: (F1+S) - F1"),
         ('Lv', 'S', "decision A, the layout: (F1+Lv) - (F1+S)"),
         ('STG', 'F1', "slice 2's option: (F1+S+T+G) - F1"),
         ('LvN', 'F1', "slice 3's N: (F1+Lv+N) - F1"),
         ('LvUp', 'LvU', "rule p: (Lv+U+p) - (Lv+U)"),
         ('LvUZp', 'LvUZ', "rule p with Z: (Lv+U+Z+p) - (Lv+U+Z)"),
         ('LvUp', 'Lv', "U with p: (F1+Lv+U+p) - (F1+Lv)"),
         ('LvUZp', 'Lv', "U, Z and p: (F1+Lv+U+Z+p) - (F1+Lv)"),
         ('LvUZp', 'LvN', "U, Z and p against the natives: (F1+Lv+U+Z+p) - (F1+Lv+N)"),
         ('LvUZp', 'F1', "U, Z and p on the floor: (F1+Lv+U+Z+p) - F1"),
         ('F0LvU', 'F0', "F0: (F0+Lv+U) - F0"),
         ('F0Lv', 'F0', "F0: (F0+Lv) - F0"),
         ('F0LvU', 'F0Lv', "F0: the combination's own gain, (F0+Lv+U) - (F0+Lv)")]
for how in ('min', 'median'):
    print(f'\npair = median over the rounds of (option - base) inside each round, ms ({how}), and as a share of the base; [rounds; range; sign]')
    print('| pair | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for a, b, name in PAIRS:
        cells = []
        for p, n in cols:
            r = R[(how, p, n)]; rounds = sorted({k[1] for k in r})
            ds = [r[(a, i)] - r[(b, i)] for i in rounds if r.get((a, i)) is not None and r.get((b, i)) is not None]
            if not ds: cells.append('-'); continue
            md = statistics.median(ds); mb = statistics.median([r[(b, i)] for i in rounds if r.get((b, i)) is not None])
            sc = 'all +' if all(x > 0 for x in ds) else 'all -' if all(x < 0 for x in ds) else 'mixed'
            cells.append(f'{md:+.2f} ({100 * md / mb:+.1f} %) [{len(ds)}; {min(ds):+.2f} to {max(ds):+.2f}; {sc}]')
        if any(c != '-' for c in cells): print(f'| {name} | ' + ' | '.join(cells) + ' |')
