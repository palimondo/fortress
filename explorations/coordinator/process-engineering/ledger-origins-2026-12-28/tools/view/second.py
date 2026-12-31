"""What the second reader of the report counted beside it, 29 December 2026 (SUMMARY.md, "What a second reader doubts"): second.py, after klass.py, times.py and c2.py"""
from klass import *
import datetime as dt, packet
T=[t for t in pickle.load(open(HERE+'/times.pkl','rb')) if t[4]]; M=[t for t in T if t[1]['how']=='missed']
rung=lambda n:(O[n][0],O[n][1].strip('~')); on_list=lambda n,c:any(c[:7]==y['commit'][:7] for y in W.get(n,[])); op=lambda X:{t[0] for t in X if t[0] in opens}
E=packet.every('rows-evidence.jsonl.gz'); when=lambda s:dt.datetime.fromisoformat(s[:19])
print('--- The third constraint: who wrote the rows that a table of forms would have stopped')
E11={('29','C'),('32','N'),('29','N'),('29b','A'),('33b','G'),('13','N'),('29','F'),('39b','W'),('17','A'),('39b','N'),('17','L')}
F=[n for n in ESC if CL[n] in FORMS and n in opens]; late=[n for n in F if O[n][0] in B]
print('open',len(F),'| written before climb batch 11',len(F)-len(late),'| since then',len(late),'by',len({rung(n) for n in late}),'of',len(RUNGS),'rungs | by the eleven rungs',sum(rung(n) in E11 for n in late))
print('--- The rows worked beside: by a change in the method, or only by a text that took the row up')
A=op(T); L=op([t for t in T if on_list(t[0],t[1]['commit'])])|op(M); print('open rows',len(A),'| missed, or by a change on the list of the script',len(L),'| only kept, by a change that a judge added',len(A-L))
print('kept by a commit within twelve hours of the filing, so mostly by the batch that found the gap',sum(t[1]['how']=='kept' and (when(t[3][1])-when(E[t[0]]['transcript']['filed_at'])).total_seconds()<12*3600 for t in T))
print('--- The missed ones: whether the row, as it stood then, cites a file of the change; and whether the record of the batch names the row')
OUTSIDE={'749ec523e0':'13','ff015972e5':'42','f54c946765':'44','7f970db527':'44','fd49387e8b':None}   # landed by no rung: 13b, the repairs of 42c and 44b, and a commit of 15 December
cites=0; named=[]; have=0
for n,x,e,i,r in M:
    H=i[0]; p=git('log','-1','--format=%P',H).split()[0]
    fs={os.path.basename(f) for f in git('diff','--name-only',p,H).split() if not f.startswith('explorations')}
    row=re.search(r'^\| (?:R-)?%d \|.*$'%n,git('show',p+':explorations/fortress-gap-ledger.md'),re.M); cites+=any(re.search(r'\b'+re.escape(f)+r'\b',row[0]) for f in fs)
    b=OUTSIDE[H[:10]] if H[:10] in OUTSIDE else None if r[0]=='early' else re.match(r'\d+',r[0])[0]
    if not b: continue
    have+=1; rec=[f for f in git('ls-tree','-r','--name-only',H,'explorations/coordinator/').split('\n') if re.search(r'/CLIMB-BATCH-%s(\D.*)?\.md$'%b,f)]
    if any(re.search(r'\bR-%d\b'%n+(r'|\brows?\b[^.]{0,80}\b%d\b'%n if int(b)<30 else ''),git('show',H+':'+f)) for f in rec): named.append(f'R-{n} ({r[0]}/{r[1].strip("~")})')
print('missed',len(M),'| cite a file of the change',cites,'| of',have,'with a record of their batch, the record names the row',len(named),named); print('landed by no rung',[(f'R-{t[0]}',t[3][0][:10]) for t in M if t[3][0][:10] in OUTSIDE])
print('--- The rates by lines, and without the batches that mostly moved code')
def rate(bs): k=count([x for x in faults if x['batch'] in bs]); r,l=(sum(size[b][j] for b in bs) for j in (0,1)); return f'{k/r:.2f} a rung, {1000*k/l:.2f} a 1,000 lines ({r} rungs, {l} lines)'
last=B[B.index('38'):]; print('our own faults, 38 to 46:',rate(last),'| without 46:',rate([b for b in last if b!='46']),'| without 44 and 46:',rate([b for b in last if b not in ('44','46')]))
for a,z in (('11','26'),('27','37b'),('38','46')):
    bs=B[B.index(a):B.index(z)+1]; t={order.index(b) for b in bs}; inn=lambda n: opened.get(n) in t; x=rows(share(lambda n: theirs(n) and who.get(n)=='skeptic',inn),inn); l=sum(size[b][1] for b in bs); print(f"bugs of the team's that a skeptic finds, {a} to {z}: for 1,000 lines",[round(1000*y/l,2) for y in x])
print('--- The size of the rungs: bugs in behaviour that the checks found, and those seen later')
for a,z in (('11','26'),('27','37b'),('38','46')):
    for lo,hi in ((0,60),(61,150),(151,400),(401,10**6)):
        R=[r for r in RUNGS if B.index(a)<=B.index(r['batch'])<=B.index(z) and lo<=int(r['java_scala_lines'])+int(r['fortress_lines'])<=hi]; ids={(r['batch'],r['rung']) for r in R}; l=sum(int(r['java_scala_lines'])+int(r['fortress_lines']) for r in R)
        c=sum((x['batch'],x['rung']) in ids and x['weight'] in ('wrong','dies','refuses','accepts') for x in faults); s=sum(wt(n) for n in ESC if rung(n) in ids)
        print(f'{a} to {z}, {lo} to {hi} lines: {len(R)} rungs, found {c/len(R):.2f} a rung, seen later {s/len(R):.2f} a rung and {1000*s/l:.1f} a 1,000 lines, found of both {100*c/(c+s):.0f} %')
print('--- The rows that nobody has planned')
P=open(REPO+'/explorations/coordinator/PLAN.md').read(); un=[n for n in OPEN if V[n].get('open_because')=='unplanned']; print('unplanned',len(un),'| of them named in PLAN.md',[f'R-{n}' for n in un if re.search(r'\bR-%d\b'%n,P)])
print('--- The twenty rows judged anew, before their answers were opened')
D=[json.loads(l) for l in open(J+'/checker-opus-1.jsonl')]; a=lambda r: {x['commit'][:7]:x['how'] for x in r.get('beside',[])}
print('another verdict',[f"R-{r['n']}" for r in D if verdict(r)!=verdict(V[r['n']])],'of',len(D),'| on the listed commits another answer',[(f"R-{r['n']}",c,h,a(V[r['n']])[c]) for r in D for c,h in a(r).items() if a(V[r['n']])[c]!=h],'of',sum(len(a(r)) for r in D))
for k in ('check','open_because','leftover'): X=[r for r in D if r.get(k) is not None]; print('another',k,[(f"R-{r['n']}",r[k],V[r['n']].get(k)) for r in X if r[k]!=V[r['n']].get(k)],'of',len(X))
