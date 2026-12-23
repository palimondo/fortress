# Trial: find the message that a remark refers to when the quote is inexact, with nothing but Python's own library.
import json,re,sys,time,math,random,collections,sqlite3
T='/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl'
W=lambda s: re.findall(r"[a-z0-9]+",s.lower())
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
t=time.time(); C=[]; H=[]
for l in open(T,encoding='utf-8'):
    if '"type":"assistant"' not in l and '"kind":"human"' not in l and '"kind": "human"' not in l: continue
    try: d=json.loads(l)
    except Exception: continue
    if d.get('isSidechain'): continue
    ts=d.get('timestamp',''); c=(d.get('message') or {}).get('content')
    if d.get('type')=='assistant':
        x=text(c)
        if len(x)>200: C.append((ts,x,W(x)))
    elif (d.get('origin') or {}).get('kind')=='human': H.append((ts,text(c)))
    elif ((d.get('attachment') or {}).get('origin') or {}).get('kind')=='human': H.append((ts,text(d['attachment'].get('prompt'))))
print('read',round(time.time()-t,1),'s; my messages',len(C),sum(len(c[1]) for c in C)//1000,'K characters; his',len(H))
t=time.time(); df=collections.Counter(w for c in C for w in set(c[2])); N=len(C); idf=lambda w: math.log(1+N/(1+df.get(w,0)))
vocab=list(df); bi=[(set(c[2]),set(zip(c[2],c[2][1:]))) for c in C]; print('index',round(time.time()-t,2),'s')
def best(q,upto):                                   # rare words shared, and pairs of neighbours shared count twice
    s=set(q); b=set(zip(q,q[1:])); r=[]
    for i in range(upto):
        ws,bs=bi[i]; v=sum(idf(w) for w in s&ws)+2*sum(min(idf(x),idf(y)) for x,y in b&bs)
        r.append((v,i))
    return sorted(r,reverse=True)[:3]
norm=lambda s:' '.join(W(s)); joined=[norm(c[1]) for c in C]
known=[]
for ts,x in H:
    q=[re.sub(r'^\s*>\s?','',ln) for ln in x.split('\n') if ln.lstrip().startswith('>')]; k=norm(' '.join(q))
    if len(k)<30: continue
    up=sum(1 for c in C if c[0]<ts); f=[i for i in range(up) if k in joined[i]]
    if f: known.append((k.split(),up,f[-1]))

random.seed(2); common=[w for w,_ in df.most_common(400)]
def run(name,f):
    out=[]
    for p in (.2,.4,.6):
        ok=n=0
        for q,up,i in known:
            w=q[:40]; g=f(w,p)
            if len(g)<4: continue
            n+=1; r=best(g,up); ok+=bool(r) and joined[r[0][1]].find(' '.join(q))>=0
        out.append(f'{int(p*100)} %: {ok} of {n}')
    print(name,'|',' | '.join(out))
def rnd(w,p): return [random.choice(vocab) if random.random()<p else x for x in w]
def rare(w,p):
    k=set(sorted(range(len(w)),key=lambda i:-idf(w[i]))[:round(p*len(w))]); return [random.choice(common) if i in k else x for i,x in enumerate(w)]
def rare2(w,p):   # the rarest words become other rare words
    k=set(sorted(range(len(w)),key=lambda i:-idf(w[i]))[:round(p*len(w))]); return [random.choice(vocab) if i in k else x for i,x in enumerate(w)]
run('any word becomes another real word',rnd); run('the rarest words become common words',rare); run('the rarest words become other rare words',rare2)
