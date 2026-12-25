#!/usr/bin/env python3
"""random-values.py SEED COMPONENT NAMES [cross]

Writes COMPONENT.fss into the current folder: NAMES overloaded names, each with a random valid set of declarations of
several numbers of arguments, plain ones or ones with one static parameter, passed at random arrow types and bound to
variables.  Each call is compared with the declaration that the rules choose at the arguments' run-time types.  The
program prints a line DIFF for each that differs, and "done N".  With a fourth argument, the api and component
COMPONENTA declare some of each name's declarations.  A name whose value the code generator refuses,
since no declaration of one number of arguments is less specific than each other one, is bound to no variable.
"""
import random, sys
seed=int(sys.argv[1]); comp=sys.argv[2]; K=int(sys.argv[3]); cross=len(sys.argv)>4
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
def lab(n,d): return n+'('+','.join(d)+')'
decls=[]; api=[]; tests=[]; aps=[]; dyn=[]
def d2s(d): return '('+', '.join('x%d: %s'%(i,t) for i,t in enumerate(d))+')'
def ty(d): return '()' if not d else d[0] if len(d)==1 else '('+', '.join(d)+')'
tid=0
for k in range(K):
    n='nm%d'%k
    gen= R.random()<0.25
    S=set()
    for a in R.sample([0,1,2,3],R.choice([1,2,2,3])):
        for _ in range(1 if a==0 else R.randint(1,4)): S.add(tuple(R.choice(T) for _ in range(a)))
    S=close(S)
    if gen: S={('T',)+d for d in S if len(d)<3} or {('T',)}
    A=set()
    if cross and not gen:
        A=close(set(R.sample(sorted(S),R.randint(0,len(S)))))
        S=close(S|A)
    for d in sorted(S):
        if gen:
            l=n+'[\\\\T extends Object\\\\]'.replace('\\\\','\\')+d2s(d)+': String = "'+lab(n,d)+'"'
            decls.append(l)
        elif d in A:
            api.append((n+d2s(d)+': String', lab(n,d)))
        else: decls.append(n+d2s(d)+': String = "'+lab(n,d)+'"')
    ref=n
    if gen:
        st=R.choice(['ZZ32','String','Sh','Ci'])
        S2={(st,)+d[1:]:d for d in sorted(S)}; ref=n+'[\\'+st+'\\]'
    else: S2={d:d for d in sorted(S)}
    for a in {len(d) for d in S2}:
        for _ in range(4):
            D=tuple(R.choice(T) for _ in range(a))
            if gen: D=(R.choice([t for t in T if le(t,st)]),)+D[1:]
            m=disp(S2,D)
            if m is None: continue
            args=[R.choice(vals[t]) for t in D]
            w=disp(S2,tuple(rt[x] for x in args))
            tid+=1
            aps.append('ap%d(f: %s -> String%s): String = f(%s)'%(tid,ty(D),''.join(', y%d: %s'%(i,t) for i,t in enumerate(D)),', '.join('y%d'%i for i in range(a))))
            tests.append('    ck(ap%d(%s), "%s", "%d")'%(tid,', '.join([ref]+args),lab(n,S2[w]),tid))
    prin=all(any(all(leT(e,d) for e in S2 if len(e)==a) for d in S2 if len(d)==a) for a in {len(d) for d in S2})
    if prin:
        tid+=1; v='v%d'%k
        body=[]
        for a in {len(d) for d in S2}:
            for _ in range(3):
                d=R.choice([e for e in S2 if len(e)==a])
                args=[R.choice(vals[t]) for t in d]
                w=disp(S2,tuple(rt[x] for x in args)); tid+=1
                ln=''.join('        aa%dx%d: %s = %s\n'%(tid,i,t,x) for i,(t,x) in enumerate(zip(d,args)))
                body.append(ln+'        ck(%s(%s), "%s", "%d")'%(v,', '.join('aa%dx%d'%(tid,i) for i in range(a)),lab(n,S2[w]),tid))
        dyn.append('g%d(): () = do\n        %s = %s\n'%(k,v,ref)+'\n'.join(body)+'\n    end\n')
        tests.append('    g%d()'%k)
base='trait Sh excludes { String } end\nobject Ci extends Sh end\nobject Sq extends Sh end\nobject Cx end\n'
out='component %s\nexport Executable\n'%comp
if cross:
    out=out.replace('export','import %sA.{...}\nexport'%comp)
    open(comp+'A.fsi','w').write('api %sA\n%s%s\nend\n'%(comp,base,'\n'.join(a for a,_ in api)))
    open(comp+'A.fss','w').write('component %sA\nexport %sA\n%s%s\nend\n'%(comp,comp,base,'\n'.join('%s = "%s"'%x for x in api)))
else: out+=base
out+='\n'.join(decls+aps+dyn)
half=[tests[i:i+60] for i in range(0,len(tests),60)]
for i,h in enumerate(half): out+='\nr%d(): () = do\n%s\n    end\n'%(i,'\n'.join(h))
out+='''ck(got: String, want: String, id: String): () =
    if got = want then () else println("DIFF " || id || " got " || got || " want " || want) end
run(): () = do
%s
    println("done %d")
end
end
'''%('\n'.join('    r%d()'%i for i in range(len(half))),tid)
open(comp+'.fss','w').write(out)
