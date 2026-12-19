# Climb batch 42b, rung M1: the compiler track's plain tests that pass on the one library as written, moved onto it

- problem: under `FORTRESS_LIBRARY=one`, 2,225 of the prelude tracks' 2,463 JUnit tests pass as written outside R-1299's cascade, and the move onto the one library is mechanical (F-522; `explorations/coordinator/FACTS.md:261`)
- spec: none (`grep -rn 'one_library_tests' Specification` prints nothing; `Specification/appendices/changes.tex` names eleven files of `compiler_tests/` by path, none of them moved: `changes.tex:4386`, `:4534`, `:5283-5284`, `:5355`, `:5440`, `:5753`, `:5764`, `:7009`, `:7441-7442`)
- precedent: the move's rule, `explorations/coordinator/CLIMB-BATCH-42.md:872-886`; the onelibrary track's suite, `ProjectFortress/src/com/sun/fortress/tests/unit_tests/OneLibraryJUTest.java:44`, its first file `ProjectFortress/one_library_tests/OneLibraryComponents.test`
- deviation: clause 5 read over the texts that describe the tree now beyond the clause's list (the batch's record and running script, a tool's answer key, a map, the team's script `bin/BytecodeOptimizeCompilerTests:17`), eight tests kept out (decision 2); the seven `STATIC_TESTS_DIR` lines rewritten, not dropped (decision 6)
- historical: 110 of the 383 moved files are the team's (`git ls-tree a874948ac -- ProjectFortress/compiler_tests`), seven of them with their `STATIC_TESTS_DIR` line rewritten: `AsString.test`, `DiamondOverriding.test`, `MultipleOverriding.test`, `Overriding.test`, `RedundantOverriding.test`, `api.test`, `parse.test` (`ProjectFortress/one_library_tests/api.test:11`)

## What changed, and why

P-37 makes the interpreter's library the one that the compiler checks, its prelude deleted and its tests kept; the tests' move rides the batches as filler. This rung moves the plain test files of `ProjectFortress/compiler_tests/` that pass under the one library as written into `ProjectFortress/one_library_tests/`, which the onelibrary track runs with `FORTRESS_LIBRARY=one` (`build.xml:1190`), by the move's rule.

- **The list:** a script (below, "The script") applies the rule's nine clauses to the 1,225 test files of `compiler_tests/` at the base, `2350a5d511`: 169 test files move, with 214 programs and helpers, 383 files in all.
- **Before the move:** the listed tests ran under the one library in one JVM at their old place, `OneLibraryComponents.test` first: 'OK (522 tests)'. No test failed; none was dropped.
- **The move,** one commit, `4c6b28a338`: `git mv` of the 383 files under their own names; the seven moved test files that hold a `STATIC_TESTS_DIR` line name `one_library_tests` there; no other line of a test file and no line of a program changes (`git show --stat 4c6b28a338`: '383 files changed, 7 insertions(+), 7 deletions(-)', 376 renames at 100 %).
- **No moved test reads the prelude:** the grep prints nothing.

The JUnit count moves with the files: the 169 test files make 463 JUnit cases (a count by `FileTests.standardCompilerTests`' rule, one case a program for each command present and one for `run`, `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:1202-1227`; the same count over the 178 files of the run before gives 508, and with `OneLibraryComponents.test`'s fourteen compiles the run's 522). On the last landed gate's rows (`explorations/compile-ladder/climb-batch-42/gate/summary.txt:2`, `:73`), the compiler track's 2,146 become 1,683 and the onelibrary track's 250 become 713, before the other rungs of the run add theirs; the four compiled tracks' sum is unchanged. `compiler_tests/` keeps 1,056 test files; `one_library_tests/` holds 324.

## The goal, and what shows it met

The goal: the 169 test files run against the one library, in `one_library_tests/`, each as written. A move fixes nothing, so no Fortress program observes a change and no test comes first (the curator's words of 01:42 UTC on 2026-12-16, in P-102's history). What shows it met:

1. Each listed test passing under the one library at its old place, before the move (step 2).
2. The gate's onelibrary track, which runs each moved test at its new place, and its count of the four compiled tracks by their sum, which shows that nothing is lost (62978c980a). The rung runs no track and nothing after the move, as its section says.

## The checks, and why each

- **The run before the move (step 2).** It catches a listed test that no longer passes under the one library on this run's base, since probe X ran on `b8fccfd90d`, so that a test that fails would move. Nothing that runs tries the prelude's tests under the one library; the smallest thing is the listed test files once under the one library at their old place. Its command, from the tree's root, with the call's setup lines:

      cp -a default_repository/caches-one tmp/rung-tests-move-compiler/caches-one-before
      export FORTRESS_CACHES=$PWD/tmp/rung-tests-move-compiler/caches-one-before FORTRESS_LIBRARY=one ONE_JVM=1
      nohup nice -n 19 bash -c "( explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress one_library_tests/OneLibraryComponents.test compiler_tests/AbstractFunctionalMethodOfGenericTrait.test ... compiler_tests/parse.test ) > tmp/rung-tests-move-compiler/junit-before.txt 2>&1; ..." &

  Its lines:

      # junit.sh before 2026-12-19T07:51:55Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.30GHz; 2300.000 MHz; load at start 1.65 1.63 2.45; ...; FORTRESS_THREADS=4; tree 2350a5d511; tests from /home/user/fortress-tests-move-compiler/ProjectFortress
      . compile ProjectFortress/one_library_tests/../../Library/FortressLibrary  OK (time = 133042ms)
      . run ProjectFortress/compiler_tests/WhereBoundTraitMethodCompiled (1631ms) PASS
      Time: 598.84
      OK (522 tests)

  It ran 178 test files, the first list; the final 169 are all among them (decision 7). The private caches folder held only the one library's jars after it (`fortress.AnyType.jar`, `fortress.FortressBuiltin.jar`, `fortress.FortressLibrary.jar` and the tests' own, no prelude jar), so the run read the one library.
- **The grep for the prelude's names (step 4).** It catches a moved program that reads the prelude, R-1299's trigger, which would fail every later link of the onelibrary track's JVM; the gate would show it only as a cascade on the merged tree; the smallest thing is one grep of the moved programs. From `ProjectFortress/one_library_tests/`:

      grep -nE 'CompilerSystem|CompilerBuiltin|CompilerLibrary|CompilerAlgebra|JavaString|ZZ32Vector|StringVector' <the 214 moved programs and helpers>   # prints nothing, exit 1
      grep -nE '...the same...' <the 169 moved test files>                                                                     # prints nothing, exit 1

- **No run after the move and no whole track by the rung.** A moved test that fails in its new place, or a test lost, is caught by the gate's onelibrary track and its summed count; nothing is put in.
- **Beside them, read-only checks of the list,** each a script under `tmp/`, quoted here by its result: every import and export of a moved file resolves to a moved file (25) or to the source path (184), none to a file that stays; no file that a test names and that stays imports a moved file; the only file of the folder that names a moved stem and stays is `Compiled5.ax.A1.fss`, which no `.test` file names (decision 5); no moved file names an operator of clause 3 or holds `XXX` in its name; `python3 explorations/coordinator/tools/ledger.py landing-check 2350a5d511`: 'ledger.py landing-check: 2350a5d51..HEAD: no finding'. 27 ledger rows name a moved test by its bare name (rows 19, 322, 340, 351, 411, 447, 493, 508, 560, 561, 563, 604, 610, 627, 651, 680, 687, 690, 737, 739, 753, 771, 801, 818, 995, 1050, 1216), a name that `ledger.py` resolves wherever the test stands (`explorations/coordinator/tools/ledger.py:536`, `:623`).

## The list, clause by clause

The rule's count, applied in its order (a test file counted under the first clause that it fails), and each clause's count alone:

| clause | first failing | failing at all | failing only this |
|---|---|---|---|
| 1, passes as written by probe X's run | 130 | 130 | 7 |
| 2, no rung of the batch touches it | 24 | 31 | 3 |
| 3, no operator the batch changes | 3 | 8 | 0 |
| 4, not a concurrency program of the gate | 13 | 15 | 2 |
| 5, no citation breaks | 573 | 688 | 347 |
| 6, it moves whole | 9 | 9 | 9 |
| 7, no name collides | 0 | 1 | 0 |
| 8, no expected failure | 304 | 619 | 302 |
| 9, it reads no prelude | 0 | 53 | 0 |
| moves | 169 | | |

1,225 = 130 + 24 + 3 + 13 + 573 + 9 + 0 + 304 + 0 + 169. How each clause was read:

1. A program that `probe-x/classes-b8fccfd90d.tsv` classes, in the track `one-compiler`, with any class but (f) fails the clause; so does a test file whose files were added or changed since `b8fccfd90d` other than by run 1 (those are clause 2's), since probe X did not run them: `VarargsExpansionMeetThird.test` and four expected failures, all added between `b8fccfd90d` and run 1's start (decision 3). The four `.test` files whose `tests=` names a file outside the folder (`CompilerBuiltinAPI`, `CompilerBuiltinComponent`, `CompilerLibraryAPI`, `CompilerLibraryComponent`) fail it too.
2. Run 1's 47 paths (`git diff --name-status cc98657cc4 a2c2e06c74` over the three folders), and by program the batch's named files: R-348's four of this folder, the harvest's `IntSemanticsRungB`, S's `Compiled17ee` (which no `.test` file names), M2's three gaps here (`ExportVarRungX`, `XXXStridedRangeRungT`, `XXXVarargsContractUse`), U's `OverloadedFnValue`, Z2's guard `IntArithBeyondRun` and Q's `OverloadedFnValueGenericArrow` (both absent at the base).
3. A whole-word match of the eleven names, and the glyphs of the parser's table (`ProjectFortress/src/com/sun/fortress/parser/Literal.rats:258-286`: U+229E, U+229F, U+22A0, U+22A1, U+2214, U+2238, U+2A30, and SQCAP's U+2293; `BOXCROSS` and `DOTCROSS` have none), in the programs and their helpers, comments included, as the clause reads a grep. The three that fail it first are the record's: `IntLiteralWrapRepairR2`, `NN64WrappingNegationHelperCompiled` and its `Link` test; `NativeHelperFamilyUnsignedCompiled` fails clause 1 first.
4. `ATOMIC_COMPILER` (`explorations/coordinator/climb-batch-workflow.js:1660`), 14 programs, 15 test files.
5. A line names a file where it holds the file's name with its extension, with or without its folder, or its path `compiler_tests/X`; a path into another folder names that folder's file (decision 1). Over the clause's files (FACTS, POSITIONS, the ledger, PLAN, the review queue, the boot note, the held list, the rung table, the skills) and the live texts beyond them (decision 2).
6. A test file's files are its programs (each `tests=` name, else its own name) and, transitively, each component and api of the folder that they import or export, or that a compound api comprises (`Compiled5.ax.A.fsi:12`); a file moves only with every test file that uses it, to a fixpoint.
7. A file of the test whose name is a file of `one_library_tests/`, `other_compiler_tests/` or `library_tests/`: `Compiled2PreTest.fss` alone; no test imports it in a way that the list reaches, and its own tests fail earlier clauses. Beside the clause, no moved file shares its stem with a file of `Library/` or `ProjectFortress/LibraryBuiltin/`; six components of the folder (`Compiled1.b`, `Compiled2.a`, `Compiled3.f`, `Compiled3.g`, `Compiled3.q`, `Compiled5.a`) implement apis of `ProjectFortress/test_library/`, which stays on the source path from either folder.
8. `XXX` in the test file's name, in a program's name, or in a helper's.
9. A substring match of the seven names in the programs and their helpers.

The other readings, from the same script at the base: clause 5 over its own list only, 177 move (clause 5 first-failing 560, the planner's figure); clause 5 with a bare stem counted as a file's name, 96 move.

## The points to report

- **The list:** 169 test files, 383 files; each clause's count in the table above.
- **The listed tests before the move:** 'OK (522 tests)', the lines above; no test failed, none dropped. The reserved point "a listed test that fails at its old place under the one library, where probe X classed it passing" was not reached.
- **Each helper moved,** with the test file that uses it: `CallerOverloadArmCoveredApi.fsi` and `.fss` (`CallerOverloadArmCovered.test`); `CoercionsApi.fsi` and `.fss` (`Compiled9.CompiledCoercions.test`); `Compiled5.ax.A2.fsi`, `Compiled5.ax.A3.fsi`, `Compiled5.ax.A4.fsi` (`Compiled5.ax.A.test`, the compound api's constituents); `ExportAbstractGetterFieldApi.fsi` and `.fss` (`ExportAbstractGetterField.test`); `ExportAbstractMemberBodylessApi.fsi` and `.fss` (`ExportAbstractMemberBodyless.test`); `RecursiveApiTest3a.fsi`, `.fss`, `RecursiveApiTest3b.fsi`, `.fss` (`RecursiveApiTest3.test`). The other 199 programs are named by the moved test files' `tests=` lines.
- **Each test that stayed because a helper of its is shared with a test that stays** (the reserved point, reached, nine):
  - `Compiled5.ar.test`: `Compiled5.aq.fss`, with `XXX5aq.test`;
  - `CoverWiderApi.test` and `CoverWiderArm.test`: `CoverWiderApi.fsi` and `.fss`, with `CoverWiderCall.test`;
  - `CrossComponentCoveredTieSwapped.test`: `CrossDispTraits.fsi` and `.fss`, with `CrossComponentCoveredTie.test` and `CrossComponentDispatch.test`;
  - `CrossComponentDispatchArity.test`: `CrossDispTupC` and `CrossDispTupD`, with `CrossComponentDispatchTupleParamLink.test` and `XXXCrossComponentDispatchTupleParam.test`;
  - `CrossComponentDispatchAssumption.test`: `CrossDispA`, `CrossDispB` and `CrossDispTraits`, with `CrossComponentCoveredTie.test`, `CrossComponentCoveredTieSwapped.test` and `CrossComponentDispatch.test`;
  - `CrossComponentDispatchGeneric.test`: `CrossDispGenA` and `CrossDispGenB`, with `CrossComponentDispatchGenericReachLink.test` and `XXXCrossComponentDispatchGenericReach.test`;
  - `FunctionalMethodMeetInheritedFromApi.test`: `FunctionalMethodPairApi`, with `XXXFunctionalMethodMeetInheritedFromApi.test`;
  - `InferBoundMeetsExpectedTraitLink.test`: `InferBoundMeetsExpectedTrait.fss`, with `XXXInferBoundMeetsExpectedTrait.test`.
- **The drift check's places:** none. The diff moves test files and rewrites seven `STATIC_TESTS_DIR` keys; it adds or widens no value's representation, mangled name, dispatch arm, class loader rewrite or `builtinPrimitive` binding, so it names no site and no search follows.
- **The grep that shows no moved test reads the prelude:** above, both prints empty.
- **The files moved, for STAGE_BLIND:** every path is under `ProjectFortress/compiler_tests/` and `ProjectFortress/one_library_tests/` (`git diff --name-only 2350a5d511 HEAD`, apart from this folder's two files under `explorations/`), so neither stage can move and neither ran. From `ProjectFortress/compiler_tests/` to `ProjectFortress/one_library_tests/`, the test files: AbstractFunctionalMethodOfGenericTrait.test ArmInLinePedigreeCompiled.test ArrowClauseBindRungG.test AsIfNumberOrderCompiled.test AsIfPartialCallCompiled.test AsIfPartialDispatchCompiled.test AsString.test AtomicExprNumeralBody.test AtomicExprNumeralBodyLink.test AtomicNestedReadsKeptCompiled.test CallerOverloadArmCovered.test CharLiteralSupplementaryCompiled.test ChooseZZOutOfRangeCompiled.test CoerceTwoGroundBoundsClosedTrait.test CoercionTieCovered.test Compiled10.Chain.test Compiled10.test Compiled11.test Compiled12.inherit.test Compiled12.inherit2.test Compiled12.invariantInference.test Compiled12.mini.test Compiled13.test Compiled14.test Compiled15.test Compiled16.test Compiled17defgh.test Compiled5.Elif.test Compiled5.ax.A.test Compiled5.seq.test Compiled6.ac.test Compiled70.test Compiled9.AbstractDottedMethods.test Compiled9.CompiledCoercions.test ComprisesDottedMethodNarrowedReturn.test ComprisesMeetFunctionalMethod.test ComprisesWhereBoundExtenderChecker.test CondExtendInheritedMember.test CoverageReturnExpected.test CoverageReturnGoodReversed.test DiamondOverriding.test DispatchCrossingMeet.test DispatchSwappedArmRungG.test DispatchSwappedArmRungGLink.test DispatchSymmetricSorted.test EmptyDoEnd.test ExclusionScalarLeftPlain.test ExclusionSelfTypeBoundsScalarRight.test ExclusionSelfTypeScalarRight.test ExclusionVectorScalarBlock.test ExpectedTypeChoice.test ExpectedTypeChoiceLink.test ExpectedTypeChoiceWrittenRungT.test ExpectedTypeFnChoice.test ExpectedTypeFnChoiceLink.test ExportAbstractGetterField.test ExportAbstractMemberBodyless.test ExportAbstractMemberDefined.test ExportCoverGenericSameReturn.test ExportOprStaticArg.test ExportSettableFieldByAccessors.test ExportVarFieldMatchesField.test FieldBesideInheritedGetterObjectExpression.test ForLoops.test ForkedArgumentsStackOverflowCompiled.test FunctionExpressionTupleParametersApplied.test GenericBesidePlainZZ32.test GenericBesidePlainZZ32Link.test InferBetweenTie.test InferCallArgumentGeneric.test InferCallArgumentKeepsFit.test InferCallArgumentMultifix.test InferCallArgumentOverloaded.test InferCallerTwoGroundBoundsToClosedTrait.test InferCoercionShapes.test InferLoneBound.test InferLooseJuxtContext.test InferO2Meet.test InferO2Num.test InferO2Pos.test InferOpAnyZW.test InferResultOnlyAfterLocalDecl.test InferResultOnlyCoerced.test InferResultOnlyCoercedLink.test InferResultOnlyTypecaseBranch.test InferSigmaWhole.test InheritedAbstractOperatorTraitParamSameName.test InheritedFunctionalMethodStaticParamSameName.test InheritedMethodByNameStaticParamSameName.test LabelEvaluationIdentityCompiled.test LocalBindingForkedNumeralCompiled.test LocalFunctionCaptureCompiled.test LocalFunctionGenericContextCompiled.test LocalFunctionRecursiveCompiled.test LocalFunctionSiblingCall.test LocalFunctionValueCompiled.test MethodStaticArgsBoundNamesOtherSameName.test MultipleOverriding.test NatArgRungS.test NatArgRungSLink.test NatArithClass.test NatArithSize.test NatExportChecker.test NatMethodChecker.test NatRtCaseGen.test NatRtClosure.test NatRtDispLit.test NatRtDispSize.test NatRtDispTrait.test NatRtExtLit.test NatRtExtends1.test NatRtExtends2.test NatRtGetter.test NatRtMethSym.test NatRtOver.test NatRtUnbox.test NatRtVec.test NatWrittenChecker.test NatZeroArm.test NativeHelperFamilyNN64Compiled.test NumeralCoercionGenericTypeCompiled.test NumeralCoercionGenericTypeCompiledLink.test NumeralMinusOnceCompiled.test NumeralPrintRungR.test NumeralPrintRungRLink.test NumeralTryAfterDeclarationCompiled.test OmittedMethodReturnTypeFromApi.test OpenTypeWhereSelfBoundChecker.test OverloadBoundNamesForced.test OverloadGenericAgreeByPosition.test OverloadGenericBesidePlain.test OverloadTwoBoundsClosedTraitExclusion.test OverrideAbstractMethodWiden.test Overriding.test ParametricFields.test Print17.test RecursiveApiTest3.test RedundantOverriding.test ReturnRuleTwoGroundBoundsClosedTrait.test SelfTypeExtenderThroughOwn.test SelfTypeFromBound.test SelfTypeFromClosureRun.test SelfTypeReturnSelfAtTraitRun.test SimpleOverriding.test SingleInheritance.test SingleInheritanceNotUsed.test TraitMethodDiamondRedeclaredCompiled.test TryAtomicExprNumeralArms.test TryCompareCoerceRungE.test TryInArmRungG.test TryInArmRungGLink.test TypeBoundDisp.test TypeBoundDispLink.test TypecaseTypeParamArmCompiled.test TypecaseUnrelatedClauseMembers.test TypecaseUnrelatedClauseRuns.test VarFieldCapturedCompiled.test VarargsArgumentCounts.test VarargsExportMethod.test VarargsMethodCall.test VarargsNoTrailingArgument.test VarargsNumeralArguments.test WhereBoundBesideUnboundedCompiled.test WhereBoundDottedCallChecker.test WhereBoundMethodCompiled.test WhereBoundObjectCompiled.test WhereBoundTraitMethodCompiled.test api.test parse.test. The programs and helpers: AbstractFunctionalMethodOfGenericTrait.fss ArmInLinePedigreeCompiled.fss ArrowClauseBindRungG.fss AsIfNumberOrderCompiled.fss AsIfPartialCallCompiled.fss AsIfPartialDispatchCompiled.fss AtomicExprNumeralBody.fss AtomicNestedReadsKeptCompiled.fss CallerOverloadArmCovered.fss CallerOverloadArmCoveredApi.fsi CallerOverloadArmCoveredApi.fss CharLiteralSupplementaryCompiled.fss ChooseZZOutOfRangeCompiled.fss CoerceTwoGroundBoundsClosedTrait.fss CoercionTieCovered.fss CoercionsApi.fsi CoercionsApi.fss Compiled10.Chain.fss Compiled10.fss Compiled11.a.fss Compiled11.c.fss Compiled11.fss Compiled12.a0.fss Compiled12.a1.fss Compiled12.b0.fss Compiled12.b1.fss Compiled12.c1.fss Compiled12.inherit.fss Compiled12.inherit2.fss Compiled12.inheritFunc.fss Compiled12.inheritFuncFullyGeneric.fss Compiled12.inheritFuncPartiallyGeneric.fss Compiled12.invariantInference.fss Compiled12.invariantInference2.fss Compiled13.fss Compiled13a.fss Compiled13b.fss Compiled14.fss Compiled15.fss Compiled15a.fss Compiled15b.fss Compiled15c.fss Compiled16.fss Compiled16a.fss Compiled16b.fss Compiled16c.fss Compiled16d.fss Compiled16e.fss Compiled16f.fss Compiled17d.fss Compiled17e.fss Compiled17h.fss Compiled17i.fss Compiled5.Elif.fss Compiled5.as.fss Compiled5.ax.A.fsi Compiled5.ax.A.fss Compiled5.ax.A2.fsi Compiled5.ax.A3.fsi Compiled5.ax.A4.fsi Compiled5.ba.fss Compiled5.seq.fss Compiled6.ac.fss Compiled7.ForLoops.fss Compiled7.Print17.fss Compiled70.fss Compiled9.AsString.fss Compiled9.CompiledCoercions.fss Compiled9.DiamondOverriding.fss Compiled9.MultipleOverriding.fss Compiled9.Overriding.fss Compiled9.ParametricFields.fss Compiled9.RedundantOverriding.fss Compiled9.SimpleOverriding.fss Compiled9.SingleInheritanceNotUsed.fss ComprisesDottedMethodNarrowedReturn.fss ComprisesMeetFunctionalMethod.fss ComprisesWhereBoundExtenderChecker.fss CondExtendInheritedMember.fss CoverageReturnExpected.fss CoverageReturnGoodReversed.fss DiamondInheritance1.fss DiamondInheritance2.fss DiamondInheritance3.fss DiamondInheritance4.fss DiamondInheritance5.fss DiamondInheritance6.fss DiamondInheritanceAbstract.fss DispatchCrossingMeet.fss DispatchSwappedArmRungG.fss DispatchSymmetricSorted.fss EmptyDoEnd.fss ExclusionScalarLeftPlain.fss ExclusionSelfTypeBoundsScalarRight.fss ExclusionSelfTypeScalarRight.fss ExclusionVectorScalarBlock.fss ExpectedTypeChoice.fss ExpectedTypeChoiceWrittenRungT.fss ExpectedTypeFnChoice.fss ExportAbstractGetterField.fss ExportAbstractGetterFieldApi.fsi ExportAbstractGetterFieldApi.fss ExportAbstractMemberBodyless.fss ExportAbstractMemberBodylessApi.fsi ExportAbstractMemberBodylessApi.fss ExportAbstractMemberDefined.fsi ExportAbstractMemberDefined.fss ExportCoverGenericSameReturn.fsi ExportCoverGenericSameReturn.fss ExportOprStaticArg.fsi ExportOprStaticArg.fss ExportSettableFieldByAccessors.fsi ExportSettableFieldByAccessors.fss ExportVarFieldMatchesField.fsi ExportVarFieldMatchesField.fss FieldBesideInheritedGetterObjectExpression.fss ForkedArgumentsStackOverflowCompiled.fss FunctionExpressionTupleParametersApplied.fss GenericBesidePlainZZ32.fss InferBetweenTie.fss InferCallArgumentGeneric.fss InferCallArgumentKeepsFit.fss InferCallArgumentMultifix.fss InferCallArgumentOverloaded.fss InferCallerTwoGroundBoundsToClosedTrait.fss InferCoercionShapes.fss InferLoneBound.fss InferLooseJuxtContext.fss InferO2Meet.fss InferO2Num.fss InferO2Pos.fss InferOpAnyZW.fss InferResultOnlyAfterLocalDecl.fss InferResultOnlyCoerced.fss InferResultOnlyTypecaseBranch.fss InferSigmaWhole.fss InheritedAbstractOperatorTraitParamSameName.fss InheritedFunctionalMethodStaticParamSameName.fss InheritedMethodByNameStaticParamSameName.fss LabelEvaluationIdentityCompiled.fss LocalBindingForkedNumeralCompiled.fss LocalFunctionCaptureCompiled.fss LocalFunctionGenericContextCompiled.fss LocalFunctionRecursiveCompiled.fss LocalFunctionSiblingCall.fss LocalFunctionValueCompiled.fss MethodStaticArgsBoundNamesOtherSameName.fss MultipleInheritanceAbstract.fss NatArgRungS.fss NatArithClass.fss NatArithSize.fss NatExportChecker.fsi NatExportChecker.fss NatMethodChecker.fss NatRtCaseGen.fss NatRtClosure.fss NatRtDispLit.fss NatRtDispSize.fss NatRtDispTrait.fss NatRtExtLit.fss NatRtExtends1.fss NatRtExtends2.fss NatRtGetter.fss NatRtMethSym.fss NatRtOver.fss NatRtUnbox.fss NatRtVec.fss NatWrittenChecker.fss NatZeroArm.fss NativeHelperFamilyNN64Compiled.fss NumeralCoercionGenericTypeCompiled.fss NumeralMinusOnceCompiled.fss NumeralPrintRungR.fss NumeralTryAfterDeclarationCompiled.fss OmittedMethodReturnTypeFromApi.fsi OmittedMethodReturnTypeFromApi.fss OpenTypeWhereSelfBoundChecker.fss OverloadBoundNamesForced.fss OverloadGenericAgreeByPosition.fss OverloadGenericBesidePlain.fss OverloadTwoBoundsClosedTraitExclusion.fss OverrideAbstractMethodWiden.fss RecursiveApiTest3a.fsi RecursiveApiTest3a.fss RecursiveApiTest3b.fsi RecursiveApiTest3b.fss RecursiveApiTest3c.fss ReturnRuleTwoGroundBoundsClosedTrait.fss SelfTypeExtenderThroughOwn.fss SelfTypeFromBound.fss SelfTypeFromClosureRun.fss SelfTypeReturnSelfAtTraitRun.fss SingleInheritance.fss SingleInheritanceAbstract.fss TraitMethodDiamondRedeclaredCompiled.fss TryAtomicExprNumeralArms.fss TryCompareCoerceRungE.fss TryInArmRungG.fss TypeBoundDisp.fss TypecaseTypeParamArmCompiled.fss TypecaseUnrelatedClauseMembers.fss TypecaseUnrelatedClauseRuns.fss VarFieldCapturedCompiled.fss VarargsArgumentCounts.fss VarargsExportMethod.fsi VarargsExportMethod.fss VarargsMethodCall.fss VarargsNoTrailingArgument.fss VarargsNumeralArguments.fss WhereBoundBesideUnboundedCompiled.fss WhereBoundDottedCallChecker.fss WhereBoundMethodCompiled.fss WhereBoundObjectCompiled.fss WhereBoundTraitMethodCompiled.fss.

## Where the change belongs, and the precedent search

The rule says where the files go and how (`CLIMB-BATCH-42.md:872-886`). No earlier commit moved a test from `compiler_tests/` into `one_library_tests/` (`git log --diff-filter=R -M --name-status -- ProjectFortress/one_library_tests` shows renames only within it). The way to run the prelude's tests under the one library is probe X's (`explorations/perf-probes/switchover-inventory/probe-x/REPORT.md`, "Rules for the skills"), here through the harness's `junit.sh` as the section asks, with `OneLibraryComponents.test` first, as `OneLibraryJUTest.java:44` and `FileTests.java:1035` put it first in the track.

## The specification

None: no test's text changes, and no row closes (`grep -rn '~<row>' Specification` has no row to run). No sentence of the specification is made false: the specification names no moved file (the eleven paths of `changes.tex` above all stay).

## Programs run old against new

None: no code changes, and the one run is of the base's code, before the move.

## Decisions

1. **Clause 5's reading: a file is named by its name with its extension, with or without its folder, or by its path `compiler_tests/X`; a path into another folder names that folder's file.** A bare stem names a program, not its file, and a citation by a bare name resolves wherever the test stands: a ledger reproducer that is a bare name is looked up under every test folder (`explorations/coordinator/tools/ledger.py:536`, `:623`), and `landing-check` finds nothing after the move. Ways not taken: the bare stem counted as the file's name (96 move: a bare test name in a reproducer or a fact does not break when the file moves); the folder-qualified stem not counted (the clause's "with or without its folder", and a path such as `ProjectFortress/compiler_tests/GenericPairExcludesTogether`, `explorations/coordinator/FACTS.md:331`, breaks). Evidence: over the clause's list this reading gives clause 5 first-failing 560, the planner's "about 560" (`CLIMB-BATCH-42.md`, M1's section).
2. **Clause 5 read over the texts that describe the tree now and that no rung edits, beyond the clause's list: eight tests kept out.** The clause's ground is "No citation breaks"; the skill keeps a citation in a text that records a past moment and repoints one in a text that describes the tree now (FACTS, POSITIONS, the ledger, the skills, the tests, the tools and the briefs). A full-tree search for `compiler_tests/<moved stem>` (`git grep -E` over every file but the folder) finds, outside finished reports and their evidence: `bin/BytecodeOptimizeCompilerTests:17`, `:19`, `:20`, `:22` (`Compiled3.fss`, `Compiled5.fss`, `Compiled6.fss`, `Compiled9.fss`, the team's script for the bytecode optimizer); `explorations/coordinator/map/dormant-code.md:320` (`compiler_tests/Compiled17b,c,ddd,dddd,ddddd.fss`, read by hand, since the abbreviation names `Compiled17ddd.test`'s programs too); `explorations/coordinator/tools/orientation/regression/key.md:329` (`compiler_tests/InferCallArgumentForms`); `explorations/coordinator/CLIMB-BATCH-42.md:1501` and `climb-batch-workflow.js:334` (`compiler_tests/NatRtBigSize`, Z2's proof in this run). So `Compiled3.test`, `Compiled5.test`, `Compiled6.test`, `Compiled9.test`, `Compiled17.test`, `Compiled17ddd.test`, `InferCallArgumentForms.test` and `NatRtBigSize.test` stay, each for the batch after's move rung, which moves the cited tests with their citations' rewrite (`CLIMB-BATCH-42.md`, section 5, "The tests' move, its next rungs"). Ways not taken: the clause's list alone (177 move, eight citations broken, one of them Z2's proof in the running batch); the move with the citations rewritten (edits outside the section's files, among them the tools, which the brief forbids). No decision on record covers the texts beyond the list; the reading acted on is the clause's own ground.
3. **Clause 1 for a test file that probe X did not run: it stays.** The class table holds the failures of what probe X ran on `b8fccfd90d`; a file added or changed since, other than by run 1 (clause 2), has no result there: `VarargsExpansionMeetThird.test` and four `XXX` tests (`git diff --name-status b8fccfd90d 2350a5d511 -- ProjectFortress/compiler_tests`, beside run 1's 47 paths). Way not taken: a test absent from the table counted as passing, which reads a result that does not exist.
4. **Clause 6's dependencies: the import and export statements and a compound api's `comprises` clause, transitively.** `Compiled5.ax.A.fsi:12` declares `api Compiled5.ax.A comprises {Compiled5.ax.A2, Compiled5.ax.A3, Compiled5.ax.A4}`, so the three constituents move with `Compiled5.ax.A.test`. Way not taken: the import statements alone, which would have left the constituents behind and broken the compound api in its new folder.
5. **`Compiled5.ax.A1.fss` stays.** No `.test` file names it and it imports `Compiled5.ax.A` (`Compiled5.ax.A1.fss:13`), which moves; nothing compiles it. Ways not taken: `Compiled5.ax.A.test` kept out to keep the team's family in one folder (clause 6 asks it only of a test file that stays); the file moved too, a file that no test names, beyond the rule.
6. **The seven `STATIC_TESTS_DIR` lines name `one_library_tests`, not dropped.** No other key of the seven reads `${STATIC_TESTS_DIR}` (a count of its occurrences, one in each), so the harness sees no difference; the rewrite keeps the team's line, with only its folder changed. Way not taken: the line dropped, which the rule also allows.
7. **The run before the move ran the first list, 178 test files, a superset of the final 169.** The list was narrowed after it, by decisions 1 to 4 (a path read through more than one folder, the live texts, the compound api's constituents), which only remove test files or add helper files that the run used at their old place; each of the 169 passed in it. Way not taken: a second run of the 169 alone, which would run again tests whose result on this code the run already holds.

## Defects

None measured: every listed test passed, and no check found a broken reference. The orphan `Compiled5.ax.A1.fss` (decision 5) is no defect: nothing runs it.

## For the landing

- **FACTS whose counts the move changes.** F-522: "The compiler, othercompiler and library tracks (2,114, 263 and 86 tests), run as `testFast` runs them but with `FORTRESS_LIBRARY=one`, fail 911, 35 and 32." These are `b8fccfd90d`'s tracks; since this move, 169 of `compiler_tests/`' test files, 463 JUnit tests, run in `one_library_tests/`, and the compiler track holds 1,056 test files. F-496: "Most compiled tests that run against the compiler's prelude pass under the one library as written: 38 of 40 drawn at random from `compiler_tests/`." 15 of the 40 now stand in `one_library_tests/` (`CoercionTieCovered`, `Compiled11`, `Compiled12.invariantInference`, `Compiled13`, `Compiled15`, `Compiled5.ax.A`, `Compiled6.ac`, `Compiled9.CompiledCoercions`, `ExclusionSelfTypeScalarRight`, `ExpectedTypeChoiceWrittenRungT`, `ExportAbstractMemberDefined`, `InferCallArgumentOverloaded`, `InferO2Pos`, `InferResultOnlyCoerced`, `Overriding`), so the probe's `run-sample.sh` over `plan-41/probes/prelude-harvest/sample.txt` no longer finds them at their old place; the sample was of the folder at `eaf3b4ebc5`.
- **For the skill writer:** `references/tests-writing.md`, "Where a test goes, and how it passes", says that `one_library_tests/` holds "a test of a binding of the one library, or of a defect that only that library shows": it now also holds the team's compiled tests moved onto the one library, 169 test files of `compiler_tests/`, which run there as written.
- **For the gate:** the onelibrary track gains 463 JUnit tests and the compiler track loses them; the run before the move took 599 s in one JVM for 178 test files and the fourteen library compiles, so the onelibrary track runs several minutes longer.

## The script

`tmp/rung-tests-move-compiler/movelist.py`, run as `python3 movelist.py <extract of 2350a5d511> <out> file live . 2350a5d511` on a `git archive` of the base, reproduces the list above (and `file listed` the clause's list alone, `broad listed` the bare-stem reading):

```python
#!/usr/bin/env python3
"""movelist.py <tree> <outdir> [file|broad] [listed|live] [<git dir> <rev>]: applies the move's rule (CLIMB-BATCH-42.md, "The move's rule, for M1 and M2")
to ProjectFortress/compiler_tests/ at the tree's HEAD, and writes <outdir>/move-tests.txt (the test files that
move), move-files.txt (every file that moves: test files, programs, helpers), clauses.tsv (each test file, its
first failing clause, every failing clause), helpers.tsv (each helper and the tests that use it) and
summary.txt (the counts)."""
import os, re, subprocess, sys
from collections import defaultdict

tree, out = sys.argv[1], sys.argv[2]
C5 = sys.argv[3] if len(sys.argv) > 3 else 'file'
MODE5 = sys.argv[4] if len(sys.argv) > 4 else 'listed'   # 'listed': clause 5's files; 'live': and the live texts   # 'file': a file's name or its path names it; 'broad': its bare stem too
PF = os.path.join(tree, 'ProjectFortress')
CT = os.path.join(PF, 'compiler_tests')
GITDIR = sys.argv[5] if len(sys.argv) > 5 else tree     # the repository and the commit that <tree> holds, when
REV = sys.argv[6] if len(sys.argv) > 6 else 'HEAD'     # <tree> is an extract of a commit
def git(*a): return subprocess.run(['git', '-C', GITDIR] + list(a), capture_output=True, text=True, check=True).stdout
files = sorted(os.listdir(CT))
stems = defaultdict(list)          # stem -> files of the folder (X.fss, X.fsi)
for f in files:
    m = re.match(r'(.*)\.(fss|fsi)$', f)
    if m: stems[m.group(1)].append(f)

# The test files and their programs, as testmap.py and FileTests.suiteFromListOfFiles read them.
def programs_of(t):
    raw = open(os.path.join(CT, t), errors='replace').read().split('\n')
    lines, acc = [], ''
    for l in raw:
        if l.endswith('\\'): acc += l[:-1] + ' '; continue
        lines.append(acc + l); acc = ''
    names = None
    for l in lines:
        s = l.strip()
        if s.startswith('tests') and s[5:].lstrip().startswith('='):
            v = s.split('=', 1)[1].split()
            if v: names = v
    return names or [t[:-5]]
tests = [f for f in files if f.endswith('.test')]
progs = {t: programs_of(t) for t in tests}

# Imports and exports of a file of the folder, resolved to stems of the folder.
STMT = re.compile(r'\b(import|export)\b(.*?)(?=\n\s*\n|\bimport\b|\bexport\b|\n\s*(?:component|api|trait|object|end|run|opr|var|value|private)\b|\Z)', re.S)
def strip_comments(s):
    out, i, depth = [], 0, 0
    while i < len(s):
        if s.startswith('(*)', i) and depth == 0:
            j = s.find('\n', i); i = len(s) if j < 0 else j; continue
        if s.startswith('(*', i): depth += 1; i += 2; continue
        if s.startswith('*)', i) and depth > 0: depth -= 1; i += 2; continue
        if depth == 0: out.append(s[i])
        i += 1
    return ''.join(out)
def deps_of(f):
    txt = strip_comments(open(os.path.join(CT, f), errors='replace').read())
    found = set()
    bodies = [m.group(2) for m in STMT.finditer(txt)]
    bodies += re.findall(r'\bapi\s+[\w.]+\s+comprises\s*\{([^}]*)\}', txt)   # a compound api's constituents
    for body in bodies:
        if body.lstrip().startswith('java'): continue
        for tok in re.findall(r'[A-Za-z_][A-Za-z0-9_]*(?:\.[A-Za-z_][A-Za-z0-9_]*)*', body):
            parts = tok.split('.')
            for k in range(len(parts), 0, -1):
                p = '.'.join(parts[:k])
                if p in stems:
                    if p + '.fss' != f and p + '.fsi' != f: found.add(p)
                    break
    return found
def closure(prog_names):
    seen, todo = set(), []
    for n in prog_names:
        n = n.rsplit('/', 1)[-1]
        if n in stems: todo.append(n)
    while todo:
        s = todo.pop()
        if s in seen: continue
        seen.add(s)
        for f in stems[s]:
            for d in deps_of(f):
                if d not in seen: todo.append(d)
    return seen
direct = {t: set(p.rsplit('/', 1)[-1] for p in progs[t] if p.rsplit('/', 1)[-1] in stems) for t in tests}
allstems = {t: closure(progs[t]) for t in tests}
def files_of(t):
    return {t} | {f for s in allstems[t] for f in stems[s]}

# Clause 1: probe X's classes; and every file of the test unchanged since probe X's tree, else probe X did not run it.
PX = os.path.join(tree, 'explorations/perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv')
failing = {}
for l in open(PX):
    c = l.rstrip('\n').split('\t')
    if c[1] == 'one-compiler' and c[2] != 'f': failing[c[0]] = c[2]
since = set()
for l in git('diff', '--name-status', 'b8fccfd90d', REV, '--', 'ProjectFortress/compiler_tests').splitlines():
    c = l.split('\t'); since.update(os.path.basename(x) for x in c[1:])
run1 = set()
for l in git('diff', '--name-status', 'cc98657cc4', 'a2c2e06c74', '--', 'ProjectFortress/compiler_tests',
             'ProjectFortress/other_compiler_tests', 'ProjectFortress/library_tests').splitlines():
    c = l.split('\t'); run1.update(os.path.basename(x) for x in c[1:] if 'compiler_tests/' in x and 'other_' not in x)
# Clause 2: the batch's named files, by program stem (every test file that names one, and its helpers).
BATCH = {
  "R-348's programs (B)": ['IntSemanticsRungB', 'IntegerLiteralsFolding', 'NativeHelperFamilyIntegersCompiled', 'XXXBoxDotSpellingsRungW'],
  "the harvest's (items 663, 664, 666)": ['IntSemanticsRungB'],
  "S's file": ['Compiled17ee'],
  "M2's gaps": ['ExportVarRungX', 'XXXStridedRangeRungT', 'XXXVarargsContractUse'],
  "U's dispatch file": ['OverloadedFnValue'],
  "Z2's guard": ['IntArithBeyondRun'],
  "Q's test": ['OverloadedFnValueGenericArrow', 'XXXOverloadedFnValueGenericArrow'],
}
batch_stems = {s: k for k, v in BATCH.items() for s in v}
# Clause 3: the operators.
OPS = re.compile(r'(?<![A-Za-z0-9_])(SQCAP|SYMMETRIC_PARTIAL|BOXPLUS|BOXMINUS|BOXDOT|BOXTIMES|BOXCROSS|DOTPLUS|DOTMINUS|DOTTIMES|DOTCROSS)(?![A-Za-z0-9_])|[\u2293\u229e\u229f\u22a0\u22a1\u2214\u2238\u2a30]')
# Clause 4: the gate's concurrency programs.
js = open(os.path.join(tree, 'explorations/coordinator/climb-batch-workflow.js')).read()
atomic = set(re.search(r"const ATOMIC_COMPILER = '([^']*)'", js).group(1).split())
# Clause 5: the record's files and the skills, tokenised; a file is named where its name or its stem is a token.
REC = ['explorations/coordinator/FACTS.md', 'explorations/coordinator/POSITIONS.md', 'explorations/fortress-gap-ledger.md',
       'explorations/coordinator/PLAN.md', 'explorations/coordinator/review-queue.md', 'explorations/coordinator/BOOT.md',
       'explorations/coordinator/HELD.md', 'explorations/representation-design/00-rungs.md']
for root, _, fs in os.walk(os.path.join(tree, '.claude/skills')):
    REC += [os.path.relpath(os.path.join(root, f), tree) for f in fs]
# The live texts beyond the clause's list ('live'): the texts that describe the tree as it is now, whose citations a
# move would break and which no rung edits: the batch's record and the running script, the tools, the gate's lists,
# the maps, the team's scripts and the build, and the code.
LIVE = []
if MODE5 == 'live':
    LIVE = ['explorations/coordinator/CLIMB-BATCH-42.md', 'explorations/coordinator/climb-batch-workflow.js',
            'explorations/coordinator/climb-batch-workflow.md', 'explorations/coordinator/INDEX.md', 'build.xml']
    for d in ['explorations/coordinator/tools', 'explorations/compile-ladder/gate', 'explorations/coordinator/map', 'bin',
              'ProjectFortress/src']:
        for root, _, fs in os.walk(os.path.join(tree, d)):
            if '__pycache__' in root: continue
            LIVE += [os.path.relpath(os.path.join(root, f), tree) for f in fs
                     if not f.endswith(('.class', '.jar', '.pyc', '.png', '.gz'))]
REC += LIVE
named = defaultdict(set)
for r in REC:
    for i, line in enumerate(open(os.path.join(tree, r), errors='replace'), 1):
        for mt in re.finditer(r'((?:[A-Za-z0-9_.${}-]+/)*)([A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*)', line):
            tok = mt.group(2)
            folder = mt.group(1).rstrip('/').rsplit('/', 1)[-1] if mt.group(1) else None
            if folder and folder != 'compiler_tests': continue     # a file of another folder
            m = re.match(r'(.*)\.(fss|fsi|test)$', tok)
            if m: named[m.group(1)].add('%s:%d' % (r, i))        # the file's name, with or without its folder
            elif folder == 'compiler_tests' or C5 == 'broad': named[tok].add('%s:%d' % (r, i))   # its folder and its stem: a path
# An abbreviated citation that the tokens do not read: the map's 'compiler_tests/Compiled17b,c,ddd,dddd,ddddd.fss'.
if MODE5 == 'live':
    for st in ['Compiled17b', 'Compiled17c', 'Compiled17ddd', 'Compiled17dddd', 'Compiled17ddddd']:
        named[st].add('explorations/coordinator/map/dormant-code.md:320')
def named_where(t):
    hits = set()
    for f in files_of(t):
        stem = re.sub(r'\.(fss|fsi|test)$', '', f)
        hits |= named.get(stem, set())
    return hits
# Clause 7: a file of the test whose name is a file of one_library_tests/ or of another of the three folders.
others = set()
for d in ['one_library_tests', 'other_compiler_tests', 'library_tests']:
    others |= set(os.listdir(os.path.join(PF, d)))
PRELUDE = re.compile(r'CompilerSystem|CompilerBuiltin|CompilerLibrary|CompilerAlgebra|JavaString|ZZ32Vector|StringVector')
def text(f): return open(os.path.join(CT, f), errors='replace').read()

fails = {}
for t in tests:
    fs = files_of(t); pn = [p.rsplit('/', 1)[-1] for p in progs[t]]; why = []
    srcs = [f for f in fs if f.endswith(('.fss', '.fsi'))]
    if any(p in failing for p in pn): why.append('1:probe X class ' + ','.join(sorted(failing[p] for p in pn if p in failing)))
    if any('/' in p for p in progs[t]): why.append('1:names a file outside the folder')
    nr = [f for f in fs if f in since and f not in run1]
    if nr: why.append('1:not in probe X run (' + ' '.join(sorted(nr)) + ')')
    r1 = [f for f in fs if f in run1]
    if r1: why.append('2:run 1 touched ' + ' '.join(sorted(r1)))
    bs = sorted({batch_stems[s] for s in allstems[t] | set(pn) if s in batch_stems})
    if bs: why.append('2:' + '; '.join(bs))
    op = sorted({m.group(0) for f in srcs for m in OPS.finditer(text(f))})
    if op: why.append('3:' + ' '.join(op))
    at = sorted(set(pn) & atomic)
    if at: why.append('4:' + ' '.join(at))
    nw = named_where(t)
    if nw: why.append('5:' + ' '.join(sorted(nw)[:3]) + (' ...' if len(nw) > 3 else ''))
    col = sorted(f for f in fs if f in others)
    if col: why.append('7:' + ' '.join(col))
    if 'XXX' in t or any('XXX' in p for p in pn) or any('XXX' in s for s in allstems[t]): why.append('8:expected failure')
    pr = sorted({m.group(0) for f in srcs for m in PRELUDE.finditer(text(f))})
    if pr: why.append('9:' + ' '.join(pr))
    fails[t] = why
# Clause 6: a file moves only with every test that uses it; iterate to a fixpoint.
users = defaultdict(set)
for t in tests:
    for f in files_of(t): users[f].add(t)
moving = {t for t in tests if not fails[t]}
changed = True
while changed:
    changed = False
    for t in sorted(moving):
        bad = sorted(f for f in files_of(t) if f != t and users[f] - moving)
        if bad:
            moving.discard(t); changed = True
            fails[t].append('6:shares ' + ' '.join(bad) + ' with ' + ' '.join(sorted({u for f in bad for u in users[f]} - moving - {t})))
# Unused source files that a moving test's deps name are covered by files_of; files of no test stay.
os.makedirs(out, exist_ok=True)
mfiles = sorted({f for t in moving for f in files_of(t)})
open(os.path.join(out, 'move-tests.txt'), 'w').write(''.join(t + '\n' for t in sorted(moving)))
open(os.path.join(out, 'move-files.txt'), 'w').write(''.join(f + '\n' for f in mfiles))
with open(os.path.join(out, 'clauses.tsv'), 'w') as w:
    for t in tests:
        first = fails[t][0].split(':', 1)[0] if fails[t] else '-'
        w.write('%s\t%s\t%s\n' % (t, first, ' | '.join(fails[t])))
with open(os.path.join(out, 'helpers.tsv'), 'w') as w:
    for f in mfiles:
        if f.endswith('.test'): continue
        u = sorted(users[f]); own = [x for x in u if f.rsplit('.', 1)[0] in [p.rsplit('/', 1)[-1] for p in progs[x]]]
        if not own: w.write('%s\t%s\n' % (f, ' '.join(u)))
first_c = defaultdict(int); any_c = defaultdict(int); alone_c = defaultdict(int)
for t in tests:
    cs = sorted({x.split(':', 1)[0] for x in fails[t]}, key=int)
    if cs: first_c[cs[0]] += 1
    for c in cs: any_c[c] += 1
    if len(cs) == 1: alone_c[cs[0]] += 1
with open(os.path.join(out, 'summary.txt'), 'w') as w:
    w.write('tree %s\n' % git('rev-parse', '--short', REV).strip())
    w.write('test files in compiler_tests: %d\n' % len(tests))
    w.write('moving: %d test files, %d files in all (%d programs and helpers)\n' % (len(moving), len(mfiles), len(mfiles) - len(moving)))
    w.write('clause\tfirst-failing\tfailing-at-all\tfailing-only-this\n')
    for c in sorted(any_c, key=int):
        w.write('%s\t%d\t%d\t%d\n' % (c, first_c[c], any_c[c], alone_c[c]))
print(open(os.path.join(out, 'summary.txt')).read())
```
