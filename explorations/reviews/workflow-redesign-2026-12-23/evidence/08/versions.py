import glob,json,collections,os
D='/root/.claude/projects/-home-user-fortress'
V=collections.defaultdict(lambda:['9','0',0,0,0,set()]); 
fs=glob.glob(D+'/*.jsonl')+glob.glob(D+'/*/subagents/**/agent-*.jsonl',recursive=True)
for f in fs:
    if os.path.getmtime(f)<1797552000-86400*6: continue
    kind='main or headless' if f.count('/')==D.count('/')+1 else 'worker'
    M={}
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"type":"assistant"' not in l: continue
        try: d=json.loads(l)
        except Exception: continue
        m=d.get('message') or {}; ts=d.get('timestamp','')
        if ts<'2026-12-17' or not str(m.get('model','')).startswith('claude'): continue
        n=sum(b.get('type')=='tool_use' for b in m.get('content') or [] if isinstance(b,dict))
        x=M.setdefault(m.get('id'),[0,ts,d.get('version'),m['model']]); x[0]+=n
    for n,ts,v,mo in M.values():
        if not n: continue
        k=V[kind,mo,v]; k[0]=min(k[0],ts[5:16]); k[1]=max(k[1],ts[5:16]); k[2]+=1; k[3]+=n; k[4]+=n>1; k[5].add(f)
for k,v in sorted(V.items(),key=lambda z:(z[0][0],z[1][0])): print(k,v[0],'to',v[1],'transcripts',len(v[5]),'messages with a call',v[2],'calls a message',round(v[3]/v[2],2),'share with two or more',round(100*v[4]/v[2],1),'%')
