# Second part: what the length of a reply brings about, the pace in the stretches, corrections that rested on work, and the sign of the distance.
import collections,statistics as st,re,json
from datetime import datetime
from analyse import rows,spans,msgs,ST,O,med,found,num,NOT
P=lambda s: datetime.fromisoformat(s.replace('Z','+00:00'))
C={d:{e['n']:e for e in E if e['k']=='C'} for d,E in spans.items()}
on=collections.defaultdict(list)
for r in rows:
    if r['tts']: on[r['tts']].append(r)
print('remarks drawn by a text that ends a turn, by its length: texts, remarks a text, share of remarks that are lost/correct/conduct')
for lo,hi in [(60,300),(300,700),(700,1200),(1200,2000),(2000,3500),(3500,10**6)]:
    T=[e for d in C for e in C[d].values() if e.get('final') and lo<len(e['x'])<=hi]; R=[r for e in T for r in on[e['ts']]]
    bad=[r for r in R if r['kind'] in('lost','correct','conduct','stop')]
    print(f'  {lo}-{hi}: {len(T)} texts, {len(R)/len(T):.2f} remarks each, {len(R)/sum(len(e["x"]) for e in T)*1000:.2f} for 1000 characters, trouble {100*len(bad)//max(1,len(R))} %')
print('\npace in the stretches: hours, my K characters an hour, the curator\'s messages an hour, text below the passage at start, peak and end (K)')
for d,s,a,b in ST:
    H=[e for e in spans[d] if e['k']=='H' and a<=e['ts'][11:16]<b and (d,e['n']) not in NOT]
    if len(H)<2: continue
    t0,t1=H[0]['ts'],H[-1]['ts']; h=(P(t1)-P(t0)).total_seconds()/3600
    k=sum(len(e['x']) for e in C[d].values() if t0<e['ts']<=t1 and len(e['x'])>60); hk=sum(len(e['x']) for e in H)
    bl=[max([r['below'] for r in msgs[d,e['n']] if r['below'] is not None],default=None) for e in H if (d,e['n']) in msgs]; bl=[x for x in bl if x is not None]
    print(f"  {d} {s} {a}-{b} {h:.1f} h, {k/h/1000:.0f} K/h, {len(H)/h:.0f} msgs/h, sent {k//1000}K, his {hk//1000}K | below {bl[0]//1000 if bl else '-'} peak {max(bl)//1000 if bl else '-'} end {bl[-1]//1000 if bl else '-'}")
print('\nremarks two or more back, in reading-back stretches:',len(X:=[r for r in rows if r['st']=='R' and (r['back'] or 0)>=2]),'already answered below:',sum(bool(r['stale'] and r['stale']!='?') for r in X))
A=[r for r in rows if (r['back'] or 0)>=2]; print('all days, two or more back',len(A),'already answered below',sum(bool(r['stale'] and r['stale']!='?') for r in A),'serve',collections.Counter(r['serve'] for r in A))
W=re.compile(r'brief|commit|landed|pushed|PLAN|record|worker|script|skill|POSITIONS|note|draft|edit|probe|launch|page|agent|merge|gate|batch|rung',re.I)
ov=[r for r in rows if r['overturns']]; ow=[r for r in ov if W.search(r['overturns'])]
print('\noverturns something',len(ov),'| names work, a file or a brief that rested on it',len(ow),collections.Counter(r['st'] for r in ow),collections.Counter(r['kind'] for r in ow).most_common(6))
# the sign: the distance of the farthest found quote of a message
print('\nthe sign "two or more of the curator\'s own messages in between", on messages with a found quote')
def qd(k,ds):
    q=[x['back'] for x in found[k]['quotes'] if x['ts']]; return max(q) if q else None
tot=collections.Counter(); 
for lim in (1,2,3):
    fire=[(d,n) for (d,n) in msgs if (b:=qd(f'{d} H{n}',0)) is not None and b>=lim]
    inR=[x for x in fire if msgs[x][0]['st']=='R']; top=collections.Counter(max((r['serve'] for r in msgs[x]),key=O.index) for x in fire); anyact=sum(any(r['serve'] in('act','brief','talk') for r in msgs[x]) for x in fire)
    R=[x for x in msgs if msgs[x][0]['st']=='R']
    print(f'  limit {lim}: fires on {len(fire)} of {len(msgs)} messages, in a reading-back stretch {len(inR)}, outside {len(fire)-len(inR)}; of the {len(R)} messages in such stretches it sees {len(inR)}; most demanding need {dict(top)}')
    print('     by day',{d[5:]:(sum(x[0]==d for x in inR),sum(x[0]==d for x in fire if x not in inR)) for d in spans})
rd={x:max([r['back'] for r in msgs[x] if r['back'] is not None],default=None) for x in msgs}
f=[x for x in msgs if (rd[x] or 0)>=2]; print('  the same sign when a reader ties every remark, limit 2: messages',len(f),'in stretches',sum(msgs[x][0]['st']=='R' for x in f),'outside',sum(msgs[x][0]['st']!='R' for x in f), 'by U',sum(msgs[x][0]['st']=='U' for x in f))
run=[]; order={d:sorted(n for (x,n) in msgs if x==d) for d in spans}
for d,ns in order.items():
    for i,n in enumerate(ns):
        w=[qd(f'{d} H{m}',0) for m in ns[max(0,i-3):i+1]]; w=[x for x in w if x is not None and x>=1]
        if len(w)>=2 and (qd(f'{d} H{n}',0) or 0)>=1: run.append((d,n))
print('  two quotes at 1 or more within four messages: fires',len(run),'in stretches',sum(msgs[x][0]['st']=='R' for x in run))
