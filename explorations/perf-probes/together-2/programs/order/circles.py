#!/usr/bin/env python3
"""circles.py TRIES [old]: does the order of OverloadingOracle.before hold a circle?  Random sets of three to five declarations
without static parameters, valid or not, put in order as `before` does; with `old`, as it did at 417dc979cb.  Prints the number of
sets with a circle, and the first of them.  The types are those of order_sets.py; a type's place may also be a receiver."""
import os,random,sys
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'order_sets.py')).read()
exec(src[:src.index('ATOMS=')])
tries=int(sys.argv[1]); old=sys.argv[2:]==['old']; R=random.Random(7)
LONE=['Any','Any','Object','Color','Red','ZZ32']
def typ(deep=2):
    if deep and R.random()<0.35: return tuple(typ(deep-1) for _ in range(R.choice([2,2,3])))
    return R.choice(LONE)
def holds(t): return t=='Any' or isinstance(t,tuple)
def decl():
    plain=[typ() for _ in range(R.choice([0,1,1,2,2,3]))]; var=typ() if R.random()<0.6 or not plain else None
    return (R.choice(['H0','H1','O']),plain,var)
def one(d,n):    # its types for n values one by one, the receiver first; a lone tuple parameter takes its elements
    o,p,v=d
    if v is None and len(p)==1 and isinstance(p[0],tuple): return [o]+list(p[0]) if n==len(p[0]) else None
    if v is None and len(p)==1 and holds(p[0]) and n!=1: return [o,p[0]]
    return [o]+p+[v]*(n-len(p)) if n==len(p) or v is not None and n>=len(p) else None
def whole(d,n):  # all n values as one tuple
    o,p,v=d
    if v is None or len(p)>1: return None
    t=p[0] if p else v
    return None if not holds(t) or isinstance(t,tuple) and len(t)!=n and n!=1 else [o,t]
def leq(x,y,n):
    if len(x)==len(y): return all(map(sub,x,y))
    if len(x)==2 and isinstance(x[1],tuple): x=[x[0]]+list(x[1])
    elif len(x)==2: return False
    if len(y)==2: y=[y[0]]+(list(y[1]) if isinstance(y[1],tuple) else ['Any']*(len(x)-1) if y[1]=='Any' else ['?'])
    return len(x)==len(y) and '?' not in y and all(map(sub,x,y))
def takes_together(d): return d[2] is not None and len(d[1])<2 and holds(d[1][0] if d[1] else d[2]) and (bool(d[1]) or d[2]!='Any')
def before(f,g):
    if f[2] is None and g[2] is None:
        ns=[len(d[1]) if not(len(d[1])==1 and isinstance(d[1][0],tuple)) else len(d[1][0]) for d in (f,g)]
        return any(one(f,n) and one(g,n) and leq(one(f,n),one(g,n),n) for n in ns)
    answers=[]; back=[]
    for n in range(0,6):
        x,y=one(f,n),one(g,n)
        if x and y:
            a=(leq(x,y,n),leq(y,x,n))
            if any(a): answers.append(a)
        for x in [one(f,n),whole(f,n)]:
            for y in [one(g,n),whole(g,n)]:
                if x and y: back.append((leq(x,y,n),leq(y,x,n)))
    if not answers:
        if old: answers=[a for a in back if any(a)][:1]
        else: return takes_together(f) and any(whole(f,n) and one(g,n) and leq(whole(f,n),one(g,n),n) and not leq(one(g,n),whole(f,n),n) for n in range(6))
    if any(a!=b for a,b in answers): return (True,False) in answers
    return (True,True) in answers and (f[2] is None or g[2] is not None and len(f[1])>len(g[1]))
found=0
for t in range(tries):
    ds=[decl() for _ in range(R.choice([3,4,5]))]
    if len(set(map(str,ds)))<len(ds): continue
    left=list(range(len(ds))); edge={(i,j) for i in left for j in left if i!=j and before(ds[i],ds[j])}
    # two without varargs that take the same are refused as duplicates
    if any((j,i) in edge and ds[i][2] is None and ds[j][2] is None for i,j in edge): continue
    while True:
        free=[j for j in left if not any((i,j) in edge for i in left)]
        if not free: break
        left=[i for i in left if i not in free]
    if left:
        found+=1
        if found<3: print('a circle among: '+'; '.join('%s.(%s)'%(ds[i][0],', '.join([show(t) for t in ds[i][1]]+([show(ds[i][2])+'...'] if ds[i][2] else []))) for i in left))
print('%d of %d sets hold a circle'%(found,tries))
