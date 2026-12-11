#!/usr/bin/env python3
"""perstep.py <out-dir> <prog>... : the bytes allocated per training step of each recorded run (run.sh jfr),
from its step lines (out/jfr-<prog>-<v>.txt) and its breakdown (out/jfr-<prog>-<v>.breakdown, the output of
jfr-breakdown.py).  Per step: the worker thread's whole allocation from its start to its last
jdk.ThreadAllocationStatistics event, over the steps of the run (600, the first step's warm-up included);
then that figure split by the sampled allocation's shares: the number boxes, the RR64 boxes, the ZZ32 boxes,
the tasks, and the double[] and Object[] arrays (the stores' Java arrays among them)."""
import re, sys, os

def shares(path):
    sh = {}; last = None; sec = ''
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
    return sh, last

def steps(path):
    n = 0
    for line in open(path, errors='replace'):
        if re.match(r'step \d+ loss', line): n += 1
    return n

out = sys.argv[1]
print(f'{"run":14s} {"steps":>5s} {"MB/step":>8s} {"box %":>6s} {"box MB":>7s} {"RR64 MB":>8s} {"ZZ32 MB":>8s} {"Bool MB":>8s} {"tasks MB":>8s} {"double[] MB":>11s} {"Object[] MB":>11s}')
for prog in sys.argv[2:]:
    for v in ['base', 'S', 'B']:
        b = os.path.join(out, f'jfr-{prog}-{v}.breakdown'); t = os.path.join(out, f'jfr-{prog}-{v}.txt')
        if not (os.path.exists(b) and os.path.exists(t)): continue
        sh, last = shares(b); n = steps(t)
        if not last or not n: continue
        per = last / n
        g = lambda k: sh.get(k, 0.0) * per
        print(f'{prog + " " + v:14s} {n:5d} {per:8.1f} {100 * sh.get("box part", 0):6.1f} {sh.get("box part", 0) * per:7.1f}'
              f' {g("box: fortress.FortressLibrary$RR64"):8.1f} {g("box: fortress.FortressLibrary$ZZ32"):8.1f} {g("box: fortress.FortressBuiltin$Boolean"):8.1f}'
              f' {g("tasks ($taskN)"):8.1f} {g("double[]"):11.2f} {g("java.lang.Object[]"):11.2f}')
