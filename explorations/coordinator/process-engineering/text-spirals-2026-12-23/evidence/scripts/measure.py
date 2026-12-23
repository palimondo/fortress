# Measures from the coded lines and the spans: distances, returns to one text, texts never taken up, backlog under the passage answered.
# Usage: python3 -I measure.py [day]
import json,re,glob,collections,statistics as st,bisect,sys,pickle
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'; NOT={('2026-10-22',47),('2026-10-22',49),('2026-10-22',51)}
found=json.load(open(D+'found.json')); num=lambda x:(lambda m:int(m.group(1)) if m else None)(re.match(r'\D*(\d+)',str(x)))
ev=pickle.load(open('/tmp/claude-0/s/942566632896/scratchpad/wall-of-text/ev.pkl','rb'))
def load():
    rows=[]; spans={}
    for f in sorted(glob.glob(D+'spans/*.json')):
        day=f[-15:-5]; E=json.load(open(f)); spans[day]=E
        C={e['n']:e for e in E if e['k']=='C'}; H={e['n']:e for e in E if e['k']=='H'}
        Ht=[H[n]['ts'] for n in sorted(H) if (day,n) not in NOT]
        prev=[(e['ts'],len(e['text'])) for e in ev if e['k']=='A' and e['ts'] and e['ts'][:10]<=day and e['ts']<E[0]['ts']]
        try: L=[json.loads(l) for l in open(D+f'coded/{day}.jsonl')]
        except FileNotFoundError: continue
        for d in L:
            n=num(d['h']); 
            if n not in H or (day,n) in NOT: continue
            h=H[n]; r=dict(d,day=day,n=n,ts=h['ts'],len=len(h['x'])); t=d['to']; tts=None
            if re.match(r'C\d+$',t) and num(t) in C: tts=C[num(t)]['ts']; r['tl']=len(C[num(t)]['x'])
            elif d['how']=='quote' or t=='before':
                q=[x for x in found[f'{day} H{n}']['quotes'] if x['ts']]
                if q: tts=q[0]['ts']; r['tl']=None
            r['tts']=tts
            if tts:
                r['back']=bisect.bisect_left(Ht,h['ts'])-bisect.bisect_right(Ht,tts) if tts>=E[0]['ts'] else next((x['back'] for x in found[f'{day} H{n}']['quotes'] if x['ts']==tts),None)
                below=[len(c['x']) for c in C.values() if tts<c['ts']<h['ts'] and len(c['x'])>60]
                if tts<E[0]['ts']: below+= [l for a,l in prev if a>tts and l>60]
                r['below']=sum(below)
            else: r['back']=None; r['below']=None
            g=[num(x) for x in d['got'] if num(x) in C]; r['glen']=sum(len(C[x]['x']) for x in g); r['gn']=len(g); r['first']=min((C[x]['ts'] for x in g),default=None)
            rows.append(r)
    return rows,spans
if __name__=='__main__':
    rows,spans=load(); days=sorted({r['day'] for r in rows})
    for day in days:
        R=[r for r in rows if r['day']==day]; E=spans[day]; C=[e for e in E if e['k']=='C']; b=[r['back'] for r in R if r['back'] is not None]
        big=[c for c in C if len(c['x'])>400]; tk=collections.defaultdict(set)
        for r in R:
            if r['tts']: tk[r['tts']].add(r['n'])
        never=[c for c in big if c['ts'] not in tk]
        print('\n##',day,'messages',len({r['n'] for r in R}),'remarks',len(R),'| tied to a text',len(b),'back 0/1/2/3+:',sum(x==0 for x in b),sum(x==1 for x in b),sum(x==2 for x in b),sum(x>=3 for x in b),'max',max(b))
        print('  how',dict(collections.Counter(r['how'] for r in R)),'| when',dict(collections.Counter(r['when'] for r in R)))
        gl=[r['glen'] for r in R if r['gn']]; print('  reply median',st.median(gl),'over 1000:',sum(g>1000 for g in gl),'of',len(gl),'| no reply',sum(not r['gn'] for r in R),'| opened',sum(bool(r['opened']) for r in R),'| work',sum(bool(r['work']) for r in R))
        print('  my texts over 400:',len(big),'K',sum(len(c['x']) for c in big)//1000,'| never taken up',len(never),'K',sum(len(c['x']) for c in never)//1000,'| answered in 2+ messages:',sum(len(s)>1 for s in tk.values()),'3+:',sum(len(s)>2 for s in tk.values()),'most',max(len(s) for s in tk.values()))
        print('  stale',sum(bool(r['stale'] and r['stale']!='?') for r in R),'overturns',sum(bool(r['overturns']) for r in R),'again',sum(bool(r['again']) for r in R),'moots',sum(bool(r['moots']) for r in R))
        bl={}
        for r in R:
            if r['below'] is not None: bl[r['n']]=max(bl.get(r['n'],0),r['below'])
        print('  text below the passage, K, by message:',' '.join(f"{n}:{v/1000:.0f}" for n,v in sorted(bl.items())))
