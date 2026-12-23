# floor.py: an estimate of the shortest time in which this machine's 4 CPUs could do the last gates' work, whatever
# the order: each step's minutes times the CPUs that it uses, divided by four. The CPUs used are measured where a
# source is named, else a guess that the range covers:
#   the one library's track 1.6, testSystem 2.7, the distance 1.3, the count 1.4 to 1.6, step 7 1.6 to 1.8
#     (coordinator/process-engineering/parallel-lanes-2026-12-22.md, "What the commands use"; the count at climb batch
#     42b's gate: real 105.8 s, user and system 170.4 s; step 7's upper figure: 00-start/tail-of-climb-batch-42d.md);
#   the other tracks of testFast, the specification's examples and the atomic runs: not measured, 1.0 to 1.6.
from sources import tsv
tr = {}
for b, step, part, n, s, note in tsv('tracks.tsv'):
    if step == 'testFast': tr.setdefault(b, {})[part] = float(s) / 60
G, DIST = {}, {}
for r in tsv('../../times.tsv'):
    b, step, a, z, m = r[:5]
    if step == 'gate' and m: G.setdefault(b, []).append([float(m), {}])
    elif step == 'stage.distance': DIST[b] = float(m)     # the stage's own seconds: the gate's agent often looks late
    elif step.startswith('gate.') and m and b in G: G[b][-1][1][step[5:]] = float(m)
print('#batch\tgate_min\tlow\thigh')
for b in tr:
    for i, (m, st) in enumerate(G[b]):
        if 'testFast' not in st or 'suite-compiled' not in st:
            if b != '42': continue
            for o in G[b]: st = {**st, **o[1]}
            if i: continue
            m = 55.0        # 42's gate over its two launches, 22:20:08 to 23:15:10
        lo = hi = 0
        for k, v in tr[b].items():
            c = (1.6, 1.6) if k == 'fast-onelibrary' else (1.0, 1.6); lo += v * c[0]; hi += v * c[1]
        for k, c in {'testSystem': (2.7, 2.7), 'distance': (1.3, 1.3), 'count': (1.4, 1.6), 'suite-compiled': (1.6, 1.8), 'testSpecData': (1, 1.6), 'atomic': (1, 1.6)}.items():
            v = DIST[b] if k == 'distance' else st.get(k, 0); lo += v * c[0]; hi += v * c[1]
        print(f'{b}\t{m:.0f}\t{lo/4:.0f}\t{hi/4:.0f}')
