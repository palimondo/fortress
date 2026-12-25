import subprocess,re,glob,os,json,collections,sys
R='/home/user/fortress'; F='explorations/coordinator/FACTS.md'
def g(*a): return subprocess.run(['git','-C',R,*a],capture_output=True,text=True).stdout
commits=[l.split('\t') for l in g('log','--first-parent','--reverse','--format=%H\t%ad\t%s','--date=format:%m-%d %H:%M','d5fba17b2f..HEAD','--',F).splitlines()]
def entries(c):
    d={}
    for l in g('show',c+':'+F).splitlines():
        m=re.match(r'- (F-\d+) ',l)
        if m: d[m.group(1)]=l
    return d
landing=re.compile(r"landing workflow|record-landing|record landing|^Record: climb batch \S+ (run 1 )?landing|^Record: climb batch \S+'s|landing in FACTS|^Record after climb batch",re.I)
ranges=[]
for f in glob.glob(R+'/explorations/compile-ladder/climb-batch-*/record-landing/run.env'):
    d=dict(l.strip().split('=',1) for l in open(f) if '=' in l and not l.startswith('#'))
    ranges.append((d['N'],d['BASE'],d['AT']))
order={c:i for i,c in enumerate(g('rev-list','--first-parent','--reverse','HEAD').split())}
full={}
def idx(h):
    h=g('rev-parse',h).strip(); 
    if h in order: return order[h]
    # not first parent: nearest
    return None
rr=[(n,idx(b),idx(a)) for n,b,a in ranges]
prev=entries('d5fba17b2f'); base=set(prev)
hist=collections.defaultdict(list); birth={}
kinds={}
for h,ad,s in commits:
    e=entries(h)
    k='landing' if landing.search(s) else ('code' if g('diff','--name-only',h+'^',h,'--','ProjectFortress','Library','Specification').strip() else 'other')
    kinds[h]=(ad,s,k)
    for n,l in e.items():
        if n not in prev and n not in birth: birth[n]=(h,len(l))
        if prev.get(n)!=l: hist[n].append((h,len(l)-len(prev.get(n,'')),len(l)))
    for n in prev:
        if n not in e: hist[n].append((h,-len(prev[n]),0))
    prev=e
now=prev
out=[]
for n,(h,sz) in birth.items():
    ad,s,k=kinds[h]; i=order[h]
    cov=[r[0] for r in rr if r[1] is not None and r[2] is not None and r[1]<i<=r[2]]
    after=[(kinds[c][2],d) for c,d,_ in hist[n][1:]]
    land=[d for kk,d in after if kk=='landing']
    out.append(dict(n=n,h=h[:10],ad=ad,s=s,k=k,birth=sz,now=len(now.get(n,'')),cov=cov,landchg=land,after=after))
json.dump(out,open(os.path.dirname(sys.argv[0])+'/out.json','w'),indent=0)
print('ranges with missing idx',[r for r in rr if None in r[1:]])
for k in('code','other','landing'):
    o=[x for x in out if x['k']==k]
    print(k,'new',len(o),'stand',sum(x['now']>0 for x in o),'covered',sum(bool(x['cov']) for x in o),'touched by landing',sum(bool(x['landchg']) for x in o),'birth',sum(x['birth'] for x in o),'now',sum(x['now'] for x in o))
print()
c=collections.Counter((x['h'],x['ad'],x['s'][:110],bool(x['cov'])) for x in out if x['k']=='other')
for (h,ad,s,cv),m in sorted(c.items(),key=lambda t:t[0][1]):
    xs=[x for x in out if x['h']==h]
    print(ad,h,m,'cov' if cv else 'NOT','land-touched',sum(bool(x['landchg']) for x in xs),'birth',sum(x['birth'] for x in xs),'now',sum(x['now'] for x in xs),'|',s)
