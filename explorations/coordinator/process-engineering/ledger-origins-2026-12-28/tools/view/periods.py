from base import *
sk=json.load(open(HERE+'/sk.json'))
G4=[('11-26',B[0:B.index('26')+1]),('27-37b',B[B.index('27'):B.index('37b')+1]),('38-42c',B[B.index('38'):B.index('42c')+1]),('42d-46',['42d','43','44','44b','45','46'])]
P={(r['batch'],r['rung']):int(r['patch']) for r in RUNGS}
fl={}
for l in open(S+'/evidence/flow.txt'):
    m=re.match(r'batch (\w+)\s+\S+\s+opened\s+(\d+)\s+fixed\s+(\d+)',l)
    if m: fl[m[1]]=(int(m[2]),int(m[3]))
beh=('wrong','dies','refuses','accepts')
for nm,bs in G4:
    for p in (None,0,1):
        rr=[r for r in RUNGS if r['batch'] in bs and (p is None or int(r['patch'])==p)]; L=sum(int(r['java_scala_lines'])+int(r['fortress_lines']) for r in rr)
        c=sum(1 for o in sk if o['rung'] and o['rung'][0] in bs and (p is None or o['rung'][2]==p) and o['k']=='fix' and o['code'])
        f=[x for x in faults if x['batch'] in bs and x['weight'] in beh and (p is None or x['rung'] and P[x['batch'],x['rung']]==p)]
        print(nm,{None:'all',0:'own',1:'patched'}[p],'rungs',len(rr),'lines',L,'| fix commits',c,'%.2f a rung, %.1f per 1000'%(c/len(rr),1000*c/L),'| behaviour faults',len(f),'%.2f, %.1f'%(len(f)/len(rr),1000*len(f)/L), '| rows fixed',sum(fl[b][1] for b in bs) if p is None else '')
