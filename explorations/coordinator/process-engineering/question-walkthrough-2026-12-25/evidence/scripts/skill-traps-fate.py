import pickle,subprocess,re,sys,os,difflib
R='/home/user/fortress'
def g(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True,errors='replace').stdout
S='.claude/skills/fortress-repo'
days,st,cite=pickle.load(open('lag.pkl','rb')); D=list(days)
CL={'FIXED','RETIRED','DUPLICATE'}
cache={}
def files(d):
    if d not in cache:
        h=days[d]; cache[d]={os.path.basename(f):g('show',h+':'+f) for f in g('ls-tree','-r','--name-only',h,S+'/').splitlines() if f.endswith('.md') and not f.endswith('sources.md') and 'evals' not in f}
    return cache[d]
def units(t): 
    out=[]
    for p in t.split('\n'):
        p=p.strip()
        if p: out.append(p)
    return out
def words(s): return set(re.findall(r'[A-Za-z]{3,}|`[^`]+`',s))
def sents(p): return re.split(r'(?<=[.:;]) (?=[A-Z`*])',p)
res=[]
rows=set(r for d in D for r in cite[d])
for r in sorted(rows):
    cd=[d for d in D if cite[d].get(r)]
    cl=next((d for i,d in enumerate(D) if st[d].get(r) in CL and all(st[e].get(r,'FIXED') in CL for e in D[i:])),None)
    if not cl or not [d for d in cd if d<cl]: continue
    last=[d for d in cd][-1]; i=D.index(last)
    if i+1>=len(D): continue
    nxt=D[i+1]
    A=files(last);B=files(nxt)
    allB=[s for f in B for u in units(B[f]) for s in sents(u)]
    for f in cite[last][r]:
        for u in units(A.get(f,'')):
            for s in sents(u):
                if re.search(r'(?:R-|rows? |ledger:?)%d\b'%r,s) or re.search(r'\bR-%d\b'%r,s):
                    w=words(s)
                    best=max(((len(w&words(x))/max(1,len(w)),x) for x in allB),key=lambda z:z[0]) if w else (0,'')
                    res.append((cl,r,f,round(best[0],2),s,best[1],last,nxt))
pickle.dump(res,open('fate.pkl','wb'))
import collections
for sel in ('revival-changes.md',None):
    k=[x for x in res if (sel is None or x[2]==sel)]
    print(sel or 'all parts','passages',len(k),'gone (<.5)',sum(x[3]<.5 for x in k),'.5-.8',sum(.5<=x[3]<.8 for x in k),'>=.8 kept without the number',sum(x[3]>=.8 for x in k))
print()
for x in res:
    if x[2]=='revival-changes.md' and x[0]>='12-01': print(x[0],'R-%d'%x[1],x[3],'\n  WAS:',x[4][:330],'\n  NOW:',x[5][:230] if x[3]>=.5 else '-')
