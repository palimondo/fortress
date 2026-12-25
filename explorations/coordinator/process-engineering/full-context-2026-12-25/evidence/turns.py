"""turns.py: one row for each turn of the coordinator's (from what set it off to the text that ends it), with how full the context was at its end, and the
faults of both looks that lie in it. Writes turns.pkl, faults.pkl.
  judged: the 400 counted cases of 15 to 24 December; marks: the cases that the script makes from the readers' marks, 13 September to 24 December."""
import pickle, collections, sys, re
import pandas as pd, numpy as np
sys.dont_write_bytecode = True
from placed import PLACED
base = pickle.load(open('base.pkl', 'rb'))
ctxs = collections.OrderedDict()
for d in base: ctxs.setdefault(d['ctx'], []).append(d)
sec = lambda t: pd.Timestamp(t).timestamp()
pts = collections.defaultdict(list)
for p in pickle.load(open('points-all.pkl', 'rb')): pts[p['id'].partition('.')[0]].append(p)
T, where = [], {}
for ctx, R in ctxs.items():
    turn, of = 0, {}
    ans = [d for d in R if d['kind'] == 'answer']
    if not ans: continue
    for a in ans:
        of[a['id']] = turn
        if a['stop'] != 'tool_use': turn += 1
    n = turn + (ans[-1]['stop'] == 'tool_use')
    rows = [dict(ctx=ctx, turn=i, msgs=0, texts=0, chars=0, calls=0, failed=0, answers=0, output=0, via=set(), topics=collections.Counter(), said=0, fullend=None, first=None, last=None, msgchars=0) for i in range(n)]
    for a in ans:
        t = rows[of[a['id']]]
        t['answers'] += 1; t['output'] += a['output'] or 0
        if a['full'] > 0: t['fullend'] = a['full']; t.setdefault('fullstart', a['full'])
        t['model'], t['effort'] = a['model'], a['effort']; t['ended'] = a['stop'] != 'tool_use'
        t['first'] = t['first'] or a['ts']; t['last'] = a['ts']; t['endid'] = a['id']
    for d in R:
        if d['kind'] in ('coordinator', 'call') and d.get('answer') in of:
            k = of[d['answer']]
            t = rows[k]; where[d['id']] = (ctx, k)
            if d['kind'] == 'call': t['calls'] += 1; t['failed'] += d['failed'] == 'failed'
            else:
                t['texts'] += 1; t['chars'] += d['n']; t['last'] = max(t['last'], d['ts'])
                if d['final']: t['finalid'] = d['id']; t['finalchars'] = d['n']
                for p in pts.get(d['id'], ()):
                    t['said'] += 1
                    if p['topic']: t['topics'][tuple(p['topic'])] += 1
        elif d['kind'] == 'curator':
            r = d['read'] or d['ts']
            k = next((of[a['id']] for a in ans if a['ts'] >= r), None)
            if k is None: continue
            t = rows[k]; t['msgs'] += 1; t['via'].add(d['via']); t['msgchars'] += d['n']; where.setdefault(d['id'], (ctx, k)); t.setdefault('asked', d['ts'])
    opened = sec(R[0]['opened']); seen = 0
    for t in rows:
        t.update(opened=R[0]['opened'], how=R[0]['how'], open_h=(sec(t['last']) - opened) / 3600, msgs_before=seen); seen += t['msgs']
        T.append(t)
T = pd.DataFrame(T)
T['ts'] = T['last']; T['day'] = T.ts.str[:10]
T['wide'] = [c.most_common(1)[0][0][0] if c else None for c in T.topics]; T['narrow'] = [c.most_common(1)[0][0][1] if c else None for c in T.topics]
T['tid'] = T.ctx + '/' + T.turn.astype(str)
first = T[T.turn == 0].set_index('ctx').fullend; T['boot'] = T.ctx.map(first)
T['nturns'] = T.groupby('ctx').turn.transform('max') + 1
T['peak'] = T.groupby('ctx').fullend.transform('max')
# how long the curator had been at it: since the first message after a pause of four hours
M = sorted({(d['ts']) for d in base if d['kind'] == 'curator'}); ms = np.array([sec(t) for t in M]); start = ms.copy()
for i in range(1, len(ms)): start[i] = ms[i] if ms[i] - ms[i-1] > 4 * 3600 else start[i-1]
tt = T.ts.map(sec).values; i = np.searchsorted(ms, tt, side='right') - 1; i = np.clip(i, 0, None)
T['awake_h'] = (tt - start[i]) / 3600; T['since_msg_h'] = (tt - ms[i]) / 3600
T['msgs_hour'] = [((ms > x - 3600) & (ms <= x)).sum() for x in tt]
T['hour'] = T.ts.str[11:13].astype(int); T['sec'] = tt
F = []
judged = pd.read_pickle('judged.pkl').set_index('n'); cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl', 'rb'))}
for n, x in judged[judged.kind > 0].iterrows():
    c = cases[n]; known = [p['bare'] for p in c['places'] if p['known'] and p['bare'] in where]; react = c['points'][0]['id'].partition('.')[0]
    if not x.star and x.id in where: at, how = x.id, 'list'
    elif known: at, how = known[0], 'marks'
    elif PLACED.get(n) == 'near': at, how = react, 'near'
    elif PLACED.get(n) and PLACED[n] != 'far': at, how = PLACED[n], 'eye'
    else: at, how = None, 'far'
    F.append(dict(look='judged', n=n, kind=x.kind, found=c['found'], how=how, at=at, tid='%s/%d' % where[at] if at in where else None, react=react, react_tid='%s/%d' % where[react] if react in where else None, react_ts=c['points'][0]['ts']))
for c in pickle.load(open('cases-all.pkl', 'rb')):
    known = [p['bare'] for p in c['places'] if p['known'] and p['bare'] in where]; react = c['points'][0]['id'].partition('.')[0]
    at = known[0] if known else None
    acts = {(p['act'], v) for p in c['points'] if p['who'] == 'curator' for v in (p['more'] or [''])}
    F.append(dict(look='marks', n=c['n'], kind=None, found=c['found'], how='marks' if at else 'none', at=at, tid='%s/%d' % where[at] if at else None, react=react, react_tid='%s/%d' % where[react] if react in where else None, react_ts=c['points'][0]['ts'],
                  strong=len({p['who'] for p in c['points']}) == 2, topic=c['points'][0]['topic']))
F = pd.DataFrame(F)
# where no place is known: the last turn that had told him something before the reaction, over a compaction too
told = T[(T.finalchars > 1)].sort_values('sec') if 'finalchars' in T else T
tsec, ttid = told.sec.values, told.tid.values
def before(ts):
    k = np.searchsorted(tsec, sec(ts), side='left') - 1
    return ttid[k] if k >= 0 else None
F['prev_tid'] = [before(t) for t in F.react_ts]
F.loc[F.how == 'near', 'tid'] = F.prev_tid
F['tid_imp'] = F.tid.fillna(F.prev_tid)
T.to_pickle('turns.pkl'); F.to_pickle('faults.pkl')
if __name__ == '__main__':
    print(len(T), 'turns', (T.ts >= '2026-09-13T20:44').sum()); print(F.groupby(['look', 'how']).agg(n=('n', 'size'), placed=('tid', lambda x: x.notna().sum())))
    m = F.merge(T[['tid', 'fullend', 'sec', 'ctx']], on='tid').merge(T[['tid', 'fullend', 'sec', 'ctx']].add_prefix('r_'), left_on='react_tid', right_on='r_tid')
    m['same'] = m.ctx == m.r_ctx; m['lag'] = (m.react_ts.map(sec) - m.sec) / 60; m['grew'] = m.r_fullend - m.fullend
    for k, g in m[m.how != 'near'].groupby('look'):
        print(k, 'reaction in the same context', g.same.mean().round(3), 'lag min, quartiles', g.lag.quantile([.1, .25, .5, .75, .9]).round(1).tolist(), 'grew K (same)', (g[g.same].grew.quantile([.25, .5, .75, .9]) / 1000).round(1).tolist())
