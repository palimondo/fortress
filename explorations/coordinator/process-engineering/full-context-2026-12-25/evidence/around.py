"""around.py: the talk turns just before a compaction against those just after it: same evening, same subjects, same man, another fullness. The boot turn is
left out. Automatic compactions come at 785K whatever he thinks of the work; his own can come because he had had enough."""
import pandas as pd, numpy as np
from model import data, T
O, N = ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T15:24')
order = T.drop_duplicates('ctx')[['ctx', 'opened', 'how', 'peak']].sort_values('opened').reset_index(drop=True)
rng = np.random.default_rng(1)
def go(look, span, k, maxgap=12, found=None, imp=True):
    d = data(look, *span, found=found, imp=imp).sort_values('sec')
    by = {c: g for c, g in d.groupby('ctx')}; rows = []
    for i in range(1, len(order)):
        a, b = order.ctx[i - 1], order.ctx[i]
        if a not in by or b not in by or order.how[i] == 'a new session': continue
        A, B_ = by[a].tail(k), by[b].head(k)
        if len(A) < 2 or len(B_) < 2 or (B_.sec.iloc[0] - A.sec.iloc[-1]) / 3600 > maxgap: continue
        rows.append(dict(how=order.how[i], before=A.y.mean(), after=B_.y.mean(), nb=len(A), na=len(B_), fb=A.fullend.mean(), fa=B_.fullend.mean(), hb=A.awake_h.mean(), ha=B_.awake_h.mean()))
    r = pd.DataFrame(rows); r['auto'] = r.how.str.contains('automatic'); r['d'] = r.before - r.after
    for name, g in (('all', r), ('automatic', r[r.auto]), ('his own or /clear', r[~r.auto])):
        if len(g) < 4: print('   ', name, len(g), 'too few'); continue
        w = np.minimum(g.nb, g.na); est = np.average(g.d, weights=w); bs = [np.average(g.d.values[i], weights=w.values[i]) for i in rng.integers(0, len(g), (4000, len(g)))]
        print('   %-18s %3d compactions: before %2.0f of 100 (at %dK, %.1f h at it), after %2.0f (at %dK, %.1f h); before minus after %+5.1f (%+.1f to %+.1f)' % (name, len(g), 100 * np.average(g.before, weights=w), g.fb.mean() / 1e3, g.hb.mean(), 100 * np.average(g.after, weights=w), g.fa.mean() / 1e3, g.ha.mean(), 100 * est, *(100 * np.percentile(bs, [2.5, 97.5]))))
for look, span in (('judged', N), ('marks', O)):
    for k in (3, 5, 10):
        print(look, 'last and first', k); go(look, span, k)
print('he found it: marks, 5'); go('marks', O, 5, found='he'); print('only known places: marks, 5'); go('marks', O, 5, imp=False)
print('gap under 2 hours: marks, 5'); go('marks', O, 5, maxgap=2)
