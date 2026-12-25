# The rest of the tests' move onto the one library: what each of the 1,235 test files takes

<!-- Probe for climb batch 46's planning, 2026-12-25, on `a67d6e4a2a` (its ProjectFortress/ and Library/ are 4b11603bae's, climb batch 45's base). Asked by CLIMB-BATCH-42.md, section 5, "The tests' move, its next rungs", and fork X35. It answers: what moves as it stands, which line changes elsewhere, which expected failures stand, and what then stands before the prelude's deletion. The table of all files is table.tsv beside this file; tests-move.py writes it. -->

The prelude is the compiler's own library, which goes at the switch-over; the one library is the interpreter's. An expected failure is an `XXX` test file.

## In short

- **1,235 test files run against the prelude today** (2,007 JUnit cases): 1,160 in `compiler_tests/`, 43 in `parser_tests/`, 19 in `library_tests/`, 13 in `other_compiler_tests/`. Since 19 December `compiler_tests/` has grown from 1,057 to 1,160: each batch puts its new tests there.
- **960 stand under the one library as they are written.** 90 need a changed line or expected text, 5 of them because the program now fails in another place. 40 belong to 26 programs whose expected failure is gone. 7 test the prelude itself. One waits for a decision (R-462), and one is R-343's program, whose failure a test of the one library already holds. The other 136 are newer than F-522's run and have not been tried; about five of them should fail.
- **Most expected failures need no reading against a row.** Of the 605 in `compiler_tests/`, 433 are named by no open row: they assert a refusal that is right.
- **My proposal: turn the tracks, not the files.** Two rungs, both able to ride one run: the compiler's three test tracks read the one library, with the lines that this asks changed (rung T), and the 26 expected failures that are gone become plain tests (rung G). About 1,190 test files then stay where they are, and no citation of theirs changes. Moving the files with `git mv` takes two rungs too, but one of these rewrites about 700 lines of the record, and new tests go on landing on the wrong side.
- **What the runs cover.** The verdicts are F-522's, on `b8fccfd90d` of 14 December, joined with 20 test files run here. The batch and other work held the machine, and my JVM, at the lowest priority as the skill asks, got about one second of processor time a minute. The changed lines of `evidence/respell.patch` have not been run.

## 1. What each test file takes

`python3 tests-move.py` prints these counts and writes `table.tsv`: one line a test file, with its class, the change, its rows, and each line of the record that names it by its path.

| what the move takes | plain | `XXX` | all |
|---|---|---|---|
| nothing in the file: it passes as written | 436 | | 436 |
| nothing in the file: the refusal that it asserts stands | | 430 | 430 |
| nothing in the file: the gap that it holds stands | | 94 | 94 |
| the file is renamed as R-343's expected failure (`ExportVarRungX`) | 1 | | 1 |
| a line of the program, or the expected text, changes | 63 | 22 | 85 |
| it fails for another reason than the test pins | | 5 | 5 |
| the failure is gone | 14 | 26 | 40 |
| it tests the prelude itself and goes with it | 5 | 2 | 7 |
| a decision comes first | 1 | | 1 |
| newer than F-522's run, not tried | 68 | 68 | 136 |
| **all** | **588** | **647** | **1,235** |

**Citations.** 777 of the 1,235 are named by their path in a text that describes the tree as it is now: the gap ledger, FACTS, PLAN, the review queue, the skills, the specification's `changes.tex`, `bin/BytecodeOptimizeCompilerTests`, the tools and maps. I count a line only where it names the folder. A bare test name resolves in every test folder (`explorations/coordinator/tools/ledger.py:527`), so it survives a move. This is narrower than the reading of climb batch 42b's rung M1, which also counted a bare `X.fss`.

### 1.1 The expected failures

**A compile-time one pins its message, so a pass is the answer to "same reason".** Each of the 581 such test files has a key on the message, and for 264 the key is the whole text. In F-522's run 490 of them met their key under the one library; the others are not tried, or stand in this section and the next. About 25 keys are so general that another error could meet them, such as 'should be a subtype of the', 'does not define all declarations' or 'File ... has 3 errors.'; the rung that turns them compares their whole output once.

**A run-time one often pins only that it got as far as `REACHED`.** 34 run-time gaps stand, 27 of them with no key on the message. Five were run here, and each fails with the message of its row under the one library too: R-1084, R-1035, R-322, R-764 and R-763. By their rows, all 34 are gaps of the code generator, the dispatch or the class loader, not of a library. So I expect the same of the other 29, and rung T sees it.

**Gone, 26 programs.** Their rows say so themselves, most in the words "closes at the switch-over": R-76, R-321, R-349, R-383, R-441, R-442 (four tests), R-453, R-463 (two), R-479, R-481, R-523, R-524, R-525, R-528 (two), R-604 (two), R-965, R-1059, R-1208, and two of the fixed R-624.

**Failing in another place, 5.**

- `XXXNativeHelperLocalFunctionCompiled` (R-865) and `XXXNativeHelperVarargsCompiled` (R-849) pin 'Variable builtinPrimitive is not defined'. The one library declares that name, so the program compiles and fails when it runs. The gaps stand, as R-849's notes say. Each becomes a link test and a run-time expected failure.
- `XXXNativeHelperOutsidePackageCompiled` pins the same message for a helper outside `nativeHelpers`. No rule of the compiler makes that refusal, only the missing name. It goes with R-849's repair.
- `XXXVarargsParamNotItsElement` is refused as it should be, with the better message 'Function body has type ImmutableArray[\String,ZZ32\], but declared return type is String.' The key takes it.
- `XXXIllFormedTypeAtDeclarationOnce` gets three errors where it asserts one. By reading, not by a run: its `fail("bad")` is generic in the one library (`Library/FortressLibrary.fsi:37`), so the ill-formed type is also `fail`'s static argument. A body without `fail` asks the test's own question again.

### 1.2 The lines that change

`evidence/hand.tsv` gives the change for each file. The kinds:

| what changes | test files |
|---|---|
| `import CompilerSystem...` to `import System...`, one line a program; settled by item 319's answer. `System`'s `args` runs compiled on the one library in `tests/SystemArgsWalk.fss`, on step 7's list | 19 |
| `JavaString`, the prelude's name for a helper's string, to `String`, and `.asJavaString` dropped | 27 |
| the expected text: the operators listed in a message (3), `CompilerBuiltin.Exception` (4), string juxtaposition without the prelude's space, R-76 (3) | 10 |
| other names: `nanoTime()` as a `ZZ64` (3), `makeCharacter` and `Character` (7), `GeneratorZZ32` (2), `NothingObject` (2), a getter called with `()`, `substring`, `javaDigit`, `StringConcatenation`, two own types beside `CompilerBuiltin` | 20 |
| `AfterTypeChecking` (4 of its programs) and `AfterDisambiguate` (1), two of the team's lists | 2 |
| assertions on what only the prelude has: `DefaultRenderRungS`, `IntegralOpsRungN`, `NumeralMostSpecificCompiled` (P-162's power), `MaybeGetter`, `MaybeTest`, `HelperRaiseMessageCompiled` | 6 |
| `Integer`, split: seven of its nine programs go as they are, `ShiftTest` and `ShiftTest2` wait for item 663 | 1 |

`evidence/respell.patch` holds the lines of 85 files, applied by a script. It is not run. It leaves out the expected texts that need the one library's own output (`XXX3u`, `XXX6bi`, `XXX6at`, `XXX9ad` to `XXX9ag`) the last two rows of this table, and `TypecaseClauseNameAboveSelector`'s one line. A helper that takes a string may not compile at `String`; then `FlatString`, as `one_library_tests/OneLibraryCatchHelperRaises.fss` writes it.

39 of the 85 test files are the team's (`made by` in the table), and each of their changed lines is a point to report.

### 1.3 The 136 not tried

They came with climb batches 42 to 44b. I searched their programs for names that only the prelude's apis declare, and none uses one. In F-522's run, of the tests that pass this search, about 3 % of the plain ones and 6 % of the expected failures did not pass. So about five of the 136 should fail.

## 2. What can move as it stands, and the rungs

### 2.1 By `git mv`, as climb batch 42b did

| | test files | files | lines of the record to rewrite |
|---|---|---|---|
| nothing but `git mv` (of these 40 are `parser_tests/`', whose folder can stay) | 363 | 754 | 0 |
| with citations, 14 of them also in the gate's atomic runs | 587 | 1,204 | 699 |
| wait for a member of their group | 11 | 27 | 15 |

These would be two rungs. The gate would show the onelibrary track grow by about 1,400 cases, the other tracks shrink by as many, and their sum stay. Three things speak against it:

1. **The record.** 511 ledger rows and 209 FACTS entries name `compiler_tests/`. Each goes through its tool and leaves its old line in a history file. No tool rewrites a path, and nine rows would pass their limit of 1,200 characters.
2. **It does not end.** 103 test files came in five days, and tonight's batch adds more, all reading the prelude.
3. **The time.** The onelibrary track is one JVM and already the longest: 1,086 s for 927 cases, against 788 s for the compiler track's 1,833 (climb batch 44b's gate). F-522's rerun took 0.76 s a case under the one library. With 1,400 cases more it would take about 36 minutes.

### 2.2 The proposal: the tracks turn

`build.xml`'s `fastTrack` has the attribute already: `library="one" classesFirst="${buildOne}"`. The names work turns every track in the end (F-522's report, section 3, "the tracks themselves"). Turning them now, once the tests that need the prelude are out of the way, does the whole move in one step.

**Rung T, the tracks.** Goal: the compiler, othercompiler and library tracks run against the one library.

- `build.xml`: the attribute at the ten `fastTrack` lines of the three tracks.
- `CompilerJUTest`, `OtherCompilerJUTest`, `LibraryJUTest`: the guard and the first file of `OneLibraryJUTest` (the library's fourteen components compile first), since each track has a caches folder of its own.
- The 85 test files of section 1.2 and the 5 of section 1.1, in place: no citation changes. `ExportVarRungX` becomes the expected failure of R-343 where it stands, and `one_library_tests/XXXExportVarRungX.test` goes.
- A folder `prelude_tests/` with a class and a track of its own, against the prelude: the 7 test files that test it, and the two shift programs. It is deleted with the prelude. `Comparison.test` waits there too.
- `junit.sh` chooses the library by the folder, and `atomic-runs.sh` runs its 24 programs against the one library; two of them change their `nanoTime` line.
- Its check, a whole track by name: the three tracks once under the one library on its branch. It catches a test among the 1,100 unchanged ones that fails there today, which nothing else runs before the gate.

**Rung G, the gone failures.** Goal: the 26 programs whose failure the one library ends are plain tests of it. The 40 test files go by `git mv` into `one_library_tests/` without `XXX`, with `link`, `run` and `PASS`; the four varargs programs and `XXXCharacterBeforeStringConcatenationCompiled` gain an assertion or change a line. The rows named above lose their reproducer; each keeps its gap until the prelude goes, as R-514 did in climb batch 42b (reproducer `none`, the reason in its notes). It does not need rung T, so both fit one run.

**Size.** T: about 95 test programs, about 200 lines, 85 files of them by the patch; three Java classes and a fourth new one; two scripts. G: 26 programs and 18 open rows. One rung each.

**What the gate would show.** The three tracks' rows with no failure under the one library, each with 14 more cases for the library's components and without the cases that left; the onelibrary row higher by rung G's; a new row for the prelude's track, which `gate_compare` must learn to add to the sum of the compiled tracks; that sum above climb batch 44b's 2,934. `testFast` would take about 25 minutes in place of 18: an estimate from the two rates above, not a measurement.

**What it costs.** From then on the prelude is tested only by `prelude_tests/`, step 7's two programs and the from-nothing build. The other rungs of that run must try their new tests in `compiler_tests/` with `FORTRESS_LIBRARY=one`, or the gate is the first to do so. Until the names work, a test run by hand without that variable still reads the prelude.

## 3. What has to be decided or built before the others

| group | what it needs |
|---|---|
| `ShiftTest`, `ShiftTest2` | review-queue item 663: the prelude's `<<` and `>>` declined, or taken. `ShiftTest2` asserts their rule itself, the count taken modulo the width, so declined it goes and is not respelled |
| `Comparison.test` | R-462, below |
| R-849 and R-865's three tests | nothing first: the gap stays a gap, in another form of test |
| the 94 gaps that stand | nothing: each keeps its row |
| the 136 not tried | rung T's run of the tracks |

**R-462 has a test of the team's, and P-37's list lacks it.** The team's `library_tests/ComparisonTest2.fss` asserts that every comparison lies below `Unordered`: `(L CMP U) = L` (`:26`), `L < U`. The prelude does so (`CompilerBuiltin.fss:1490`); the one library answers `Unordered` and `false` (`Library/FortressLibrary.fss:222-223`). R-462 holds this difference, calls it undecided, and says 'no compiled test holds it', which is not so: `Comparison.test` runs in the gate's library track. The prelude-harvest's report, whose 27 designs P-37 waits for, does not name it. So one difference is still unread. It is research first, by the rule that settled the harvest's others: P-37 takes a design of the prelude's 'where it is the team's later decision', and which of the two is later I did not trace. Only if that leaves it open is it a question for the curator.

## 4. What then stands between the tree and the prelude's deletion

1. The tests: with the two rungs, about ten test files still need the old library, and they go with it.
2. One difference that nobody has settled: whether "unordered" counts as larger than the other results of a comparison. The old library says yes, and a test of the team's holds it (R-462). Research first.
3. Your word on letting two small things go, the shift signs `<<` and `>>` and an error that nothing raises (items 663, 667), and on the wording of your own condition for the deletion (item 692).
4. Your answers to three questions before the switch (items 30, 35, 212). For two there is a proposal; for item 35, a call with a type that a sized function does not cover, there is none.
5. The switch itself: every program is compiled against the one library without asking for it, and the code that knows the old one by name goes. It was put at 4 to 7 rungs on 14 December. By your order it comes after the work on how values are stored.
6. Then the old library's four files are deleted, and more than 30 known defects that are its alone end with it.

## 5. Defects, decisions, facts

**Defects.** R-462's note 'no compiled test holds it' is false (section 3). No new gap was measured, so no row is drafted.

**Sentences of the specification made false.** None.

**Decisions.**

1. *Turn the tracks rather than move the files.* Ways not taken: `git mv` in two rungs, for the three reasons of section 2.1; a `library` key in each `.test` file, since one JVM compiles against one library. No decision of the curator covers the way: P-37 asks that the tests are kept, and fork X8 of climb batch 42 chose the move for tests that ride as filler. The planner's to take.
2. *A citation is a line that names the folder.* Way not taken: also a bare file name, M1's reading. Evidence: section 1.
3. *`prelude_tests/` for the remainder.* Way not taken: `library_tests/` kept as the prelude's folder, which has ten tests that pass on both and would have to leave it.
4. *The runs at the lowest priority.* `session.md` asks it beside a batch, so I gave up coverage and not the batch's time.

**Points to report.** The programs of the team's that change: the table's `made by` column with the class "a line changes", 39 test files, 21 of them expected failures.

**For FACTS.**

1. *1,235 test files read the prelude, 960 of them pass on the one library as written, and 136 are untried.* On `a67d6e4a2a`; the verdicts are F-522's at `b8fccfd90d`, and 20 of this probe. Limits: no whole track was run since. The choice that goes wrong without it: planning the move as a reading of 600 expected failures against rows. Evidence: `tests-move.py`, `table.tsv`. Detail: section 1.
2. *Every compile-time expected failure of the compiled folders pins its message, and 433 of the 605 in `compiler_tests/` are named by no open row.* Limits: about 25 keys are general. Evidence: the `.test` files' keys and the ledger, read by `tests-move.py`. Detail: section 1.1.
3. *The team's `ComparisonTest2` asserts the prelude's order of comparison values.* Limits: the later of the two designs is not traced. Row: R-462. Evidence: `ComparisonTest2.fss:26`, and F-522's run, 'FAIL: Wanted (L CMP U) = L'. Detail: section 3.

**Commands.** `python3 tests-move.py` writes the table and prints the counts. `python3 runs.py <ProjectFortress> <log>...` turns the output of `fortress junit` runs under the one library into `evidence/runs.tsv`, which the table reads. `git apply evidence/respell.patch` applies the changed lines.

**Rules for the skills.** Beside a batch with a load of 20 and more, a JVM at the autogroup's level 19 gets one to two hundredths of a processor: 14 links took 28 minutes, and then a JVM warmed up for more than half an hour without finishing one. A probe that needs a hundred runs has to be given a time when the machine is free. Also, output piped through `grep` and `sed` shows nothing until a block is full: `grep --line-buffered`, `sed -u`.

**Not done.** Runs of the changed lines and of the 136. A command of mine, `pkill -f nothing`, broke the rule to stop processes only by their number; it was a slip in a longer line, at about 23:23 UTC, and I found no process that it could have matched.

**Questions for the curator.** None new.
