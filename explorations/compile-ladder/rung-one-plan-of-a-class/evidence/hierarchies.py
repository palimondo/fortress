#!/usr/bin/env python3
# plan-46/hierarchies/gen.py with three more kinds, by the skeptic of rung M:
#   cond    the extends entries have conditions that hold; cond2: conditions that a type needs to be checked at all
#   hid     with split: the traits stand in a component whose api declares none of the methods, and the objects, which declare none, in another
# SEED OUTDIR NAME KIND... as there.  Link NAME.fss and run it: each line 'N want X got Y' has to have X = Y, and the last is END.
# gen.py SEED OUTDIR NAME KIND... : one random hierarchy of overloaded methods, its calls and their expected answers
import random,sys,itertools
seed=int(sys.argv[1]); out=sys.argv[2]; NAME=sys.argv[3]; opts=set(sys.argv[4:])
R=random.Random(seed)
# as written: chain, index 0 widest
CH=['Any','Object','Fruit','T','S']
IDX={c:i for i,c in enumerate(CH)}
FUNC='func' in opts; TWO='two' in opts; SPLIT='split' in opts or 'split3' in opts; S3='split3' in opts; MEET='meet' in opts; GEN='gen' in opts; COND='cond' in opts; COND2='cond2' in opts; HID='hid' in opts; NAT='nat' in opts; ABS='abs' in opts; WS=opts&{'alias'}
if COND2: CH.remove('Fruit'); IDX.clear(); IDX.update({c:i for i,c in enumerate(CH)})
def sub(p,inst): return tuple(inst.get(a,a) for a in p)
def leq(a,b): return all(IDX[x]>=IDX[y] for x,y in zip(a,b))
class D:
    def __init__(s,owner,ps,res,body,over,gen): s.owner=owner;s.ps=ps;s.res=res;s.body=body;s.over=over;s.gen=gen
class Ty:
    def __init__(s,name,obj,sups): s.name=name;s.obj=obj;s.sups=sups;s.decls=[]
types={}
def above(t):
    r={t}
    for (u,i) in types[t].sups: r|=above(u)
    return r
def alld(t):  # (decl, params at t)
    r={}
    for d in types[t].decls: r[id(d)]=(d,d.ps)
    for (u,i) in types[t].sups:
        for k,(d,p) in alld(u).items():
            q=sub(p,i)
            if k in r and r[k][1]!=q: raise ValueError
            r[k]=(d,q)
    return r
def provided(t):
    al=list(alld(t).values()); r=[]
    for (d,p) in al:
        hidden=False
        for (o,q) in al:
            if o is d: continue
            if o.owner!=d.owner and d.owner in above(o.owner):
                if q==p and (o.gen or not d.gen or True): hidden=True
                if o.over and leq(p,q) and p!=q: hidden=True
        if not hidden: r.append((d,p))
    return r
def insts(t):
    r={t:{(('T','T'),('S','S'))}}
    for (u,i) in types[t].sups:
        for k,v in insts(u).items():
            for q in v: r.setdefault(k,set()).add(tuple((a,i.get(b,b)) for a,b in q))
    return r
def valid(t):
    if any(len(v)>1 for k,v in insts(t).items() if k!='Z'): return False
    try: pr=provided(t)
    except ValueError: return False
    g=[(d.res,d.ps[1:]) for d in types[t].decls if d.gen]
    if len(set(g))<len(g): return False
    if any(d.gen and d.ps[0] in ('T','S','Any') for d in types[t].decls): return False
    seen=set()
    for (d,p) in pr:
        if types[t].obj and not d.body: return False
    for (a,p),(b,q) in itertools.combinations(pr,2):
        if p==q: return False
        sa=b.owner in above(a.owner); sb=a.owner in above(b.owner)
        if sa and leq(p,q):
            if a.res=='Object' and b.res=='String': return False
            continue
        if sb and leq(q,p):
            if b.res=='Object' and a.res=='String': return False
            continue
        m=tuple(x if IDX[x]>=IDX[y] else y for x,y in zip(p,q))
        if not any(r==m and a.owner in above(c.owner) and b.owner in above(c.owner) for (c,r) in pr): return False
    # results against replaced ones
    al=list(alld(t).values())
    for (d,p) in al:
        for (o,q) in al:
            if o is not d and o.owner!=d.owner and d.owner in above(o.owner) and leq(p,q) and (p==q or o.over) and o.res=='Object' and d.res=='String': return False
    for d in types[t].decls:
        if d.over and not any(e.owner!=t and leq(p,d.ps) and p!=d.ps for (e,p) in al): return False
    return True
npar=2 if TWO else 1
def mkdecls(t,obj):
    n=R.choice([0,1,1,2,2,3]) if not TWO else R.choice([0,1,2,3,4])
    seen=set(); ds=[]
    for _ in range(n):
        ps=tuple(R.choice(CH[1:] if R.random()<.9 else CH) for _ in range(npar))
        if ps in seen: continue
        seen.add(ps)
        body=obj or HID or R.random()<.85
        over=body and R.random()<.12
        gen=GEN and R.random()<.4
        ds.append(D(t,ps,R.choice(['String','String','Object']),body,over,gen))
    R.shuffle(ds)
    return ds
names=['Z']; types['Z']=Ty('Z',False,[])
nt=R.choice([2,3,4]); no=3
INST=[{'T':'T','S':'S'}]*5+[{'T':'Fruit','S':'T'},{'T':'T','S':'T'},{'T':'Fruit','S':'S'}]
if COND2: INST=[{'T':'T','S':'S'}]*3+[{'T':'T','S':'T'}]
for i in range(nt+no):
    obj=i>=nt; nm=('Ob%d' if obj else 'Tr%d')%i
    for attempt in range(4000):
        cand=[n for n in names if not types[n].obj]
        k=1 if i==0 else R.choice([1,1,1,2,2,3])
        s=R.sample(cand,min(k,len(cand)))
        if obj and s==['Z']: continue
        types[nm]=Ty(nm,obj,[(u,R.choice(INST)) for u in s])
        types[nm].decls=[] if HID and obj else mkdecls(nm,obj)
        ok=valid(nm)
        if ok and i==0 and not types[nm].decls: ok=False
        if ok: names.append(nm); break
        del types[nm]
objs=[n for n in names if types[n].obj]
if not objs: print('none'); sys.exit(1)
P='[\\T extends %s, S extends T\\]'%('Object' if COND2 else 'Fruit')
def decl(d,k,api=False):
    ps=[]
    names_=['x','y']
    if d.gen: sp='[\\X extends %s\\]'%d.ps[0]; tys=['X']+list(d.ps[1:])
    else: sp=''; tys=list(d.ps)
    ps=['%s: %s'%(n,t) for n,t in zip(names_,tys)]
    if FUNC: ps=['self']+ps
    s=('override ' if d.over else '')+('abstract ' if not d.body and api else '')+'m'+sp+'('+', '.join(ps)+'): '+d.res
    if d.body and not api: s+=' = "%s"'%d.id
    return '    '+s
for n in names:
    for k,d in enumerate(types[n].decls): d.id='%s.%d'%(n,k)
CONDS={}
def condof(t,k):
    if (t,k) not in CONDS: CONDS[(t,k)]=R.choice([0,1,1,2] if not COND2 else [0,1,1])
    return CONDS[(t,k)]
def ext(t):
    l=[]
    for k,(u,i) in enumerate(types[t].sups):
        c=''
        if u!='Z' and (COND or COND2) and condof(t,k): c=' where { %s extends %s }'%(('T','Fruit') if COND2 or condof(t,k)==1 else ('S','T'))
        l.append('Z' if u=='Z' else '%s[\\%s, %s\\]%s'%(u,i['T'],i['S'],c))
    return '' if not l else ' extends '+(l[0] if len(l)==1 else '{'+', '.join(l)+'}')
def tdecl(t,api=False):
    if t=='Z': return ['trait Z end']
    ty=types[t]
    h=('object %s%s()%s' if ty.obj else 'trait %s%s%s')%(t,P,ext(t))
    if api and HID: return [h,'end']
    return [h]+[decl(d,k,api) for k,d in enumerate(ty.decls)]+['end']
base=['trait Fruit extends Object end','trait Citrus extends Fruit end']
bobj=['object Orange extends Citrus end','object Lemon extends Citrus end','object Apple extends Fruit end']
GT={'Any':0,'Object':1,'Fruit':2,'Citrus':3,'Orange':4}
VAL={'"s"':1,'Apple':2,'Lemon':3,'Orange':4}   # a value belongs to each type of its index and those above
instl=[('Citrus','Orange')]
if MEET: instl=[('Citrus','Orange'),('Fruit','Orange'),('Citrus','Citrus'),('Fruit','Fruit')]
main=[];ncall=0;want={}
def at(ty,i,j): return {'T':i,'S':j}.get(ty,ty)
def comp(u,i): return dict((k,i.get(v,v)) for k,v in u.items())
def supers(t,inst):
    r={(t,(inst['T'],inst['S']))}
    for (u,i) in types[t].sups:
        r|=supers(u,comp(i,inst)) if u!='Z' else set()
    return r
fns=[]; LIBF=[]
for o in objs:
    pr=provided(o)
    for (ti,si) in instl:
        inst={'T':ti,'S':si}
        for (st,(a,b)) in sorted(supers(o,inst)):
            if st!=o and R.random()<.2: continue
            if HID and st==o: continue
            lines=['    r: %s[\\%s, %s\\] = %s[\\%s, %s\\]()'%(st,a,b,o,ti,si)]
            sp=provided(st)
            combos=list(itertools.product(itertools.product(['Object','Fruit','Citrus'],VAL),repeat=npar))
            if len(combos)>12: combos=R.sample(combos,14)
            for c in combos:
                if any(VAL[v]<GT[t] for t,v in c): continue
                # some declaration of the static type takes the static types
                ok=[p for (d,p) in sp if all(GT[at(x,a,b)]<=GT[t] for x,(t,v) in zip(p,c))]
                if not ok: continue
                app=[(d,p) for (d,p) in pr if all(GT[at(x,ti,si)]<=VAL[v] for x,(t,v) in zip(p,c))]
                best=[(d,p) for (d,p) in app if all(leq(p,q) for (e,q) in app)]
                if len(best)!=1: print('no best',file=sys.stderr); continue
                ncall+=1; want[ncall]=best[0][0].id
                args=['%s%s'%({'Object':'o','Fruit':'f','Citrus':'c'}[t],{'"s"':'s','Apple':'A','Lemon':'L','Orange':'O'}[v]) for t,v in c]
                call='m(r, %s)'%', '.join(args) if FUNC else 'r.m(%s)'%', '.join(args)
                if HID:
                    ps=', '.join('x%d: %s'%(q,t) for q,(t,v) in enumerate(c)); xs=', '.join('x%d'%q for q in range(len(c)))
                    LIBF.append(('c%d(r: %s[\\%s, %s\\], %s): Object'%(ncall,st,a,b,ps),'m(r, %s)'%xs if FUNC else 'r.m(%s)'%xs)); call='c%d(r, %s)'%(ncall,', '.join(args))
                lines.append('    say(%d, "%s", %s)'%(ncall,want[ncall],call))
            if len(lines)>1:
                fn='part%d'%len(fns); fns.append(fn)
                main+=['%s(): () = do'%fn]+lines+['end']
if not fns: print('no calls'); sys.exit(1)
vals=['os: Object = "s"','oA: Object = Apple','oL: Object = Lemon','oO: Object = Orange','fA: Fruit = Apple','fL: Fruit = Lemon','fO: Fruit = Orange','cL: Citrus = Lemon','cO: Citrus = Orange']
say=['say(n: ZZ32, want: String, got: Object): () = do','    print(n)','    print(" want " || want || " got ")','    println(got)','end']
trs=[n for n in names if not types[n].obj]
if SPLIT:
    L=NAME+'Lib'
    cut=len(trs) if HID else R.randint(1,len(trs))
    if HID: base=base+bobj; bobj=[]
    lt=trs[:cut]
    if FUNC: pass
    with open('%s/%s.fsi'%(out,L),'w') as f:
        f.write('\n'.join(['api '+L]+base+[x for t in lt for x in tdecl(t,True)]+[h for h,_ in LIBF]+['end','']))
    with open('%s/%s.fss'%(out,L),'w') as f:
        f.write('\n'.join(['component '+L,'export '+L]+base+[x for t in lt for x in tdecl(t)]+[h+' = '+c for h,c in LIBF]+['end','']))
    body=['import %s.{...}'%L,'export Executable']+bobj+[x for t in trs[cut:] for x in tdecl(t)]
    if S3 and len(trs)-cut>=1:
        L2=NAME+'Mib'; c2=R.randint(cut+1,len(trs)); mt=trs[cut:c2]
        open('%s/%s.fsi'%(out,L2),'w').write('\n'.join(['api '+L2,'import %s.{...}'%L]+[x for t in mt for x in tdecl(t,True)]+['end','']))
        open('%s/%s.fss'%(out,L2),'w').write('\n'.join(['component '+L2,'import %s.{...}'%L,'export '+L2]+[x for t in mt for x in tdecl(t)]+['end','']))
        body=['import %s.{...}'%L,'import %s.{...}'%L2,'export Executable']+bobj+[x for t in trs[c2:] for x in tdecl(t)]
else: body=['export Executable']+base+bobj+[x for t in trs for x in tdecl(t)]
body+=[x for o in objs for x in tdecl(o)]+vals+say+main+['run(): () = do']+['    %s()'%f for f in fns]+['    println("END")','end','end','']
open('%s/%s.fss'%(out,NAME),'w').write('\n'.join(['component '+NAME]+body))
print(NAME,ncall)
