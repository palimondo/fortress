"""around2.py: as around.py, but without the last turns before a compaction, where the talk winds down (boot note, 'compact now'): the talk turns 8 to 4 before it
against the first five after the boot."""
import pandas as pd, numpy as np
from model import data, T
O, N = ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T15:24')
order = T.drop_duplicates('ctx')[['ctx', 'opened', 'how']].sort_values('opened').reset_index(drop=True); rng = np.random.default_rng(1)
for look, span in (('judged', N), ('marks', O), ('marks', (O[0], '2026-12-24T22:00'))):
    d = data(look, *span).sort_values('sec'); by = {c: g for c, g in d.groupby('ctx')}; rows = []
    for i in range(1, len(order)):
        a, b = order.ctx[i - 1], order.ctx[i]
        if a not in by or b not in by: continue
        A, B = by[a].iloc[:-3].tail(5), by[b].head(5)
        if len(A) < 2 or len(B) < 2 or (B.sec.iloc[0] - A.sec.iloc[-1]) / 3600 > 14: continue
        rows.append((order.how[i], A.y.mean(), B.y.mean(), min(len(A), len(B)), A.fullend.mean(), B.fullend.mean()))
    r = pd.DataFrame(rows, columns='how b a w fb fa'.split())
    for nm, g in (('all', r), ('automatic', r[r.how.str.contains('automatic')]), ('the others', r[~r.how.str.contains('automatic')])):
        bs = [np.average((g.b - g.a).values[i], weights=g.w.values[i]) for i in rng.integers(0, len(g), (4000, len(g)))]
        print('%-7s to %s %-10s %3d: before %2.0f in 100 at %dK, after %2.0f at %dK; difference %+5.1f (%+.1f to %+.1f)' % (look, span[1][5:10], nm, len(g), 100 * np.average(g.b, weights=g.w), g.fb.mean() / 1e3, 100 * np.average(g.a, weights=g.w), g.fa.mean() / 1e3, 100 * np.average(g.b - g.a, weights=g.w), *(100 * np.percentile(bs, [2.5, 97.5]))))
