<!-- Climb batch 39c, rung O: the compiled checker's overloading. Bounds that exclude (R-786), a method redeclared on a second path (R-1037), a where-bounded static parameter (R-871), a numeral's call that cannot fix a size (R-446's numeral form), a numeral's tie at 10^k (review-queue item 455, no defect at the base), and ExclusionOracle deleted. -->
# Rung O: the checker's overloading triage

- problem: the review queue's triage of 2026-12-08, items 9, 559, 460 and 455 (`explorations/reviews/review-queue-triage-2026-12-08.md:33-37`, `:40`), and the ledger rows R-786, R-1037, R-871 and R-446 (`explorations/fortress-gap-ledger.md:656`, `:673`, `:665`, `:595`), each seen red through the harness on the base (section 3).
- spec: `Specification/advanced/overloading.tex:531` ("Declarations with Static Parameters"); `Specification/basic/traits.tex:584-590` ("Method Declarations"); `Specification/basic/trait-parameters.tex:331` ("Where Clauses"); `Specification/basic/overloading.tex:291` ("Overloading Resolution"); no instance is Bottom, `Papers/Variance/rules.tex:159`.
- precedent: `STypesUtil.makeArrowFromFunctional`, which folds a declaration's where constraints into its static parameters' bounds for a call (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:203-234`); `OverloadingChecker.declaredReceiverArrow`, the plain receiver of the Return Type Rule of an override (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:241-255`); `XXXNatUnknownSizeArm`, the refusal of a typed argument's call that cannot fix a size (`ProjectFortress/compiler_tests/XXXNatUnknownSizeArm.test:3`).
- deviation: the overloading check folds only constraints on a functional's own static parameters, not the where clause's own variables, which makeArrowFromFunctional adds as parameters (`OverloadingChecker.scala:288-310`); R-1037's fix reads the plain receivers only for a pair whose self-typed arrows are equivalent, not for every dotted method (`OverloadingChecker.scala:257-273`); the R-446 refusal test is an XXX-named refusal, as the harness needs for a compile that fails (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:1090`), where the brief named it SizedArmUnfixableRefused; the item 455 test has no fix, since the base passes it; R-871's fix reaches the methods' own where conditions too (`ownStaticParamsApart`), with a test the brief did not name.
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExclusionOracle.scala` (deleted), `ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingJUTest.scala` (`git log --diff-filter=A` of ExclusionOracle.scala names the team's 5a68404fdf of 2012-07-19).

One launch worked this rung. Base 229ff3c188, whose code is that of the base build 2f1b01c2d1 (`git diff --stat 2f1b01c2d1 229ff3c188 -- ProjectFortress Library build.xml bin` prints nothing). Commits, on `wip/rung-checker-overloading-triage`:

| commit | what |
|---|---|
| d8b9c89104 | R-786: a parameter whose bounds meet only at Bottom has no instance; `XXXExclusionExcludingBoundsBox` promoted to `ExclusionExcludingBoundsBox` |
| 3b18f87efe | R-1037: the lower redeclaration is more specific by its plain receiver; `TraitMethodDiamondRedeclaredGenericCompiled` |
| 537314fea5 | R-871: a where condition on a functional's own static parameter is its bound; `WhereBoundOverloadCompiled`, `WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodOverloadCompiledLink` with `XXXWhereBoundMethodOverloadCompiled` |
| 323157e77b | R-446's numeral form: the retry that passed over a sized declaration goes; `XXXSizedArmUnfixableRefused`; `LiteralDefaultCompiled.fss:28` respelled |
| 19f229e8b6 | ExclusionOracle deleted with its three imports |
| c9feb0d969 | item 455: `one_library_tests/OneLibraryNumeralPowerTie`, a test with no fix |
| 445f7b8c60 | `InferO2Pos.fss:7` respelled after R-446's refusal |

## 1. What changed and why

**R-786, bounds that exclude.** The exclusion test's bounds reading (`TypeSchemaAnalyzer.emptyWithBounds`, called by `meetEmptyWithBounds` from `OverloadingOracle.excludes`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:367`) unifies the meet of `[\T extends Red\]Box[\T\]` and `[\U extends Blue\]Box[\U\]` into one parameter bounded by both, and then asked only whether the body is below Bottom; `Box[\T'\]` is not, so the pair stayed refused, 'Invalid overloading of tint'. Now each disjunct is also empty where a parameter of the bounds substitution has bounds whose meet is Bottom (`noInstance`, `TypeSchemaAnalyzer.scala:529-536`): no static argument is Bottom (P-48; `Papers/Variance/rules.tex:159`, the E-Sub premise `γ ≠ Bottom`), so the existential has no instance. `XXXExclusionBoundsMeetAtObject`, whose bounds `A` and `B` meet at an object `C`, stays refused.

**R-1037, a method redeclared on a second path.** `checkProvider` read each dotted method's arrow with its self type as receiver (`toMethodArrows`); in a self-typed trait that is `P[\O\] & O`, so `Top[\Second\].m` and `Again[\Second\].m` had equivalent arrows, and the No Duplicates test in `checkOverloading` refused them, 'There are multiple declarations of m with the same parameter type: (Second)'. Each dotted arrow now keeps beside it, by identity, its arrow with the plain declaring type as receiver (`toMethodArrowsWithReceivers`, `withDeclaredReceiver`, refactored out of `declaredReceiverArrow`); two equivalent arrows whose plain receivers are strictly ordered are no duplicates, and their return types are checked on the plain receivers, one way (`lowerByReceiver`, `OverloadingChecker.scala:257-273`, `:724-725`, `:784-786`). The plain diamond already passed so, the receivers `Top` and `Again` being ordered. The brief cites `OverloadingChecker.scala:329`; that line is `checkDuplicatesBesideLibrary`'s message, against the library; the refusal of the diamond is `checkOverloading`'s, at `:682` on the base, found by its words.

**R-871, a where-bounded static parameter.** The overloading check built a functional's arrow from its header's static parameters alone (`getStaticParameters`), so `h[\U\](u: U) where { U extends A }` beside the same with `B`, `A excludes { B }`, read as two declarations at `U`, 'There are multiple declarations of h'; R-1314's pair `f[\T\](x: T) where { T extends A }` beside `f[\U\](x: U)` likewise. `boundedStaticParameters` (`OverloadingChecker.scala:288-310`) adds to each of the functional's own static parameters the bounds that its where constraints give it, as `makeArrowFromFunctional` does for a call; the arrows of functions and functional methods (`toFunctionArrows`, `:131`, `:133`) and of a type's methods (`ownStaticParamsApart`, `:316`, `:320`) read it. A constraint on a trait's parameter, or on a where clause's own variable, is not folded.

**R-446's numeral form, a size the call cannot fix.** `checkApplicableWithInference` retried, without the numeral's default, a declaration that the default at its `ZZ32` parameter made applicable and whose size the call left unknown; the retry found it not applicable, so `ee(5)` passed over `ee[\nat n\](x: ZZ32)` to `ee(x: Any)`, and the compiled run died in the sized arm, 'NumberFormatException'. The retry goes (`impls/Functionals.scala:285-290`): the declaration keeps its unfixed size, and `resolved`'s check of an unfixed overloading more specific than every candidate (`:1203` on the base) refuses the call, 'Could not infer static argument nat n without context', as it refuses `ee(z)` for `z: ZZ32` (`XXXNatUnknownSizeArm`). By P-46 the numeral's most specific declaration is the sized one, and by P-40 a call that cannot fix its size is refused.

**Item 455, a numeral's tie.** No change of code: `10^k` for `k: ZZ32` runs `ZZ32`'s power at the base. The departure the triage names, a tie rule that acts only where the tied candidates differ at the numerals alone, was removed by climb batch 32's rung N (b190b8eb259, which deleted `numeralTie`'s condition `differ.forall(i => exprs(i).exists(isNumeral))`). The test pins the answer. `strToFloat`'s base stays `ten: ZZ = 10` (`Library/FortressLibrary.fss:4918`).

**ExclusionOracle deleted.** `scala_src/typechecker/ExclusionOracle.scala` was named only by its own file and three imports (`compiler/StaticChecker.java:43`, `scala_src/overloading/OverloadingJUTest.scala:20`, the count stage's shadow copy); the build and the whole tracks are its check.

## 2. The tests, failing on the base and passing after

All failing runs below ran on the base's code: the first in the worktree before its first build of an edit (the build began 19:32:27), the rest through `old-fortress.sh` on the base build.

    $ echo "Expected failure: ExclusionExcludingBoundsBox compile red, 'Invalid overloading of tint' (R-786)" ... (five lines, one per test)
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh basefail ProjectFortress/compiler_tests ExclusionExcludingBoundsBox.test TraitMethodDiamondRedeclaredGenericCompiled.test WhereBoundOverloadCompiled.test WhereBoundBesideUnboundedCompiled.test XXXSizedArmUnfixableRefused.test    (19:29:43)
        Invalid overloading of tint in component ExclusionExcludingBoundsBox:
        There are multiple declarations of m with the same parameter type: (Second)
        There are multiple declarations of h with the same parameter type: U
        There are multiple declarations of f with the same parameter type: T
         Saw failure, but did not satisfy compile_err_contains; expected
        Tests run: 10,  Failures: 10,  Errors: 0

The Expected failure lines as echoed: 'ExclusionExcludingBoundsBox compile red, 'Invalid overloading of tint' (R-786)'; 'TraitMethodDiamondRedeclaredGenericCompiled link red, 'There are multiple declarations of m with the same parameter type', then its run red (R-1037)'; 'WhereBoundOverloadCompiled typecheck red, 'There are multiple declarations of h with the same parameter type: U' (R-871)'; 'WhereBoundBesideUnboundedCompiled compile red, 'There are multiple declarations of f with the same parameter type: T' (R-871, R-1314's pair)'; 'XXXSizedArmUnfixableRefused compile red, the program compiles, 'Expected failure or exception, saw none' (R-446)'. The fifth failed as 'Saw wrong failure', the harness's word for an unmet `compile_err_contains` in an XXX test whose compile passes (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:406-410`), the failure expected.

Three tests changed after that run, each seen red again on the old code:

    $ echo "Expected failure: ExclusionExcludingBoundsBox (parameters named T and U) compile red on the old code, 'Invalid overloading of tint'"
    $ old-fortress.sh /home/user/fortress-base39c <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox.test    (19:34:25)
        Invalid overloading of tint in component ExclusionExcludingBoundsBox:
        Tests run: 3,  Failures: 3,  Errors: 0
    $ echo "Expected failure: TraitMethodDiamondRedeclaredGenericCompiled, with fm added, link red on the old code, ..."    (19:37:55)
        There are multiple declarations of m with the same parameter type: (First)
        Tests run: 2,  Failures: 2,  Errors: 0
    $ echo "Expected failure: WhereBoundBesideUnboundedCompiled (compile and link keys) red on the old code, ..."    (19:42:07)
        There are multiple declarations of f with the same parameter type: T
        Tests run: 2,  Failures: 2,  Errors: 0

The second parameter of `tint` was renamed `U` after the fix: with both named `T` the checker accepts and the code generator stops, 'duplicate entry' (R-1212). `WhereBoundBesideUnboundedCompiled` lost its run keys: its run dies 'Unable to read serialized data', as its header twin's does at the base (R-537).

The where-bounded methods' pair, a test that the fix's own probe added, red on the old code:

    $ echo "Expected failure: WhereBoundMethodOverloadCompiledLink red on the old code, 'There are multiple declarations of h with the same parameter type: (U)'; XXXWhereBoundMethodOverloadCompiled's run red, 'Could not load', REACHED unmet"    (19:40:12)
        There are multiple declarations of h with the same parameter type: (U)
        F. run .../XXXWhereBoundMethodOverloadCompiled (195ms) Could not load XXXWhereBoundMethodOverloadCompiled
        Tests run: 2,  Failures: 2,  Errors: 0

It is the rung's first XXX test of a defect, shown on a deliberate fix (the bounds moved into the headers for one run, then restored, `junit.sh xxxdeliberate` and `xxxasis`, 19:41:53):

        . run ProjectFortress/compiler_tests/XXXWhereBoundMethodOverloadCompiled (766ms) REACHED
        PASS
        Did not see expected failure
        Tests run: 2,  Failures: 1,  Errors: 0
    restored:
        Saw expected failure (Exit code != 0)
        OK (2 tests)

`OneLibraryNumeralPowerTie` passes on the base, 'Expected: no failure' echoed before it (`FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh basetie`, 19:30:01): '. run ProjectFortress/one_library_tests/OneLibraryNumeralPowerTie (918ms) PASS', 'OK (3 tests)'.

The passing runs, on the final code (19f229e8b6 and its two test commits), in `ant testQuick`'s compiler track and `ant testOneLibrary` (section 7):

     compile ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox  OK (time = 45ms)
     run ProjectFortress/compiler_tests/ExclusionExcludingBoundsBox (499ms) Passed
     link ProjectFortress/compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled  OK (time = 247ms)
     run ProjectFortress/compiler_tests/TraitMethodDiamondRedeclaredGenericCompiled (566ms) Passed
     typecheck ProjectFortress/compiler_tests/WhereBoundOverloadCompiled  OK (time = 34ms)
     link ProjectFortress/compiler_tests/WhereBoundBesideUnboundedCompiled  OK (time = 150ms)
     link ProjectFortress/compiler_tests/XXXWhereBoundMethodOverloadCompiled  OK (time = 184ms)
     compile ProjectFortress/compiler_tests/XXXSizedArmUnfixableRefused  Saw expected failure
     . run ProjectFortress/one_library_tests/OneLibraryNumeralPowerTie (1941ms) PASS    (junit.sh onecomp, after the deletion's build)

The expected failure promoted: `compiler_tests/XXXExclusionExcludingBoundsBox` to `compiler_tests/ExclusionExcludingBoundsBox`, its `compile_err_contains=Invalid overloading of tint in component XXXExclusionExcludingBoundsBox` replaced by `compile`, `link`, `run`, `run_out_contains=PASS`.

## 3. Where the fix belongs, and the precedent

- R-786's site is the one the brief and F-277 name: `emptyWithBounds` reads the bounds substitution's images (`boundsSubstitution`); the meet of a parameter's bounds is `TypeAnalyzer.meet` (`types/TypeAnalyzer.scala:80`), Bottom where they exclude. Ways: (a) read a merged parameter whose bounds meet at Bottom as no instance, taken; (b) refuse at the reduction (`reduceED`) to merge parameters whose bounds exclude, which changes the reduction that every rule reads; (c) a rule in `OverloadingOracle.excludes` beside the three, which would repeat the unification.
- R-1037: `checkOverloading` is shared by functions and methods; the plain receiver already existed for overrides (`declaredReceiverArrow`, the one precedent in the file). Ways: (a) the plain receiver only where the self-typed arrows tie, taken; (b) every dotted method's arrow with the plain receiver and the self type kept for the exclusion test (as `exclusionArrows` does for functional methods), which P-157's sentence on specificity reads for, but which reorders every dotted pair of every self-typed trait of the library, where an arrow over `P[\O\]` and another over a plain trait would no longer be ordered by `O`; (c) drop the replaced declaration from the provider's set, as `allMethodsNotReplaced` does for the code generator, which leaves the replaced pair's Return Type Rule unchecked.
- R-871: the precedent is `makeArrowFromFunctional` (`STypesUtil.scala:203-234`), which folds the where constraints into the static parameters for a call. Ways: (a) the same fold in the overloading check's own arrows, taken; (b) the overloading check built from `makeArrowFromFunctional`, which also adds the where clause's variables as parameters and changes every arrow's construction; (c) the fold in `TypeSchemaAnalyzer` from the arrow's where clause (`getWhere`), which the arrows here do not carry. One other site of the same fold: none in `OverloadingChecker.scala` before this change (`grep -n getWhereClause` printed nothing).
- R-446: the retry was added with the numeral defaults (53a6074ed7, climb batch 29), to keep the earlier answer. Ways: (a) delete it, taken; (b) keep it and refuse in `resolved` when the passed-over declaration is the numeral's most specific, which keeps two attempts where one gives the answer.

## 4. What the specification settles

- R-786: the pair is valid; no static argument is Bottom (P-48), and the overloading chapter's existential reduction reads bounds (`advanced/overloading.tex:531`, P-157). The triage's item 9.
- R-1037: the object inherits both declarations (`basic/traits.tex:584-590`), and the lower one is more specific by its receiver (item 559).
- R-871: a where condition on a function's own static parameters bounds them (P-151; `basic/trait-parameters.tex:331`).
- R-446: P-40's sentence, "A call that cannot fix a size of the declaration that it would choose is refused, also inside an overload set, instead of passing over that declaration"; P-46 names the sized declaration the numeral's choice (item 460). The form `ee(a)` for `a: Any` reaches the sized arm only by dispatch, which the specification does not describe (`Specification/appendices/changes.tex:6886-6889`).
- Item 455: P-46.

## 5. Programs run old against new

| program | old (base) | new |
|---|---|---|
| `DiamondG` (R-1037's pair, dotted, two orders) | compiled: 'There are multiple declarations of m with the same parameter type: (First)', '(Second)'; walk: 'B', 'B' | compiled 'B' five times with a functional method and a narrowed return beside it (`DiamondG2`); walk the same |
| `DiamondGWiden` (the lower redeclaration widens its return type) | four errors, among them 'There are multiple declarations of n' and a Return Type error read on the self types | two errors, the Return Type Rule on the plain receivers, as the plain form `DiamondPWiden` gives one |
| `PickWhere` (R-871's pick pair) | compiles and runs, 'named cat', 'int' | the same |
| `HWhere`, `HMethodWhere` (R-871's h pair, function and object method) | 'There are multiple declarations of h' | accepted; the code generator stops, 'duplicate entry' (R-1212), the parameters sharing the name `U` |
| `FWhere` (R-1314's pair) | 'There are multiple declarations of f with the same parameter type: T' | compiles; the run dies 'Unable to read serialized data', as `FHeader`, its header twin, at the base (R-537) |
| `FWhereB`, F-27's pair `f[\T\](x: T) where { T extends A }` beside `f(x: B)` | accepted | refused, 'Invalid overloading of f', as walk refuses it, 'fails the Meet Rule' |
| `PWhereTogether`, R-787's pair (`where { T extends Object }`) | not run on the base | compiles and prints 'PASS'; walk refuses it (R-787) |
| `SizedEe` (`ee(5)`) | compiles; run 'NumberFormatException'; walk 'undefined variable [n]' | 'Could not infer static argument nat n without context' |
| `SizedEeAny` (`ee(a)`, `a: Any`) | compiles; run 'NumberFormatException' | the same (R-446 stays open) |
| `SizedEeVar` (`ee(b)`, `b: ZZ32`) | 'Could not infer static argument nat n without context' | not run again: the code path is the same |
| `PowTieType`, `PowShapes`, `PowStr` (10^k at exponents of ZZ32, NN32, NN64, ZZ64, ZZ, in SUM and at a context) | each types and runs at the numeral's default; `x = 10^k` is ZZ32 | not run again: no code of the tie changed |

All compiled runs here are under `FORTRESS_THREADS=1`; walk is the same code on both trees.

## 6. The stages and the checker's timing

The count, on 19f229e8b6's code (c9feb0d969, whose later commit is a test), against the comparand `explorations/compile-ladder/climb-batch-39b/gate/checker-count.txt`:

    $ diff explorations/compile-ladder/climb-batch-39b/gate/checker-count.txt tmp/.../checker-count-postedit.txt
    20c20
    < #shadow	matches the tracked StaticChecker
    ---
    > #shadow	STALE: ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java has changed since the copy was taken; refresh the copy and the checksum in run.sh

Every other row is equal: `#total 0`, `#locations 0`, `#crash none`. The STALE line is the checksum's (`explorations/coordinator/tools/checker-count/run.sh:70`), which this rung could not refresh (section 11); the copy matches the tracked file but for its instrumentation, as before (`diff ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java` prints only the probe lines).

The distance, on the same code, against `explorations/compile-ladder/climb-batch-39b/gate/distance.txt`:

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-39b/gate/distance.txt tmp/.../distance-postedit.txt
    DISTANCE SAME   0

`#total 0`, every kind 0, `#crash none`, `#shadow every shadow edit matched the tracked sources`, 128 s (FortressLibrary 83). The per-site list: `dist-post/errors.tsv` and `explorations/compile-ladder/gate/distance-sites.tsv` hold only their header, `diff` prints nothing: no site moved. No pair of the library's declarations is accepted or refused otherwise.

The checker's time (compiler.md, "The checker's time"; P-148). Machine: nproc 4, Intel Xeon @ 2.30 GHz, JDK 25.0.5.1. Both runs `time explorations/coordinator/tools/checker-count/run.sh`:

| run | code | load at start | real |
|---|---|---|---|
| base | 229ff3c188 (the worktree before its first build of an edit) | 2.12 2.34 3.54 | 76.5 s |
| change | c9feb0d969 | 9.42 8.38 6.18 (rung D's three JVMs) | 86.3 s |

No slowdown of several times. The two tables differ only in the `#shadow` line, above; the two `run.txt` files are equal once each tree's path is replaced by one word (`diff` prints nothing). The second pass: a JFR profile of the count stage's checker on the change (4,833 execution samples) puts the time in the syntax-tree walker (`Walker.walkCases7$` 363 self samples, `walkCases5` 181, `walkCases2` 163, `ASTGenHelper$.scalaify` 163, `walkCases4` 162, `BoxesRunTime.equals2` 157), and the changed members at 4 samples or fewer each, inclusive (`checkApplicableWithInference` 4, `toMethodArrowsWithReceivers` 3, `boundedStaticParameters` 1, `noInstance` 0): the profile shows no gain in this rung's code, so the pass changed nothing, and `change`'s results stand for `pass`'s.

## 7. The whole tracks

    $ ant testQuick    (c9feb0d969, 19:55:21)
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 122.43 sec       (library)
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 170.033 sec     (othercompiler)
        [junit] Tests run: 2046, Failures: 3, Errors: 0, Skipped: 0, Time elapsed: 558.946 sec   (compiler)
        BUILD FAILED

The three failures are `compiler_tests/InferO2Pos`'s compile, link and run: its `ee(5)` beside `ee[\nat n\](x: ZZ32): ZZ32 = 1` is now refused, 'Could not infer static argument nat n without context' (`InferO2Pos.fss:19:12-15`). Line 7 is respelled in 445f7b8c60 (section 9), and the test passes alone on the same code: `junit.sh o2pos ... InferO2Pos.test LiteralDefaultCompiled.test`: 'OK (5 tests)'. No code changed after the track.

    $ ant testOneLibrary    (445f7b8c60, the same code)
        [junit] Tests run: 157, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 346.083 sec
        BUILD SUCCESSFUL

`OneLibraryComponents` also compiled the one library's fourteen components under the new checker (`junit.sh onecomp`, 'OK (17 tests)').

## 8. The compiled suite

The candidates, programs of `ProjectFortress/tests/` not on `explorations/compile-ladder/gate/suite-compiled.tsv` that the change can reach, each under both libraries (`explorations/coordinator/tools/suite-compiled/run.sh <list> - ...`):

| program | one | prelude |
|---|---|---|
| `tests/GenericPairExcludingWalk.fss` | checker passes; code generator 'duplicate entry' (R-1212, both parameters `T`) | the same |
| `tests/GenericFunctionalMethodsExcludingWalk.fss` | code generator `ClassCastException: FunctionalMethod cannot be cast to ... Method` (R-724) | the same |
| `tests/GenericPairNestedBoundsWalk.fss` | 'duplicate entry' (R-1212) | two errors of the prelude |
| `tests/WhereBoundFunctionCallWalk.fss` | refused at compile, not as its `.test` names ('Ob must subtype A') | the same |
| `tests/GenericWhereOverloadsSameParamNameWalk.fss` | 'duplicate entry' (R-1212) | the same |
| `tests/XXXGenericWhereBesideUnboundedWalk.fss` | run 'Unable to read serialized data' (R-537) | the same |
| `tests/NumeralWhereRefusedWalk.fss` | refused at compile, not as its `.test` names | the same |
| `tests/OverrideAfterWhereBoundWalk.fss` | PASS, 'refused at compile as its .test names' | PASS |

`tests/OverrideAfterWhereBoundWalk.fss` joins the list under `one`. The change does not reach it: the base's code refuses it with the same two errors, 'Invalid overloading of g in trait G' and 'Invalid override of g in trait G', under the compiler's prelude (the skeptic's run, `SKEPTIC.md`, section 3), so it joins as a program that passed before too, not one that the checker now accepts or refuses. The 19 listed programs nearest the change (a `where` clause or a `nat` parameter) were run under their listed libraries too: section 8b.

## 8b. The listed compiled programs nearest the change

The 19 programs of the gate's list that write a `where` clause or a `nat` or `int` static parameter (`tests/GenericMethodBesideConditionedMethodWalk.fss`, `GenericMethodOverloadSetWalk`, `GenericOverloadStaticArgKindsWalk`, `GenericPairExcludesTogetherWalk`, `GenericSizePairNestedWalk`, `NatOpenWalk`, `NumeralCoercionBodyWalk`, `NumeralGenericOwnTypeWalk`, `NumeralMinusOnceWalk`, `NumeralMostSpecificWalk`, `RadixPointLeadingZerosWalk`, `WhereBoundOverloadWalk`, `XXXGenericMethodTraitWhereWalk`, `XXXGenericPairWhereExcludesTogetherWalk`, `XXXNatSizeExclusionWalk`, `XXXWhereVariableObjectWalk`, `genericTest1`, `genericTest2`, `natInference0`), each under its listed library, on the final code:

    $ explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-listed-near.tsv - tmp/.../suite2 tmp/.../suite2-out
    LISTED	19	PASS 19	FAIL 0	LEAVES 0	GONE 0

The gate's step 7 runs the whole list.

## 9. Lines of tests changed

| file:line | before | after | why |
|---|---|---|---|
| `compiler_tests/LiteralDefaultCompiled.fss:28` | `ee[\nat n\](e: ZZ32): ZZ32 = 1` | `ee(e: ZZ32): ZZ32 = 1` | line 78's `assert(ee(5), 1, ...)` keeps its value and message; the size, which the body never read, existed for the retry that R-446's fix removes |
| `compiler_tests/InferO2Pos.fss:7` | `ee[\nat n\](x: ZZ32): ZZ32 = 1` | `ee(x: ZZ32): ZZ32 = 1` | line 19's `assert(ee(5), 1, ...)` keeps its value and message, as above |

Both are the revival's tests (53a6074ed7 and 8dc1a74d97), not the team's. No team line is respelled. The cases they held, a numeral's call of a sized declaration whose size it cannot fix, are `XXXSizedArmUnfixableRefused`'s now.

## 10. Sentences of the specification made false

- `Specification/appendices/changes.tex:3273-3283`, before: "They also differ on a pair whose static parameters' bounds exclude each other, as tint[T extends Red](x: Box[T]) beside tint[T extends Blue](x: Box[T]) where Red, Blue and Box are object types: the interpreter loads it, reading two static parameters whose bounds exclude each other as never one type, and the compiled type checker refuses it, its reduction making of the two static parameters one bounded by both, which it does not find empty: though its test of exclusion reads the bounds, Box[BottomType] is an instance of both domains (row 786 of the revival's gap ledger)." After, true: "They agree on a pair whose static parameters' bounds exclude each other, as ...: the interpreter loads it, reading two static parameters whose bounds exclude each other as never one type, and the compiled type checker accepts it, its reduction making of the two static parameters one bounded by both, which has no instance, since no static argument is BottomType."
- `Specification/appendices/changes.tex:6900-6907`, the clause "it reads no bound of a static parameter that stands inside a static argument (\secref{overloading-static-params})". After, true: "inside a static argument it reads of a static parameter's bounds only whether they meet at BottomType alone, which leaves the meet empty". The sentence's "is not settled" is the triage's item 9, now settled (P-48), for rung A.
- `grep -rn '~786\b\|~1037\b\|~871\b\|~446\b' Specification --include=*.tex` prints `appendices/changes.tex:3283` (above, made false) and `:6889` (R-446): "The instance of a nat or int parameter of a declaration that a call reaches only by dispatch, where nothing fixes it at run time, is not described; the rule of \secref{resolving-overloading} is for type parameters (row 446 of the revival's gap ledger)." Not made false: `ee(a)` still reaches the sized arm by dispatch alone.

No sentence of the specification names R-1037 or R-871. No Effect of Appendix I states the where clause, the receiver or the numeral's retry in the overloading check (`grep -rn "where.*clause.*overloading\|passes over" Specification --include=*.tex` prints only walk's dispatch sentence of R-589, `basic/inference.tex:317`, which this rung does not touch).

## 11. A step refused

The count stage's checksum of the tracked `StaticChecker.java` (`explorations/coordinator/tools/checker-count/run.sh:70`, `STOCK_SHA=3aa2305...`, of 2026-12-07) changes with the deleted import: the new file's `sha256sum` is `db4c3a3b3ef728c4e49108afaf91eecb854b5967906e968bf9a8d7a2ca275b82`. The edit of that line was refused by the session's permission check, and the brief keeps the tools under `explorations/coordinator/tools/` from the rung. Until the line is refreshed, the count table's `#shadow` row reads STALE, and the gate's `checker_compare` reads it as red (`explorations/coordinator/tools/gate-functions.sh:107-109`). The shadow copy itself is edited as the brief asks.

## 12. Points to report

- Each row's fix, by file and member: R-786, `TypeSchemaAnalyzer.emptyWithBounds` and the new `noInstance` (`TypeSchemaAnalyzer.scala:523`, `:529-536`); R-1037, `OverloadingChecker.toMethodArrowsWithReceivers`, `withDeclaredReceiver`, `lowerByReceiver`, `checkProvider`, `checkOverloading` (`OverloadingChecker.scala:241-273`, `:640`, `:724-725`, `:784-786`); R-871, `OverloadingChecker.boundedStaticParameters`, `toFunctionArrows`, `ownStaticParamsApart` (`:131`, `:133`, `:288-310`, `:316`, `:320`); R-446's numeral form, `Functionals.checkApplicableWithInference` (`impls/Functionals.scala:285-290`); ExclusionOracle, deleted with `StaticChecker.java:43`'s and `OverloadingJUTest.scala:20`'s imports.
- Each test failing on the base and passing after: section 2. The expected failure promoted: `XXXExclusionExcludingBoundsBox` to `ExclusionExcludingBoundsBox`.
- Rows that turned out not to be small: R-446's `ee(a)` form, a call that reaches the sized arm only by dispatch, whose instance the specification does not describe (`changes.tex:6886-6889`); its whole new line is in record.md. Item 455: no defect at the base (section 1).
- Lines of tests changed: `LiteralDefaultCompiled.fss:28`, `InferO2Pos.fss:7` (section 9). Programs of the gated tracks the checker now refuses: those two tests' `ee(5)`, respelled. Of the library: none (section 6).
- The stages: count 0 and distance 0, `#crash none`, the count's `#shadow` row STALE (section 11); the timing 76.5 s before, 86.3 s after, under a load of 2.1 and 9.4 (section 6).
- Sentences of the specification made false: `changes.tex:3273-3283`, `:6906-6907` (section 10).
- Open rows that cite a file edited, beyond the section's (P-180; fork X3): section 13.
- Files edited beyond those named: `compiler_tests/LiteralDefaultCompiled.fss` and `compiler_tests/InferO2Pos.fss` (section 9); `explorations/compile-ladder/gate/suite-compiled.tsv` (step 10's own file); the new tests `WhereBoundMethodOverloadCompiledLink.test` and `XXXWhereBoundMethodOverloadCompiled`, which the brief did not name.
- Reserved point, a program of the compiled tracks that the checker now accepts or refuses besides the rung's tests: `compiler_tests/InferO2Pos` and `compiler_tests/LiteralDefaultCompiled` (their `ee(5)` refused, respelled); `tests/OverrideAfterWhereBoundWalk.fss` passes compiled under both libraries and joins the list.

## 13. Open rows of the edited files (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` on the final tree:

- `TypeSchemaAnalyzer.scala`: R-853, left, a rule of its own (section 5 of the batch record).
- `OverloadingChecker.scala`: R-894, rung V's; R-545, R-813, R-814, R-817, R-835, R-918, R-1073, R-1096, R-1304, left, each a rule or a stage of its own, R-545 `CONTESTED` (fork L1's list).
- `impls/Functionals.scala`: R-446, its `ee(a)` form left (above); R-1373, traced and left (section 14); R-470, R-506, R-507, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-1009, R-482, R-1085, R-1298, each a check or a feature of its own; R-756 `CONTESTED`; R-579, PLAN's checker line; R-1017, R-1008, R-1286, R-1292, R-480, as K's list in the batch record gives them. R-400 is R-446's sibling: a declaration whose unfixed size is in its own parameter types is passed over at `recurOnArgs`'s `unfixedSize`, which is `None` there, not at the retry this rung deleted.
- `compiler/StaticChecker.java`: R-69, R-291, R-371, R-833, R-1063, R-1286, R-1292, none at the deleted import.
- R-1366 passes through `TypeSchemaAnalyzer` and `OverloadingOracle` and crashes in `SNodeUtil.alphaRenameTypeSchema`, a file this rung does not edit: left.
- R-1381 cites no file: traced and left (section 14).

## 14. Step 6: R-1373 and R-1381, traced

- R-1373. `numeralMeeting` (`impls/Functionals.scala:1494-1506` on the final tree) meets the numerals with the typed results at the typed results' join where each numeral converts into it, else at the numerals' default where it holds each typed result, else at nothing; for `if c then "s" else 1 end`, `String` takes no numeral and `ZZ32` does not hold `String`, so the join keeps `OR(NaturalNumeral[\1,10,1\],String)`. `XXXTypecaseSelectorNumeralBesideValue` stays an expected failure in testQuick. The fix needs a fourth meeting, at the join of the typed results and the numerals' default, and `joinInto` (`:1615`) to convert a numeral leaf into its default inside a join typed by a union, where today it converts the leaf into the join's type itself; `joinInto` and `numeralMeeting` also serve `impls/Misc.scala:1049`'s aggregates. Neither member is one that this rung's steps edit: not taken; its home is PLAN's checker line (fork X3).
- R-1381. Traced by an instrumented copy of `Functionals.scala` (a print at the end of `checkApplicableWithCoercion`, compiled into a scratch folder ahead of the build) on `explorations/reviews/numeral-places-audit/chk/IdgDeclaredTypeC.fss`, compiled with `FORTRESS_LIBRARY=one`:

        @@TRACE1381 checkApplicableWithCoercion T->T context=Some(QQ) byDefault=false chosen=List(T) found=List(List(QQ), List(QQ))
        @@TRACE1381 checkApplicableWithCoercion T->T context=Some(NN32) byDefault=false chosen=List(T) found=List(List(NN32), List(NN32))

  The compile prints no error. The site is the row's: `byDefault` is false wherever the call has an expected type, and the context's constraint fixes the whole-type parameter `T` at `QQ` and `NN32`. The fix changes how every generic call with a numeral and an expected type infers its static arguments (`basic/inference.tex:75-77`), in a member that no step of this rung edits: not taken; its home is PLAN's checker line (fork X3).

## 15. The ladder's two parse programs

    $ explorations/compile-ladder/plan-38/probes/ladder.sh . W03Parse W03bParseNoRange    (c9feb0d969)
    W03Parse walk=0 compile=0 run=0 same=yes stage=passes
    W03bParseNoRange walk=0 compile=0 run=0 same=yes stage=passes

Each runs on both paths and prints what walk prints ('parseFloat(-1.25e2) = -125.0', 'parseFloat(0.0625) = 0.0625', 'parseRow: 3 numbers, out[3] = 30.0'). The script's exit 1 is its last line's test of walk's exit code, 0.

## 16. Decisions

1. R-786: a merged parameter whose bounds meet at Bottom makes the disjunct empty. Not taken: refusing the merge in `reduceED`; a new rule in `OverloadingOracle.excludes` (section 3). Evidence: P-48; `Papers/Variance/rules.tex:159`; `XXXExclusionBoundsMeetAtObject` stays refused.
2. R-1037: plain receivers only for a tie of the self-typed arrows. Not taken: every dotted arrow at its plain receiver; dropping the replaced declaration (section 3). Evidence: the count's `run.txt` equal before and after; `DiamondGWiden` gives the plain form's Return Type error.
3. R-871: the fold covers a functional's own static parameters, for functions, functional methods and a type's methods. Not taken: the where clause's own variables, and a method's condition on its trait's parameter; building the check from `makeArrowFromFunctional`. Evidence: P-151; `HMethodWhere` showed the methods' refusal at the base, the same cause; `FWhereB` now refused as walk refuses it.
4. R-446: the retry deleted. Not taken: a refusal beside the retry (section 3). `ee(a)` left (fork X3), the row's new line in record.md.
5. Item 455: no change of code; the test committed as one with no fix. Not taken: a change to `numeralTie`, which the base does not need. Evidence: `PowTieType` and `PowShapes` at the base.
6. `tint`'s test renames its second parameter `U`, so that it runs; the shared name's stop is R-1212's. `WhereBoundOverloadCompiled` is a `typecheck` test, its `h` pair sharing `U` (R-1212); `WhereBoundBesideUnboundedCompiled` compiles and links, its run R-537's.
7. The where-bounded methods' pair: a link test and an XXX run test, its class load failure a new row (NEW-O-1, home 2). Not taken: leaving methods out of the fold, which would leave a P-151 refusal in place.
8. `LiteralDefaultCompiled` and `InferO2Pos` respelled without their unused size, keeping each assertion's value. Not taken: writing the static argument at the call, `ee[\1\](5)`, which leaves `ee(x: Any)` out of the call.
9. The checksum line of `run.sh`: not edited (refused, section 11); listed for the gather.

## 17. Defects and their homes

| defect | home | record |
|---|---|---|
| R-786 | 1 | `ExclusionExcludingBoundsBox` |
| R-1037 | 1 | `TraitMethodDiamondRedeclaredGenericCompiled` |
| R-871 | 1 | `WhereBoundOverloadCompiled`, `WhereBoundBesideUnboundedCompiled`, `WhereBoundMethodOverloadCompiledLink` |
| R-446, numeral form | 1 | `XXXSizedArmUnfixableRefused` (a refusal test, XXX by the harness's rule) |
| R-446, `ee(a)` form | 3, its row (open; the instance at dispatch is not described) | record.md's new line, reproducer none |
| the code generator's duplicate table field for two where-bounded generic methods of an object | 2 | `XXXWhereBoundMethodOverloadCompiled`, NEW-O-1 |
| the shared parameter name's code-generation stop, now reached with where bounds | 3, R-1212's row | a note in record.md |
| R-1314's pair compiled: the run dies as R-537's | R-537's row, home 2 there | `XXXOverloadTwoGenericBare`; R-1314's notes (record.md) |
| R-1373 | its row, left | `XXXTypecaseSelectorNumeralBesideValue` |
| R-1381 | its row, left | the audit's probe |
