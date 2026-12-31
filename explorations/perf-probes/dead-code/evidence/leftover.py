# Members that occur once (by name) in all sources today, split by whether the team's last tree holds the name in that file
import re,sys,subprocess,collections
def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True,errors='replace').stdout
files=run("git ls-files -- ProjectFortress Library bin build.xml explorations/coordinator/tools Specification | grep -v third_party | grep -v '/src/com/sun/fortress/nodes/' | grep -v '/fortress/parser/.*\\.java$' | grep -E '\\.(java|scala|rats|ast|fss|fsi|test|xml|sh|py|properties|properties|jj)$|^bin/'").split()
gen=run("git ls-files -- ProjectFortress/src/com/sun/fortress/nodes").split()
def strip(s):
    s=re.sub(r'/\*.*?\*/',' ',s,flags=re.S); return re.sub(r'(?m)//[^\n]*',' ',s)
W=re.compile(r'[A-Za-z_][A-Za-z_0-9]*')
cnt=collections.Counter(); raw=collections.Counter(); src={}
for p in files+gen:
    try: s=open(p,errors='replace').read()
    except Exception: continue
    raw.update(W.findall(s))
    if p.endswith(('.java','.scala')): s=strip(s); src[p]=s
    cnt.update(W.findall(s))
genset=set(gen)
kw=set('if for while return new throw else switch catch super this assert case do try synchronized match yield'.split())
team={}
def teamsrc(p):
    if p not in team: team[p]=run("git show a874948ac:'%s' 2>/dev/null"%p)
    return team[p]
teamwords=set(W.findall(run("git grep -hI -E '[A-Za-z_]' a874948ac -- 'ProjectFortress/src/*.java' 'ProjectFortress/src/*.scala' ':!ProjectFortress/src/com/sun/fortress/nodes'")))
out=[]
for p,s in src.items():
    if p in genset or 'asmbytecodeoptimizer' in p: continue
    names=set()
    if p.endswith('.java'):
        for m in re.finditer(r'^[ \t]*(?:@\w+(?:\([^)]*\))?\s*)*((?:(?:public|private|protected|static|final|abstract|synchronized|volatile|transient|native|default)\s+)*)((?:<[^>]*>\s*)?[A-Za-z_][\w.]*(?:<[^;={}()]*>)?(?:\[\])*\s+)([A-Za-z_]\w*)\s*(=|\(|;|,)',s,flags=re.M):
            if m.group(2).split()[0] in kw or m.group(3) in kw: continue
            names.add(m.group(3))
        for m in re.finditer(r'\b(?:class|interface|enum)\s+([A-Za-z_]\w*)',s): names.add(m.group(1))
    else:
        for m in re.finditer(r'\b(?:def|val|var|object|class|trait|type)\s+([A-Za-z_]\w*)',s): names.add(m.group(1))
    for n in names:
        if cnt[n]==1:
            t = n in teamwords
            out.append((('team' if t else 'REVIVAL'),p.replace('ProjectFortress/src/com/sun/fortress/',''),n,raw[n]))
for r in sorted(out):
    if len(sys.argv)<2 or r[0]==sys.argv[1]: print(*r)
