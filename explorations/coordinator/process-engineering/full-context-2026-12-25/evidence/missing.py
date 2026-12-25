"""missing.py: the cases without a place in the marks' look: do they hide mistakes made late in the context before?"""
import pandas as pd, numpy as np
T, F = pd.read_pickle('turns.pkl'), pd.read_pickle('faults.pkl')
m = F[(F.look == 'marks')].merge(T[['tid', 'turn', 'fullend', 'msgs_before', 'ts']], left_on='react_tid', right_on='tid', suffixes=('', '_r'))
m['none'] = m.how == 'none'
m['pos'] = pd.cut(m.msgs_before, [-1, 0, 2, 5, 10, 20, 500])
print(m.groupby('pos', observed=False).none.agg(['size', 'sum', 'mean']).round(2))
m['b'] = pd.cut(m.fullend, [0, 2e5, 3e5, 4e5, 5e5, 6e5, 7e5, 9e9])
print(m.groupby('b', observed=False).none.agg(['size', 'sum', 'mean']).round(2))
print(m.groupby(['found']).none.agg(['size', 'sum', 'mean']).round(2))
# the rate by where the reaction stands, with every case, placed or not
t = T[(T.ts >= '2026-09-13T20:44') & (T.ts < '2026-12-15T23:02') & (T.msgs > 0)].copy(); t['b'] = pd.cut(t.fullend, [0, 2e5, 3e5, 4e5, 5e5, 6e5, 7e5, 9e9])
g = t.groupby('b', observed=False).agg(talk=('tid', 'size'), msgs=('msgs', 'sum'))
x = m[m.react_tid.isin(t.tid)]
g['reactions'] = x.groupby('b', observed=False).size(); g['per100msgs'] = 100 * g.reactions / g.msgs
print(g.round(1))
