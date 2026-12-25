import json,glob,re,os,pickle,sys
from multiprocessing import Pool
B=json.load(open('born.json'))
CO={k:v for k,v in B.items() if v['t']<'2026-12-15'}
rows={}
for l in open('workers.txt'):
    if l.startswith('{'):
        r=json.loads(l)
        if not r.get('agentId'): continue
        d=r['description'] or ''
        if (r.get('runId') and re.match(r'(rung|skeptic|judge|repair|review|gate|gather|critic)',d)) or (not r.get('runId') and r.get('agentType')=='general-purpose'): rows[r['agentId']]=r
idx={}
for base in('/home/user/fortress-transcripts-blinded/projects','/root/.claude/projects'):
    for p in glob.glob(base+'/**/agent-*.jsonl',recursive=True):
        a=os.path.basename(p)[6:-6]
        if a in rows and (a not in idx or os.path.getsize(p)>os.path.getsize(idx[a])): idx[a]=p
def text(c):
    if isinstance(c,str): return c
    return '\n'.join(x.get('text','') for x in c if isinstance(x,dict))
LN=re.compile(r'^\s*(?:[\w./-]+[:-])?(?:\d+[:\t→-]\s*)?-? ?(F-\d+) \*\*(.*)',re.M)
NM=re.compile(r'F-(\d+)(?!\d)')
def one(a):
    n=0;byid={};seen=set();ev=[];brief=True;calls=[]
    for l in open(idx[a],errors='replace'):
        try:o=json.loads(l)
        except:continue
        u=o.get('uuid')
        if u in seen: continue
        seen.add(u)
        c=(o.get('message') or {}).get('content'); t=(o.get('timestamp') or '')[:16]
        if c is None: continue
        if o.get('type')=='user' and brief:
            brief=False
            for m in NM.finditer(text(c)):
                k='F-'+m[1]
                if k in CO: ev.append((k,'brief',0,t,text(c)[max(0,m.start()-300):m.end()+300]))
        if not isinstance(c,list): c=[{'type':'text','text':c}] if o.get('type')=='assistant' else []
        for x in c:
            ty=x.get('type')
            if ty=='tool_use':
                if x['id'] in byid: continue
                n+=1;byid[x['id']]=n
                s=x['input'].get('command') or json.dumps(x['input'],ensure_ascii=False)
                calls.append((n,t,x['name'],s[:260]))
                for k in set('F-'+m[1] for m in NM.finditer(s))&set(CO):
                    m=re.search(re.escape(k)+r'(?!\d)',s)
                    ev.append((k,'input',n,t,s[max(0,m.start()-500):m.end()+500]))
            elif ty=='tool_result':
                r=text(x.get('content') or '')
                for m in LN.finditer(r):
                    if m[1] in CO: ev.append((m[1],'shown',byid.get(x['tool_use_id'],0),t,len(m[0])))
                for k in set('F-'+m[1] for m in NM.finditer(r))&set(CO):
                    if not any(e[0]==k and e[1]=='shown' and e[2]==byid.get(x['tool_use_id'],0) for e in ev):
                        m=re.search(re.escape(k)+r'(?!\d)',r); ev.append((k,'cited',byid.get(x['tool_use_id'],0),t,r[max(0,m.start()-250):m.end()+200]))
            elif ty=='text' and o['type']=='assistant':
                for m in NM.finditer(x['text']):
                    k='F-'+m[1]
                    if k in CO: ev.append((k,'text',n,t,x['text'][max(0,m.start()-400):m.end()+400]))
    return a,ev,calls
if __name__=='__main__':
    print(len(CO),len(rows),len(idx))
    with Pool(3) as p: R=p.map(one,sorted(idx,key=lambda a:-os.path.getsize(idx[a])),chunksize=4)
    out={a:dict(row=rows[a],ev=ev,calls=calls,path=idx[a]) for a,ev,calls in R}
    pickle.dump(out,open('ev.pkl','wb'))
    print(sum(len(v['ev']) for v in out.values()))
