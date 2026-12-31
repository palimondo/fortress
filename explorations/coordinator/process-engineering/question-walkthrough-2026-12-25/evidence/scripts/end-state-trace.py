import re,sys
H=open('explorations/coordinator/FACTS-history.md').read()
F=open('explorations/coordinator/FACTS.md').read()
for n in sys.argv[1:]:
    n=int(n); cur=re.search(r'^- F-%d .*'%n,F,re.M).group(0)
    B=[m.group(1).strip() for m in re.finditer(r'^### F-%d\n(.*?)(?=^### |\Z)'%n,H,re.M|re.S)]
    lines=[re.search(r'^- F-%d .*'%n,b,re.M) for b in B]
    # text after block i = old line of next block having one, else cur
    print('=== F-%d, now %d chars'%(n,len(cur)))
    for i,b in enumerate(B):
        aft=cur
        for l in lines[i+1:]:
            if l: aft=l.group(0);break
        t=(re.search(r"\*\*(.*?)\*\*",aft) or re.search(r"(.{0,200})",aft)).group(1)
        head=b.split('\n')[0]
        print(' ',head[:17],len(aft),re.sub(r'· from `[^`]*`[^·]*','',head[17:])[:260]); print('      T:',t[:200])
