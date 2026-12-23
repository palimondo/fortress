# Third part: how a stretch starts and what the two other days have in its place.
import collections,statistics as st
from datetime import datetime
from analyse import rows,spans,msgs,ST,num,NOT,med,stretch
P=lambda s: datetime.fromisoformat(s.replace('Z','+00:00'))
C={d:[e for e in E if e['k']=='C'] for d,E in spans.items()}
got={(r['day'],num(x)) for r in rows for x in r['got'] if num(x)}
print('day or stretch | hours | messages | texts over 400: K, of them unasked: n K | median K below the passage | messages that answer the newest long text | reply median | one-subject: share of messages with one remark')
def line(name,d,a,b):
    T=[e for e in C[d] if a<=e['ts'][11:16]<b and len(e['x'])>400]; un=[e for e in T if (d,e['n']) not in got]
    M=[k for k in msgs if k[0]==d and a<=msgs[k][0]['ts'][11:16]<b]; bl=[max(r['below'] or 0 for r in msgs[k] if r['below'] is not None) for k in M if any(r['below'] is not None for r in msgs[k])]
    b0=[k for k in M if any(r['back'] is not None for r in msgs[k])]; z=sum(all((r['back'] or 0)==0 for r in msgs[k] if r['back'] is not None) for k in b0)
    print(f"{name:34}| {len(M)} | {sum(len(e['x']) for e in T)//1000}K, {len(un)} {sum(len(e['x']) for e in un)//1000}K ({100*sum(len(e['x']) for e in un)//max(1,sum(len(e['x']) for e in T))} %) | {st.median(bl)/1000 if bl else 0:.1f} | {100*z//max(1,len(b0))} % | {med([r['glen'] for k in M for r in msgs[k] if r['gn']])} | {100*sum(len(msgs[k])==1 for k in M)//max(1,len(M))} %")
for d in spans: line(d,d,'00:00','24:00')
for d,s,a,b in ST:
    if s=='R': line(d[5:]+' R '+a+'-'+b,d,a,b)
print('\nmessages drawn by a text that ends a turn, by length, in stretches and outside')
on=collections.defaultdict(set)
for r in rows:
    if r['tts']: on[r['tts']].add((r['day'],r['n']))
for s in ('R','U','-','all'):
    o=[]
    for lo,hi in [(300,700),(700,1400),(1400,2100),(2100,3500),(3500,10**6)]:
        T=[e for d in C for e in C[d] if e.get('final') and lo<len(e['x'])<=hi and (s=='all' or stretch(d,e['ts'])==s)]; o.append(f"{lo}: {sum(len(on[e['ts']]) for e in T)/max(1,len(T)):.2f} ({len(T)})")
    print('  ',s,' | '.join(o))
print('\nfirst seconds: time from a text to the remark on it, minutes, median, newest text / looking back')
for s in 'RU-':
    a=[(P(r['ts'])-P(r['tts'])).total_seconds()/60 for r in rows if r['tts'] and r['back']==0 and r['st']==s]; b=[(P(r['ts'])-P(r['tts'])).total_seconds()/60 for r in rows if r['tts'] and (r['back'] or 0)>=2 and r['st']==s]; print('  ',s,round(st.median(a)),round(st.median(b)) if b else '-')
print('\nwork started per message by stretch, and asks open'); 
