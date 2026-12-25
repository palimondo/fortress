# Where does the Fortress declaration that the team bound to a walk native stand now?
import re,subprocess,collections
def run(a): return subprocess.run(a,capture_output=True,text=True,errors='replace').stdout
def binds(c,pat):
    out=[]
    for f in run(['git','grep','-l','-I','builtinPrimitive',c,'--','Library','ProjectFortress/LibraryBuiltin']).split('\n'):
        if not f.endswith('.fss'): continue
        s=run(['git','show',f]); s=re.sub(r'\(\*.*?\*\)',' ',s,flags=re.S)
        for m in re.finditer(pat,s,flags=re.S):
            head=s[max(0,m.start()-260):m.start()].split('\n')
            out.append((f.split('/')[-1],' '.join(head[-3:]).strip(),m.group(1)))
    return out
P=r'builtinPrimitive\s*(?:\[\\.*?\\\])?\s*\(\s*"([^"]+)"'
def name(h):
    h=re.sub(r'\s+',' ',h)
    ms=re.findall(r'(?:private |getter |abstract )*(?:opr\s*[^()\[]*(?:\([^)]*\))?|[A-Za-z_]\w*)\s*(?=[\(\[])',h)
    return h[-120:]
exec(open(__file__.replace('prim-now','prim')).read().split("print('team:")[0])
lost={x for x in nn if x in nt and x in bt and x not in bn}
team=[b for b in binds('a874948ac',P) if b[2].split('glue.prim.')[-1] in lost]
now=binds('dbfff2dfbe',P)
def sig(h):
    l=re.sub(r'\s+',' ',h).strip()
    # last declaration head before the '='
    l=l.rstrip('= \n')
    m=list(re.finditer(r'(opr\s*(?:\([^)]*\))?\s*[^\w\s(\[]*\w*|\b[A-Za-z_]\w*)\s*(?:\[\\[^\\]*\\\])?\s*\(([^()]*)\)\s*(?::[^=]*)?$',l))
    return m[-1].group(1).strip() if m else None
nset=collections.defaultdict(set)
for f,h,b in now: nset[sig(h)].add(b)
c=collections.Counter(); miss=[]
seen=set()
for f,h,b in team:
    k=b.split('glue.prim.')[-1]
    if k in seen: continue
    seen.add(k); s=sig(h); t=nset.get(s,set())
    ok=any('nativeHelpers' in x or 'runtimeValues' in x or 'compiler' in x for x in t)
    c['same name bound to a shared helper now' if ok else 'not found by name']+=1
    if not ok: miss.append((k,f,s))
print(len(seen),c); 
for m in miss: print(m)
