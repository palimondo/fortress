import json,glob,re,os,collections
D='/tmp/claude-0/s/942566632896/scratchpad/spiral-study/'
rows=collections.defaultdict(list); notes={}; bad=0
for f in sorted(glob.glob(D+'out/2026*.json')):
    if not os.path.getsize(f): continue
    j=json.load(open(f)); r=j['result']; k=os.path.basename(f)[:-5]; day=k[:10]; body,_,n=r.partition('\nNOTES'); notes[k]=n.strip()
    u=j['usage']; c=0
    for l in body.split('\n'):
        l=l.strip()
        if not l.startswith('{'): continue
        try: d=json.loads(l)
        except Exception as e: bad+=1; print('bad',k,l[:100]); continue
        d['day']=day; rows[day].append(d); c+=1
    print(k,'lines',c,'in',u['input_tokens']+u['cache_creation_input_tokens'],'out',u['output_tokens'],j.get('stop_reason'),'%.2f'%j['total_cost_usd'])
for day,R in rows.items():
    with open(D+f'coded/{day}.jsonl','w') as o:
        for d in R: o.write(json.dumps(d,ensure_ascii=False)+'\n')
with open(D+'coded/notes.txt','w') as o:
    for k,n in sorted(notes.items()): o.write(f'## {k}\n{n}\n\n')
