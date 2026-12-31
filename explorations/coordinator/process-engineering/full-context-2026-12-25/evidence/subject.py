"""subject.py: the same subject at another fullness; his hours; his no against his yes; the 67 known cases; what size of rise the data still allow."""
import pandas as pd, numpy as np, pickle, re
from model import data, fe, line, T, F
A, O, N = ('2026-09-13T20:44', '2026-12-24T22:00'), ('2026-09-13T20:44', '2026-12-15T23:02'), ('2026-12-15T23:02', '2026-12-24T15:24')
C = ['len', 'mlen', 'lcalls']
print('THE SAME SUBJECT (topic of most points in the turn)')
for nm, d in (('marks, all', data('marks', *A)), ('judged', data('judged', *N))):
    d = d[d.narrow.notna()].copy(); d['nd'] = d.narrow + d.day; d['wd'] = d.wide + d.day
    print(nm, d.narrow.nunique(), 'narrow topics')
    for g, t in (('narrow', 'same narrow topic'), ('nd', 'same narrow topic, same day'), ('wd', 'same wide topic, same day')): line(t, fe(d, ['K'] + C, g))
print('\nHIS HOURS: fullness and hours at it in one model, marks all and judged')
for nm, d in (('marks, all', data('marks', *A)), ('judged', data('judged', *N))):
    r = fe(d, ['K', 'lawake', 'late', 'msgs_hour'] + C, 'day'); print(nm)
    for x, t in (('K', 'fullness, 100K'), ('lawake', 'each hour he has been at it'), ('late', '22 to 3 UTC (his night)'), ('msgs_hour', 'each message in the last hour')): line(t, r, x)
print('\nHIS NO AGAINST HIS YES (only turns that he answered with one of them)')
S = pickle.load(open('signs.pkl', 'rb'))
for nm, s in (('before 15 December', O), ('since', ('2026-12-15T23:02', '2026-12-24T22:00')), ('all', A)):
    d = data('marks', *s); no, yes = d.tid.isin(S['he says no']) | d.y.astype(bool), d.tid.isin(S['he says yes'])
    e = d[no | yes].copy(); e['y'] = no[no | yes].astype(float) - 0.0
    print(nm, len(e), {str(k): (len(v), round(100 * v.mean())) for k, v in e.groupby(pd.cut(e.K, [0, 3, 4, 5, 6, 7, 99]), observed=True).y})
    line('same day', fe(e, ['K'] + C, 'day')); line('same context', fe(e, ['K'] + C, 'ctx'))
print('\nTHE 67 KNOWN CASES (held list and failure lens, not made from the marks)')
t = open('/tmp/claude-0/s/942566632896/scratchpad/studies-trial/mistakes/known.md').read()
import turns as TT
where, before = TT.where, TT.before
rows = [(m[1], m[2]) for m in re.finditer(r'^- (M\d+), \d\d-\d\d \d\d:\d\d, `([0-9a-f-]{13})`', t, re.M)]
msg = {d['id']: d['ts'] for d in TT.base if d['kind'] in ('curator', 'coordinator')}
tid = {i: ('%s/%d' % where[i] if False else before(msg[i])) for _, i in rows if i in msg}
d = data('judged', *N); d['y'] = d.tid.isin(set(tid.values())).astype(float)
print(len(rows), 'cases,', len(tid), 'found,', int(d.y.sum()), 'turns', {str(k): (len(v), round(100 * v.mean(), 1)) for k, v in d.groupby(pd.cut(d.K, [0, 4, 5, 6, 7, 99]), observed=True).y})
line('same day', fe(d, ['K'] + C, 'day')); line('same context', fe(d, ['K'] + C, 'ctx'))
print('\nWHAT RISE THE DATA STILL ALLOW, from 350K to 750K')
for nm, d in (('judged', data('judged', *N)), ('marks before', data('marks', *O)), ('marks, Opus 5.6 alone', data('marks', '2026-12-22', A[1])), ('marks, all', data('marks', *A))):
    for g in ('day', 'ctx'):
        r, n = fe(d, ['K', 'lawake', 'late', 'msgs_hour'] + C, g); b, s = 400 * r.params.K, 400 * r.bse.K
        print('  %-24s same %s: %+.0f points on %.0f in 100 (%+.0f to %+.0f)' % (nm, g, b, 100 * d.y.mean(), b - 1.96 * s, b + 1.96 * s))
