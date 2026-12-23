# What a program finds alone (question 4). For each message of the curator's in the study's spans:
#  exact: the lines after ">" stand, letters and digits only, in an earlier chat text of the coordinator's;
#  fuzzy: the paragraph of an earlier text that shares the most rare words and pairs of neighbouring words;
# each set against the text that the reader (the coded lines) tied the remark to.
# Usage: python3 -I find.py  ->  found.json (one entry for each message) and the counts
import json,re,glob,math,pickle,collections,bisect,time,sys
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'; t0=time.time()
W=lambda s: re.findall(r"[a-z0-9]+",s.lower().replace("’","'").replace("'",""))
norm=lambda s:' '.join(W(s))
ev=pickle.load(open('/tmp/claude-0/s/942566632896/scratchpad/wall-of-text/ev.pkl','rb'))
A=[(e['ts'],e['text']) for e in ev if e['k']=='A' and e['ts']]; U=[e['ts'] for e in ev if e['k']=='U' and e.get('origin')=='human' and e['ts']]
days=sorted(glob.glob(D+'spans/*.json')); S={}
for f in days:
    d=f[-15:-5]; S[d]=json.load(open(f))
    for e in S[d]:
        if e['k']=='C': A.append((e['ts'],e['x']))
        if e['k']=='H': U.append(e['ts'])
A=sorted(set(A)); U=sorted(set(U)); At=[a[0] for a in A]; An=[norm(a[1]) for a in A]
print('texts',len(A),'curator messages',len(U),round(time.time()-t0,1),'s')
def quotes(x):          # blocks of lines after ">"
    out=[];cur=[]
    for ln in x.split('\n'):
        if ln.lstrip().startswith('>'): cur.append(re.sub(r'^\s*(>\s?)+','',ln))
        elif cur: out.append(cur); cur=[]
    if cur: out.append(cur)
    return out
def exact(block,ts):    # newest earlier text that holds the block, or its longest line when parts are left out
    hi=bisect.bisect_left(At,ts); full=norm(' '.join(block)); cand=[full] if len(full)>=8 else []
    ls=sorted((norm(p) for ln in block for p in re.split(r'\[?(?:…|\.\.\.)\]?',ln)),key=len,reverse=True)
    if ls and len(ls[0])>=12: cand.append(ls[0])
    if ls and len(ls[0])>=60: cand.append(ls[0][:60])
    for k,c in enumerate(cand):
        for i in range(hi-1,-1,-1):
            if c in An[i]: return i,k
        
    return None,None
df=collections.Counter(w for a in An for w in set(a.split())); N=len(A); idf=lambda w: math.log(1+N/(1+df.get(w,0)))
par={}
def paras(i):
    if i not in par:
        par[i]=[(set(w),set(zip(w,w[1:]))) for p in re.split(r'\n+',A[i][1]) if len(w:=W(p))>=4]
    return par[i]
def fuzzy(x,ts,back=60):  # best paragraph among the last `back` texts longer than 120 characters
    q=W(x); s={w for w in q if idf(w)>3}; b={p for p in zip(q,q[1:]) if idf(p[0])+idf(p[1])>5}
    hi=bisect.bisect_left(At,ts); r=[]; n=0
    for i in range(hi-1,-1,-1):
        if len(A[i][1])<120: continue
        n+=1
        if n>back: break
        v=0
        for ws,bs in paras(i): v=max(v,sum(idf(w) for w in s&ws)+2*sum(min(idf(p[0]),idf(p[1])) for p in b&bs))
        r.append((v*(1-0.004*n),i))
    r.sort(reverse=True); return r[:3]
dist=lambda i,ts: bisect.bisect_left(U,ts)-bisect.bisect_right(U,A[i][0])
idx={a:i for i,a in enumerate(A)}
out={}
for d,E in S.items():
    for e in E:
        if e['k']!='H': continue
        qs=quotes(e['x']); r=[]
        for b in qs:
            i,k=exact(b,e['ts']); r.append(dict(q=' '.join(b)[:90],ts=A[i][0] if i is not None else None,how=k,back=dist(i,e['ts']) if i is not None else None))
        rest='\n'.join(l for l in e['x'].split('\n') if not l.lstrip().startswith('>'))
        fz=[dict(v=round(v,1),ts=A[i][0],back=dist(i,e['ts'])) for v,i in fuzzy(rest,e['ts'])] if len(W(rest))>=3 else []
        out[f"{d} H{e['n']}"]=dict(ts=e['ts'],quotes=r,fuzzy=fz,words=len(W(rest)))
json.dump(out,open(D+'found.json','w'),indent=0)
q=[x for v in out.values() for x in v['quotes']]; print('quote blocks',len(q),'found',sum(x['ts'] is not None for x in q),'missed',[ (k,x['q'][:70]) for k,v in out.items() for x in v['quotes'] if x['ts'] is None])
print(round(time.time()-t0,1),'s')
