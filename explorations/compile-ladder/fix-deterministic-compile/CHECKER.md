<!-- The determinism fix's checker site: where an overloaded function value's intersection type takes the order of its arrows from the JVM's identity hashes, the review's proposal judged, the fix on branch fix-checker-fn-order, and the comparisons and stages before and after. -->
# The checker's site of the determinism fix: an overloaded function value's intersection (2026-12-16)

Brief: the worker brief of 2026-12-16 (fix the one site that `808c6ef236` left, `XXXOverloadedFnValueCaptured`'s intersection; find the cause by reading; judge the proposal of `evidence/fable-review.md`, section 4; the smallest fix that makes the order come from the program; no new test; the count stage and `ant testQuick`; do not land). Worktree `/home/user/fortress-fnorder`, seeded from the base build `/home/user/fortress-base42` (`808c6ef236`), branch `fix-checker-fn-order` cut from `main` at `961ace7cb9`, whose code is the base build's (`git diff --stat 808c6ef236 961ace7cb9 -- ProjectFortress Library build.xml bin` prints nothing).

## 1. Summary

- **Branch and commit:** `fix-checker-fn-order` at `fcbdd908b8` in `/home/user/fortress-fnorder`, not pushed, not landed. One file of the checker, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, 20 lines in, 2 out (section 4 gives the whole diff).
- **Cause:** the intersection that the class files carry is not made in `STypeEnv`. The checker makes it where it types a reference to an overloaded name, from the reference's overloadings in their list order (`Functionals.scala:2306-2307` at the base). The disambiguator makes that list from the component index's functions, which hash by identity (section 2).
- **The review's proposal** (sort `fns` in `STypeEnv.extractFunctionBindings`, keep the order through to the intersection) is aimed at a binding that this program's compile never evaluates: an instrument counted no evaluation of it for a name of more than one declaration, and the proposal built into a scratch copy still wrote both forms (section 3). Not taken.
- **Fix:** sort the reference's overloadings by the place of each declaration (the file's name without its folder, the line, the column, then the printed arrow) before the intersection is made. Only the intersection's order changes.
- **Before and after:** before, the link test's compile writes `Intersection⟦Arrow⟦ZZ32,ZZ32⟧,Arrow⟦Any,ZZ32⟧⟧` under the default identity hashes and the reverse under `-XX:hashCode=0` (2 classes differ); after, the same classes under the default, `hashCode=0` and `hashCode=3`, equal to the base's default draw (section 5).
- **Stages:** the count stage's tables and outputs are equal for the base build and the change (total 0), 119.0 s against 117.4 s; `ant testQuick`: `BUILD SUCCESSFUL`, compiler 2,114, othercompiler 263, library 86 tests, no failure (section 7).

## 2. The cause

Read in the code, then traced by an instrument (scratch copies compiled ahead of the build, `compiler.md`'s quick loop; never in the tree). Lines at the base, `961ace7cb9`:

1. `ExprDisambiguator.scala:440` (a name read as a variable) and `:491` (a `FnRef`) build a reference's overloadings as `toSet(env.unambiguousFunctionNames(name)).toList`.
2. `TopLevelEnv.unambiguousFunctionNames` maps `_current.functions().matchFirst(name)` (`compiler/disambiguator/TopLevelEnv.java:465`), then each imported api's, to unambiguous names and wraps them with `CollectUtil.asSet` (`:486`), which keeps their iteration order (an `IterableSet`, read in `plt.jar` with `javap`). The relation is an `IndexedRelation` of `Function`s (`scala_src/typechecker/IndexBuilder.scala:158-159`), and no class of `compiler/index/` defines `hashCode`, so the declarations of one name come in identity-hash order.
3. `toSet` (`scala_src/useful/Sets.scala:29-30`) makes a Scala `Set`: up to four elements it keeps that order; above four it is a hash set ordered by the names' structural hashes, and a name's text holds the source's path relative to the tree, or its absolute path outside it (`nodes_util/NodeFactory.java:442-458`, `:470-472`).
4. The checker types the reference at `Functionals.scala:2306-2307`: `checkedOverloadings.map(_.getType.unwrap)`, then `NF.makeMaybeIntersectionType(toJavaList(...))`, which keeps the list's order. The code generator writes that type into the component class's cast, the closure's constructor descriptor and the local variable table (`javap`, section 5).

The instrument printed, at step 4, the overloadings and the intersection (a direct compile of `XXXOverloadedFnValueCaptured.fss`, the instrumented copy ahead of the build):

```
default:          INSTR2 hh at .../XXXOverloadedFnValueCaptured.fss:10:9 ovl=List(_|ProjectFortress|compiler_tests|XXXOverloadedFnValueCaptured.fss:5:1-21@186ea0b8, ...:6:1-21@16bb8819) -> AND(ZZ32->ZZ32,Any->ZZ32)
-XX:hashCode=0:   INSTR2 hh at .../XXXOverloadedFnValueCaptured.fss:10:9 ovl=List(...:6:1-21@16bb8819, ...:5:1-21@186ea0b8) -> AND(Any->ZZ32,ZZ32->ZZ32)
```

`hashCode=1`, `2`, `3` and `4` drew the default's order. The plain base build's direct compile drew the default's order under every one of these modes, `hashCode=0` included; the instrument's classes changed what the JVM hashed first (section 5 shows the plain build drawing both orders by another route).

## 3. The review's proposal, judged

The review reads the mechanism in `STypeEnv.extractFunctionBindings` (`scala_src/typechecker/staticenv/STypeEnv.scala:296-344`): the ambiguous binding of an overloaded name, whose type is the intersection of its declarations' arrows, put through `toJavaSet`. Its reading of that code is right: `fns` is in identity order, and `toJavaSet` puts the arrows into a `java.util.HashSet`. But that binding's type is read only where the checker looks up the plain name (`getTypeFromName`, `STypeChecker.scala:339-348`), and the disambiguator rewrites a reference to a function name into a `FnRef` with overloadings (`ExprDisambiguator.scala:437-449`, `:486-497`), whose type the checker makes itself (section 2, step 4). Two runs show it:

- An instrumented copy of `STypeEnv` that prints each evaluation of the ambiguous binding's type with more than one function printed nothing while `XXXOverloadedFnValueCaptured` compiled, under the default and under `hashCode=0` to `4`; the copy of `Functionals` beside it printed the lines of section 2.
- The proposal built into a scratch copy of `STypeEnv` (sort `fns` by the file's name without its folder, line, column, then the printed functional; `oTypes.distinct` in place of `toJavaSet`), run by the link-test route of section 5: `OK (2 tests)` under both modes, and `entries 2/2, classes 2, 2 differ` between the default and `hashCode=0`.

So the proposal's key is the right one, and I took it, but at the site that makes the type. The ambiguous binding keeps its identity order. Of the other readers of `fns`' order there, the modifiers are read in the code only ("Defects"), and the binding's list of functions has no reader for a plain name: `getFnIndices` is called with unambiguous names only (`Functionals.scala:101`, `:2365`, `:2377` at the base), and `getFnIndicesFromName` (`STypeChecker.scala:388`) has no caller.

## 4. The fix

Commit `fcbdd908b8`, on `fix-checker-fn-order`:

```diff
@@ -2099,6 +2099,23 @@ trait Functionals { self: STypeChecker with Common =>
     })
   }
 
+  /**
+   * Whether the overloading o is declared before p: by the place of its
+   * unambiguous name, the name of its file without the folder, then its line
+   * and column, then by its printed arrow.  It reads no identity hash and no
+   * folder.
+   */
+  private def declaredBefore(o: Overloading, p: Overloading): Boolean = {
+    val a = NU.getSpan(o.getUnambiguousName)
+    val b = NU.getSpan(p.getUnambiguousName)
+    var c = if (a.getFileName == b.getFileName) 0
+            else new java.io.File(a.getFileName).getName.compareTo(new java.io.File(b.getFileName).getName)
+    if (c == 0) c = Integer.compare(a.getBegin.getLine, b.getBegin.getLine)
+    if (c == 0) c = Integer.compare(a.getBegin.column, b.getBegin.column)
+    if (c == 0) c = o.getType.unwrap.toString.compareTo(p.getType.unwrap.toString)
+    c < 0
+  }
+
   // ---------------------------------------------------------------------------
   // CHECK IMPLEMENTATION ------------------------------------------------------
 
@@ -2302,8 +2319,9 @@ trait Functionals { self: STypeChecker with Common =>
         return expr
       }
 
-      // Make the intersection type of all the overloadings.
-      val overloadingTypes = checkedOverloadings.map(_.getType.unwrap)
+      // Make the intersection type of all the overloadings, its arrows in the
+      // order of their declarations (declaredBefore).
+      val overloadingTypes = checkedOverloadings.sortWith(declaredBefore).map(_.getType.unwrap)
       val intersectionType = NF.makeMaybeIntersectionType(toJavaList(overloadingTypes))
       // val intersectionType = analyzer.meet(overloadingTypes)
```

The place is the unambiguous name's, because an arrow carries no place: `makeArrowFromFunctional` gives it `NF.typeSpan` (`scala_src/useful/STypesUtil.scala:236`), and the unambiguous name is made with the declaration's span (`NodeFactory.java:470-472`, `:490-492`); the api's qualification keeps that span (`NodeFactory.java:1489-1491`, `:1933-1936`). The overloadings themselves, which the reference keeps and every call through the name reads (`getCandidatesForFunction`, `Functionals.scala:2087-2093`), keep their order.

## 5. Before and after

Each run compiles in a JVM of its own, with a fresh copy of the tree's `default_repository/caches` as `FORTRESS_CACHES` and `-Dfortress.caches`, `FORTRESS_THREADS=4` for the junit route and 1 for the direct compile. Two routes:

- **link test route:** from `ProjectFortress/`, `java $(grep -v '^#' ../bin/fortress_jvm_flags) -Xmx4g -Xss64m [hash flags] -Dfile.encoding=UTF-8 -Dfortress.caches=$P -cp "$(../bin/fortress_classpath | tail -1)" com.sun.fortress.Shell junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test`;
- **direct compile:** `bin/fortress compile compiler_tests/XXXOverloadedFnValueCaptured.fss`, with the hash flags in `JAVA_FLAGS`.

Hash flags: none (default), `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, the same with `=3`. Jars compared entry by entry (names and bytes, a small `zipfile` script in scratch, as `jarcmp.py` does).

| | default | `hashCode=0` | `hashCode=3` |
|---|---|---|---|
| link test route, base code | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `⟦Any,ZZ32⟧` first; `OK (2 tests)`; against default `2 differ` | as default; `0 differ` |
| direct compile, base code | `⟦ZZ32,ZZ32⟧` first | as default, `0 differ` | as default, `0 differ` |
| link test route, fixed (`fcbdd908b8`'s build) | `⟦ZZ32,ZZ32⟧` first; `OK (2 tests)` | `0 differ`; `OK (2 tests)` | `0 differ`; `OK (2 tests)` |
| direct compile, fixed | `⟦ZZ32,ZZ32⟧` first | `0 differ` | `0 differ` |

```
bj-def vs bj-h0: entries 2/2, classes 2, 2 differ, 0 in one only      # base, link test route
   differs: XXXOverloadedFnValueCaptured$\=fn@12\!9-15\!4.class
   differs: XXXOverloadedFnValueCaptured.class
aj-def vs aj-h0: entries 2/2, classes 2, 0 differ, 0 in one only      # fixed
aj-def vs aj-h3: entries 2/2, classes 2, 0 differ, 0 in one only
bj-def vs aj-def: entries 2/2, classes 2, 0 differ, 0 in one only     # fixed = the base's default draw
```

In `javap -v`, the two base forms differ only where they name the intersection: in the component class, the constant pool, the `checkcast`, the closure's constructor call and the local variable table's type of `f`; in the closure, the type of its field `f` and its constructor's descriptor. Each mode drew the same form in a second run. The `OK (2 tests)` is the link test's pass and the XXX test's expected failure (R-1421: the run dies on the intersection whatever its order).

An instrument of the fixed site, by the link test route under the default and `hashCode=0` to `4`, shows the order still drawn and the intersection fixed: `default: ovl=List(5:1-21, 6:1-21) -> AND(ZZ32->ZZ32,Any->ZZ32)`, `hashCode=0: ovl=List(6:1-21, 5:1-21) -> AND(ZZ32->ZZ32,Any->ZZ32)`.

**Wider, old against new, default hashes.** Old is the base build's `Functionals*.class` (32 classes, the same names as the new build's) put ahead of the new build on the class path, so both sides compile in the same tree and their jars compare entry by entry.

| compiled | old against new | new, default against `hashCode=0` |
|---|---|---|
| 102 files of `compiler_tests/` (the 53 whose names hold `FnValue`, `Intersection` or `Overload`, and every 25th), each alone: 67 jars, 66 readable, 866 classes | 1 class differs: `OverloadedFnValue.class`, only in its local variable table's type of `f` (old `⟦Any,ZZ32⟧` first, new `⟦ZZ32,ZZ32⟧` first); exit codes and compiler output equal | `jars 66, differing 0` |
| the one library: `one_library_tests/OneLibraryComponents.test` in one `fortress junit` JVM, `FORTRESS_LIBRARY=one`, empty private caches | `OK (14 tests)` each; 14 jars, 2,196 classes, `differing 0` | not run |

The 67th jar, `WhereBoundOverloadCompiled`'s, is the stump of a compile that stops in the code generator on both sides ('duplicate entry', ledger R-1212; its test is `typecheck` only).

## 6. What else reads the order

- **Calls through the name** read the overloadings, not the intersection (`Functionals.scala:2087-2093`), so no call `hh(z)` changes.
- **Calls on a value of the intersection type,** as `f(y)`, take the intersection's arrows as candidates with no declaration (`:2094-2098`). `candidatesOf` sorts candidates by place and puts every arrow without a declaration at `("", 0, 0)` (`:1022-1027`), and a tie among minimal candidates of which one has no declaration keeps the first (`:1352-1354`). So the intersection's order can decide such a tie. Before the fix that order was the identity hashes' for up to four overloadings and the names' hash order above four; now it is the declarations'. An audit copy of the fixed `Functionals` (scratch), run as the count stage: 1,673 references with more than one overloading in the library's check, of which the sort reordered 1,361 (249 of up to four overloadings, 1,112 of more than four) and kept 312; no tie took the first of candidates without a declaration; its table equals the change's. Read in the code and audited on the library; no run shows such a tie.
- **The code generator** writes the type into descriptors, casts and the local variable table. Every compile of one build now writes one order, so two components that name one such type agree.
- **Cost:** one sort of each reference's overloadings, comparing file names only where two declarations lie in different files, and printing the arrows only where file, line and column tie. Count stage: 119.0 s base, 117.4 s change (section 7).

## 7. Stages run

Machine: 4 CPUs, `Intel(R) Xeon(R) Processor @ 2.10GHz`, cpu family 6, model 207, cpu MHz 2100.000; booted 2026-12-16 01:05:03; OpenJDK 25.0.5.1; `FORTRESS_THREADS=1`; load at start 1.63 (base), 1.53 (change); nothing else of mine ran beside them.

- **Count stage**, `time explorations/coordinator/tools/checker-count/run.sh $W/tmp/count/$N.txt $W/tmp/count/$N`, base in a call set up for `/home/user/fortress-base42`, change for `/home/user/fortress-fnorder` (`fcbdd908b8`'s code): base `real 1m58.987s`, change `real 1m57.430s`. `diff base.txt change.txt` prints nothing; the two `run.txt`, each tree's path replaced by `TREE`, are equal (34 lines each). The table: every api 0, `#total 0`, `#locations 0`, `#crash none`, `#shadow matches the tracked StaticChecker`.
- **`ant testQuick`** on `fcbdd908b8`'s code (`Caches ... kept`): `BUILD SUCCESSFUL`, `Total time: 11 minutes 31 seconds`; `CompilerJUTest` `Tests run: 2114, Failures: 0, Errors: 0`, `OtherCompilerJUTest` `Tests run: 263, Failures: 0, Errors: 0`, `LibraryJUTest` `Tests run: 86, Failures: 0, Errors: 0`.
- The build: `ant compileAll`, `BUILD SUCCESSFUL`, 25 s; then the library order, five compiles, exit 0, five jars.

Not run: a second pass for speed and its profile (compiler.md, "The checker's time", step 3), at the brief's "smallest change" (Decisions); the gate's other stages; no new test, at the brief's word.

## Defects

- **The measured defect:** fixed on the branch, not landed. No ledger row holds it (the determinism report's draft row was not added); a draft row is below.
- **`STypeEnv`'s ambiguous binding** (`STypeEnv.scala:296-344`): its type puts the arrows through a `HashSet` in identity order (`:298`, `:325`), and its modifiers are the first non-empty ones in that order (`:330-336`), which `Functionals.scala:2247` (base) reads at every functional reference for `isGetter`. Read in the code; no run shows it: the type was not evaluated in the measured compile, and the modifiers differ only where one declaration of a name is a getter and another is not.
- **The reference's overloadings** stay in identity order up to four declarations (`ExprDisambiguator.scala:440`, `:491`; `TopLevelEnv.java:465`); they are stored on the reference and read by every call through it. Read in the code; no run shows bytes that depend on them: the sample of section 5 compiled to equal classes under two modes after the fix.
- **Above four declarations, the base order followed the source's folder** (the names' hashes read their text, which holds the path: `NodeFactory.java:442-458`). Read in the code, no run shows it; the fix's sort removes it from the intersection.

Draft row (not added; the brief writes no record but this file):

    | ? | two compiles of one program by one build can write an overloaded function value's intersection type with its arrows in either order, by the compile JVM's identity hashes: `XXXOverloadedFnValueCaptured`'s captured `f` is `Intersection⟦Arrow⟦ZZ32,ZZ32⟧,Arrow⟦Any,ZZ32⟧⟧` or the reverse | NEGATIVE-VERIFIED | implementation gap (checker) | silent | none | the determinism fix | siblings: 1484, 1421. At 961ace7cb9, `fortress junit compiler_tests/OverloadedFnValueCapturedLink.test compiler_tests/XXXOverloadedFnValueCaptured.test` with private caches writes the reverse under -XX:hashCode=0, not under the default: 2 classes differ. The checker makes the intersection in the order of the reference's overloadings (`scala_src/typechecker/impls/Functionals.scala:2306-2307`), which the disambiguator takes from the index's functions in identity order (`scala_src/disambiguator/ExprDisambiguator.scala:440`). |

## Sentences of the specification made false

None: the change orders the elements of an intersection type, which the specification does not order.

## Decisions

- **The site: the reference's intersection in `Functionals.scala`, not `STypeEnv`.** Ways: (a) `STypeEnv`, as the review proposes; (b) the checker's typing of the reference; (c) the disambiguator, at the source of the order. (a) does not change the measured output (section 3). (c) is a phase that walk runs too, so it would change walk's references and need `ant testSystem` beside `testQuick`. (b) is the smallest change that fixes the output. No decision of the curator covers it.
- **Only the intersection is sorted,** not the overloadings that the reference keeps: calls through the name read those, so every choice of a declaration stays as it was.
- **The key: the file's name without its folder, line, column, then the printed arrow,** the review's key, taken from the unambiguous name's span, since arrows carry none.
- **Above four declarations the order moves from the names' hash order to the declarations' order.** That base order did not vary between runs in one place, but it followed the folder and no rule of the program; the audit shows no check of the library that reads it, and the one library's classes do not change.
- **No second pass for speed**, against compiler.md's step 3, at the brief's "the smallest change that does the job": the count stage shows no slowdown (117.4 s against 119.0 s, one run each). No profile was taken.
- **The branch is not pushed**, as the brief says (commit on a branch; push this file alone); the diff of section 4 is the whole change.

## Points to report

The brief's: the branch and commit (section 1), the cause (section 2), the fix (section 4), the before and after (section 5), the stages' results (section 7).

## For FACTS

1. **The compiled checker writes the intersection type of a reference to an overloaded name with its arrows in the order of their declarations: the file's name without its folder, line, column, then the printed arrow** (on `fix-checker-fn-order` at `fcbdd908b8`, not landed).
   - Limits: the compiled path's checker; the reference's own overloadings keep identity order up to four declarations, and `STypeEnv`'s ambiguous binding keeps its order (both read in the code, no run shows bytes). Measured on `XXXOverloadedFnValueCaptured`, `OverloadedFnValue`, a sample of 102 compiler tests and the one library's fourteen components.
   - The choice a later worker would get wrong: taking `STypeEnv.extractFunctionBindings` as the site, as two readings did: the class files' intersection is made in `Functionals.scala`'s case for a functional reference.
   - Numbers: in the library's check, 1,673 references with more than one overloading, 1,361 reordered by the sort; 0 of the one library's 2,196 classes changed.
   - Defects not fixed: the two read-only sites of "Defects".
   - Evidence: section 5's runs at `961ace7cb9` and `fcbdd908b8`, JDK 25.0.5.1, the machine of section 7. The change names no library code and gives every program the same effect.
   - Detail: this report, sections 2, 5 and 6.
2. **F-354's first exception, the checker's, goes once `fcbdd908b8` lands;** its other exception, the task-class counter, stays. Its sentence "the cause read in the code, `scala_src/typechecker/staticenv/STypeEnv.scala:296`, `:322-325`" names the wrong site: the cause is `scala_src/typechecker/impls/Functionals.scala:2306-2307` with the disambiguator's order (section 2).

## Commands

- **A hash-order probe through the link test**, which drew both forms where the direct compile drew one: section 5's link test route, in a JVM of its own with a fresh copy of the caches; the program's jar is then `$P/bytecode_cache/XXXOverloadedFnValueCaptured.jar`.
- **The old code in the same tree, for a change of one Scala file:** copy the base build's classes of that file (`ProjectFortress/build/com/sun/fortress/scala_src/typechecker/impls/Functionals*.class`) into a scratch folder and put it ahead of the build on the class path. Both sides then read the same tree's paths, so their jars compare entry by entry. `old-fortress.sh` runs with the base build as `FORTRESS_HOME`, where a name that holds a path relative to the tree, as an unambiguous name does (`NodeFactory.java:452-458`), would differ: read in the code, not run.
- **An instrumented checker in the count stage:** put the instrumented classes into `<scratch>/classes` before `checker-count/run.sh <out> <scratch>`; the script makes that folder with `mkdir -p`, compiles its driver into it and runs with it first on the class path (`run.sh:82`, `:87`, `:96-98`).

## Rules for the skills

- An output that stays the same under several identity-hash modes does not show that it is deterministic: a draw depends on everything that the JVM hashed before. Here the direct compile drew one form under the default and `hashCode=0` to `4`, while the link test in `fortress junit` drew both. Before calling an order fixed, print the order that the fix sorts, under a mode that draws both.
- Trace a site found by reading with an instrument before fixing it: two readings named `STypeEnv`, whose binding the measured compile never evaluates.

## Questions for the curator

These are decisions not taken.

1. **The reference's overloadings,** still in identity order up to four declarations (`ExprDisambiguator.scala:440`, `:491`): leave them, since no run shows bytes that depend on them, or sort them at the source, in a phase that walk runs too (`testSystem` then). Evidence: "Defects", section 5.
2. **`STypeEnv`'s ambiguous binding:** leave it, or apply the review's sort there as well, which no run shows changing an output. Evidence: section 3.
3. **The ledger:** add the draft row and close it by `fcbdd908b8` once it lands, or record the defect in F-354 only.
