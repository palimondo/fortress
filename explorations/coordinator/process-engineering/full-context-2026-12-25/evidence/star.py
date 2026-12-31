import pickle, pandas as pd
r = pd.read_pickle('judged.pkl'); cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl','rb'))}
import sys
a,b=int(sys.argv[1]),int(sys.argv[2])
s=r[(r.star)&(r.kind>0)]
print(len(s), 'star with a known place by script:', sum(any(p['known'] for p in cases[n]['places']) for n in s.n))
for _,x in s.iloc[a:b].iterrows():
    c=cases[x.n]
    print('\n#%d kind %d  %s %s' % (x.n,x.kind,x.id,x.when), c['found'])
    for p in c['places'][:3]: print('   PLACE', p['known'], p['bare'], p['who'], p['words'][:260])
    for p in c['points'][:4]: print('   ', p['who'], p['id'], p['ts'][5:16], p['act'], '|', p['words'][:330], '|| gloss:', p['says'][:200])
