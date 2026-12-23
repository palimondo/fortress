import json,random,subprocess
from measure import load
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
rows,_=load(); L=[(r['day'][5:]+' '+str(r['h']),r) for r in rows]
f=lambda k,r: json.dumps(dict(id=k,says=r['says'],does=r['does'],needs=r['needs'],when=r['when'],enough=r['enough']),ensure_ascii=False)
random.seed(7); S=random.sample([x for x in L if x[1]['day']!='2026-12-23'],66)
open(D+'sample.txt','w').write('\n'.join(f"{k} | {r['says']} | {r['does']} | {r['needs']}/{r['when']} | {r['enough']}" for k,r in S))
json.dump([k for k,_ in S],open(D+'sample.json','w'))
n=0; size=215
for i in range(0,len(L),size):
    n+=1; part=L[i:i+size]
    open(D+f'prompts/kinds{n}.txt','w').write(f"""Below are coded remarks of a person, the curator, who directs a project by chat, to the AI session that answers them, the coordinator. Give each remark a kind and what would have served.

{open(D+'KINDS.md').read()}
Answer with one line for each remark, in order, and nothing else: the id, a tab, the kind, a tab, serve. Use only the words above.

"""+'\n'.join(f(k,r) for k,r in part)+'\n')
print(len(L),n)
