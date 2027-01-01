# random_sets.py SEED N DIR : writes N programs into DIR, G<SEED>x<k>.fss, to compare the compiled path (FORTRESS_LIBRARY=one) with walk.
# Each has twelve names, four as functions, four as dotted and four as functional methods.  A name has two or three declarations, at least
# one with a varargs parameter and each two in an order at every number of values that both take, and is called at numbers, strings and
# pairs held at Any.
import random,sys
seed,n,out_dir=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; R=random.Random(seed)
T=['Any','ZZ32','String','(Any, String)','(ZZ32, String)','(Any, Any)','(ZZ32, ZZ32)','Object']
def sub(a,b):
    if a==b or b=='Any': return True
    if a[0]=='(' and b[0]=='(':
        x,y=a[1:-1].split(', '),b[1:-1].split(', '); return len(x)==len(y) and all(sub(p,q) for p,q in zip(x,y))
    return b=='Object' and a in('ZZ32','String')
def parts(t): return t[1:-1].split(', ') if t[0]=='(' else None
def exp(d,k,selfd):  # the type of each of k values; None where it takes no k
    ps,v=d
    if v is None:
        if len(ps)==1 and parts(ps[0]) and not selfd and k==2: return parts(ps[0])
        if len(ps)==1 and parts(ps[0]) and not selfd: return None
        return ps if len(ps)==k else None
    return ps+[v]*(k-len(ps)) if k>=len(ps) else None
def below(a,b,selfd):  # a strictly more specific than b wherever both apply, and never other than that
    some=False
    for k in range(0,5):
        x,y=exp(a,k,selfd),exp(b,k,selfd)
        if x is None or y is None: continue
        some=True
        if not all(sub(p,q) for p,q in zip(x,y)) or x==y: return False
    return some
def decl():
    ps=[R.choice(T) for _ in range(R.choice([0,1,1,1,2,2]))]
    v=R.choice([None,None,'Any','ZZ32','Object','String'])
    return (ps,v)
def text(d,pre,selfd):
    ps=(['self'] if selfd else [])+['x%d: %s'%(i,t) for i,t in enumerate(d[0])]
    if d[1]: ps.append('xs: %s...'%d[1])
    lab='; '.join(d[0]+([d[1]+'...'] if d[1] else []))
    return '%s(%s): String = "%s"'%(pre,', '.join(ps),lab+' ')+(' || |xs|' if d[1] else '')
vals=['a','b','c','d','e']
for k in range(n):
    out=[];calls=[]
    for form in 'fmg':
        for i in range(4):
            selfd=form=='g'
            for _ in range(5000):
                ds=[decl() for _ in range(R.choice([2,2,3]))]
                if not any(d[1] for d in ds): continue
                ok=all(below(ds[i1],ds[j],selfd) or below(ds[j],ds[i1],selfd) for i1 in range(len(ds)) for j in range(i1))
                if ok: break
            name='%s%d'%(form,i)
            out.append((form,[text(d,name,selfd) for d in ds]))
            for _ in range(7):
                m=R.choice([0,1,1,2,2,3]); args=[R.choice(vals) for _ in range(m)]
                # called only where some declaration takes m values of the type Any
                def takes(d):
                    e=exp(d,m,selfd); return e is not None and all(t=='Any' for t in e) 
                one=m==1 and any(d[0]==['Any'] or d==([], 'Any') for d in ds)
                if any(takes(d) for d in ds) or one:
                    a=', '.join(args)
                    calls.append({'f':'%s(%s)'%(name,a),'m':'O.%s(%s)'%(name,a),'g':'%s(%s)'%(name,', '.join(['O']+args))}[form])
    calls=sorted(set(calls))
    s='component G%dx%d\nexport Executable\n'%(seed,k)+''.join('\n'.join(t)+'\n' for f,t in out if f=='f')
    s+='trait P\n'+''.join('  '+'\n  '.join(t)+'\n' for f,t in out if f!='f')+'end\nobject O extends P end\nrun(): () = do\n  a: Any = 3\n  b: Any = "b"\n  c: Any = (3, "b")\n  d: Any = (3, 4)\n  e: Any = ("b", "b")\n'
    s+=''.join('  println("%s = " %s)\n'%(c.replace('"',''),c) for c in calls)+'end\nend\n'
    open('%s/G%dx%d.fss'%(out_dir,seed,k),'w').write(s)
