#!/usr/bin/env python3
"""random-tuples.py SEED COMPONENT NAMES

Writes COMPONENT.fss into the current folder: NAMES names of generic declarations that take a tuple, functions beside
one of Any, and methods of an object and of a trait, each with a random valid set of declarations.  Each is called at a
tuple made at wider types than its elements' run-time types, and the result compared with the declaration that the rules
choose at the run-time types.  The program prints a line DIFF for each that differs, and "done N".
"""
import random, sys
seed=int(sys.argv[1]); comp=sys.argv[2]; K=int(sys.argv[3]); 
R=random.Random(seed)
par={'Any':None,'Object':'Any','Sh':'Object','Ci':'Sh','Sq':'Sh','ZZ32':'Object','String':'Object'}
def up(t):
    r=[]
    while t: r.append(t); t=par[t]
    return r
le=lambda a,b: b in up(a)
T=list(par)
def meet(a,b):
    if le(a,b): return a
    if le(b,a): return b
    return None
def meetT(p,q):
    m=[meet(a,b) for a,b in zip(p,q)]
    return None if None in m else tuple(m)
def close(S):
    S=set(S); ch=True
    while ch:
        ch=False
        for p in list(S):
            for q in list(S):
                if len(p)==len(q):
                    m=meetT(p,q)
                    if m is not None and m not in S: S.add(m); ch=True
    return S
leT=lambda p,q: len(p)==len(q) and all(le(a,b) for a,b in zip(p,q))
vals={'Any':['1','"s"','Ci','Sq','Cx'],'Object':['1','"s"','Ci','Sq','Cx'],'Sh':['Ci','Sq'],'Ci':['Ci'],'Sq':['Sq'],'ZZ32':['1'],'String':['"s"']}
rt={'1':'ZZ32','"s"':'String','Ci':'Ci','Sq':'Sq','Cx':'Object'}
def disp(S,p):
    c=[d for d in S if leT(p,d)]
    for d in c:
        if all(leT(d,e) for e in c): return d
out=['component %s'%comp,'export Executable','trait Sh excludes { String } end\nobject Ci extends Sh end\nobject Sq extends Sh end\nobject Cx end']
tests=[]; tid=0
shapes={2:'(T, %s)',3:'(T, %s, %s)',4:'(T, (%s, %s))',5:'(%s, T, %s)',6:'(%s, (%s, T))'}
arity={2:1,3:2,4:2,5:2,6:2}
lab=lambda n,d: n+'('+','.join(d)+')'
meth=[]
for k in range(K):
    n='nm%d'%k; sh=R.choice([2,3,4,5]); a=arity[sh]
    S=close({tuple(R.choice(T) for _ in range(a)) for _ in range(R.randint(1,4))})
    form=R.choice(['fn','fn','dot','trait','two'])
    ds=[]
    for d in sorted(S):
        t=shapes[sh]%d
        extra=', k: T' if form=='two' else ''
        ds.append('%s[\\T extends Object\\](x: %s%s): String = "%s"'%(n,t,extra,lab(n,d)))
    if form in('fn','two'):
        out+=ds
        fall='any'
        out.append('%s(x: Any%s): String = "any"'%(n,', k: Any' if form=='two' else ''))
    else:
        fall=None
        if form=='dot': out.append('object Ob%d\n    %s\nend'%(k,'\n    '.join(ds)))
        else:
            up_=ds
            out.append('trait Tr%d\n    %s\nend\nobject Ob%d extends Tr%d end'%(k,'\n    '.join(ds),k,k))
    for _ in range(6):
        st=tuple(R.choice(T) for _ in range(a)); args=[R.choice(vals[t]) for t in st]
        t0=R.choice(['ZZ32','Ci','String','Object','Sh']); v0=R.choice(vals[t0])
        s=shapes[sh].replace('T','@')
        ty=(s%st).replace('@',t0); va=(s%tuple(args)).replace('@',v0)
        w=disp(S,tuple(rt[x] for x in args))
        m=disp(S,st)
        if form in('dot','trait') and m is None: continue
        tid+=1
        tests.append('    p%d: %s = %s'%(tid,ty,va))
        call={'fn':'%s(p%d)'%(n,tid),'two':'%s(p%d, q%d)'%(n,tid,tid),'dot':'Ob%d.%s[\\%s\\](p%d)'%(k,n,t0,tid),'trait':'Ob%d.%s[\\%s\\](p%d)'%(k,n,t0,tid)}[form]
        if form=='two': tests.append('    q%d: %s = %s'%(tid,t0,v0))
        want=lab(n,w) if w is not None else 'any'
        if form=='two' and rt[v0]!=t0: want=None
        if want: tests.append('    ck(%s, "%s", "%d")'%(call,want,tid))
half=[tests[i:i+60] for i in range(0,len(tests),60)]
# keep bindings with their use: one function
blocks=[];cur=[]
for t in tests:
    cur.append(t)
    if len(cur)>30 and ' ck(' in t: blocks.append(cur); cur=[]
blocks.append(cur)
for i,h in enumerate(blocks): out.append('r%d(): () = do\n%s\n    end'%(i,'\n'.join(h)))
out.append('''ck(got: String, want: String, id: String): () =
    if got = want then () else println("DIFF " || id || " got " || got || " want " || want) end
run(): () = do
%s
    println("done %d")
end
end
'''%('\n'.join('    r%d()'%i for i in range(len(blocks))),tid))
open(comp+'.fss','w').write('\n'.join(out))
