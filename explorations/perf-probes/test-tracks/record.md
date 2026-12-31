<!-- What the three rungs of the probe test-tracks change in the record: rows, facts, the plan, the skills. For whoever writes the record of the batch that takes them. Beside REPORT.md. -->

# The record after the tracks have turned

Each part says which rung makes it true: G (the failures that are gone), T (the tracks turn), H (the harness).

## Rows that end

| row | rung | its test |
|---|---|---|
| R-1153, a misspelt key of a `.test` file passes unseen | H | `ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTestsJUTest.java` |
| R-1560, a program that the `tests` key names by a path is not run | H | `ProjectFortress/one_library_tests/ProgramNamedByPath.test` |

R-1153's "No `.test` file of the tree uses an unknown check key today" was not so: `AfterTypeChecking`, `Comprehensions1` and `XXX7h` held lines that nothing read (REPORT.md, rung H).

## Rows whose reproducer goes, and whose gap stays the prelude's (G)

The program passes on the one library and under walk, and is a plain test of the one library now. The gap is the prelude's alone, so the row stays open until the prelude goes. Its reproducer becomes `none`, and its note names the plain test, `ProjectFortress/one_library_tests/<name>.test`:

| row | the plain tests |
|---|---|
| R-76 | `JuxtConcatRungS` |
| R-321 | `FortToStringRungS` |
| R-349 | `ZZNarrowRungP` |
| R-383 | `ShiftDeclRungI` |
| R-441 | `IntegerPowerContractCompiled` |
| R-442 | `InferPromoteNN32`, `MaxNN32IntoZZ64RungM`, `NNGcdLcmRungP`, `NNShiftRungP` |
| R-453 | `SeqMidpointRungO` |
| R-463 | `IfGeneratorClause`, `WhileGeneratorClause` |
| R-479 | `RangeInRungJ` |
| R-481 | `RangeEqRungJ` |
| R-523 | `PowZZ32CompiledRungE` |
| R-524 | `PowNN32CompiledRungE` |
| R-525 | `PowNN64CompiledRungE` |
| R-528 | `NumeralEqualsRR32Compiled`, `RR32EqualityRungV` |
| R-604 | `VarargsBodyIterates`, `VarargsFunctionExpressionUse` |
| R-965 | `CharacterBeforeStringConcatenationCompiled` |
| R-1059 | `NumeralNotEqualsFloatCompiled` |
| R-1208 | `SeqHashBoundsRungO` |

R-624 is FIXED; its note cites the prelude's refusals, `XXXVarargsCodeGeneration` and `XXXVarargsMethodCodeGeneration`, which are `VarargsCodeGeneration` and `VarargsMethodCodeGeneration` of `one_library_tests/` now.

## Rows whose test is in another folder or reads otherwise (T)

- R-408: `ProjectFortress/prelude_tests/XXXVecCtorLoad.test`. R-1739, R-1759: `ProjectFortress/prelude_tests/ComponentOfUnreadLibraryName.test`. R-886: `ProjectFortress/prelude_tests/XXXNativeHelperOwnCharCompiled.test`, and `ProjectFortress/one_library_tests/XXXNativeHelperOwnCharOneLibrary.test`, which stays when the prelude goes.
- R-1799 (H): its reproducer is `ProjectFortress/compiler_tests/XXX6an.test`, and `XXX6m.test`: each says `compile_out_equals=`, which nothing checked, and pins today's output until the row is mended. With that the source is the team's, no longer silent.
- R-1850: its reproducer reads the one library after T and shows the gap itself: it prints REACHED and stops at the call. So "The compiler's prelude declares no such name, so the test's own compile stops" goes, and a repair turns the test back into a refusal at the compile.
- R-343: its test `one_library_tests/XXXExportVarRungX.test` has its program beside it, `one_library_tests/XXXExportVarRungX.fss` with `XXXExportVarRungXApi`. The note's "links `compiler_tests/ExportVarRungX` in place" and "the prelude has no `shared`, and the program passes there" go: `compiler_tests/ExportVarRungX` exports `held` now, and passes on the one library.
- R-344: "safe only while the compiler prelude has none: closing this row breaks it" goes with that name.
- R-462: "no compiled test holds it" is false: the team's `ComparisonTest2` holds the prelude's half, in `prelude_tests/Comparison.test` now. "Which governs is undecided" ends with REPORT.md, "R-462": the prelude's total order is the team's later decision, so by P-37 the one library takes it. `library bug (library)` fits then; the row names what the rung changes: `Library/FortressLibrary.fss`, `trait TotalComparison`, and `tests/ExclusionRemainderRungH.fss:45, :51`.
- R-747 has a second program, `library_tests/MaybeRungM.fss`, which writes `fail[\()\]` as the last expression of a loop for its sake.
- R-1471, FIXED: its test `DrandomAtomicRetryCompiled` holds the sums that a loop of the one library draws, 2011389 and 990396, the numbers that `tests/DrandomAtomicRetry.fss` calls `compiledDraws`.
- R-144: the team's `Compiled4` holds such a call too, `strToInt(args[0])!`, so it needs parentheses when the compiled path refuses it.
- R-1769: `XXXNumeralJoinAtOverloadedFunction.fss` has `NN32` where it had `RR64`. The gap stands on both libraries at `NN32`; at `RR64` the one library's coercion of a `ZZ32` settles the tie.

## Facts

- F-120: `ExportVarRungX` keeps its place and its claim; no change.
- F-173: `compiler_tests/XXXInferPromoteNN32` is `one_library_tests/InferPromoteNN32`. With it the sentence "The compiled path departs from the chapter where its prelude lacks the coercion of `NN32` into `ZZ64`" has no test any more; it holds of the prelude.
- F-183: `compiler_tests/XXXVecCtorLoad` is in `prelude_tests/`. F-106 and F-666: so is `JavaImportArrayCompiled`; F-642 and F-666: so are `XXXNativeHelperOwnCharCompiled` and `ComponentOfUnreadLibraryName`.
- F-263: `compiler_tests/XXXIntegerPowerContractCompiled` is `one_library_tests/IntegerPowerContractCompiled`, a plain test: "The compiled path's own library does not follow these rules" holds of the prelude alone.
- F-293: "compiled tests import it by name" and the 28 programs are false after T: one program of the test folders imports `CompilerSystem`, `other_compiler_tests/Compiled2PreTest3.fss`, which no test reaches, and `ProjectFortress/hello.fss` beside it. The others import `System`.
- F-331: `compiler_tests/XXXZZNarrowRungP` is `one_library_tests/ZZNarrowRungP`. F-390: the prelude's two refusals are the plain tests above, so no test shows the prelude's 'Can't compile VarArgs yet'.
- F-496, F-522: measured the tracks before they turned; history now. What holds: each of the 1,419 `.test` files passes on the one library, moved to it, or is one of the 11 that went to `prelude_tests/` (`table.tsv`), but for 14 that only linked a program.
- F-565: the first sentence stands, but the folder is no longer the one place of the one library's tests: `compiler_tests/`, `parser_tests/`, `library_tests/` and `other_compiler_tests/` compile against it too.
- F-566 is false after rung H: a test file of `one_library_tests/` compiles, links and runs a program of another folder. The first `link` of a program there still puts its jar under its bare name into the track's caches, so two programs of one name in one track still meet.
- F-567: "`library_tests/Comparison.test` runs `ComparisonTest2` alone": in `prelude_tests/` now.
- New, for a fact, if one is wanted: **The compiled tests read the one library; `prelude_tests/` alone reads the prelude.** `CompiledSuite` (`tests/unit_tests/`) makes the suite of each track, and refuses to run it under the other library. A run of a program against the one library takes about 1.6 s, against the prelude about 0.5 s (the same 49 programs, REPORT.md, "The time of testFast").

## The plan, the decisions, the held list

- PLAN.md `:80` names `XXXShiftDeclRungI`, `:92` `XXXNumeralEqualsRR32Compiled` and `XXXNumeralNotEqualsFloatCompiled`: plain tests of `one_library_tests/` without `XXX`.
- PLAN.md `:114`, the settled fixes "for the tests' move's next rung": T ends them, since the tests that stayed for a citation read the one library where they are, and `R-1560`'s fix is H. Left of them: `Compiled5.ax.A1.fss`, which no test names. `:194`, "The tests' move, its next rungs": T is the turn that it plans.
- PLAN.md `:89`, "each changed line of a team test a point to report": REPORT.md, section 3, "The team's tests".
- `coordinator/tools/orientation/regression/key.md:126`, `:130` cite `XXXZZNarrowRungP`: `one_library_tests/ZZNarrowRungP`.
- PLAN.md `:261` (item 663, the shifts): the tests that hang on it are `prelude_tests/Shift.test` with `ShiftTest` and `ShiftTest2`.
- P-38 and P-161 cite `XXXShiftDeclRungI` and `XXXZZNarrowRungP` as the prelude's gaps. The decisions stand; the names are the plain tests'.

## Sentences of the skills

`tests-running.md`:

- `:11`, "in five tracks, four at once": six.
- `:13` to `:17`, the list. The compiler, library, othercompiler and onelibrary tracks read the one library, each compiling its fourteen components first; new: "prelude: `PreludeJUTest` over `prelude_tests/`, against the compiler's prelude"; misc leaves `PreludeJUTest` out too.
- `:48`, "`CompilerJUTest` and `LibraryJUTest` keep their caches folder": each class of the compiled tracks does.
- `:117`, "They link with the library's jars in the tree's `default_repository/caches` … run the library order first": they link with those of `default_repository/caches-one`, and `junit.sh` chooses the library by the folder: the prelude for `prelude_tests/`, else the one library. A `FORTRESS_LIBRARY` that is set wins, but for `prelude_tests/`.
- `:131` to `:133`, the same list without the script: `FORTRESS_LIBRARY=one` before `../bin/fortress junit`. Without it the command runs the tests against the prelude and says nothing of it: `CompiledSuite` guards ant's tracks alone.
- `:141`: `NightlyCompilerJUTest` "repeats the compiler track": under `testOnly` it stops, since no one selected the one library, as `CompilerJUTest` does.
- `:145` to `:149`: `ant testQuick` runs four tracks; new: `ant testPrelude`, and `ant testCodegen`, the compiler track alone.

`tests-writing.md`:

- `:16`, "One of the five folders": six, with `prelude_tests/`.
- `:89`, "`library_tests/`: the compiler's library. A test of the interpreter's library is an interpreter test": `library_tests/` tests the one library compiled.
- `:91`, `:92`, where a new test goes: `compiler_tests/` holds the tests of the checker and the code generator, and a new one is written against the one library. `one_library_tests/` keeps what tests that library's bindings and components. No new test goes into `prelude_tests/`.
- `:92`, a program of another folder named by a path is linked but not run: it runs (rung H).
- `:212`, "A program compiled against the compiler's prelude needs 18, as `0#18`": holds of no test any more.
- Where the keys stand: a key that nothing reads is a failing test that names it (rung H).
- A failing `assert` prints the string that it compares by its class, as `J5/0:text =/= …`, so a key on such a line is a `_WImatches`: `run_err_WImatches=(?s).*shape =/= \\S*any.*`.

`compiler.md` `:271`, "To test a binding of the one library, put the test in `one_library_tests/`, whose tests compile against the one library": every compiled test does; a helper's string parameter is declared `FlatString`, as `NativeHelperFamilyStringCompiled.fss` does with its function `flat`.

`gate.md` `:51`, the atomic runs: "They need the library's jars in the tree's caches": in `caches-one`.

`build-and-caches.md`, what compiled tests need after an edit: they read `caches-one`, so `library-build.sh` where it says the library order.

- `:65` and `:68`, the table's last column, "the library order": `library-build.sh`. `:67` and `:70`: an edit of a file of the one library's fourteen components needs `library-build.sh` for compiled tests, with no "with `FORTRESS_LIBRARY=one`" before it.
- `:95`, "Compiled tests need the library order instead of `link`, since `link` compiles CompilerSystem only for a program that imports it": they need `library-build.sh`; the tests of `prelude_tests/` alone need the library order.
- `:133`, "For compiled tests, run the library order": `library-build.sh`.

`worktrees.md` `:60`, a compiled test seen to fail on the old code: `FORTRESS_LIBRARY=one $OLD <base-build> <worktree>/tmp/old-caches-one junit ...`. Without it the old code runs the test against the prelude, where it can fail for a name that only the one library has, and look like the failure that was wanted.

`library.md`: nothing of it names a folder of tests.

## Pieces of the team's

None is deleted. `NightlyCompilerJUTest`, which ran the compiler tests in the interpreter's nightly without a cache of their own, is called by no target any more. Its idea, that the two do not disturb each other's caches, lives in `fastTrack`, which gives each track a caches folder; `testCruiseControl` runs the compiled tests through `testQuick`.
