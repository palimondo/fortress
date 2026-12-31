import re
R='/home/user/fortress/'; C=R+'tmp/batch-46-facts/dispatch/'; O=R+'explorations/compile-ladder/climb-batch-46/record/facts-clarity/'
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:100]); return s.replace(a,b)
def blocks(p):
    t=open(p).read(); return {m[1]:m[0].rstrip() for m in re.finditer(r'^- (F-\d+)\b.*(?:\n(?!- F-|\n).*)*',t,re.M)}
b=blocks(C+'proposals.apply')
held=lambda x: rep(x,"by: the clarity pass; note: ","by: the clarity pass; note: held by the judge for what a run refuted and settled as the judge recommends; ")
a=rep(b['F-473'],"The run dies where the name stands in a tuple, and can die","The run dies where the name stands in a tuple that no tuple type receives, as `x: Any = (hh, 1)`, and can die")
c=rep(b['F-377'],"Limits: only `self` and a `typecase` clause's name (F-639, the type of such a name) get the reading.","Limits: only `self`, a variable that takes its type from it, as `v = self`, and a `typecase` clause's name (F-639, the type of such a name) get the reading.")
c=rep(c,"Where the trait lists a type at a `where`-clause variable, a call of a function on `self` runs without a cast if the variable is a size (F-456, the size read off the value). If it is a type variable, the cast",
 "Where the trait lists a type at a `where`-clause variable that is a size, `self` gets no cast: a call runs whose parameter has the listed type, the trait or `Any` as its type (F-456, the size read off the value), and one dies whose type parameter the checker infers from `self`, as `idy(self)` for `idy[\\X\\](x: X)` (R-1851). If the variable is a type variable, the cast")
c=rep(c,"A getter or a method of the listed type alone, called on `self`, is refused (R-1071).","A getter or a dotted method of the listed type alone, called on `self`, is refused (R-1071), and at a size a functional method too (R-1852).")
d=rep(b['F-672'],"crashes the checker where an arrow type gives it its static argument (R-1829), and is refused","crashes the checker as an argument or an operand of a call, where the parameter's arrow type would give it its static argument (R-1829; a variable, a result or a tuple's element of a declared arrow type takes it, observed in runs at `f65be402a1`), and is refused")
t=open(R+'explorations/coordinator/FACTS.md').read()
f=rep(re.search(r'^- F-483 .*$',t,re.M)[0],"a bridge tie of the code generator's place order (F-455)","a bridge tie of the code generator's place order")
open(O+'dispatch-held.apply','w').write('\n\n'.join(held(x) for x in (a,c,d))+'\n\n'+f+"\n  by: the clarity pass; note: repoint with F-455, which holds no such claim\n")
L=open(R+'explorations/fortress-gap-ledger.md').read()
row=lambda n: re.search(r'^\| %d \|.*$'%n,L,re.M)[0]
r=rep(row(1829),"where an arrow type receives a reference to a generic function whose undeclared result is a union: `app(orNone)`","where a call's argument or operand is a reference to a generic function whose undeclared result is a union: `app(orNone)`")
r=rep(r,"Workaround: write","A variable, a result or a tuple's element of a declared arrow type takes the reference (runs at `f65be402a1`). Workaround: write")
s=rep(row(559),"or in a tuple that no arrow type receives: `x: Any = (over, k)`","or in a tuple that no tuple type receives: `x: Any = (over, k)`")
open(O+'dispatch-rows.rewrite','w').write('\n'.join([open(C+'proposals.rewrite').read().strip(),r,s])+'\n')
