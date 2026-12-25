"""model.py: does a fuller context raise the chance that a turn holds a mistake? Points per 100 turns for each further 100K of context, for turns that
answer a message of his, without the boot turn. Linear probability with groups held fixed, errors clustered by context; a conditional logit as check."""
import pandas as pd, numpy as np, warnings, sys
import statsmodels.api as sm
from statsmodels.discrete.conditional_models import ConditionalLogit
warnings.filterwarnings('ignore')
T, F = pd.read_pickle('turns.pkl'), pd.read_pickle('faults.pkl')
T['K'] = T.fullend / 1e5
def data(look, a, b, found=None, imp=True, kinds=None, boot=False):
    d = T[(T.ts >= a) & (T.ts < b) & (T.msgs > 0) & T.K.notna()].copy()
    if not boot: d = d[d.turn > 0]
    f = F[F.look == look]
    if found == 'he': f = f[f.found == 'the curator found fault']
    if found == 'self': f = f[f.found == 'found by itself or by a worker']
    if found == 'adm': f = f[f.found == 'admitted in reply to the curator']
    if kinds: f = f[f.kind.isin(kinds)]
    d['y'] = d.tid.isin(f.tid_imp if imp else f.tid).astype(float)
    d['len'] = np.log1p(d.chars); d['mlen'] = np.log1p(d.msgchars); d['lcalls'] = np.log1p(d.calls); d['lawake'] = d.awake_h.clip(0, 20); d['late'] = d.hour.isin([22, 23, 0, 1, 2, 3]).astype(float)
    d['hourblock'] = d.ts.str[:13]; d['hb3'] = d.day + '-' + (d.hour // 3).astype(str); d['t'] = d.turn / 10; d['oh'] = d.open_h
    d['fable'] = d.model.str.contains('fable').astype(float)
    return d
def fe(d, xs, group, cl='ctx'):
    """Linear probability, the group's mean taken out; clustered by context."""
    d = d.dropna(subset=xs + ['y'])
    X, y = d[xs].astype(float), d.y
    if group:
        n = d.groupby(group).y.transform('size'); d = d[n > 1]; X, y = d[xs].astype(float), d.y
        X = X - X.groupby(d[group]).transform('mean'); y = y - y.groupby(d[group]).transform('mean')
    else: X = sm.add_constant(X)
    r = sm.OLS(y, X).fit(cov_type='cluster', cov_kwds=dict(groups=pd.factorize(d[cl])[0]))
    return r, len(d)
def line(name, r, x='K'):
    r, n = r; b, s = 100 * r.params[x], 100 * r.bse[x]
    print('  %-58s %+5.1f  (%+5.1f to %+5.1f)  p %.3f  n %d' % (name, b, b - 1.96 * s, b + 1.96 * s, r.pvalues[x], n))
def clogit(d, xs, group, x='K'):
    g = d.groupby(group).y.transform('mean'); e = d[(g > 0) & (g < 1)]
    r = ConditionalLogit(e.y, e[xs].astype(float), groups=pd.factorize(e[group])[0]).fit(disp=0)
    b, s = r.params[x], r.bse[x]
    print('  %-58s odds x%.2f (%.2f to %.2f)  p %.3f  n %d' % ('conditional logit, ' + group, np.exp(b), np.exp(b - 1.96 * s), np.exp(b + 1.96 * s), r.pvalues[x], len(e)))
def report(name, d):
    print('\n%s: %d turns, %d with a mistake, %d contexts' % (name, len(d), d.y.sum(), d.ctx.nunique()))
    line('bare', fe(d, ['K'], None))
    line('+ length of text and message, calls', fe(d, ['K', 'len', 'mlen', 'lcalls'], None))
    line('+ hours he is at it, night, messages in the hour', fe(d, ['K', 'len', 'mlen', 'lcalls', 'lawake', 'late', 'msgs_hour'], None))
    line('same day', fe(d, ['K'], 'day'))
    line('same day + all of these', fe(d, ['K', 'len', 'mlen', 'lcalls', 'lawake', 'late', 'msgs_hour'], 'day'))
    line('same context', fe(d, ['K'], 'ctx'))
    line('same context + all of these', fe(d, ['K', 'len', 'mlen', 'lcalls', 'lawake', 'late', 'msgs_hour'], 'ctx'))
    line('same three hours', fe(d, ['K'], 'hb3')); line('same hour', fe(d, ['K'], 'hourblock'))
    line('same hour + length, calls', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'hourblock'))
    clogit(d, ['K', 'len', 'mlen', 'lcalls'], 'ctx'); clogit(d, ['K', 'len', 'mlen', 'lcalls'], 'hb3')
if __name__ == '__main__':
    N, O = ('2026-12-15T23:02', '2026-12-24T15:24'), ('2026-09-13T20:44', '2026-12-15T23:02')
    report('JUDGED, nine days', data('judged', *N)); report('JUDGED, only the known places', data('judged', *N, imp=False)); report('JUDGED, he found it', data('judged', *N, found='he'))
    report('MARKS, before 15 December', data('marks', *O)); report('MARKS before, only known places', data('marks', *O, imp=False)); report('MARKS before, he found it', data('marks', *O, found='he'))
    report('MARKS before, found by itself', data('marks', *O, found='self'))
