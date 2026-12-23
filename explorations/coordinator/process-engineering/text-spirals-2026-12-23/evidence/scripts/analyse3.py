# Question 4: what an exact match, a fuzzy match and only a reader find, on the remarks tied by hand.
import collections,bisect
from analyse import rows,spans,msgs,found,num
C={d:{e['n']:e for e in E if e['k']=='C'} for d,E in spans.items()}
tied=[r for r in rows if r['tts']]; print('remarks',len(rows),'tied to a chat text',len(tied),'| not tied:',collections.Counter(r['to'] if not r['to'].startswith('C') else 'C' for r in rows if not r['tts']))
q=lambda r: [x for x in found[f"{r['day']} H{r['n']}"]['quotes'] if x['ts']]
ex=[r for r in tied if r['how']=='quote' and q(r)]; same=sum(any(x['ts']==r['tts'] for x in q(r)) for r in ex)
print('coded as a quote',sum(r['how']=='quote' for r in tied),'| exact match finds a source',len(ex),'| the same text as the reader',same)
bad=[(r['day'][5:],r['h'],r['to'],r['tts'][11:16],[x['ts'][11:16] for x in q(r)]) for r in ex if not any(x['ts']==r['tts'] for x in q(r))]; print('  differs',bad[:12])
# remarks beside a quote in the same message, on the same text as the quote
ride=[r for r in tied if r['how']!='quote' and any(x['ts']==r['tts'] for x in q(r))]; print('remarks without a quote whose message quotes the same text',len(ride))
rest=[r for r in tied if not any(x['ts']==r['tts'] for x in q(r))]; print('left for the fuzzy match or a reader',len(rest),collections.Counter(r['how'] for r in rest))
def newest(r):
    T=[e['ts'] for e in C[r['day']].values() if e['ts']<r['ts'] and e.get('final') and len(e['x'])>120]; return T[-1] if T else None
for name,S in [('all',rest),('surely tied (2 or 3)',[r for r in rest if r['sure']>=2]),('near, inexact words',[r for r in rest if r['how']=='near']),('only refers',[r for r in rest if r['how']=='refers']),('newest text',[r for r in rest if r['back']==0]),('1 back',[r for r in rest if r['back']==1]),('2 or more back',[r for r in rest if (r['back'] or 0)>=2])]:
    f=[(r,found[f"{r['day']} H{r['n']}"]['fuzzy']) for r in S]; n=len(S)
    t1=sum(bool(z) and z[0]['ts']==r['tts'] for r,z in f); t3=sum(any(y['ts']==r['tts'] for y in z) for r,z in f); nw=sum(newest(r)==r['tts'] for r in S)
    print(f"  {name}: {n} | fuzzy first {t1} ({100*t1//max(1,n)} %), among three {t3} ({100*t3//max(1,n)} %) | simply the newest text {nw} ({100*nw//max(1,n)} %)")
# can the fuzzy match tell that a dictated message looks back?
M=[k for k in msgs if not found[f'{k[0]} H{k[1]}']['quotes'] and found[f'{k[0]} H{k[1]}']['fuzzy'] and any(r['tts'] for r in msgs[k])]
for lim in (20,35,50,80):
    c=collections.Counter()
    for k in M:
        z=found[f'{k[0]} H{k[1]}']['fuzzy']; truth=max(r['back'] for r in msgs[k] if r['back'] is not None)>=1; hit=z[0]['v']>=lim and z[0]['back']>=1
        right=any(z[0]['ts']==r['tts'] for r in msgs[k]); c[truth,hit]+=1; c['right',hit]+=right
    print('  messages without a quote',len(M),'score at least',lim,'| look back',c[True,True]+c[True,False],'flagged of them',c[True,True],'| flagged wrongly',c[False,True],'| flagged and the text is right',c['right',True])
Q=[k for k in msgs if found[f'{k[0]} H{k[1]}']['quotes']]; print('messages with a quote',len(Q),'of',len(msgs),'; looking back 1 or more: with quote',sum(max([r['back'] or 0 for r in msgs[k]])>=1 for k in Q),'without',sum(max([r['back'] or 0 for r in msgs[k]])>=1 for k in msgs if k not in Q))
