import re,json,collections,subprocess
H=open('explorations/coordinator/FACTS-history.md').read()
F=open('explorations/coordinator/FACTS.md').read()
live={int(m.group(1)):l for l in F.split('\n') for m in [re.match(r'- F-(\d+) ',l)] if m}
bl=collections.defaultdict(list)
for m in re.finditer(r'^### F-(\d+)\n(.*?)(?=^### |\Z)',H,re.M|re.S): bl[int(m.group(1))].append(m.group(2))
led=open('explorations/fortress-gap-ledger.md').read().split('\n')
st={}
for l in led:
    m=re.match(r'\| (\d+) \|',l)
    if m:
        s=[w for w in ('NEGATIVE-VERIFIED','POSITIVE-VERIFIED','NEGATIVE-BOUNDED','CONTESTED','RETIRED','FIXED','DUPLICATE') if '| '+w+' |' in l]
        h=re.search(r'fixed `([0-9a-f]+)`',l)
        st[int(m.group(1))]=(s[0] if s else '?',h.group(1) if h else None,l)
hs={v[1] for v in st.values() if v[1]}
dates={}
out=subprocess.run(['git','log','--no-walk','--format=%h %ct','--abbrev=9']+sorted(hs),capture_output=True,text=True).stdout
D=[x.split() for x in out.split('\n') if x]
def when(h):
    for a,t in D:
        if a.startswith(h[:7]): return int(t)
import calendar,time
def ts(s): return calendar.timegm(time.strptime(s,'%Y-%m-%d %H:%M'))
rows=re.compile(r'\bR-(\d+)|\brow (\d{2,4})')
res={}
for n,cur in live.items():
    b=bl.get(n,[]); 
    if not b: continue
    add=[x for x in b if re.search(r'· added ·',x)]
    if not add: continue
    d=re.match(r'\s*(\d{4}-\d\d-\d\d \d\d:\d\d)Z?',add[0].strip())
    if not d: continue
    t=ts(d.group(1))
    # birth text: old line in the first later block, else current
    later=b[b.index(add[0])+1:]
    birth=None
    for x in later:
        m=re.search(r'^- F-%d .*'%n,x,re.M)
        if m: birth=m.group(0);break
    birth=birth or cur
    rs={int(a or c) for a,c in rows.findall(birth+' '+add[0])}
    now={int(a or c) for a,c in rows.findall(cur)}
    closed=[r for r in rs if r in st and st[r][0]=="FIXED" and st[r][1]]
    near=[r for r in closed if when(st[r][1]) and abs(when(st[r][1])-t)<2.5*86400]
    res[n]=dict(born=d.group(1),rows=sorted(rs),near=near,closedlater=[r for r in closed if r not in near],now=sorted(now),blocks=len(b),len0=len(birth),len=len(cur),birth=birth,add=add[0][:700],cur=cur)
json.dump(res,open('/tmp/claude-0/s/942566632896/scratchpad/fact-end-state/link.json','w'))
print(len(live),len(res))
for lo,hi in (('2026-09','2026-12-04 15:00'),('2026-12-04 15:00','2027')):
    S=[r for r in res.values() if lo<=r['born']<hi]
    print(lo,len(S),'cite a row at birth',sum(bool(r['rows']) for r in S),'a row fixed within 2.5 d of birth',sum(bool(r['near']) for r in S),'row fixed later',sum(bool(r['closedlater']) and not r['near'] for r in S))
