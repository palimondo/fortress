import re,sys
R='/home/user/fortress/tmp/read-whole-facts/'
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:90]); return s.replace(a,b)
# ---- calls: F-443
t=open(R+'calls/final.apply').read()
i=t.index('Another value, without an error, since a less specific or a replaced'); j=t.index('Dies when it runs: `||`')
t=t[:i]+('Another value, without an error, since a less specific declaration runs, each only under the conditions of its row: '
 'the less specific of two varargs functions, at some numbers of arguments (R-1726, which can also die); a plain method beside a varargs one that has fewer parameters and is more specific (R-1810); '
 'a declaration, where a more specific one has another number of parameters, a lone tuple parameter counted as one: `f(x: Any)` beside `f(a: ZZ32, b: ZZ32)`, for a pair held at `Any` (R-1310); '
 'the declaration over `Any` beside a generic one, at an `if` of numerals (R-1843). ')+t[j:]
t=rep(t,"The rows of R-1464, R-1688 and R-1729 show runs against the compiler's prelude, and none against the one library.","The tests of R-1310 and R-1843 run against the compiler's prelude, not against the one library.")
t=rep(t,'  by: the clarity pass; note: the opening names the failed compile',"  by: the clarity pass; note: held against climb batch 46's record, which took out R-1464, R-1688, R-1729, R-1740 and R-1741, repaired by `b8a0323de8`, and brought R-1310, R-1810 and R-1843; the opening names the failed compile")
open('calls.apply','w').write(t)
# ---- step: F-502, F-519, F-498
t=open(R+'step/final.apply').read()
t=rep(t,'It went with those lines in `d53c2829b9`.',"Those lines are gone: `Slots` says there now, by each parameter's JVM type, in which local it lies (F-675).")
t=rep(t,"which the checker, the native wrappers and walk read;","which the checker, the native wrappers and walk read (F-666);")
t=rep(t,"  by: the clarity pass; note: the re-sort, chunk step (read-whole-facts). Each place read again","  by: the clarity pass; note: held against climb batch 46's record, which had counted the same eleven places and pointed to F-666; the re-sort, chunk step (read-whole-facts). Each place read again")
c=[l for l in open(R+'step/clean.txt').read().split('\n') if l.startswith('- F-498 ')][0]
c=rep(c,"outside a transaction the access is not volatile. Each call of an array's `get` or `put` still asks the question, but where no transaction is live by one load of a count of the live transactions. This is the coordinator's determination, told to the curator, who did not object. That the access is then plain, and not in the JVM's opaque mode, is the coordinator's default, which the curator has not decided.",
 "outside a transaction the access is not volatile. That is the coordinator's determination, told to the curator, who did not object. Each call of an array's `get` or `put` still asks the question. Where no transaction is live, one load of a count of the live transactions answers it. Two parts are the coordinator's defaults, which the curator has not decided: that the question is asked at each call, and not once at the caller's entry, and that the access is plain, and not in the JVM's opaque mode.")
t=t.rstrip('\n')+'\n\n'+c+"\n  by: the clarity pass; note: the re-sort, chunk step (read-whole-facts), held by the judge for one sentence and settled as the judge recommends (review-queue items 661, 686 and 687): the old text gave the whole price of the store's semantics to the curator to decide, though access that is not volatile outside a transaction is the coordinator's determination, told to him; left the entry: the milliseconds, the machine, the loads\n"
open('step.apply','w').write(t)
# ---- classes: F-589
t=open(R+'classes/final.apply').read()
t=rep(t,"A jar's name also holds each fact that its code took from another component (F-630).","A jar's name also holds each fact that its code took from another component (F-630). Beside a jar lies `X-<hash>.jar.asked`, with the classes that its code names and a digest of each group of facts that the component publishes.")
t=rep(t,"Limits: `fortress run` compares what lies beside the program's parts and refuses parts that do not fit together (`runtimeSystem/ProgramParts.java`), but it reads no source and opens no jar, so a jar that a tool wrote over runs as it is.","Limits: `fortress run` compares what lies beside the program's parts and refuses parts that do not fit together (F-673), but it reads no source and opens no jar, so a jar that a tool wrote over runs as it is.")
t=rep(t,"brought in line with climb batch 46's code, `d51a5be512` and `13c2345128`, before that batch's record.","brought in line with climb batch 46's code, `d51a5be512` and `13c2345128`, and held against that batch's record: `.asked` is its word, what a run compares is F-673's.")
t=rep(t,"`repository/ProgramPartsJUTest`, for the refusals of a run and for the wrappers;","`repository/ProgramPartsJUTest`, for the wrappers;")
t=rep(t,"; the check of a run and the wrappers, `perf-probes/facts-fields/REPORT.md`, \"3. The check at `run`\" and \"4. Decisions\".","; the wrappers, `perf-probes/facts-fields/REPORT.md`, \"4. Decisions\".")
open('classes.apply','w').write(t)
# ---- split F-444
k=open(R+'calls/splits/F-444/kept.md').read()
k=rep(k,"Left out is a declaration that a call of another member's own method already reaches.","Of the declarations that come to the checker's set, one that a call of another member's own method already reaches is left out; the checker's set stays whole.")
k=rep(k,"Where the chosen declaration's own method reaches every other, the call is compiled as a direct call of that method.","Where the set is the chosen declaration alone, the call is compiled as a direct call; a checker's set of two gets an overload method, also where one api declares both.")
k=rep(k,"A call reaches only the members of its own number of parameters, a parameter of tuple type counted as one, whatever its elements (R-1310).","A call reaches only the members with as many parameters as the chosen declaration, a parameter of tuple type counted as one, whatever its elements (R-1310).")
k=rep(k,"(`CodeGen.apiDeclarationAbove`, `genericCoverAbove`)","(`CodeGen.entryAboveCovered`)")
k=rep(k,"But where one component declares a plain function beside a generic one, such a call runs the plain one, which takes no static arguments (R-1257). A functional method that a generic trait declares at the trait's own static parameter, `m(self, x: T)` below another component's `m(self, x: Object)`, is left to the receiver's class, which does not run it (R-1675). ","But where one component declares both, such a call can run a declaration that the written static arguments leave out, as a plain function beside a generic one (R-1257). ")
k=rep(k,"(F-490, the dispatch in the receiver's class)","(F-455, the plan of the receiver's class)")
open('f444-kept.md','w').write(k)
n=open(R+'calls/splits/F-444/new-1.md').read()
n=rep(n,"**A compiled call of an api's function that a wider function of the same api covers calls the wider function.**","**A compiled call of an api's function that a wider function of the same api covers goes to the wider function's method.**")
n=rep(n,"and casts the result back; it does the same in an arm of a call's dispatch (F-444, the set that a compiled call dispatches over).","and casts the result back. That method is the component's dispatch method over its own functions below the wider one, so a narrower function that the component declares still runs. It does the same in an arm of a call's dispatch (F-444, the set that a compiled call dispatches over) and for the function as a value (F-473).")
n=rep(n,"How it works: `CodeGen.apiDeclarationAbove` finds a plain wider function and `CodeGen.genericCoverAbove` a generic one, both by `ExportChecker.uncoveredAbove`,","How it works: `CodeGen.entryAboveCovered` answers all three, with a plain wider function or a generic one, both found by `ExportChecker.uncoveredAbove`,")
open('f444-new.md','w').write(n)
note=open(R+'calls/splits/F-444/note.txt').read().strip()
open('f444-note.txt','w').write("the re-sort, chunk calls: "+note.removeprefix('the clarity pass: ')+"; held by the judge and settled with the sentences that the judge recommends; held against climb batch 46: R-1675 is repaired, `CodeGen.entryAboveCovered` answers for a call, an arm and a function value")
