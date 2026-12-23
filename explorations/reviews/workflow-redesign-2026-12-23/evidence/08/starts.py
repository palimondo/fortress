# starts.py: what an agent's first request writes. Cold: it read nothing from the cache. Is the shared part (the system
# prompt and the tools) shared by role? For each start: did an agent of the same role in the run send a request in the 312 s
# before it, and did any agent. Prints the counts, the median written, and by batch the cold starts and what they wrote more.
import collections, statistics as st
from common import *
N = collections.defaultdict(list); B = collections.defaultdict(lambda: [0, 0, 0])
for b, k, run in runs():
    if k != 'batch': continue
    A = [(role(k, x['label']), x['req']) for x in load(run).values() if x['req']]
    T_ = [(r, q['ready'] or q['t0']) for r, Q in A for q in Q]
    for r, Q in A:
        s = Q[0]['ready'] or Q[0]['t0']; t = Q[0]['t0']; near = [z for z in T_ if t - 312 <= z[1] < t - 1 and z[1] != s]
        same = any(z[0] == r for z in near); any_ = bool(near); cold = Q[0]['cr'] < 20000
        N[same, any_, cold].append((Q[0]['inp'] + Q[0]['cc'], Q[0]['cr'])); c = B[b]; c[0] += 1; c[1] += cold; c[2] += Q[0]['inp'] + Q[0]['cc']
print('same role within the life | any agent within it | cold | starts | median written | median read')
for k in sorted(N): print(*k, len(N[k]), round(st.median(z[0] for z in N[k])), round(st.median(z[1] for z in N[k])))
print('batch: starts, cold, written by first requests M'); print(' '.join(f'{b}:{c[0]}/{c[1]}/{c[2]/1e6:.2f}' for b, c in B.items()))
