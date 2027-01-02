#!/usr/bin/env python3
# What an episode joins that the annotations do not: into how many pieces its points fall by the ties on file, and where the breaks lie. No model. Some 20 seconds.
import os
HERE=os.path.dirname(os.path.abspath(__file__))+"/"; ROOT=HERE.split("/explorations/")[0]+"/"; OUT=ROOT+"tmp/ties-from-the-episodes"     # OUT: the sessions' answers, not in git
import collections, glob, json, os, re, yaml, statistics as st
B=HERE+'../../../'; W='/home/user/fortress-transcripts-blinded/workbench/'
acts=collections.Counter(); when={}; part={}; chain={}; near=collections.defaultdict(set); far=collections.defaultdict(set); act={}; kinds=collections.Counter(); who={}
def ids(x): return x if isinstance(x,list) else [x]
order=[]
for p in glob.glob(W+'conversation/*.jsonl'):
    for d in map(json.loads,open(p)):
        i=d.get('uuid','')[:13]; when[i]=d.get('timestamp',''); who[i]=d.get('type'); part[i]=os.path.basename(p)
cross=0; tot=0
for p in glob.glob(W+'annotations/*.jsonl'):
    for d in map(json.loads,open(p)):
        if 'points' not in d: continue
        for q in d['points']:
            a='%s.%s'%(d['id'][:13],q['n']); chain[a]=q.get('episode') or d.get('episode'); act[a]=q.get('act') or d.get('act')
            for k in ('to','restates','replaces'):
                for x in ids(q.get(k) or d.get(k) or []):
                    if re.match(r'[0-9a-f]{8}-[0-9a-f]{4}\.\d+$',x):
                        near[a].add(x); near[x].add(a); kinds[k]+=1; tot+=1
                        if part.get(x[:13])!=part.get(a[:13]): cross+=1; kinds[k+' cross']+=1
for p in glob.glob(W+'across/*.jsonl'):
    for d in map(json.loads,open(p)):
        for q in d.get('points',[]):
            a='%s.%s'%(d['id'][:13],q['n'])
            for k,v in q.items():
                if k=='n' or not isinstance(v,list): continue
                for x in v:
                    if isinstance(x,dict) and x.get('judged')!='wrong': far[a].add(x['id']); far[x['id']].add(a); kinds['across '+k]+=1
print(dict(kinds), 'ties',tot,'over parts',cross)
E={os.path.basename(p)[:-5]:yaml.load(open(p),Loader=yaml.BaseLoader) for p in sorted(glob.glob(B+'accounts/episodes/*.yaml'))}
def pts(s): return ['%s.%s'%(m[1],n) for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)',str(s)) for n in m[2].split(',')]
def comps(P,use_far,use_chain,hops):
    par={}
    def f(x):
        while par.setdefault(x,x)!=x: par[x]=par[par[x]]; x=par[x]
        return x
    # join points of one message
    S=set(P)
    for a in P: par[f(a)]=f('m'+a[:13])
    if use_chain:
        for a in P:
            if chain.get(a): par[f(a)]=f('c'+chain[a])
    # ties: direct, and through up to `hops` uncited points between
    for a in P:
        seen={a}; fr={a}
        for h in range(hops):
            nx=set()
            for x in fr:
                ys=near.get(x,set())|(far.get(x,set()) if use_far else set())
                nx|=ys-seen
            seen|=nx; fr=nx
            for y in nx&S: par[f(a)]=f(y)
            # same message as a cited point counts for the next hop too
    return len({f(a) for a in P})
rows=[]
for e,d in E.items():
    P=sorted(set(pts(d.get('from',''))),key=lambda a:when.get(a[:13],''))
    P=[a for a in P if a[:13] in when]
    if len(P)<2: continue
    n=len({a[:13] for a in P}); np=len({part[a[:13]] for a in P})
    rows.append((e,len(P),n,np,comps(P,0,0,1),comps(P,0,1,1),comps(P,1,1,1),comps(P,1,1,2)))
M=lambda k:st.median(r[k] for r in rows)
print(len(rows),'episodes; median points',M(1),'messages',M(2),'parts',M(3))
for k,t in ((4,'ties alone'),(5,'ties+chains'),(6,'+across'),(7,'+across, one point between')): print(t,'pieces: median',M(k),'sum',sum(r[k] for r in rows),'one piece:',sum(r[k]==1 for r in rows))
# where do the pieces break?
brk=collections.Counter(); dist=[]
for e,d in E.items():
    P=sorted({a for a in pts(d.get('from','')) if a[:13] in when},key=lambda a:when[a[:13]])
    msgs=[]
    for a in P:
        if not msgs or msgs[-1]!=a[:13]: msgs.append(a[:13])
    msgs=list(dict.fromkeys(msgs)); byM=collections.defaultdict(set)
    for a in P: byM[a[:13]].add(a)
    linked=collections.defaultdict(set)
    for k,m in enumerate(msgs[1:],1):
        prev=set().union(*[byM[x] for x in msgs[:k]])
        t=set().union(*[near.get(a,set()) for a in byM[m]]); x=set().union(*[far.get(a,set()) for a in byM[m]]); c={chain.get(a) for a in byM[m]}-{None}
        hit='tie' if t&prev else 'chain' if c&{chain.get(a) for a in prev} else 'across' if x&prev else 'none'
        same='same part as the message before' if part[m]==part[msgs[k-1]] else 'another part'
        brk[(same,hit)]+=1
print(); 
for k,v in sorted(brk.items()): print(k,v)
# between two parts of one episode: is there any tie at all?
def t(p): return when[p]
res=collections.Counter(); wide=collections.Counter()
for e,d in E.items():
    P=[a for a in set(pts(d.get('from',''))) if a[:13] in when]
    by=collections.defaultdict(set)
    for a in P: by[part[a[:13]]].add(a)
    ps=sorted(by,key=lambda x:min(when[a[:13]] for a in by[x]))
    for k,p in enumerate(ps[1:],1):
        prev=set().union(*[by[x] for x in ps[:k]]); new=by[p]; era='since 25 Dec' if min(when[a[:13]] for a in new)>='2026-12-24T22' else 'before'
        n=any(near.get(a,set())&prev for a in new); f=any(far.get(a,set())&prev for a in new)
        res[(era,'marks' if n else 'across only' if f else 'nothing')]+=1
print('\nparts joined to the episode before them by:'); print(sorted(res.items()))
