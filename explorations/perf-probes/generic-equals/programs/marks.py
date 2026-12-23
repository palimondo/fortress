import sys,collections
N="ZZ8 ZZ16 ZZ32 ZZ64 NN8 NN16 NN32 NN64 ZZ QQ RR32 RR64".split()
c=collections.Counter(); ex={}; n=0; eq=0
for l in open(sys.argv[1],encoding='utf-8'):
    p=l.rstrip('\n').split('|'); 
    if len(p)<2: continue
    n+=1
    if p[0]=='@@TWO': print('TWO',l[:200].strip()); continue
    if p[0]!='@@': c[p[0]]+=1; continue
    args=p[6].split(' , ')
    if p[4] in ('=','=/=','NE'):
        eq+=1
        f=[a.split('~>')[-1] for a in args]
        if len(f)==2 and f[0]!=f[1] and (f[0] in N+['Number','Any'] and f[1] in N+['Number','Any']): print('MIXED',l[:300].strip())
        elif len(f)==2 and f[0]!=f[1]: c[(p[4],p[5],tuple(args))]+=1; ex[(p[4],p[5],tuple(args))]=p[2]+' '+p[3]
        if 'Any' in p[5] or 'Number' in p[5]: print('WIDE',l[:300].strip())
for k,v in c.most_common(): print(v,k,ex.get(k))
print('lines',n,'eq',eq)
