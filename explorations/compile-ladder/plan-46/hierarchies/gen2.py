#!/usr/bin/env python3
# gen2.py SEED OUTDIR NAME KIND... : hierarchies whose overloaded methods are generic or plain, over fruits and boxes
import random,sys,itertools
seed=int(sys.argv[1]); out=sys.argv[2]; NAME=sys.argv[3]; opts=set(sys.argv[4:])
R=random.Random(seed*7+13); FUNC='func' in opts; NG='nogen' in opts; SPLIT='split' in opts
# domains: sets of values
VALS={'"s"':'str','Apple':'apple','Lemon':'lemon','Box[\\Fruit\\](Apple)':'bf','Box[\\Citrus\\](Lemon)':'bc','Box[\\ZZ32\\](1)':'bz'}
SETS={'Object':{'str','apple','lemon','bf','bc','bz'},'Fruit':{'apple','lemon'},'Citrus':{'lemon'},'BO':{'bf','bc','bz'},'BF':{'bf','bc'},'BC':{'bc'}}
# forms: (text of static params, type text, domain)
FORMS=[('','Object','Object'),('','Fruit','Fruit'),('','Citrus','Citrus'),('','Box[\\Citrus\\]','BC'),
       ('[\\X extends Object\\]','X','Object'),('[\\X extends Fruit\\]','X','Fruit'),('[\\X extends Citrus\\]','X','Citrus'),
       ('[\\X extends Object\\]','Box[\\X\\]','BO'),('[\\X extends Fruit\\]','Box[\\X\\]','BF')]
if NG: FORMS=FORMS[:4]
def le(a,b): return SETS[a]<=SETS[b]
class D: pass
types={}
def above(t):
    r={t}
    for u in types[t].sups: r|=above(u)
    return r
def alld(t): return [d for u in sorted(above(t),key=order.index) for d in types[u].decls]
def provided(t):
    al=alld(t); r=[]
    for d in al:
        h=False
        for o in al:
            if o.owner!=d.owner and d.owner in above(o.owner):
                if o.dom==d.dom or (o.over and le(d.dom,o.dom)): h=True
        if not h: r.append(d)
    return r
def valid(t):
    pr=provided(t)
    if types[t].obj and any(not d.body for d in pr): return False
    ds=types[t].decls
    for a,b in itertools.combinations(ds,2):
        if a.dom==b.dom: return False
        # one result and one parameter form up to the bound: one template name
        if a.form[0] and b.form[0] and a.form[1]==b.form[1] and a.res==b.res: return False
    for a,b in itertools.combinations(pr,2):
        if not (SETS[a.dom]&SETS[b.dom]): continue
        if a.dom==b.dom: return False
        ab=b.owner in above(a.owner) and le(a.dom,b.dom); ba=a.owner in above(b.owner) and le(b.dom,a.dom)
        if ab and not(a.res=='Object' and b.res=='String'): continue
        if ba and not(b.res=='Object' and a.res=='String'): continue
        if ab or ba: return False
        m=SETS[a.dom]&SETS[b.dom]
        if not any(SETS[c.dom]==m and a.owner in above(c.owner) and b.owner in above(c.owner) for c in pr): return False
    al=alld(t)
    for d in al:
        for o in al:
            if o.owner!=d.owner and d.owner in above(o.owner) and (o.dom==d.dom or (o.over and le(d.dom,o.dom))) and o.res=='Object' and d.res=='String': return False
    for d in ds:
        if d.over and not any(e.owner!=t and le(e.dom,d.dom) and e.dom!=d.dom for e in al): return False
    return True
order=['Z']; Z=D(); Z.obj=False; Z.sups=[]; Z.decls=[]; types['Z']=Z
nt=R.choice([2,3,4])
for i in range(nt+3):
    obj=i>=nt; nm=('Ob%d' if obj else 'Tr%d')%i
    for _ in range(3000):
        cand=[n for n in order if not types[n].obj]
        s=R.sample(cand,min(1 if i==0 else R.choice([1,1,1,2,2]),len(cand)))
        if obj and s==['Z']: continue
        t=D(); t.obj=obj; t.sups=s; t.decls=[]
        for k in range(R.choice([0,1,1,2,2,3])):
            d=D(); d.owner=nm; d.form=R.choice(FORMS); d.dom=d.form[2]; d.body=obj or R.random()<.9
            d.over=d.body and R.random()<.12; d.res=R.choice(['String','String','Object']); d.id='%s.%d'%(nm,k); t.decls.append(d)
        types[nm]=t; order.append(nm)
        if valid(nm) and not (i==0 and not t.decls): break
        del types[nm]; order.pop()
objs=[n for n in order if types[n].obj]
if not objs: sys.exit(1)
def decl(d,api=False):
    s=('override ' if d.over else '')+('abstract ' if api and not d.body else '')+'m'+d.form[0]+('(self, x: ' if FUNC else '(x: ')+d.form[1]+'): '+d.res
    return '    '+s+(' = "%s"'%d.id if d.body and not api else '')
def tdecl(n,api=False):
    t=types[n]
    if n=='Z': return ['trait Z end']
    e='' if not t.sups else ' extends '+(t.sups[0] if len(t.sups)==1 else '{ '+', '.join(t.sups)+' }')
    return [('object ' if t.obj else 'trait ')+n+e]+[decl(d,api) for d in t.decls]+['end']
base=['trait Fruit extends Object end','trait Citrus extends Fruit end']
box=['object Box[\\E extends Object\\](v: E) end']
bobj=['object Lemon extends Citrus end','object Apple extends Fruit end']
ST={'Object':'Object','Fruit':'Fruit','Citrus':'Citrus'}
n=0; main=[]; fns=[]
for o in objs:
    pr=provided(o)
    for st in sorted(above(o)-{'Z'}):
        sp=provided(st); L=['    r: %s = %s'%(st,o)]
        for v,c in VALS.items():
            for sty in ('Object','Fruit','Citrus'):
                if c not in SETS[sty]: continue
                if not any(SETS[sty]<=SETS[d.dom] for d in sp): continue
                app=[d for d in pr if c in SETS[d.dom]]
                best=[d for d in app if all(le(d.dom,e.dom) for e in app)]
                if len(best)!=1: continue
                n+=1; var={'Object':'o','Fruit':'f','Citrus':'c'}[sty]+c
                L.append('    say(%d, "%s", %s)'%(n,best[0].id,('m(r, %s)' if FUNC else 'r.m(%s)')%var))
        if len(L)>1:
            f='part%d'%len(fns); fns.append(f); main+=['%s(): () = do'%f]+L+['end']
if not fns: sys.exit(1)
vs=['%s%s: %s = %s'%(p,c,t,v) for v,c in VALS.items() for p,t in (('o','Object'),('f','Fruit'),('c','Citrus')) if c in SETS[t]]
say=['say(n: ZZ32, want: String, got: Object): () = do','    print(n)','    print(" want " || want || " got ")','    println(got)','end']
trs=[t for t in order if not types[t].obj]
if SPLIT:
    L=NAME+'Lib'; cut=R.randint(2,len(trs)); lt=trs[:cut]
    open('%s/%s.fsi'%(out,L),'w').write('\n'.join(['api '+L]+base+['object Box[\\E extends Object\\](v: E) end']+[x for t in lt for x in tdecl(t,True)]+['end','']))
    open('%s/%s.fss'%(out,L),'w').write('\n'.join(['component '+L,'export '+L]+base+box+[x for t in lt for x in tdecl(t)]+['end','']))
    body=['import %s.{...}'%L,'export Executable']+bobj+[x for t in trs[cut:] for x in tdecl(t)]
else: body=['export Executable']+base+box+bobj+[x for t in trs for x in tdecl(t)]
body+=[x for o in objs for x in tdecl(o)]+vs+say+main+['run(): () = do']+['    %s()'%f for f in fns]+['    println("END")','end','end','']
open('%s/%s.fss'%(out,NAME),'w').write('\n'.join(['component '+NAME]+body))
print(NAME,n)
