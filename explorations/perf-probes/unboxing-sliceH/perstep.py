#!/usr/bin/env python3
"""perstep.py <out-dir> <label>...: the bytes allocated per training step of each recorded run (run.sh jfr, its
files copied as jfr-<prog>-<label>.{txt,breakdown}), from its step lines and its breakdown (jfr-breakdown.py's
output).  Slice 3's copy of perf-probes/unboxed-store/perstep.py, for any labels (slice H: the steady steps are 300 to the run's end).  Per step: the worker thread's whole
allocation from its start to its last jdk.ThreadAllocationStatistics event, over the run's steps (600, the
first step's warm-up and the loading of the weights included: the store report's figure, the last column);
and the window figure, the first: the worker thread's exact allocation rate over the recording (between its
first and last jdk.ThreadAllocationStatistics events) times the mean of step plus Adam over steps 300 to 600,
the steady steps that the recording covers.  The window figure is split by the sampled allocation's shares
(also the recording's): the number boxes, the RR64, ZZ32 and Boolean boxes, the tasks, the tuples, and the
double[] and Object[] arrays."""
import re, sys, os

def shares(path):
    sh = {}; last = None; sec = ''; rate = None
    for line in open(path):
        if line.startswith('#'):
            sec = line
            m = re.search(r'; (\d+) MB allocated by them from their start', line)
            if m: last = float(m.group(1))
            m = re.search(r'\): (\d+) MB/s over', line)
            if m: rate = float(m.group(1))
            continue
        if sec.startswith('## allocation by class'):
            m = re.match(r'\s*([\d.]+)%\s+\d+ MB\s+(.*)', line)
            if m: sh[m.group(2).strip()] = float(m.group(1)) / 100
        elif sec.startswith('## allocation by part'):
            m = re.match(r'(\w+)\s+([\d.]+)%', line)
            if m: sh[m.group(1) + ' part'] = float(m.group(2)) / 100
    return sh, last, rate

def steps(path):
    n = 0; late = []
    for line in open(path, errors='replace'):
        m = re.match(r'step (\d+) loss \S+ step_us (\d+) adam_us (\d+)', line)
        if m:
            n += 1
            if int(m.group(1)) >= 300: late.append((int(m.group(2)) + int(m.group(3))) / 1e6)
    return n, (sum(late) / len(late) if late else None)

out = sys.argv[1]
print(f'{"run":14s} {"steps":>5s} {"MB/step":>8s} {"box %":>6s} {"box MB":>7s} {"RR64 MB":>8s} {"ZZ32 MB":>8s} {"Bool MB":>8s} {"tasks MB":>8s} {"tuples MB":>9s} {"double[] MB":>11s} {"Object[] MB":>11s} {"from start":>12s}')
for prog in ['c4', 'c5']:
    for v in sys.argv[2:]:
        b = os.path.join(out, f'jfr-{prog}-{v}.breakdown'); t = os.path.join(out, f'jfr-{prog}-{v}.txt')
        if not (os.path.exists(b) and os.path.exists(t)): continue
        sh, last, rate = shares(b); n, sec = steps(t)
        if not last or not n: continue
        per = last / n
        win = rate * sec if rate and sec else float('nan')
        g = lambda k: sh.get(k, 0.0) * win
        print(f'{prog + " " + v:14s} {n:5d} {win:8.1f} {100 * sh.get("box part", 0):6.1f} {sh.get("box part", 0) * win:7.1f}'
              f' {g("box: fortress.FortressLibrary$RR64"):8.1f} {g("box: fortress.FortressLibrary$ZZ32"):8.1f} {g("box: fortress.FortressBuiltin$Boolean"):8.1f}'
              f' {g("tasks ($taskN)"):8.1f} {g("tuples"):9.1f} {g("double[]"):11.2f} {g("java.lang.Object[]"):11.2f} {per:12.1f}')
