"""seek.py: for the counted cases without a known place, the passages of the coordinator's (texts and calls) from before the reaction that share most
rare words with the fault. To be read by eye; the choice goes into placed.json."""
import pickle, re, math, collections, pandas as pd, sys
r = pd.read_pickle('judged.pkl'); cases = {c['n']: c for c in pickle.load(open('cases-dec.pkl','rb'))}
base=sorted([d for d in pickle.load(open('base.pkl','rb')) if d['kind'] in ('coordinator','call') and d['ts']>='2026-12-10'],key=lambda d:d['ts'])
W=lambda t:set(re.findall(r'[a-z0-9]{3,}',(t or '').lower()))
df=collections.Counter(w for d in base for w in W(d['text'])); N=len(base)
s=r[(r.star)&(r.kind>0)]
s=s[[not any(p['known'] for p in cases[n]['places']) for n in s.n]]
print(len(s))
a,b=int(sys.argv[1]),int(sys.argv[2])
for _,x in s.iloc[a:b].iterrows():
    c=cases[x.n]; t0=min(p['ts'] for p in c['points']); me={p['id'].split('.')[0] for p in c['points']}
    want=W(' '.join(p['words'] for p in c['places']))|W(' '.join(p['words']+' '+p['says'] for p in c['points'][:3]))
    key=W(' '.join(p['words'] for p in c['places']))
    sc=[]
    for d in base:
        if d['ts']<t0 and d['id'] not in me and (pd.Timestamp(t0)-pd.Timestamp(d['ts'])).total_seconds()<4*86400:
            h=W(d['text'])&want
            v=sum(math.log(N/df[w])*(3 if w in key else 1) for w in h)/math.sqrt(60+len(W(d['text'])))
            v*=1 if (pd.Timestamp(t0)-pd.Timestamp(d['ts'])).total_seconds()<86400 else .7
            sc.append((v,d))
    sc.sort(key=lambda z:-z[0])
    last=[d for d in base if d['ts']<t0 and d['kind']=='coordinator' and d.get('final')][-1]
    print('\n#%d %s %s | %s | %s'%(x.n,x.id,x.when,'; '.join(p['words'] for p in c['places'])[:120],c['points'][0]['says'][:200]))
    for v,d in sc[:3]:
        ws=[w for w in W(d['text'])&want if df[w]<N*.02]
        i=min([d['text'].lower().find(w) for w in sorted(ws,key=lambda w:df[w])[:1]]+[10**6]); i=0 if i==10**6 else max(0,i-90)
        print('   %.1f %s %s %s: %s'%(v,d['id'],d['ts'][5:16],d['kind'][:5],' '.join(d['text'][i:i+230].split())))
    print('   LAST %s %s: %s'%(last['id'],last['ts'][5:16],' '.join(last['text'][:110].split())))
