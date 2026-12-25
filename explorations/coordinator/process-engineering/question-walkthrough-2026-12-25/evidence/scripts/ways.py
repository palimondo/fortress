import json,glob,re,os,collections
from multiprocessing import Pool
R='/root/.claude/projects/-home-user-fortress/*/subagents/workflows/*/agent-*.jsonl'
def one(f):
    if os.path.getsize(f)<30000: return None
    first=None;seen={};named=set();order=0
    for l in open(f):
        try:d=json.loads(l)
        except:continue
        if d.get('timestamp','')<'2026-12-04': 
            if first is None and d.get('type')=='user': return None
        c=d.get('message',{}).get('content')
        if first is None and d.get('type')=='user':
            first=c if isinstance(c,str) else ' '.join(x.get('text','') for x in c if isinstance(x,dict))
            if not re.search(r'Your briefing',first): return None
            role='skeptic' if re.search(r'skeptic',first[:600],re.I) else 'rung' if re.search(r'batch-roles/rung|rung\.md|rung-patch',first) else 'other'
            i=first.find('Your briefing');cmd=first[i:];k=cmd.find('Why each entry');cmd=cmd[:k if k>0 else 6000]
            br=set(re.findall(r'"(F-\d+)\+?"',cmd)); continue
        if not isinstance(c,list): continue
        for x in c:
            if x.get('type')=='tool_result':
                t=x.get('content');t=t if isinstance(t,str) else ' '.join(y.get('text','') for y in t if isinstance(y,dict)) if t else ''
                for n,b in re.findall(r'- (F-\d+) (\*\*[^\n]*)',t): seen[n]=max(seen.get(n,0),len(b))
            elif x.get('type') in('text','tool_use') and d.get('type')=='assistant':
                s=x.get('text') or json.dumps(x.get('input',{}))
                if 'facts-extract' in s and x.get('type')=='tool_use': continue
                for n in re.findall(r'F-\d+',s):
                    if n in seen: named.add(n)
    if first is None:return None
    return role,br,seen,named
if __name__=='__main__':
    fs=[f for f in glob.glob(R) if os.path.getmtime(f)>1796000000]
    with Pool(4) as p: res=[r for r in p.map(one,fs,chunksize=8) if r]
    for role in('rung','skeptic','other'):
        rr=[r for r in res if r[0]==role]
        if not rr: continue
        c=collections.Counter()
        for _,br,seen,named in rr:
            for n,l in seen.items():
                k='briefing' if n in br else 'other'
                c[k]+=1;c[k+' named']+=n in named;c[k+' long']+=l>=450
            c['given']+=len(br);c['none']+=not br
        print(role,len(rr),dict(c))
