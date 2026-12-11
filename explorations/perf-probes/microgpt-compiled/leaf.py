#!/usr/bin/env python3
"""leaf.py <out-dir>: the tables of the matrix product's leaf (REPORT.md, section 8).

Walk: each run of run.sh walk (out/walk-<label>-t<n>-<program>.txt, its last line): wall seconds of the
whole process, its CPU seconds (user + system, all its threads), the program's own total (s), the ms of its
two timed steps, and whether it printed "-- ALL PASS".

Compiled: run.sh session2's runs (out/leaf-<prog>-t<n>-r<round>.txt): for each program and thread count, the
median over steps >= 100 of the step and Adam together (ms), each variant in each round, the median over
the rounds, and the median of the differences from the unpatched run of the same round.  Then whether each
variant's losses, step by step over all its steps, equal the unpatched run's of the same round and threads."""
import collections, glob, os, re, statistics, sys

def walk(d):
    rows = collections.OrderedDict()
    for p in sorted(glob.glob(os.path.join(d, 'walk-*-t*-*.txt'))):
        m = re.match(r'walk-(\w+)-t(\d)-(\w+)\.txt', os.path.basename(p))
        lines = open(p, errors='replace').read().splitlines()
        last = [l for l in lines if l.startswith('rc=')]
        if not m or not last: continue
        f = dict(kv.split('=', 1) for kv in last[-1].split() if '=' in kv and not kv.startswith("'"))
        cpu = [l for l in lines if re.match(r'^\d+\.\d+ \d+\.\d+$', l)]   # bash's time: user, system seconds
        if cpu: f['cpu'] = '%.0f' % sum(float(x) for x in cpu[-1].split())
        rows[(m.group(3), int(m.group(2)), m.group(1))] = f
    labels = ['base', 'g16a', 'g16', 'g64', 'gwhole', 'base2', 'jfr', 'r3base', 'r3g16', 'r3g64', 'r3gwhole']
    print('## walk: secs (wall) / cpu (s) / total (s) / step1, step2 (ms) / ALL PASS')
    for prog in ['MicroGptFlatQuick', 'MicroGptAplQuick', 'MicroGptQuick']:
        for n in (1, 4):
            for lab in labels:
                f = rows.get((prog, n, lab))
                if not f: continue
                print(f"{prog:18s} t{n} {lab:6s} secs {f.get('secs','-'):>4s} cpu {f.get('cpu','-'):>4s} total {f.get('total','-'):>3s} "
                      f"step1 {f.get('step1','-'):>8s} step2 {f.get('step2','-'):>8s} pass {f.get('allpass','-')} rc {f.get('rc','-')}")

def steps(p):
    xs = {}; rc = None
    for l in open(p, errors='replace'):
        m = re.match(r'step (\d+) loss (\S+) step_us (\d+) adam_us (\d+)', l)
        if m: xs[int(m.group(1))] = (m.group(2), (int(m.group(3)) + int(m.group(4))) / 1000)
        if l.startswith('rc='): rc = l.strip()
    return xs, rc

def compiled(d):
    runs = {}
    for p in glob.glob(os.path.join(d, 'leaf-*-t*-r*.txt')):
        m = re.match(r'leaf-(c\dh)(?:-g(\w+))?-t(\d)-r(\d+)\.txt', os.path.basename(p))
        if m: runs[(m.group(1), m.group(2) or 'base', int(m.group(3)), int(m.group(4)))] = steps(p)
    progs = sorted({k[0] for k in runs}); vars_ = ['base', '16', '64', 'whole']
    rounds = sorted({k[3] for k in runs})
    print('## compiled: median ms of step + Adam over steps >= 100, per round; their median; each run\'s fastest step; median of (base - variant)')
    for prog in progs:
        for n in (1, 4):
            print(f'### {prog} at FORTRESS_THREADS={n}')
            base = {r: statistics.median(v for s, (l, v) in runs[(prog, 'base', n, r)][0].items() if s >= 100)
                    for r in rounds if (prog, 'base', n, r) in runs and max(runs[(prog, 'base', n, r)][0], default=0) >= 100}
            if not base: continue
            for var in vars_:
                figs = {r: statistics.median(v for s, (l, v) in runs[(prog, var, n, r)][0].items() if s >= 100)
                        for r in rounds if (prog, var, n, r) in runs and max(runs[(prog, var, n, r)][0], default=0) >= 100}
                if not figs: continue
                line = f'{var:6s} ' + ' '.join(f'{figs[r]:7.2f}' for r in sorted(figs)) + f'   median {statistics.median(figs.values()):7.2f}'
                mins = {r: min(v for s, (l, v) in runs[(prog, var, n, r)][0].items() if s >= 100) for r in figs}
                line += '   min ' + ' '.join(f'{mins[r]:6.2f}' for r in sorted(mins))
                if var != 'base':
                    diffs = [base[r] - figs[r] for r in sorted(figs) if r in base]
                    if not diffs: print(line); continue
                    md = statistics.median(diffs); b = statistics.median(base.values())
                    line += f'   base - g{var}: ' + ' '.join(f'{x:6.2f}' for x in diffs) + f'   median {md:6.2f} ms ({100 * md / b:4.1f}% of base, x{b / statistics.median(figs.values()):.2f})'
                print(line)
    print('## compiled: the losses of every step against the unpatched run of the same round and threads')
    for (prog, var, n, r), (xs, rc) in sorted(runs.items()):
        if var == 'base': continue
        bx, _ = runs.get((prog, 'base', n, r), ({}, None))
        same = sum(1 for s in xs if s in bx and xs[s][0] == bx[s][0]); diff = [s for s in xs if s in bx and xs[s][0] != bx[s][0]]
        print(f'{prog}-g{var} t{n} r{r}: {len(xs)} steps, {rc}; losses equal at {same}, differ at {len(diff)}'
              + (f' (first {diff[:3]})' if diff else ''))

d = sys.argv[1]
walk(d); compiled(d)
