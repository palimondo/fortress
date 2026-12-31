#!/usr/bin/env python3
"""The programs that the ledger's POSITIVE-VERIFIED rows name, taken out of the tree or of git, each with its folder's .fss and .fsi files. Writes probes.tsv: row, program's path here, its path in git."""
import re, subprocess, os, sys
R='/home/user/fortress'; H=os.path.dirname(os.path.abspath(__file__))
g=lambda *a: subprocess.run(['git','-C',R,*a],capture_output=True)
rows={}
for l in open(R+'/explorations/fortress-gap-ledger.md'):
    if re.match(r'\| \d+ \|',l):
        c=[y.strip() for y in re.split(r'(?<!\\)\|',l)[1:-1]]
        if c[2]=='POSITIVE-VERIFIED': rows[int(c[0])]=c
out=open(H+'/probes.tsv','w'); none=[]
def expand(p):
    m=re.search(r'\{([^}]*)\}',p)
    return [p] if not m else [q for x in m.group(1).split(',') for q in expand(p[:m.start()]+x+p[m.end():])]
for n,c in sorted(rows.items()):
    t=c[5]+' '+c[7]; found=[]; folder=''
    for q in re.findall(r'`([^`\s]+\.fss)`',t):
        for p in expand(q):
            if '/' not in p: p=folder+p if folder else p
            else: folder=os.path.dirname(p)+'/'
            if '/' not in p: continue
            at=None
            if os.path.exists(R+'/'+p): at='HEAD'
            else:
                for h in re.findall(r'parent of `?([0-9a-f]{7,10})',t):
                    if g('cat-file','-e',f'{h}^:{p}').returncode==0: at=h+'^'; break
                if not at:
                    h=g('log','-1','--diff-filter=D','--format=%h','--',p).stdout.decode().strip()
                    if h: at=h+'^'
            if at and p not in [f[0] for f in found]: found.append((p,at))
    if not found: none.append(n); continue
    for p,at in found:
        d=f'{H}/src/{n}/'+os.path.dirname(p).replace('/','_'); os.makedirs(d,exist_ok=True)
        for f in g('ls-tree','--name-only',at,os.path.dirname(p)+'/').stdout.decode().split('\n'):
            if f.endswith(('.fss','.fsi')):
                open(d+'/'+os.path.basename(f),'wb').write(g('show',f'{at}:{f}').stdout)
        out.write(f'{n}\t{d}/{os.path.basename(p)}\t{at}:{p}\n')
print(len(rows),'rows; no program found for',none)
