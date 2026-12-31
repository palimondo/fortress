"""signs.py: other signs in the marks than a named fault, each put at the turn that it goes back to, over all the marked talk; and one that he has no
part in: calls that failed."""
import pandas as pd, numpy as np, pickle, collections
import statsmodels.api as sm
from model import data, fe, line, T, F
base = pickle.load(open('base.pkl', 'rb')); P = pickle.load(open('points-all.pkl', 'rb'))
A, O, N = ('2026-09-13T20:44', '2026-12-24T22:00'), ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T22:00')
who = {p['id']: p['who'] for p in P}
at = {}
for d in base:
    pass
import turns as TT
where = TT.where
bare = lambda i: i.partition('.')[0].partition('[')[0] if i else None
sign = collections.defaultdict(set); told = T[T.finalchars > 1].sort_values('sec'); sec = lambda t: pd.Timestamp(t).timestamp()
def place(p):
    for i in p['to']:
        b = bare(i)
        if b in where and who.get(i) != 'curator': return '%s/%d' % where[b]
    k = np.searchsorted(told.sec.values, sec(p['ts'])) - 1
    return told.tid.values[k] if k >= 0 else None
for p in P:
    if p['who'] == 'curator':
        if 'autoNegative' in p['more']: sign['he cannot follow'].add(place(p))
        if 'alloNegative' in p['more']: sign['he was misread'].add(place(p))
        if p['act'] == 'reject': sign['he says no'].add(place(p))
        if p['act'] == 'accept': sign['he says yes'].add(place(p))
for nm in ('he cannot follow', 'he was misread', 'he says no', 'he says yes'):
    print(nm, len(sign[nm]))
    for span, s in (('before 15 December', O), ('since', N)):
        d = data('marks', *s); d['y'] = d.tid.isin(sign[nm]).astype(float)
        print('  ', span, '%.1f in 100 talk turns' % (100 * d.y.mean()), 'by fullness', {str(k): round(100 * v, 1) for k, v in d.groupby(pd.cut(d.K, [0, 3, 4, 5, 6, 7, 99]), observed=True).y.mean().items()})
        line(span + ', same day', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'day')); line(span + ', same context', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'ctx'))
pickle.dump(dict(sign), open('signs.pkl', 'wb'))
print('\nCALLS THAT FAILED (refused ones left out)')
c = pd.DataFrame([d for d in base if d['kind'] == 'call' and d['failed'] != 'refused' and d['full']]); c['K'] = c.full / 1e5; c['y'] = (c.failed == 'failed').astype(float); c['day'] = c.ts.str[:10]
c['b'] = pd.cut(c.K, [0, 1, 2, 3, 4, 5, 6, 7, 99], labels=['<100', '100', '200', '300', '400', '500', '600', '700+'])
for tool in (None, 'Bash', 'Edit', 'Read', 'Agent'):
    for nm, s in (('all', ('2026-08-01', '2026-12-26')), ('since 15 December', N)):
        d = c[(c.ts >= s[0]) & (c.ts < s[1])]; d = d[d.tool == tool] if tool else d
        g = d.groupby('b', observed=True).y.agg(['size', 'mean']); print(tool or 'every tool', nm, len(d), 'calls', '%.1f in 100 failed' % (100 * d.y.mean()), {k: (int(v['size']), round(100 * v['mean'], 1)) for k, v in g.iterrows()})
        d = d.copy()
        if not tool: # the tool held fixed
            for t in d.tool.value_counts().index[1:12]: d['t_' + t] = (d.tool == t).astype(float)
        xs = ['K'] + [x for x in d.columns if x.startswith('t_')]
        if len(d) > 150: line('same day', fe(d, xs, 'day')); line('same context', fe(d, xs, 'ctx'))
