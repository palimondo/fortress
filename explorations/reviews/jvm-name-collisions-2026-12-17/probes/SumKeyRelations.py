# Short integer relations among the constants of the closure cache's key, the sum over the static
# arguments of serial number times MagicNumbers.a(place) (RTHelpers.loadClosureClass): for each
# number of static arguments n, a vector d with sum d[i] * a(i) = 0 found by LLL, and its largest
# entry.  Two instances whose serial numbers differ by a multiple of d share a key (LoaderSumKey.fss).
from fractions import Fraction
import sys, itertools
A=[1457496083,1545473327,984302537,60923881,204896723,1824870001,630166813,569210903,464962373,1755024781,1221926071,1185780173]
def lll(B, delta=Fraction(99,100)):
    B=[list(map(int,b)) for b in B]; n=len(B)
    def dot(u,v): return sum(x*y for x,y in zip(u,v))
    def gs(B):
        Bs=[]; mu=[[Fraction(0)]*n for _ in range(n)]
        for i in range(n):
            v=[Fraction(x) for x in B[i]]
            for j in range(i):
                mu[i][j]=Fraction(dot(B[i],Bs[j]))/dot(Bs[j],Bs[j]) if dot(Bs[j],Bs[j]) else Fraction(0)
                v=[a-mu[i][j]*b for a,b in zip(v,Bs[j])]
            Bs.append(v)
        return Bs,mu
    Bs,mu=gs(B); k=1
    while k<n:
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q:
                B[k]=[a-q*b for a,b in zip(B[k],B[j])]
                Bs,mu=gs(B)
        if dot(Bs[k],Bs[k]) >= (delta-mu[k][k-1]**2)*dot(Bs[k-1],Bs[k-1]):
            k+=1
        else:
            B[k],B[k-1]=B[k-1],B[k]; Bs,mu=gs(B); k=max(k-1,1)
    return B
for n in range(2,11):
    K=10**12
    B=[[1 if i==j else 0 for j in range(n)]+[K*A[i]] for i in range(n)]
    R=lll(B)
    rels=[r[:n] for r in R if r[n]==0]
    best=min(rels,key=lambda r:max(abs(x) for x in r))
    assert sum(d*a for d,a in zip(best,A))==0
    print(n, max(abs(x) for x in best), best)
