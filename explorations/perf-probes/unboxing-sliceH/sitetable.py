#!/usr/bin/env python3
"""sitetable.py <jfr-dir> <label>...: section 6's table of REPORT.md (perf-probes/unboxing-sliceH): for each program and
labelled recording, the MB a step (thousands of boxes) of the RR64 and ZZ32 boxes by class of site (sites.py's classes:
store, arith, cross, generic, cell, inmul, other), from jfr-<prog>-<label>.sites; a class under 0.05 MB is left out."""
import os, re, sys
d = sys.argv[1]; labels = sys.argv[2:]
COLS = [('RR64', 'store'), ('RR64', 'arith'), ('RR64', 'inmul'), ('RR64', 'other'), ('RR64', 'total'),
        ('ZZ32', 'arith'), ('ZZ32', 'cross'), ('ZZ32', 'inmul'), ('ZZ32', 'other'), ('ZZ32', 'total')]
print('| run | ' + ' | '.join(f'{t} {k}' for t, k in COLS) + ' |'); print('|---|' + '---|' * len(COLS))
for prog in ['c4', 'c5']:
    for l in labels:
        p = os.path.join(d, f'jfr-{prog}-{l}.sites')
        if not os.path.exists(p): continue
        cur = None; v = {}
        for line in open(p):
            m = re.match(r'## (\w+): ([\d.]+) MB a step, ([\d,]+) boxes', line)
            if m: cur = m.group(1); v[(cur, 'total')] = (float(m.group(2)), int(m.group(3).replace(',', ''))); continue
            if line.startswith('###'): cur = None; continue
            m = re.match(r'\s+(\w+)\s+[\d.]+%\s+([\d.]+) MB\s+([\d,]+) boxes', line)
            if m and cur: v[(cur, m.group(1))] = (float(m.group(2)), int(m.group(3).replace(',', '')))
        cells = []
        for k in COLS:
            x = v.get(k)
            cells.append(f'{x[0]:.1f} ({x[1] / 1000:.0f})' if x and x[0] >= 0.05 else '–')
        print(f'| {prog.upper()} {l} | ' + ' | '.join(cells) + ' |')
