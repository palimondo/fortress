<!-- Climb batch 39, run 1, rung P (rung-compiled-pair-dispatch): the compiled dispatch method's arm for a member of one tuple parameter (R-1054) and a generic arm's answer cast to the dispatcher's range (R-1278), with R-495 and R-496 closed by the same cast and R-699 moved; tests, ladder, suites and record. -->

# Rung P: a dispatch method's arm for a pair, and a generic arm's answer

- problem: the ladder's first wall, every matrix and rank-3 array of the one library failing verification as its class loads, 32 of 75 programs (`explorations/compile-ladder/plan-39/probes/ladder.md:128-129`), and `APPCOV`'s 'ClassCastException' at the gate's step 7 (`explorations/fortress-gap-ledger.md:688`, R-1278)
- spec: `Specification/basic/overloading.tex:222-242` ("Applicability to Dotted Method Calls") and `Specification/basic/overloading.tex:330-349` ("Overloading Resolution"); `grep -rn '~1054\b\|~1278\b' Specification --include=*.tex` prints nothing
- precedent: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1026-1050` (`tupleElementsBridge`, a boxed tuple unpacked to its elements by the typed getters) and `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2096-2100` (`castArmResultToRange`, an arm's answer cast to the range)
- deviation: the one-value arm casts its argument to the tuple with `generalizedCastTo`, which allocates a tuple of the member's type, where the bridge receives a tuple already typed: `OverloadSet.java:1904-1907`; none from the specification
- historical: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1436`

Commits on `wip/rung-compiled-pair-dispatch`, from the base `d503b733f2`: `658f01ceb7` (R-1054, the one-value arm), `d227cd852b` (R-1278, with R-495 and R-496 promoted and R-699 rekeyed), `4cc7174f0e` (NEW-P-1's expected failure), `44676da5ae` (R-1054, the arm's form read from the dispatch method's descriptor, and the elements arm's tests). Final code: `44676da5ae`.

## What changed and why

**R-1054.** A dispatch method of an overload set whose members take one parameter is written by `OverloadSet.generateCall` (`OverloadSet.java:1436`). For a member whose one parameter is a tuple, the arm made its type tests from the tuple's elements, and its call loaded each element from a local of its own, `argumentLocal(j, firstArgIndex)`. A compiled method takes such a parameter as the elements, one JVM parameter each (F-378), so the arm is right where the dispatch method takes the elements too, which it does where its descriptor is a tuple member's (a tuple member is the principal, as `other_compiler_tests/toops`'s `f` at `(Any, Any)`), and wrong where the dispatch method takes the tuple as one value, which it does where its members' parameter types join to another type: an object's `get(t: (ZZ32, ZZ32))` beside `get(s: String)`, and the one library's `Array2` and `Array3` subscripts at the pair index, at `Range[\(ZZ32,ZZ32)\]` and at the open range. There the arm tested locals 0 and 1, `self` and the boxed pair, and loaded locals 1 and 2, of which 2 does not exist, and the JVM refused the class, 'Bad local variable type'.

Now `generateCall` reads the number of the dispatch method's JVM parameters from its own descriptor (`dispatchArgCount`, `OverloadSet.java:1457-1458`, by `getSignature(selfIndex())`, the descriptor that the definition writes, counted by `NamingCzar.parseArgs` as `CodeGen.forwardToPrincipal` counts one, `CodeGen.java:9093-9095`). Where it is one and the member's one parameter is a tuple of two elements or more, the arm's one type structure is the whole tuple's (`OverloadSet.java:1476-1486`), tested at the argument's local by the tuple's `isA`, and the call casts the argument to the tuple and pushes its elements by the tuple's typed getters (`pushTupleElements`, `OverloadSet.java:1931-1947`, called at `:1904-1907`) before the call at the member's descriptor. Where the dispatch method takes the elements, the arm stays elementwise, and its tests now read the dispatch method's argument locals (`element_arms`, `OverloadSet.java:1452`, `:1489-1492`, `:1550`): they read from local 0, which in an object's dispatch method is `this`, so the arm at `(ZZ32, ZZ32)` beside `(Any, Any)` never ran (the test's `TwoPairs` case, 'FAIL: 0 =/= 56' before). The partition is unchanged (`partitionByMethodArgCount`, `CodeGen.java:1797`, rung G's file), as the record asks.

`javap -p -c` of `Array2`'s `\=_\{_\}(Any)` in `caches-one/bytecode_cache/fortress.FortressLibrary.jar` (the class `FortressLibrary$Array2⟦⟧$DefaultTraitMethods`), the arm for the pair, before (base build's jar, as seeded) and after (the jar compiled at `44676da5ae`), runtime-values package elided:

    before                                         after
    18: aload_0                                    18: aload_1
    19: instanceof    FZZ32                        19: invokestatic  "\=ConcreteTuple⟦FZZ32,FZZ32⟧".isA:(Object)Z
    22: ifeq          47                           22: ifeq          57
    25: aload_1                                    25: aload_0
    26: instanceof    FZZ32                        26: aload_1
    29: ifeq          47                           27: checkcast     "AnyTuple⟦2⟧"
    32: aload_0                                    30: invokestatic  "\=ConcreteTuple⟦FZZ32,FZZ32⟧".castTo
    33: aload_1                                    33: dup
    34: checkcast     FZZ32                        34: invokeinterface "\=Tuple⟦FZZ32,FZZ32⟧".e1
    37: aload_2                                    39: checkcast     FZZ32
    38: checkcast     FZZ32                        42: swap
    41: invokeinterface Array2⟦…⟧.\=_\{_\}:(FZZ32;FZZ32;)T   43: invokeinterface "\=Tuple⟦FZZ32,FZZ32⟧".e2
                                                   48: checkcast     FZZ32
                                                   51: invokeinterface Array2⟦…⟧.\=_\{_\}:(FZZ32;FZZ32;)T

The call stays at the elements' descriptor, which no class of the library's matrices answers (R-1171): a pair that reaches this dispatch on a library matrix meets R-1171 until run 2's S2. `RangeInternals`' `FullRange2D$DefaultTraitMethods`, `\=_\{_\}(Any)`, had the same arm (`@36 aload_0; @37 aload_1; checkcast FZZ32; @41 aload_2`) and has the unpacking one now (`javap` of `RangeInternals.jar`, base and after).

**R-1278.** In the arm of a generic member that the dispatcher instantiates at run time, `generateCall` cast the answer to the arm's declared return type wherever `armResultIsCastToRange` said no (`OverloadSet.java:1887-1892`), and it said yes only where the dispatcher's range is a type variable. `APPCOV[\T, A extends T, B extends T\]` returns `CovariantCollection[\T\]` at its own `T`, and its dispatcher, `APPCOV(a: AnyCovColl, b: AnyCovColl): AnyCovColl`, is not generic, so the cast named `CovariantCollection⟦T⟧`, a class at a parameter that no class of the dispatcher instantiates, and every answer failed it. Now `armResultIsCastToRange` (`OverloadSet.java:2102-2111`) also says yes where the range is no type variable and the arm's return type names the arm's own static parameters (`namesStaticParameter`, `:2113-2128`, over `f.getF().staticParameters()`, the declaration's own, not a functional method's trait parameters); `castArmResultToRange` then casts to the range, the dispatcher's declared return type, which the Return Type Rule makes the answer a value of. A set without a principal member is unchanged.

The same cast was the death of two sibling rows, which now give walk's answers, and of a third, which now dies later (section "Defects and their homes").

## The tests, failing and passing

Each failing run below is through the harness, on the base's code: in the worktree as seeded, before the first build of the edit (01:49 and 01:50 UTC), or through `explorations/coordinator/tools/old-fortress.sh` on the base build `/home/user/fortress-base39` after it.

1. `compiler_tests/OverloadedMethodTupleParameterCompiled` (promoted from `XXXOverloadedMethodTupleParameterCompiled`, with `OverloadedMethodTupleParameterCompiledLink.test`), at 01:49:49 UTC:

       echo "Expected failure: OverloadedMethodTupleParameterCompiledLink.test is green (the link passes); OverloadedMethodTupleParameterCompiled.test is red: its run exits non-zero with java.lang.VerifyError, 'Bad local variable type' in the dispatch method Pairs.get(Any), and prints no PASS"
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1054 ProjectFortress/compiler_tests OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test

       Caused by: java.lang.VerifyError: Bad local variable type
           OverloadedMethodTupleParameterCompiled$Pairs.get(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32; @19: aload_2
       Failed to satisfy run_out_contains; expected
       Tests run: 3,  Failures: 1,  Errors: 0

   The test then gained calls at `Any`, which reach the arm at run time, and the `TwoPairs` case of the elements form; each version was run red on the old code (`old-fortress.sh … junit …/OverloadedMethodTupleParameterCompiledLink.test …/OverloadedMethodTupleParameterCompiled.test`, at 02:02 UTC, 'VerifyError: Bad local variable type … Pairs.get … @19: aload_2', and at 02:51 UTC, '… @35: aload_2', each 'Tests run: 3,  Failures: 1'), and the `TwoPairs` case red at 02:44 UTC on the code built after `4cc7174f0e` with the descriptor's test and before the elements form's fix:

       echo "Expected failure: on this tree's code (the arm for one value, before the elements arm's tests are moved to the dispatch method's argument locals), OverloadedMethodTupleParameterCompiled.test is red: the run prints 'FAIL: 0 =/= 56', ..."
       ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh twopairs ProjectFortress/compiler_tests OverloadedMethodTupleParameterCompiledLink.test OverloadedMethodTupleParameterCompiled.test

       FAIL:  0 =/= 56; a pair of numbers at (Any, Any) runs the overload at (ZZ32, ZZ32)
       Failed to satisfy run_out_contains; expected
       Tests run: 3,  Failures: 1,  Errors: 0

2. `one_library_tests/OneLibraryRunMatrixSizes` and `one_library_tests/OneLibraryRunRankThreeArray`, at 01:50:07 UTC:

       echo "Expected failure: OneLibraryRunMatrixSizes.test and OneLibraryRunRankThreeArray.test each compile, and each is red at its run: it exits non-zero with java.lang.VerifyError 'Bad local variable type' in Array2's (Array3's) dispatch method \=_\{_\}(Any) as the matrix's (rank-3 array's) class loads, and prints no PASS"
       FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1054one ProjectFortress/one_library_tests OneLibraryRunMatrixSizes.test OneLibraryRunRankThreeArray.test

       Caused by: java.lang.VerifyError: Bad local variable type
           fortress/FortressLibrary$\=Array2?…FRR64,0,3,0,4?$DefaultTraitMethods.\=_\{_\}(Lfortress/AnyType$Any;)Lfortress/AnyType$Any; @37: aload_2
           fortress/FortressLibrary$\=Array3?…FRR64,0,2,0,3,0,4?$DefaultTraitMethods.\=_\{_\}(Lfortress/AnyType$Any;)Lfortress/AnyType$Any; @32: aload_2
       Tests run: 4,  Failures: 2,  Errors: 0

3. `one_library_tests/OneLibraryRunCovariantAppend`, on the old code (the tree then held R-1054's fix), at 02:05 UTC:

       echo "Expected failure: on the old code, OneLibraryRunCovariantAppend.test compiles and is red at its run: it exits non-zero with java.lang.ClassCastException, the dispatch method of APPCOV casting the generic arm's Append to CovariantCollection⟦T⟧, and prints no PASS"
       FORTRESS_LIBRARY=one explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches-one junit <tree>/ProjectFortress/one_library_tests/OneLibraryRunCovariantAppend.test

       Caused by: java.lang.ClassCastException: class CovariantCollection$\=Append?…FZZ32,…FZZ32,…FZZ32? cannot be cast to class CovariantCollection$CovariantCollection?T?
       Tests run: 2,  Failures: 1,  Errors: 0

   (`tmp/old-caches-one` is a copy of the base build's `default_repository/caches-one`, made before the first run.)

4. The siblings that R-1278's fix turned, on the old code, at 02:16 UTC:

       echo "Expected failure: on the old code, the two Link tests are green; GenericBesidePlainStatic.test is red, its run dying with ClassCastException to Marker⟦X⟧ at the third assert (R-496); DispatchMethodArmRungG.test is red, its run dying with ClassCastException to Marker⟦Y⟧ (R-495); XXXGenericInstanceReturnOnly.test, rekeyed to run_out_contains=REACHED, is red, the main class failing verification ('Bad return type') before run() prints REACHED"
       explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39 <tree>/tmp/old-caches junit …/GenericBesidePlainStaticLink.test …/GenericBesidePlainStatic.test …/DispatchMethodArmRungGLink.test …/DispatchMethodArmRungG.test …/GenericInstanceReturnOnlyLink.test …/XXXGenericInstanceReturnOnly.test

       Caused by: java.lang.ClassCastException: class GenericBesidePlainStatic$\=Marker?GenericBesidePlainStatic\%Red? cannot be cast to class GenericBesidePlainStatic$Marker?X?
       Caused by: java.lang.ClassCastException: class DispatchMethodArmRungG$\=SubM?DispatchMethodArmRungG\%Blue? cannot be cast to class DispatchMethodArmRungG$Marker?Y?
       Exception in thread "main" java.lang.VerifyError: Bad return type
       Tests run: 8,  Failures: 3,  Errors: 0

5. The passing runs, on the final code `44676da5ae`, after its build, which ended at 02:50 UTC, the last change of code:

       tmp/rung-compiled-pair-dispatch/after-final.sh   (three junit.sh calls: compiler_tests, other_compiler_tests/toops.test, one_library_tests with FORTRESS_LIBRARY=one)

       . run ProjectFortress/compiler_tests/OverloadedMethodTupleParameterCompiled (623ms) PASS
       . run ProjectFortress/compiler_tests/GenericBesidePlainStatic (723ms) PASS
       . run ProjectFortress/compiler_tests/DispatchMethodArmRungG (1115ms) PASS
       OK (11 tests)
       . run ProjectFortress/other_compiler_tests/toops (647ms) ss
       OK (2 tests)
       . run ProjectFortress/one_library_tests/OneLibraryRunMatrixSizes (1346ms) PASS
       . run ProjectFortress/one_library_tests/OneLibraryRunRankThreeArray (1473ms) PASS
       . run ProjectFortress/one_library_tests/OneLibraryRunCovariantAppend (1609ms) PASS
       OK (8 tests)

   Each program was also run under walk once, each printing `PASS` (`OneLibraryRunCovariantAppend` at `Singleton[\ZZ32\]`: its first form, at `CVSingleton`'s `Any`, failed under walk at `cast[\CovariantCollection[\Any\]\]`, since walk instantiates `Singleton` at the value's run-time type, `ZZ32`).

The new expected failure `one_library_tests/XXXOneLibraryRangeTwoDimensionSubscript` (with `OneLibraryRangeTwoDimensionSubscriptLink.test`) was shown green as it is and red on a deliberate fix, through the harness, at 02:20 and 02:21 UTC:

       echo "Expected failure: OneLibraryRangeTwoDimensionSubscriptLink.test is green; XXXOneLibraryRangeTwoDimensionSubscript.test is green as an expected failure: the run prints REACHED, then dies, AbstractMethodError on CompactFullRange2D at Indexed's boxed subscript"
       Caused by: java.lang.AbstractMethodError: Receiver class RangeInternals$CompactFullRange2D does not define or inherit an implementation of the resolved method 'abstract \=Tuple?…FZZ32,…FZZ32? \=_\{_\}(…)'
       Saw expected failure (Exit code != 0)
       OK (2 tests)
       (the subscript replaced by (3, 5) for one run, then restored)
       Did not see expected failure
       Tests run: 2,  Failures: 1,  Errors: 0

## Whole tracks, on the final code

Each once, on the final code `44676da5ae`, after its build; nothing ran beside them but this rung's ladder and compiled-suite runs and the other agents of the batch.

    ant testQuick        (02:52 UTC)
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 161.4 sec      (library)
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 274.801 sec   (othercompiler)
        [junit] Tests run: 1997, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 891.387 sec  (compiler)
    BUILD SUCCESSFUL
    Total time: 15 minutes 2 seconds

    ant testOneLibrary   (03:07 UTC)
        [junit] Tests run: 93, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 357.76 sec
    BUILD SUCCESSFUL
    Total time: 6 minutes 5 seconds

An earlier `ant testQuick`, on the code of `d227cd852b` (run at `4cc7174f0e`), was red in one test, the team's `other_compiler_tests/toops`, 'Tests run: 263, Failures: 1' in the othercompiler track, 'ClassCastException: class toops$S cannot be cast to class AnyTuple⟦2⟧ … at toops.f': the first fix gave a tuple arm the one-value form in a dispatch method that takes the elements. `44676da5ae` repaired it (Decision 2); `toops` passes in the run above. Its other tracks were green then: 1997 and 86 tests, no failure.

## The ladder

`explorations/compile-ladder/plan-38/probes/ladder.sh . <the 32 programs>` in this worktree, after the skill's setup lines, with the one library's fourteen jars in `default_repository/caches-one`, on the final code `44676da5ae` (from 02:52 UTC, `real 14m11s`, beside `ant testQuick`), its verifier on, and off where a class fails to load. The same run on the code of `d227cd852b` (`real 9m44s`) gave the same 32 verdicts and the same first exceptions. The programs are the 32 whose first wall was R-1054 (`plan-39/probes/ladder.md`, section 3, wall 1). Before: the ladder note's column "now" (its section 2).

| rung | program | before: the ladder note, at `690f0eaa69` | after: `ladder.sh`, at `44676da5ae` |
|---|---|---|---|
| 7 | `L07Mat2` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 13 | `L13Sizes` | load, R-1054; off, runs | runs |
| 15 | `L15MatVec` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 16 | `L16MatMul` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 17 | `L17MatT` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 30 | `V13Transpose` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 31 | `V14Transpose3` | load, R-1054; off, runs | runs |
| 32 | `V15TransposeOp` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 33 | `V16TransposeOp3` | load, R-1054; off, runs | runs |
| 35 | `V18Row` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 36 | `V19Row3` | load, R-1054; off, runs | runs |
| 37 | `V20Heads` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 38 | `V21Unheads` | load, R-1054; off, R-1173 | load, R-1173: `n#1$RTTIc`; off, the same |
| 39 | `V22Plane` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 41 | `V24PlusPlanes` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 46 | `V29Gather` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 48 | `V31Pick` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 53 | `W04Forward` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 21b | `V04bMatSized` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 29b | `V12bDiagSized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 32b | `V15bTransposeOpApi` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 33b | `V16bTransposeOp3Api` | load, R-1054; off, R-537's kind | runs |
| 37b | `V20bHeadsSized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 38b | `V21bUnheadsSized` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 40b | `V23bBatchedSized` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 42b | `V25bRowsSized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 43b | `V26bRows2Sized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 44b | `V27bRows3Sized` | load, R-1054; off, R-1170 | run, R-1170: `map` or `ivmap`, AbstractMethodError |
| 45b | `V28bRows3x2Sized` | load, R-1054; off, R-1170 | run, R-1170: `map` or `ivmap`, AbstractMethodError |
| 46b | `V29bGatherSized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |
| 47b | `V30bOnehotSized` | load, R-1054; off, R-1171 | run, R-1171: `\=_\{_\}(FZZ32, FZZ32)`, NoSuchMethodError |
| 48b | `V31bPickSized` | load, R-1054; off, R-1234 | run, R-1234: `offset` of a pair, AbstractMethodError |

5 of the 32 run and print what walk prints: `L13Sizes`, `V14Transpose3`, `V16TransposeOp3` and `V19Row3`, which the record expected, and `V16bTransposeOp3Api`, whose wall behind R-1054 was R-537's kind under `fortress compile` and which `ladder.sh` now links (F-449). The others stop at the wall that the ladder note found behind R-1054 with the verifier off: R-1234 for 19 (rung G's, in its own tree), R-1171 for 5 (run 2's S), R-1170 for 2 (G's) and R-1173 for 1 (S's). The script's `EXIT=1` is the status of its last test, `V31bPickSized`'s run, as in the ladder note.

The first lines, from the script's output (package `com|sun|fortress|compiler|runtimeValues|` elided):

    L13Sizes walk=0 compile=0 run=0 same=yes stage=passes
    L07Mat2 walk=0 compile=0 run=1 same=no stage=run
        Caused by: java.lang.AbstractMethodError: Receiver class fortress.FortressLibrary$\=__DefaultMatrix?FRR64,3,4? does not define or inherit an implementation of the resolved method 'abstract \=Tuple?FZZ32,FZZ32? offset(...
    W04Forward walk=0 compile=0 run=1 same=no stage=run
        Caused by: java.lang.NoSuchMethodError: '...FRR64 fortress.FortressLibrary$\=Matrix?FRR64,5,4?.\=_\{_\}(...FZZ32, ...FZZ32)'

## The interpreter's suite on the compiled path

The gate's list (`explorations/compile-ladder/gate/suite-compiled.tsv`) holds none of R-1054's or R-1278's programs. The candidates that the change can make pass, chosen from `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` (programs that stopped at link or run whose subject is a matrix, a rank-3 array, a range of pairs, a covariant collection or a generic arm beside another declaration, and the programs of `tests/` that name `Array2`, `Array3`, `Matrix` or a pair parameter), 40 programs each under both libraries, are in `tmp/rung-compiled-pair-dispatch/suite-candidates.tsv`, run on the final code after `ant testQuick`:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-pair-dispatch/suite-candidates.tsv - tmp/rung-compiled-pair-dispatch/suite tmp/rung-compiled-pair-dispatch/suite-out

One passes by its own verdict, and it is added to the gate's list under `one` in this rung's last commit:

    tests/ReplicaTest.fss	one	listed	PASS

On the old code it printed its four `OK` lines and died, 'Caused by: java.lang.VerifyError: Bad local variable type … FortressLibrary$\=Array2?…FZZ32,0,5,0,5?$DefaultTraitMethods.\=_\{_\}(Lfortress/AnyType$Any;)Lfortress/AnyType$Any; @37: aload_2' (`old-fortress.sh … compile ReplicaTest.fss`, then `run ReplicaTest`, with `FORTRESS_LIBRARY=one`). The 79 others fail as before or at a wall behind: for example `tests/simpleBig.fss` under `one` now ends 'run exit 1: FortressException: class fortress.FortressLibrary$CastError with string Cast error', past R-1278's 'ClassCastException' (NEW-P-2); `tests/Array2SliceAtNonzeroBase.fss` and `tests/Array3SliceAtNonzeroBase.fss` under `one`, 'run exit 1: java.lang.NoClassDefFoundError', past their matrices' load. The runner's `EXIT=1` is its exit for a listed program that fails, every candidate being listed in its own list.

## The stages

None, as the record asks: the edit is the code generator's (`OverloadSet.java`), which neither the count stage nor the distance stage runs. STAGE_BLIND, the files edited, from `git diff --name-only d503b733f2`: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`; tests: `ProjectFortress/compiler_tests/{OverloadedMethodTupleParameterCompiled.fss,.test,Link.test, GenericBesidePlainStatic.fss,.test,Link.test, DispatchMethodArmRungG.fss,.test,Link.test, XXXGenericInstanceReturnOnly.test}` (and the three `XXX` names removed), `ProjectFortress/one_library_tests/{OneLibraryRunMatrixSizes, OneLibraryRunRankThreeArray, OneLibraryRunCovariantAppend}.{fss,test}`, `XXXOneLibraryRangeTwoDimensionSubscript.{fss,test}`, `OneLibraryRangeTwoDimensionSubscriptLink.test`, `XXXOneLibraryListComprehension.{fss,test}`, `OneLibraryListComprehensionLink.test`; and `explorations/compile-ladder/gate/suite-compiled.tsv` (one line). Beyond the files the record names: the three sibling tests of `compiler_tests/` (R-495, R-496, R-699), which R-1278's fix turned. The skeptic's files, in the same folder: `compiler_tests/{XXXDispatchGenericTupleArm.fss,.test, DispatchGenericTupleArmLink.test, XXXInheritedGenericBesidePlainMethod.fss,.test, InheritedGenericBesidePlainMethodLink.test}` (NEW-P-3, NEW-P-4).

## Where the fix belongs, and the precedent

`explorations/coordinator/map/modules-and-phases.md`, B.7 (overloading) and the code generator: a compiled dispatch method is written only by `OverloadSet` (`generateAnOverloadDefinitionInner`, then `generateBody`, then `generateCall`), for top-level functions, objects and traits alike, so the arm's repair there reaches every site. The ways the code offers to unpack a tuple: the typed getters `e1…en` of the tuple's interface after a cast (`CodeGen.tupleElementsBridge`, `CodeGen.java:1026-1050`, and six other sites of `TUPLE_TYPED_ELT_PFX` in `CodeGen.java`, as at `:8306` and `:8475`), or the untyped getters `o1…on` of `AnyTuple⟦n⟧`, which only the class loader uses (`InstantiatingClassloader.java:2304`, `:2334`). The rung takes the first. The cast to the range has one precedent in this file, `castArmResultToRange` (`OverloadSet.java:2096-2100`), called at two sites (`:1923` and `:2067`, the latter in `generateLeafCall`, which nothing calls); the rung widens its condition, not its sites.

## Programs run old against new

- `ProbeRange2D` (`(1,2)#(3,4)` subscripted by `(2,3)`), with `FORTRESS_LIBRARY=one`, linked and run on the old code and on the code of `d227cd852b`: both die, 'AbstractMethodError: Receiver class RangeInternals$CompactFullRange2D does not define or inherit … \=_\{_\}(\=Tuple⟦FZZ32,FZZ32⟧)' of `Indexed`; walk prints `r[(2,3)] = 3 5, |r| = 12`. So the one library's `RangeInternals` form, run once as the record asks, stops before the dispatch that this rung repaired; its class's bytecode is shown above. Recorded as NEW-P-1.
- `MethSwapped` (R-495's swapped-parameter probe, `git show ab067d9b6^:explorations/compile-ladder/rung-generic-runtime/probes/MethSwapped.fss`), against the prelude: old code 'ClassCastException: class MethSwapped$\=SubM⟦Red,Blue⟧ cannot be cast to class MethSwapped$\=Marker⟦Blue,Red⟧'; new code `K.pair(t1) … -> SubM[Red,Blue]`, as walk prints. Added to `DispatchMethodArmRungG`.
- `ProbeMethodPairElements` (an object's `get` and a function `f` at `(Any, Any)` and `(ZZ32, ZZ32)`), against the prelude, on the code with the descriptor's test before the elements form's fix, and on the final code: 'method 0 0 / function 12 0', then 'method 12 0 / function 12 0'; walk prints `method 12 0`, `function 12 0`. Added to `OverloadedMethodTupleParameterCompiled` as `TwoPairs`.

- `ProbeListCompr` (`<|[\ZZ32\] x + y | x <- 1#3, y <- 1#x |>`, printed), with `FORTRESS_LIBRARY=one`, linked and run: old code 'java.lang.ClassCastException' (R-1278's cast); final code 'FortressException: class fortress.FortressLibrary$CastError with string Cast error' at `CovariantCollection`'s `upward`; walk prints `<|2, 3, 4, 4, 5, 6|>`. Recorded as NEW-P-2, its test `XXXOneLibraryListComprehension`.
- `tests/ReplicaTest.fss`, with `FORTRESS_LIBRARY=one`: old code prints four `OK` lines and dies, 'VerifyError: Bad local variable type' at `Array2`'s dispatch, `@37: aload_2`; final code passes by its own verdict (the compiled-suite run).

## Sentences of the specification made false

- `Specification/basic/overloading.tex:347-349`, in the `revival-dispatch` callout: "The compiled path's departure is gated as an expected failure (row~538 of the revival's gap ledger), and the compiled path does not yet run the second example below (row~496)." The second example, `grab[\X\](t: Tag[\X\])` beside `grab(a: Any)`, runs compiled now (`compiler_tests/GenericBesidePlainStatic`); the sentence's first half stays true. After: "The compiled path's departure is gated as an expected failure (row~538 of the revival's gap ledger)."
- `Specification/appendices/changes.tex:3454-3455`, the entry's Effect: "The compiled path does not yet run a generic declaration that a call reaches only by dispatch beside a plain one (row~496)." False now; after: the sentence goes.
- `grep -rn '~1054\b\|~1278\b' Specification --include=*.tex` prints nothing, so no sentence names the rung's own rows; `grep -rn '~495\b\|~699\b' Specification --include=*.tex` prints nothing; `~496` prints `changes.tex:3455` and `overloading.tex:349`, the two sentences above, which the change makes false; `~538` prints `changes.tex:3452` and `overloading.tex:347`, both still true (R-538's expected failure stays).

No Appendix I entry or note on walk or the compiled path names R-1054's or R-1278's behaviour otherwise.

The skill's passage that the record lists for P (`references/compiler.md`, "Traps of the compiled path": "an object's method overloaded at a pair and at another type fails the JVM's verification (ledger R-1054). Give the two methods two names;") is false now.

## Points to report

- Each row's fix as made, by file and member: R-1054, `OverloadSet.generateCall` (`OverloadSet.java:1451-1500`, `:1550`, `:1904-1907`) and the new `pushTupleElements` (`:1931-1947`); R-1278, `OverloadSet.armResultIsCastToRange` (`:2102-2111`) and the new `namesStaticParameter` (`:2113-2128`).
- Each test failing on the base and passing after: above. Each expected failure promoted: `XXXOverloadedMethodTupleParameterCompiled` to `OverloadedMethodTupleParameterCompiled`; `XXXGenericBesidePlainStatic` to `GenericBesidePlainStatic`; `XXXDispatchMethodArmRungG` to `DispatchMethodArmRungG`.
- Each row not small: none of the two. R-1054's fix took a second commit (`44676da5ae`) for the elements form, measured by `toops` turning red in the first `ant testQuick` (below); it is in the same member.
- Each ladder program of the rows, before and after: section "The ladder".
- Each line of a test whose asserted value changed, before and after:
  - `compiler_tests/XXXGenericInstanceReturnOnly.test`: `run_out_does_not_contain=REACHED` became `run_out_contains=REACHED`.
  - `compiler_tests/OverloadedMethodTupleParameterCompiled.test` (was `XXX…`): `run_out_contains=REACHED` and `run_err_contains=java.lang.VerifyError` became `link`, `run`, `run_out_contains=PASS`; its program lost `println("REACHED")` and gained the cases at `Any` and `TwoPairs`; its values 12 and 99 are kept. (After the skeptic's correction `1c35da5da7`: `Pairs` keeps its two members as in the `XXX` test, with the values 12 and 99, and the cases at `Any` are on a third object, `PairsAtAny`, which adds `get(x: Any)`.)
  - `compiler_tests/GenericBesidePlainStatic.test` (was `XXX…`): `run_out_contains=REACHED` became `link`, `run`, `run_out_contains=PASS`; its program lost `println("REACHED")` and its comment's "; ledger R-496"; every assertion kept.
  - `compiler_tests/DispatchMethodArmRungG.test` (was `XXX…`): `run_out_contains=REACHED` became `link`, `run`, `run_out_contains=PASS`; its program lost `println("REACHED")`, its comment "See explorations/compile-ladder/rung-generic-runtime/REPORT.md." became a line on what it checks, and it gained the swapped-parameter case; every assertion kept.
- Each sentence of the specification made false: the section above.
- Each open row that cites a file edited, beyond the section's (`python3 explorations/coordinator/tools/ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`), and why it stays: R-509, deliberate (walk's instance at a wider static type), no defect of this file; R-854 and R-851, `CONTESTED`; R-448, an overloaded function as a value, the class loader's naming, another site not traced; R-499, a design limit of the checker; R-538, the instance rule (the dispatcher is not given the call's static return type), PLAN's phase 5, rewritten here; R-699, the same rule's arm at an unfixed parameter, rewritten here; R-724, a functional method with static parameters in an object's set, a code-generator stop not small; R-1086 and R-1228, the varargs expansion's arity in `CodeGen`'s partition, with R-1308. Closed by this rung: R-1278, R-495, R-496 (and R-1054, which cites `CodeGen.java`).
- The files edited, for STAGE_BLIND: section "The stages".
- Reserved: a program of the compiled tracks that changes its verdict, besides the rung's tests: `compiler_tests/GenericBesidePlainStatic` and `compiler_tests/DispatchMethodArmRungG` now run (their `XXX` forms turned red under the fix and were promoted), and `compiler_tests/XXXGenericInstanceReturnOnly` now reaches `run()` (rekeyed); `other_compiler_tests/toops` failed on the code of `d227cd852b` and passes on the final code.; `tests/ReplicaTest.fss` under the one library now passes compiled (section "The interpreter's suite on the compiled path"), added to the gate's list; `tests/simpleBig.fss` under the one library stops later, at NEW-P-2.

## Decisions

1. The arm, not the partition (the record; fork P1). Ways not taken: a dispatch method of the elements for a tuple member, by `partitionByMethodArgCount` (`CodeGen.java:1797`, rung G's file), which would split the set the overloading rules make one; a member's method at the boxed tuple, which F-378's convention and every caller would have to change.
2. The one-value form decided by the dispatch method's own descriptor, not by the set's parameter count. Way not taken: every tuple arm of a one-parameter set in the one-value form, the first commit's, which `ant testQuick` showed wrong: `other_compiler_tests/toops` died, 'toops$S cannot be cast to class AnyTuple⟦2⟧' (`ProjectFortress/TEST-RESULTS/fast-othercompiler`, the code of `d227cd852b`, run at `4cc7174f0e`), since a set whose principal member takes a tuple takes the elements. Evidence that the descriptor is the right test: `getSignature` is the descriptor that `generateAnOverloadDefinitionInner` writes (`OverloadSet.java:2232`, `:2636`).
3. The one-value arm's type test is the whole tuple's type structure, as a tuple-typed parameter of a member of several parameters is tested (`makeTypeStructure`'s `TupleType` case, `OverloadSet.java:1235-1239`). Way not taken: unpacking before the tests and testing each element, which would cast a value not yet known to be a tuple.
4. The unpacking by a cast to the tuple and its typed getters, as `CodeGen.tupleElementsBridge` does. Way not taken: `AnyTuple⟦n⟧`'s untyped getters with a cast of each element, which avoids the `castTo`'s allocation but uses the class loader's private signature (`InstantiatingClassloader.java:1746`, package-private).
5. The elements form's tests at the dispatch method's argument locals, by a flag on the arm (`element_arms`), keeping the offset 0 where a generic method's arm is converted to a function with `self` first (`getFunctionToCall`, `OverloadSet.java:2849-2858`), which the comment at `:1546-1549` gives as the offset's reason.
6. R-1278's cast to the range by widening `armResultIsCastToRange`, as the record words it. Ways not taken: no cast at all, which the verifier accepts only for an interface range; a cast to `getRange()` where there is no principal member, a case no measured program reaches; "own" read as `staticParametersOf` (with a functional method's trait parameters), which would cast where the trait's template already names the class.
7. The sibling rows' tests promoted and rekeyed, not the fix narrowed to keep them failing (P-180; fork X2: a sibling's row closes when its test passes after the fix). R-495's swapped pair, which its claim names, added to its promoted test.
8. `OverloadedMethodTupleParameterCompiled` extended with calls at `Any`, so that its run reaches the arm, which a call at the pair's static type does not (it calls `get(FZZ32, FZZ32)` directly: `javap` of the test's class), and with `TwoPairs` for the elements form.
9. NEW-P-1 recorded as home 2, an `XXX` pair and a row, though G's forwarding may repair it on the merged tree (tests-writing.md: "Write it in the change that measured the defect, even if a later change will repair it"). Ways not taken: a note on R-1234 (its notes hold 697 of 700 characters) or on R-1280 (another method, `every`).
10. The covariant test at `Singleton[\ZZ32\]`, called through `CVReduction`'s `join` as `simpleBig` reaches `APPCOV`: at `CVSingleton`'s `Any` walk and the compiled path instantiate `Singleton` differently (walk at the run-time `ZZ32`), so the test's cast held on one path only.
11. NEW-P-2 recorded as home 2 with its row, as a defect behind the fixed row that the rung measured; its cause read as the library's (P-48 fixes `CVSingleton`'s `Singleton(a)` at `a`'s static type, `Any`, and walk's run-time instance departs from it until walk takes the checker's types, P-12), not the code generator's. Way not taken: a row alone, which tests-writing.md keeps for a defect that no rule settles.

## Defects and their homes

- R-1054 (both forms): home 1, `compiler_tests/OverloadedMethodTupleParameterCompiled`, `one_library_tests/OneLibraryRunMatrixSizes`, `one_library_tests/OneLibraryRunRankThreeArray`.
- R-1278: home 1, `one_library_tests/OneLibraryRunCovariantAppend`.
- R-496: home 1, `compiler_tests/GenericBesidePlainStatic`.
- R-495: home 1, `compiler_tests/DispatchMethodArmRungG`.
- R-699, its death moved to 'NoClassDefFoundError: P$RTTIc': home 2, `compiler_tests/XXXGenericInstanceReturnOnly`, rekeyed; its row rewritten (record.md).
- R-538, its death gone and its wrong instance kept: home 2, `compiler_tests/XXXGenericInstanceUnfixed`, unchanged; its row rewritten (record.md).
- NEW-P-1, a 2-D range's pair subscript: home 2, `one_library_tests/XXXOneLibraryRangeTwoDimensionSubscript`; its row new (record.md).
- NEW-P-2, a list comprehension's unwrapping at `CVSingleton`'s `Any`, the wall behind R-1278 for `simpleBig`: home 2, `one_library_tests/XXXOneLibraryListComprehension` with `OneLibraryListComprehensionLink.test`, green on the final code ('FortressException: class fortress.FortressLibrary$CastError with string Cast error', 'Saw expected failure', 'OK (2 tests)', `FORTRESS_LIBRARY=one ONE_JVM=1 …/junit.sh xxxcompr ProjectFortress/one_library_tests OneLibraryListComprehensionLink.test XXXOneLibraryListComprehension.test`); its row new (record.md). Its repair is the library's `CovariantCollection.fss`, no file of this run.
- The elements form's tests at `this`, met in this rung: home 1, `OverloadedMethodTupleParameterCompiled`'s `TwoPairs`.
- NEW-P-3, a generic member's tuple arm dying at its call, 'ClassCastException' to the one-parameter arrow, in either form of the dispatch method (measured by the skeptic): home 2, `compiler_tests/XXXDispatchGenericTupleArm` with `DispatchGenericTupleArmLink.test`; its row new (record.md).
- NEW-P-4, an inherited generic arm beside an object's plain method dying in the class loader, a case of R-495's notes that R-495's close would leave without a row (measured by the skeptic): home 2, `compiler_tests/XXXInheritedGenericBesidePlainMethod` with `InheritedGenericBesidePlainMethodLink.test`; its row new (record.md).

## For FACTS, commands, rules for the skills

FACTS: record.md, "For FACTS". Commands worked out: `javap` cannot open a class file whose name holds `⟦⟧` in this container's locale; copy it to a plain name first (`cp 'fortress/FortressLibrary$Array2⟦⟧$DefaultTraitMethods.class' A2D.class; javap -p -c A2D.class`). An old-code run of a one-library test: copy the base build's `default_repository/caches-one` to a private folder first, then `FORTRESS_LIBRARY=one old-fortress.sh <base-build> <that folder> junit …`, since `old-fortress.sh` fills a new folder from `default_repository/caches` only. Rules for the skills: a dispatch method's arm for a tuple member takes the form of the dispatch method's descriptor, which a tuple principal member makes the elements; a test of a compiled dispatch must call at a static type that the checker cannot resolve to one member, as `Any`, or the call bypasses the dispatch method.
