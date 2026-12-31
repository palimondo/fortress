"""since.py: fullness against time since the boot. The boot's size differed (light boots, /clear, other months), so the same fullness stands at different
distances from it."""
import pandas as pd, numpy as np
from model import data, fe, line, T
O, N = ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T15:24')
A = ('2026-09-13T20:44', '2026-12-24T22:00')
d = data('marks', *A); d['week'] = pd.to_datetime(d.ts).dt.strftime('%G-%V'); d['k'] = d.groupby('ctx').cumcount() + 1; d['lk'] = np.log(d.k); d['bootK'] = d.boot / 1e5
print(d.groupby(d.ts.str[:7]).agg(boot=('boot', 'median'), n=('y', 'size'), rate=('y', 'mean')).round(2))
print('corr K, log talk turn since boot', d[['K', 'lk']].corr().iloc[0, 1].round(2))
for g in (None, 'week', 'day'):
    print('group', g); r = fe(d, ['K', 'lk', 'len', 'mlen', 'lcalls'], g); line('fullness, 100K', r); line('log of talk turns since the boot', r, 'lk')
d['kb'] = pd.cut(d.k, [0, 3, 8, 20, 500], labels=['1-3', '4-8', '9-20', '21+']); d['b'] = pd.cut(d.K, [0, 3, 4, 5, 6, 7, 99], labels=['<300', '300', '400', '500', '600', '700+'])
print('mistakes in 100 talk turns, by talk turns since the boot and fullness'); print((100 * d.pivot_table(index='kb', columns='b', values='y', aggfunc='mean', observed=False)).round(0).to_string()); print(d.pivot_table(index='kb', columns='b', values='y', aggfunc='size', observed=False).to_string())
j = data('judged', *N); j['k'] = j.groupby('ctx').cumcount() + 1; j['lk'] = np.log(j.k); j['kb'] = pd.cut(j.k, [0, 3, 8, 20, 500], labels=['1-3', '4-8', '9-20', '21+']); j['b'] = pd.cut(j.K, [0, 4, 5, 6, 7, 99], labels=['<400', '400', '500', '600', '700+'])
print('judged'); print((100 * j.pivot_table(index='kb', columns='b', values='y', aggfunc='mean', observed=False)).round(0).to_string()); print(j.pivot_table(index='kb', columns='b', values='y', aggfunc='size', observed=False).to_string())
# the shape: does it turn up at the end?
from model import fe
for nm, e in (('marks, all', d), ('judged', j)):
    e = e.copy(); e['top'] = (e.K >= 7).astype(float); e['mid'] = ((e.K >= 5) & (e.K < 7)).astype(float)
    for g in ('day', 'ctx'): r = fe(e, ['mid', 'top', 'len', 'mlen', 'lcalls'], g); print(nm, 'against under 500K, group', g); line('500 to 700K', r, 'mid'); line('over 700K', r, 'top')
# models
print('by model (marks, all; same context, with lengths)')
for m, g in d.groupby('model'):
    if len(g) > 150: line('%s, same context' % m, fe(g, ['K', 'len', 'mlen', 'lcalls'], 'ctx')); line('%s, same day' % m, fe(g, ['K', 'len', 'mlen', 'lcalls'], 'day'))
