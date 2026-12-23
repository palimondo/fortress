# Trial: for each message that the curator typed and that quotes ("> "), the coordinator's message that the quote comes from,
# how many of the curator's own messages lie between the two, and whether a compaction does.
# The curator's own messages are the entries whose origin is {"kind": "human"}; notifications, agents' messages, hooks, skills and summaries are not.
import json,re,sys,time
T,SINCE=sys.argv[1],sys.argv[2]; t0=time.time()
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()
said=[]; own=[]; comp=[]
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
for l in open(T,encoding='utf-8'):
    if '"type":"assistant"' not in l and '"type":"user"' not in l and 'queued_command' not in l: continue
    try: d=json.loads(l)
    except Exception: continue
    if d.get('isSidechain'): continue
    ts=d.get('timestamp',''); c=(d.get('message') or {}).get('content')
    if d.get('isCompactSummary'): comp.append(ts); continue
    if d.get('type')=='assistant':
        x=text(c)
        if len(x)>40: said.append((ts,norm(x)))
    elif d.get('type')=='user' and (d.get('origin') or {}).get('kind')=='human': own.append((ts,text(c)))
    elif (d.get('attachment') or {}).get('type')=='queued_command' and (d['attachment'].get('origin') or {}).get('kind')=='human': own.append((ts,text(d['attachment'].get('prompt'))))
n=hit=0
for i,(ts,x) in enumerate(own):
    if ts<SINCE: continue
    q=[norm(re.sub(r'^\s*>\s?','',ln)) for ln in x.split('\n') if ln.lstrip().startswith('>')]
    for k in [' '.join(q)] if q else []:
        k=k.strip()
        if len(k)<12: continue
        n+=1; f=[a for a,nt in said if a<ts and (k in nt or (len(k)>60 and k[:60] in nt))]
        if not f: print(ts[5:16],'not found                 |',k[:60]); continue
        a=f[-1]; hit+=1; back=sum(1 for t,_ in own if a<t<ts); newer=sum(1 for t,_ in said if a<t<ts); cc=sum(1 for t in comp if a<t<ts)
        print(ts[5:16],'from',a[11:16],'back',back,'| compactions between',cc,'|',k[:60])
print('own messages since',SINCE,sum(1 for t,_ in own if t>=SINCE),'| quotes',n,'found',hit,'| compactions in all',len(comp),'|',round(time.time()-t0,1),'s')
