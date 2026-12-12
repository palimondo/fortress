# Climb batch 41, rung C: the checker's capture of a static parameter's name (R-1436, R-1458, R-470)

- problem: C5's compiled wall, 'Unable to read serialized data for MicroGpt?$juxtaposition...' at `a v` in `Gpt.step`, traced by the plan-41 probe to `isDynamicallyApplicable`'s two substitutions: `explorations/compile-ladder/plan-41/probes/r1436/REPORT.md:12`
- spec: `Specification/basic/traits.tex:424` ("Method Declarations": a functional method is a top-level function of its own and its type's static parameters) for R-1436 and R-1458; `Specification-1.0-frozen/appendices/calculi/basic/static.tex:195` (rule T-Invk's premise that an invocation's static arguments satisfy their bounds) for R-470
- precedent: the probe's patch `explorations/compile-ladder/plan-41/probes/r1436/r1436-fix.patch:1` (R-1436); `instantiateMethodApart`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:2227` (R-1458); `staticArgsMatchStaticParamsForApp`, `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:853` (R-470); the bound message of `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/TypeWellFormedChecker.scala:372`
- deviation: R-1458's renaming is keyed by the names that the solved receiver's arguments mention, in `inferStaticParamsHelper`'s step 7, where `instantiateMethodApart` keys it by the written arguments before instantiation: `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1194`
- deviation: R-470's check leaves a bound that names a static parameter the call writes no argument for, where `staticArgsMatchStaticParamsForApp` substitutes and checks every bound: `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:895`
- deviation: R-470's test is `XXXStaticArgBoundTopLevelCall.test` over the plain component `StaticArgBoundTopLevelCall`, where the brief named a plain `.test`, which the harness reports red whatever the checker says: `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:420`
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:691`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:2271`

Two launches: no. The worktree did not exist at the start; it was seeded by `seed-worktree.sh` (exit 0, 5 s) and its branch pushed.

## 1. What changed and why

Three rows, each with its test first and its own commit, then a fourth commit for R-470's message.

**R-1436, one substitution (`9c88d1a970`).** `isDynamicallyApplicable` (`scala_src/useful/STypesUtil.scala:1341`) instantiated an overloading's own static parameters at the call's own static arguments and then its type's lifted parameters at the receiver's, by name, in two passes, so an own argument named like a lifted parameter (`e := r` beside `Bx`'s `r`) was replaced again, the instantiated domain no longer lay above the call's, the call kept no overloading, and the code generator named a template of the calling component that no jar holds. It now makes one call, `staticInstantiationLiftedAndUnlifted` (`:730`), which pairs each list with its own parameters as `staticInstantiation` does and replaces both in one pass; the replacement is factored out of `staticInstantiation` as `replaceStaticParams` (`:747`). This is the probe's patch, applied unchanged (fork C1). Test: `compiler_tests/GenericObjectFunctionalMethodCompiled` gains `glueAt` and `productAt`, each call's static argument `e` named `r`, asserting 3 and 13; I dropped the probe's second comment line, so that the file keeps one comment line.

**R-1458, the method's own parameters renamed apart (`ef349c1fe0`).** `inferLiftedStaticParams` (`:1259`) solves the receiver's static arguments and `inferStaticParamsHelper` (`:1126`) puts them, in its step 7, into the method's arrow, which still binds the method's own static parameters; a receiver's argument named like one of them (`p := e` for `glue[\nat e\]` called in `glueAt[\nat e, nat m\]`) was captured, and the checker refused the call, '[\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\])'. `inferStaticParamsHelper` now takes `renameApart` (default false); where it is set, a parameter left uninferred whose name a solved argument mentions is renamed to a fresh name first, at its binder and at each occurrence (`renameStaticParamsApart`, `:1216`, as `instantiateMethodApart` renames a dotted method's own parameters, `:2227`). `inferLiftedStaticParams` sets it (`:1283`). Test: `compiler_tests/GenericFunctionalMethodReceiverArgOwnName` (compile, link, run), the probe's `XXX` program under a plain name; walk runs it, 'PASS', rc 0.

**R-470, a written static argument against its bounds (`f4be6a26b6`, `8d32d70a88`).** The `FunctionalRef` case of the checker (`scala_src/typechecker/impls/Functionals.scala:2271`) instantiated each overloading at the written static arguments with `staticInstantiation`, which matches kinds only, so `n[\String\]("d")` for `n[\T extends Number\](s: String): T` compiled, where a dotted call's written arguments are checked against their bounds (`staticArgsMatchStaticParamsForApp`, `STypesUtil.scala:853`). `staticInstantiation` (`:691`) now takes `checkBounds` (default false), which the `FunctionalRef` case sets; `unmetStaticArgBound` (`:895`) finds the first type argument that is not below an upper bound of its parameter or above a lower one, the paired parameters taking their arguments in the bounds, as the dotted check does. A function's own `where` constraint is an upper bound of its parameter in its arrow (`STypesUtil.scala:226-234`), so it is checked too. A bound that names a parameter with no argument here, a lifted parameter or a `where` clause's variable, is left as it was, since the lifted ones are inferred only later (NEW-C-1). Where every overloading is dropped and one broke a bound, the refusal names it (`unmetWrittenStaticArgBound`, `:934`; `Functionals.scala:2286-2301`): 'Ill-formed call of n: The static argument String does not satisfy the corresponding bound Number.', in the words of the ill-formed type's message (`TypeWellFormedChecker.scala:372`). Tests: `compiler_tests/XXXStaticArgBoundTopLevelCall` (the row's call) and `XXXStaticArgWhereTopLevelCall` (`g[\String\]("s")` for `g[\U\](u: U): String where { U extends Shows }`, F-250's sentence), each a refusal test over a plain-named component, each pinning its message and 'has 1 error', so that `n[\T\](s)` in `n`'s own body, a written argument within its bound, is accepted.

The message commit changed two revival tests of a broken bound at a call (climb batches 16 and 18), which `ant testQuick` on `f4be6a26b6` reported red, 'Saw wrong failure. compile' (`ProjectFortress/TEST-RESULTS/fast-compiler`, 2 failures of 2099):

- `XXXStaticArgBoundAtCall.test`: before `compile_err_WIcontains=Ill-formed type: V[\\T\\] The static argument T does not satisfy the corresponding bound K.`; after `compile_err_WIcontains=Ill-formed call of vec: The static argument T does not satisfy the corresponding bound K.` The value checked, `T` outside `K` reported at the call on line 13, is kept.
- `XXXStaticArgBoundNestedCall.test`: before `compile_err_contains=XXXStaticArgBoundNestedCall.fss:13:36-` (the inner call); after `...:13:26-` (the outer call), and its comment line: before "is reported at the inner call, and the outer call is not reported"; after "is reported once, at the outer call, whose refusal leaves the inner call unchecked". Its 'has 1 error' is kept. The outer `next[\T\]` writes `T` outside `K` itself; before, its own argument went unchecked (R-470), and only the inner call's result type was reported.

**Walk's half of R-470 (`40b4bcaa70`).** Walk runs `g[\Boolean\](true)` for `g[\T extends String\](x: T)` at a top-level call, where it refuses the dotted form, 'a bound is not met', and the checker now refuses it: `tests/XXXStaticArgBoundTopLevelWalk.fss` with `load_exception_contains=No matches for instantiation`, row NEW-C-3.

## 2. The failing runs and the passing runs

On the base's code (the seeded tree, before any build of an edit):

    $ echo "Expected failure: junit.sh on the base's code reports FAILURES!!! with 6 failures of 7 tests: GenericObjectFunctionalMethodCompiled links OK but its run dies 'Unable to read serialized data for GenericObjectFunctionalMethodCompiled?$glue???$?fortress/AnyType$Any' before PASS; GenericFunctionalMethodReceiverArgOwnName's compile and link are red, ...; XXXStaticArgBoundTopLevelCall and XXXStaticArgWhereTopLevelCall red, 'Saw wrong failure. compile', ..."
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test GenericFunctionalMethodReceiverArgOwnName.test XXXStaticArgBoundTopLevelCall.test XXXStaticArgWhereTopLevelCall.test
    java.lang.Error: Unable to read serialized data for GenericObjectFunctionalMethodCompiled?$glue???$?fortress/AnyType$Any, recommend you delete the Fortress bytecode cache and relink
        - [\nat e\](Bx[\p,r\], Bx[\r,e\])->Bx[\p,e\] is not applicable to an argument of type (Bx[\e,m\], Bx[\m,4\]).
    3) ProjectFortress/compiler_tests/StaticArgBoundTopLevelCall(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    4) ProjectFortress/compiler_tests/StaticArgWhereTopLevelCall(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 7,  Failures: 6,  Errors: 0

The same run shows a plain-named `.test` whose compile reports errors red whatever its keys say: '1) ProjectFortress/compiler_tests/GenericFunctionalMethodReceiverArgOwnName(...) junit.framework.AssertionFailedError: Must satisfy FAIL or fail should not appear in output compile' (`FileTests.java:420`).

Each row passed after its own fix (`junit-r1436`: 'OK (29 tests)', the row's test and the probe's fourteen neighbours; `junit-r1458`: 'OK (32 tests)'; `junit-r470b`: 'OK (2 tests)'). The last run, on `8d32d70a88`, after the last change of code:

    $ echo "Expected failure (each seen on the base's code above): ... On the final code: all pass, with the five tests of a broken bound at a call and the fourteen neighbours, OK"
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh final ProjectFortress/compiler_tests GenericObjectFunctionalMethodCompiled.test GenericFunctionalMethodReceiverArgOwnName.test XXXStaticArgBoundTopLevelCall.test XXXStaticArgWhereTopLevelCall.test XXXStaticArgBoundAtCall.test XXXStaticArgBoundNestedCall.test XXXStaticArgBoundAtCallNotAtUse.test XXXStaticArgBoundAtCallOnce.test XXXStaticArgBoundAtEachCall.test <the fourteen>
    . run ProjectFortress/compiler_tests/GenericObjectFunctionalMethodCompiled (967ms) PASS
    . run ProjectFortress/compiler_tests/GenericFunctionalMethodReceiverArgOwnName (939ms) PASS
    OK (39 tests)

The walk `XXX` test, green, then red on a deliberate change (the call made the dotted `Q.n[\Boolean\](true)`), then restored (`git diff --no-index` empty):

    $ echo "Expected failure: harness-one.sh reports XXXStaticArgBoundTopLevelWalk green as an expected failure, OK (1 test): walk loads and runs g[\Boolean\](true) for g[\T extends String\] clean, printing true, where the rule refuses it"
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/rung-checker-static-name-capture/h1 ProjectFortress/tests/XXXStaticArgBoundTopLevelWalk.fss ProjectFortress/tests/XXXStaticArgBoundTopLevelWalk.test
     Saw expected failure: loaded and ran, not refused at load
    OK (1 test)
    (deliberate change) No matches for instantiation of method n[\T extends FortressLibrary.String\](x:T):T ... with [FortressBuiltin.Boolean]: a bound is not met
    Tests run: 1,  Failures: 1,  Errors: 0

`ant testQuick`, once on `f4be6a26b6` (2 failures, above) and once on the final code, `8d32d70a88`:

    $ ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 229.643 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 341.487 sec
        [junit] Tests run: 2099, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 984.539 sec
    BUILD SUCCESSFUL

## 3. Where the fix belongs, and the precedent

All three rows are in the compiled checker's static instantiation (`explorations/coordinator/map/modules-and-phases.md`, B.6, the type check). The members are those that the brief names. Ways the code offers, and the one taken for each, are in "Decisions". Precedents: the probe's patch for R-1436 (one site; no other site of `isDynamicallyApplicable` makes two substitutions: its other caller, `reachedOverloadings`, passes both lists empty); `instantiateMethodApart`, the one renaming apart in the file, for R-1458; `staticArgsMatchStaticParamsForApp`, the one bound check of written static arguments, for R-470 (its one caller, `Functionals.scala:2066`, the dotted call). Of `staticInstantiation`'s ten callers (`TypeSchemaAnalyzer.scala:307`, `:310`; `OverloadingOracle.scala:179`, `:183`; `CoercionOracle.scala:128`; `Functionals.scala:777`, `:2271`; `STypesUtil.scala:1148`, `:1161`, `:1171`, in inference), only `Functionals.scala:2271` takes written arguments; it alone sets `checkBounds`.

Competing declarations: `grep -rlw` of each added name over `ProjectFortress/src/com/sun/fortress/`, `ProjectFortress/tests` and every `ProjectFortress/*_tests` folder finds only the rung's own (`staticInstantiationLiftedAndUnlifted`, `replaceStaticParams`, `renameStaticParamsApart`, `renameApart`, `checkBounds`, `unmetStaticArgBound`, `unmetWrittenStaticArgBound`, and the components `GenericFunctionalMethodReceiverArgOwnName`, `StaticArgBoundTopLevelCall`, `StaticArgWhereTopLevelCall`, `XXXStaticArgBoundTopLevelWalk`), and one field of another class, `StaticTypeReplacer.replaceStaticParams` (`compiler/typechecker/StaticTypeReplacer.java:65`), a Java boolean that the private Scala method does not meet.

For the skill writer: `references/compiler.md`, "The checker's gaps", the third sub-bullet of "A `where` clause's constraint", "a static argument written at a top-level call, against its parameter's bound (ledger R-470)", holds after this rung only for a bound that names a static parameter the call does not write (NEW-C-1); `record.md`, "Revival change", gives the material.

## 4. What the specification settles

A functional method is a top-level function over its own and its type's static parameters (`Specification/basic/traits.tex`, "Method Declarations"), and the names of one declaration's static parameters do not reach another's: a call's own argument `r` and the type's parameter `r` are different variables, so neither capture is a rule. Rule T-Invk requires an invocation's static arguments to satisfy their bounds (`Specification-1.0-frozen/appendices/calculi/basic/static.tex:190-201`, the premise at `:195`), as R-470's row cites; the revised specification's prose says only that static arguments are written or inferred. No sentence of `Specification/` names R-1436, R-1458 or R-470: `grep -rn '~1436\|~1458\|~470' Specification --include=*.tex` prints nothing.

## 5. Programs run old against new

- `Library/Set.fss`, `FORTRESS_LIBRARY=one ... typecheck Set.fss` from `Library/`, the base by `old-fortress.sh` and the final code: 8 errors each. The base reported `NodeSet[\E\]` and `EmptySet[\E\]` ill-formed at `:72` and accepted `:86`; the final code reports 'Set.fss:73:5-74:1: Ill-formed call of NodeSet: The static argument E does not satisfy the corresponding bound StandardTotalOrder[\E\].' and 'Set.fss:86:5-20: Could not check call to function quicksort' (`fromCopiedArray`'s `quicksort[\T\](a)`, `T extends E`, for `quicksort[\T extends StandardTotalOrder[\T\]\]`). No program compiles `Set` today; row NEW-C-2.
- No other program was run on both: the tests' failing runs above are the base's.

## 6. The stages and the checker's time

Both stages ran on `8d32d70a88`, the final code (and once each on `f4be6a26b6`, before the message commit, with the same tables).

- Count: `checker-count-postedit.txt` against the last landed gate's `explorations/compile-ladder/climb-batch-40b/gate/checker-count.txt`: `diff` prints nothing (`#total 0`, `#locations 0`, `#crash none`).
- Distance: `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40b/gate/distance.txt <tree>/tmp/.../distance-postedit.txt` prints 'DISTANCE SAME   0'; `dist-post/errors.tsv` holds its header only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's time (compiler.md, "The checker's time"), the count stage timed with `time explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`, each in this worktree: `base` on the base's code before the first build of an edit (the brief forbids other runs in the base build; the code is the base build's, `git diff 76ef521a45 -- ProjectFortress/src` empty), `change` on `f4be6a26b6`, and the final code. Machine: nproc 4, Intel(R) Xeon(R) Processor @ 2.30GHz, cpu family 6, model 173, cpu MHz 2300.000, booted 2026-12-12 02:08:46, openjdk 25.0.5.1, `FORTRESS_THREADS=1`, other agents running.

| run | commit | load at start | real |
|---|---|---|---|
| base | 76ef521a45 (unedited tree) | 6.81 | 98.955 s |
| change | f4be6a26b6 | 1.90 | 77.538 s |
| final | 8d32d70a88 | 7.73 | 95.545 s |

The results are the same: each table equals `base`'s (`diff` empty), and each `run.txt` equals `base`'s once the tree's path is replaced by `TREE` (0 lines differ). No slowdown. The second pass: a JFR profile of one count run on `f4be6a26b6` (`JAVA_TOOL_OPTIONS=-XX:StartFlightRecording=...,settings=profile`, `jfr view hot-methods`), 4,289 execution samples: the new members hold none (`renameStaticParamsApart` 0, the bound check 0, `staticInstantiationLiftedAndUnlifted` 0), `replaceStaticParams` 122, the walker `staticInstantiation` ran before the factoring, and `isDynamicallyApplicable` 3. The top frames: `Walker.walkCases7$` 6.76 %, `walkCases5` 3.68 %, `walkCases4` 3.52 %, `walkCases3` 3.17 %, `walkCases0` 3.12 %, `BoxesRunTime.equals2` 3.03 %. The profile shows no gain in the changed code, so the pass changed nothing and no `pass` run was made.

## 7. microGPT compiled

`explorations/compile-ladder/plan-41/probes/composition/run3.sh <tree> c` on `8d32d70a88`, at one thread, against the fourteen jars that `OneLibraryComponents.test` built ('OK (14 tests)'):

- C5, `MicroGptQuick`: 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0, no change to its programs; and at four threads (`run3.sh <tree> c4t 4`, its header 'threads 4'), 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', rc=0.
- C4, `MicroGptFlatQuick`: the loader and corpus pass; then 'FAIL: Can't assign indexed with bounds ([0,1,2,3,... 15] BY [0,1,2,3,... 15]) to differently-sized subarray', R-1435, rung K's.
- The APL program: `fortress link MicroGptAplQuick` crashes, 'Parameter 'apiName' to the IdOrOpOrAnonymousName constructor was null', R-1063, rung A's.

`FULL=1 run3.sh <tree> cfull`: C5's check beside C4, `MicroGptAgainstC4`, compiles `ArrayAlgebra`, `MicroGptData` and `MicroGpt` and links (rc=0); its two loader checks pass; it then stops at C4's R-1435 wall, the same 'Can't assign indexed with bounds' line, rc=1. C4's full check stops at its ill-typed line (R-1463, K's), 'An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ().'; the APL program's at R-1063.

## 8. The interpreter's suite on the compiled path

The gate's list, on `8d32d70a88`, as the gate's step 7 runs it:

    $ explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv - tmp/rung-checker-static-name-capture/listed tmp/rung-checker-static-name-capture/listed-out
    LISTED	404	PASS 404	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0

No listed program fails; none leaves the list.

Step 10's candidates: the five programs of `ProjectFortress/tests/` that the list does not hold and that call a generic functional method of a generic trait or object (`FunctionalMethodStaticArgsWalk`, `GenericFunctionalMethodBesidePlainWalk`, `GenericFunctionalMethodsExcludingWalk`, `GenericTraitFunctionalMethodsNestedWalk`, `InheritedGenericFunctionalMethodBesidePlain`), each under both libraries:

    $ explorations/coordinator/tools/suite-compiled/run.sh <tree>/tmp/rung-checker-static-name-capture/candidates.tsv - tmp/rung-checker-static-name-capture/suite tmp/rung-checker-static-name-capture/suite-out
    LISTED	10	PASS 0	FAIL 10	LEAVES 0	GONE 0
    FAIL	one	tests/FunctionalMethodStaticArgsWalk.fss	compile exit 1: Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.compiler.index.FunctionalMethod cannot be cast to class com.sun.fortress.compiler.index.Method ...

All ten stop in the code generator, `OverloadSet$ForTraitOrObject.getFunctionToCall` (`OverloadSet.java:2952`), R-724, a generic functional method overloaded beside a plain one; the old code stops each the same way under the prelude (`old-fortress.sh <base-build> <private> compile P.fss`, rc=1, the same `ClassCastException`). None joins the list, so `explorations/compile-ladder/gate/suite-compiled.tsv` is unchanged.

## 9. Sentences of the specification made false

None. No sentence of `Specification/` or of Appendix I states what the compiled checker does with a static argument written at a top-level call or with a static parameter's name at a generic functional method's call (the grep of section 4, and `grep -n 'written static argument\|static argument written' Specification/appendices/changes.tex`, which prints only `:4453`, on inference of a written argument with a static parameter in it, untouched).

## 10. Points to report

- Each row's fix, by file and member: R-1436, `STypesUtil.scala` `isDynamicallyApplicable`, `staticInstantiationLiftedAndUnlifted` (new), `replaceStaticParams` (factored out of `staticInstantiation`); R-1458, `inferStaticParamsHelper` (`renameApart`), `renameStaticParamsApart` (new), `inferLiftedStaticParams`; R-470, `staticInstantiation` (`checkBounds`), `unmetStaticArgBound` and `unmetWrittenStaticArgBound` (new), and `Functionals.scala`'s `FunctionalRef` case.
- Each test failing on the base and passing after: section 2. No expected failure promoted. Two revival tests' keys respelled (section 1).
- C5's quick check 7 of 7 at one thread and at four; its check beside C4 stops at C4's R-1435 (section 7).
- The count's and the distance's tables equal the last gate's; the checker's time (section 6).
- A row not small: R-470's bound that names a static parameter the call writes no argument for (NEW-C-1), left open.
- Open rows that cite a file the rung edited, beyond its section's, and why each stays (fork X3, P-180): `STypesUtil.scala`: R-307 (a `bool`, `dim` or `unit` parameter refused by name at inference), R-853 (specificity by a `Bottom` instance), R-1306, R-1307 and R-1308 (the code generator's dispatch to another component), each its own member that the rung does not edit; R-291 and R-1063, rung A's. `Functionals.scala`: R-506, R-507 (the coercion attempt), R-756 (a `where` variable's member), R-764 (a method's own `bool` argument at a dotted call), R-805, R-1007, R-1012 (a reference to a generic function off an arrow type, at `instantiatedReference`, not the static instantiation), R-1015, R-400, R-1009, R-1286, R-1292, R-1390, R-579, R-1017, R-1444, R-1456, R-1008, R-480, R-482, R-1085, R-1298: numerals, inference, coercion, overloading and reductions, none at the `FunctionalRef` case's static instantiation that the rung edits.
- Reserved point: a refusal that R-470's check brings to the one library: `Set.fss:86`, a component that neither stage checks and that the checker already refused (section 5; NEW-C-2). The count's `FortressLibrary` and the distance's fourteen components show none.
- Reserved point: programs of the compiled tracks that the checker newly refuses or accepts besides the rung's tests: none. `ant testQuick` passes with the two respelled tests, refused before and after; the gate's list passes 404 of 404 (section 8).
- Sentences of the specification made false: none (section 9).

## 11. Decisions

1. R-1436 by the probe's one substitution (fork C1). Not taken: the lifted parameters first, then the own, which captures where a lifted argument names an own parameter; renaming the own parameters apart there, which the one pass makes unneeded. Evidence: the probe's section 3, and its neighbours passing here.
2. R-1458's renaming in `inferStaticParamsHelper`'s step 7, keyed by the names that the solved arguments mention, set by `inferLiftedStaticParams` alone. Not taken: (a) renaming in `inferLiftedStaticParams` keyed by the names in the call's argument types, which misses a name that reaches the solution through a type variable's bound; (b) renaming in every partial inference, which reaches the other callers of the helper (`Functionals.scala:463`, `:824`, `:1411`, `STypesUtil.scala:1099`), which no row names; (c) renaming every own parameter always, which renames where nothing clashes. With no clash the type is returned as it is, so every other check is unchanged: the count's `run.txt` is identical.
3. R-470 at `staticInstantiation`, by a flag that only the `FunctionalRef` case sets. Not taken: (a) `staticInstantiationForApp` at that site, which clears every static parameter, the lifted ones of a functional method's type too (`STypesUtil.scala`, its `clearStaticParams(body)`); (b) the check in every `staticInstantiation`, which reaches inferred arguments in inference and `isDynamicallyApplicable`. A bound naming an unwritten parameter is left unchecked rather than compared with an unbound variable; NEW-C-1 holds it.
4. The refusal names the bound ('Ill-formed call of n: The static argument String does not satisfy the corresponding bound Number.'). Not taken: the old 'Wrong number or kind of static arguments for function: n', which would have replaced, for `XXXStaticArgBoundAtCall`, a message that named the bound with one that does not. Cost: two revival tests' keys respelled, one place moved (section 1).
5. R-470's tests as refusal tests named `XXXName.test` over a plain component, as `XXXBoundCheckSameNameTwoScopes.test` and `XXXObjectExpressionGetterReturnType.test` are. Not taken: the brief's plain `StaticArgBoundTopLevelCall.test`, red before and after the fix: a plain `.test` whose compile reports errors fails 'FAIL or fail should not appear in output' (`FileTests.java:420`, seen in the base run). The brief's expected red, 'Saw wrong failure', is the `XXX` form's (`FileTests.java:410`), which the base run printed.
6. A second refusal test for a `where` constraint (`XXXStaticArgWhereTopLevelCall`), since F-250 names the case. Not taken: one program with both calls, whose two refusals one `compile_err_contains` key cannot both pin.
7. Walk's half of R-470 as a walk `XXX` test and row NEW-C-3. Not taken: closing R-470 with walk's half uncited (F-433 cites R-470 for it).
8. The base timing run in this worktree before the first build, the base's code. Not taken: the base build, where the brief allows only `old-fortress.sh`.
9. The quick check at one thread, `run3.sh`'s default, and once at four, as the probe ran it; the check beside C4 at one thread only, since it stops at C4's wall.

## 12. Defects and their homes

- R-1436: home 1, `compiler_tests/GenericObjectFunctionalMethodCompiled`.
- R-1458: home 1, `compiler_tests/GenericFunctionalMethodReceiverArgOwnName`.
- R-470: home 1, `compiler_tests/XXXStaticArgBoundTopLevelCall` and `XXXStaticArgWhereTopLevelCall`.
- NEW-C-1, a bound that names a static parameter the call writes no argument for: home 3, a row with reproducer `none`: a rule settles it, but no gated test can hold a program that the checker accepts and the rules refuse (an `XXX` compile test with `compile_err_contains` reports 'Saw wrong failure', one without it 'Expected failure or exception, saw none', `FileTests.java:396-412`). Its program and output are in the row's notes.
- NEW-C-2, `Set`'s written static arguments that break their bounds: the library, which the rung does not edit; a row, home 3 for now, the rule (T-Invk) settling it.
- NEW-C-3, walk's half of R-470: home 2, `tests/XXXStaticArgBoundTopLevelWalk.fss` and its row.

## 13. Commands worked out

- The JFR profile of the count stage: `JAVA_TOOL_OPTIONS="-XX:StartFlightRecording=filename=<dir>/rec-%p.jfr,settings=profile" explorations/coordinator/tools/checker-count/run.sh <out> <scratch>`; the larger of the two recordings is the checker's (the other is `javac`'s); `jfr view --width 160 hot-methods <rec>`; a method's inclusive samples by `jfr print --events jdk.ExecutionSample --stack-depth 200 <rec>` and a count of the samples whose stack names it.
- A library component through the checker under the one library: from `Library/`, `FORTRESS_LIBRARY=one FORTRESS_CACHES=<private> ../bin/fortress typecheck Set.fss`; the old code's by `old-fortress.sh <base-build> <private> typecheck Set.fss` with `FORTRESS_LIBRARY=one` and the JDK's setup lines exported.
