# Rung D of climb batch 38c: a compiled call's dispatch across components, and its call of an api declaration that the api's cover drops

- problem: on the base, a one-library run test died 'NoSuchMethodError: ... fortress.FortressLibrary.println(fortress.FortressLibrary$Number)' after REACHED, and a compiled call at `s: S = Vo` printed 'FAIL: the body at S ran' (rows R-1098 and R-1141, `explorations/fortress-gap-ledger.md:1242`, `:660`; the runs quoted in section 2)
- spec: `Specification/basic/components/source-code.tex:450` ("Cross-Component Overloading", one overload set across components) and `:356` ("Export Statements", each satisfying declaration's return type a subtype of the exported one's)
- precedent: `CodeGen.forwardToPrincipal` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9056`) for a call at another descriptor with its result cast back; `ExportChecker.uncoveredDeclarations` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613`) for the cover; `STypesUtil.isDynamicallyApplicable` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1184`) for the declarations a call can reach
- deviation: the call's set adds the other visible declarations only where it then holds declarations of more than one owner (`STypesUtil.scala:1230`); a set of one owner keeps the direct call, whose callee's dispatch method reaches that owner's declarations
- deviation: the cover's return clause reads declared return types only where neither declaration has static parameters (`ExportChecker.scala:634`)
- deviation: R-1257, a call that writes static arguments, is reported not small and left open with two expected failures (`ProjectFortress/compiler_tests/XXXStaticArgsPlainBesideGenericCompiled.fss:1`)
- historical: `Library/FortressLibrary.fsi:2736`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:613`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1217`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1871`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2795`

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0, 4 s) and the branch pushed. Commits on `wip/rung-compiled-dispatch-components`, from the base `bec5d583c4`:

| commit | row | what |
|---|---|---|
| `1a78508a49` | R-1098 (the strike) | the six api prints struck; `XXXOneLibraryRunHalf` and `XXXOneLibraryRunVarargs` promoted |
| `6dad05ed2a` | R-1098 | the call and the caller's arms name the api's uncovered declaration above a covered one; the cover made one helper |
| `98bce35d01` | R-1266 | the cover's return clause |
| `9670b3606a` | R-1141 | the call's set over every visible declaration below the chosen one, where it spans owners |
| `f16a9be8e0` | R-1265 | a caller's overload method names each member's plain method |
| `07a376c50c` | R-1143 | tests only: both orders of the apis' file names run the body at V |
| `2c6e4b5c6a` | R-1257 | expected failures only: the row is not small |
| `5520e6073b` | step 10 | ten programs join step 7's list |

## 1. What changed and why

**Step 1, the strike (P-182).** `Library/FortressLibrary.fsi` loses `print`, `println` and `errorPrintln` at `Number` and at `Boolean`, six lines (base `:2737-2742`); nothing else of the library changes. A compiled print of a number or a boolean now names `println(Any)`, which the component implements (`Library/FortressLibrary.fss:4816`). `one_library_tests/XXXOneLibraryRunHalf.test` is promoted to `OneLibraryRunHalf.test`, its key `run_out_contains=1/2`, what walk prints for `println(q)` at `q: QQ = 1/2`; `XXXOneLibraryRunVarargs.test`, run once after the strike, passed ('Did not see expected failure', printing 4, 2, 2 and 0, as walk does) and is promoted to `OneLibraryRunVarargs.test`, its key `run_out_contains=REACHED\n4\n2\n2\n0`.

**Step 2, R-1098: a call of an api declaration that the cover drops.** The cover moves out of `uncoveredDeclarations` into helpers of the object `ExportChecker` (`ExportChecker.scala:613-672`): `coveredBy` (`:625`), `uncoveredIn` (`:642`) and the public `uncoveredAbove(ta, fns, d)` (`:656`), which answers, where the cover drops the declared function `d` of an api's functions of one name, the uncovered declared function that covers `d`, the most specific and first by place among several, else null. The export check reads `uncoveredIn` through `uncoveredDeclarations`; the code generator reads `uncoveredAbove`, so the two cannot drift. In the code generator (`CodeGen.java:1861-1949`): `callStaticSingleOrOverloaded` asks `coveredApiCallTarget(x)` (`:1894`), which, for a call without static arguments that names one api declaration, asks `apiDeclarationAbove(api, d)` (`:1920`, memoised per declaration); where it answers `w`, the call is `INVOKESTATIC` at `w`'s descriptor (`NamingCzar.jvmSignatureFor(w, api)`) and its result is cast to the call's range where the two return descriptors differ, as `forwardToPrincipal` casts. The checker's choice and the call's type stay `d`'s. The arms of a caller's overload method name through the same helper: `OverloadSet.CallTargets` (`OverloadSet.java:2800`), set on the caller's `AmongApis` by `for_RewriteFnOverloadDecl` (`CodeGen.java:9021`) and shared by its subsets (`OverloadSet.java:2900`); `AmongApis.invokeParticularMethod` (`:2820-2860`) calls `w`'s method at `w`'s descriptor and casts back to the arm's return type (`NamingCzar.jvmBoxedTypeName`). No forwarder method is built. Not reached (`plainForCover`, `CodeGen.java:1938`): a functional method, a generic declaration, a varargs declaration, and a pair whose JVM parameters differ in number, as a tuple parameter's elements do; a reference to the function as a value stays R-448's.

**Step 3, R-1266: the cover's return clause.** `coveredBy` also asks `returnBelow(ta, g, f)` (`ExportChecker.scala:634`): the covering declaration's declared return type a subtype of the covered one's, as `source-code.tex:356-361` asks of each satisfying declaration. The first form of the fix asked `oracle.satisfiesReturnTypeRule(g, f)`; it refused nothing, since `OverloadingOracle.satisfiesReturnTypeRule` asks nothing of a pair whose first is not the more specific (`ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:83-133`: where `subEDsolution` finds the first's domain not below the second's, the branch `case None => true`), and the test stayed red ('Saw wrong failure', the compile exiting 0); the direct subtype test replaced it before the commit. Where either declaration has static parameters, the cover keeps the Return Type Rule's clause alone.

**Step 4, R-1141: the call's set.** `STypesUtil.reachedOverloadings` (`STypesUtil.scala:1230-1247`), called from `rewriteApplicand` (`:1278`): to the overloadings of the call's applicable candidates below the chosen arrow (today's `isDynamicallyApplicable` filter) it adds each other overloading of the reference, its every visible declaration (the unit's own and every import's, which the checker has already put on it), whose domain lies below the chosen arrow's, where the set then holds declarations of more than one owner (the unit, or an api by name). The OverloadRewriter phase then writes the set as a caller's overload method, `choose{...}`, which dispatches over it at run time, most specific first, each arm that names a covered api declaration naming it through step 2's helper. A set of one owner keeps the direct call: the owner's dispatch method at the chosen declaration's header dispatches over that owner's declarations below it. Not added: functional and dotted methods, any declaration at a call of a method, and a generic declaration whose static parameters the call does not fix (`isDynamicallyApplicable` with no static arguments refuses it). A written static argument has already left out of the reference each declaration that it does not instantiate (`Functionals.scala`, `rewriteOverloading`), so such a call's set holds only those.

**Step 5, R-1265.** After step 4, both of the row's tests still failed (section 2), so the fix of fork D1 was made: `AmongApis.invokeParticularMethod` renames an arm's method to the member's body (`♙`) only where `callTargets` is null, a component's own overload set, whose dispatch method takes the member's name at the member's signature (`OverloadSet.java:2852`). A caller's overload method, written under a name of its own, names each member's plain method: the exporting component's dispatch method there, or its one body. Step 4's dispatch met the same defect at once: `CoverWiderArm`'s call at `o: Object = "s"`, whose principal arm named `CoverWiderApi.pick♙(Object)`, the body, gave 1 where walk gives 2 (section 2); the case is in `CoverWiderArm`. So the commit of step 4 alone runs that case wrong, and step 5's commit repairs it.

**Step 6, R-1143.** With step 4's dispatch both orders of the apis' file names run `choose(v: V)`: `CrossComponentCoveredTie` (the order that failed on the base) and `CrossComponentCoveredTieSwapped` pass. The checker still names the head of the tie by place (F-408): `choose(s: S)` in one order, `choose(t: T)` in the other. Only the body that runs no longer follows it. No code change.

**Step 7, R-1257: not small.** The checker leaves `f[\ZZ32\](n)` the one generic overloading; the code generator names the component's generic dispatch template of `f` (`CodeGen.java:4764`, `Naming.genericFunctionPkgClass`), which the component writes over all its `f` of one parameter, the plain one too, the generic's body renamed `f♙` beside it (`CodeGen.java:4137`); the run lists the jar's two templates, `StaticArgsPlainBesideGenericCompiled⚙$f⟦⟧✉...Arrow⟦T,...String⟧` and `...$f♙⟦⟧✉...`. The cure lies apart from step 4's dispatch: no node of the call carries to the code generator that its static arguments were written, where a call whose static arguments were inferred rightly names the dispatch template (at `x: Object = 3` it must reach the plain `f(x: ZZ32)`); the body's template name for an imported generic depends on the exporting component's own declarations, which the caller does not see; and the dotted form, `Ob.m[\ZZ32\](n)`, runs through the object's own method set, a second mechanism. The row stays open with its whole new line in `record.md`, recorded by two expected-failure run pairs, `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled` and `XXXDottedStaticArgsPlainBesideGenericCompiled`, each with its `...Link.test`.

**Step 8.** Through `explorations/coordinator/tools/suite-compiled/run.sh` on a list of my own, under both libraries (section 6): `tests/ImportedCoverMeetRuleWalk.fss` and `tests/XXXImportedCoverExportedWalk.fss` pass under both libraries; `tests/DottedStaticArgsPlainBesideGenericWalk.fss` fails under both (R-1257 under the prelude, 'FAIL:  plain =/= generic; the call at Ob that writes ZZ32 runs the generic instance'; under the one library 'java.lang.AbstractMethodError', R-1140's failing assert with a message). None of the three was edited.

## 2. The failing runs and the passing runs

Every failing run below ran on the base's code before the edit it tests was built; each call echoed its `Expected failure:` line first.

Step 1, at 2026-12-08T05:16:55Z, before the `.fsi` edit:

    $ echo "Expected failure: on the base's code, through junit.sh in one JVM under FORTRESS_LIBRARY=one, OneLibraryComponents, OneLibraryHalf and OneLibraryVarargsCount compile, XXXOneLibraryRunVarargs is an expected failure, and OneLibraryRunHalf's run is red: after REACHED it dies 'NoSuchMethodError' naming FortressLibrary.println(fortress.FortressLibrary$Number), so its key run_out_contains=1/2 is unmet; 'FAILURES!!!' with one failure."
    $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh half-base ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryHalf.test OneLibraryVarargsCount.test OneLibraryRunHalf.test XXXOneLibraryRunVarargs.test
    . run ProjectFortress/one_library_tests/OneLibraryHalf (812ms) REACHED
    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FVoid fortress.FortressLibrary.println(fortress.FortressLibrary$Number)'
    Failed to satisfy run_out_contains; expected
    Tests run: 18,  Failures: 1,  Errors: 0

(`XXXOneLibraryRunVarargs` was green there, 'Saw expected failure (Exit code != 0)' after the same `NoSuchMethodError`.)

Step 2, at 2026-12-08T05:24:24Z (the test first written with printed lines failed for the prelude's spacing of a juxtaposed number, 'pick(o: Object = "s") =  2', R-76, and was rewritten to assert the values before this run):

    $ echo "Expected failure: on the base's code, through junit.sh in one JVM, CoverWiderApi compiles, CoverWiderCall compiles and links, and its run is red: after REACHED and the asserts at pick(o) and pick(p) it dies 'NoSuchMethodError' naming CoverWiderApi.pick(com.sun.fortress.compiler.runtimeValues.FZZ32), so PASS is not printed; FAILURES!!! with one failure."
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh cover-base ProjectFortress/compiler_tests CoverWiderApi.test CoverWiderCall.test
    . run ProjectFortress/compiler_tests/CoverWiderCall (289ms) REACHED
    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 CoverWiderApi.pick(com.sun.fortress.compiler.runtimeValues.FZZ32)'
    Tests run: 4,  Failures: 1,  Errors: 0

Steps 3 to 7, at 2026-12-08T05:26:35Z, before the first build:

    $ echo "Expected failure: on the base's code, through junit.sh in one JVM: XXXExportCoverWiderReturn red, 'Saw wrong failure' (it compiles); CrossComponentDispatch's run red, it prints 'FAIL: the body at S ran'; CrossComponentCoveredTie's run red, 'FAIL', and CrossComponentCoveredTieSwapped green, 'PASS BothResult'; CallerOverloadArm's run red, its assert sees q(Any); CallerOverloadArmCovered's run red, 'NoSuchMethodError' at CallerOverloadArmCoveredApi.q♙(fortress.AnyType$Any); StaticArgsPlainBesideGenericCompiled's and DottedStaticArgsPlainBesideGenericCompiled's runs red, each assert sees 'plain'. FAILURES!!! with 7 failures."
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh steps-base ProjectFortress/compiler_tests XXXExportCoverWiderReturn.test CrossComponentDispatch.test CrossComponentCoveredTie.test CrossComponentCoveredTieSwapped.test CallerOverloadArm.test CallerOverloadArmCovered.test StaticArgsPlainBesideGenericCompiled.test DottedStaticArgsPlainBesideGenericCompiled.test
    . run ProjectFortress/compiler_tests/CrossComponentDispatch (242ms) FAIL: the body at S ran
    FAIL:  q(Any) =/= q(Narrow); q(NarrowOf(1))
    Caused by: java.lang.NoSuchMethodError: 'fortress.CompilerBuiltin$String CallerOverloadArmCoveredApi.q?(fortress.AnyType$Any)'
    FAIL:  plain =/= generic; f[\ZZ32\](n)
    Tests run: 22,  Failures: 7,  Errors: 0

The step 4 test written after the first builds, on the base's code through the base build:

    $ echo "Expected failure: on the base's code (old-fortress.sh junit, one JVM), CoverWiderArm compiles and links and its run is red: the assert at pick(b: Object = true) sees 1 =/= 3, the call naming CoverWiderApi.pick(Object) alone; FAILURES!!! with one failure."
    $ cd ProjectFortress && $OLD /home/user/fortress-base38c <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/CoverWiderArm.test
    FAIL:  1 =/= 3; pick(b: Object = true)
    Tests run: 3,  Failures: 1,  Errors: 0

Step 5, after step 4's build and before step 5's, at 2026-12-08T05:41:05Z and 05:41:30Z:

    $ ONE_JVM=1 .../junit.sh after4 ProjectFortress/compiler_tests CallerOverloadArm.test CallerOverloadArmCovered.test CrossComponentCoveredTie.test CrossComponentCoveredTieSwapped.test StaticArgsPlainBesideGenericCompiled.test DottedStaticArgsPlainBesideGenericCompiled.test
    FAIL:  q(Any) =/= q(Narrow); q(NarrowOf(1))
    Caused by: java.lang.NoSuchMethodError: 'fortress.CompilerBuiltin$String CallerOverloadArmCoveredApi.q?(fortress.AnyType$Any)'
    . run ProjectFortress/compiler_tests/CrossComponentCoveredTie (312ms) PASS BothResult
    Tests run: 18,  Failures: 4,  Errors: 0
    $ echo "Expected failure: on step 4's code, before R-1265's fix, CoverWiderArm's run is red: the caller's arm for pick(Object) names CoverWiderApi's renamed body pick♙, so the assert at pick(o: Object = \"s\") sees 1 =/= 2; FAILURES!!! with one failure."
    $ ONE_JVM=1 .../junit.sh arm5 ProjectFortress/compiler_tests CoverWiderArm.test
    FAIL:  1 =/= 2; pick(o: Object = "s")
    Tests run: 3,  Failures: 1,  Errors: 0

The first `XXX` test that the rung adds, red on a deliberate change (the component given `f(x: ZZ32): ZZ32 = 3` for one run, then restored, `diff` printing nothing):

    $ ONE_JVM=1 .../junit.sh xxxred ProjectFortress/compiler_tests XXXExportCoverWiderReturn.test
    1) ProjectFortress/compiler_tests/XXXExportCoverWiderReturn(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

The passing runs, in the last runs after the last change of code (`f16a9be8e0`, built at 05:42:41Z; the commits after it change tests and the list only): `ant testQuick` and `ant testOneLibrary`, whose logs hold each test of the rung passing, among them:

    [junit]  run ProjectFortress/compiler_tests/CrossComponentDispatch (769ms) Passed
    [junit]  run ProjectFortress/compiler_tests/CoverWiderCall (510ms) Passed
    [junit]  compile ProjectFortress/compiler_tests/XXXExportCoverWiderReturn  Saw expected failure
    [junit]  run ProjectFortress/compiler_tests/CrossComponentCoveredTie (390ms) Passed
    [junit]  run ProjectFortress/one_library_tests/OneLibraryHalf (927ms) Passed

and `CoverWiderArm`, `CallerOverloadArm`, `CallerOverloadArmCovered`, `CrossComponentCoveredTieSwapped` and `OneLibraryVarargsCount` 'Passed'; the two `XXX` run pairs of R-1257 'Saw expected failure (Exit code != 0)'. The verdict lines:

    $ ant testQuick
    [junit] Tests run: 1976, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 533.015 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 57 seconds
    $ ant testOneLibrary
    [junit] Tests run: 78, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 223.419 sec
    BUILD SUCCESSFUL

The compiler track counts 1976 against 1949 at climb batch 38b's gate: the 27 cases of this rung's 13 `.test` files. The library track 86 and the othercompiler track 263 are the gate's. The onelibrary track's 78 is the gate's: its two tests were renamed, none added. `ant testOnly -DtestPattern=MethodSizeJUTest`: 'Tests run: 2, Failures: 0'.

## 3. Where the fix belongs, and the precedent search

`explorations/coordinator/map/modules-and-phases.md:365-375` (B.7): the shared `OverloadRewriter` turns a reference with several candidates into a synthetic `f{f1,f2,…}`, whose declaration the code generator hands to `OverloadSet`, and the compiled path's candidate list comes from the type checker; the feature row of multiple dispatch (`explorations/coordinator/map/spec-to-implementation.md:214`) names `OverloadSet` for the dispatch method. So the call's set belongs in the checker's rewriting of the applicand, and the arms in `OverloadSet`; the cover, in the export check that owns it. The ways the tree offers for each piece, and the one taken, are in section 8. Precedents followed: `forwardToPrincipal`, the one place that calls a method at another descriptor and casts the result to the call's range (one site in its file); `castArmResultToRange`'s cast of an arm's result (`OverloadSet.java:2048`); `uncoveredDeclarations`, the export check's own cover; `isDynamicallyApplicable`, the checker's own test that a declaration can be reached at run time.

The sites where a compiled call names an api declaration's method, and what each does now:

| site | names the uncovered declaration above a covered one? |
|---|---|
| direct call, `forFunctionalRef` and `callStaticSingleOrOverloaded` (`CodeGen.java:1861`) | yes, for a plain declared function |
| arm of a caller's overload method, `AmongApis.invokeParticularMethod`, plain branch (`OverloadSet.java:2828`) | yes, by the same helper |
| the same, its generic branch (`closureClassNameForGenericOverloadArm`) and `invokeArmAtTemplateParams` | no: a generic declaration, outside the note's limits |
| a varargs arm (`armCallsVarargsDeclaration`) | no: `plainForCover` refuses varargs |
| a call at a type assumption of an api name (`assumedArgumentsCall`, `CodeGen.java:7626`) | refused when the name is overloaded; otherwise the direct call above |
| a reference to the function as a value, `forFnRef` and its envelope class | no: R-448's, as the section says |

## 4. What the specification settles

`source-code.tex`, "Cross-Component Overloading": an imported functional may be overloaded with the component's own; walk joins them into one set (F-429). P-181 asks a compiled call to dispatch over every visible declaration that its arguments can reach. `source-code.tex:356-361` asks each satisfying declaration's return type to be a subtype of the exported declaration's, which step 3's clause reads; rung E's revision states the note's rule with the same return clause (its branch, `source-code.tex:361-370`). R-1257's answer, the generic instance, is the checker's rule (F-433) and fork D1's default; the overloading chapter's sentence (`Specification/basic/overloading.tex:149-151`) does not alone settle it.

## 5. The programs run old against new

| program | base | rung |
|---|---|---|
| `compiler_tests/CoverWiderCall` | 'NoSuchMethodError' at `pick(k)` | PASS |
| `compiler_tests/CoverWiderArm` | '1 =/= 3' at `pick(b)` (old-fortress.sh) | PASS |
| `compiler_tests/CrossComponentDispatch` | 'FAIL: the body at S ran' | 'PASS BothResult' |
| `compiler_tests/CrossComponentCoveredTie` | 'FAIL' | 'PASS BothResult' |
| `compiler_tests/CallerOverloadArm`, `CallerOverloadArmCovered` | 'q(Any) =/= q(Narrow)'; 'NoSuchMethodError' at `q♙` | PASS, PASS |
| `one_library_tests/OneLibraryRunHalf`, `OneLibraryRunVarargs` | 'NoSuchMethodError' at `println(Number)` | '1/2'; '4 2 2 0' |
| `tests/OverloadSingleParamUnbounded.fss`, prelude, from the base build's caches | PASS (compile rc 0, run 'PASS') | PASS under both libraries in the runner |

Walk ran each new compiled test program (from `compiler_tests/`, `../../bin/fortress P.fss`): each printed PASS or 'PASS BothResult'; the walk twin `tests/CrossComponentDispatchWalk.fss` passes on the base through `harness-one.sh` ('OK (1 test)').

## 6. Step 10 and step 8: the suite on the compiled path

`explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-list.tsv - tmp/.../suite tmp/.../suite-out` on 128 programs, each on two lines, one under each library: the three of step 8, the walk twin, and the 124 programs of `tests/` that the list does not hold and that `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` shows stopped at link or run under the one library or at run under the prelude, the places the strike and the dispatch can reach. Its first line:

    LISTED	256	PASS 15	FAIL 241	LEAVES 0	GONE 0

Passing (`suite-out/verdicts.tsv`), and added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` in `5520e6073b`: `tests/ImportedCoverMeetRuleWalk.fss` (one, prelude), `tests/XXXImportedCoverExportedWalk.fss` (one, prelude), `tests/CrossComponentDispatchWalk.fss` (one, prelude), `tests/OverloadSingleParamUnbounded.fss` (one, prelude), `tests/TraitTableApiTraitWalk.fss` (one, prelude), and under the one library alone `tests/ColonOperator.fss`, `StringConcatenationFamiliesWalk.fss`, `SubscriptedExpr.fss`, `arrayTest0.fss` and `buffons.fss`. Step 8's three: the first two pass under both libraries; `DottedStaticArgsPlainBesideGenericWalk.fss` fails under both (section 1). `OverloadSingleParamUnbounded.fss`, left out of the list for R-1130, passed here from pristine caches with no analyzed entry of `Executable`, and also on the base's code from the base build's caches, which hold none: R-1130 does not reproduce at `bec5d583c4` (`record.md`).

## 7. The stages and the checker's time

The edit is outside the paths that leave the stages unmoved, so both ran once on the final code, `2c6e4b5c6a` (the code of `f16a9be8e0`; later commits change tests and the list only).

Count: `checker-count/run.sh tmp/.../checker-count-postedit.txt tmp/.../cc-post`: '#total 0', '#locations 0', '#crash none'. `diff` against `explorations/compile-ladder/climb-batch-38b/gate/checker-count.txt` prints nothing.

Distance: `distance/run.sh tmp/.../distance-postedit.txt tmp/.../dist-post`: '#total 0', every kind 0, '#crash none', '#seconds 184 FortressLibrary 122' (the gate: 190, 123). `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-38b/gate/distance.txt tmp/.../distance-postedit.txt` prints `DISTANCE SAME   0`. `dist-post/errors.tsv` holds its header alone, as the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time (P-148), one session, 4 CPUs, Intel Xeon @ 2.30 GHz, OpenJDK 25.0.5.1, FORTRESS_THREADS=1, the same command `time nice -n 19 explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`: `base`, on the worktree before any edit (`bec5d583c4`, load 0.99 at start), 71.1 s real, 124.1 s user; `change`, on `2c6e4b5c6a` (load 2.08 at start), 74.0 s real, 123.5 s user. The two tables are equal (`diff` prints nothing), and the two `run.txt` files are equal once each tree path and scratch path is replaced by one word (34 lines, `diff` prints nothing). The second pass: one JFR profile of the count stage (`settings=profile`, 3976 execution samples) puts the generated `Walker.walkCases*` and Scala's collections on top (`Walker.walkCases7$` 319, `BoxesRunTime.equals2` 175, `Walker.walkCases5` 164, `Walker.walkCases4` 144, `List.prependedAll` 133); the change's own frames hold one sample each (`STypesUtil$.reachedOverloadings` 1, `ExportChecker$.uncoveredDeclarations` 1, `rewriteApplicand` 4 inclusive, the recorder's stack depth 64), so the profile shows no gain, no second pass changed code, and `change`'s results stand for `pass`'s.

The compiled tracks' time after the change: the compiler track 533.0 s, othercompiler 139.8 s, library 93.1 s (`ant testQuick`, 8 min 57 s), onelibrary 223.4 s (`ant testOneLibrary`, 3 min 45 s), its compile of `FortressLibrary` 100.0 s, against 91.1 s and 94.7 s in this session's two junit runs of `OneLibraryComponents.test` before the dispatch (05:16 and 05:20). No before of the tracks themselves was taken: the base build may run nothing but `old-fortress.sh`, and climb batch 38b's gate gives only `testFast`'s total, 12 min 3 s on a 2.1 GHz machine. A call through a caller's overload method costs a dispatch method's tests, which HotSpot inlines (the dispatch-way note, section 3.5).

## 8. Decisions

1. **Where the call's set is built: the checker's `rewriteApplicand`** (`STypesUtil.reachedOverloadings`), from the reference's own overloadings, which the checker has already filled with every visible declaration of the name. Ways not taken: the code generator recomputing the visible declarations from the unit's imports (a second reading of imports, which could drift from the checker's); a dispatch class of its own at the call (the caller's overload method already is one, `for_RewriteFnOverloadDecl`).
2. **The set spans owners or stays the direct call.** Added only where the set then holds declarations of more than one owner. A set of one owner reaches the same declaration through the owner's dispatch method at the chosen header (the component's top-level overload sets dispatch over its declarations below each principal; the dispatch-way note, section 3.1). Way not taken: every call whose name has a declaration below the chosen one gets a caller's overload method, as `println(x)` at `x: Any` would beside `println(String)`: the same run, more arms in every program and in the library's own components. So step 2's `pick(p)` at `p: Object = 7` runs through the direct call to `CoverWiderApi.pick(Object)`, the component's dispatch method, and gives 1; the arm that names a covered api declaration is reached at run time in `CoverWiderArm`, whose set spans two apis (its `pick(p)` at `p: Object = 7` takes the arm for `pick(ZZ32)`, which names `CoverWiderApi.pick(Object)`: `javap` of the caller shows `instanceof FZZ32` then `invokestatic CoverWiderApi.pick:(Lfortress/CompilerBuiltin$Object;)`).
3. **Methods and unfixed generics are not added** to the set, as the note's limits (section 3.3, item 1) and `isDynamicallyApplicable`'s own refusal of a declaration with static parameters left. Way not taken: arms for functional methods across components, which `pruneMethodCandidates` prunes for a reason the rung did not examine.
4. **The cover's helper lives in the object `ExportChecker`**, beside the check that reads it, public for the code generator. Ways not taken: a new Scala object (a second home for the export rule); `OverloadingOracle` (the cover is the export rule's, not the overloading rules').
5. **Of several uncovered declarations above a covered one, the most specific, then the first by place** (file, line, column): each gives the same run (the note, section 3.1); a fixed choice keeps the bytes stable.
6. **The return clause by the declared return types**, `ta.lteq(rg, rf)`, where neither declaration has static parameters. Ways not taken: `satisfiesReturnTypeRule(g, f)`, tried first and vacuous (section 1); a clause for generic declarations, which needs the two schemas unified; refusing every generic cover, which could refuse library components that the base accepts.
7. **The arms reach the helper through a callback**, `OverloadSet.CallTargets`, that the code generator sets on a caller's overload set. Ways not taken: the global environment held by `OverloadSet` (a wider dependency of a class that every overload set builds); a field on `TaggedFunctionName` (its equality keys the sets).
8. **R-1265's condition is the caller's set itself** (`callTargets == null`). Ways not taken: `f.tagA.equals(ifNone)`, which would still rename the unit's own member in a caller's set, naming a body that a single declaration does not have; the key `mname + sig`, whose agreement with `name.stringName()` for an operator the rung did not check.
9. **R-1257 reported not small** (fork X3), recorded by two expected-failure run pairs (home 2: the checker's rule and fork D1's default give the answer). Way not taken: reading written static arguments from the spans of the reference and its static arguments, which no other site does.
10. **Step 2's test asserts the three values** with `assert` and prints PASS, in place of matching walk's three printed lines, which the prelude prints with two spaces (R-76).
11. **Beyond the section's tests:** `CoverWiderArm`, with its api `CoverWiderOtherApi`, so that an arm naming a covered declaration runs, and so that step 5's defect within step 4's set is asserted; and walk's twin, which the section asks.
12. **The base's count timing ran in the worktree before any edit**, the base's code, not in the base build, where the brief allows only `old-fortress.sh`.
13. **Step 10's candidates** are the 124 programs of `tests/` off the list that stopped after a successful compile in the count of 2026-11-24, where the strike and the dispatch can act; not every program of `tests/`.

## 9. Sentences of the specification that the change makes false

The grep `grep -rn '~1098\|~1266\|~1141\|~1265\|~1143\|~1257' Specification --include=*.tex` prints two lines on the base, both R-1098's, both made false by steps 1 and 2; rung E's entry adds two more. The words that make each true are in `record.md`.

- `Specification/appendices/changes.tex:4091-4096`: "A program compiled against \library\ that calls a declaration with a varargs parameter runs on the compiled path, as one that counts and reads the arguments of such calls does; one that prints a number by \VAR{println} still stops, since the call names the api's declaration of \VAR{println} at \TYP{Number}, which \library\ implements only at \TYP{Any} (row~1098 of the revival's gap ledger)."
- `Specification/appendices/changes.tex:6580-6585`: "... and a program compiled against \library\ that calls a declaration with a varargs parameter runs, except where it prints a number by \VAR{println}, whose call names a declaration that \library\ implements only at a wider parameter type (row~1098);"
- Rung E's entry "A wider declaration that satisfies an exported function", Effect (its branch `origin/wip/rung-walk-evaluator-where`, `changes.tex:4921-4925`): "The cover drops an exported declaration whose covering declaration answers a type wider than its own, as it asks only that the two satisfy the Return Type Rule, so that a component's declaration that answers the wider type satisfies the narrower exported declaration, which the return clause refuses (row~1266)."
- The same, `:4926-4928`: "A compiled call that names an exported declaration that the component meets only by a wider declaration stops at run time with \texttt{NoSuchMethodError}, naming the exported declaration's own method (row~1098)."
- `changes.tex:3068-3071`, "its code generator hands the static arguments that a call writes, by position, to whichever declaration dispatch reaches": step 7 was not made, and it stays true.

No other sentence: a search of the specification for "first by place", "file names" and "NoSuchMethodError" finds none on these rows.

## 10. Points to report

- The fix as made, by file and member, and the dispatch's form at a call: section 1.
- Each test failing on the base and passing after, the verifier on (no run turns it off): section 2. Promoted: `XXXOneLibraryRunHalf.test` to `OneLibraryRunHalf.test`, `XXXOneLibraryRunVarargs.test` to `OneLibraryRunVarargs.test`.
- The six api prints: before, `Library/FortressLibrary.fsi:2737-2742` at the base; after, none. The one-library run tests the strike lets pass: `OneLibraryRunHalf`, `OneLibraryRunVarargs`.
- Each site where a compiled call names an api declaration's method: section 3's table.
- A row larger than a rung: R-1257 (section 1, step 7), its whole new line in `record.md`.
- Programs of the compiled tracks that change their verdict: none (both tracks green, counts as above). Components the export check now refuses: none among the compiler's prelude, the one library's fourteen and the compiled test folders, besides the rung's `XXXExportCoverWiderReturn`.
- The runner of step 7 on the three programs: section 6.
- The stages and the checker's timing: section 7.
- The sentences of the specification made false: section 9.
- Open rows that cite a file edited, beyond the section's: each stays (P-180; fork X3), the rung fixing no row beyond its section's. `Library/FortressLibrary.fsi`: 35, 53, 58, 75, 100, 138, 141, 145, 147, 162, 214, 224, 225, 249, 254, 255, 292, 293, 300, 305, 314, 316, 330, 343, 344, 383, 429, 465, 466, 661, 700, 729, 747, 792, 797, 798, 857, 880, 965, 1000, 1040, 1092, 1115, 1159, 1161, 1170, 1183, 1184, 1234, 1263, 1273, 1275, 1276, 1277, 1280: none is about the six prints; R-1159's open-range half, R-1273, R-1275, R-1276, R-1277 and R-1280 stay where the section names them. `ExportChecker.scala`: 769, 770, 834, 835, 836, 844, 1264 stay: R-770, CONTESTED, is read by `equalMember`, not the cover; R-769 and R-834 are the check's header matching of an uncovered declaration, which the cover does not touch; R-835, R-836, R-844 and R-1264 are other members of the check. `STypesUtil.scala`: 291, 307, 470, 853 stay, the checker's other members. `CodeGen.java`: 304, 320, 352, 353, 375, 377, 406, 448, 526, 565, 594, 701, 876, 890, 891, 957, 964, 983, 995, 1001, 1054, 1055, 1067, 1070, 1082, 1088, 1106, 1140, 1203, 1204, 1217, 1218, 1219, 1230, 1245, 1251, 1255, 1281, 1300 stay, none at a member this rung edits (R-448, a reference as a value, is the one the section names beside it). `OverloadSet.java`: 448, 495, 496, 499, 509, 538, 699, 724, 851, 854, 1086, 1228, 1278 stay: R-724 and R-1278 as the section names them, the rest outside `AmongApis.invokeParticularMethod`'s plain branch.
- A file edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv` (step 10 asks it), and the walk twin's `tests/CrossComponentDispatchWalk.fss` with its three apis and components in `test_library/` (the section asks them). None other.

The reserved points: a model line, none; a program of the compiled tracks that changes its verdict, none; a compile of the one library's fourteen components that stops, none (`ant testOneLibrary` compiled each); a component that the export check now refuses, none.

## 11. Defects and their homes

- R-1098: home 1, `compiler_tests/CoverWiderCall`, `one_library_tests/OneLibraryRunHalf` and `OneLibraryRunVarargs`.
- R-1266: home 1, `compiler_tests/XXXExportCoverWiderReturn` (a refusal).
- R-1141: home 1, `compiler_tests/CrossComponentDispatch` and `CoverWiderArm`; walk's twin `tests/CrossComponentDispatchWalk.fss`.
- R-1265: home 1, `compiler_tests/CallerOverloadArm`, `CallerOverloadArmCovered` and `CoverWiderArm`'s String case.
- R-1143: home 1, `compiler_tests/CrossComponentCoveredTie` and `CrossComponentCoveredTieSwapped`.
- R-1257: home 2, `compiler_tests/XXXStaticArgsPlainBesideGenericCompiled` and `XXXDottedStaticArgsPlainBesideGenericCompiled`, each with its `Link.test`; the row's whole new line in `record.md`.
- R-76 (the prelude's spacing of a juxtaposed number): met at step 2's first test, its row unchanged, the test rewritten (decision 10).
- R-1140 (a failing assert with a message under the one library dies 'AbstractMethodError'): met in step 8's run, its row unchanged.
- R-1130: does not reproduce at the base (section 6); for the gather, in `record.md`.
- The cover's return clause for declarations with static parameters is not read (`ExportChecker.scala:634`): read in the code; no run shows it.
- A call of a functional or dotted method does not reach another component's more specific declaration of the name, and a generic declaration whose static parameters the call does not fix is not added (`STypesUtil.scala:1231`, `:1240`): read in the code by the worker; the skeptic's runs show both, a functional method of another component and a generic declaration chosen at inferred static arguments, each with its `XXX` test (`record.md`, NEW-D-1 and NEW-D-2; `SKEPTIC.md`).

## 12. Revival change

The section "Revival change" of `record.md` holds it.
