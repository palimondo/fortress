import re,subprocess
R='/home/user/fortress'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
log=git('log','--reverse','--format=%h|%ad','--date=format:%m-%d %H:%M','--since=2026-09-26','--','explorations/coordinator/climb-batch-workflow.js').split('\n')
seen=set()
S=re.compile(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"")
for l in log:
    if not l: continue
    h,d=l.split('|'); t=git('show',f'{h}:explorations/coordinator/climb-batch-workflow.js'); bl=[]
    for m in re.finditer(r'\n\s*"?briefing"?\s*:\s*\[',t):
        k=i=m.end();dep=1;q=None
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
    if not bl or tuple(bl) in seen: continue
    seen.add(tuple(bl))
    tot=[]
    for b in bl:
        ks=[a or c for a,c in S.findall(b)]
        n=0
        for x in ks:
            if re.fullmatch(r'F-\d+\+?',x) or x.startswith('section:'): n+=1
            elif not re.match(r'^(positions|ledger|doc|map|code|index|ruling|history|judge|P-|R-)',x): n+=1; 
        tot.append(n)
    b=re.search(r"batch: ?['\"]?(\w+)|BATCH = ['\"]?(\w+)",t)
    print(d,h,'batch',(b.group(1) or b.group(2)) if b else '?','rungs',len(bl),'facts',tot,round(sum(tot)/len(tot),1))
