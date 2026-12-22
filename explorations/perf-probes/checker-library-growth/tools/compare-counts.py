#!/usr/bin/env python3
"""compare-counts.py <run.txt> <run.txt> ... - the causes of runs of run-probe.sh side by side.

Sums the @@CAUSE lines of each run over the units and phases and prints, cause by cause, the tree
nodes walked (millions) and the CPU seconds, and the second run's difference from the first with
its share of the whole difference; then each @@EVENT of the overloading checks and the type check
of the component, side by side ("api" is every api of the run together)."""
import sys
NAMES = [('C1', 'the type of a reference'), ('C2', 'the ranking of candidates'), ('C3 ', 'the coercions of a type'),
         ('C3b', 'the coercion of an argument'), ('C3c', 'the targets of a coercion'), ('C4', 'the applicability of a candidate'),
         ('O1', 'the return types of a pair'), ('O2', 'the overloading rules of a pair'), ('O3', 'the duplicates of a set'),
         ('O4', 'return types beside an overridden one'), ('O5', 'the duplicates beside the implicit library'),
         ('O6', 'functions beside functional methods'), ('O7', 'the methods that a type provides')]
def load(p):
    c, e = {}, {}
    for l in open(p, errors='replace'):
        f = l.rstrip('\n').split('\t')
        if f[0] == '@@CAUSE':
            unit, kind, phase = f[1].split('/')
            key = next((n for k, n in NAMES if f[2].startswith(k)), None)
            if key is None:
                key = 'the rest, ' + (phase if phase in ('typecheck', 'overloading') else 'other phases') + ', ' + kind + 's'
            v = c.setdefault(key, [0, 0]); v[0] += int(f[4].split()[-1]); v[1] += int(f[6].split()[-1])
        elif f[0] == '@@EVENT':
            unit, kind, phase = f[1].split('/')
            if phase in ('typecheck', 'overloading'):
                v = e.setdefault((kind, phase, f[2]), [0, 0]); v[0] += int(f[3]); v[1] += int(f[4].split()[-1]) if len(f) > 4 else 0
    return c, e
runs = [load(p) for p in sys.argv[1:]]
cs = [r[0] for r in runs]
tn = [sum(v[0] for v in c.values()) for c in cs] ; tc = [sum(v[1] for v in c.values()) for c in cs]
two = len(runs) > 1
def row(name, vs, tn, tc):
    s = '%-44s' % name + ' '.join('%7.1f' % (v[0] / 1e6) for v in vs)
    if two: s += '   %+7.1f %5.1f%%' % ((vs[1][0] - vs[0][0]) / 1e6, 100 * (vs[1][0] - vs[0][0]) / (tn[1] - tn[0] or 1))
    s += '  | ' + ' '.join('%6.1f' % (v[1] / 1e3) for v in vs)
    if two: s += '   %+6.1f %5.1f%%' % ((vs[1][1] - vs[0][1]) / 1e3, 100 * (vs[1][1] - vs[0][1]) / (tc[1] - tc[0] or 1))
    print(s)
print('cause; million nodes walked | CPU seconds')
for k in sorted(set().union(*cs), key=lambda k: -max(c.get(k, [0, 0])[0] for c in cs)):
    row(k, [c.get(k, [0, 0]) for c in cs], tn, tc)
row('all', list(zip(tn, tc)), tn, tc)
print()
for k in sorted(set().union(*[r[1] for r in runs])):
    print('%-9s %-11s %-52s' % k, ' | '.join('%9d%s' % (v[0], ' (%d different)' % v[1] if v[1] else '') for v in (r[1].get(k, [0, 0]) for r in runs)))
