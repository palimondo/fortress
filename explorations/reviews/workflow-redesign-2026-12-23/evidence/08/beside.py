# beside.py: does a wait stand alone in its message? By model: messages, messages with a wait of 60 s or more, those with
# other calls beside it, those with two or more such waits; then the same for each batch and, for climb batch 42d, for
# the agents that started before and after the skill's sentence of 2026-12-22 13:46:17 UTC (e126371c8c).
import collections
from common import *
from causes import WAIT
GUARD = T('2026-12-22T13:46:17'); X, B = (collections.defaultdict(lambda: [0] * 4) for _ in '12')
for b, k, run in runs():
    if k != 'batch': continue
    for a, x in load(run).items():
        for p in x['req']:
            L = [c for c in p['calls'] if c['end'] and c['end'] - c['t'] >= 60 and WAIT.search(c['cmd'])]
            bb = b + (' started after the sentence' if x['req'][0]['t0'] > GUARD else ' started before') if b == '42d' else b
            for c in (X[name(p['model'])], B[bb]): c[0] += 1; c[1] += bool(L); c[2] += bool(L) and len(p['calls']) > 1; c[3] += len(L) > 1
for D in (X, B):
    for k, v in D.items(): print(k, *v, sep=' | ')
    print()
