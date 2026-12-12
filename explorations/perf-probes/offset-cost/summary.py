#!/usr/bin/env python3
"""summary.py <time-dir> <from> [first-last]: the tables of REPORT.md (perf-probes/offset-cost) from session.sh's
timed runs (time-<prog>-t<n>-<label>-r<round>.txt): each entry's fastest and median step + Adam over the steps
>= <from>, and the fastest step alone and Adam alone, the median over the rounds; then the pairs, each the median over the rounds of (option - base) inside
a round, in ms and as a share of the base's median, with the number of rounds, the range of the differences and
whether they keep one sign.  It also counts the runs that did not print the goldens' losses at steps 1 and 2
or did not end rc=0, and the runs that ended beside a process of the batch (their WARNING line); with
DROP_WARNED=1 those runs are left out.  A copy of perf-probes/sized-bounds/summary.py with this probe's
labels and pairs, and the share of O's gain that each variant keeps: for a variant V on a floor F, with V's
own floor-less-check VO where V changes more than the check, 1 - (V - VO) / (F - O) from the medians of the
paired differences; for L, which changes the check alone, (F - L) / (F - O)."""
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
ORDER = ['N', 'NO', 'NL', 'NC', 'NCO', 'NB', 'NBO', 'NLB', 'P', 'PO', 'PL', 'PC', 'PCO', 'PB', 'PBO', 'PLB']
labels = [l for l in ORDER if l in labels] + [l for l in labels if l not in ORDER]
cols = [(p, n) for p in progs for n in (1, 4) if any(k[2] == n for k in R)]
for how in HOWS:
    print(f'\n{how}{"" if "alone" in how else " of step+Adam"} over steps >= {frm} (ms), median over the rounds [rounds]')
    print('| entry | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for l in labels:
        cells = []
        for p, n in cols:
            v = [x for (lb, r), x in R[(how, p, n)].items() if lb == l and x is not None]
            cells.append(f'{statistics.median(v):.2f} [{len(v)}]' if v else '-')
        print(f'| {l} | ' + ' | '.join(cells) + ' |')
PAIRS = []
for f, fl in (('N', "on N"), ('P', "on the leaf (LpUZpi)")):
    PAIRS += [(f + 'O', f, f"{fl}: O, the check removed: O - F"),
              (f + 'L', f, f"{fl}: L, offset written with plain < tests: L - F"),
              (f + 'L', f + 'O', f"{fl}: what L leaves of the check: L - O"),
              (f + 'C', f, f"{fl}: C, ZZ32 comparisons as JVM compares: C - F"),
              (f + 'CO', f, f"{fl}: C with the check removed: CO - F"),
              (f + 'C', f + 'CO', f"{fl}: the check under C: C - CO"),
              (f + 'B', f, f"{fl}: B, two canonical Booleans: B - F"),
              (f + 'BO', f, f"{fl}: B with the check removed: BO - F"),
              (f + 'B', f + 'BO', f"{fl}: the check under B: B - BO"),
              (f + 'LB', f, f"{fl}: L and B: LB - F"),
              (f + 'LB', f + 'BO', f"{fl}: the check under L and B: LB - BO"),
              (f + 'C', f + 'O', f"{fl}: C against O: C - O"),
              (f + 'B', f + 'O', f"{fl}: B against O: B - O"),
              (f + 'LB', f + 'O', f"{fl}: L and B against O: LB - O")]
SHARES = []
for f in ('N', 'P'):
    SHARES += [(f + 'L', f, f + 'O', 'L'), (f + 'C', f + 'CO', f + 'O', 'C'), (f + 'B', f + 'BO', f + 'O', 'B'),
               (f + 'LB', f + 'BO', f + 'O', 'L and B')]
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
def med(how, p, n, a, b):
    t = R[(how, p, n)]
    ds = [t[(a, r)] - t[(b, r)] for (lb, r) in t if lb == a and (b, r) in t and t[(a, r)] is not None and t[(b, r)] is not None]
    return statistics.median(ds) if ds else None
for how in ('min', 'median'):
    print(f'\nshare of O\'s gain kept, by the {how}: 1 - (V - V without the check) / (F - O), the medians of the paired differences')
    print('| floor, variant | ' + ' | '.join(f'{p.upper()} t{n}' for p, n in cols) + ' |'); print('|---|' + '---|' * len(cols))
    for v, vo, o, name in SHARES:
        f = 'N' if v.startswith('N') else 'P'
        cells = []
        for p, n in cols:
            dO = med(how, p, n, o, f); dV = med(how, p, n, v, vo) if v != vo else None
            if name == 'L': dV = med(how, p, n, v, o)
            cells.append('-' if dO is None or dV is None or dO == 0 else f'{100 * (1 + dV / dO):.0f} % (O {dO:+.2f}, left {dV:+.2f})')
        if any(c != '-' for c in cells): print(f"| {'N' if f == 'N' else 'leaf'}, {name} | " + ' | '.join(cells) + ' |')
n = sum(len(v) for k, v in R.items() if k[0] == 'min')
print(f'\n{n} runs read; {len(bad)} not at the goldens or not rc=0{": " + ", ".join(bad) if bad else ""}; {len(warned)} ended beside a process of the batch'
      + (' (left out)' if drop else '') + (f'; loads at the runs\' starts {min(loads):.1f} to {max(loads):.1f}, median {statistics.median(loads):.1f}' if loads else ''))
