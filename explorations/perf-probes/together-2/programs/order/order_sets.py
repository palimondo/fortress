# order_sets.py SEED NAMES DIR [FORMS [MOST [GENERIC]]] : writes the program DIR/O<SEED>.fss and, beside it, O<SEED>.want with the answers
# that the specification gives (basic/overloading.tex, "Applicability for Functionals with Varargs and Keyword Parameters" and
# "Overloading Resolution"), worked out here from its definitions and not from walk.
# order_sets.py check DIR/O<SEED>.want OUTPUT : holds what a run printed against them.
# Each of the NAMES names has two to MOST declarations; FORMS are letters of f (functions), m (dotted methods of two traits and an object
# one below the other), g (functional methods, self first or second).  GENERIC is the share of declarations with a static parameter.
# With SPLIT=1 in the environment a component P<SEED>, which the program imports, has the types, the two traits and a share of the functions.
# SKIP is a list of numbers of names to leave out.
# A set is kept where each call of up to three values has one most specific declaration, or several at equal parameter types.
import os,random,sys,itertools,zlib

# --- types: a string, or a tuple of types for a tuple type; 'T' is a static parameter, ('Box',t) a generic object's type
ABOVE={'ZZ32':['Object'],'String':['Object'],'Boolean':['Object'],'Red':['Color','Object'],'Blue':['Color','Object'],'Color':['Object'],
       'Plain':['Object'],'H0':['Object'],'H1':['H0','Object'],'O':['H1','H0','Object'],'Object':[]}
class Box(tuple): pass
def sub(a,b):
    if b=='Any' or a==b and type(a)==type(b): return True
    if isinstance(a,Box) or isinstance(b,Box): return isinstance(a,Box) and b=='Object'
    if isinstance(a,tuple) or isinstance(b,tuple):
        return isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b) and all(map(sub,a,b))
    return b in ABOVE.get(a,[])
def show(t):
    if isinstance(t,Box): return 'Box[\\%s\\]'%show(t[0])
    return '(%s)'%', '.join(map(show,t)) if isinstance(t,tuple) else 'Ob' if t=='O' else t
def has(t,x='T'): return t==x or isinstance(t,tuple) and any(has(e,x) for e in t)
def put(t,a):
    if t=='T': return a
    return type(t)([put(e,a) for e in t]) if isinstance(t,tuple) else t
CAND=['Any','Object','ZZ32','String','Boolean','Color','Red','Blue','Plain',('Any','Any'),('ZZ32','ZZ32'),('ZZ32','String')]

class Decl:
    # plain: types; var: type or None; bound: of T, None where there is none
    def __init__(s,plain,var,bound=None,owner=None):
        s.plain,s.var,s.owner=list(plain),var,owner
        s.bound=bound if any(map(has,s.plain)) or var and has(var) else None
        s.memo={}
    def key(s): return (tuple(s.plain),s.var,s.bound,s.owner)
    def ways(s,n):
        # the expansions that can take n values: (type of the one parameter, number of values of the varargs parameter)
        out=[]
        if len(s.plain)==n or s.var is not None and n>=len(s.plain):
            ts=tuple(s.plain)+(s.var,)*(n-len(s.plain)); out.append((ts[0] if n==1 else ts,n-len(s.plain)))
        if n!=1:
            if len(s.plain)==1: out.append((s.plain[0],0))
            elif not s.plain and s.var is not None: out.append((s.var,1))
        return out
    def inst(s,t):
        if s.bound is None or not has(t): return [t]
        return [put(t,c) for c in CAND+[s.bound]*(s.bound not in CAND) if sub(c,s.bound)]
    def readings(s,n):
        if n not in s.memo: s.memo[n]=[(s,s.inst(t),k) for t,k in s.ways(n)]
        return s.memo[n]
def takes(r,c): return any(sub(c,t) for t in r[1])
def owned(a,b): return a.owner is None or sub(a.owner,b.owner)
def below(r,q): return owned(r[0],q[0]) and all(any(sub(t,u) for u in q[1]) for t in r[1])
def chosen(ds,c,recv=None):
    # the most specific of the readings that take an argument of the type c: none, or those at equal types
    n=len(c) if isinstance(c,tuple) and not isinstance(c,Box) else 1
    rs=[r for d in ds if recv is None or sub(recv,d.owner) for r in d.readings(n) if takes(r,c)]
    if not rs: return None
    best=[r for r in rs if all(below(r,q) for q in rs)]
    return best or False

ATOMS=['ZZ32','String','Boolean','Red','Blue','Plain',Box(['ZZ32']),Box(['String'])]
FEW=['ZZ32','String','Boolean','Red','Blue']
def arguments():
    pairs=list(itertools.product(FEW,repeat=2)); ones=ATOMS+['O']
    yield (); yield from ones
    yield from itertools.product(ones+[('ZZ32','ZZ32'),('ZZ32','String'),('String','Red'),('Blue','String'),('Plain','Plain'),(('ZZ32','String'),'ZZ32')],repeat=2)
    for p in pairs: yield (p,'ZZ32'); yield ('ZZ32',p)
    yield from itertools.product(['ZZ32','String','Red','Blue','O',('ZZ32','String'),('Red','Red')],repeat=3)
ARGS=list(arguments())

def meet(t,u):
    # the types have a meet only where one lies below the other, place by place; a Box of T stands for each of its instances
    if sub(t,u): return t
    if sub(u,t): return u
    # an open trait and another type that no clause keeps apart may share a subtype: such a pair is left out
    if t in ('H0','H1') and isinstance(u,str) or u in ('H0','H1') and isinstance(t,str): return 'shared'
    if isinstance(t,Box) or isinstance(u,Box) or not (isinstance(t,tuple) and isinstance(u,tuple) and len(t)==len(u)): return None
    es=[meet(x,y) for x,y in zip(t,u)]
    return None if None in es else tuple(es)

def valid(ds,recvs):
    # the overloading rules at each number of values: two expansions that can take one argument are in an order, or a third takes what both take
    for recv in recvs:
        here=[d for d in ds if recv is None or sub(recv,d.owner)]
        for n in range(max([len(d.plain) for d in ds]+[len(t) for d in ds for t in d.plain+[d.var] if isinstance(t,tuple)])+2):
            rs=[r for d in here for r in d.readings(n)]
            for i,r in enumerate(rs):
                for q in rs[:i]:
                    if r[0] is q[0]: continue
                    x,y=below(r,q),below(q,r)
                    if x and y: return False
                    if x or y: continue
                    for t in r[1]:
                        for u in q[1]:
                            m=meet(t,u)
                            if m is not None and not any(w is not r and w is not q and takes(w,m) and below(w,r) and below(w,q) for w in rs): return False
    return True

def telling(ds,form):
    # whether the set says more than one of declarations that exclude each other: some calls have three readings of two declarations
    # to choose from, and, but for functional methods, one that takes the values as one tuple among them
    recv='O' if form=='m' else None; seen=set(); whole=False
    for c in ARGS:
        n=len(c) if isinstance(c,tuple) and not isinstance(c,Box) else 1
        rs=[r for d in ds for r in d.readings(n) if takes(r,c)]
        if len({id(r[0]) for r in rs})<2: continue
        b=chosen(ds,c,recv)
        if not b or len(b)>1: return False
        seen.add((id(b[0][0]),b[0][2]))
        whole|=any(r[0].var is not None and len(r[1][0] if isinstance(r[1][0],tuple) else 'x')!=0 and r[2]==(0 if r[0].plain else 1) and n!=1 for r in rs)
    return len(seen)>=len(ds)-(len(ds)>2) and (whole or form=='g')

def main():
    seed,names,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    forms=sys.argv[4] if len(sys.argv)>4 else 'fmg'; most=int(sys.argv[5]) if len(sys.argv)>5 else 4
    share=float(sys.argv[6]) if len(sys.argv)>6 else 0.2
    R=random.Random(seed)
    BASE=['Any','Any','Any','Object','ZZ32','String','Boolean','Color','Red']
    def ty(d=0):
        x=R.random()
        if x<0.3-0.15*d: return tuple(ty(d+1) for _ in range(R.choice([2,2,2,3]) if d==0 else 2))
        if x<0.34-0.15*d: return Box([R.choice(['ZZ32','String'])])
        return R.choice(BASE)
    def gen(d):
        # one parameter type, or the element type of a box, becomes T; the whole type's bound stands for what it was
        ps=d.plain+([d.var] if d.var is not None else [])
        i=R.randrange(len(ps)) if ps else None
        if i is None: return d
        t=ps[i]
        if isinstance(t,Box): ps[i]=Box(['T']); b='Any'
        elif isinstance(t,tuple):
            j=R.randrange(len(t))
            if isinstance(t[j],tuple): return d
            b=t[j]; ps[i]=t[:j]+('T',)+t[j+1:]
        else: b=t; ps[i]='T'
        if b in ('ZZ32','String','Boolean','Red'): return d
        for j in range(len(ps)):
            if R.random()<0.3 and ps[j]==b: ps[j]='T'
        return Decl(ps[:-1],ps[-1],b) if d.var is not None else Decl(ps,None,b)
    def decl(ds):
        if ds and R.random()<0.55:
            b=R.choice(ds); ps,v=[t for t in b.plain],b.var
            if b.bound: ps,v=[put(t,b.bound) for t in ps],v is not None and put(v,b.bound) or None
            x=R.random()
            if x<0.35 and ps: i=R.randrange(len(ps)); ps[i]=ty()
            elif x<0.55 and v is not None: n=R.choice([0,1,2]); ps=ps+[v]*n; v=None
            elif x<0.7 and v is not None: v=ty()
            elif x<0.85 and len(ps)==1 and isinstance(ps[0],tuple) and not isinstance(ps[0],Box) and v is None: ps=list(ps[0])
            elif len(ps)>1: v=ps.pop()
            else: v=ty() if v is None else None
            d=Decl(ps,v)
        else: d=Decl([ty() for _ in range(R.choice([0,1,1,1,2,2,3]))],R.choice([None,ty(),ty()]))
        return gen(d) if R.random()<share else d
    vals={'n':('ZZ32','ZZ32'),'s':('String','String'),'t':('Boolean','Boolean'),'Red':('Red','Red'),'co':('Color','Red'),'cb':('Color','Blue'),
          'on':('Object','ZZ32'),'os':('Object','String'),'op':('Object','Plain'),'an':('Any','ZZ32'),'as':('Any','String'),'ar':('Any','Red'),
          'bz':(Box(['ZZ32']),Box(['ZZ32'])),'bs':('Any',Box(['String'])),
          'p1':(('ZZ32','String'),)*2,'p2':(('Any','Any'),('ZZ32','ZZ32')),'p3':(('Any','Object'),('String','Red')),'p4':(('Red','Color'),('Red','Blue')),
          'q0':('Any',()),'q1':('Any',('ZZ32','String')),'q2':('Any',('ZZ32','ZZ32')),'q3':('Any',('String','Red')),'q4':('Any',('Red','Blue')),
          'q5':('Any',(('ZZ32','String'),'ZZ32')),'q6':('Any',('ZZ32','ZZ32','String')),'q7':('Any',('ZZ32',('Red','Red'))),'q8':('Any',('Boolean','Plain')),
          'q9':('Any',(('ZZ32','ZZ32'),('ZZ32','ZZ32')))}
    ones=[k for k in vals if k[0] not in 'pq']; anys=[k for k in vals if vals[k][0]=='Any']
    split=bool(os.environ.get('SPLIT')); afar=[]
    skipped=set(map(int,os.environ.get('SKIP','').split()))
    fns,meths,want,calls,helpers=[],{'H0':[],'H1':[],'O':[]},[],[],[]
    num=0
    for num in range(names):
        form=forms[num%len(forms)]
        for _ in range(100000):
            k=R.choice(range(2,most+1)); at=R.choice([0,0,1]) if form=='g' else -1
            ds=[]
            while len(ds)<k:
                d=decl(ds)
                if form=='m': d.owner=R.choice(['H0','H0','H1','O'])
                if form=='g':
                    if at>len(d.plain): continue
                    d=Decl(d.plain[:at]+[R.choice(['H0','H0','H1','O'])]+d.plain[at:],d.var,d.bound)
                ds.append(d)
            if not any(d.var is not None for d in ds): continue
            if split and form!='f' and any('Ob' in show(t)+str(d.bound and show(d.bound)) for d in ds if (d.owner if form=='m' else d.plain[at])!='O' for i,t in enumerate(d.plain+[d.var]) if t): continue
            if R.random()<0.9 and not telling(ds,form): continue
            if valid(ds,['O','H1','H0'] if form=='m' else [None]): break
        else: continue
        name='%s%d'%(form,num)
        had=[(l,len(l)) for l in [fns,afar,want,calls,helpers]+list(meths.values())]
        for i,d in enumerate(ds):
            ps=[]; self=False
            for j,t in enumerate(d.plain):
                if form=='g' and j==at: ps.append('self')
                else: ps.append('x%d: %s'%(j,show(t)))
            if d.var is not None: ps.append('ys: %s...'%show(d.var))
            sp='' if d.bound is None else '[\\T\\]' if d.bound=='Any' else '[\\T extends %s\\]'%show(d.bound)
            text='%s%s(%s): String = "%d "'%(name,sp,', '.join(ps),i)+(' || |ys|' if d.var is not None else ' || 0')
            if form=='f': (afar if split and zlib.crc32(('%d %s %d'%(seed,name,i)).encode())%2 and 'Ob' not in text else fns).append(text)
            else: meths[d.owner if form=='m' else d.plain[at]].append(text)
        made={}
        def call(args,how,recv):
            # recv is the static type of self, whose value is the object Ob
            sts=[recv if a=='O' else vals[a][0] for a in args]; vs=['O' if a=='O' else vals[a][1] for a in args]
            if how: sts=['Any']*len(sts)
            st=tuple(sts) if len(sts)!=1 else sts[0]; v=tuple(vs) if len(vs)!=1 else vs[0]
            if not chosen(ds,st,recv if form=='m' else None): return
            best=chosen(ds,v,'O' if form=='m' else None)
            labels='|'.join(sorted({'%d %d'%(ds.index(r[0]),r[2]) for r in best}))
            if made.get((labels,how,recv),0)>=2 or made.get(labels,0)>=7: return
            held={'O':'Ob','H1':'h1','H0':'h0',None:''}[recv]
            f=(held+'.' if form=='m' else '')+name
            a=', '.join(held if x=='O' else x for x in args)
            if how:
                h='%s%dx%d%s'%({'A':'any','W':'within'}[how],num,len(args),held); sp=['T','U'][:len(args)]
                helpers.append('%s%s(%s%s): String = %s(%s)'%(h,'[\\%s\\]'%', '.join(sp) if how=='W' else '','' if form!='m' else 'self%s: %s, '%(held,recv.replace('O','Ob')),
                    ', '.join('v%d: %s'%(i,t) for i,t in enumerate(sp if how=='W' else ['Any']*len(args))),('self' if form=='m' else '')+f,', '.join('v%d'%i for i in range(len(args)))))
                e='%s(%s%s)'%(h,held+', ' if form=='m' else '',a)
            else: e='%s(%s)'%(f,a)
            if e in calls: return
            made[labels]=made.get(labels,0)+1; made[labels,how,recv]=made.get((labels,how,recv),0)+1
            calls.append(e); want.append((e,labels,'; '.join('%d: %s(%s)%s'%(i,d.owner+'.' if d.owner else '',', '.join([show(t) for t in d.plain]+([show(d.var)+'...'] if d.var is not None else [])),' T: '+str(d.bound) if d.bound else '') for i,d in enumerate(ds))))
        for _ in range(250):
            m=R.choice([0,1,1,1,2,2,2,3] if not os.environ.get("NOVOID") else [1,1,1,2,2,2,3]); args=[R.choice(ones if R.random()<0.75 else list(vals)) for _ in range(m)]
            if m==1 and R.random()<0.7: args=[R.choice([k for k in vals if k[0] in 'pq'])]
            recv=None if form=='f' else R.choice(['O','H1','H0'])
            how=R.choice(['','','A','W'])
            if form=='g':
                if len(args)<at: continue
                args.insert(at,'O'); how=''
            if how=='W' and any(vals[a][1]==() for a in args): how='A'
            if how and not 0<len(args)<3: how=''
            call(args,how,recv)
        if num in skipped:
            for l,n in had: del l[n:]
    types='trait Color comprises { Red, Blue } end\nobject Red extends Color end\nobject Blue extends Color end\nobject Plain end\nobject Box[\\E\\](e: E) end\n'
    def traits(h0,h1): return 'trait H0\n  '+'\n  '.join(h0)+'\nend\ntrait H1 extends H0\n  '+'\n  '.join(h1)+'\nend\n'
    head=lambda text: text.split(' = "')[0]
    if split:
        with open('%s/P%d.fss'%(out,seed),'w') as f: f.write('component P%d\nexport P%d\n'%(seed,seed)+types+traits(meths['H0'],meths['H1'])+'\n'.join(afar)+'\nend\n')
        with open('%s/P%d.fsi'%(out,seed),'w') as f: f.write('api P%d\n'%seed+types+traits(map(head,meths['H0']),map(head,meths['H1']))+'\n'.join(map(head,afar))+'\nend\n')
    s='component O%d\n'%seed+('import P%d.{...}\n'%seed if split else '')+'export Executable\n'+('' if split else types+traits(meths['H0'],meths['H1']))
    s+='object Ob extends H1\n  '+'\n  '.join(meths['O'])+'\nend\n'
    s+='\n'.join(fns+sorted(set(helpers)))+'\nrun(): () = do\n  h0: H0 = Ob\n  h1: H1 = Ob\n  s: String = "s"\n  t: Boolean = true\n  n: ZZ32 = 3\n'
    expr={'ZZ32':'n','String':'s','Boolean':'t','Red':'Red','Blue':'Blue','Plain':'Plain',Box(['ZZ32']):'Box[\\ZZ32\\](n)',Box(['String']):'Box[\\String\\](s)'}
    def value(v): return expr[v] if v in expr and (not isinstance(v,tuple) or isinstance(v,Box)) else '(%s)'%', '.join(map(value,v))
    for k,(st,v) in vals.items():
        if k not in ('n','s','t','Red'): s+='  %s: %s = %s\n'%(k,show(st),value(v))
    for i,e in enumerate(calls): s+='  println("%d " (%s))\n'%(i,e)
    s+='  println("END")\nend\nend\n'
    s=s.replace(': as ',': as_ ').replace('  as: ','  as_: ')
    import re
    s=re.sub(r'\bas\b','as_',s)
    open('%s/O%d.fss'%(out,seed),'w').write(s)
    with open('%s/O%d.want'%(out,seed),'w') as f:
        for i,(e,l,d) in enumerate(want): f.write('%d\t%s\t%s\t%s\n'%(i,l,e,d))

def check(wanted,printed):
    got={}; end=False
    for l in open(printed):
        w=l.split()
        if len(w)==3 and all(x.isdigit() for x in w): got[int(w[0])]=w[1]+' '+w[2]
        if l.startswith('END'): end=True
    bad=0; n=0
    for l in open(wanted):
        i,labels,e,d=l.rstrip('\n').split('\t'); n+=1
        g=got.get(int(i))
        if g is None:
            if end or not bad: print('  no answer: %s  want %s  {%s}'%(e,labels,d))
            bad+=1
        elif g not in labels.split('|'): print('  %s  gives %s, want %s  {%s}'%(e,g,labels,d)); bad+=1
    print('%s: %d calls, %d not as wanted%s'%(wanted.split('/')[-1],n,bad,'' if end else ', the run did not end'))
if sys.argv[1]=='check': check(sys.argv[2],sys.argv[3])
else: main()
