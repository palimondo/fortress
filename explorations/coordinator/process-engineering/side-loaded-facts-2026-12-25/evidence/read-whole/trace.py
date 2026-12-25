import re,collections
R='/home/user/fortress/explorations/coordinator/'
F=open(R+'FACTS.md').read(); P=open(R+'POSITIONS.md').read()
facts={m.group(1):m.group(0) for m in re.finditer(r'^- (F-\d+) .*$',F,re.M)}
cited=sorted({x for x in re.findall(r'(?<![\w])F-\d+',P) if x in facts},key=lambda x:int(x[2:]))
H=collections.defaultdict(list); n=None
for l in open(R+'FACTS-history.md').read().splitlines():
    m=re.match(r'### (F-\d+)$',l)
    if m: n=m.group(1); continue
    m=re.match(r'(?:\W*)(\d{4}-\d\d-\d\d \d\d:\d\d)Z · (.*)',l)
    if m and n: H[n].append((m.group(1),m.group(2)))
def kind(s):
    m=re.search(r'· by ([^:·]*)',s); b=(m.group(1) if m else '?').strip()
    if 'landing workflow' in b: return 'L'
    if re.search('clarity|re-sort',b): return 'C'
    if 'consolidation chunk' in b: return 'O'
    if 'climb batch' in b or 'batch' in b: return 'B'
    return 'x'
brief=set(re.findall(r'F-\d+',open(R+'climb-batch-workflow.js').read()))
ex=[]
for f in cited:
    h=H[f]; 
    ks=''.join(kind(s) for t,s in h)
    lc=[t for t,s in h if kind(s)=='C']; ll=[t for t,s in h if kind(s)=='L']
    after=[(t[5:],kind(s)) for t,s in h if not lc or t>lc[-1]]
    print(f, len(facts[f]), 'born',h[0][0][5:10] if h else '-', 'C',lc[-1][5:] if lc else 'never','L',ll[-1][5:] if ll else 'never', 'nL',len(ll),'after C:',len(after),''.join(k for t,k in after), 'BRIEF' if f in brief else '')
