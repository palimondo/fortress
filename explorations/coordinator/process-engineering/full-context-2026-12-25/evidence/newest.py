"""newest.py: the newest model alone (Opus 5.6, since 22 December), and the two hints that point the other way: over 700K, and his no against his yes."""
import pandas as pd, numpy as np, pickle
from model import data, fe, line, T, F
C = ['len', 'mlen', 'lcalls']; S = pickle.load(open('signs.pkl', 'rb'))
bands = lambda d, y='y': {str(k): '%d of %d = %d%%' % (v.sum(), len(v), 100 * v.mean()) for k, v in d.groupby(pd.cut(d.K, [0, 4, 5, 6, 7, 99], labels=['<400', '400', '500', '600', '700+']), observed=True)[y]}
sp = {'Opus 5.5, 17 to 21 Dec': ('2026-12-15T23:02', '2026-12-22'), 'Opus 5.6, since 22 Dec': ('2026-12-22', '2026-12-24T15:24')}
for nm, s in sp.items():
    d = data('judged', *s); print(nm, 'judged', bands(d)); line('same day', fe(d, ['K'] + C, 'day')); line('same context', fe(d, ['K'] + C, 'ctx'))
    d = data('judged', *s, found='he'); print('   he found it', bands(d)); line('same day', fe(d, ['K'] + C, 'day')); line('same context', fe(d, ['K'] + C, 'ctx'))
    d['top'] = (d.K >= 7).astype(float)
d = data('marks', '2026-12-22', '2026-12-24T22:00'); print('Opus 5.6, marks to 22:00 on 24 December', bands(d)); line('same day', fe(d, ['K'] + C, 'day')); line('same context', fe(d, ['K'] + C, 'ctx'))
print('contexts of Opus 5.6 that passed 700K:', d[d.K >= 7].ctx.unique(), 'turns', (d.K >= 7).sum())
print('\nover 700K, context by context, against the same context from 400K to 700K (marks, all, where both have 5 turns)')
a = data('marks', '2026-09-13T20:44', '2026-12-24T22:00'); rows = []
for c, g in a.groupby('ctx'):
    hi, lo = g[g.K >= 7], g[(g.K >= 4) & (g.K < 7)]
    if len(hi) >= 5 and len(lo) >= 5: rows.append((g.ts.min()[:10], g.model.iloc[0], len(hi), hi.y.mean(), len(lo), lo.y.mean()))
r = pd.DataFrame(rows, columns='day model nhi hi nlo lo'.split()); r['d'] = r.hi - r.lo; print(len(r), 'contexts; higher in', (r.d > 0).sum(), 'lower in', (r.d < 0).sum(), 'mean difference %.1f points' % (100 * r.d.mean())); print(r[r.day >= '2026-12-15'].round(2).to_string())
print('\nhis no (a fault that he found) against his yes')
for nm, s in (('before 15 December', ('2026-09-13T20:44', '2026-12-15T23:02')), ('since', ('2026-12-15T23:02', '2026-12-24T22:00')), ('Opus 5.6', ('2026-12-22', '2026-12-24T22:00'))):
    d = data('marks', *s, found='he'); yes = d.tid.isin(S['he says yes']); e = d[(d.y > 0) | yes].copy(); print(nm, len(e), bands(e)); line('same day', fe(e, ['K'] + C, 'day')); line('same context', fe(e, ['K'] + C, 'ctx'))
