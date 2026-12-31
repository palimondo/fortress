import re,collections,random
from tab import *
from ctx import isrec
from ctx2 import SKIP
def op(k): return CO[k]['line'].find('**',CO[k]['line'].find('**')+2)+2
def cls(k,n):
    L=len(CO[k]['line']); o=op(k)
    if n<=o+60: return 'opening'
    if n>=0.9*L or n>=0.9*len(CO[k]['now'] or CO[k]['line']): return 'whole'
    return 'part'
def reach(ks):
    c=collections.Counter(); up=0; onlyop=0
    for k in ks:
        for a,v in D.items():
            d=v['row']['description'] or ''
            if isrec(v) or SKIP.search(d) or v['row']['start'][:16]<=CO[k]['t']: continue
            s=[(e[2],e[4]) for e in v['ev'] if e[0]==k and e[1]=='shown']
            if not s: continue
            r={'opening':0,'part':1,'whole':2}; s.sort()
            m=max(r[cls(k,n)] for _,n in s); c[['opening','part','whole'][m]]+=1
            if cls(k,s[0][1])=='opening':
                onlyop+=1; up+= m>0
    return c,onlyop,up
random.seed(1225); S=random.sample(sorted(CO,key=lambda k:int(k[2:])),35)
print('cohort',reach(CO)); print('sample',reach(S))
sh='F-433 F-443 F-444 F-449 F-466 F-473 F-474 F-489 F-493 F-520 F-531 F-536'.split()
bg='F-456 F-510 F-508 F-475'.split()
print('shaped',reach(sh)); print('rest',reach([k for k in S if k not in sh+bg]))
U={'F-433':['a32f9a311','a77df9020'],'F-443':['a8e35864a','a2189350a'],'F-444':['ad8d1b4bd','a97edec02','a089c5f37'],'F-449':['a9b714a34','aacc0ab66'],'F-466':['aa0aeb5c3'],'F-473':['ad8d1b4bd','a7b98104f'],'F-474':['a97edec02'],'F-489':['a2238b7d6'],'F-493':['a31d22474'],'F-520':['a9e8349de','a73475ea1'],'F-531':['af9c04e39'],'F-536':['add2a9106','a829b84d3']}
for k,us in U.items():
    print(k,'opening',op(k),'line',len(CO[k]['line']),'|',[(u,D[[x for x in D if x.startswith(u)][0]]['row']['description'][:20],[e[4] for e in D[[x for x in D if x.startswith(u)][0]]['ev'] if e[0]==k and e[1]=='shown'][:4]) for u in us])
