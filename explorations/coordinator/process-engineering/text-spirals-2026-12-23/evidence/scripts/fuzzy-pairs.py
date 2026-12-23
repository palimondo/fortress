import json,re,glob,collections
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
P=[('forty.five|45','Fortify'),('contact','compact'),('word ?press','Fortress'),('table','Fable'),('scalar','Scala'),('perl','parallel'),('docker','checker'),('time system','type system'),('rank','rung'),('net','nat'),('sue','Hsu'),('popple','POPL'),('lemur','Lemire'),('tenants?','tenets'),('karpate','Karpathy'),('zyma','dzaima'),('c64','CC64'),('dagley','Lea'),('karoy lorente','Lorentey')]
fs=sorted(glob.glob('/home/user/fortress-transcripts-blinded/**/*.jsonl.parts/*',recursive=True))+['/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl']
M={}
for f in fs:
    if 'subagents' in f: continue
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"type":"user"' not in l and 'queued_command' not in l: continue
        try: d=json.loads(l)
        except Exception: continue
        if d.get('isSidechain') or d.get('isMeta') or d.get('isCompactSummary'): continue
        c=(d.get('message') or {}).get('content')
        if isinstance(c,list) and any(b.get('type')=='tool_result' for b in c if isinstance(b,dict)): continue
        o=d.get('origin') or (d.get('attachment') or {}).get('origin') or {}
        if o and o.get('kind')!='human': continue
        x=text(c) if c else text((d.get('attachment') or {}).get('prompt'))
        if re.match(r'\s*(<|\[Request|This session is being|Another Claude|Caveat|Stop hook|Base directory|Skill /)',x) or not x.strip(): continue
        M[(d['timestamp'][:19],x[:80])]=re.sub(r'(?m)^\s*>.*$','',x)
print(len(M),'messages',min(M)[0][:10],'to',max(M)[0][:10],sum(len(v.split()) for v in M.values()),'words')
for h,m in P:
    r=re.compile(r'\b('+h+r')\b',re.I); hits=[(k[0],v,z) for k,v in sorted(M.items()) for z in [r.search(v)] if z]
    print('==',h,'->',m,':',len(hits),'messages; the right word in',sum(bool(re.search(r'\b'+m,v,re.I)) for v in M.values()))
    for t,v,z in (hits if len(hits)<=6 else hits[:3]+hits[-4:]): print('    ',t[5:16],'...',v[max(0,z.start()-45):z.end()+40].replace('\n',' '))
