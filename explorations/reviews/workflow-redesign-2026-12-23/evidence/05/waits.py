# waits.py [BATCH ...] > waits.tsv: the clock from a batch's launch to its push, each minute put in one class:
#   stopped     no agent at work (the process or the run was stopped, or the run was held)
#   lane        rung phase, and at least one agent that could start was waiting for a free lane
#   chain       rung phase, nobody waiting for a lane: only the running workers and checks hold the run
#   merge       the gather until the merged code is committed and built (BUILT below, read from gather-steps.txt)
#   gather-rest the gather after that: the rungs' tests, the demos, the record
#   gate        the first gate, with the review beside it, until both have ended (minus what follows)
#   answer      the rulings, repairs and later gates after a red gate or a blocking review
#   commit      from there to the push
# An agent of a rung could start when the agent before it in the same rung ended; a rung's first worker at the launch.
import re, sys
from sources import tsv, T
BUILT = {'41': '2026-12-12T09:04:32', '42': '2026-12-18T21:45:45', '42b': '2026-12-19T14:50:54', '42c': '2026-12-20T10:49:06', '42d': '2026-12-22T16:32:42'}
runs, A, L, P = {}, {}, {}, {}
for b, kind, run, a, z in tsv('batches.tsv'):
    if kind == 'batch': runs.setdefault(b, []).append(run)
for kind, run, lab, a, z, *_ in tsv('agents.tsv'): A.setdefault(run, []).append((T(a), T(z), lab))
for u, kind, what, run, args in tsv('launches.tsv'): L.setdefault(run, []).append((T(u), what))
for kind, run, lab, s, e in tsv('pushes.tsv'):
    if kind == 'batch': P[run] = T(e)
merged = re.compile(r'(gather|review|gate|coldread|commit|judge:(review|gate)|repair:(review|gate))')
print('#batch\tspan\tstopped\tlane\tchain\tmerge\tgather-rest\tgate\tanswer\tcommit\tmost at once in the rung phase')
for b in sys.argv[1:] or [b for b in runs if all(r in P or i < len(runs[b]) - 1 for i, r in enumerate(runs[b]))]:
    rs = runs[b]; ag = sorted(x for r in rs for x in A[r]); start = min(u for r in rs for u, w in L[r]); push = P[rs[-1]]
    rung = [x for x in ag if not merged.match(x[2]) and x[2] != 'disk']
    chain = {}; ready = []
    for a, z, lab in rung:
        r = lab.split(':')[1]; ready.append((max(chain.get(r, start), start), a)); chain[r] = max(chain.get(r, 0), z)
    lg = max([x[0] for x in ag if x[2].startswith('gather')]); rung = [x for x in rung if x[0] < lg]
    end_rung = max(z for a, z, l in rung); g = [x for x in ag if x[2].startswith('gather')]
    first = [x for x in ag if x[2] == 'gate' or x[2].startswith('gate:attempt')]; rev = [x for x in ag if re.match(r'review(:attempt\d+)?$', x[2])]
    built = T(BUILT[b]) if b in BUILT else None
    later = [x for x in ag if re.match(r'(judge|repair):(review|gate)|review2|gate2|gate:after', x[2])]
    com = [x for x in ag if x[2].startswith('commit')]
    ge = max([x[1] for x in g]); fe = max([x[1] for x in first + rev]); 
    if later: fe = min(fe, max(min(x[0] for x in later), max(x[1] for x in first)))
    ae = max([x[1] for x in later] + [fe])
    c = dict.fromkeys('stopped lane chain merge gather-rest gate answer commit'.split(), 0.0)
    t = start; step = 5
    while t < push:
        if not any(a <= t < z + 65 for a, z, l in ag) and t > start + 60: k = 'stopped'
        elif t < end_rung: k = 'lane' if any(x <= t < y - 10 for x, y in ready) else 'chain'
        elif t < ge: k = 'merge' if built is None or t < built else 'gather-rest'
        elif t < fe: k = 'gate'
        elif t < ae: k = 'answer'
        else: k = 'commit'
        c[k] += step / 60; t += step
    ev = sorted([(a, 1) for a, z, l in rung] + [(z, -1) for a, z, l in rung]); m = n = 0
    for _, d in ev: n += d; m = max(m, n)
    print('\t'.join([b, f'{(push-start)/60:.0f}'] + [f'{c[k]:.0f}' for k in c] + [str(m)]))
