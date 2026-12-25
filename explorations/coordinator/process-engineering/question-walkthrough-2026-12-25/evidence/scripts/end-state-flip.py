import re,collections
H=open('explorations/coordinator/FACTS-history.md').read()
F=open('explorations/coordinator/FACTS.md').read()
live={int(m.group(1)):l for l in F.split('\n') for m in [re.match(r'- F-(\d+) ',l)] if m}
neg=re.compile(r"\b(refuses?|refused|dies?|cannot|can't|fails?|wrong(ly)?|no |not |never|lacks?|lack|crash\w*|stops?|loses?|without|unsound|gap|missing|departs?|walls?|breaks?|ignores?|skips?)\b",re.I)
def t(l):
    m=re.search(r'- F-\d+ \*\*(.*?)\*\*',l); return m.group(1) if m else None
ser=collections.defaultdict(list)
for m in re.finditer(r'^### F-(\d+)\n(.*?)(?=^### |\Z)',H,re.M|re.S):
    n=int(m.group(1)); d=re.match(r'\s*(\d{4}-\d\d-\d\d)',m.group(2))
    for l in re.findall(r'^- F-%d .*'%n,m.group(2),re.M):
        if t(l): ser[n].append((d.group(1) if d else '?',t(l)))
c=0
for n,l in sorted(live.items()):
    s=ser.get(n,[]); 
    if not s: continue
    cur=t(l)
    if neg.search(s[0][1]) and not neg.search(cur):
        c+=1; print(f'F-{n} {s[0][0]} | {s[0][1][:170]}\n      now | {cur[:170]}')
print(c)
