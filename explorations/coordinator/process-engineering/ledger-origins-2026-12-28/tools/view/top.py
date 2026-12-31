from klass import *
import math
def wil(k,n=200,z=1.96):
    p=k/n;q=1+z*z/n;m=(p+z*z/(2*n))/q;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/q; return (m-h)*903,(m+h)*903
def est(X):
    o=sum(n in opens for n in X); c=len(X)-o; lo,hi=wil(c); return f'{o} open + {c} of 200 closed -> {o+c*4.515:.0f} rows ({o+lo:.0f} to {o+hi:.0f})'
L=[n for n in ESC if O[n][0] in B]; K=[n for n in FOUND if O[n][0] in B]
print('escaped since 11',est(L)); print('known since 11',est(K)); print('escaped all',est(ESC)); print('known all',est(FOUND)); 
for t in ('11-26','27-37b','38-46'): print(t,'escaped',est([n for n in L if third(O[n][0])==t]),'| known',est([n for n in K if third(O[n][0])==t]))
print('forms',est([n for n in ESC if CL[n] in FORMS])); print('early',est([n for n in ESC if n not in L]))
c=collections.Counter((O[n][0],O[n][1].strip('~'),O[n][2]) for n in ESC); print(c.most_common(25)); print('rungs that wrote one or more escaped',len(c))
c=collections.Counter((O[n][0],O[n][1].strip('~'),O[n][2]) for n in FOUND+ESC+NONE); print(c.most_common(12))
# mechanism: numerals/coercion, varargs, load check, where
def mech(n):
    s=(V[n]['seen']+' '+(now[n][1] if n in now else '')).lower()
    return 'varargs' if 'varargs' in s else 'numeral' if re.search('numeral|constant',s) else 'where' if 'where' in s else 'coercion' if 'coerc' in s else 'overload' if re.search('overload|meet|return type rule|dispatch|comprises|override',s) else 'other'
print('mechanism esc',collections.Counter(map(mech,ESC)),'found',collections.Counter(map(mech,FOUND)))
pn=[n for n in ESC if O[n][0] in('29','29b')]; print('from 29 and 29b',est(pn), 'rungs', size['29'][0]+size['29b'][0])
