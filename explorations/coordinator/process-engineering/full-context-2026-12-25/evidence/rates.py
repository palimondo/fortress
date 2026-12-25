"""rates.py: the plain rates, by how full the context was, with several denominators."""
import pandas as pd, numpy as np
T, F = pd.read_pickle('turns.pkl'), pd.read_pickle('faults.pkl')
B = [0, 300e3, 400e3, 500e3, 600e3, 700e3, 9e9]; L = ['<300', '300-400', '400-500', '500-600', '600-700', '700+']
def tab(T, F, B=B, L=L, name=''):
    T = T[T.fullend.notna()].copy(); T['band'] = pd.cut(T.fullend, B, labels=L, right=False)
    f = F[F.tid.isin(T.tid)].merge(T[['tid', 'band']], on='tid')
    f['talk'] = f.tid.isin(T[T.msgs > 0].tid)
    g = T.groupby('band', observed=False).agg(turns=('tid', 'size'), talk=('msgs', lambda x: (x > 0).sum()), msgs=('msgs', 'sum'), chars=('chars', 'sum'), said=('said', 'sum'), answers=('answers', 'sum'), calls=('calls', 'sum'))
    g['faults'] = f.groupby('band', observed=False).size()
    g['faulty_turns'] = f.drop_duplicates('tid').groupby('band', observed=False).size()
    g['ft_talk'] = f[f.talk].drop_duplicates('tid').groupby('band', observed=False).size()
    out = g[['turns', 'talk', 'msgs', 'faults', 'faulty_turns']].copy()
    out['per100msgs'] = 100 * g.faults / g.msgs
    out['per100turns'] = 100 * g.faults / g.turns
    out['%talk turns faulty'] = 100 * g.ft_talk / g.talk
    out['per100Kchars'] = 1e5 * g.faults / g.chars
    out['per100points'] = 100 * g.faults / g.said
    out['per100calls'] = 100 * g.faults / g.calls
    print('\n' + name); print(out.round(1).to_string())
J = T[(T.ts >= '2026-12-15T23:02') & (T.ts < '2026-12-24T15:24')]
if __name__ == '__main__':
    I = F.assign(tid=F.tid_imp)
    j = F[F.look == 'judged']
    tab(J, j, name='judged, all'); tab(J[J.turn > 0], j, name='judged, without the boot turn')
    tab(J[J.turn > 0], j[j.found == 'the curator found fault'], name='judged, he found it'); tab(J[J.turn > 0], j[j.found != 'the curator found fault'], name='judged, admitted or found by itself')
    O = T[(T.ts >= '2026-09-13T20:44') & (T.ts < '2026-12-15T23:02')]; m = F[F.look == 'marks']
    tab(O, m, [0, 200e3, 300e3, 400e3, 500e3, 600e3, 700e3, 9e9], ['<200', '200-300'] + L[1:], name='marks before 15 December, all')
    tab(O[O.turn > 0], m, [0, 200e3, 300e3, 400e3, 500e3, 600e3, 700e3, 9e9], ['<200', '200-300'] + L[1:], name='marks before 15 December, without the boot turn')
    tab(J[J.turn > 0], m, name='marks, the same nine days (all 450 kinds of case)')
    tab(O[O.turn > 0], I[I.look == 'marks'], [0, 200e3, 300e3, 400e3, 500e3, 600e3, 700e3, 9e9], ['<200', '200-300'] + L[1:], name='marks before 15 December, no boot turn, the unplaced set to the text before the reaction')
    tab(J[J.turn > 0], I[I.look == 'judged'], name='judged, no boot turn, the unplaced set to the text before the reaction')
