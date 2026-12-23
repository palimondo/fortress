#!/usr/bin/env python3
"""Which entries added since BASE the landing workflow has rewritten since, and what the boot prints of FACTS then and now.

  passed.py DUMP_FACTS DUMP_POSITIONS     the two folders that growth.py dump wrote
"""
import collections, re, statistics, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import growth
F, P = sys.argv[1:3]
born, touched, cutby = {}, collections.defaultdict(set), collections.Counter()
lw = 'landing workflow'
for h, ts, k, s, a, b in growth.steps(F):
    for x in b:
        if x not in a: born[x] = (k, len(b[x][0]))
        elif b[x][0] != a[x][0]:
            touched[x].add(k)
            if k == lw: cutby[x] += len(b[x][0]) - len(a[x][0])
    last = b
fl = re.compile(r'\.(?:java|scala|fss|fsi|tex|rats|py|sh)`?:\d')
print('origin\tstand\tcharacters\trewritten by the landing workflow\tnet of those rewrites\tnever\ttheir characters\twith file and line: rewritten\tnever')
for k in sorted({v[0] for v in born.values()}):
    S = [x for x in born if x in last and born[x][0] == k]
    y = [x for x in S if lw in touched[x]]; n = [x for x in S if x not in y]
    z = lambda T: sum(len(last[x][0]) for x in T); c = lambda T: sum(bool(fl.search(last[x][0])) for x in T)
    print(k, len(S), z(S), len(y), sum(cutby[x] for x in y), len(n), z(n), c(y), c(n), sep='\t')
import os
def boot(facts, positions):
    e = growth.entries(open(facts).read()); q = {f for f in re.findall(r'\bF-\d+', open(positions).read()) if f in e}
    op = sum(len(m.group(0)) for l, _ in e.values() for m in [re.search(r'\*\*.*?\*\*', l)] if m)
    pos = len(open(positions).read())
    lens = [len(e[f][0]) for f in q]
    print(f'openings {op}; cited entries {len(q)}, whole {sum(lens)}, median {int(statistics.median(lens))}; POSITIONS {pos}')
    return q, e
v = lambda d: sorted(x for x in os.listdir(d) if x.endswith('.md'))
print('\nthe boot reads, start:'); q0, e0 = boot(f'{F}/{v(F)[0]}', f'{P}/{v(P)[0]}')
print('now:'); q1, e1 = boot(f'{F}/{v(F)[-1]}', f'{P}/{v(P)[-1]}')
both = q0 & q1
print(f'cited then and now: {len(both)}, {sum(len(e0[f][0]) for f in both)} then, {sum(len(e1[f][0]) for f in both)} now; cited since: {len(q1-q0)}, {sum(len(e1[f][0]) for f in q1-q0)}; no longer: {len(q0-q1)}')
print('\nfiled between landings and never rewritten by the landing workflow: number, length, L where it holds a file with a line, opening')
for x in sorted((x for x in born if x in last and born[x][0].startswith('between') and lw not in touched[x]), key=lambda x: int(x[2:])):
    print(x, len(last[x][0]), 'L' if fl.search(last[x][0]) else '-', re.search(r'\*\*.*?\*\*', last[x][0]).group(0)[:150], sep='\t')
