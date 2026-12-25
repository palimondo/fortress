# tuple_fuzz.py <seed> <count> <base build>: random programs whose branches end in pairs of numerals, typed values,
# conditionals, pairs and throws, each bound to two names or to one, or passed at a type parameter, a declared type or
# Any. Compiles and runs them on this tree and walks them; where the two differ, compiles and runs them on the base
# build too, and prints the case. Its programs and logs go to tmp/tuple-fuzz/. Set up the call first (JAVA_FLAGS).
import random,subprocess,re,sys,os
W=os.path.abspath(os.path.join(os.path.dirname(__file__),'../../../..'))
K=W+'/tmp/tuple-fuzz'
BB=sys.argv[3] if len(sys.argv)>3 else ''
HEAD='''component %s
export Executable
object Odd extends UncheckedException end
trait Shape
  nm(): String
end
object Sq extends Shape
  nm(): String = "sq"
end
object Ci extends Shape
  nm(): String = "ci"
end
sh(x: Any): String = typecase x of
    s: String => "String " || s
    n: ZZ32 => "ZZ32 " || n
    n: ZZ64 => "ZZ64 " || n
    n: ZZ => "ZZ " || n
    n: RR64 => "RR64 " || n
    s: Shape => s.nm()
    (a: Any, b: Any) => "<" || sh(a) || ", " || sh(b) || ">"
    else => "else"
  end
first[\\S extends Any, T extends Any\\](p: (S, T)): S = do (a, b) = p; a end
gen[\\T extends Any\\](x: T): T = x
beside[\\T extends Any\\](x: T, y: ZZ64): T = x
both[\\T extends Any\\](x: T, y: T): T = x
withT[\\T extends Any\\](x: T, p: (T, String)): T = x
dec[\\S extends Any\\](p: (S, ZZ64)): S = do (a, b) = p; a end
'''
NUMS=['1','2','3000000000','0.5','30000000000000000000']
def cond(r): return 'k = %d'%r.choice([1,2])
def join(r,f):
    c=r.random()
    if c<0.75: return 'if %s then %s else %s end'%(cond(r),f(),f())
    if c<0.9: return 'if %s then %s elif k = 3 then %s else %s end'%(cond(r),f(),f(),f())
    r.names=getattr(r,'names',0)+1; nm='ss%d'%r.names
    return 'typecase x of %s: String => %s\n      else => %s end'%(nm,f(),f())
def elem(r,kind,d):
    if kind=='num':
        if d>0 and r.random()<0.25: return '('+join(r,lambda:elem(r,kind,d-1))+')'
        return r.choice(NUMS[:3] if r.random()<0.8 else NUMS)
    if kind in('k','n','r','s'):
        if d>0 and r.random()<0.2: return '('+join(r,lambda:elem(r,kind,d-1))+')'
        return {'k':'k','n':'n','r':'r','s':r.choice(['"x"','s'])}[kind]
    if kind=='obj': return '(if %s then Sq else Ci end)'%cond(r)
    if kind=='mix': return '(if %s then "x" else %s end)'%(cond(r),r.choice(NUMS[:3]))
    if kind=='knum': return r.choice(['k','1','2'])
    if kind=='nnum': return r.choice(['n','1','2','3000000000'])
    if kind=='pair': return tup(r,('num','num'),d-1)
    if kind=='thr': return r.choice(['1','2','(if %s then 1 else throw Odd end)'%cond(r)])
def tup(r,kinds,d): return '('+', '.join(elem(r,x,d) for x in kinds)+')'
KINDS=['num']*7+['k','n','r','s','obj','mix','knum','nnum','pair','thr']
def case(r,i):
    kinds=[r.choice(KINDS),r.choice(['num','num','s','k','n','obj','pair'])]
    if r.random()<0.3: kinds.reverse()
    def res():
        c=r.random()
        if c<0.08: return 'throw Odd'
        if c<0.15: return '('+join(r,res)+')'
        return tup(r,kinds,1)
    E=join(r,res)
    form=r.choice(['bind','bind','bind','first','gen','beside','both','name','dec','withT','arg'])
    pre=''
    if form=='bind': pre='(a, b) = %s'%E; out='sh(a) || " | " || sh(b)'
    elif form=='gen': pre='(a, b) = gen(%s)'%E; out='sh(a) || " | " || sh(b)'
    elif form=='beside': pre='(a, b) = beside(%s, 3)'%E; out='sh(a) || " | " || sh(b)'
    elif form=='both': pre='(a, b) = both(%s, %s)'%(E,tup(r,kinds,1)); out='sh(a) || " | " || sh(b)'
    elif form=='first': out='sh(first(%s))'%E
    elif form=='name': pre='p = %s'%E; out='sh(p)'
    elif form=='arg': out='sh(%s)'%E
    elif form=='dec':
        kinds[1]='num'; E=join(r,res).replace('30000000000000000000','5').replace('0.5','6'); out='sh(dec(%s))'%E
    elif form=='withT':
        kinds[1]='s'; E=join(r,res); out='sh(withT(%s, %s))'%(elem(r,kinds[0],0),E)
    return 'f%d(k: ZZ32, n: ZZ64, r: RR64, s: String, x: Any): String = do\n%s    %s\n  end\n'%(i,('    '+pre+'\n') if pre else '',out)
def write(name,cases):
    t=HEAD%name; lines={}
    for i,c in cases.items():
        a=t.count('\n')+1; t+=c; b=t.count('\n'); lines[i]=(a,b)
    t+='run(): () = do\n'
    for i in cases:
        for (k,x) in ((1,'"q"'),(2,'5')):
            t+='    t%dx%d = try f%d(%d, 7, 0.25, "z", %s) catch e Odd => "odd" end\n    println("%d.%d " || t%dx%d)\n'%(i,k,i,k,x,i,k,i,k)
    t+='end\nend\n'
    open(K+'/fz/'+name+'.fss','w').write(t); return lines
env=dict(os.environ)
def sh(cmd,e=None,t=300):
    ee=dict(env); ee.update(e or {})
    try: p=subprocess.run(cmd,cwd=K+'/fz',env=ee,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=t); return p.returncode,p.stdout.decode('utf8','replace')
    except subprocess.TimeoutExpired: return 124,'timeout'
def compiled(side,name):
    if side=='old':
        base=[W+'/explorations/coordinator/tools/old-fortress.sh',BB,W+'/tmp/old-caches']
        return (lambda: sh(base+['compile',name+'.fss'])),(lambda: sh(base+['run',name]))
    return (lambda: sh([W+'/bin/fortress','compile',name+'.fss'])),(lambda: sh([W+'/bin/fortress','run',name]))
def drive(side,name,cases):
    res={}; left=dict(cases); comp,run=compiled(side,name)
    for step in range(12):
        if not left: break
        lines=write(name,left); rc,o=comp()
        if rc!=0:
            bad=set()
            for m in re.finditer(name+r'\.fss:(\d+):',o):
                l=int(m.group(1))
                for i,(a,b) in lines.items():
                    if a<=l<=b: bad.add(i)
            if not bad:
                # a crash of the code generator: find by halves
                if len(left)==1: res[list(left)[0]]='COMPILER DIED '+o[110:420].replace('\n',' '); left={}; break
                ks=list(left); h=len(ks)//2
                A=drive(side,name,{i:left[i] for i in ks[:h]}); B=drive(side,name,{i:left[i] for i in ks[h:]})
                res.update(A); res.update(B); return res
            for i in bad:
                m=[x for x in o.split('\n')]
                res[i]='REFUSED'; del left[i]
            continue
        rc,o=run(); got={}
        for m in re.finditer(r'^(\d+)\.(\d) (.*)$',o,re.M): got.setdefault(int(m.group(1)),{})[m.group(2)]=m.group(3)
        done=[i for i in left if len(got.get(i,{}))==2]
        for i in done: res[i]=got[i]['1']+' // '+got[i]['2']; del left[i]
        if left:
            i=list(left)[0]; m=re.search(r'(java\.lang\.\w+Error|\w+Exception|\w+Error)',o)
            res[i]='DIED '+(m.group(1) if m else o[-200:]); del left[i]
    for i in left: res[i]='UNDECIDED'
    return res
def walk(name,cases):
    res={}; write(name,cases); rc,o=sh([W+'/bin/fortress',name+'.fss'],None,300)
    got={}
    for m in re.finditer(r'^(\d+)\.(\d) (.*)$',o,re.M): got.setdefault(int(m.group(1)),{})[m.group(2)]=m.group(3)
    for i in cases: res[i]=(got[i]['1']+' // '+got[i]['2']) if len(got.get(i,{}))==2 else 'WALK '+o[-300:].replace('\n',' ')
    return res
if __name__=='__main__':
    seed=int(sys.argv[1]); N=int(sys.argv[2]); os.makedirs(K+'/fz',exist_ok=True)
    r=random.Random(seed); cases={i:case(r,i) for i in range(N)}
    new=drive('new','FzN%d'%seed,cases); w=walk('FzW%d'%seed,cases)
    odd={i:c for i,c in cases.items() if new[i]!=w[i]}
    old=dict(new); old.update(drive('old','FzO%d'%seed,odd))
    from collections import Counter
    cnt=Counter()
    for i in cases:
        a,b,c=old[i],new[i],w[i]
        ok=lambda z: not re.match('REFUSED|DIED|COMPILER|UNDEC|WALK',z)
        tag=('regress' if ok(a) and not ok(b) else 'changed' if ok(a) and a!=b else 'newdies' if re.match('DIED|COMPILER',b) and a=='REFUSED' else
             'walkdiff' if ok(b) and b!=c else 'refused' if b=='REFUSED' else 'bothdie' if not ok(b) else 'same' if a==b else 'mended')
        cnt[tag]+=1
        if tag not in('same','mended'): print('##',tag,i,'\n  old',a[:160],'\n  new',b[:160],'\n  walk',c[:160],'\n'+cases[i].split('\n',1)[1])
    print(dict(cnt))
