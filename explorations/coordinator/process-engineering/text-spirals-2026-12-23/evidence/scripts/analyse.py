# The counts of the report, from the coded lines (coded/), their kinds (kinds.json), the finder (found.json) and the spans.
import json,collections,statistics as st,re,sys
sys.path.insert(0,'/tmp/claude-0/s/942566632896/scratchpad/spiral-study')
from measure import load,num,NOT
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
rows,spans=load(); K=json.load(open(D+'kinds.json')); found=json.load(open(D+'found.json'))
for r in rows: r['kind'],r['serve']=K[r['day'][5:]+' '+str(r['h'])]
# stretches in which the curator reads back (R) or both circle around one thing that is not understood (U), set by hand from the notes and the text
ST=[('2026-08-21','R','17:00','24:00'),('2026-09-20','R','07:10','15:34'),('2026-09-20','U','23:25','24:00'),('2026-10-12','U','13:05','13:22'),('2026-10-12','U','16:04','17:08'),('2026-10-12','R','21:00','21:10'),
('2026-10-16','U','11:49','12:27'),('2026-10-16','R','19:40','20:18'),('2026-10-20','U','05:50','06:01'),('2026-10-20','U','13:05','17:24'),('2026-10-22','U','14:54','16:29'),('2026-10-22','R','23:45','23:56'),
('2026-12-08','R','07:08','08:29'),('2026-12-08','R','20:55','22:42'),('2026-12-14','R','08:23','14:13'),('2026-12-14','R','16:20','17:16'),('2026-12-14','U','17:16','18:58'),('2026-12-14','R','19:05','19:12'),('2026-12-23','R','03:28','05:13'),('2026-12-23','R','07:28','08:51')]
def stretch(d,ts): return next((s for x,s,a,b in ST if x==d and a<=ts[11:16]<b),'-')
for r in rows: r['st']=stretch(r['day'],r['ts'])
O=['none','hold','act','brief','talk']; msgs=collections.defaultdict(list)
for r in rows: msgs[r['day'],r['n']].append(r)
def med(x): return round(st.median(x)) if x else None
if __name__=='__main__':
    print('remarks',len(rows),'messages',len(msgs)); print('by stretch',collections.Counter(r['st'] for r in rows))
    print('\nKIND  n | serve none hold act brief talk | median reply | share with a reply over 1000 | in R, U, other')
    for k,n in collections.Counter(r['kind'] for r in rows).most_common():
        R=[r for r in rows if r['kind']==k]; s=collections.Counter(r['serve'] for r in R); g=[r['glen'] for r in R if r['gn']]; w=collections.Counter(r['st'] for r in R)
        print(f"{k:8}{n:4} | {' '.join(str(s[o]).rjust(3) for o in O)} | {med(g)} | {sum(x>1000 for x in g)*100//max(1,len(g))} % | {w['R']} {w['U']} {w['-']}")
    print('\nserve by stretch'); 
    for s in 'RU-': c=collections.Counter(r['serve'] for r in rows if r['st']==s); t=sum(c.values()); print(s,t,{o:f'{c[o]} ({100*c[o]//t} %)' for o in O},'median reply',{o:med([r['glen'] for r in rows if r['st']==s and r['serve']==o and r['gn']]) for o in O})
    # the text that was needed, each reply counted once, by its most demanding remark
    need=dict(none=0,hold=100,act=200,brief=500); 
    for s in 'RU-':
        a=b=n=0; seen=set()
        for (d,h),R in msgs.items():
            if R[0]['st']!=s: continue
            for x in {x for r in R for x in r['got']}:
                if (d,x) in seen: continue
                seen.add((d,x)); C={e['n']:e for e in spans[d] if e['k']=='C'}; L=len(C[num(x)]['x']) if num(x) in C else 0
                m=max((r['serve'] for r in R if x in r['got']),key=O.index); a+=L; b+=min(L,need.get(m,L)); n+=1
        print('stretch',s,'replies',n,'K sent',a//1000,'K that would have served',b//1000)
    # returning to one text
    by=collections.defaultdict(set)
    for r in rows:
        if r['tts']: by[r['tts']].add((r['day'],r['n']))
    c=collections.Counter(len(v) for v in by.values()); print('\ntexts answered, by the number of messages that answer them',sorted(c.items()))
    for s in 'RU-':
        rel=collections.Counter(); 
        for d in spans:
            prev=None
            for n in sorted({h for (x,h) in msgs if x==d}):
                R=msgs[d,n]; t=[r['tts'] for r in R if r['tts']]
                if t:
                    if R[0]['st']==s and prev: rel['same text' if t[0]==prev else 'further down' if t[0]>prev else 'back up']+=1
                    prev=t[-1]
        print(' ',s,'relation to the text of the message before',dict(rel))
    # taken up
    ans=set(by); 
    for name,cond in [('replies to a remark on the newest text',lambda r:r['back']==0),('to a text 1 back',lambda r:r['back']==1),('to a text 2 or more back',lambda r:(r['back'] or 0)>=2)]:
        S=set()
        for r in rows:
            if cond(r):
                C={e['n']:e for e in spans[r['day']] if e['k']=='C'}
                for x in r['got']:
                    if num(x) in C and len(C[num(x)]['x'])>400: S.add(C[num(x)]['ts'])
        print(name,'over 400 characters:',len(S),'taken up',sum(t in ans for t in S),f'{100*sum(t in ans for t in S)//max(1,len(S))} %')
    T=[e for d in spans for e in spans[d] if e['k']=='C' and len(e['x'])>400]; 
    for lo,hi in [(400,1000),(1000,2000),(2000,3500),(3500,99999)]:
        x=[e for e in T if lo<len(e['x'])<=hi]; print(f'texts {lo}-{hi}',len(x),'taken up',sum(e['ts'] in ans for e in x)*100//len(x),'%')
    print('\nstale',sum(bool(r['stale'] and r['stale']!='?') for r in rows),'by stretch',collections.Counter(r['st'] for r in rows if r['stale'] and r['stale']!='?'),'by back',collections.Counter(min(r['back'],3) if r['back'] is not None else None for r in rows if r['stale'] and r['stale']!='?'))
    print('again',sum(bool(r['again']) for r in rows),collections.Counter(r['st'] for r in rows if r['again'])); print('opened',{s:f"{sum(bool(r['opened']) for r in rows if r['st']==s)*100//sum(r['st']==s for r in rows)} %" for s in 'RU-'},'work',{s:f"{sum(bool(r['work']) for r in rows if r['st']==s)*100//sum(r['st']==s for r in rows)} %" for s in 'RU-'})
