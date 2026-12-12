#!/usr/bin/env python3
"""summary.py <time-dir> <from> [first-last]: the tables of REPORT.md (perf-probes/sized-bounds) from session.sh's
timed runs (time-<prog>-t<n>-<label>-r<round>.txt): each entry's fastest and median step + Adam over the steps
>= <from>, and the fastest step alone and Adam alone, the median over the rounds; then the pairs, each the median over the rounds of (option - base) inside
a round, in ms and as a share of the base's median, with the number of rounds, the range of the differences and
whether they keep one sign.  It also counts the runs that did not print the goldens' losses at steps 1 and 2
or did not end rc=0, and the runs that ended beside a process of the batch (their WARNING line); with
DROP_WARNED=1 those runs are left out.  A copy of perf-probes/unboxing-sliceH/summary.py with this probe's
labels and pairs."""
import glob, os, re, statistics, sys, collections
d = sys.argv[1]; frm = int(sys.argv[2])
keep = (lambda r: True)
if len(sys.argv) > 3:
    lo, hi = map(int, sys.argv[3].split('-')); keep = (lambda r: lo <= r <= hi)
drop = os.environ.get('DROP_WARNED') == '1'
progs = ['c4', 'c5']
GOLD = {1: '3.365966947584851', 2: '3.4242727838717717'}
bad = []; warned = []; loads = []
def runfig(path):
    xs = []; st = []; ad = []; ok = {1: False, 2: False}; rc = None; w = False
    for line in open(path, errors='replace'):
        m = re.match(r'step (\d+) loss (\S+) step_us (\d+) adam_us (\d+)', line)
        if m:
            k = int(m.group(1))
            if k in GOLD: ok[k] = (m.group(2) == GOLD[k])
            if k >= frm:
                xs.append((int(m.group(3)) + int(m.group(4))) / 1000); st.append(int(m.group(3)) / 1000); ad.append(int(m.group(4)) / 1000)
        elif line.startswith('rc='): rc = line.strip()
        elif line.startswith('WARNING'): w = True
        else:
            m = re.search(r"load '([\d.]+) ", line)
            if m and line.startswith('machine'): loads.append(float(m.group(1)))
    if not (ok[1] and ok[2] and rc == 'rc=0'): bad.append(os.path.basename(path))
    if w: warned.append(os.path.basename(path))
    if not xs or (w and drop): return None
    return {'min': min(xs), 'median': statistics.median(xs), 'min of the step alone': min(st), 'min of Adam alone': min(ad)}
HOWS = ('min', 'median', 'min of the step alone', 'min of Adam alone')
R = collections.defaultdict(dict); labels = []
for p in sorted(glob.glob(os.path.join(d, 'time-*-r*.txt'))):
    m = re.match(r'time-(\w+)-t(\d+)-(\w+)-r(\d+)\.txt', os.path.basename(p))
    if not m or m.group(1) not in progs or not keep(int(m.group(4))): continue
    f = runfig(p)
    for how in HOWS:
        R[(how, m.group(1), int(m.group(2)))][(m.group(3), int(m.group(4)))] = f[how] if f else None
    if m.group(3) not in labels: labels.append(m.group(3))
ORDER = ['F1', 'F1off', 'O', 'G', 'LvN', 'LvNoff', 'LvNs', 'LvNk', 'LvNkoff', 'LvNx', 'LvNO', 'LvNG', 'LvNkG', 'LvUZp', 'LpUZp', 'LpUZpi', 'LpUZpioff']
labels = [l for l in ORDER if l in labels] + [l for l in labels if l not in ORDER]
cols = [(p, n) for p in progs for n in (1, 4)]
for how in HOWS:
    print(f'\n{how}{"" if "alone" in how else " of step+Adam"} over steps >= {frm} (ms), median over the rounds [rounds]')
    print('| entry | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for l in labels:
        cells = []
        for p, n in cols:
            v = [x for (lb, r), x in R[(how, p, n)].items() if lb == l and x is not None]
            cells.append(f'{statistics.median(v):.2f} [{len(v)}]' if v else '-')
        print(f'| {l} | ' + ' | '.join(cells) + ' |')
PAIRS = [('O', 'F1', "layer 1, the upper bound on the floor: (F1, offset unchecked) - F1"),
         ('G', 'F1', "layer 1, the proven sites on the floor: (F1, proven sites by get) - F1"),
         ('LvNO', 'LvN', "layer 1, the upper bound on N: (N, offset unchecked) - N"),
         ('LvNG', 'LvN', "layer 1, the proven sites on N: (N, proven sites by get) - N"),
         ('LvNk', 'LvN', "layer 2, the sizes stamped: (N, kernels with the sizes as constants) - N"),
         ('LvNs', 'LvN', "layer 2's control, a kernel per layout, sizes passed: (N, kernels) - N"),
         ('LvNk', 'LvNs', "layer 2, the constants alone: (sizes as constants) - (sizes passed)"),
         ('LvNx', 'LvNk', "layer 2, the exact lengths tested: (N, constants, lengths tested) - (N, constants)"),
         ('LvNkoff', 'LvNk', "C2's two eliminations off, on the stamped kernels: (off) - (on)"),
         ('LvNoff', 'LvN', "C2's two eliminations off, on N as built: (off) - (on)"),
         ('F1off', 'F1', "C2's two eliminations off, on the floor: (off) - (on)"),
         ('LvNkG', 'LvN', "both layers on N: (N, constants, proven sites by get) - N"),
         ('LvNkG', 'LvNk', "layer 1 on layer 2: (N, constants, proven sites) - (N, constants)"),
         ('LvN', 'F1', "N on the floor: (F1+Lv+N) - F1"),
         ('LvNkG', 'F1', "N and both layers on the floor: (F1+Lv+N, constants, proven sites) - F1"),
         ('LvUZp', 'F1', "slice H's best on the floor: (F1+Lv+U+Z+p) - F1"),
         ('LpUZp', 'LvUZp', "slice H's best with plain access: (Lp+U+Z+p) - (Lv+U+Z+p)"),
         ('LpUZpi', 'LpUZp', "the counters in int slots, on plain access: (Lp+U+Z+p+i) - (Lp+U+Z+p)"),
         ('LpUZpi', 'LvUZp', "plain access and int counters on slice H's best: (Lp+U+Z+p+i) - (Lv+U+Z+p)"),
         ('LpUZpioff', 'LpUZpi', "C2's two eliminations off, on (Lp+U+Z+p+i): (off) - (on)"),
         ('LpUZpi', 'F1', "the Fortress leaf with plain access and int counters, on the floor: (Lp+U+Z+p+i) - F1"),
         ('LvNk', 'LpUZpi', "the stamped Java kernels against that Fortress leaf: (N, constants) - (Lp+U+Z+p+i)")]
for how in HOWS:
    print(f'\npairs by the {how} (ms): median over the rounds of (option - base) inside a round; share of the base; [rounds; range; signs]')
    print('| pair | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for a, b, text in PAIRS:
        cells = []
        for p, n in cols:
            t = R[(how, p, n)]
            ds = [t[(a, r)] - t[(b, r)] for (lb, r) in t if lb == a and (b, r) in t and t[(a, r)] is not None and t[(b, r)] is not None]
            bs = [t[(b, r)] for (lb, r) in t if lb == b and t[(b, r)] is not None]
            if not ds: cells.append('-'); continue
            md = statistics.median(ds); sign = 'all -' if all(x < 0 for x in ds) else 'all +' if all(x > 0 for x in ds) else 'mixed'
            cells.append(f'{md:+.2f} ({100 * md / statistics.median(bs):+.1f} %) [{len(ds)}; {min(ds):+.2f} to {max(ds):+.2f}; {sign}]')
        if any(c != '-' for c in cells): print(f'| {text} | ' + ' | '.join(cells) + ' |')
n = sum(len(v) for k, v in R.items() if k[0] == 'min')
print(f'\n{n} runs read; {len(bad)} not at the goldens or not rc=0{": " + ", ".join(bad) if bad else ""}; {len(warned)} ended beside a process of the batch'
      + (' (left out)' if drop else '') + (f'; loads at the runs\' starts {min(loads):.1f} to {max(loads):.1f}, median {statistics.median(loads):.1f}' if loads else ''))
