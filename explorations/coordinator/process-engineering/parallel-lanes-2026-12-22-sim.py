# Replays the agents of a batch run at other numbers of lanes, from their transcripts: model time runs at full
# speed, commands share 4 cores, and memory above the limit kills one. Its note: parallel-lanes-2026-12-22.md.
# Usage: python3 parallel-lanes-2026-12-22-sim.py <the session's subagents/workflows folder>
import json,sys,os,re,math,collections,datetime as D
B=sys.argv[1].rstrip('/')+'/'
def T(s): return D.datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
def txt(c):
    if isinstance(c,str): return c
    return '\n'.join(x.get('text','') for x in c if isinstance(x,dict)) if isinstance(c,list) else str(c)
def load(w):
    st={}
    for l in open(B+w+'/journal.jsonl'):
        d=json.loads(l)
        if d['type']=='started':
            m=B+w+'/agent-%s.meta.json'%d['agentId']
            if os.path.exists(m): st[d['agentId']]=json.load(open(m))['description']
    out=[]
    for a,lab in st.items():
        ev=[]
        for l in open(B+w+'/agent-%s.jsonl'%a):
            d=json.loads(l)
            if 'timestamp' in d: ev.append(d)
        out.append((a,lab,ev))
    return out
def calls(ev):
    """assistant msgs and tool calls: list of dict"""
    pend={};res=[]
    for d in ev:
        m=d.get('message') or {}
        c=m.get('content')
        if not isinstance(c,list): continue
        for x in c:
            if x.get('type')=='tool_use': pend[x['id']]=dict(name=x['name'],inp=x['input'],t0=T(d['timestamp']),msg=m.get('id'))
            elif x.get('type')=='tool_result':
                p=pend.pop(x['tool_use_id'],None)
                if p: p['t1']=T(d['timestamp']); p['out']=txt(x.get('content')); p['meta']=d.get('toolUseResult'); res.append(p)
    return res,list(pend.values())

# The commands of a run, their kind and times; cores measured with `time`, memory (GB) estimated at its peak.
CORES=dict(count=1.5,distance=1.25,testQuick=1.8,testFast=2.5,testOneLibrary=1.6,testSystem=2.7,demos=1.3,s7=1.6,build=2.0,spec=1.3,other=1.3)
GB=dict(count=3.9,distance=3.9,testQuick=3.0,testFast=4.0,testOneLibrary=3.0,testSystem=3.0,demos=2.5,s7=3.0,build=1.0,spec=0.5,other=1.5)
def kind(cmd):
    c=cmd
    for k,p in (('testOneLibrary','testOneLibrary'),('testSystem','testSystem'),('testFast','ant testFast|testFast'),('testQuick','testQuick'),('demos','demos'),('distance','distance/run'),('count','checker-count/run'),('s7','suite-compiled'),('spec','testSpecData|make |pdflatex'),('build','ant compile|ant ')):
        if re.search(p,c): return k
    return 'other'
def recon(w):
    J=[]
    for a,l,ev in load(w):
        r,p=calls(ev); r=[c for c in r if c['name']=='Bash']
        r.sort(key=lambda c:c['t0'])
        end=max([c['t1'] for c in r],default=0)
        for i,c in enumerate(r):
            cmd=c['inp']['command']
            body=re.sub(r'wait_for \(\).*?\n','',cmd)
            m=re.search(r"(?:nohup|setsid)[^\n]*?(?:bash|sh) -c (['\"])(.*?)\1 *(?:>|&|<)",body,re.S)
            bg=c['inp'].get('run_in_background') or re.search(r'(nohup|setsid)',body)
            if bg:
                x=re.findall(r'>>\s*\"?([^\s\"\';&]+)',body) or re.findall(r'>\s*\"?([^\s\"\';&]+\.(?:txt|log|out))',body)
                inner=m.group(2) if m else body
                x=[y for y in x if '/dev/null' not in y]
                if not x: J.append((c['t0'],c['t0']+120,l,kind(inner),'?')); continue
                b=x[-1].split('/')[-1]; b2=re.sub(r'\$\{?\w+\}?','',b)
                e=None
                for d in r[i+1:]:
                    if b2 in d['inp']['command'] and re.search(r'EXIT=\d',d['out'] or ''): e=d['t1'];break
                if e is None: 
                    J.append((c['t0'],None,l,kind(inner),b)); continue
                J.append((c['t0'],e,l,kind(inner),b))
            elif c['t1']-c['t0']>=8 and not re.search(r'wait_for|sleep \d',cmd) and re.search(r'\bant\b|junit\.sh|harness-one|bin/fortress|run\.sh|\bjava\b',cmd):
                J.append((c['t0'],c['t1'],l,kind(body) if re.search('ant |run.sh',body) else 'other','fg'))
    return J

TICK=10; LIMIT=13.35
def traces(w,want,merge=False):
    J=recon(w); A=load(w); cut=T('2026-12-21T00:56:00Z')
    span=[]
    for a,l,ev in A:
        am=[T(d['timestamp']) for d in ev if d['type']=='assistant']
        r,_=calls(ev)
        if am and r: span.append((l,am[0],max(T(d['timestamp']) for d in ev),r))
    def at(t): return [j for j in J if j[1] and j[1]-j[0]>15 and j[0]<=t<min(j[1],j[0]+4000)]
    cache={}
    def dem(t):
        if t not in cache: cache[t]=at(t)
        return cache[t]
    out=[]
    for l,s,e,r in span:
        if not re.match(want,l): continue
        W=sorted((c['t0'],c['t1']) for c in r if c['t1']-c['t0']>=8 and c['name']=='Bash')
        tr=[]; t=s-s%TICK
        while t<e:
            js=dem(t); mine=[j for j in js if j[2]==l]; D=sum(CORES[j[3]] for j in js)
            waiting=any(x<=t<y for x,y in W)
            c=sum(CORES[j[3]] for j in mine); g=sum(GB[j[3]] for j in mine)
            # unloaded work this tick holds: a tick waiting on commands progressed at min(1,4/D)
            if waiting and not mine: c,g,D=1.3,1.5,D+1.3
            blocked=waiting
            tr.append((min(1,4/D) if blocked and D>4 else 1.0,c,g,blocked)); t+=TICK
        out.append((l,s,e,tr))
    return out
def pover(gs):
    m=1.0+sum(.575*g for g in gs); v=sum((.245*g)**2 for g in gs)
    if sum(gs)+1<=LIMIT: return 0.0
    return .5*math.erfc((LIMIT-m)/math.sqrt(2*v)) if v else 0.0
RATE=[None]
def sim(tr,lanes,scale=1.0,gate=False,kills=False,seed=0,order=None):
    import random; R=random.Random(seed); K=8.3*TICK/3600; BACK=48
    q=list(order or range(len(tr))); run=[]; t=0; over=busy=n=nk=0; P=[0.0]
    need=lambda i,k:tr[i][3][k][0]*(scale if tr[i][3][k][3] else 1)
    while q or run:
        while q and len(run)<lanes: i=q.pop(0); run.append([i,0,need(i,0)])
        D=G=0; stall=set()
        for i,k,_ in run:
            _,c,g,b=tr[i][3][k]
            if gate and b and G+g>LIMIT and G>0: stall.add(i); continue
            D+=c; G+=g
        rate=min(1,4/D) if D else 1
        ov=G>LIMIT; over+=ov; busy+=min(4,D); n+=1; victim=None
        if kills=='soft':
            po=pover([tr[i][3][k][2] for i,k,_ in run]); P[0]+=po; h=(RATE[0] or 0)*po*TICK/3600
        else: h=K if ov else 0
        if kills and R.random()<h:
            victim=max(run,key=lambda x:tr[x[0]][3][x[1]][2])[0]; nk+=1
        new=[]
        for i,k,left in run:
            if i==victim: k=max(0,k-BACK); new.append([i,k,need(i,k)]); continue
            p=0 if i in stall else rate if tr[i][3][k][3] else 1.0
            while p>0 and k<len(tr[i][3]):
                if left>p+1e-9: left-=p; p=0
                else:
                    p-=left; k+=1
                    if k<len(tr[i][3]): left=need(i,k)
            if k<len(tr[i][3]): new.append([i,k,left])
        run=new; t+=TICK
    return t/60,over/n,busy/n,nk,P[0]/n
if __name__=='__main__':
    import statistics as S
    # calibrate the soft model: run 3 and run 2 workers at eight lanes give run 4's 16 kills in 2.36 h
    cal=[sim(traces(w,'rung'),8,1.6,kills='soft')[4] for w in ('wf_e708c9eb-11a','wf_386b48df-2e8')]
    RATE[0]=(16/2.36)/S.mean(cal); print('soft P over at eight',cal,'rate per over-hour %.0f'%RATE[0])
    for nm,w,want in (('run 2 skeptics','wf_e708c9eb-11a','skeptic'),('run 3 skeptics','wf_386b48df-2e8','skeptic'),('run 2 workers','wf_e708c9eb-11a','rung'),('run 3 workers','wf_386b48df-2e8','rung'),('run 4 workers at two','wf_89ba8236-a2d','rung')):
        tr=traces(w,want)
        if w=='wf_89ba8236-a2d': tr=[x for x in tr if x[1]>T('2026-12-21T01:00:00Z')]
        a=min(x[1] for x in tr);b=max(x[2] for x in tr)
        tot=sum(len(x[3]) for x in tr); bl=sum(k[3] for x in tr for k in x[3]); c=sum(k[1]*k[0] for x in tr for k in x[3])*TICK/60
        print(nm,len(tr),'agents; observed at two lanes %.0f min; waiting on commands %.0f%%; %.0f core-min; longest agent %.0f min'%((b-a)/60,100*bl/tot,c,max(len(x[3]) for x in tr)*TICK/60))
        for sc in ((1.0,1.6) if 'run 4' not in nm else (1.0,)):
            b0=sim(tr,2,sc)[0]
            for lab,g,kl in (('kills, worst case',False,True),('kills, likelier   ',False,'soft'),('memory gate       ',True,False)):
                o=[]
                for L in (2,3,4,5,6,8):
                    rs=[sim(tr,L,sc,gate=g,kills=kl,seed=s) for s in range(12 if kl else 1)]
                    m=S.mean(r[0] for r in rs); o.append('%d: %.0fm %.2fx cpu%.1f%s'%(L,m,b0/m,S.mean(r[2] for r in rs),' k%.1f'%S.mean(r[3] for r in rs) if kl else ''))
                print('   work x%.1f %s| '%(sc,lab)+' | '.join(o))
