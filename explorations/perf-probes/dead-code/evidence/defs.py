# methods, functions and classes that a team file defines at the base and that no source defines in the combined tree, with whether the team's last tree had them
import re,subprocess,collections,sys
def run(c): return subprocess.run(c,shell=True,capture_output=True,text=True,errors='replace').stdout
def strip(s): return re.sub(r'(?m)//[^\n]*',' ',re.sub(r'/\*.*?\*/',' ',s,flags=re.S))
J=re.compile(r'^[ \t]*(?:@\w+\s+)*(?:(?:public|private|protected|static|final|abstract|synchronized)\s+)+(?:<[^>]*>\s*)?[\w.<>\[\], ?]+?\s+(\w+)\s*\(',re.M)
S=re.compile(r'\bdef\s+(\w+)|\b(?:class|object|trait)\s+(\w+)')
JC=re.compile(r'\b(?:class|interface|enum)\s+(\w+)')
def defs(c):
    d=collections.defaultdict(set); f=collections.defaultdict(set)
    fs=run("git ls-tree -r --name-only %s -- ProjectFortress/src | grep -E '\\.(java|scala)$' | grep -v '/fortress/nodes/' | grep -v 'fortress/parser/'"%c).split()
    p=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
    for x in fs:
        p.stdin.write(('%s:%s\n'%(c,x)).encode()); p.stdin.flush()
        h=p.stdout.readline().split(); n=int(h[2]); s=p.stdout.read(n+1)[:-1].decode(errors='replace'); s=strip(s)
        if x.endswith('.java'): ns=[m.group(1) for m in J.finditer(s)]+[m.group(1) for m in JC.finditer(s)]
        else: ns=[m.group(1) or m.group(2) for m in S.finditer(s)]
        b=x.split('/')[-1]
        for k in ns: d[k].add(b)
    return d
t,b,n=defs('a874948ac'),defs('edd573470'),defs('dbfff2dfbe')
for k in sorted(b):
    gone=b[k]-n.get(k,set())
    if not gone: continue
    tm=t.get(k,set())
    if gone & tm: print('TEAM',k,sorted(gone&tm),'still in',sorted(n.get(k,set()))[:4])
print('--- revival defs gone:',sum(1 for k in b if (b[k]-n.get(k,set()))-t.get(k,set())))
