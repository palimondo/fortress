# tuple_sets.py : random sets of declarations with tuples of two to six elements inside plain and varargs parameters, held against the
# specification: does every call have one most specific declaration (basic/overloading.tex, "Applicability for Functionals with Varargs and
# Keyword Parameters" and "Overloading Resolution"), and does the checker accept a set exactly where that is so?
#   tuple_sets.py write SEED N DIR   writes N sets into DIR/U<SEED>.fss, for `fortress typecheck`, and what it worked out into U<SEED>.sets
#       an odd SEED adds declarations to most sets, so that one call at the most is without an answer
#   tuple_sets.py judge DIR/U<SEED>.sets OUTPUT   reads the checker's output: prints each set that it accepts and that leaves a call
#       without one most specific declaration (HOLE), and each that it refuses though no call is left so (LOST)
#   tuple_sets.py run DIR/U<SEED>.sets NAME.fss SET...   writes a program that calls the named sets at values held at Any; its .want has the answers
#   tuple_sets.py held NAME.want OUTPUT   holds what the program printed against them
# A set is of functions (f), of dotted methods of a trait T and an object O below it (m), or of functional methods of the two (g).
# The calls to try are found from the declarations: at each number of values up to two past the longest expansion, each meet of types that
# the expansions have gives one call, at values of exactly these types.  So each choice of the declarations that take a call is met.
import sys,random,json,itertools

def sub(a,b):
    if a==b or b=='Any': return True
    if isinstance(a,tuple) or isinstance(b,tuple):
        return isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b) and all(map(sub,a,b))
    return b=='Object' and a in('ZZ32','String','Boolean','Plain')
def meet(a,b):
    if sub(a,b): return a
    if sub(b,a): return b
    if isinstance(a,tuple) and isinstance(b,tuple) and len(a)==len(b):
        m=[meet(x,y) for x,y in zip(a,b)]
        return None if None in m else tuple(m)
    return None
def one(ts): return ts[0] if len(ts)==1 else tuple(ts)
def size(t): return len(t) if isinstance(t,tuple) else 1
# a declaration: [plain parameters, varargs type or None, 'T' or 'O' for a method, static parameter's place or None]
def ways(d,kind,n):
    # the types of one argument at which the declaration takes n values, each with the number of values that its varargs parameter gets
    p,v=d[0],d[1]; out=[]
    if len(p)==n or v is not None and n>=len(p): out.append((one(list(p)+[v]*(n-len(p))),n-len(p)))
    if n!=1 and kind!='g':                                    # beside self a tuple is one value
        t,k=(p[0],0) if len(p)==1 else (v,1) if not p and v is not None else (None,0)
        if t is not None and (not isinstance(t,tuple) or len(t)==n): out.append((t,k))
    return out
def spans(ds,kind): return range(0,2+max([len(p)+(v is not None) for p,v,_,_ in ds]+[size(t) for p,v,_,_ in ds for t in list(p)+[v] if t is not None and kind!='g']+[1])+1)
def calls(ds,kind,n):
    ts=set()
    for d in ds:
        for t,_ in ways(d,kind,n):
            if n!=1 and not isinstance(t,tuple): t=('Any',)*n if sub(('Any',)*n,t) else None
            if t is not None: ts.add(t)
    while True:
        new={m for a in ts for b in ts for m in [meet(a,b)] if m is not None}-ts
        if not new: return sorted([t for t in ts if n!=1 or kind=='g' or not isinstance(t,tuple)],key=repr)   # a tuple held at Any is its values
        ts|=new
def value(t):                                                 # a type with Any at a function's, which Any alone holds, and Object at Plain
    return tuple(map(value,t)) if isinstance(t,tuple) else {'Any':'Fn','Object':'Plain'}.get(t,t)
def covers(e,d,kind):                                         # equal parameter types, and no plain one for a varargs one
    flat=lambda x: list(x[0][0]) if kind!='g' and len(x[0])==1 and x[1] is None and isinstance(x[0][0],tuple) else x[0]+([] if x[1] is None else [x[1]])
    return flat(e)==flat(d) and (e[1] is not None or d[1] is None)
def chosen(ds,kind,c,n,recv):
    # a method of the object stands for an inherited one where it has its parameter types (basic/traits.tex, "Method Declarations")
    there=lambda d: kind=='f' or (d[2]=='T' if recv=='T' else d[2]=='O' or not any(e[2]=='O' and covers(e,d,kind) for e in ds))
    rs=[(i,t,k) for i,d in enumerate(ds) if there(d) for t,k in ways(d,kind,n) if sub(c,t)]
    if not rs: return None
    own=lambda i,j: kind=='f' or ds[i][2]=='O' or ds[j][2]=='T'
    def best(among): return [r for r in rs if all(own(r[0],q[0]) and sub(r[1],q[1]) for q in rs if among(r,q))]
    b=best(lambda r,q: True)
    if b and len({r[0] for r in b})==1: return b[0][0],b[0][2]
    o={r[0] for r in best(lambda r,q: q[0]!=r[0])}             # one declaration, whose own two expansions are not ordered
    return (o.pop(),None) if len(o)==1 else False
def lefts(ds,kind):
    return ((n,c,recv) for n in spans(ds,kind) for c in calls(ds,kind,n) for recv in ('O' if kind=='f' else 'TO')
            if chosen(ds,kind,value(c),n,recv) is False)
def left(ds,kind): return next(lefts(ds,kind),None)
def tied(ds,kind):                                            # a call that one declaration takes in two ways, neither the more specific
    return any((chosen(ds,kind,value(c),n,recv) or (0,0))[1] is None for n in spans(ds,kind) for c in calls(ds,kind,n) for recv in ('O' if kind=='f' else 'TO'))
def twice(ds): return any(g is not None and v is not None and 'Any' in show(v) and not any('Any' in show(t) for t in p) for p,v,_,g in ds)
def nearly(ds,kind,R):
    # declarations for the calls that have no most specific one, until at most one such call is left: no other refusal hides that one
    ds=ds[:]
    while len(ds)<9:
        ls=list(itertools.islice(lefts(ds,kind),12))
        if len(ls)<2 and (not ls or R.random()<0.7): break
        n,c,recv=R.choice(ls[1:] if len(ls)>1 else ls); ts=list(c) if n!=1 and isinstance(c,tuple) else [c]
        ds.append([ts if kind=='g' or R.random()<0.5 or n==1 else [tuple(ts)],None,'' if kind=='f' else recv,None])
    return ds
def show(t): return '(%s)'%', '.join(map(show,t)) if isinstance(t,tuple) else t
def text(name,d,kind):
    p,v,_,g=d; ps=[show(t) for t in p]+([show(v)+'...'] if v is not None else []); st=''
    if g is not None and any('Any' in s for s in ps):
        i=next(i for i,s in enumerate(ps) if 'Any' in s); st='[\\T\\]'; lab=ps[:]; ps[i]=ps[i].replace('Any','T',1)
    lab=', '.join(ps)
    par=(['self'] if kind=='g' else [])+['x%d: %s'%(i,t) for i,t in enumerate(ps)]
    return '%s%s(%s): String = "%s"%s'%(name,st,', '.join(par),lab,' || " " || |x%d|'%(len(ps)-1) if v is not None else ''),lab

def write(seed,n,out):
    R=random.Random(seed); E=['Any']*5+['Object','Object','ZZ32','String','String','Boolean']
    def elem(deep=True): return tuple(elem(False) for _ in range(R.choice([2,2,3]))) if deep and R.random()<0.07 else R.choice(E)
    def shape(v):                                             # a declaration that takes values of the types v, in one of the forms
        v=list(v); k=R.random()
        if k<0.25: return [[tuple(v)],None]
        if k<0.45: return [[tuple(v)],R.choice([elem(),elem(),tuple(elem(False) for _ in range(R.randint(2,6)))])]
        if k<0.60: return [[],tuple(v)]
        if k<0.72: return [v,None]
        i=R.randint(0,len(v)-1); t=R.choice([v[-1],'Any'])     # the last ones by the varargs parameter, where that takes them
        while i<len(v) and not all(sub(x,t) for x in v[i:]): i+=1
        return [v[:i],t]
    sets=[]
    for s in range(n):
        kind=R.choice('fffmmg'); size=R.randint(2,6); ds=[]; vs=[]
        for j in range(R.choice([2,2,3,3,4])):
            m=None
            if len(vs)>1 and R.random()<0.5:
                a,b=R.sample(vs,2); m=meet(a,b)
            v=m if isinstance(m,tuple) else tuple(elem() for _ in range(size if R.random()<0.85 else R.randint(2,6)))
            vs.append(v)
            d=shape(v) if R.random()<0.85 else R.choice([[['Any'],None],[[],'Any'],[['Any'],elem()],[['Any'],'Any']])
            ds.append(d+[R.choice('TO') if kind!='f' else '',0 if R.random()<0.1 else None])
        if kind!='f' and all(d[2]=='O' for d in ds): ds[0][2]='T'
        sets.append([kind,nearly(ds,kind,R) if seed%2 else ds])
    name=out+'/U%d'%seed; body=[]
    for i,(kind,ds) in enumerate(sets):
        ls=[(text('s%d'%i,d,kind)[0],d[2]) for d in ds]
        if kind=='f': body+=[l for l,_ in ls]
        else:
            body+=['trait T%d'%i]+['  '+l for l,o in ls if o=='T']+['end','object O%d extends T%d'%(i,i)]+['  '+l for l,o in ls if o=='O']+['end']
    open(name+'.fss','w').write('component U%d\nexport Executable\n'%seed+'\n'.join(body)+'\nrun(): () = ()\nend\n')
    json.dump(sets,open(name+'.sets','w'))
def tup(x): return tuple(map(tup,x)) if isinstance(x,list) else x
def read(f): return [(k,[[[tup(t) for t in p],tup(v),o,g] for p,v,o,g in ds]) for k,ds in json.load(open(f))]
def judge(f,o):
    import re
    sets=read(f); refused=set(); txt=open(o).read()
    if 'has ' not in txt and txt.strip(): print('NO COUNT OF ERRORS',txt[:300])
    for m in re.finditer(r'(?:overloading of|declarations of|For|function|invocation \S+?\.) ?s(\d+)\b',txt): refused.add(int(m.group(1)))
    holes=lost=ok=no=ties=gen=0
    for i,(kind,ds) in enumerate(sets):
        l=left(ds,kind)
        if l is None and i not in refused: ok+=1
        elif l is not None and i in refused: no+=1
        elif l is None and tied(ds,kind): ties+=1              # the refusal of a set for that alone
        elif l is not None and twice(ds): gen+=1               # [\T\](..., xs: T...) beside exclusive types, which the checker takes for excluding
        else:
            if l: holes+=1
            else: lost+=1
            print('HOLE' if l else 'LOST',f,'s%d'%i,kind,'' if l is None else 'at %d values %s by %s'%(l[0],show(l[1]),l[2]))
            for d in ds: print('     ',d[2],text('s%d'%i,d,kind)[0])
    print('%s: %d sets, accepted and right %d, refused and right %d, holes %d, lost %d; refused where one declaration ties with itself %d, accepted with a T... %d'%(f,len(sets),ok,no,holes,lost,ties,gen))
def expr(t): return '(%s)'%', '.join(map(expr,t)) if isinstance(t,tuple) else {'Fn':'fnv','Plain':'Plain','ZZ32':'n','String':'s','Boolean':'true'}[t]
def run(f,out,which):
    import os
    sets=read(f); name=os.path.basename(out)[:-4]; body=['object Plain end']; main=[]; want=[]
    for w in which:
        i=int(w.lstrip('s')); kind,ds=sets[i]; nm='s%d'%i
        ls=[(text(nm,d,kind)[0],d[2]) for d in ds]; some=ds+[]
        if kind=='f': body+=[l for l,_ in ls]+['%sat(a: Any): String = %s(a)'%(nm,nm)]
        else:
            body+=['trait T%d'%i]+['  '+l for l,o in ls if o=='T']+['end','object O%d extends T%d'%(i,i)]+['  '+l for l,o in ls if o=='O']+['end','object P%d extends T%d end'%(i,i)]
            body+=['%sat(t: T%d, a: Any): String = %s'%(nm,i,'t.%s(a)'%nm if kind=='m' else '%s(t, a)'%nm)]
        for n in spans(ds,kind):
            if kind=='g' and n!=1: continue
            for c in calls(ds,kind,n):
                for recv in 'O' if kind=='f' else 'TO':
                    ch=chosen(ds,kind,value(c),n,recv)
                    if ch is None: continue
                    a=expr(value(c)); k=len(want)
                    main.append('    println("%d " %sat(%s))'%(k,nm,a if kind=='f' else '%s%d, %s'%('P' if recv=='T' else 'O',i,a)))
                    l='NONE' if ch is False else text(nm,ds[ch[0]],kind)[1]+('' if ds[ch[0]][1] is None else ' ?' if ch[1] is None else ' %d'%ch[1])
                    want.append([l,nm,a,recv])
    open(out,'w').write('component %s\nexport Executable\n'%name+'\n'.join(body)+'\nrun(): () = do\n    n: ZZ32 = 3\n    s: String = "s"\n    fnv: Any = fn (x: ZZ32): ZZ32 => x\n'+'\n'.join(main)+'\n  end\nend\n')
    json.dump(want,open(out[:-4]+'.want','w'))
def held(f,o):
    want=json.load(open(f)); got={}
    for l in open(o):
        k,_,r=l.rstrip('\n').partition(' ')
        if k.isdigit(): got[int(k)]=r
    bad=0
    for k,(l,nm,a,recv) in enumerate(want):
        g=got.get(k); right=g is not None and (g==l or l.endswith(' ?') and g.rpartition(' ')[0]==l[:-2])
        if not right: bad+=1; print('WRONG' if l!='NONE' else 'QUIET',nm,a,recv,'want',l,'got',g)
    print('%s: %d calls, %d wrong'%(f,len(want),bad))
if __name__=='__main__':
    a=sys.argv
    if a[1]=='write': write(int(a[2]),int(a[3]),a[4])
    elif a[1]=='judge': judge(a[2],a[3])
    elif a[1]=='run': run(a[2],a[3],a[4:])
    else: held(a[2],a[3])
