from klass import *
import math
def wil(k,n=200,z=1.96):
    p=k/n;q=1+z*z/n;m=(p+z*z/(2*n))/q;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/q; return (m-h)*903,(m+h)*903
def est(X):
    o=sum(n in opens for n in X); c=len(X)-o; lo,hi=wil(c); return f'{o} open + {c} of 200 closed -> {o+c*4.515:.0f} rows ({o+lo:.0f} to {o+hi:.0f})'
K=[n for n in FOUND if O[n][0] in B]
W=[n for n in K if who.get(n)=='worker']; Sx=[n for n in K if who.get(n)!='worker']
print('known since 11 by worker',est(W),'by a check',est(Sx))
print('all known by worker',est([n for n in FOUND if who.get(n)=='worker']),'| check',est([n for n in FOUND if who.get(n)!='worker']))
c=264; 
for e,k in ((197,130),(160,104),(246,170)):
    x=sum(map(wt,Sx)); print('mended before landing',c-x,'landed',e+k,'share %.0f%%'%(100*(c-x)/(c-x+e+k)))
# within the total of ours in the ledger
print('ours total',est(FOUND+ESC+NONE))
# known, open by class: is it a missing form of the same mechanism?
print('known open: finders',collections.Counter(who.get(n) for n in FOUND if n in opens),'XXX',)
for t in ('early','11-26','27-37b','38-46'):
    k=[n for n in FOUND if third(O[n][0])==t]; r={'early':0,'11-26':73,'27-37b':82,'38-46':126}[t]; print(t,'known',est(k),'a rung %.2f'%(sum(map(wt,k))/r) if r else '')
import datetime as dt
print({t:(size_:=sum(size[b][0] for b in B if third(b)==t)) for t in('11-26','27-37b','38-46')})
