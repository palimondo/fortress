#!/usr/bin/env python3
"""perstep.py <out-dir> <prog>:<label>... : the bytes allocated per training step of each recorded run, and the
RR64 and ZZ32 boxes left by class of site.  perf-probes/unboxing-slice2: a copy of perf-probes/unboxed-store/
perstep.py that takes the runs as arguments (<out-dir>/jfr-<prog>-<label>.txt, the driver's step lines, and
<out-dir>/jfr-<prog>-<label>.breakdown, jfr-breakdown.py's output) and adds Boolean boxes, tuples and the
boxes by site.  Per step: the worker threads' whole allocation from their start to their last
jdk.ThreadAllocationStatistics event, over the steps of the run (600, the first step's warm-up included);
then that figure split by the sampled allocation's shares.  A box count is its MB over 24 bytes (RR64), 16
(ZZ32)."""
import re, sys, os

RULES = []
for line in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'box-sites.txt')):
    line = line.rstrip('\n')
    if line.strip() and not line.startswith('#'):
        c, rx = line.split('\t', 1); RULES.append((c, re.compile(rx)))

def box_class(site):
    for c, rx in RULES:
        if rx.search(site): return c
    return 'other'

def shares(path):
    """The breakdown's shares; the boxes' classes are made again from its site lines, by the rules of
    box-sites.txt as they are now."""
    sh = {}; last = None; sec = ''; cls = {}
    for line in open(path):
        if line.startswith('#'):
            sec = line
            m = re.search(r'; (\d+) MB allocated by them from their start', line)
            if m: last = float(m.group(1))
            continue
        if sec.startswith('## allocation by class'):
            m = re.match(r'\s*([\d.]+)%\s+\d+ MB\s+(.*)', line)
            if m: sh[m.group(2).strip()] = float(m.group(1)) / 100
        elif sec.startswith('## allocation by part'):
            m = re.match(r'(\w+)\s+([\d.]+)%', line)
            if m: sh[m.group(1) + ' part'] = float(m.group(2)) / 100
        elif sec.startswith('## boxes by site'):
            m = re.match(r'site\s+(\w+)\s+([\d.]+)%\s+\S+(?: \S+)?\s{2,}(.*)', line)
            if m:
                k = (m.group(1), box_class(m.group(3).strip()))
                cls[k] = cls.get(k, 0.0) + float(m.group(2)) / 100
    return sh, last, cls

def steps(path):
    return sum(1 for line in open(path, errors='replace') if re.match(r'step \d+ loss', line))

out = sys.argv[1]; runs = sys.argv[2:]
CLASSES = ['store read', 'arithmetic', 'crossing', 'generic place', 'cell', 'other']
print(f'{"run":16s} {"MB/step":>8s} {"box %":>6s} {"box MB":>7s} {"RR64 MB":>8s} {"ZZ32 MB":>8s} {"Bool MB":>8s} {"tasks MB":>8s} {"tuples MB":>9s} {"double[] MB":>11s} {"Object[] MB":>11s}')
rows = []
for run in runs:
    prog, label = run.split(':')
    b = os.path.join(out, f'jfr-{prog}-{label}.breakdown'); t = os.path.join(out, f'jfr-{prog}-{label}.txt')
    if not (os.path.exists(b) and os.path.exists(t)): print(f'{run}: missing'); continue
    sh, last, cls = shares(b); n = steps(t)
    if not last or not n: print(f'{run}: no total'); continue
    per = last / n
    g = lambda k: sh.get(k, 0.0) * per
    print(f'{run:16s} {per:8.1f} {100 * sh.get("box part", 0):6.1f} {sh.get("box part", 0) * per:7.1f}'
          f' {g("box: fortress.FortressLibrary$RR64"):8.1f} {g("box: fortress.FortressLibrary$ZZ32"):8.1f} {g("box: fortress.FortressBuiltin$Boolean"):8.1f}'
          f' {g("tasks ($taskN)"):8.1f} {g("tuples"):9.1f} {g("double[]"):11.2f} {g("java.lang.Object[]"):11.2f}')
    rows.append((run, per, cls))
print()
print('## RR64 and ZZ32 boxes left a step, by class of site: MB (thousands of boxes)')
print(f'{"run":16s} ' + ' '.join(f'{k + " " + c:>22s}' for k in ('RR64', 'ZZ32') for c in CLASSES))
for run, per, cls in rows:
    cells = []
    for k, size in (('RR64', 24), ('ZZ32', 16)):
        for c in CLASSES:
            mb = cls.get((k, c), 0.0) * per
            cells.append(f'{mb:8.2f} ({1e3 * mb / size:7.1f}k)' if mb else f'{"-":>22s}')
    print(f'{run:16s} ' + ' '.join(f'{x:>22s}' for x in cells))
