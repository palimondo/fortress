import re,subprocess
R='/home/user/fortress'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
log=git('log','--format=%h|%ad','--date=format:%m-%d %H:%M','--since=2026-10-10','--','explorations/coordinator/climb-batch-workflow.js').split('\n')
seen=set();out=[]
for l in log:
    if not l: continue
    h,d=l.split('|')
    t=git('show',f'{h}:explorations/coordinator/climb-batch-workflow.js')
    bl=[]
    for m in re.finditer(r'\n\s*"?briefing"?\s*:\s*\[',t):
        k=m.end();dep=1;q=None;i=k
        while dep and i<len(t):
            c=t[i]
            if q:
                if c=='\\': i+=1
                elif c==q: q=None
            elif c in '\'"`': q=c
            elif c=='[':dep+=1
            elif c==']':dep-=1
            i+=1
        bl.append(t[k:i])
    if not bl: continue
    key=tuple(bl)
    if key in seen: continue
    seen.add(key)
    m=re.search(r"description: '([^']*)'",t) or re.search(r"name: '([^']*)'",t)
    F=[len(set(re.findall(r'\bF-\d+',x))) for x in bl]
    K=[len(re.findall(r"'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"",x)) for x in bl]
    out.append((d,h,'rungs',len(bl),'facts',F,'none in',sum(x==0 for x in F),'keys',sum(K),'P',sum(len(set(re.findall(r'\bP-\d+',x))) for x in bl),'R',sum(len(set(re.findall(r'\bR-\d+|ledger:\d+',x))) for x in bl),m.group(1)[:60] if m else ''))
for o in out: print(*o)
