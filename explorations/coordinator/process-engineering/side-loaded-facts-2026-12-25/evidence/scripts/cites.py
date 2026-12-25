import re,subprocess,collections
ids=re.findall(r'^(F-\d+) ',open('/tmp/claude-0/s/942566632896/scratchpad/what-grows/sideloaded/un.txt').read(),re.M)
print(len(ids))
out=subprocess.run(['git','grep','-n','-o','-w','-E','F-('+'|'.join(i[2:] for i in ids)+')','--',':!explorations/coordinator/*-history.md',':!explorations/fortress-gap-ledger-history.md'],capture_output=True,text=True).stdout
live=re.compile(r'^(explorations/coordinator/(FACTS|POSITIONS|PLAN|review-queue|HELD|BOOT)\.md|explorations/fortress-gap-ledger\.md|\.claude/skills/|ProjectFortress/|Library/|Specification/|explorations/coordinator/representation-design|explorations/representation-design|explorations/coordinator/tools/|explorations/coordinator/batch-roles/)')
facts=open('explorations/coordinator/FACTS.md').read().split('\n')
C=collections.defaultdict(collections.Counter)
for l in out.split('\n'):
    if not l: continue
    p,n,f=l.split(':',2)
    if not live.match(p): continue
    if p.endswith('/FACTS.md'):
        m=re.match(r'- (F-\d+)',facts[int(n)-1]); k=m.group(1) if m else 'FACTS'
        if k==f: continue
    elif p.endswith('POSITIONS.md'):
        k='POS:'+re.match(r'- (P-\d+)',open(p).read().split('\n')[int(n)-1]).group(1)
    elif 'gap-ledger' in p: k='ledger:'+n
    else: k=p.replace('explorations/coordinator/','').replace('.claude/skills/','sk:')+':'+n
    C[f][k]+=1
for i in ids: print(i, ', '.join(C[i]) or '-')
