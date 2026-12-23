import sys,collections; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
from causes import WAIT
A=collections.defaultdict(lambda:[0,0,0,0])
for b,k,run in runs():
    if k!='batch' or b not in ('42','42b','42c','42d','43'): continue
    for a,x in load(run).items():
        q=x['req']
        if not q: continue
        m=q[0].get('model') or x.get('model')
        r=A[b,m,x['label']]
        for p in q:
            w=[c for c in p['calls'] if WAIT.search(c['cmd'])]
            r[2]+=1 if p['calls'] else 0; r[3]+=len(p['calls'])
            if w: r[0]+=1; r[1]+=len(w)>1
S=collections.defaultdict(lambda:[0,0,0,0,0,0])
for (b,m,l),v in A.items():
    s=S[b,m]; s[0]+=1; s[1]+=v[0]; s[2]+=v[1]; s[3]+=v[1]>0; s[4]+=v[2]; s[5]+=v[3]
for k,s in S.items(): print(k,'agents',s[0],'messages with a wait',s[1],'with two or more',s[2],'agents that did it',s[3],'calls a message',round(s[5]/max(1,s[4]),2))
for k,v in A.items():
    if v[1]: print(k,v)
