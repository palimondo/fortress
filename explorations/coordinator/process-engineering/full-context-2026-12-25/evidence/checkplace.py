import pickle, pandas as pd
r = pd.read_pickle('judged.pkl'); cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl','rb'))}
s=r[(~r.star)&(r.kind>0)].sample(36,random_state=7).sort_values('n')
for _,x in s.iterrows():
    c=cases[x.n]
    print('\n#%d kind %d  %s %s' % (x.n,x.kind,x.id,x.when), c['found'])
    for p in c['places'][:3]:
        if p['known']: print('   PLACE', p['bare'], p['who'], p['words'][:300])
    for p in c['points'][:3]: print('   ', p['who'], p['id'][:8], p['ts'][5:16], p['act'], '|', p['words'][:230], '|| ', p['says'][:150])
