from base import *
br=[l for l in git('branch','-a','--format=%(refname:short)').split('\n') if l]
bs={}
for b in br: bs.setdefault(b.split('/')[-1],b)
slug={r['slug']:r for r in RUNGS}
print('rungs with a branch',sum(s in bs or s.replace('rung-','') in bs for s in slug),'of',len(slug))
# all skeptic commits
C=[l.split('\t') for l in git('log','--all','--format=%H%x09%cI%x09%s','--grep=^Skeptic').split('\n') if l]
print(len(C))
seen=set(); out=[]
for h,d,s in C:
    k=re.search(r"Skeptic's (\w+)",s); k=k and k[1]
    f=git('show','--name-only','--format=',h).split()
    code=[x for x in f if re.match(r'(ProjectFortress/(src|src-one|astgen|LibraryBuiltin)|Library|bin|build)',x) and 'JUTest' not in x]
    test=[x for x in f if re.search(r'tests/|JUTest',x)]
    sl=[m[1] for x in f for m in [re.match(r'explorations/compile-ladder/(rung-[\w-]+)/',x)] if m]
    if s in seen: continue
    seen.add(s)
    c=[b for b in git('branch','-a','--contains',h,'--format=%(refname:short)').split('\n') if 'wip' in b]
    r=None
    for x in sl+[b.split('/')[-1] for b in c]+['rung-'+b.split('/')[-1] for b in c]:
        if x in slug: r=slug[x]; break
    out.append(dict(h=h,d=d,s=s,k=k,code=len(code),test=len(test),rung=(r['batch'],r['rung'],int(r['patch'])) if r else None))
json.dump(out,open(HERE+'/sk.json','w'))
print(len(out),'distinct subjects; with a rung',sum(o['rung'] is not None for o in out))
