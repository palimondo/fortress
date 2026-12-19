# Climb batch 42b, rung M2: the other compiled corpora's tests, the four real gaps and step 7's list, moved onto the one library

- problem: F-522's probe X, `explorations/perf-probes/switchover-inventory/probe-x/REPORT.md:70-81` ("1.3 Step 7's 110") and `:151-170` ("(e) Real gaps of the one library")
- spec: none: the rung moves tests and turns a list's column; `grep -rln -E 'other_compiler_tests|library_tests|one_library_tests|suite-compiled' Specification Documentation` prints only `Specification/appendices/changes.tex`, whose one such line (`:5767`, `library_tests/XXXRR32EqualityRungV.fss`) names a file that stays
- precedent: `ProjectFortress/one_library_tests/OneLibraryComponents.test:2` (a test file that names programs of other folders by a relative path); `ProjectFortress/compiler_tests/XXXFunctionContractCodeGeneration.test:3` (`compile_exception_contains` for R-701's wall); `ProjectFortress/compiler_tests/XXXExportVarRungXLinked.test:3` (`link_err_contains`)
- deviation: `compiler_tests/ExportVarRungX` not moved, held by an in-place expected failure instead, since its api is shared with an `XXX` test that stays (`ProjectFortress/one_library_tests/XXXExportVarRungX.test:2`); no file for R-1482, since the harness runs no program named in place (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:552-555`); `XXXRR64FunctionsRungF`'s `run_out_contains=PASS` replaced, since a run test without a run_out check demands PASS (`FileTests.java:278-283`, the default check in `generalTestFailed`); R-661's reproducer set to its moved test, where the section asked a note (`record.md`); the walk program `emptyLoop`'s expected failure named `XXXOneLibraryEmptyLoop` (`ProjectFortress/one_library_tests/XXXOneLibraryEmptyLoop.test:1`)
- historical: 109 of the 111 moved files are of the 2012 tree (116 of 120 before the skeptic's `50af132a61` moved 9 back): every moved file of `ProjectFortress/other_compiler_tests/` (103) and `library_tests/Pattern.test`, `Pattern1.fss`, `Pattern2.fss`, `Pattern3.fss`, `Test1.fss`, `Test1.test`; `git cat-file -e a874948ac:<path>` on each path of `git diff --name-status -M 2350a5d511 HEAD`; the clone is not shallow

## What changed, and why

The section asked five steps, each its own commit, in its order:

| step | commit | what |
|---|---|---|
| 1, 2 | `81aaeea8cc` | 27 test files of `other_compiler_tests/` and 4 of `library_tests/`, with their programs and helpers (120 files), moved by `git mv` into `one_library_tests/`, after they ran there under the one library at their old place |
| 1, 2 (skeptic) | `50af132a61` | `other_compiler_tests/Go.test` and `library_tests/IntConversionsRungW.test`, with their seven programs (9 files), moved back by `git mv`: clause 5 keeps them (`explorations/coordinator/FACTS.md:161`; `explorations/fortress-gap-ledger.md:828`), so 26 and 3 test files, 111 files, stay moved |
| 3 | `2560b56305` | R-343: `one_library_tests/XXXExportVarRungX.test`, an in-place expected failure of `compiler_tests/ExportVarRungX`, which stays (decision 1) |
| 3 | `fe102ac3c2` | R-1000: `library_tests/RR64FunctionsRungF` moved as `one_library_tests/XXXRR64FunctionsRungF` |
| 3 | `0fe06b07c8` | R-661: `compiler_tests/XXXStridedRangeRungT` moved, keyed on the one library's failure |
| 3 | `95bfb91765` | R-701: `compiler_tests/XXXVarargsContractUse` moved, keyed on the one library's failure |
| 4 | `406df08da8` | step 7's list: 107 lines turned from `prelude` to `one` |
| 5 | `ff0ba997b8` | R-1277: `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test` |
| 5 | `2e1a1e0b49` | R-747: `one_library_tests/XXXOneLibraryEmptyLoop.test` |
| 5 | none | R-1482: no file, the harness cannot run a program named in place |

The goal: the prelude's compiled tests that pass under the one library as written run there, the four real gaps of the tracks and step 7's three are held under the one library as expected failures where the harness can name them, and step 7 runs under the one library each listed program that passes there. A move fixes nothing, so no test comes first (the curator's ruling of 01:42 UTC on 2026-12-16, in P-102's history; the batch record's section 3, "The rulings on tests written first"). What shows the goal met: each moved test passing at its old place under the one library before the move (below), each expected failure seen through the harness, the 107 programs by the gate's own driver, and, after the merge, the gate's onelibrary track, its summed count of the four compiled tracks, and its step 7.

### The lists (step 1)

`tmp/rung-tests-move-other/movelist.py`, quoted whole in the appendix, applies the move's rule's nine clauses to each `.test` file of the two folders: its programs by its `tests=` line, probe X's classes (`classes-b8fccfd90d.tsv`, the tracks `one-other` and `one-library`), the files that the batch's rungs touch in these folders (run 1 changed none: `git diff --name-status cc98657cc4 a2c2e06c74` lists 47 paths, all in `compiler_tests/`; then R-348's seven programs of `library_tests/` with `Integer.test`, the harvest's `ShiftTest`, S's `Comparison` files and the gap `RR64FunctionsRungF`), the operator names and glyphs, the gate's 24 concurrency programs, a grep of FACTS, POSITIONS, the ledger, PLAN, the review queue, `BOOT.md`, `HELD.md`, `representation-design/00-rungs.md` and every file under `.claude/skills/` for each file's name, the components and apis each program imports from its folder (transitively, an api with its component), the names of the four folders, `XXX` names, and the prelude's seven names. For clause 5 a bare word counts for nine stems only with its folder or extension: `Arrow`, `Char` and `Boolean` are type names, `ArrowRTTI` the run time's class in `ArrowRTTI.className()` (FACTS.md:244), `Go`, `TO` and `Pattern` words of prose or of `S*Pattern`, `U` a type variable, and `U1` a set in `T ∩ (U1 ∪ ... ∪ Un)` (review-queue.md:166-167) and a discrepancy's label (the skill's `sources.md:803`); each hit was read.

    python3 -I tmp/rung-tests-move-other/movelist.py
    == other_compiler_tests: 39 test files, 27 move
    kept, by each clause: {'1': 5, '3': 3, '4': 1, '5': 4, '7': 1, '9': 1}
    kept, by its first clause: {'1': 5, '3': 3, '4': 1, '5': 2, '7': 1}
    == library_tests: 23 test files, 4 move
    kept, by each clause: {'1': 10, '2': 3, '3': 3, '5': 11, '8': 2, '9': 8}
    kept, by its first clause: {'1': 10, '5': 7, '9': 2}

Corrected by the skeptic: the script's citation pattern for clause 5 opened with `(?<![\w./-])`, which refuses a `/` before the folder, so a citation written from `ProjectFortress/` was never seen. With that one rule changed to `(?:(?<![\w./-])|(?<=ProjectFortress/))`, run on the base's four folders (`git archive 2350a5d511`): `other_compiler_tests: 39 test files, 26 move`, kept by each clause {1: 5, 3: 3, 4: 1, 5: 5, 7: 1, 9: 1}, by its first clause {1: 5, 3: 3, 4: 1, 5: 3, 7: 1}; `library_tests: 23 test files, 3 move`, kept by each clause {1: 10, 2: 3, 3: 3, 5: 15, 8: 2, 9: 8}, by its first clause {1: 10, 5: 9, 9: 1}. The two that it keeps more are `Go.test` (`explorations/coordinator/FACTS.md:161`, F-265, names `ProjectFortress/other_compiler_tests/Go1a.fss`) and `IntConversionsRungW.test` (`explorations/fortress-gap-ledger.md:828`, row 346's reproducer); its other new hits fall on tests that other clauses keep already (`BigSumRung8.test`, the ledger's `:1315`; `EqualityRung1.test`, `:139`; `RR32EqualityRungVLink.test` and `XXXRR32EqualityRungV.test`, `:916`). `50af132a61` moves the two back (`SKEPTIC.md`).

Clauses 6 (a helper shared with a test that stays) and 8 in `other_compiler_tests/`, and 4, 6 and 7 in `library_tests/`, removed none. The files kept, with every clause that keeps each:

| folder | test file | clauses |
|---|---|---|
| other_compiler_tests | `Char3.test` | 1 (a2, `javaDigit`) |
| | `Compiled2PreTest.test` | 7 (`compiler_tests/Compiled2PreTest.fss`) |
| | `GenMet.test` | 1 (d, R-76) |
| | `GenMet567.test` | 1 (d), 5 (FACTS.md:237) |
| | `Go.test` | 5 (FACTS.md:161), the skeptic's correction |
| | `MaybeTest.test` | 1 (b2), 9 (`MaybeTest16`: `CompilerAlgebra`) |
| | `SimpleOverload.test` | 1 (c, `asJavaString`) |
| | `TestComparison1.test`, `TestComparison2.test`, `TestComparison3.test` | 3 (`SQCAP`, in `TestComparisonLibrary`) |
| | `TestDrandom.test` | 5 (FACTS.md:50, review-queue.md:450) |
| | `atomicTest.test` | 4 (the gate's ten), 5 (gate.md:53) |
| | `toops.test` | 5 (FACTS.md:396) |
| library_tests | `AssertRung4.test` | 1, 9 |
| | `BigSumRung8.test` | 9 (`CompilerLibrary`) |
| | `Boolean.test` | 5 (PLAN.md:473-474) |
| | `ClauseBindingRungB.test`, `ClauseBindingRungBLink.test` | 5 (FACTS.md:308, the ledger's `:1246`) |
| | `Comparison.test` | 1, 2, 3, 5 |
| | `EqualityRung1.test` | 5 (tests-writing.md:73), 9 |
| | `Integer.test` | 1, 2, 3, 5 |
| | `IntConversionsRungW.test` | 5 (the ledger's `:828`), the skeptic's correction |
| | `IntegralOpsRungN.test` | 1 |
| | `LineConcatRung5.test` | 1, 9 |
| | `MaybeGetter.test` | 1, 3 (`SQCAP` in `MaybeTest9`) |
| | `MaybeRungM.test` | 1, 5 |
| | `NumeralFoldFloats.test`, `NumeralFoldIntegers.test` | 5 (FACTS.md:348, :351) |
| | `RR32EqualityRungVLink.test`, `XXXRR32EqualityRungV.test` | 1, 8, 9 |
| | `RR64FunctionsRungF.test` | 1, 2, 5: the gap of step 3 |
| | `TimingRungT.test` | 5, 9 |
| | `TryAtomicRungB.test` | 9 |

The 29 that move (31 before the skeptic's `50af132a61`): `A.B`, `Afm`, `Arrow`, `ArrowRTTI`, `Char`, `Char2`, `CompileMath`, `EqualityTest1`, `EqualityTest5`, `EqualityTest9` (with `EqualityTest9a.fsi` and `.fss`), `Funmet` (with `Funmet1` and `Funmet2`, api and component each), `Gt`, `IGO`, `LotsOfStaticParams`, `SimpleBounds`, `TO`, `ThrowTest1`, `ThrowTest2` (with `ThrowTest2a.fsi` and `.fss`), `TupleCast`, `TupleCastGeneric`, `U`, `U23`, `VarRefTests`, `VoidGenericTests`, `pfo`, `whileTest` of `other_compiler_tests/`; `HasRankRung2`, `Pattern`, `Test1` of `library_tests/`. The planner counted about 28 and 4.

### Before the move, and the move (step 2)

The 31 listed test files under the one library in one JVM at their old place, `OneLibraryComponents.test` first, with a private copy of the tree's `default_repository/caches-one` (which held no jar, so the fourteen compiled first):

    FORTRESS_LIBRARY=one ONE_JVM=1 FORTRESS_CACHES=<tree>/tmp/rung-tests-move-other/caches-before \
      explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh before ProjectFortress \
      one_library_tests/OneLibraryComponents.test other_compiler_tests/A.B.test ... library_tests/Test1.test
    # junit.sh before 2026-12-19T08:17:07Z; nproc 4; Intel(R) Xeon(R) Processor @ 2.30GHz; ... tree 2350a5d511
    Time: 413.733
    OK (199 tests)

199 = the fourteen compiles and 185 tests of the 31 files (by their keys, `tmp/rung-tests-move-other/junitcount.py`). No test dropped. Of the 31, 29 stay moved after the skeptic's `50af132a61` (171 of the 185 tests). Then `81aaeea8cc`: `git mv` of the 120 files, no line changed; none of the 31 has a `STATIC_TESTS_DIR` key; `grep -n -E '\b(CompilerSystem|CompilerBuiltin|CompilerLibrary|CompilerAlgebra|JavaString|ZZ32Vector|StringVector)\b'` over the moved programs and helpers prints nothing (exit 1).

### The four gaps (step 3)

Each gap's failure is the one probe X quotes (`failures-b8fccfd90d.tsv`); none is a reserved point.

**R-343, `compiler_tests/ExportVarRungX`.** It imports `ExportVarRungXApi` only (`ExportVarRungX.fss:4`); `XXXExportVarRungXFrozen.fss:4` imports the same api and `XXXExportVarRungXLinked.fss:4` imports `ExportVarRungXLibApi`, both expected failures that stay in `compiler_tests/` (clause 8; M1's folder). The compiled path looks a program's imports up in its own folder first (`ProjectFortress/src/com/sun/fortress/Shell.java:1186-1199`). A trial, the four helpers moved out for one run and put back:

    echo "Expected failure: with the helpers gone from compiler_tests, XXXExportVarRungXFrozen's compile and XXXExportVarRungXLinked's link fail otherwise than their keys name, each reported red (Did not satisfy ... / Saw wrong failure)"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh trial ProjectFortress/compiler_tests XXXExportVarRungXFrozen.test XXXExportVarRungXLinked.test
        Could not find an implementation for API ExportVarRungXApi on path
     Saw failure, but did not satisfy compile_err_contains; expected
    Cannot assign to immutable variable: ExportVarRungXApi.fixed
    Tests run: 2,  Failures: 1,  Errors: 0

(The Linked test stayed green, its key met by the missing api's own message.) So the gap is held in place (decision 1): `one_library_tests/XXXExportVarRungX.test`, `tests=../compiler_tests/ExportVarRungX`, `link`, `link_err_contains=Variable 'shared' not found.`

    echo "Expected failure: the link of ../compiler_tests/ExportVarRungX under the one library stops with 'Variable 'shared' not found.', and the harness reports it green as an expected failure (Saw expected failure, or OK Saw expected exception), OK (15 tests) with the library's fourteen compiles"
    FORTRESS_LIBRARY=one ONE_JVM=1 FORTRESS_CACHES=... junit.sh gap343 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXExportVarRungX.test
    ProjectFortress/compiler_tests/ExportVarRungX.fss:9:12-16:
        Variable 'shared' not found.
    File ExportVarRungX.fss has 3 errors.
     Saw expected failure
    OK (15 tests)

The first `XXX` test, red on a deliberate fix (`shared` renamed `sharedX` in `ExportVarRungX.fss`, `ExportVarRungXApi.fsi` and `.fss` for one run, then `git checkout`):

    echo "Expected failure (deliberate fix, one run): with the exported variable renamed off the library's shared, the link succeeds and the harness reports the XXX link test red: Missing expected failure, FAILURES!!! Tests run: 15, Failures: 1"
    ... junit.sh gap343fix ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXExportVarRungX.test
     Saw failure, but did not satisfy link_err_contains; expected
    1) ...ExportVarRungX(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. link
    Tests run: 15,  Failures: 1,  Errors: 0

The harness words an unmet key 'Saw failure, but did not satisfy' whether the command failed or not (`FileTests.java:396-416`, its line `:408`); by hand, with the same renaming, `fortress link one_library_tests/../compiler_tests/ExportVarRungX.fss` gave `rc=0` and `fortress run ExportVarRungX` printed `PASS`. Keys: before, `compiler_tests/ExportVarRungX.test` (`link`, `run`, `run_out_contains=PASS`, `run_out_does_not_contain=FAIL`), unchanged; after, that file and the new in-place test (`link`, `link_err_contains`). The compiler track keeps its two JUnit tests; the onelibrary track gains one.

**R-1000, `library_tests/RR64FunctionsRungF`**, moved as `one_library_tests/XXXRR64FunctionsRungF.fss` and `.test`, its `component` line renamed, no other line. Keys before: `tests=RR64FunctionsRungF`, `link`, `run`, `run_out_contains=PASS`; after: `tests=XXXRR64FunctionsRungF`, `link`, `link_err_contains=Could not check call to function round`, `run`, `run_err_contains=Could not load XXXRR64FunctionsRungF`, `run_out_does_not_contain=PASS` (decision 3). Two JUnit tests, as before.

    echo "Expected failure: under the one library the link of XXXRR64FunctionsRungF stops with 'Could not check call to function round' (R-1000), and its run with 'Could not load XXXRR64FunctionsRungF', exit 1; both reported as expected failures, OK (16 tests)"
    ... junit.sh gap1000 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXRR64FunctionsRungF.test
    ProjectFortress/one_library_tests/XXXRR64FunctionsRungF.fss:92:12-23:
        Could not check call to function round
    File XXXRR64FunctionsRungF.fss has 6 errors.
     Saw expected failure
    Could not load XXXRR64FunctionsRungF
    Saw expected failure (Exit code != 0)
    OK (16 tests)

All six errors are `round`, `:87-92`.

**R-661, `compiler_tests/XXXStridedRangeRungT`**, moved under its name, program unchanged. Keys before: `compile`, `compile_err_contains=(ZZ32, ZZ32)->Range is not applicable to an argument of type (Range, NaturalNumeral[\\1,10,3\\])` (R-514's prelude text); after: `compile`, `compile_err_contains=Could not check call to function seq`. One JUnit test, as before.

    echo "Expected failure: under the one library the compile of XXXStridedRangeRungT stops at seq(0:10:3), 'Could not check call to function seq' (R-661: ...); reported as an expected failure, OK (15 tests)"
    ... junit.sh gap661 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXStridedRangeRungT.test
    ProjectFortress/one_library_tests/XXXStridedRangeRungT.fss:8:14-18:
        Could not check call to function seq
        - Generator[\E\]->SequentialGenerator[\E\] is not applicable to an argument of type Range[\ZZ32\].
     Saw expected failure
    OK (15 tests)

R-514's text, no longer pinned by a gated test, still shows under the prelude: `cd ProjectFortress && FORTRESS_CACHES=<copy of caches> ../bin/fortress compile one_library_tests/XXXStridedRangeRungT.fss` printed 'Could not check call to operator :', '- (ZZ32, ZZ32)->Range is not applicable to an argument of type (Range, NaturalNumeral[\1,10,3\]).', 'File XXXStridedRangeRungT.fss has 1 error.', `rc=255`. No other test of the three prelude corpora writes a range `a:b:c` (a grep), so R-514's reproducer becomes `none` with that command in its notes.

**R-701, `compiler_tests/XXXVarargsContractUse`**, moved under its name, program unchanged. Keys before: `compile`, `compile_err_contains=The varargs parameter rest is used, whose type ImmutableArray[\\ZZ32,ZZ32\\] the libraries do not declare` (R-604's text); after: `compile`, `compile_exception_contains=Don't know how to compile this kind of FnDecl`, the form of R-701's reproducer. One JUnit test, as before.

    echo "Expected failure: under the one library the checker takes XXXVarargsContractUse's varargs parameter at the library's ImmutableArray, and the code generator stops at the function with a contract, 'Don't know how to compile this kind of FnDecl' (R-701); reported as an expected exception, OK (15 tests)"
    ... junit.sh gap701 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXVarargsContractUse.test
    . compile ProjectFortress/one_library_tests/XXXVarargsContractUse com.sun.fortress.exceptions.CompilerError:
     OK Saw expected exception
    OK (15 tests)

Every run of step 3 used `FORTRESS_LIBRARY=one ONE_JVM=1` and the private caches folder of step 2, each through `junit.sh` with `OneLibraryComponents.test` named first.

### Step 7's list (step 4)

A copy of the list holding the 110 `prelude` lines less the three that probe X saw fail, each marked `one`, run by the gate's driver:

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-tests-move-other/list107.tsv - tmp/rung-tests-move-other/s7 tmp/rung-tests-move-other/s7-out
    LISTED	107	PASS 107	FAIL 0	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=0

`tests/GenericBesidePlainTwoBounds.fss`, which run 1's rung U changed, passes (`s7-out/verdicts.tsv`: 'tests/GenericBesidePlainTwoBounds.fss one listed PASS'). `406df08da8` turns the 107 lines, each checked to be `prelude` before (the edit's script asserted it), paths and header unchanged: the list holds 433 `one` and 3 `prelude`.

### Step 7's three (step 5)

**R-1277**, `one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test` (`tests=../tests/FixedWidthOverflowRungB`, `compile`, `compile_err_contains=Ambiguous coercion in call to operator LSHIFT`):

    echo "Expected failure: under the one library the compile of ../tests/FixedWidthOverflowRungB stops, 2 errors, 'Ambiguous coercion in call to operator LSHIFT' at ZZ64 LSHIFT of a numeral (R-1277); reported as an expected failure, OK (15 tests)"
    ... junit.sh s7r1277 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXOneLibraryFixedWidthOverflowRungB.test
    ProjectFortress/tests/FixedWidthOverflowRungB.fss:48:13-16:
        Ambiguous coercion in call to operator LSHIFT: of the declarations applicable to an argument of type (ZZ64, NaturalNumeral[\2,10,31\]) only by coercion, none is more specific than every other: (ZZ64, ZZ64)->ZZ64; (ZZ, ZZ32)->ZZ.
    File FixedWidthOverflowRungB.fss has 2 errors.
     Saw expected failure
    OK (15 tests)

**R-747**, `one_library_tests/XXXOneLibraryEmptyLoop.test` (`tests=../tests/emptyLoop`, `compile`, `compile_err_contains=ZZ32->()->() is not applicable to any type of the form _->_`):

    echo "Expected failure: under the one library the compile of ../tests/emptyLoop stops, 6 errors, each 'ZZ32->()->() is not applicable to any type of the form _->_' at a for whose body ends in fail (R-747); reported as an expected failure, OK (15 tests)"
    ... junit.sh s7r747 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/XXXOneLibraryEmptyLoop.test
    ProjectFortress/tests/emptyLoop.fss:31:7-19:
        Could not check method invocation CompactFullRange[\ZZ32\].loop
        - ZZ32->()->() is not applicable to any type of the form _->_.
    File emptyLoop.fss has 6 errors.
     Saw expected failure
    OK (15 tests)

No file appeared beside the walk programs (`git status --short --ignored ProjectFortress/tests` printed nothing).

**R-1482**: the attempt, a plain link test and an `XXX` run test over `../tests/GenericMethodOverloadSetWalk` (the skill's run-time pair):

    echo "Expected failure: the plain link of ../tests/GenericMethodOverloadSetWalk passes under the one library; its XXX run dies with java.lang.ClassCastException at Statics.g(1, \"two\") (R-1482) and is reported as an expected failure, OK (16 tests), if the harness can run a program named in place; if it cannot, 'fortress run ../tests/GenericMethodOverloadSetWalk' prints 'Could not load', and the XXX test is red, 'Failed to satisfy run_err_contains'"
    ... junit.sh s7r1482 ProjectFortress one_library_tests/OneLibraryComponents.test one_library_tests/OneLibraryGenericMethodOverloadSetWalkLink.test one_library_tests/XXXOneLibraryGenericMethodOverloadSetWalk.test
    . link ProjectFortress/one_library_tests/../tests/GenericMethodOverloadSetWalk  OK (time = 5331ms)
    Could not load ...tests.GenericMethodOverloadSetWalk
    java.lang.ClassNotFoundException: ///tests/GenericMethodOverloadSetWalk
    Failed to satisfy run_err_contains; expected
    Tests run: 16,  Failures: 1,  Errors: 0

The harness's run passes the `tests=` name to `fortress run` (`FileTests.java:552-555`), so no file is written; both files were removed. The gap stands as probe X quotes it: after that link, `cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES=... ../bin/fortress run GenericMethodOverloadSetWalk` printed 'Caused by: java.lang.ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral?1,10,1?', `rc=1`. R-1482's note (`record.md`) says so.

### The counts

By each test file's keys (one JUnit test per command key and per run, per program; `FileTests.java:1193-1234`), on the base and on this rung's tree: `compiler_tests/` 2,103 to 2,101, `other_compiler_tests/` 263 to 105, `library_tests/` 86 to 71, `one_library_tests/` 250 to 428 (with the skeptic's `50af132a61`; 93, 69 and 442 before it). The four compiled tracks' sum, on the last gate's rows (`climb-batch-42/gate/summary.txt`: 2,146, 263, 86 and 250), goes from 2,745 to 2,748: the three in-place expected failures are new; every moved JUnit test is counted once in its new track. The gate's `COUNT SUMMED` line should show those rows, M1's moves beside them.

## Where the change belongs, and the precedent

A move of test files: `one_library_tests/` is the folder that the onelibrary track runs under the one library (`build.xml`'s `fastTrack` with `library="one"`; `OneLibraryJUTest.java`). The in-place form is fork X9's, and its precedent `OneLibraryComponents.test:2`, whose `tests=` names `../LibraryBuiltin/AnyType` and `../../Library/FortressLibrary`; the precedent search, `grep -rn 'tests=\.\./' ProjectFortress/*_tests/*.test` at the base, finds it and four tests of `compiler_tests/` that compile the prelude's own files in place (`CompilerBuiltinComponent.test:10` among them), and no test that names a test program of another folder. The keys follow the folder's precedents: `compile_exception_contains` for a code-generator wall (`XXXFunctionContractCodeGeneration.test:3`), `link_err_contains` for a link's static error (`XXXExportVarRungXLinked.test:3`). Step 7's list: the gate's own driver and the list's own rule (its header, `suite-compiled.tsv:1-14`).

## The specification

No sentence is made false: no Specification or Documentation file names a moved test or the list (the grep of the provenance), and the rung closes no row. For each row it changes, `grep -rn '~<row>' Specification --include=*.tex` prints one line, `Specification/appendices/changes.tex:6811`, "the code generator refuses a function with one (row~701)", still true: R-701 stands and its moved test shows it.

## The stages, the suites, the compiled suite

Every path the rung adds or changes is under `ProjectFortress/one_library_tests/`, `ProjectFortress/other_compiler_tests/`, `ProjectFortress/library_tests/`, `ProjectFortress/compiler_tests/` or `explorations/` (`git diff --name-only 2350a5d511 HEAD`; `git status --short` prints nothing), so neither the count stage nor the distance stage can move, and neither ran. No Java, Scala or library changed, so no whole suite ran (the gate runs the tracks); the onelibrary track, its summed count and step 7 judge the moved tests in place after the merge. The interpreter's suite on the compiled path (the brief's step 10): no change on the compiled path, and step 4 is this rung's run of the driver. The tests that the rung writes assert what the compiled checker judges, and each was run through the compiled harness.

## Old against new

No program ran under the base build's old code: the rung's tree has the base's code (it changed test files and a list only), so every run above is a run of the base's code, and the expected failures were seen on it. No timing was taken.

## The drift check's places

None: the rung's diff adds or widens no decision site of the five kinds (a representation, a mangled name, a dispatch arm, a rewrite of the class loader, a `builtinPrimitive` binding's code); it changes test files and a list's library column. For the skeptic's search: the list's column decides which library step 7 runs a program under, a decision `run.sh` reads from the list alone (`explorations/coordinator/tools/suite-compiled/run.sh:4-16`).

## Defects, and their homes

- R-343, R-1000, R-661, R-701 (the tracks' four) and R-1277, R-747 (step 7's): home 2 or 3 as their rows stand; each is now held by a gated one-library expected failure (`record.md`, findings 2 to 5). No new row.
- R-1482: home 3 as its row stands, with no gated test under the one library, since none can pass while it shows in place (the harness runs no program named by a path): its note gives the command and output.
- R-514: home 3, its reproducer `none` now, its notes the command that shows it under the prelude.
- No new defect of the language or the implementation was measured. The harness's run of a test that names a program by a path is a limit of `FileTests.TestTest`, recorded as a fact (`record.md`, "FACTS"), not a gap of the language.

## Open rows that cite the files the rung edits (fork X3, P-180)

Added by the skeptic. `python3 explorations/coordinator/tools/ledger.py find --open --all --cites <path>` for the old path of each file that the rung moves, deletes or edits (`git diff --name-status -M 2350a5d511 HEAD`), and for `explorations/compile-ladder/gate/suite-compiled.tsv`, prints two rows; every other path prints 'no row holds every word and cites ...':

    == ProjectFortress/library_tests/RR64FunctionsRungF.fss
    330 | NEGATIVE-VERIFIED | library gap vs spec (library) | the float types' `floor` and `ceiling` return a float ...
    == ProjectFortress/compiler_tests/XXXStridedRangeRungT.fss
    514 | NEGATIVE-VERIFIED | library gap vs spec (prelude) | the compiled path has no strided range: `seq(0:10:3)` is refused ...

Both stay open: the rung moves their tests and fixes no row; `record.md` gives each row's new line with its moved path (R-330) or its reproducer `none` (R-514).

## Points to report

- The list of each corpus: `other_compiler_tests/` 39 test files, 26 move; kept by each clause 1: 5, 3: 3, 4: 1, 5: 5, 7: 1, 9: 1. `library_tests/` 23, 3 move; kept by each clause 1: 10, 2: 3, 3: 3, 5: 15, 8: 2, 9: 8 ("The lists", with the skeptic's correction of clause 5's pattern).
- The listed tests under the one library before the move: `OK (199 tests)`, no test dropped ("Before the move").
- The four gaps: old and new names, keys before and after, expected failures echoed and seen ("The four gaps"); `ExportVarRungX` stays where it is (decision 1).
- Step 7's 107 lines turned, the driver's `LISTED 107 PASS 107` ("Step 7's list").
- Step 7's three: R-1277's and R-747's expected failures as made; R-1482's failing attempt and why ("Step 7's three").
- The drift check's places: none ("The drift check's places").
- The rows' whole new lines and notes: `record.md`, each linted with `ledger.py check --rows`.
- The files moved or edited, for STAGE_BLIND: the 111 moved files (`ProjectFortress/other_compiler_tests/` to `one_library_tests/`, 103; `ProjectFortress/library_tests/` to `one_library_tests/`, 8; 120 before the skeptic's `50af132a61`); `ProjectFortress/library_tests/RR64FunctionsRungF.fss` and `.test` to `one_library_tests/XXXRR64FunctionsRungF.fss` and `.test`; `ProjectFortress/compiler_tests/XXXStridedRangeRungT.fss` and `.test` and `XXXVarargsContractUse.fss` and `.test` to `one_library_tests/`; new `one_library_tests/XXXExportVarRungX.test`, `XXXOneLibraryFixedWidthOverflowRungB.test`, `XXXOneLibraryEmptyLoop.test`; `explorations/compile-ladder/gate/suite-compiled.tsv`; this report and `record.md`.

## Decisions

1. **`compiler_tests/ExportVarRungX` stays where it is, held by an in-place expected failure.** The section asked it moved whole with `ExportVarRungXApi.fsi` and `.fss`, `ExportVarRungXLib.fss` and `ExportVarRungXLibApi.fsi`; the program imports only the first api, which `XXXExportVarRungXFrozen` also imports, and the trial shows that test red when the helpers go. The move's rule, clause 6, keeps a test whose helper a test that stays imports; fork X9 gives the form for a gap whose program stays. Ways not taken: the move as listed, which turns `XXXExportVarRungXFrozen` red in the compiler track; moving the two `XXX` tests with it, which widens the rung into `compiler_tests/` expected failures that clause 8 leaves for a rung that reads them against their rows; a copy of the api, which clause 7 forbids; leaving the gap with no one-library test, where the section's check asks each gap's failure seen. Reversible: the later move rung moves the six files and the two `XXX` tests together and deletes the in-place file.
2. **R-1482 gets no file.** The section's own rule (fork X9: where the harness cannot link and run a program so named, no file). Way not taken: the plain link test alone, which holds no failure.
3. **`XXXRR64FunctionsRungF`'s run keys.** `run_out_contains=PASS` cannot be met by a run that fails, and a run test with no run_out check demands PASS (`FileTests.java:278-283`), so it became `run_out_does_not_contain=PASS`, beside the failure the one library gives, `run_err_contains=Could not load XXXRR64FunctionsRungF` (`MainWrapper.java:121` prints it on stderr). Ways not taken: the skill's `REACHED` form, which needs a line of the program changed, where the section changes only keys; a second `.test` file, which changes the JUnit count the section keeps.
4. **R-661's reproducer is its moved test.** The section asked R-661's notes name it; its reproducer was `none` and a gated test now shows its gap, which the template's reproducer cell names. Way not taken: a note only, with the reproducer `none` beside a gated test.
5. **The step 7 tests' names**: `XXXOneLibraryFixedWidthOverflowRungB` and `XXXOneLibraryEmptyLoop`, the section's `XXXOneLibrary<Name>` with `emptyLoop` capitalised after the prefix. Way not taken: `XXXOneLibraryemptyLoop`.
6. **The rows too long for a note are given whole** (R-1000, R-661, R-701, R-747), each cut where a measurement's history stood (R-1000: climb batch 36b's step 7 citations; R-661: the `SUFFIX_SUM` history; R-701: the `where` clause sentence shortened; R-747: `strToInt`'s citation). Way not taken: notes past the 700-character limit, which `ledger.py` refuses.
7. **Clause 5's bare words** (nine stems read as words of the language or of prose, "The lists"). Way not taken: every bare-word hit counted, which keeps `Arrow`, `Char`, `Go`, `TO`, `U` and `Pattern` for prose that names no file.

## For the curator

Nothing: the decisions above follow the move's rule, fork X9 and the template.

## Appendix: the list script

`tmp/rung-tests-move-other/movelist.py`, as run:

```python
#!/usr/bin/env python3
"""movelist.py: the move's rule (CLIMB-BATCH-42.md, "The move's rule, for M1 and M2") applied to
ProjectFortress/other_compiler_tests and ProjectFortress/library_tests. Run from the tree's root.
Prints, per folder, each test file's verdict (MOVE or the clauses that keep it), the counts, and writes
tmp/rung-tests-move-other/list-<folder>.txt (the test files that move) and moves-<folder>.txt (every file that moves)."""
import os, re, sys, subprocess, glob
PF = 'ProjectFortress'
OUT = 'tmp/rung-tests-move-other'
FOLDERS = ['other_compiler_tests', 'library_tests']
ALL3 = ['compiler_tests', 'other_compiler_tests', 'library_tests']

def tests_names(path):
    raw = open(path, errors='replace').read().split('\n')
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
    return names or [os.path.basename(path)[:-5]]

# probe X's classes: program -> class, for the two tracks of these folders
classes = {}
for l in open('explorations/perf-probes/switchover-inventory/probe-x/classes-b8fccfd90d.tsv', errors='replace'):
    c = l.rstrip('\n').split('\t')
    if len(c) >= 3 and c[1] in ('one-other', 'one-library'):
        classes[(c[1], c[0])] = c[2]
TRACK = {'other_compiler_tests': 'one-other', 'library_tests': 'one-library'}

# clause 2: the files a rung of batch 42 edits, renames or adds, in these folders, by the batch record
run1 = subprocess.run(['git', 'diff', '--name-only', 'cc98657cc4', 'a2c2e06c74', '--',
                       PF + '/other_compiler_tests', PF + '/library_tests'], capture_output=True, text=True).stdout.split()
TOUCHED_STEMS = {
    'library_tests': {
        # R-348's seven programs of library_tests (B), with Integer.test, which names four of them
        'Integer3', 'Integer4', 'NN32', 'NN64', 'ZZ', 'ShiftTest2', 'AverageTest', 'Integer',
        # the harvest's (items 663, 664, 666)
        'ShiftTest',
        # S's files
        'Comparison', 'ComparisonTest1', 'ComparisonTest2',
        # M2's gap, moved in step 3
        'RR64FunctionsRungF',
    },
    'other_compiler_tests': set(),
}
for p in run1:
    d, f = p.split('/')[-2], p.split('/')[-1]
    TOUCHED_STEMS.setdefault(d, set()).add(f.rsplit('.', 1)[0])

# clause 3: operators
OPS = ['SQCAP', 'SYMMETRIC_PARTIAL', 'BOXPLUS', 'BOXMINUS', 'BOXDOT', 'BOXTIMES', 'BOXCROSS',
       'DOTPLUS', 'DOTMINUS', 'DOTTIMES', 'DOTCROSS']
GLYPHS = ['\u229e', '\u229f', '\u22a0', '\u22a1', '\u2214', '\u2238', '\u2a30', '\u2293']
OPS_RE = re.compile(r'\b(' + '|'.join(OPS) + r')\b|[' + ''.join(GLYPHS) + ']')

# clause 4: the gate's concurrency programs
ATOMIC = set('atomic0 atomic1 atomic2 atomic3 atomic4 atomic5 atomic6 nestedTransactions0 nestedTransactions1 nestedTransactions2'.split()) | \
    set('AtomicTopLevelObjectVar AtomicTopLevelVar MutableTopLevelVarInLoop FirstLoadThreadsRungG AlsoArmThrowsJoinsCompiled CallArgumentsForkCompiled AtomicOwnWriteNestedCompiled AtomicNestedSameBodyCompiled NestedAtomicAbortCompiled AtomicNestedViewCompiled AtomicSharedReadsCompiled AtomicThrowRevertsCompiled AtomicExprCompiled AtomicFieldCompiled'.split())

# clause 5: the record's files and the skills
REC = ['explorations/coordinator/FACTS.md', 'explorations/coordinator/POSITIONS.md', 'explorations/fortress-gap-ledger.md',
       'explorations/coordinator/PLAN.md', 'explorations/coordinator/review-queue.md', 'explorations/coordinator/BOOT.md',
       'explorations/coordinator/HELD.md', 'explorations/representation-design/00-rungs.md'] + \
      sorted(glob.glob('.claude/skills/**/*', recursive=True))
REC = [r for r in REC if os.path.isfile(r)]
rec_text = {r: open(r, errors='replace').read().split('\n') for r in REC}
# Stems that are words of the language or of English: a bare hit names a type, a Java class or a word, not the
# file (each hit read: Arrow, Char and Boolean are type names; ArrowRTTI the run time's Java class, in
# `ArrowRTTI.className()`; Go, TO, Pattern words of prose or of S*Pattern; U a type variable; U1 a set in
# `T ∩ (U1 ∪ ... ∪ Un)` and the label of a discrepancy of outline.md), so only a hit with
# its folder or its extension counts for these.
COMMON = {'Arrow', 'ArrowRTTI', 'Char', 'Go', 'TO', 'U', 'U1', 'Boolean', 'Pattern'}
def cites(stem, folder):
    """lines of the record or the skills that name the file: Stem.test/.fss/.fsi, folder/Stem, or `Stem` as a whole word"""
    pat = re.compile(r'(?<![\w./-])(?:' + re.escape(folder) + r'/)?' + re.escape(stem) + r'(?:\.(?:test|fss|fsi))?(?![\w-])')
    hits = []
    for r, ls in rec_text.items():
        for i, l in enumerate(ls, 1):
            for m in pat.finditer(l):
                if stem in COMMON and m.group(0) == stem: continue
                hits.append((r, i, m.group(0)))
    return hits

# clause 9: the prelude's names
PRELUDE_RE = re.compile(r'\b(CompilerSystem|CompilerBuiltin|CompilerLibrary|CompilerAlgebra|JavaString|ZZ32Vector|StringVector)\b')

IMPORT_RE = re.compile(r'^\s*(?:import|export)\s+(?!java\b)(?:api\s+)?(.*)$')
def imports_from_folder(folder, files):
    """the folder's own .fsi/.fss files that the given files import or export, transitively, with each api's component"""
    stems = {os.path.basename(f).rsplit('.', 1)[0] for f in os.listdir(os.path.join(PF, folder))}
    seen, todo = set(), list(files)
    while todo:
        f = todo.pop()
        p = os.path.join(PF, folder, f)
        if not os.path.exists(p): continue
        for l in open(p, errors='replace'):
            m = IMPORT_RE.match(l)
            if not m: continue
            for tok in re.findall(r'[A-Za-z_][\w.]*', m.group(1)):
                for cand in (tok, tok.split('.')[0]):
                    if cand in stems:
                        for ext in ('.fsi', '.fss'):
                            g = cand + ext
                            if os.path.exists(os.path.join(PF, folder, g)) and g not in seen and g not in files:
                                seen.add(g); todo.append(g)
    return seen

other_names = {}
for d in ALL3 + ['one_library_tests']:
    other_names[d] = set(os.listdir(os.path.join(PF, d)))

for folder in FOLDERS:
    fdir = os.path.join(PF, folder)
    tests = sorted(f for f in os.listdir(fdir) if f.endswith('.test'))
    info = {}
    for t in tests:
        names = tests_names(os.path.join(fdir, t))
        progs = [n.rsplit('/', 1)[-1] + '.fss' for n in names]
        helpers = imports_from_folder(folder, progs)
        info[t] = (names, progs, helpers)
    # which tests use each helper
    users = {}
    for t, (names, progs, helpers) in info.items():
        for h in set(helpers) | set(progs):
            users.setdefault(h, set()).add(t)
    verdict = {}
    for t, (names, progs, helpers) in info.items():
        stem = t[:-5]
        files = [t] + progs + sorted(helpers)
        reasons = []
        # 1: probe X classed every program passing (no class, or (f))
        bad = [p[:-4] + '=' + classes[(TRACK[folder], p[:-4])] for p in progs
               if (TRACK[folder], p[:-4]) in classes and classes[(TRACK[folder], p[:-4])] != 'f']
        if bad: reasons.append('1:' + ','.join(bad))
        # 2
        st = {f.rsplit('.', 1)[0] for f in files}
        hit2 = sorted(st & TOUCHED_STEMS.get(folder, set()))
        if hit2: reasons.append('2:' + ','.join(hit2))
        # 3
        hit3 = []
        for f in progs + sorted(helpers):
            p = os.path.join(fdir, f)
            if os.path.exists(p):
                for m in OPS_RE.finditer(open(p, errors='replace').read()):
                    hit3.append(f + ':' + m.group(0))
        if hit3: reasons.append('3:' + ','.join(sorted(set(hit3))))
        # 4
        hit4 = sorted({p[:-4] for p in progs} & ATOMIC)
        if hit4: reasons.append('4:' + ','.join(hit4))
        # 5
        hit5 = []
        for f in files:
            for (r, i, w) in cites(f.rsplit('.', 1)[0], folder):
                hit5.append('%s@%s:%d' % (w, r, i))
        if hit5: reasons.append('5:' + ';'.join(hit5[:6]) + (' (+%d)' % (len(hit5) - 6) if len(hit5) > 6 else ''))
        # 6: helpers shared with a test file that stays is decided after the first pass
        # 7
        hit7 = []
        for f in files:
            for d in ALL3 + ['one_library_tests']:
                if d != folder and f in other_names[d]:
                    hit7.append(d + '/' + f)
        if hit7: reasons.append('7:' + ','.join(hit7))
        # 8
        if t.startswith('XXX') or any(n.rsplit('/', 1)[-1].startswith('XXX') for n in names):
            reasons.append('8:expected failure')
        # 9
        hit9 = []
        for f in progs + sorted(helpers):
            p = os.path.join(fdir, f)
            if os.path.exists(p):
                for m in PRELUDE_RE.finditer(open(p, errors='replace').read()):
                    hit9.append(f + ':' + m.group(1))
        if hit9: reasons.append('9:' + ','.join(sorted(set(hit9))))
        missing = [p for p in progs if not os.path.exists(os.path.join(fdir, p))]
        if missing: reasons.append('missing:' + ','.join(missing))
        verdict[t] = reasons
    # 6: iterate: a test whose helper (or program) is used by a test that stays, stays
    changed = True
    while changed:
        changed = False
        for t, (names, progs, helpers) in info.items():
            if verdict[t]: continue
            for h in set(helpers) | set(progs):
                others = [u for u in users[h] if u != t and verdict[u]]
                if others:
                    verdict[t].append('6:%s shared with %s' % (h, ','.join(sorted(others))))
                    changed = True
                    break
    moving = [t for t in tests if not verdict[t]]
    print('== %s: %d test files, %d move' % (folder, len(tests), len(moving)))
    for t in tests:
        print('%s\t%s' % (t, 'MOVE' if not verdict[t] else ' | '.join(verdict[t])))
    # counts: by each clause (a file can be kept by several), and by its first clause in the rule's order
    by, first = {}, {}
    for t in tests:
        cl = [r.split(':', 1)[0] for r in verdict[t]]
        for c in set(cl): by[c] = by.get(c, 0) + 1
        if cl: first[min(cl, key=lambda c: (len(c), c))] = first.get(min(cl, key=lambda c: (len(c), c)), 0) + 1
    print('kept, by each clause:', dict(sorted(by.items())))
    print('kept, by its first clause:', dict(sorted(first.items())))
    with open(os.path.join(OUT, 'list-%s.txt' % folder), 'w') as fo:
        for t in moving: fo.write(t + '\n')
    allfiles = set()
    for t in moving:
        names, progs, helpers = info[t]
        allfiles |= {t} | set(progs) | set(helpers)
    with open(os.path.join(OUT, 'moves-%s.txt' % folder), 'w') as fo:
        for f in sorted(allfiles): fo.write(f + '\n')
    print('files that move: %d' % len(allfiles))
```
