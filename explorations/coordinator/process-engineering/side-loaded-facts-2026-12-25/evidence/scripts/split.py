import re,json
E={}
for l in open('/home/user/fortress/explorations/coordinator/FACTS.md'):
    m=re.match(r'- (F-\d+) \*\*(.+?)\*\* ?(.*)$',l.rstrip('\n'))
    if m: E[m[1]]=(m[2],m[3])
def split(b):
    # sentence ends: ". " followed by capital, backtick, digit or quote, outside parentheses and backticks
    out=[];cur='';d=0;bt=False;i=0
    while i<len(b):
        c=b[i];cur+=c
        if c=='`': bt=not bt
        if not bt:
            if c in '([': d+=1
            if c in ')]': d=max(0,d-1)
            if c=='.' and d==0 and i+1<len(b) and b[i+1]==' ' and re.match(r'[A-Z`0-9"]',b[i+2:i+3] or ' ') and not re.search(r'\b(vs|e\.g|i\.e|St)\.$',cur):
                out.append(cur.strip());cur=''
        i+=1
    if cur.strip(): out.append(cur.strip())
    return out
ids=re.findall(r'^(F-\d+) ',open('un.txt').read(),re.M)
if __name__=='__main__':
    n=0
    for k in ids:
        t,b=E[k];s=[t]+split(b);n+=len(s)
        print(k,len(t)+len(b))
        for i,x in enumerate(s,1): print('  C%d %s'%(i,x[:74]))
    print(n)
