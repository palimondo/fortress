#!/usr/bin/env python3
"""Distribution statistics of benchmark samples, per process and across processes
(proposal 3 of explorations/reviews/swift-benchmarking-method-2026-12-14.md).

Input: one file per JVM process, whose lines `<label> (pass|sweep|step) <i>: <us> us [at <ns>]`
are samples (the CC64 benchmark forms of explorations/cc64-stress/ print them); other lines are
ignored. A series is a (label, unit) pair. With --appendix, the file is a review note instead, and
its "Appendix A" series (`run N <label>: <ms> ...`, continuation lines indented) are read, each run
a process, the unit taken from the paragraph above ("per sweep" or a 16-sweep pass).

Per process and series: n, min, p05, p10, q1, median, q3, p90, max (R-1 quantiles, the inverse
empirical distribution), the count above the top fence Q3 + 1.5 IQR, lag-1 and n_eff = n (1-r)/(1+r),
and the delta-encoded ventiles (the minimum, then each 5 % quantile's step above the one before).
Across processes, per series: the median and the range of the per-process p10.
The first samples of each series are dropped as warm-up: 5 passes, 50 sweeps or steps (--warmup N
sets one count for all). Values print in ms.

First test, on the series of the review's Appendix A:
    python3 explorations/perf-probes/bench-stats.py --appendix explorations/reviews/swift-benchmarking-method-2026-12-14.md
On benchmark output, one file per process:
    python3 explorations/perf-probes/bench-stats.py tmp/run1.txt tmp/run2.txt ...
"""
import re, sys, statistics

SAMPLE = re.compile(r'^(\S+) (pass|sweep|step) (\d+): (\d+) us(?: at (\d+))?\s*$')
APPX = re.compile(r'^\s*run (\d+) ([^:]+):((?:\s+[\d.]+)+)\s*$')
CONT = re.compile(r'^\s+[\d.]+(?:\s+[\d.]+)*\s*$')

def read_samples(path):
    series = {}
    for line in open(path):
        m = SAMPLE.match(line.strip())
        if m:
            series.setdefault((m.group(1), m.group(2)), []).append(int(m.group(4)) / 1000.0)
    return {path: series}

def read_appendix(path):
    procs, inside, unit, cur = {}, False, 'pass', None
    for line in open(path):
        if line.startswith('## '):
            inside = line.startswith('## Appendix A')
            continue
        if not inside:
            continue
        m = APPX.match(line)
        if m:
            cur = procs.setdefault('run ' + m.group(1), {}).setdefault((m.group(2).strip(), unit), [])
            cur.extend(float(x) for x in m.group(3).split())
        elif cur is not None and CONT.match(line):
            cur.extend(float(x) for x in line.split())
        elif line.strip() and not line.startswith(' '):
            cur = None
            if 'per sweep' in line: unit = 'sweep'
            elif 'per 16-sweep pass' in line: unit = 'pass'
    return procs

def q(xs, p):                                  # R-1 quantile
    s = sorted(xs); return s[max(0, int(-(-len(s) * p // 1)) - 1)]

def lag1(xs):
    m = statistics.mean(xs); den = sum((x - m) ** 2 for x in xs)
    return sum((xs[i] - m) * (xs[i + 1] - m) for i in range(len(xs) - 1)) / den if den else 0.0

def main(argv):
    warm, files, appendix = None, [], False
    it = iter(argv)
    for a in it:
        if a == '--warmup': warm = int(next(it))
        elif a == '--appendix': appendix = True
        else: files.append(a)
    if not files:
        sys.exit(__doc__)
    procs = {}
    for f in files:
        procs.update(read_appendix(f) if appendix else read_samples(f))
    p10s = {}
    for proc, series in procs.items():
        for (label, unit), xs in sorted(series.items()):
            drop = warm if warm is not None else (5 if unit == 'pass' else 50)
            xs = xs[drop:]
            if len(xs) < 4:
                print(f'{proc} | {label} {unit}: {len(xs)} samples after dropping {drop}, too few'); continue
            r = lag1(xs); q1, q3 = q(xs, .25), q(xs, .75)
            fence = q3 + 1.5 * (q3 - q1)
            vs = [q(xs, k / 20) for k in range(21)]
            print(f'{proc} | {label} {unit} (dropped {drop}): n {len(xs)}, min {min(xs):.1f}, p05 {q(xs, .05):.1f}, '
                  f'p10 {q(xs, .10):.1f}, q1 {q1:.1f}, median {q(xs, .5):.1f}, q3 {q3:.1f}, p90 {q(xs, .9):.1f}, '
                  f'max {max(xs):.1f} ms; above Q3+1.5IQR {sum(x > fence for x in xs)}; '
                  f'lag-1 {r:+.2f}, n_eff {len(xs) * (1 - r) / (1 + r):.1f}')
            print('    ventiles, delta-encoded (ms): ' + ' '.join(f'{vs[0]:.1f}' if k == 0 else f'+{vs[k] - vs[k - 1]:.1f}' for k in range(21)))
            p10s.setdefault((label, unit), []).append(q(xs, .10))
    print('across processes, per-process p10:')
    for (label, unit), v in sorted(p10s.items()):
        print(f'  {label} {unit}: {len(v)} processes, median {statistics.median(v):.1f} ms, '
              f'range {min(v):.1f} to {max(v):.1f} ms ({(max(v) - min(v)) / min(v) * 100:.1f} %)')

if __name__ == '__main__':
    main(sys.argv[1:])
