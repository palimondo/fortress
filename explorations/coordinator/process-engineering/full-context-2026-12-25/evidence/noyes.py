"""noyes.py: 'acted without a clear yes', the one kind that the first study saw at the full end: its cases, the launches as denominator, and the same
kind sought in the older marks by words."""
import pandas as pd, numpy as np, pickle, re
from model import T, F, data, fe, line
base = pickle.load(open('base.pkl', 'rb'))
f = F[(F.look == 'judged') & (F.kind == 10)].merge(T[['tid', 'K', 'day', 'ctx', 'msgs', 'ts']], left_on='tid_imp', right_on='tid', suffixes=('', '_t'))
cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl', 'rb'))}
for _, x in f.iterrows(): print(x.n, x.how, x.ts[5:16], round(x.K, 2), 'talk' if x.msgs else 'notice', x.ctx[:8], cases[x.n]['points'][0]['says'][:130])
B = [0, 2, 3, 4, 5, 6, 7, 99]; L = ['<200', '200', '300', '400', '500', '600', '700+']
c = pd.DataFrame([d for d in base if d['kind'] == 'call' and d['tool'] in ('Agent', 'Workflow', 'Task') and d['ts'] >= '2026-09-13T20:44'])
c['b'] = pd.cut(c.full / 1e5, B, labels=L); c['new'] = c.ts >= '2026-12-15T23:02'
print(c.groupby(['new', 'b'], observed=False).size().unstack())
# the older talk, by words of the readers' sentences and of the two
W_ = re.compile(r"without (?:the curator's |his |a |any |your |their |asking|being asked)(?:clear )?(?:yes|go|approval|permission|word|consent|ok|the curator|him)?|never approved|not approved|didn't approve|hadn't approved|did not approve|before (?:the curator|he|you) (?:had )?(?:agreed|approved)|nobody (?:had )?asked|no one asked|never asked (?:for|you)|not asked for|unasked|didn't ask (?:for|you)|did not ask for|without asking|you didn't say go|no go\b|not a go|took .{0,60} (?:as|for) (?:a|the) (?:go|yes)|jumped the gun|I (?:didn't|did not|never) (?:tell|told|ask|asked) you to|why did you (?:launch|start|stop|delete|commit|push)|launched (?:it )?(?:too early|before)", re.I)
A = {c['n']: c for c in pickle.load(open('cases-all.pkl', 'rb'))}
hit = {n for n, c in A.items() if any(W_.search(p['words'][:600] + ' || ' + (p['says'] or '')) for p in c['points'])}
m = F[(F.look == 'marks') & F.n.isin(hit)].merge(T[['tid', 'K', 'ctx', 'day', 'msgs', 'ts']], left_on='tid_imp', right_on='tid', suffixes=('', '_t'))
print(len(hit), 'cases by words;', (m.ts < '2026-12-15T23:02').sum(), 'before 15 December')
pickle.dump(sorted(hit), open('noyes-hits.pkl', 'wb'))
for nm, a, b in (('before 15 December', '2026-09-13T20:44', '2026-12-15T23:02'), ('since', '2026-12-15T23:02', '2026-12-24T22:00')):
    g = m[(m.ts >= a) & (m.ts < b)]; t = T[(T.ts >= a) & (T.ts < b) & (T.msgs > 0) & (T.turn > 0)]
    x = pd.DataFrame(dict(cases=pd.cut(g.K, B, labels=L).value_counts()[L], talk=pd.cut(t.K, B, labels=L).value_counts()[L])); x['per 100'] = (100 * x.cases / x.talk).round(1); print(nm); print(x.T.to_string())
    d = data('marks', a, b); d['y'] = d.tid.isin(g.tid_imp).astype(float)
    line('same day', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'day')); line('same context', fe(d, ['K', 'len', 'mlen', 'lcalls'], 'ctx'))
if __name__ == '__main__':
    import random; random.seed(4)
    for n in random.sample([n for n in sorted(hit) if A[n]['points'][0]['ts'] < '2026-12-15T23'], 25): print(n, ' / '.join((p['who'][:3] + ': ' + p['words'][:160].replace('\n', ' ') + ' || ' + (p['says'] or '')[:130]) for p in A[n]['points'][:2]))
