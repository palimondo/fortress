#!/usr/bin/env python3
"""kernel-time.py <dir> [steady-steps]: the product's kernels alone, from runs with -Dfortress.sb.time=true and
-Dfortress.sb.time.from=<the products of the first 100 steps> (files ktime-<prog>-<label>-r<round>.txt): the
nanoseconds per multiply-add and the kernels' milliseconds a step over the steady steps (200 by default), each
the median over the rounds; then the pairs inside a round.  The timer is SizedBounds.mulK's, two calls of
System.nanoTime around each product's kernel."""
import glob, os, re, statistics, sys, collections
d = sys.argv[1]; steady = int(sys.argv[2]) if len(sys.argv) > 2 else 200
R = collections.defaultdict(dict)
for p in sorted(glob.glob(os.path.join(d, 'ktime-*-r*.txt'))):
    m = re.match(r'ktime-(\w+?)-(\w+)-r(\d+)\.txt', os.path.basename(p))
    for line in open(p, errors='replace'):
        k = re.match(r'\[sb\] kernels from product \d+: (\d+) products, (\d+) multiply-adds, (\d+) ns', line)
        if k and int(k.group(1)) > 0:
            R[(m.group(1), m.group(2))][int(m.group(3))] = (int(k.group(3)) / int(k.group(2)), int(k.group(3)) / steady / 1e6, int(k.group(1)) / steady, int(k.group(2)) / steady)
progs = sorted({k[0] for k in R}); labels = []
for k in R:
    if k[1] not in labels: labels.append(k[1])
ORDER = ['LvNo', 'LvNooff', 'LvNs', 'LvNk', 'LvNkoff', 'LvNx']
labels = [l for l in ORDER if l in labels] + [l for l in labels if l not in ORDER]
print('| entry | ' + ' | '.join(f'{p.upper()}: ns a multiply-add | {p.upper()}: kernels, ms a step' for p in progs) + ' |')
print('|---|' + '---|---|' * len(progs))
for l in labels:
    cells = []
    for p in progs:
        v = R.get((p, l), {})
        cells += [f'{statistics.median(x[0] for x in v.values()):.3f} [{len(v)}]', f'{statistics.median(x[1] for x in v.values()):.3f}'] if v else ['-', '-']
    print(f'| {l} | ' + ' | '.join(cells) + ' |')
for p in progs:
    v = next((R[(p, l)] for l in labels if R.get((p, l))), None)
    if v: x = next(iter(v.values())); print(f'{p}: {x[2]:.1f} products and {x[3]:.0f} multiply-adds a step')
PAIRS = [('LvNs', 'LvNo', 'a kernel per layout, sizes passed, against one loop with strides read at run time'),
         ('LvNk', 'LvNo', 'the sizes stamped, against one loop with strides read at run time'),
         ('LvNk', 'LvNs', 'the sizes stamped against the sizes passed'),
         ('LvNx', 'LvNk', 'the exact lengths tested, on the stamped kernels'),
         ('LvNkoff', 'LvNk', "C2's two eliminations off, on the stamped kernels"),
         ('LvNooff', 'LvNo', "C2's two eliminations off, on the one loop")]
print('\npairs: median over the rounds of (option - base) inside a round, ns a multiply-add; share of the base; [rounds; range; signs]')
print('| pair | ' + ' | '.join(p.upper() for p in progs) + ' |'); print('|---|' + '---|' * len(progs))
for a, b, text in PAIRS:
    cells = []
    for p in progs:
        A = R.get((p, a), {}); B = R.get((p, b), {})
        ds = [A[r][0] - B[r][0] for r in A if r in B]
        if not ds: cells.append('-'); continue
        md = statistics.median(ds); base = statistics.median(x[0] for x in B.values())
        sign = 'all -' if all(x < 0 for x in ds) else 'all +' if all(x > 0 for x in ds) else 'mixed'
        cells.append(f'{md:+.3f} ({100 * md / base:+.1f} %) [{len(ds)}; {min(ds):+.3f} to {max(ds):+.3f}; {sign}]')
    print(f'| {text}: ({a}) - ({b}) | ' + ' | '.join(cells) + ' |')
