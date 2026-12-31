import re,subprocess,collections
R='/home/user/fortress'
def git(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
log=git('log','--reverse','--format=%h|%ad|%s','--date=format:%m-%d %H:%M','--since=2026-09-26','--','explorations/coordinator/climb-batch-workflow.js').split('\n')
seen=set()
S=re.compile(r"'((?:[^'\\]|\\.)*)'|\"((?:[^\"\\]|\\.)*)\"")
def kind(x):
    if re.fullmatch(r'F-\d+\+?',x) or x.startswith('section:'): return 'fact'
    if re.match(r'^(P-|positions)',x): return 'decision'
    if re.match(r'^(R-|ledger)',x): return 'gap'
    if re.match(r'^doc:Spec',x): return 'spec'
    if re.match(r'^(doc|map|code|index|ruling|history|judge)',x): return 'note'
    return 'other'
for l in log:
    if not l: continue
    h,d,sub=l.split('|',2); t=git('show',f'{h}:explorations/coordinator/climb-batch-workflow.js'); bl=[]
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
    C=collections.Counter(); ex=collections.Counter(); per=[]
    for b in bl:
        ks=[a or c for a,c in S.findall(b)]
        n=0
        for x in ks:
            k=kind(x); C[k]+=1
            if k=='other': ex[x[:40]]+=1
            if k=='fact': n+=1
        per.append(n)
    N=len(bl)
    print(d,h,'rungs',N,' '.join(f'{k}={C[k]/N:.1f}' for k in ('fact','decision','gap','spec','note','other')),'facts per rung',per,list(ex)[:2],'|',sub[:60])
