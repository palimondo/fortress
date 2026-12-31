import subprocess,re,collections,pickle,os
R='/home/user/fortress'
def g(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True,errors='replace').stdout
S='.claude/skills/fortress-repo'; L='explorations/fortress-gap-ledger.md'
# every commit of main touching skill or ledger, last per day
days={}
for l in g('log','--first-parent','main','--reverse','--format=%h %ad','--date=format:%m-%d').splitlines():
    h,d=l.split()
    if '10-04'<=d<='12-31': days[d]=h
st={}; cite={}
W='POSITIVE-VERIFIED|NEGATIVE-VERIFIED|NEGATIVE-BOUNDED|CONTESTED|RETIRED|FIXED|DUPLICATE'
for d,h in days.items():
    t=g('show',h+':'+L); s={}
    for l in t.splitlines():
        m=re.match(r'\|\s*(?:R-)?(\d+)\s*\|',l)
        if m:
            w=re.search(W,l); s[int(m[1])]=w[0] if w else '?'
    st[d]=s
    c=collections.defaultdict(set)
    for f in g('ls-tree','-r','--name-only',h,S+'/').splitlines():
        if not f.endswith('.md') or f.endswith('sources.md') or 'evals' in f: continue
        b=g('show',h+':'+f)
        for m in re.finditer(r'(?:R-|[Ll]edger (?:rows? |:)?|rows? )(\d{1,4})\b',b): c[int(m[1])].add(os.path.basename(f))
    cite[d]=c
pickle.dump((days,st,cite),open('lag.pkl','wb'))
print(len(days),list(days)[-1], len(st[list(days)[-1]]))
