<!-- The skeptic's review of the determinism fix's checker site, branch fix-checker-fn-order at fcbdd908b8, on the curator's three criteria (speed, smallest change, correctness): a fault found and fixed on the branch (b805dbbc02), and the fix landed as 9aacbb04ca. -->
# The checker's site of the determinism fix: the skeptic's review (2026-12-16)

Brief: the skeptic brief of 2026-12-16 (review `fix-checker-fn-order` at `fcbdd908b8`, in `/home/user/fortress-fnorder`, on the curator's three criteria and nothing else: could it slow the checker down; is it the smallest change that does the job; is it correct, no call checking or running differently and the order no longer varying; fix any fault in the worktree; no suite test; leave the disambiguator's overloadings list and `STypeEnv`'s type for an overloaded name unless a run shows them changing bytes or behaviour; land it if it passes). The worker's report: `CHECKER.md` beside this file. Base: `961ace7cb9`, whose `ProjectFortress` is `main`'s before the landing (`git diff 961ace7cb9 f0eb02c6a1 -- ProjectFortress` prints nothing) and the base build's `/home/user/fortress-base42` (`808c6ef236`).

## 1. Verdict

- **(1) Speed: passes.** The count stage: base 136.0 s, the worker's commit 127.0 s, the amended head 129.0 s, one run each, tables and outputs equal (section 2).
- **(2) Smallest change: passes.** One file, the site that makes the type; the comparator's four keys each have a job (section 3).
- **(3) Correctness: passes after one amendment.** The worker's commit fixed the order of the reference's type, but a reference with written static arguments to a name of several generic declarations still compiled to two different classes under the default hashes and `-XX:hashCode=0`: the code generator names it by the reference's overloading type and schema, which `addOverloadings` built from the overloadings in identity order. I fixed that on the branch (`b805dbbc02`). After it, every probe compiles to one set of classes under the default, `hashCode=0` and `hashCode=3`; no call's check or run changes (section 4).
- **Landed** as `9aacbb04ca` on `main`: the branch's file, by its path.

## 2. Could it slow the checker down

Read in the code: one sort of each reference's overloadings (`Functionals.scala:2324` on `main`), whose comparator (`declaredBefore`, `:2108`) reads two spans, makes file names only where two declarations lie in different files, and prints the arrows only where file name, line and column all tie. The amendment adds one call of `addOverloadings` per reference (`:2335`), whose duplicate-free intersections are computed once more and dropped (`SExprUtil.scala:124-149`, a syntactic comparison of each pair).

The count stage, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/skc/$N.txt $W/tmp/skc/$N`, each in a call set up for its tree, one after another, nothing else of mine running beside it. Machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000; booted 2026-12-16 01:05:03 (the boot of the worker's timings); OpenJDK 25.0.5.1; `FORTRESS_THREADS=1`.

| run | code | real | load at start |
|---|---|---|---|
| base | `/home/user/fortress-base42`, `808c6ef236` | 2m15.983s | 0.04 |
| change | `/home/user/fortress-fnorder`, `fcbdd908b8` | 2m6.997s | 1.20 |
| pass | `/home/user/fortress-fnorder`, the amendment (`b805dbbc02`'s code) | 2m8.969s | 2.01 |

The worker's were 119.0 s and 117.4 s; mine are in the same order of size. `diff base.txt change.txt` and `diff base.txt pass.txt` print nothing; the three `run.txt` files, each tree's path replaced by `TREE`, are equal (34 lines). The table: every api 0, `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`.

## 3. Is it the smallest change

- **The site.** The intersection that the class files carry is made where the checker types a reference to an overloaded name (`Functionals.scala:2322-2336` on `main`). The two other sites, `STypeEnv`'s binding (the review's proposal; the worker showed by an instrument that the measured compile never evaluates it, `CHECKER.md` section 3) and the disambiguator (a phase that walk runs too), are each larger in reach or do not change the output. The fix sorts at the site, in one file.
- **The comparator.** Four keys, each with a job: the file's name without its folder, so that the order does not follow where the tree sits on disk (as `PLACE_ORDER` does, F-354); line and column, the declaration's place; the printed arrow, so that two overloadings of one place still have one order. Equal file names compare as 0 without making two `File`s; the arrow is printed only on a tie of the first three. This is not more than the job needs: without the last key a tie would keep the identity order.
- **The amendment** (section 4.2) changes two lines and a comment: the sorted list is kept in a value, `byPlace`, and passed to `addOverloadings` for the type and schema, then the reference's overloadings are put back in their order by a second call with `skipOverloads` (`SExprUtil.scala:138-143` keeps the type and schema). Sorting the overloadings themselves would be one call shorter, but calls read that list (section 4.3).
- No test was added, as the brief says.

## 4. Correctness

### 4.1 The order no longer varies

Each run compiles in a JVM of its own, with a fresh copy of `/home/user/fortress-fnorder/default_repository/caches`. "old" puts the base build's 32 `Functionals*.class` files ahead of the tree's build on the class path, "fix1" the 32 of `fcbdd908b8`'s build, "new" none (the amended build), so all compile in one tree and their jars compare entry by entry (names and bytes). Hash modes: none (def), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` (h0), the same with `=3` (h3).

- **The link test route** (`fortress junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test` from `ProjectFortress/`, `FORTRESS_THREADS=4`), the worker's route of `CHECKER.md` section 5:

```
o-def vs o-h0: entries 2/2, classes 2, 2 differ    XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class, XXXOverloadedFnValueCaptured.class
o-def vs o-h3: 0 differ
n-def vs n-h0: 0 differ        (fix1)
n-def vs n-h3: 0 differ        (fix1)
n2-def vs n2-h0: 0 differ      (new)
n2-def vs n2-h3: 0 differ      (new)
o-def vs n2-def: 0 differ      (fix1's n-def too)
```

  Every run: `OK (2 tests)`. In `javap -v`, old under h0 names `Intersection⟦Arrow⟦Any,ZZ32⟧,Arrow⟦ZZ32,ZZ32⟧⟧`, every other run `Intersection⟦Arrow⟦ZZ32,ZZ32⟧,Arrow⟦Any,ZZ32⟧⟧`. This reproduces the worker's table.

- **Above four declarations**, where the disambiguator's order is no hash draw but a hash set's order of the names, which hold the source's path (`CHECKER.md` section 2, step 3). `SkFive`, compiled with `bin/fortress compile` and run with `bin/fortress run`:

```
component SkFive
export Executable
object O end
hh(x: ZZ32): ZZ32 = 1
hh(x: String): ZZ32 = 2
hh(x: Boolean): ZZ32 = 3
hh(x: RR64): ZZ32 = 4
hh(x: Any): ZZ32 = 5
run(): () = do
    z: ZZ32 = 5
    r: RR64 = 1.5
    f = hh
    assert(f(z), 1, "ZZ32")
    assert(f("s"), 2, "String")
    assert(f(true), 3, "Boolean")
    assert(f(r), 4, "RR64")
    assert(f(O), 5, "Any")
    println("PASS")
  end
end
```

  Old, fix1 and new each compile (exit 0) and print `PASS`, under def and h0. Old def against old h0: 0 differ; fix1 def against fix1 h0, new def against new h0, fix1 against new: 0 differ. Old against fix1: `SkFive.class` differs, and `javap -c -l -p` shows one line apart, the local variable table's type of `f`: old `Intersection⟦Arrow⟦FRR64,FZZ32⟧,Arrow⟦FZZ32,FZZ32⟧,Arrow⟦String,FZZ32⟧,Arrow⟦Any,FZZ32⟧,Arrow⟦FBoolean,FZZ32⟧⟧`, new `Intersection⟦Arrow⟦FZZ32,FZZ32⟧,Arrow⟦String,FZZ32⟧,Arrow⟦FBoolean,FZZ32⟧,Arrow⟦FRR64,FZZ32⟧,Arrow⟦Any,FZZ32⟧⟧`, the order of declaration. The instructions are equal.

### 4.2 The fault, and its fix

A reference with written static arguments to a name of several generic declarations, `SkGen`:

```
component SkGen
export Executable
gg[\T extends Object\](x: T): T = x
gg[\T extends Object\](x: T, y: T): T = y
app(g: ZZ32 -> ZZ32, x: ZZ32): ZZ32 = g(x)
run(): () = do
    f = gg[\ZZ32\]
    assert(f(3), 3, "one")
    assert(f(3, 4), 4, "two")
    println("PASS")
  end
end
```

By `fcbdd908b8`'s build: def against h0, `entries 5/5, classes 3, 1 differ: SkGen.class`. In `javap -v`, the two differ in the class of the closure field that `run` reads and in its descriptor: `…$✚Intersection⟦Arrow⟦T,T⟧,Arrow⟦Tuple⟦T,T⟧,T⟧⟧` and `L\=Intersection⟦Arrow⟦FZZ32,FZZ32⟧,Arrow⟦Tuple⟦FZZ32,FZZ32⟧,FZZ32⟧⟧;` under def, the reverse under h0. The cause, read in the code: `CodeGen.forFnRef` names a reference with static arguments by `x.getOverloadingSchema()` and `x.getOverloadingType()` (`compiler/codegen/CodeGen.java:5470-5471`), which `SExprUtil.addOverloadings` builds from the overloadings in their list order (`scala_src/useful/SExprUtil.scala:128-137`, `:146`), the disambiguator's identity order. The worker's sort reached the reference's type only. Old def against old h0 drew one form in my runs (0 differ); the draw is the JVM's, as the worker's "Rules for the skills" says.

The fix (`b805dbbc02` on the branch): the sorted list, `byPlace`, gives the type and, through `addOverloadings(fn, byPlace, false)`, the overloading type and schema; `addOverloadings(…, checkedOverloadings, true)` then puts the reference's overloadings back in their order and keeps that type and schema. By the amended build: def against h0, def against h3: 0 differ; against fix1's def draw: 0 differ. Every build's `SkGen` compiles (exit 0) and dies at its run, `java.lang.NoClassDefFoundError: T` (Defects).

The two sites that the brief names stay as they were: the reference's own overloadings keep the disambiguator's order, and `STypeEnv`'s binding is not touched. The run above is of a third reader of that order, the overloading type and schema, which the amendment covers; no run of mine shows bytes or a behaviour that depends on the two.

### 4.3 No call checks or runs differently

Read in the code, then measured:

- **Calls through the name** read the reference's overloadings (`getCandidatesForFunction`, `Functionals.scala:2079-2093`), and the call's rewrite of its callee replaces the callee's overloading type and schema with its own (`STypesUtil.rewriteApplicand`, `addOverloadings(fn, overloadings, skipOverloads)`, called with `false` at every call site of `Functionals.scala`; the coercion oracle's call with `true` makes its own reference, `CoercionOracle.scala:438-451`). Neither commit changes the overloadings' order, so a call's candidates, its messages and its reached overloadings (`STypesUtil.reachedOverloadings`) are as before. The phase that marks overloaded calls sorts the overloadings itself (`compiler/OverloadRewriteVisitor.java:109`, by unambiguous name, then type), so the order the checker leaves never reaches an overload set.
- **Calls on a value of the intersection type,** as `f(z)`, take its arrows as candidates without a declaration (`:2094-2098`), sorted by place with all of them at `("", 0, 0)` (`:1022-1027`), and a tie among minimal candidates of which one has no declaration keeps the first (`:1349-1354`). So the intersection's order can decide such a tie. Up to four declarations, the old order was a hash draw, so the new order is one the old code could draw; above four, `SkFive` checks and runs as before (4.1). A tie among the arrows of a set that the overloading rules accept needs two applicable arrows of which neither is more specific, which the Meet Rule's covering declaration prevents; the worker's audit found none in the library's check (`CHECKER.md` section 6). Read in the code and audited there; no run shows such a tie.
- **The code generator** reads the arrows' order where it picks the declaration that a receiving arrow type takes (`declarationReceivedAt`, `CodeGen.java:5339`: the least applicable domain, unique in a valid set) and where it joins the arrows' parameter and return types for a value that no arrow type receives (`OverloadSet.getArrow`, `getSignature`). `OverloadedFnValue` (worker, old against fix1) and `SkFive` (4.1) show equal instructions.
- **The one library.** The base build `/home/user/fortress-base42`, rebuilt at `92e13d3fd4` (the landing and its record), compiled the one library's fourteen components with `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`: `OK (14 tests)`. Its jars against the ones that the same tree held at `808c6ef236`, compiled by the base's code under the default hashes, entry by entry: 14 jars, 2,196 classes, 0 differ.
- **The suites.** `ant testQuick` on the amended code (`66fd67d2db`, whose code is `b805dbbc02`'s but for the whitespace of one blank line, restored by the amend): `BUILD SUCCESSFUL`, `Total time: 12 minutes 22 seconds`; `LibraryJUTest` `Tests run: 86, Failures: 0, Errors: 0`, `OtherCompilerJUTest` `Tests run: 263, Failures: 0, Errors: 0`, `CompilerJUTest` `Tests run: 2114, Failures: 0, Errors: 0`. The count stage: section 2.

### 4.4 The comparator

`declaredBefore` is a lexicographic order on (the file's name without its folder, line, column, printed arrow): its first test compares 0 for equal file names, and equal names have equal folder-free names, so the shortcut agrees with the key. It is a strict weak order, so `sortWith`'s stable merge sort cannot fail on it, and only overloadings equal on all four keys keep their input order. A file name is never null here: `SourceLoc.hashCode` and `Span.equals` already read it (`nodes_util/SourceLoc.java:27`, `nodes_util/Span.java:147`).

## Defects

- **`f = gg[\ZZ32\]` dies compiled** (section 4.2): `fortress compile` exits 0 and `fortress run SkGen` dies at the component class's load, `java.lang.NoClassDefFoundError: T` (`Caused by: java.io.IOException: Resource not found : T.class`, `InstantiatingClassloader.readResource`); the class calls `SkGen.gg:(LT;)LT;` and `SkGen.gg:(LT;LT;)LT;`, descriptors with the static parameter in them. Walk runs it and prints `PASS`. Measured at the base's code, at `fcbdd908b8` and at `b805dbbc02`; no ledger row that I found holds it (`ledger-find` of `NoClassDefFoundError`, of `written static arguments overloaded`, of `static arguments value several declarations`; R-1009 is the checker's refusal without written static arguments). Draft row, not added (the brief writes no row but R-1487's close):

      | ? | compiled, a reference with written static arguments to a name of several generic declarations, bound to a variable, dies when its component class loads, 'NoClassDefFoundError: T': `f = gg[\ZZ32\]` for `gg[\T extends Object\](x: T): T` beside `gg[\T extends Object\](x: T, y: T): T` (walk runs it) | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/functions.tex`, "Function Applications" | none | the skeptic of the determinism fix's checker site | siblings: 1009, 1421. The component class calls `gg:(LT;)LT;` and `gg:(LT;LT;)LT;`, with the static parameter in the descriptors. At 961ace7cb9 and after 9aacbb04ca. |

- **The two sites the brief names:** unchanged; read in the code, no run shows bytes or behaviour that depend on them (`CHECKER.md`, "Defects").

## Sentences of the specification made false

None: the change orders the elements of an intersection type, which the specification does not order.

## Decisions

- **The amendment keeps the reference's overloadings in their order and sorts only its type, overloading type and schema.** Ways: (a) sort the overloadings and pass them everywhere, one call shorter; (b) what I did. Calls read the overloadings: their messages list candidates in that order, and `reachedOverloadings` appends in it, so (a) changes what calls through a name of more than four declarations write; (b) changes nothing that a call reads. No decision of the curator covers it.
- **The commit amended on the branch** to restore one blank line's whitespace that my edit had dropped, so the diff holds no whitespace change; `ant testQuick` ran on the commit before that amend (same classes).

## For FACTS

1. **F-354's checker exception** is fixed by `9aacbb04ca` at `scala_src/typechecker/impls/Functionals.scala`; the entry is rewritten by this landing (the brief).
2. The defect above, if the draft row is added.

## Commands

- **The old code in the same tree for a Scala change of one file:** the worker's (`CHECKER.md`, "Commands"), also for the fix's first commit beside its amendment: copy each build's `Functionals*.class` into its own folder and put it ahead of the build on the class path of `java … com.sun.fortress.Shell compile`, with a fresh copy of the tree's caches as `-Dfortress.caches` and `FORTRESS_CACHES`; `bin/fortress run P` with the same `FORTRESS_CACHES` runs it.

## Rules for the skills

- A fix of an order that the code generator writes needs a probe of each node field that carries the order, not only the expression's type: here the same intersection was written twice, as the reference's type and as its overloading type and schema, and the code generator reads the second only for a reference with written static arguments.

## Questions for the curator

None beyond the draft row: add it, or leave the defect in this report.
