# rows of the scan by who wrote the name: absent from the team's last tree (revival) or there (team)
import sys,re,subprocess,collections
def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True,errors='replace').stdout
W=re.compile(r'[A-Za-z_$][A-Za-z_0-9$]*')
P="'ProjectFortress/src/*.java' 'ProjectFortress/src/*.scala' 'ProjectFortress/src-one/*.java' 'ProjectFortress/astgen/*'"
def perfile(c,pat=P):
    out=run("git -C /home/user/fortress-place-45b grep -I -E '[A-Za-z_]' %s -- %s"%(c,pat)); d=collections.defaultdict(collections.Counter)
    for l in out.split('\n'):
        m=re.match(r'[^:]+:([^:]+):(.*)',l)
        if m: d[m.group(1).split('/')[-1]].update(W.findall(m.group(2)))
    return d
rev=sys.argv[2]; now=perfile(rev); team=perfile('a874948ac',"'ProjectFortress/src/*.java' 'ProjectFortress/src/*.scala'")
tot=collections.Counter(); tt=collections.Counter()
for f in now.values(): tot.update(f)
for f in team.values(): tt.update(f)
fss=collections.Counter(W.findall(run("git -C /home/user/fortress-place-45b grep -hI -E 'builtinPrimitive|import java|nativeHelpers|glue' %s -- '*.fss' '*.fsi'"%rev)))
skip=re.compile(r'^(nodes|parser|syntax_abstractions/parser|compiler/asmbytecodeoptimizer|tests)/|JUTest|Test\b')
for l in open(sys.argv[1]):
    k,src,cl,m,*n=(l.rstrip('\n').split('\t')+['',''])[:6]
    if skip.search(cl) or skip.search(src): continue
    nm=(m.split('(')[0].split(' ')[0] if k!='CLASS' else cl.split('/')[-1].split('$')[-1])
    if nm=='<init>' : 
        continue
    if '$' in nm or nm.endswith('_') or nm in('unapply','apply','copy','productElement','productPrefix','canEqual','tupled','curried','andThen','compose','main','readResolve','values','valueOf','serialVersionUID','productElementName','productElementNames','productIterator','productArity'): continue
    who='TEAM' if tt[nm] else 'REV'
    tf='samefile' if team.get(src,{}).get(nm) else 'other' 
    inf=now.get(src,{}).get(nm,0); o=tot[nm]-inf
    if inf==0: continue
    print(who,tf,k,src,cl,m if k!='CLASS' else '',n[0] if n else '','in',inf,'out',o,'fss',fss[nm],sep='\t')
