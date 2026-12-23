# His messages by day over all transcripts: how many, how many quote, how fast they follow each other, how much text I sent.
import json,re,glob,collections,subprocess,sys
def text(c): return c if isinstance(c,str) else '\n'.join(b.get('text','') for b in c or [] if isinstance(b,dict) and b.get('type','text')=='text')
fs=sorted(glob.glob('/home/user/fortress-transcripts-blinded/**/*.jsonl.parts/*',recursive=True))+sorted(glob.glob('/home/user/fortress-transcripts-blinded/**/fe616d40*.jsonl',recursive=True))
D=collections.defaultdict(lambda:[0,0,0,0]); seen=set()
for f in fs:
    if 'subagents' in f: continue
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"type":"user"' not in l and '"type":"assistant"' not in l and 'queued_command' not in l: continue
        try: d=json.loads(l)
        except Exception: continue
        if d.get('isSidechain') or d.get('isMeta') or d.get('isCompactSummary') or d.get('uuid') in seen: continue
        seen.add(d.get('uuid')); ts=d.get('timestamp','')[:10]; c=(d.get('message') or {}).get('content'); v=D[ts]
        if d.get('type')=='assistant': v[3]+=len(text(c)); continue
        if d.get('type')=='user':
            if isinstance(c,list) and any(b.get('type')=='tool_result' for b in c if isinstance(b,dict)): continue
            x=text(c)
        else:
            a=d.get('attachment') or {}
            if a.get('type')!='queued_command' or a.get('commandMode') not in (None,'prompt'): continue
            x=text(a.get('prompt'))
        if not x.strip() or re.match(r'\s*(<|\[Request|This session is being|Another Claude|Caveat|Stop hook|Base directory)',x): continue
        v[0]+=1; v[1]+=bool(re.search(r'(?m)^\s*>',x)); v[2]+=len(x)
print(len(fs),'files')
for k,v in sorted(D.items()): print(k,'msgs',v[0],'quoting',v[1],'his chars K',v[2]//1000,'mine K',v[3]//1000)
