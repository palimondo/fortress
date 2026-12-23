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
db=sqlite3.connect(':memory:'); db.execute("create virtual table m using fts5(x)"); db.executemany('insert into m(rowid,x) values(?,?)',[(i+1,j) for i,j in enumerate(joined)])
random.seed(1)
for p in (0,.2,.4,.6):
    ok=ok2=0; t1=t2=0; n=0
    for q,up,i in known:
        g=[(random.choice(vocab) if random.random()<.7 else None) if random.random()<p else w for w in q[:40]]; g=[w for w in g if w]
        if len(g)<4: continue
        n+=1; a=time.time(); r=best(g,up); t1+=time.time()-a; ok+=any(joined[j].find(' '.join(q))>=0 for _,j in r[:1])
        a=time.time(); z=db.execute("select rowid from m where m match ? and rowid<=? order by rank limit 1",(' OR '.join(set(g)),up)).fetchall(); t2+=time.time()-a; ok2+=bool(z) and joined[z[0][0]-1].find(' '.join(q))>=0
    print(f'words wrong {int(p*100)} %: {n} quotes; plain Python right {ok} ({1000*t1/n:.0f} ms each); SQLite search right {ok2} ({1000*t2/n:.1f} ms each)')
print('--- dictated, no quote: the best match')
D=[(ts,x) for ts,x in H if not re.search(r'(?m)^\s*>',x) and 300<len(x)<1500 and ts>'2026-12-14']
for ts,x in random.sample(D,min(6,len(D))):
    up=sum(1 for c in C if c[0]<ts); r=best(W(x),up); print(ts[5:16],'|',x[:170].replace('\n',' '),'\n    ->',[(round(v),up-1-i,C[i][1][:90].replace('\n',' ')) for v,i in r[:2]])
