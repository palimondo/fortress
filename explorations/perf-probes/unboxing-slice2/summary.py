#!/usr/bin/env python3
"""summary.py <time-dir> <from> <progs, comma-separated>: the tables of section 1 of REPORT.md (perf-probes/unboxing-slice2) from
session.sh's timed runs: each variant's minimum and median of step + Adam over the steps >= <from>, the median over
the rounds; and the plan's pairs, each the median over the rounds of the difference inside a round, with the
number of rounds and whether the differences keep one sign."""
import glob, os, re, statistics, sys, collections
d = sys.argv[1]; frm = int(sys.argv[2]); progs = sys.argv[3].split(',')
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
    if m.group(1) not in progs: continue
    for how in ('min', 'median'):
        R[(how, m.group(1), int(m.group(2)))][(m.group(3), int(m.group(4)))] = runfig(p, how)
labels = ['f0', 'f0S', 'f0STG', 'f1', 'f1S', 'f1B1', 'f1ST', 'f1STG', 'f1STGM', 'f1STGZ', 'f1Z']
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
PAIRS = [('f1S', 'f1ST', "T's part (S+T against S)"), ('f1ST', 'f1STG', "G's own (S+T+G against S+T)"),
         ('f1STG', 'f1STGM', "M's own (S+T+G+M against S+T+G)"), ('f1STG', 'f1STGZ', "Z on T (S+T+G+Z against S+T+G)"),
         ('f1', 'f1Z', "Z alone (Z against F1)"), ('f1B1', 'f1STG', "against B1 (S+T+G against B1)"),
         ('f1S', 'f1STG', "the option against the store (S+T+G against S)"), ('f1', 'f1STG', "the option against F1"),
         ('f1', 'f1S', "S against F1"), ('f1', 'f1B1', "B1 against F1"),
         ('f0S', 'f0STG', "F0: the option against the store"), ('f0', 'f0STG', "F0: the option against F0"), ('f0', 'f0S', "F0: S against F0")]
for how in ('min', 'median'):
    print(f'\ngain = median over the rounds of (a - b) inside each round, ms ({how}), and as a share of a; [rounds; sign changes]')
    print('| pair | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for a, b, name in PAIRS:
        cells = []
        for p, n in cols:
            r = R[(how, p, n)]; rounds = sorted({k[1] for k in r})
            ds = [r[(a, i)] - r[(b, i)] for i in rounds if r.get((a, i)) is not None and r.get((b, i)) is not None]
            if not ds: cells.append('-'); continue
            md = statistics.median(ds); ma = statistics.median([r[(a, i)] for i in rounds if r.get((a, i)) is not None])
            sc = 'all +' if all(x > 0 for x in ds) else 'all -' if all(x < 0 for x in ds) else 'mixed'
            cells.append(f'{md:+.2f} ({100 * md / ma:+.0f} %) [{len(ds)}; {sc}]')
        print(f'| {name} | ' + ' | '.join(cells) + ' |')
