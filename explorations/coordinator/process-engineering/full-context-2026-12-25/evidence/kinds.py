"""kinds.py: the kinds of mistakes one by one. Judged: the reader's twelve kinds. For the whole marked talk: signs that are no fault by themselves."""
import pandas as pd, numpy as np, pickle, collections
from model import data, fe, line, T, F
N, A = ('2026-12-15T23:02', '2026-12-24T15:24'), ('2026-09-13T20:44', '2026-12-24T22:00')
names = {1: 'wrong or unchecked statement', 2: 'on record and not used', 3: 'form without purpose', 4: 'weak engineering', 5: 'text he could not follow', 6: 'did a worker\'s job', 7: 'his words misread', 8: 'promise dropped', 9: 'wrong brief', 10: 'acted without yes', 11: 'wrong ask', 12: 'not told'}
f = F[(F.look == 'judged') & F.tid_imp.notna()].merge(T[['tid', 'K', 'ctx', 'day', 'turn', 'msgs']], left_on='tid_imp', right_on='tid', suffixes=('', '_t'))
base = T[(T.ts >= N[0]) & (T.ts < N[1]) & T.K.notna()]
B = [0, 4, 5, 6, 7, 99]; L = ['<400', '400', '500', '600', '700+']
tab = pd.crosstab(f.kind, pd.cut(f.K, B, labels=L)); tab.index = [names[k] for k in tab.index]; tab['median K'] = f.groupby('kind').K.median().round(2).values; tab['all'] = f.groupby('kind').size().values
bt = pd.cut(base[base.msgs > 0].K, B, labels=L).value_counts()[L]
print('cases by kind and fullness; talk turns there:', bt.to_dict()); print(tab.to_string())
print('share of cases over 600K; talk turns over 600K: %.2f; all turns: %.2f' % ((base[base.msgs > 0].K >= 6).mean(), (base.K >= 6).mean()))
rng = np.random.default_rng(3)
def perm(ids, base, within, n=5000):
    """Mean fullness of the turns that hold these faults, against turns drawn from the same context or day (once for each turn)."""
    b = base.reset_index(drop=True); y = b.tid.isin(ids).values; g = b[within].values; K = b.K.values; obs = K[y].mean(); idx = [np.where(g == x)[0] for x in np.unique(g)]; idx = [(i, y[i].sum()) for i in idx if y[i].sum()]
    sim = np.array([np.concatenate([K[rng.choice(i, k, replace=False)] for i, k in idx]).mean() for _ in range(n)])
    return obs, sim.mean(), min(1, 2 * min((sim >= obs).mean(), (sim <= obs).mean()) + 1 / n), y.sum()
print('\nmean fullness of the faulty turns against turns drawn from the same day / the same context (two-sided p)')
groups = [(names[k], [k]) for k in range(1, 13)] + [('RULE OR ANSWER IN HAND, NOT USED (2, 3, 6, 9)', [2, 3, 6, 9]), ('WRONG STATEMENT OR READING (1, 7)', [1, 7]), ('TEXT HE COULD NOT FOLLOW (5)', [5]), ('WITHOUT YES, WRONG ASK, DROPPED (8, 10, 11, 12)', [8, 10, 11, 12])]
for nm, ks in groups:
    ids = set(f[f.kind.isin(ks)].tid_imp); r = [perm(ids, base[base.msgs > 0] if len(ks) > 1 or True else base, w) for w in ('day', 'ctx')]
    print('  %-50s %3d turns  %.2f; day %.2f p %.3f; context %.2f p %.3f' % (nm, r[0][3], r[0][0], r[0][1], r[0][2], r[1][1], r[1][2]))
print('\nslopes: more mistakes in 100 talk turns for each 100K')
for nm, ks in groups[-4:] + [groups[9]]:
    d = data('judged', *N, kinds=ks); print(nm, '%d turns' % d.y.sum()); line('same day', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'day')); line('same context', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'ctx'))
