#!/usr/bin/env python3
# rule_sets.py : does the checker refuse a set of declarations exactly where the specification leaves a call, or an order of two return
# types, undecided?  Written by the reader of the check, without the text of dispatch/trial/tuple_sets.py.
#   rule_sets.py write SEED N DIR [KINDS]   writes N sets into DIR/R<SEED>.fss, for `fortress typecheck`, and R<SEED>.sets
#   rule_sets.py judge DIR/R<SEED>.sets OUTPUT   prints each HOLE (accepted, and a call or a return type is undecided) and each LOST (refused, and none is)
# KINDS, letters: f functions; m dotted methods of H0 above H1 above an object; d the same of a diamond, H0 above A1 and B1 above an object;
#   g, h functional methods of H0, H1 and an object, self first or second; x functions beside functional methods of H0;
#   c, k as m and g where the three types have a static parameter X and some methods stand under `where { X extends Shape }`.
# In the environment: RET=1 gives the declarations return types; GEN=share makes a share of them generic, GENV=1 also at the varargs type;
#   SMALL=1 has few types and short declarations, so that most ways of two of them to meet come up; TIES=1 prints the sets counted as ties:
#   refused, though each call is decided, since a declaration of which two expansions tie meets another that only one of them lies below.
#   SPLIT=1 puts the types, the traits and a part of the functions into an imported component Q<SEED>; XT=1 lets the types of c and k hold X.
# The model.  A declaration stands for its expansions, one type of argument for each number of values (basic/overloading.tex, "Applicability
#   for Functionals with Varargs and Keyword Parameters").  n values are one argument, their tuple, which an expansion to one parameter takes
#   whole; beside self a tuple is one value.  A call is undecided if no declaration that applies has an expansion below all expansions of the
#   others that apply, receiver and parameters as one tuple ("Overloading Resolution").  It is enough to try, for each number of values, each
#   meet of types of expansions, at a value of exactly that type: the values of one argument lie in the meet of the types that take it.
#   An inherited declaration is out where one below it has the same parameters as written; that the own one stands for it otherwise changes no
#   answer.
import json,os,random,re,sys
UP={'Any':[],'X':['Any'],'Object':['Any'],'Shape':['Object','Any'],'Circle':['Shape','Object','Any'],'ZZ32':['Object','Any'],'String':['Object','Any'],
    'H0':['Object','Any'],'H1':['H0','Object','Any'],'A1':['H0','Object','Any'],'B1':['H0','Object','Any']}
OVER={'m':{'H0':['H0'],'H1':['H1','H0'],'O':['O','H1','H0']},'d':{'H0':['H0'],'A1':['A1','H0'],'B1':['B1','H0'],'O':['O','A1','B1','H0']}}
OVER['g']=OVER['h']=OVER['c']=OVER['k']=OVER['m']; OVER['f']=OVER['x']={'':['']}
def sub(a,b):
    if b=='Any' or a==b: return True
    if isinstance(a,tuple) or isinstance(b,tuple): return isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b) and all(map(sub,a,b))
    return b in UP[a]
def meet(a,b):
    if sub(a,b): return a
    if sub(b,a): return b
    if isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b):
        m=tuple(map(meet,a,b)); return None if None in m else m
# a declaration: p plain types, v varargs type or None, o owner, r result, g the places of T or []
def arg(ts): return ts[0] if len(ts)==1 else tuple(ts)
def expand(d,kind,n):
    # the types of the argument of n values that d takes; for g and h the values stand beside self, for x a method's first type is self's
    p,v=d['p'],d['v']; out=[]
    if len(p)==n or v is not None and n>=len(p): out.append(arg(p+[v]*(n-len(p))))
    if n!=1 and kind not in 'ghk':
        t=p[0] if len(p)==1 else v if not p else None
        if t is not None and (t=='Any' or isinstance(t,tuple) and len(t)==n): out.append(('Any',)*n if t=='Any' else t)
        if t=='Any': out[-1]='Any'
    return out
def wide(t): return len(t) if isinstance(t,tuple) else 1
def numbers(ds): return range(max([len(d['p'])+(d['v'] is not None) for d in ds]+[wide(t) for d in ds for t in d['p']+[d['v']] if t]+[0])+3)
def provided(ds,kind,c):
    here=[d for d in ds if d['o'] in OVER[kind][c]]
    return [e for e in here if not any(d['o']!=e['o'] and lower(d['o'],e['o'],kind) and d['p']==e['p'] and d['v']==e['v'] for d in here)]
def lower(a,b,kind): return b in OVER[kind][a]
def put(t,x): return x if t=='X' else tuple(put(e,x) for e in t) if isinstance(t,tuple) else t
def instances(ds,kind):
    # a set over X is one set for each type that X can be: there a method is missing whose clause fails
    if kind not in 'ck': return [ds]
    xs=['Any','Shape'] if not any('X' in show(t) for d in ds for t in d['p']+[d['v']] if t) else \
       ['Any','Object','Shape','Circle','String',('Any','String'),('String','Any'),('Any','Any'),('String','String'),('Any','Any','Any')]
    return [[dict(d,p=[put(t,x) for t in d['p']],v=d['v'] and put(d['v'],x)) for d in ds if not d.get('w') or sub(x,'Shape')] for x in xs]
def undecided(ds,kind,c,n):
    here=provided(ds,kind,c); es=[(d,t) for d in here for t in expand(d,kind,n)]
    ts={('Any',)*n if t=='Any' and n!=1 else t for _,t in es}
    while True:
        new={m for a in ts for b in ts for m in [meet(a,b)] if m is not None}-ts
        if not new: break
        ts|=new
    for t in sorted(ts,key=lambda t:(-len(str(t)),str(t))):
        if n==1 and kind not in 'ghk' and isinstance(t,tuple): continue   # it is the call of its elements
        ap=[(d,u) for d,u in es if sub(t,u)]
        # strictly below the others': two of one type with equal parameters are duplicates
        if not any(all(e is d or lower(d['o'],e['o'],kind) and sub(u,w) and (d['o']!=e['o'] or u!=w) for e,w in ap) for d,u in ap): yield t
def lefts(ds,kind): return (l for es in instances(ds,kind) for l in lefts1(es,kind))
def lefts1(ds,kind): return ((n,t,c) for c in OVER[kind] for n in numbers(provided(ds,kind,c) or [dict(p=[],v=None)]) for t in undecided(ds,kind,c,n))
def returns(ds,kind): return next(filter(None,(returns1(es,kind) for es in instances(ds,kind))),None)
def returns1(ds,kind):
    for c in OVER[kind]:
        here=[d for d in ds if d['o'] in OVER[kind][c]]   # also one whose place another takes: that one's return type answers for it
        for n in numbers(ds):
            for d in here:
                for e in here:
                    if d is not e and lower(d['o'],e['o'],kind) and not sub(d['r'],e['r']):
                        for t in expand(d,kind,n):
                            for u in expand(e,kind,n):
                                if sub(t,u): return (n,c,t,u)
def ties(ds,kind):
    # a declaration of which two expansions take one argument and neither is below the other: the Meet Rule by pairs can ask more than the calls do
    for d in ds:
        for n in numbers(ds):
            e=expand(d,kind,n)
            if len(e)==2 and meet(*e) is not None and not sub(*e) and not sub(e[1],e[0]): return True
def show(t): return '(%s)'%', '.join(map(show,t)) if isinstance(t,tuple) else 'Ob' if t=='O' else t
def text(nm,d,kind,i=0):
    ps=d['p']+([d['v']] if d['v'] is not None else []); st=''
    if d['g']:
        b={'Any':'','Object':' extends Object','Shape':' extends Shape'}[d['b']]; st='[\\T%s\\]'%b
        def put(t,at): return 'T' if at==[] else t[:at[0]]+(put(t[at[0]],at[1:]),)+t[at[0]+1:]
        for at in d['g']: ps=ps[:at[0]]+[put(ps[at[0]],at[1:])]+ps[at[0]+1:]
    out=['x%d: %s'%(j,show(t)) for j,t in enumerate(ps)]
    if d['v'] is not None: out[-1]+='...'
    if kind in 'ghk': out.insert(int(kind=='h'),'self')
    if kind=='x' and d.get('m'): out[0]='self'
    return '%s%s(%s): %s%s = '%(nm,st,', '.join(out),d['r'],' where { X extends Shape }' if d.get('w') else '')
RES={'Any':'(fn (x: ZZ32): ZZ32 => x)','Object':'"o"','Shape':'Circle','Circle':'Circle','String':'"s"'}

def write(seed,num,out,kinds):
    R=random.Random(seed); ret=os.environ.get('RET'); gen=float(os.environ.get('GEN','0')); split=os.environ.get('SPLIT')
    BASE=['Any']*5+['Object']*2+['String']*3+['Shape','Circle','ZZ32']
    small=os.environ.get('SMALL')
    if small: BASE=['Any','Any','String']
    if os.environ.get('XT'): BASE+=['X']*3
    def el(deep): return tuple(el(0) for _ in range(R.choice([2,2,2 if small else 3]))) if R.random()<([0,0,0.5] if small else [0,0.1,0.35])[deep] else R.choice(BASE)
    def decl(kind,near):
        k=R.random()
        if near and k<0.6:            # one of another's expansions, moved a little
            n=R.choice(near); es=[e for m in (1,2,2,3,3,4) for e in expand(n,kind,m)]; e=R.choice(es) if es else 'Any'
            ts=list(e) if isinstance(e,tuple) else [e]
            if R.random()<0.7: i=R.randrange(len(ts)); ts[i]=R.choice([el(1),'Any'])
            f=R.random()
            if f<0.3 and len(ts)>1: p,v=[tuple(ts)],R.choice([None,el(1),el(1)])
            elif f<0.45 and len(ts)>1: p,v=[],tuple(ts)
            elif f<0.7: p,v=ts,None
            else:
                v=ts.pop(); p=ts
                while p and p[-1]==v and R.random()<0.6: p.pop()
        else: p,v=[el(2) for _ in range(R.choice([0,1,1,1,2,2,3]))],R.choice([None,el(2),el(2)])
        d=dict(p=p,v=v,o=R.choice(list(OVER[kind])),r='String',g=[],b='Any')
        if kind in 'ck' and R.random()<0.4: d['w']=1
        if ret: d['r']=R.choice(['Any','Object','Object','Shape','Circle','String'])
        return d
    def dress(d,kind):
        d=dict(d)
        if gen and R.random()<gen:
            ps=d['p']+([d['v']] if d['v'] is not None and os.environ.get('GENV') else [])
            def at(t,b): return [[]] if t==b else [[i]+a for i,e in enumerate(t) for a in at(e,b)] if isinstance(t,tuple) else []
            b=R.choice(['Any','Any','Object','Shape']); ats=[[i]+a for i,t in enumerate(ps) for a in at(t,b)]
            if kind=='x' and d.get('m'): ats=[a for a in ats if a[0]]
            if ats: d['g'],d['b']=sorted(R.sample(ats,R.randint(1,len(ats)))),b
        return d
    def complete(ds,kind):
        # declarations for the undecided calls, until there is none
        ds=ds[:]; top=max(numbers(ds))
        while len(ds)<12:
            l=next(lefts(ds,kind),None)
            if l is None: return ds
            n,t,c=l; ts=list(t) if n!=1 and isinstance(t,tuple) else [t]; v=None
            if n>=2 and R.random()<(0.8 if n>=top-2 else 0.25):
                v=ts.pop()
                while ts and ts[-1]==v and R.random()<0.7: ts.pop()
            elif n>1 and kind not in 'ghx' and R.random()<0.4: ts=[tuple(ts)]
            d=dict(p=ts,v=v,o=c,r='String',g=[],b='Any')
            if kind in 'ck' and R.random()<0.3 and not next(lefts1([e for e in ds if not e.get('w')],kind),None): d['w']=1
            if any(d==e for e in ds): return None
            ds.append(d)
    sets=[]
    while len(sets)<num:
        kind=R.choice(kinds); ds=[]
        for _ in range(R.choice([2,2,2,3] if small else [2,2,3,3,4])): ds.append(decl(kind,ds))
        if kind=='x':
            for d in ds:
                if R.random()<0.5: d['m']=1; d['p']=['H0']+[t for t in d['p'][1:]]
                elif d['p'] and R.random()<0.5: d['p'][0]=R.choice(['H0','Object'])
            if not any(d.get('m') for d in ds): continue
        if not any(d['v'] is not None for d in ds): continue
        x=R.random(); more=None if ret else complete(ds,kind)
        if more and len(more)<12:
            if x<(0.8 if small else 0.45):   # one taken out again, so that little is undecided
                i=R.randrange(len(more)); ds=more[:i]+more[i+1:]
            elif x<0.9: ds=more
        if kind=='x':                  # the rule against a function below a functional method is another one (checkFancyRule)
            if any(d['o']==''and not d.get('m') and e.get('m') and sub(t,u) for d in ds for e in ds for n in numbers(ds) for t in expand(d,kind,n) for u in expand(e,kind,n)): continue
            if not any(d.get('m') for d in ds): continue
        if os.environ.get('XT') and kind not in 'ck': continue
        if kind=='h' and any(not d['p'] for d in ds): continue
        if len(ds)>1: sets.append([kind,[dress(d,kind) for d in ds]])
    body,far,farapi=[],[],[]
    def put(nm,d,kind,far_):
        t=text(nm,d,kind)+RES[d['r']]; (far if far_ else body).append('  '*(kind!='f')+t)
        if far_: farapi.append('  '*(kind!='f')+t.split(' = ')[0])
    def line(s,far_):
        (far if far_ else body).append(s)
        if far_: farapi.append(s)
    for i,(kind,ds) in enumerate(sets):
        nm='s%d'%i
        if kind in 'fx':
            ms=[d for d in ds if d.get('m')]
            if ms:
                line('trait H0x%d excludes { String, Number, Shape }'%i,split)
                for d in ms: put(nm,d,kind,split)
                line('end',split)
            for d in ds:
                if not d.get('m'): d['far']=bool(split and R.random()<0.5); put(nm,d,'f',d['far'])
        else:
            for c,up in [('H0',''),('H1','H0'),('A1','H0'),('B1','H0'),('O','H1' if kind!='d' else '{ A1x%d, B1x%d }'%(i,i))]:
                if c not in OVER[kind]: continue
                away=split and c!='O'
                if up and up[0]!='{': up='%sx%d'%(up,i)
                x='[\\X\\]' if kind in 'ck' else ''
                line(('object' if c=='O' else 'trait')+' %sx%d'%(c,i)+x+(' extends '+up+x if up else ''),away)
                for d in ds:
                    if d['o']==c: put(nm,d,kind,away)
                line('end',away)
    def own(ls):                        # H0 in a set of functions beside methods is that set's own trait
        o=[]
        for l in ls:
            m=re.search(r'\bs(\d+)[(\[]',l)
            o.append(re.sub(r'\bH0\b','H0x%s'%m.group(1),l) if m and sets[int(m.group(1))][0]=='x' else l)
        return o
    types='trait Shape excludes { String, Number } end\nobject Circle extends Shape end\n'
    if split:
        open('%s/Q%d.fss'%(out,seed),'w').write('component Q%d\nexport Q%d\n'%(seed,seed)+types+'\n'.join(own(far))+'\nend\n')
        open('%s/Q%d.fsi'%(out,seed),'w').write('api Q%d\n'%seed+types+'\n'.join(own(farapi))+'\nend\n')
    open('%s/R%d.fss'%(out,seed),'w').write('component R%d\n'%seed+('import Q%d.{...}\n'%seed if split else '')+'export Executable\n'+('' if split else types)+'\n'.join(own(body))+'\nrun(): () = ()\nend\n')
    json.dump(sets,open('%s/R%d.sets'%(out,seed),'w'))
def tup(x): return tuple(map(tup,x)) if isinstance(x,list) else x
def judge(f,o):
    sets=json.load(open(f)); txt=open(o).read(); c=dict(accepted=0,refused=0,HOLE=0,LOST=0,ties=0)
    if txt.strip() and not re.search(r'has \d+ errors?\.',txt): print('NOT A LIST OF ERRORS: '+txt[:600])
    if 'Keyword parameters and' in txt: print('NOT PARSED: '+txt[:600])
    refused={int(x) for x in re.findall(r'\bs(\d+)\b',txt)}
    for i,(kind,ds) in enumerate(sets):
        for d in ds: d['p']=[tup(t) for t in d['p']]; d['v']=tup(d['v'])
        l=next(lefts(ds,kind),None); why=l and 'undecided: %d values %s by %s'%(l[0],show(l[1]),l[2])
        if not l:
            l=returns(ds,kind); why=l and 'return types at %d values by %s: %s below %s'%(l[0],l[1],show(l[2]),show(l[3]))
        if (l is not None)==(i in refused): c['refused' if l else 'accepted']+=1; continue
        k='HOLE' if l else 'ties' if ties(ds,kind) else 'LOST'; c[k]+=1
        if k=='ties' and not os.environ.get('TIES'): continue
        print('%s %s s%d %s %s'%(k,os.path.basename(f),i,kind,why or ''))
        for d in ds: print('     %-3s%s%s'%(d['o'] or ('H0' if d.get('m') else ''),text('s%d'%i,d,kind)[:-3],' (imported)' if d.get('far') else ''))
    print('%s: %s'%(os.path.basename(f),', '.join('%s %d'%x for x in c.items())))
if __name__=='__main__':
    if sys.argv[1]=='write': write(int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5] if len(sys.argv)>5 else 'fmmdghxck')
    else: judge(sys.argv[2],sys.argv[3])
