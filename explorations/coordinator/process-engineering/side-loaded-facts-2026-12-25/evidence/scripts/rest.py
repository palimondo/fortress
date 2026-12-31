import re
D='/home/user/fortress/explorations/coordinator/'
T=open(D+'FACTS.md').read()+open(D+'POSITIONS.md').read()
out=[]
def e(k): return re.search(r'^- '+k+r' .*$',T,re.M)[0]
def do(k,note,*subs):
    s=e(k)
    for a,b in subs:
        assert s.count(a)==1,(k,s.count(a),a[:80]); s=s.replace(a,b)
    out.append(s+'\n  by: the clarity pass; note: '+note)
R41='a fault that the record landing of climb batch 41 left, reported by the blind replay of its check of 2026-12-25'
R44='a fault that the record landing of climb batch 44b left, reported by the blind replay of its check of 2026-12-25'
do('F-151',R44+'; the sentence that `Number` does not tell the checker that an element type excludes `String` was false: `trait String` excludes `Number` and `AnyMultiplicativeRing` (Library/FortressLibrary.fss)',
 ("`Number` stays in the bound, though, with no `comprises` clause (F-324), it does not tell the checker that an element type excludes `String`. The four juxtapositions of a vector or a matrix with a scalar `T`, in either order, stand beside the library's juxtapositions with a `String`, and the checker finds no error in them (F-53); no run measures what keeps a scalar `T` apart from `String`.",
  "`Number`, which has no `comprises` clause (F-324), stays in the bound. The four juxtapositions of a vector or a matrix with a scalar `T`, in either order, stand beside the library's juxtapositions with a `String`, and the checker finds no error in them (F-53). A scalar `T` is no `String`, since `String` excludes `Number` and `AnyMultiplicativeRing`, which `MultiplicativeRing[\\T\\]` extends; that this is what the checker goes by is read in the library, and no run measures it."))
do('F-334',R44+': the cut that its writer reported had not reached the file; the sort that this order replaced and its crash (R-929) are history',
 (" On the one library the checker's errors are those of the sort it replaced; that sort's crash in `value object Char`, \"Comparison method violates its general contract!\" (R-929), is gone: the distance checks `Char` to its end, `#crash none`.",""))
do('F-635',R44+': the opening was false as a fact, since `SExprUtil.exitValues` searches for exits with a plain `Walker`',
 ("**A walk over the checked tree that looks for declarations or expressions extends `ExpressionWalker`, which passes over types and references.** `scala_src/useful/ExpressionWalker.scala`. A checked reference","**`ExpressionWalker` walks the declarations and expressions of a checked tree and passes over its types and references.** `scala_src/useful/ExpressionWalker.scala`. The checker's four searches of a whole component's tree extend it; `SExprUtil.exitValues`, which looks for the exits of one label, does not. A checked reference"))
do('F-83',R41+': the opening named only where the types stand, and no search for `rangeContains` found it',
 ("**The interpreter's library declares the trait `String` in `FortressLibrary`, and the string objects and their traits in `String.fss` and `FlatString.fss`.**","**The interpreter's library declares the trait `String` in `FortressLibrary` and the string objects in `String.fss` and `FlatString.fss`; a string's `left` and `right` answer `Just`, and `rangeContains` and `IN` look at every index of the range.**"))
do('F-99',R41+': the opening named only the thread count, though F-107 sends its reader here for the heap and the stacks',
 ("**The gate's thread count is pinned in the build file for the two suites, not in the calling shell.**","**The two suites' thread count, and the heap and stacks of a compiled test's run, are pinned in `build.xml`, not in the calling shell.**"))
do('F-291',R41+': the clause on R-1465 is F-70\'s claim and says nothing of the bound `Any`',
 ("; a bound that names a static parameter that the call does not write, as a generic functional method's bound naming its type's parameter, is not checked (R-1465); the compile command's bound is `Any` (F-296).","; the compile command's bound is `Any` (F-296)."))
do('F-492',R41+": 'red on the base' names a base that the entry does not",
 ("`one_library_tests/GrammarApiTemplatesUse.test`, red on the base with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'.","`one_library_tests/GrammarApiTemplatesUse.test`; where a walk enters the grammar, it fails with 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null'."))
do('F-493',R41+": 'old code and new' compares with the code before a batch",
 (" and the team's seventeen grammar programs print the same, old code and new.","."),("\"1. What changed and why\" and \"4. R-290, traced\";","\"1. What changed and why\", \"4. R-290, traced\" and \"7. The team's programs, old against new\";"))
do('F-504',R41+': the old code against the new is history',
 ("`one_library_tests/GrammarIdGapReadUse.test`, red on the base with the compiled checker's crash on the grammar api (F-492), green after; under walk the old code dies on its program, rc=1, and the new prints `PASS`.","`one_library_tests/GrammarIdGapReadUse.test`; under walk its program prints `PASS`."))
do('F-506',R41+": 'not timed at four threads' let a reader conclude that the leaf was timed at one",
 ("the product's leaf in each dimension, as in the tree, is not timed at four threads, and with","the product's leaf in each dimension, as in the tree, is timed at no thread count, and with"),
 ("whose loops were lengthened to stay parallel at the new default","whose loops were lengthened to stay parallel at the default of 16"))
do('F-487',R41+": 'today's values'",
 ("and under walk their quick and full checks pass with today's values.**","and under walk their quick and full checks pass.**"))
do('F-12',R41+': the cell was left out, which the report names first (perf-probes/boxing/REPORT.md, section 5)',
 ("the report counts four allocations per iteration, an interface call to the native wrapper and the casts; these three are the part that unboxed doubles and `double[]` would attack.","the report counts the volatile cell itself, four allocations per iteration, an interface call to the native wrapper and the casts; these four are the part that unboxed doubles and `double[]` would attack."))
do('F-488',R41+': the third session on the floor F1 was left out (perf-probes/unboxing-slice2/REPORT.md, section 1, row f1: 12.93 and 12.61 ms)',
 ("the step took 12.7 to 14.4 ms in C4 and 12.9 to 14.1 ms in C5 at one thread, in two sessions, about 113 to 127 times F-355's Java step with Adam, 0.113 ms.","the step took 12.7 to 14.4 ms in C4 and 12.6 to 14.1 ms in C5 at one thread, in three sessions, about 112 to 127 times F-355's Java step with Adam, 0.113 ms."),
 ("and the 113 to 127 times divides","and the 112 to 127 times divides"),
 ("in the sessions of the unboxing slices 3 and H.","in the sessions of the unboxing slices 2, 3 and H."),
 ("the floor F1, `perf-probes/unboxing-slice3/REPORT.md`, \"1. The numbers\", and `perf-probes/unboxing-sliceH/REPORT.md`, \"1. The numbers\".","the floor F1, `perf-probes/unboxing-slice2/REPORT.md`, `perf-probes/unboxing-slice3/REPORT.md` and `perf-probes/unboxing-sliceH/REPORT.md`, \"1. The numbers\"."))
DEF=" Open defect, read in the code and shown by no run: `instantiateMethodApart` (`scala_src/useful/STypesUtil.scala:2455`, R-627's renaming apart) builds its renamed static parameters with `NF.makeStaticParam`, which drops their lower bounds, so a call where such a lower bound decides whether the method applies would be judged without it (inferred)."
do('F-503',R41+': the defect of `instantiateMethodApart` is F-226\'s, which describes that function; functional methods, this entry\'s subject, do not go through it',
 (DEF,""),("the renaming apart at a written static argument and the dropped lower bounds,","the renaming apart at a written static argument,"))
do('F-226',R41+': took the open defect of `instantiateMethodApart` from F-503',
 ("so a call of an inherited method by its bare name inside a trait gets the same renaming.","so a call of an inherited method by its bare name inside a trait gets the same renaming. Open defect, read in the code and shown by no run: `STypesUtil.instantiateMethodApart`, which does this renaming, drops the lower bounds of the static parameters that it renames, so a call where such a bound decides whether the method applies would be judged without it (inferred; `compile-ladder/rung-checker-static-name-capture/SKEPTIC.md`, \"3. The defect, fixed: R-1436 at a written static argument (`f9234b30f3`)\")."))
do('F-18',R41+': one sentence said twice that no instance gets a `double[]` field, and a line range of a past commit',
 ("No loader of the tree gives an instance a `double[]` field; a scratch rewrite in `readAndExpandGenericThing` that gives `PrimitiveArray⟦RR64,n⟧` one, way A4 of array decision A, runs and is measured, but it finds that class by its name,","A scratch rewrite in `readAndExpandGenericThing` that gives `PrimitiveArray⟦RR64,n⟧` a `double[]` field, way A4 of array decision A, runs and is measured, but it finds that class by its name,"))
do('F-107','the entry named a skill, which an entry does not do; reported by the same replay',
 ("`env.sh` and the `fortress-repo` skill's setup lines set `JAVA_FLAGS` to 4 GB with 64 MB stacks.","A shell that is set up for the gate's runners (`env.sh`, F-203) sets `JAVA_FLAGS` to 4 GB with 64 MB stacks."))
s=e('F-32'); i=s.index("At `a1f8c4b8b`, before any binding moved,"); j=s.index("Detail: the classes that nothing binds")
print(s[i:j]); 
do('F-32',R41+": the count of the 449 bindings before any had moved is history",
 (s[i:j],"The bindings of the arrays' store (F-333), of threads, `abort` and the task trace (F-335) and `System`'s arguments name helpers too. "))
do('F-619',"climb batch 46 changed what this entry says: a native operation's helper stands in the tree from the check on (`d51a5be512`), and the stack-map frames ask for a second kind of fact (`13c2345128`); left by that batch's record, and named by the judge of the chunk checker",
 ("Today these class files take one kind of fact, the body of a function or method, and only the folding of numerals asks for it, to learn what a numeral coercion does (F-630, what a component publishes). Among the later readers in the probe's design are the call of a native operation, whose Java method a published body already names, and the layout of a value type, whose fields need a new kind of fact.",
  "These class files take two kinds of fact: the body of a function or method, which the folding of numerals asks for, to learn what a numeral coercion does, and the headers of a type's classes, which the registry of stack-map frames asks for (F-630, what a component publishes). Among the later readers in the probe's design are the call of a native operation, whose Java method a published body already names, and the layout of a value type, whose fields are published and which nothing asks for yet."),
 ("Until the phase OVERLOADREWRITE, a call of a native operation names an import's alias and not the helper's class, method and descriptor, and the tree does not say which component's operator a call reaches.",
  "Until the phase OVERLOADREWRITE, the tree does not say which component's operator a call reaches. The Java method of a `builtinPrimitive` body stands in the tree from the check on, class, method and descriptor (F-298); a call of a method that an `import java` names stands there under the import's alias."),
 ("reading a native helper's name from the tree that `fortress typecheck` or `fortress desugar` leaves, or a field's type from a tree before the check.","reading a native helper or a field's type from a tree before the check, or which operator a call reaches from one before the last phase."))
# repoints of the sixteen
do('F-34','repoint: F-443 names no class that fails as it loads or at the verifier (the re-sort, chunk calls)',("such a class can stand between the library's jars and a run (F-443).","such a class can stand between the library's jars and a run."))
do('F-333','repoint: the condition that F-497 now states',("neither way makes microGPT's step faster at one thread while its reads return boxes (F-497,","neither way makes microGPT's step faster at one thread while its reads return boxes and its access is volatile (F-497,"))
do('F-517','repoint: F-498 now says which part the coordinator determined and which part is open',("(F-498, the price of those semantics, the curator's to decide)","(F-498, the price of those semantics, and what of them is decided)"))
do('P-204','a fact alone, the decision stands: F-519 counts eleven places since climb batch 46',("written in twelve places (F-519)","written in eleven places (F-519)"))
do('P-212','a fact alone, the decision stands: F-634 holds a past measurement',("(F-634 gives what it takes now)","(F-634 gives what it took once the checker kept its answers)"))
do('P-186','a pointer alone, the decision stands: F-350 describes the splits as they are now',("(F-350, F-356, F-489)","(F-356, F-489)"))
do('P-188','a citation alone, the decision stands: the lines hold `CONVERSE` now',("`Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151`, and","`Library/FortressLibrary.fsi:109`, `:117`, `:140`, `:151` at `76ef521a4`, and"))
do('P-189','a citation alone, the decision stands: the lines hold `SQCAP` now',("(`Library/FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`)","(`Library/FortressLibrary.fss:145-146`, `:156`, `:192-193`, `:203-204`, `:218`, at `76ef521a4`)"))
open('/tmp/claude-0/s/118795807115/scratchpad/overnight/apply16/rest.apply','w').write('\n\n'.join(out)+'\n'); print(len(out))
