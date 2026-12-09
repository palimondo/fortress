<!-- Climb batch 39, rung L (rung-library-scalar-float): strToFloat's exponent, the sized scalar extension and the checker refusal before it, and String's || at tuples of four to six. -->

# Rung L: the library's sized scalar extension and its float reader

- problem: C5's probes `explorations/run-c5/probes/C5StrToFloatExp.fss` and `explorations/run-c5/probes/C5ScalarSize.fss`, the planner's probe of the sixteen declarations (`explorations/coordinator/CLIMB-BATCH-39.md:1624-1649`), and item 616's probe of `println` at a tuple of four, `explorations/reviews/export-rule-616-probes-2026-12-07.md:103`
- spec: `Specification/basic/traits.tex:390-395` for NEW-L-1 (a trait or object extends one instantiation of a parameterized trait); none for R-1343, R-1342 and R-1263: `grep -rn 'strToFloat\|Scalar extension\|PREFIX_SUM\|(Any,Any,Any)' Specification --include=*.tex` prints nothing
- precedent: `Matrix`'s scalar `DOT` and juxtaposition, `Library/FortressLibrary.fss:3301-3311`; `strToFloat`'s own split at `'.'` by `upto` and `beyond`, `Library/FortressLibrary.fss:4879-4880` on the base; the api's `||` at pairs and triples, `Library/FortressLibrary.fsi:2656-2657`; P-157's bounds reading, `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:488` on the base
- deviation: the api's eight sized declarations stand in the scalar extension block, as the brief places them, not beside `Matrix`'s `DOT` in the api, `Library/FortressLibrary.fsi:2883`
- deviation: the eight at a `Vector[\T,n\]` that the section names are not declared, P-45's positional rule refusing them, `Library/FortressLibrary.fsi:2867-2870`
- deviation: `strToFloat` converts through `QQ`'s `asRR64`, which rounds once only where the digits and the power of ten are exact doubles (R-1152), `Library/FortressLibrary.fss:4921`
- historical: `Library/FortressLibrary.fss:4905`, `Library/FortressLibrary.fsi:2658`, `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:516`

One launch worked this rung. Base `d503b733f2`; the worktree seeded from `/home/user/fortress-base39` (its head `690f0eaa69`, code-equal to the base: `git diff --stat 690f0eaa69 d503b733f2` outside `explorations/` touches two prose files only). Commits, in order: `5dbdf94d6f` (R-1343), `13f92ffebc` (NEW-L-1, fork L1), `b1a862c702` (R-1342's `Matrix` half), `6485178651` (R-1263), then the record's commit.

## 1. What changed and why

**R-1343, `strToFloat`'s exponent** (`Library/FortressLibrary.fss:4905-4922`). The base summed the code points of every character but a sign and the point, so `E`, `-` and the exponent's digits were read as digits, with no error: `strToFloat("4.760494799422893E-5")` was 4.760494799422895. The function now splits the string at the first `E`, else the first `e`, into a mantissa and an exponent read by `strToInt` (which reads `+` and `-` as the sign); it sums the mantissa's digits into an exact `ZZ` as before, and divides by `10^(|frac| - ex)` or multiplies by `10^ex` into one exact `QQ` quotient before its one `.asRR64`. A string without `E` or `e` takes the old path unchanged.

**NEW-L-1, fork L1's refusal** (`ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala:489-527`, `:529-556`). Section 3.

**R-1342, the sized scalar extension** (`Library/FortressLibrary.fsi:2867-2890`, `Library/FortressLibrary.fss:3313-3343`). `+`, `-`, `MIN` and `MAX` between a `Matrix[\T,n,m\]` and a `T`, either way round, eight declarations in the api's scalar extension block, its comment rewritten, and eight bodies in the component after `Matrix`'s scalar `DOT` and juxtaposition, each `cast[\Matrix[\T,n,m\]\](me.map[\T\](fn (e: T): T => e + other))` and alike, the form of `Matrix`'s own `+`, `-` and `scale` (`Library/FortressLibrary.fss:3132-3137`). `T` is bounded by `Number` and `MultiplicativeRing[\T\]`, `Matrix`'s own bound, with `StandardMin[\T\]` or `StandardMax[\T\]` added for `MIN` and `MAX`. The eight at a `Vector[\T,n\]` are left out: section 4. The block's note on `-` (`Library/FortressLibrary.fsi:2875-2877`) now says that `-` is the only operator whose two orders differ, as the block holds sixteen.

**R-1263, `String`'s `||`** (`Library/FortressLibrary.fsi:2658-2660`). The api's trait `String` declares `opr ||(self, b:(Any,Any,Any,Any)):String` and the five- and six-element forms, the component's three (`Library/FortressLibrary.fss:4727-4732`). `FlatString`, compiled against the api, now implements them, and the compiled `println(a: Any)`'s `"" a` finds them.

## 2. The runs: each test failing on the base, then passing

Each failing run below ran on the base's code before the edit that it tests was built: the walk runs before the library source was edited, the compiled ones on the old code through `old-fortress.sh` with a private copy of the base build's `default_repository/caches-one` (`tmp/rung-library-scalar-float/old-caches-one`), except fork L1's, which ran in this tree before the checker was edited.

**R-1343, walk.** The echo, then `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-library-scalar-float/h1 ProjectFortress/tests/StrToFloatWalk.fss`:

    Expected failure: harness-one.sh reports StrToFloatWalk red (FAILURES!!!), its first exponent assert 'strToFloat of 4.760494799422893E-5' failing, since the base's strToFloat reads E and - as digits (4.760494799422895)
    FAIL: a RR64: 4.760494799422895 =/= a RR64: 4.760494799422893E-5; strToFloat of 4.760494799422893E-5
    FAILURES!!!
    Tests run: 1,  Failures: 1,  Errors: 0

Passing, the same command with `SizedScalarExtensionWalk.fss` beside it, on the final code (`6485178651`, run after the last edit): `OK (2 tests)`.

**R-1343, compiled.** The echo, then `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1343base ProjectFortress/one_library_tests OneLibraryRunStrToFloatExponent.test` (the tree's library not yet edited, its seeded `caches-one` the base's jars):

    Expected failure: junit.sh reports OneLibraryRunStrToFloatExponent's compile green and its run red (FAILURES!!!, Failures: 1), the run's assert 'strToFloat of 4.760494799422893E-5' failing and no PASS printed, on the base's strToFloat
    . compile ProjectFortress/one_library_tests/OneLibraryRunStrToFloatExponent  OK (time = 5596ms)
    FAIL: strToFloat of 4.760494799422893E-5
    Tests run: 2,  Failures: 1,  Errors: 0

Passing in the last compiled run (`junit.sh r1263fix ... OneLibraryComponents.test OneLibraryRunPrintTupleFour.test SizedScalarExtensionChecked.test XXXSizedScalarExtensionVectorChecked.test OneLibraryRunStrToFloatExponent.test`, `FORTRESS_LIBRARY=one ONE_JVM=1`, on `6485178651`'s code): `. run ProjectFortress/one_library_tests/OneLibraryRunStrToFloatExponent (2196ms) PASS` and `OK (20 tests)`.

**NEW-L-1.** The echo, then `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh l1base ProjectFortress/compiler_tests ExclusionSizedVectorScalar.test`:

    Expected failure: junit.sh reports ExclusionSizedVectorScalar's typecheck red (FAILURES!!!, Failures: 1), the checker refusing both sized PLUS declarations, 'Invalid overloading of PLUS in component ExclusionSizedVectorScalar', beside AddG's own PLUS
        Invalid overloading of PLUS in component ExclusionSizedVectorScalar:
         [\T extends AddG[\T\]\](AddG[\T\], T)->T @ ProjectFortress/compiler_tests/ExclusionSizedVectorScalar.fss:8:5-9:1
     and [\T extends Numb AddG[\T\], nat s\](Vec[\T,s\], T)->Vec[\T,s\] @ ProjectFortress/compiler_tests/ExclusionSizedVectorScalar.fss:15:1-85
    Tests run: 1,  Failures: 1,  Errors: 0

Passing, with the eight tests of its family (`junit.sh l1fix ... Exclusion*.test GenericPair*Exclu*.test`): `. typecheck ProjectFortress/compiler_tests/ExclusionSizedVectorScalar  OK (time = 278ms)` and `OK (12 tests)`; and in `ant testQuick` on the final code (section 8).

**R-1342, the `Matrix` half.** The echo, then `FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39 $PWD/tmp/rung-library-scalar-float/old-caches-one junit $PWD/ProjectFortress/one_library_tests/SizedScalarExtensionChecked.test $PWD/ProjectFortress/one_library_tests/XXXSizedScalarExtensionVectorChecked.test`:

    Expected failure: on the old code, fortress junit reports SizedScalarExtensionChecked's compile red (the checker refusing the matrix bindings: 'Right-hand side has type Array[\RR64,(ZZ32,ZZ32)\], but declared type is Matrix[\RR64,2,2\]'), and XXXSizedScalarExtensionVectorChecked green, its compile refused with 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\].' (Saw expected failure): Tests run: 2, Failures: 1
        Right-hand side has type Array[\RR64,(ZZ32, ZZ32)\], but declared type is Matrix[\RR64,2,2\].
    File SizedScalarExtensionChecked.fss has 8 errors.
     Saw expected failure
    Tests run: 2,  Failures: 1,  Errors: 0

(The first form of this test held the vector bindings too and failed alike on the old code, `old-fortress.sh ... junit .../SizedScalarExtensionChecked.test`: 'Right-hand side has type Array[\RR64,ZZ32\], but declared type is Vector[\RR64,3\].', 'File SizedScalarExtensionChecked.fss has 16 errors.'; it was split when the vector half proved blocked, and the split pair ran again on the old code, above.) Passing in the last compiled run: `. compile ProjectFortress/one_library_tests/SizedScalarExtensionChecked  OK (time = 3386ms)`, the XXX test ` Saw expected failure`, `OK (20 tests)`.

`XXXSizedScalarExtensionVectorChecked`, the first XXX test this rung adds, shown red on a deliberate fix: with the eight sized `Vector` operators declared in its own program for one run, the defect does not show, and `junit.sh xxxdemo ProjectFortress/one_library_tests XXXSizedScalarExtensionVectorChecked.test` (`FORTRESS_LIBRARY=one ONE_JVM=1`) reports it red; the file was then restored:

    Expected: with the eight sized Vector operators declared in the test program for this one run, so that the defect does not show, junit.sh reports XXXSizedScalarExtensionVectorChecked red (FAILURES!!!), its compile no longer refused
     Saw failure, but did not satisfy compile_err_contains; expected
    1) ...XXXSizedScalarExtensionVectorChecked(...)junit.framework.AssertionFailedError: Saw wrong failure. compile
    FAILURES!!!

(`fortress compile` of that program exits 0 with the one library; the harness names a compiled XXX program that has a `compile_err_contains` key "Saw wrong failure", as `tests-writing.md` says.)

`SizedScalarExtensionWalk.fss` cannot fail on the base: walk dispatches `v + one` to the unsized block, whose `map` builds its answer by `replica`, so the run-time value is still a `Vector` or a `Matrix` and every sized binding holds. Its run on the base's library, with the echo `Expected: harness-one.sh reports SizedScalarExtensionWalk green (OK (1 test)) on the base's library ...`, gave `OK (1 test)`; it guards the values of the new declarations. Its first form expected `matrix(3.0)` to fill the matrix and failed on the base, 'FAIL: a RR64: 3.0 =/= a RR64: 5.0; a number plus a number MAX a matrix': a failure of the test's own, `matrix(v)` being `v` times the identity (`Library/FortressLibrary.fsi:1926-1930`), settled by correcting the expected values before any edit of the library.

**R-1263.** The echo, then `FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39 $PWD/tmp/rung-library-scalar-float/old-caches-one junit $PWD/ProjectFortress/one_library_tests/OneLibraryRunPrintTupleFour.test`:

    Expected failure: on the old code, fortress junit reports OneLibraryRunPrintTupleFour's compile green and its run red (FAILURES!!!, Failures: 1): println of the four-element tuple dies with 'AbstractMethodError', FlatString lacking the api's || at a tuple of four, and run_out_contains unmet
    java.lang.AbstractMethodError
    Caused by: java.lang.AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$String ||?0(\=Tuple?fortress\|AnyType\%Any,...
    Tests run: 2,  Failures: 1,  Errors: 0

Passing in the last compiled run: `. run ProjectFortress/one_library_tests/OneLibraryRunPrintTupleFour (1766ms) (1,2,3,4)`, then `(1,2,3,4,5)`, `(1,2,3,4,5,6)`, `Passed`.

## 3. NEW-L-1: the trace and the repair

An instrumented copy of `TypeSchemaAnalyzer.scala`, compiled into `tmp/` ahead of the build on the class path, printed `emptyWithBounds`'s constraint for the planner's shape (`SizR.fss`: `AddG[\T extends AddG[\T\]\]` with `PLUS(self, other: T)`, `Vec[\T extends Numb, nat s\] extends { Arr[\T, ZZ32\], AddG[\Vec[\T,s\]\] }`, `Arr` below a trait that `excludes { Numb }`, and `PLUS[\T extends { Numb, AddG[\T\] }, nat s\](x: Vec[\T,s\], y: T)`):

    EWB body=(AND(Vec[\T$13,s$14\],(AddG[\T$15\] & {T$15})), AND(T$13,T$15))
    EWB c=And(Map(#r337 -> TPrimitive(Set(#z110),Set(),Set(#z110),Set(BottomType),Set(),Set()), #z110 -> TPrimitive(Set(Vec[\#r337,s$14\], #r337),Set(),Set(Vec[\#r337,s$14\], #r337),Set(),Set(),Set(AddG[\#z110\]))),Map(),Map()) ...
    EWB disjunct And(...) : unify None

The meet's one disjunct makes the group's parameter `#z110` both below and above `Vec[\#r337,s$14\]` and `#r337`, the vector's element: `X = T = Vec[\T,s\]`. The first equality comes from the vector's own instance of the group (two instances of `AddG` on one value must be one, `Specification/basic/traits.tex:390-395`), the second from `T`'s bound `AddG[\T\]` met with `X`'s. No finite type is its own vector's element. The unifier refuses the fixed point (`Formula.scala:733-736`, `tError`) and answers `None`, and `emptyWithBounds` read a disjunct without a unifier as not empty (base `TypeSchemaAnalyzer.scala:515`), so the pair was "Invalid overloading". The scalar-left form (`SizL.fss`) gives the same constraint, `#s1m4 = #tyo6 = Vec[\#tyo6,s$14\]`. The unsized block passes because `Arr[\T,I\]` is no group: only the bounds make `X = T`, and then `Arr & T` is empty by the exclusion.

The repair, `forcesCycle` (`TypeSchemaAnalyzer.scala:529-556`), called only where `unify` answers `None` (`:516`): it reads the disjunct's equalities as the unifier reads them (`Formula.getEquality`: a type both a lower and an upper bound of a variable), merges the variables made equal into classes, and answers true where a trait type in a class holds, in a static argument, a variable of a class on a path back to it. Such a disjunct has no solution, so it is read as empty. A variable at the top of an intersection or union does not count (`X = X & A` has solutions). After the repair, with the build: `SizR`, `SizL` and the planner's `SizedCombineOwn`, `SizedCombineOwnG` and `SizedCombineOwnNoNat` type check, exit 0; `SizedCombineOwnNoGrp` stays accepted; and a pair that overlaps, `SizNeg.fss` (`PLUS[\T extends Numb, nat s\](x: AnyAddG, y: Vec[\T,s\])` beside the group's `PLUS`), is still refused, 'Invalid overloading of PLUS in component SizNeg' (`bin/fortress typecheck <P>.fss` in `tmp/rung-library-scalar-float/l1/`).

## 4. R-1342's `Vector` half: P-45's positional rule

With NEW-L-1 repaired and all sixteen declarations in the library, the compile of the one library (`junit.sh r1342fix ... OneLibraryComponents.test ...`, `FORTRESS_LIBRARY=one`) refused the api in each of its fourteen components, 8 errors each, all at the `Vector` declarations:

    For +,
    the static parameters of [\T extends Number MultiplicativeRing[\T\], nat n\](Vector[\T,n\], T)->Vector[\T,n\] @ Library/FortressLibrary.fsi:2879:1-105 should correspond position by position
        to those of [\T extends Number AdditiveGroup[\T\], I extends Index\](Array[\T,I\], T)->Array[\T,I\] @ Library/FortressLibrary.fsi:2868:1-103:
        of the same kinds, with a return type that is a subtype of the other's under that correspondence.

This is P-45's surviving rule ("if one generic declaration is more specific than another, their static parameters must line up position by position"), which the checker tests only where the two declare as many static parameters of their own (F-75; `OverloadingOracle.satisfiesPositionalRule`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:201-215`; `OverloadingChecker.returnTypeCheck`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:1008-1011`). A `Vector` declaration's `[\T, nat n\]` against the unsized block's `[\T, I extends Index\]`: two against two, a size against a type at the second. A `Matrix` declaration's `[\T, nat n, nat m\]`, three against two, is not compared, and passes. The planner's count stage did not show the rule, since the api then stopped at the sixteen exclusion refusals. The specification calls the rule "one restriction that is not a rule of the language" (`Specification/advanced/overloading.tex:644-652`), and F-75 leaves its fate to the curator; P-45 keeps it. So declaring the eight at a `Vector` as the section gives them acts against a decision on record, and the rung did not take that step: the eight were taken out (`b1a862c702`), R-1342 stays open at its `Vector` half, and its reproducer becomes `XXXSizedScalarExtensionVectorChecked`.

A way within the record, not taken here because it reaches past the members that the section names (fork X3): the eight as functional methods of trait `Vector`, as its own `+` and `-` are (`Library/FortressLibrary.fss:2804-2807`), which declare no static parameters of their own. A probe program of that shape type checks beside the unsized block (`SizVecMeth.fss`, `opr PLUS(self, y: T): Vec[\T,s\]` and `opr PLUS(y: T, self)` in `trait Vec[\T extends { Numb, AddG[\T\] }, nat s\]`: exit 0), where the top-level form is refused with the message above (`SizVecTop.fss`, exit 255). `MIN` and `MAX` in that form need `T extends StandardMin[\T\]` as a condition of the method, which `Vector`'s bound lacks (P-151); not probed.

## 5. Where the fix belongs, and the precedent search

- `strToFloat`: the library (`Library/FortressLibrary.fss`), its only definition; both paths run it (walk, and the one library's compiled `FortressLibrary`). The ways: (a) split the exponent and scale the exact quotient before the one `asRR64`, taken; (b) the native `numeralRR64` (`simpleDoubleArith.numeralToDouble`, `Library/FortressLibrary.fss:734-736`), which rounds `v / r^m` once, not taken: it reads a string without an exponent anew wherever `QQ`'s `asRR64` rounds twice, against the section's "a string with no exponent reads as before", and the rounding of a `QQ` into `RR64` is R-1152's question (`CONTESTED`); (c) a new native over `Double.parseDouble`, not taken: Java on both paths for a function the library writes in Fortress. Precedent: the function's own split at `'.'` by `upto` and `beyond`; `strToInt`'s sign. C5's loader splits the exponent the same way (`explorations/run-c5/fable/src/MicroGptData.fss:15`); it is a model helper and keeps its line.
- NEW-L-1: the exclusion test read with the bounds, `TypeSchemaAnalyzer.emptyWithBounds`, the check that P-157's (ii) added (F-277); `OverloadingOracle.excludes` (`OverloadingOracle.scala:362-368`) calls it third. Other sites in the file that read a failed unification: one, `reduceED` (`TypeSchemaAnalyzer.scala:404`, `unifyWithDebug(c, debug).getOrElse(return None)`), a normalizer whose `None` means "no reduction" and makes no emptiness claim; left as it is. Ways not taken: `Formula.un` answering "no solution" apart from "cannot solve" (`Formula.scala`, beyond the section's files, and every caller of the unifier); `Vector` out of `AdditiveGroup`, which P-157 rejects.
- R-1342: the library's scalar extension block (P-88) and, by P-27, the library's own form for the sized ranks, `DOT` and juxtaposition at a `Vector` or `Matrix` and a `T`. Ten other scalar declarations follow the precedent's form at the sized ranks (`DOT` and juxtaposition, both orders, at `Vector` and at `Matrix`: `Library/FortressLibrary.fss:2888-2898`, `:3301-3311`); none of them has an unsized counterpart, so the positional rule never compared them.
- R-1263: the api, where the export check matches each api member with a component member; the component already held the bodies. Other sites of the same kind in `String`: none left, the component's `||` at four, five and six elements being its only members past the api's.

## 6. What the specification settles

NEW-L-1: a type extends at most one instantiation of a parameterized trait (`Specification/basic/traits.tex:390-395`), so a value of `Vector[\T,n\]` and of `AdditiveGroup[\X\]` has `X = Vector[\T,n\]`; with `T`'s bound `AdditiveGroup[\T\]` a value of both domains needs `T = Vector[\T,n\]`, which no type is. The pair is valid by the overloading rules (`Specification/advanced/overloading.tex`, "Declarations with Static Parameters"), as P-157 reads the unsized block. R-1343, R-1342 and R-1263: the specification says nothing of `strToFloat`, of the scalar extension or of `String`'s `||` at tuples (the grep of the provenance line). The positional rule that blocks R-1342's `Vector` half is no rule of the language by `Specification/advanced/overloading.tex:644-645`, kept by P-45.

## 7. Old against new

| program | old code (base) | this tree |
|---|---|---|
| `tests/StrToFloatWalk.fss` (walk) | red, 4.760494799422895 | green |
| `one_library_tests/OneLibraryRunStrToFloatExponent` | run red, 'FAIL: strToFloat of 4.760494799422893E-5' | `PASS` |
| `compiler_tests/ExclusionSizedVectorScalar` | 'Invalid overloading of PLUS' (2) | accepted |
| `SizedCombineOwn.fss`, `SizedCombineOwnG.fss`, `SizedCombineOwnNoNat.fss` (planner's) | refused (the planner's runs) | exit 0 |
| `SizNeg.fss` | not run on the base | refused, as it should be |
| `one_library_tests/SizedScalarExtensionChecked` | 8 errors | compiles |
| `one_library_tests/XXXSizedScalarExtensionVectorChecked` | refused, expected | refused, expected |
| `tests/SizedScalarExtensionWalk.fss` (walk) | green | green |
| `one_library_tests/OneLibraryRunPrintTupleFour` | `AbstractMethodError` | prints the three lines |
| a probe printing the elements of `matrix[\RR64,2,2\](3.0)` and of it with a number (walk, old code only) | `matrix(3.0)` is diagonal: `m 3.0 0.0 0.0 3.0` | not run |

## 8. The suites and the stages

`ant testQuick` on the final code (`6485178651`; the checker's Scala unchanged since `13f92ffebc`): `BUILD SUCCESSFUL`, `Total time: 15 minutes 38 seconds`; tracks `Tests run: 86, Failures: 0`, `Tests run: 263, Failures: 0`, `Tests run: 1995, Failures: 0`.

`ant testOneLibrary` on the same code: `BUILD SUCCESSFUL`, `Total time: 5 minutes 31 seconds`, `Tests run: 91, Failures: 0, Errors: 0`.

The count stage, on `6485178651`, after the last edit was built (`explorations/coordinator/tools/checker-count/run.sh tmp/rung-library-scalar-float/checker-count-postedit.txt tmp/rung-library-scalar-float/cc-post`): `#total 0`, `#locations 0`, `#crash none`, every api 0. Against the comparand, `explorations/compile-ladder/climb-batch-38c/gate/checker-count.txt`: `diff` prints nothing.

The checker's time (`compiler.md`, "The checker's time"), one run each, in one session, the same command, on nproc 4, Intel(R) Xeon(R) Processor @ 2.10GHz, 2100.000 MHz, openjdk version "25.0.5.1" 2026-11-17, the stage's own JVM at its own flags, `nice -n 19`, beside another rung's agent:

| run | tree | load at start | real | user |
|---|---|---|---|---|
| base | `/home/user/fortress-base39` | 3.77 4.54 4.55 | 1m47.930s | 2m44.556s |
| change | this tree, `6485178651` | 3.85 4.56 4.57 | 2m1.267s | 3m6.023s |

The two tables are equal (`diff tmp/count/base.txt tmp/rung-library-scalar-float/checker-count-postedit.txt` prints nothing), and the two `run.txt` files are equal once each run's tree and scratch paths are replaced by one word (`diff` prints nothing; 34 lines each). The second pass: a JFR profile of the same check on this tree (`-XX:StartFlightRecording=settings=profile`, `jfr view hot-methods`) shows no gain in the code this change touches: of 6650 execution samples, 1 is in `forcesCycle` and 5 in `emptyWithBounds` or below it. The top frames are the generated walker's, `Walker.walkCases7$` 6.90%, `walkCases4` 3.95%, `List.prependedAll` 3.64%, `walkCases5` 3.61%, `BoxesRunTime.equals2` 3.29%, `walkCases2` 3.19%, `Statics.anyHash` 3.07%: the tree walks of the whole checker, which this rung does not touch. No second pass was made, so no `pass` run and no further `ant testQuick`; `change`'s results stand for it. No memo was added.

**8a. The distance stage**, on `6485178651`, after the last edit was built (`explorations/coordinator/tools/distance/run.sh tmp/rung-library-scalar-float/distance-postedit.txt tmp/rung-library-scalar-float/dist-post`): `#total 0`, every `#kind` 0, `#crash none`, `#seconds 154 FortressLibrary 101`, `#shadow every shadow edit matched the tracked sources`, on nproc=4, Intel(R) Xeon(R) Processor @ 2.10GHz, load at start 4.22 3.38 4.41. Against the comparand, `explorations/compile-ladder/climb-batch-38c/gate/distance.txt`, `explorations/coordinator/tools/distance/compare.sh` prints `DISTANCE SAME   0`. The run's `errors.tsv` holds its header only, as does the per-site list `explorations/compile-ladder/gate/distance-sites.tsv`: no site moved.

**8b. The interpreter's suite on the compiled path.** The list held the programs of `ProjectFortress/tests/` that this change can reach, each under both libraries: `tests/StrToFloatWalk.fss` (edited; the gate's list holds it under `one`), `tests/SizedScalarExtensionWalk.fss` (new), `tests/printTests.fss` (tuples of four to six), `tests/ArrayScalarExtension.fss` and `tests/TransposedMatrixAndFreeze.fss` (a matrix and a number). `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-library-scalar-float/suite-list.tsv - tmp/rung-library-scalar-float/suite tmp/rung-library-scalar-float/suite-out`, on `6485178651`:

    LISTED	10	PASS 1	FAIL 9	LEAVES 0	GONE 0
    tests/StrToFloatWalk.fss	one	listed	PASS
    FAIL	one	tests/SizedScalarExtensionWalk.fss	compile exit 255: File SizedScalarExtensionWalk.fss has 8 errors.
    FAIL	one	tests/printTests.fss	compile exit 1: Exception in thread "main" java.lang.Error:
    FAIL	one	tests/ArrayScalarExtension.fss	run exit 1: java.lang.NoClassDefFoundError

`StrToFloatWalk` passes compiled under the one library with its new cases, as the gate's list needs; under the prelude, which declares no `strToFloat`, it fails, as on the base. No other program passes, so `explorations/compile-ladder/gate/suite-compiled.tsv` gains no line. `SizedScalarExtensionWalk` stops at R-1342's `Vector` half ('Could not check call to operator +'); `ArrayScalarExtension` under `one` now compiles and dies at its run, 'NoClassDefFoundError: n#89$RTTIc' (R-1173), where the count of 2026-11-24 stopped it at its link; `printTests` stops in the code generator, `TransposedMatrixAndFreeze` at three checker errors, as before. The script's exit 1 is its verdict on a list whose every line is "listed"; the gate's list is not changed.

## 9. Sentences made false

- The specification: none. `grep -rn '~1343\b\|~1342\b\|~1263\b' Specification --include=*.tex` prints nothing; no sentence of `Specification/` names `strToFloat`, the scalar extension or `String`'s `||` at tuples; the library chapters typeset from `Library/FortressLibrary.fsi` gain the eight `Matrix` declarations and the three `||` when the build typesets them.
- FACTS F-119, "The library's scalar extension is eight generic declarations": false since `b1a862c702`; true as "sixteen generic declarations: `+`, `-`, `MIN` and `MAX` between an `Array[\T,I\]` and a scalar `T`, in both orders, answering the unsized `Array[\T,I\]`, and the same four between a `Matrix[\T,n,m\]` and a `T`, answering the sized `Matrix[\T,n,m\]`, `T` bounded by `Number` and `MultiplicativeRing[\T\]` with `StandardMin[\T\]` or `StandardMax[\T\]` for `MIN` and `MAX`" (record.md).
- The comment of the api's block (`Library/FortressLibrary.fsi:2867-2872` on the base), "All eight return the unsized Array[\T,I\]", and its "This is the only pair here whose two orders differ": rewritten in the edit.
- The skill: no passage that I read names these rows; `revival-changes.md`'s "The library declares `+`, `-`, `MIN` and `MAX` between an array and a number" stays true.

## 10. Open rows that cite the files edited (P-180)

- `ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala`: `python3 explorations/coordinator/tools/ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/scala_src/types/TypeSchemaAnalyzer.scala` prints R-853 only, the specificity test's `Bottom` instance (`subEDsolution`, `:177`), a rule of its own (the planner's reading, `CLIMB-BATCH-39.md`, section 5); it stays.
- `Library/FortressLibrary.fss` and `.fsi`, about 100 open rows: each stays for the reason that the planner's reading groups it under (`explorations/coordinator/CLIMB-BATCH-39.md:1356-1363`); this rung's edits touch `strToFloat`, the scalar extension block, `Matrix`'s scalar operators and the api's `String`, and of the rows grouped there only R-1264 changes with them. R-1264 (the export check accepts a component's trait that overloads an exported member with one its api does not export): its only instance in the tree was the library's `String`, which R-1263's fix removes; the checker's gap stands, shown by a probe of this rung (`ExportExtraOverload`, a trait `Shape` with `area(self, tag: String)` beside its api's `area(self, scale: ZZ32)`: `fortress compile ExportExtraOverload.fss` exits 0, prelude and one library). Its whole new line is in `record.md`; it stays, the export check being rung K's file and no file of this rung.
- R-1152 (`QQ`'s `asRR64`, `CONTESTED`) and R-923 (`=` on pairs and triples only, a design the record does not settle) sit beside this rung's edits; they stay for the planner's reasons.

## 11. Points to report

- Each row's fix as made: R-1343, `strToFloat` (`Library/FortressLibrary.fss:4905-4922`); NEW-L-1, `TypeSchemaAnalyzer.emptyWithBounds` and the new `forcesCycle` (`TypeSchemaAnalyzer.scala:516`, `:529-556`); R-1342's `Matrix` half, eight declarations in the api (`Library/FortressLibrary.fsi:2883-2890`) and eight in the component (`Library/FortressLibrary.fss:3313-3343`); R-1263, three declarations in the api's `String` (`Library/FortressLibrary.fsi:2658-2660`).
- Each test, failing on the base and passing after: section 2.
- A row not small: R-1342's `Vector` half (section 4), its whole new line in `record.md`.
- R-1342's refusal by the checker: its cause (section 3), its row NEW-L-1, repaired.
- Lines of a test or of the library whose asserted value or text changed: `ProjectFortress/tests/StrToFloatWalk.fss:1`, the comment, before "strToFloat reads a leading minus as the sign and a 17-digit mantissa as its value.", after "strToFloat reads a sign, a 17-digit mantissa and an exponent after E or e as the value of the decimal that they write."; its five asserts kept, five added. The api's scalar extension comment (`Library/FortressLibrary.fsi:2867-2870`), before: "All eight return the unsized Array[\T,I\], where the Vector and Matrix scalar operators keep rank and size (Vector[\T,n\] to Vector[\T,n\]). Nothing is lost at run time, since map builds its result with replica and m + 1.0 is still a Matrix; a static checker sees only Array[\T,I\], so the rank and size of a sized argument are lost to it in the result."; after: "The eight on an Array return the unsized Array[\T,I\]; the eight on a Matrix, after them, return the sized Matrix[\T,n,m\], as Matrix's scalar DOT and juxtaposition do, so a static checker keeps a matrix's rank and size. A Vector and a number still answer the unsized Array[\T,ZZ32\] to it." Its note on `-` (`:2875-2877`), before: "This is the only pair here whose two orders differ: ..."; after: "- is the only operator here whose two orders differ: ...". No asserted value changed.
- The stages' tables against the comparand, and the checker's timing: section 8 and 8a.
- Sentences of the specification made false: none (section 9).
- Open rows citing an edited file: section 10, R-1264's new line.
- A file edited beyond those named: none; `OverloadingOracle.scala` and `OverloadingChecker.scala` were read, not edited.

## 12. Decisions

1. **`strToFloat` scales the exact quotient and converts once by `QQ`'s `asRR64`.** Ways not taken: the one-rounding native `numeralRR64`, which reads strings without an exponent anew where `QQ`'s getter rounds twice (R-1152, `CONTESTED`); a `Double.parseDouble` native. Evidence: the section's "a string with no exponent reads as before"; P-172.
2. **The exponent is split at the first `E`, else the first `e`, and read by `strToInt`.** Way not taken: reading the exponent's digits by hand. Evidence: `strToInt` reads both signs (`Library/FortressLibrary.fss:4886-4900`); a malformed exponent then fails in `strToInt`, not silently.
3. **NEW-L-1 repaired where the unifier already failed, in `emptyWithBounds`.** Ways not taken: `reduceED` reading a failed unification as `Bottom` (it normalizes every existential, not only the exclusion test's); a three-way answer from `Formula.un` (a file beyond the section's and every unifier caller); taking `Vector` out of `AdditiveGroup` (P-157). Evidence: section 3; the planner's probes.
4. **The cycle test counts a variable only inside a trait type's static argument.** Way not taken: any occurrence, as the unifier's `tError` reads it, which would call `X = X & A` empty though `A`'s subtypes meet it. Evidence: section 3; `SizNeg.fss` still refused.
5. **R-1342's `Vector` half not declared; its row stays open with an XXX test.** Ways not taken: the eight as top-level declarations, which P-45's positional rule refuses (acting against a decision on record); the positional rule narrowed in the checker (the same); an extra static parameter to pass the rule's equal-count scope (F-75), which games the scope; the eight as functional methods of trait `Vector` (within the record, but past the members that the section names, fork X3: a settled fix for the batch after). Evidence: section 4.
6. **The `Matrix` half lands.** Way not taken: leaving R-1342 whole with no declaration, as the brief's fallback for fork L1's refusal says. Evidence: the eight pass every check (count 0, `ant testOneLibrary` 91 of 91); P-180.
7. **The api's sized declarations stand in the scalar extension block, the component's beside `Matrix`'s scalar `DOT`.** Way not taken: the api's beside `Matrix`'s `DOT` (`Library/FortressLibrary.fsi:1940-1950`). Evidence: the section places them so.
8. **The sized declarations' parameters are named `me` and `other`, as the `DOT` declarations name them.** Way not taken: `x` and `y`, the unsized block's. A function's parameter names are not part of its header for the export check (`library.md`).
9. **`SizedScalarExtensionWalk` keeps its vector asserts.** They hold under walk on the base and after, as the run-time types do; the compiled half of the claim is the XXX test's. Way not taken: a walk test of matrices alone.

## 13. Defects and their homes

- R-1343, `strToFloat` reads no exponent: home 1, repaired; `StrToFloatWalk.fss` and `OneLibraryRunStrToFloatExponent`.
- NEW-L-1, the exclusion test's fixed point: home 1, repaired; `ExclusionSizedVectorScalar`. The gather adds its row and closes it.
- R-1342's `Matrix` half: home 1, repaired; `SizedScalarExtensionChecked`.
- R-1342's `Vector` half: deferred; no rule of `revival-changes.md` or the specification settles the declaration's form, and the rule that blocks it is P-45's; home 3 in its row, R-1342 narrowed (record.md), its reproducer the XXX test `XXXSizedScalarExtensionVectorChecked`, which records today's refusal and turns red when the eight bind.
- R-1263, the api's `String` lacks `||` at four to six: home 1, repaired; `OneLibraryRunPrintTupleFour`.
- R-1264, the export check's leniency: an existing row, its instance in the library removed by R-1263's fix; its new line in `record.md` names this rung's probe.

## 14. Competing declarations

`grep -rl '\b<name>\b' ProjectFortress/tests ProjectFortress/*_tests ProjectFortress/src/com/sun/fortress` for each name this rung adds (`OneLibraryRunStrToFloatExponent`, `ExclusionSizedVectorScalar`, `SizedScalarExtensionWalk`, `SizedScalarExtensionChecked`, `XXXSizedScalarExtensionVectorChecked`, `OneLibraryRunPrintTupleFour`, `forcesCycle`) prints only the name's own files. The library declarations add no name: `+`, `-`, `MIN`, `MAX` and `||` are overloads of the library's own.

## 15. Commands worked out

- A failing run of a one-library compiled test on the old code: copy the base build's `default_repository/caches-one` to `tmp/<role>/old-caches-one` once, then `FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh <base-build> $PWD/tmp/<role>/old-caches-one junit $PWD/ProjectFortress/one_library_tests/X.test`. `old-fortress.sh` copies only `default_repository/caches` into a new private folder, which holds no one-library jar.
- A trace of the exclusion test: an instrumented copy of `TypeSchemaAnalyzer.scala`, compiled with `java -cp "$CP" scala.tools.nsc.Main -classpath "$CP" -d <scratch>/classes`, its prints guarded by a system property, run as `java -D<property>=1 -Dfortress.caches=<copy> -cp "<scratch>/classes:$CP" com.sun.fortress.Shell typecheck P.fss`.

## 16. Rules for the skills

- `compiler.md`, "The checker's gaps", "Overloads": P-45's positional rule also compares a size parameter with a type parameter, so a sized declaration `[\T, nat n\]` more specific than a generic one `[\T, I extends Index\]` is refused; with a different count of own static parameters the rule does not apply. Evidence: section 4.
- `tests-writing.md`: a `.test` file's `run_out_contains` can check several lines with `\n` in one key; two keys of one name in a property file keep only the last.
