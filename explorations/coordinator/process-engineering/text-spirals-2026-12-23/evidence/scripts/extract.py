# Extract the study's spans from the transcripts: the curator's messages (with the time of sending where the queue keeps it),
# the coordinator's chat texts, a count of its tool calls, compactions, stops, and comments that came from a page.
# Usage: python3 -I extract.py  ->  spans/<day>.json
import json,re,subprocess,glob,os,collections,sys,time
OUT='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/spans'; os.makedirs(OUT,exist_ok=True)
R='/home/user/fortress-transcripts-blinded'; P=R+'/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d'
LIVE='/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl'
SPANS={'2026-08-21':('2026-08-21T17:00','2026-08-22T00:00'),'2026-09-20':('2026-09-20T00:00','2026-09-21T00:00'),
'2026-10-12':('2026-10-12T13:00','2026-10-13T00:00'),'2026-10-16':('2026-10-16T11:30','2026-10-17T00:00'),
'2026-10-20':('2026-10-20T00:00','2026-10-21T00:00'),'2026-10-22':('2026-10-22T00:00','2026-10-23T00:00'),
'2026-12-08':('2026-12-08T00:00','2026-12-09T00:00'),'2026-12-14':('2026-12-14T00:00','2026-12-15T00:00'),
'2026-12-17':('2026-12-17T00:00','2026-12-18T00:00'),'2026-12-23':('2026-12-23T03:19','2026-12-23T08:51')}
def lines():
    p=subprocess.Popen(['git','-C',R,'ls-tree','-r','--name-only','origin/transcripts'],stdout=subprocess.PIPE,text=True)
    fs=[f.strip() for f in p.stdout if re.search(r'bdff267d[^/]*\.jsonl(\.parts/\d+\.jsonl)?$',f.strip()) and 'subagents' not in f]
    for f in sorted(fs):
        q=subprocess.Popen(['git','-C',R,'show','origin/transcripts:'+f],stdout=subprocess.PIPE); yield from q.stdout
    for pat in ('.until-2026-10-08T15-41.jsonl.parts','.until-2026-11-07T23-09.jsonl.parts','.jsonl.parts'):
        for f in sorted(glob.glob(P+pat+'/*.jsonl')): yield from open(f,'rb')
    yield from open(LIVE,'rb')
DATES=re.compile(('"timestamp":"('+'|'.join(SPANS)+')').encode())
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
ev=collections.defaultdict(list); seen=set(); enq=collections.defaultdict(list); t0=time.time()
for l in lines():
    if not DATES.search(l): continue
    try: d=json.loads(l)
    except Exception: continue
    ts=d.get('timestamp') or ''; day=ts[:10]
    if day not in SPANS: continue
    a,b=SPANS[day]
    if not a<=ts<b: continue
    if d.get('type')=='queue-operation':
        if d.get('operation')=='enqueue' and d.get('content') and (ts,d['content'][:80]) not in seen:
            seen.add((ts,d['content'][:80])); enq[day].append((ts,text(d['content'])))
        continue
    u=d.get('uuid')
    if not u or u in seen or d.get('isSidechain'): continue
    seen.add(u); m=d.get('message') or {}; t=d.get('type')
    if d.get('isCompactSummary'): ev[day].append(dict(ts=ts,k='X',x='compaction')); continue
    if t=='assistant':
        for bl in m.get('content') or []:
            if not isinstance(bl,dict): continue
            if bl.get('type')=='text' and bl['text'].strip(): ev[day].append(dict(ts=ts,k='C',x=bl['text'],mid=m.get('id'),stop=m.get('stop_reason')))
            elif bl.get('type')=='tool_use':
                i=bl.get('input') or {}; w=i.get('description') or i.get('file_path') or i.get('action') or i.get('skill') or ''
                ev[day].append(dict(ts=ts,k='T',x=bl['name']+': '+str(w)[:110]))
    elif t=='user':
        if d.get('isMeta') or d.get('toolUseResult') is not None: continue
        c=m.get('content')
        if isinstance(c,list) and any(isinstance(z,dict) and z.get('type')=='tool_result' for z in c): continue
        x=text(c); o=(d.get('origin') or {}).get('kind') if isinstance(d.get('origin'),dict) else None
        ev[day].append(dict(ts=ts,k='U',o=o,x=x))
    elif t=='attachment' and (d.get('attachment') or {}).get('type')=='queued_command':
        q=d['attachment']; o=(q.get('origin') or d.get('origin') or {}); o=o.get('kind') if isinstance(o,dict) else None
        ev[day].append(dict(ts=ts,k='U',o=o,x=text(q.get('prompt')),q=1))
bad=re.compile(r'\s*(<|This session is being|Another Claude|Caveat|Stop hook|Base directory|MODEL ALARM)')
for day,E in ev.items():
    E.sort(key=lambda e:e['ts']); out=[]; h=c=0
    for e in E:
        if e['k']=='U':
            page='Artifact comment' in e['x'][:400] or 'artifact-comment' in e['x'][:400]
            if e['x'].startswith('[Request interrupted'): out.append(dict(ts=e['ts'],k='X',x='curator stopped the turn')); continue
            if page: out.append(dict(ts=e['ts'],k='P',x=e['x'])); continue
            if e['o']=='human' or (e['o'] is None and not e.get('q') and not bad.match(e['x']) and e['x'].strip()):
                h+=1; s=[t for t,x in enq[day] if x.strip()==e['x'].strip() and t<=e['ts']]
                out.append(dict(ts=e['ts'],k='H',n=h,x=e['x'],sent=s[-1] if s else e['ts'],o=e['o'])); continue
            out.append(dict(ts=e['ts'],k='N',x=(e['o'] or 'none')+': '+re.sub(r'\s+',' ',e['x'])[:160])); continue
        if e['k']=='C': c+=1; e['n']=c
        out.append(e)
    # the last text before the next message of any sender is the turn's final text: the only one that the phone shows unfolded
    last=None
    for e in out:
        if e['k']=='C': last=e
        elif e['k']=='T': last=None
        elif e['k'] in 'HNPX' and last is not None: last['final']=1; last=None
    if last is not None: last['final']=1
    json.dump(out,open(f'{OUT}/{day}.json','w'),ensure_ascii=False,indent=0)
    print(day,collections.Counter(e['k'] for e in out),'late by >30s:',sum(1 for e in out if e['k']=='H' and e['sent']<e['ts'][:19] and e['sent'][:16]!=e['ts'][:16]),'final',sum(1 for e in out if e.get('final')))
print(round(time.time()-t0,1),'s')
