"""robust.py: the main slope under other choices, the boot turn, and the shares over the whole marked talk."""
import pandas as pd, numpy as np
from model import data, fe, line, T, F
A, O, N = ('2026-09-13T20:44', '2026-12-24T22:00'), ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T15:24')
C = ['len', 'mlen', 'lcalls']
for nm, look, s in (('judged', 'judged', N), ('marks before 15 December', 'marks', O)):
    d = data(look, *s); f = F[(F.look == look)]; cnt = f.groupby('tid_imp').size(); d['back'] = d.groupby('ctx').cumcount(ascending=False); d['fwd'] = d.groupby('ctx').cumcount()
    print('\n' + nm)
    for t, e in (('as in the text', d), ('without the last three talk turns of a context', d[d.back >= 3]), ('without the first three', d[d.fwd >= 3]), ('without both', d[(d.back >= 3) & (d.fwd >= 3)]), ('contexts that passed 600K alone', d[d.peak >= 6e5]), ('by day alone 7 to 21 UTC', d[d.hour.between(7, 21)])):
        line(t + ', same day', fe(e, ['K'] + C, 'day')); line(t + ', same context', fe(e, ['K'] + C, 'ctx'))
    e = d.copy(); e['y'] = e.tid.map(cnt).fillna(0); line('number of cases and not yes or no, same context', fe(e, ['K'] + C, 'ctx'))
    e = data(look, *s); x = T[(T.ts >= s[0]) & (T.ts < s[1]) & T.K.notna() & (T.turn > 0)].copy(); x['y'] = x.tid.isin(f.tid_imp).astype(float); x['len'] = np.log1p(x.chars); x['mlen'] = np.log1p(x.msgchars); x['lcalls'] = np.log1p(x.calls); x['has'] = (x.msgs > 0).astype(float)
    line('all turns, those set off by a notice too, same context', fe(x, ['K', 'has'] + C, 'ctx'))
    b = T[(T.ts >= s[0]) & (T.ts < s[1]) & (T.turn == 0)]; print('  the boot turn itself: %d of %d hold a mistake, %.0f in 100; %d cases' % (b.tid.isin(f.tid_imp).sum(), len(b), 100 * b.tid.isin(f.tid_imp).mean(), f.tid_imp.isin(b.tid).sum()))
    d['pos'] = pd.cut(d.fwd + 1, [0, 5, 15, 30, 999], labels=['1-5', '6-15', '16-30', 'later']); print('  talk turns after the boot:', {k: '%d%% of %d at %dK' % (100 * v.y.mean(), len(v), v.K.mean() * 100) for k, v in d.groupby('pos', observed=True)})
