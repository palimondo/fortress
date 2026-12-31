import subprocess,re,collections
def g(*a): return subprocess.run(['git',*a],capture_output=True,text=True).stdout
br=[b.strip() for b in g('for-each-ref','--format=%(refname:short) %(committerdate:short)','refs/remotes/origin/wip').splitlines() if '/rung-' in b or '/repair-' in b]
rows=[]
for l in br:
    b,d=l.rsplit(' ',1); slug=b.split('wip/')[1]
    t=''
    for p in (f'explorations/compile-ladder/{slug}/record.md',):
        t=g('show',f'{b}:{p}')
    if not t:
        ls=[x for x in g('ls-tree','-r','--name-only',b,'explorations/compile-ladder/').splitlines() if x.endswith('/record.md') and slug[5:] in x]
        t=g('show',f'{b}:{ls[0]}') if ls else ''
    if not t: rows.append((d,slug,'NOFILE','')); continue
    L=t.split('\n'); secs=[]; cur=None
    for x in L:
        m=re.match(r'^(#+)\s*(.*)',x)
        if m:
            if re.search(r'FACTS|\bfacts?\b',m.group(2),re.I): cur=[m.group(2)]; secs.append(cur); lev=len(m.group(1)); continue
            if cur is not None and len(m.group(1))<=lev: cur=None
        if cur is not None: cur.append(x)
    body='\n'.join('\n'.join(s) for s in secs)
    if not secs: rows.append((d,slug,'NOSECTION',' '.join(t.split())[:160])); continue
    new=len(re.findall(r'^\s*(?:[-*]\s*)?(?:- )?(?:F-(?:\?|NEW[\w-]*|\w*)\s*)?\*\*[^*\n]{15,}',body,re.M))
    txt=' '.join(body.split())
    none=bool(re.search(r'\b(no new (entry|fact|FACTS)|no (FACTS )?entry|none\b|earns no|no fact)',txt[:500],re.I))
    rows.append((d,slug,'NONE?' if none else 'HAS',f'{new} '+txt[:260]))
rows.sort()
c=collections.Counter((r[0][:7],r[2]) for r in rows)
for k in sorted(c): print(k,c[k])
print(len(rows))
for r in rows:
    if r[2] in('NONE?','NOSECTION'): print(r[0],r[1],r[2],'|',r[3][:330])
