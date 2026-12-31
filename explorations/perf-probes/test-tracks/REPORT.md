<!-- The probe test-tracks, 31 December 2026: the compiled tests read the one library. Three finished rungs on the branch probe/test-tracks, the script that makes them again on a later main, what became of each test file, the time, and R-462's question answered from the sources. For the coordinating session and for whoever takes the rungs. By an Opus worker of the probe session. -->

# The compiled tests read the one library

The brief is `explorations/coordinator/probes-2026-12-31/test-tracks.md`; the design is that of `explorations/compile-ladder/plan-46/probes/tests-move/REPORT.md`, section 2.2. The branch `probe/test-tracks` starts from `d1bbbfa4ca`.

## 1. What the branch brings

Three rungs. Each lands without the next. The table names the commits of the probe; its reader added a few to T and H, and `commits.txt` has them all (READER.md).

| rung | what is true after it | commits |
|---|---|---|
| G, the failures that are gone | 26 expected failures that the prelude alone causes are plain tests in `one_library_tests/` | `e765f38b9d`, tests only |
| T, the tracks turn | the compiler, othercompiler and library tracks compile against the one library; `prelude_tests/`, with a track of its own, holds the 12 test files that need the prelude | `c963ab5822` tests, `bd019de8d7` code |
| H, the harness reads what a test says | a key of a `.test` file that nothing reads is a failing test, a check of a step that the file does not ask for too; `compile_out_equals=`, which 266 files hold, is checked: the compile prints nothing; a program that `tests=` names by a path is run (R-1153, R-1560) | `e4e761b280` tests, `63c7fb2c28` code |

H is no part of the design. The two rows' fault lies in `FileTests.java`, which T edits, so they were repaired with it.

**What is where in T.** `CompiledSuite.java` makes the suites of the five compiled tracks. It compiles the one library's fourteen components first, and under the wrong library the suite is one failing test that says so. In `build.xml` a track reads the one library unless it says otherwise; the prelude and misc tracks do. The tools that chose a library by a test's folder follow: `junit.sh`, `atomic-runs.sh`, the byte oracle, the class check, `gate_compare`, `expected-failures.sh`, the tree check, the class plan's `compare.sh`.

## 2. How a rung takes it

In a built worktree of the later `main`, on a branch of its own. The script starts only where nothing is uncommitted, so it runs from another worktree that has the branch, on the tree in which it is called:

    cd <worktree of the later main> && python3 <worktree of this branch>/explorations/perf-probes/test-tracks/turn.py

It takes the commits of `commits.txt` by `git cherry-pick -x`, respells the test files that `main` has added or changed since `d1bbbfa4ca`, prints what it cannot decide, builds, and runs the tests that these files reach, in one JVM. For one rung: `turn.py take G`, then `T`, then `H`. For each test that fails it names one of four cases, and its head says what to do with each. For the commonest, a failure that is gone, `turn.py promote XXXname.test` does it.

**Tried on three later trees.** On `origin/main` at `a01b4ecb08` all commits apply without a conflict, and no test file is new. On `origin/probe/members`, at `c9aba6ece8`, which adds or changes 32 test files of the four folders, they apply too, and `respell` finds nothing in them. The reader ran them against the one library, and those of `probe/dispatch`: all green (READER.md, "The script"). On a made-up `main` with ten new or changed test files, it stopped at the one line that both had changed (`library_tests/Integer.test`), went on after the usual `git cherry-pick --continue`, respelled `makeCharacter`, printed the lines with `JavaString`, and named the three tests that failed rightly: a name, a message, and one that `promote` then moved and that passed there.

What a person does besides: `record.md` into the record.

## 3. What became of each test file

`table.tsv` has a line for each file of the four folders at the start commit, as it is at `63c7fb2c28`, with its new place, the test files that take it in, and their verdict in the tracks' runs. `turn.py table` wrote it, and stops if a file is not accounted for or if no test reaches one that a test reached before.

| what became of it | `.test` files | programs and apis |
|---|---:|---:|
| as it was | 1,347 | 1,714 |
| respelled in place | 21 | 95 |
| its failure is gone: a plain test of `one_library_tests/` (G) | 26 | 26 |
| it only linked a program of those 26, whose own test links it now (G) | 14 | |
| moved to `prelude_tests/`, unchanged | 11 | 7 |
| **together** | **1,419** | **1,842** |

Each is green in the tracks' runs, but for 188 programs that no test file names, at the start commit as now. The twelfth test file of `prelude_tests/` is new: `Shift.test` takes the two shift programs out of `library_tests/Integer.test`.

**The team's tests.** 59 of the 116 respelled files are the team's, by their copyright header. PLAN.md makes each changed line of them a point to report:

- 27 programs: `import CompilerSystem` is `import System`; in two of them, `Compiled7` and `IntegrationStats`, two clock readings with `.asRR64` besides.
- 9 programs, `Compiled0` and the eight `SimpleOverload…`: `.asJavaString` went, since a string passes to the Java helper as it is.
- 7 programs, a line or two each: `Compiled6.u`, `Compiled7.Comprehensions1`, `Compiled9.ah`, `patternMatching1`, `Char3`, `MaybeTest9`, `MaybeTest16`, whose diff says it best.
- 16 `.test` files: the message that a refusal prints; three keys that nothing read; `Integer.test` without the shifts; and `GenMet`, `GenMet567` and `TreapAndTest`, whose output has no space where two strings stand side by side ("b cat" is `bcat`, R-76).

**Respelled** means names that only the prelude has (`JavaString`, `Character`, `CompilerSystem`, `makeCharacter`), columns and lists of candidates that a refusal pins, and the way the one library's `assert` prints a string. Eleven assertions went, with nothing in their place:

- `DefaultRenderRungS`: the printed names of `None`, `StringVector` and the bare `Nothing`. The first two only the prelude has, and the third meets R-1239.
- `NumeralMostSpecificCompiled`: two on `x^three` for an `RR64` `x`. The prelude's power multiplies, the one library's is `Math.pow` (P-162).
- `IntegralOpsRungN`: six on `LSHIFT` against `<<` and `RSHIFT` against `>>`, which only the prelude has. The values stay asserted.

**Three departures from the design's table,** each because the tree has moved on since 25 December:

- `ExportVarRungX` stays a plain test, with `held` in place of `shared`. F-120 rests on it. The design would have made it R-343's expected failure; that one has a program of its own now, `one_library_tests/XXXExportVarRungX.fss`.
- `XXXNumeralJoinAtOverloadedFunction` shows R-1769 at `NN32`, not at `RR64`, where the one library settles the tie.
- `XXXNativeHelperOutsidePackageCompiled` is refused at its run and not at its compile, and pins that message.

**What the branch did not touch.** Nothing of the compiler, the run time or either library changed. So there are no class files to compare, and no gated program holds a changed construct.

## 4. The tests on the start commit

- **G.** Each of the 26 programs fails there as its row says: they were its expected failures. Against the one library each passed on the start commit's build too, and under walk.
- **T.** Against the prelude, 149 of the 256 cases of the respelled test files fail (`evidence/respelled-on-prelude.txt`): 'Variable char is not defined.', 'Char is undefined.', and 'ImmutableArray is undefined.' where a program imports `System` or `FlatString`. The 107 others are the sibling cases in the same `.test` files, and tests whose program reads alike on both.
- **H.** With the start commit's harness, `FileTestsJUTest` fails three of its four, 'expected:<1> but was:<0>', and `ProgramNamedByPath` stops, 'ClassNotFoundException: ///library_tests/Integer1'. The three test files that H corrects passed before, which was the fault: `Compiled210` stood on a line of its own after an ended value and was never checked, three of the four lines that `Comprehensions1` expects were read as keys, and `XXX7h` began with `2#`. All three pass with those lines read.

## 5. The tracks, each once whole on the final state

One after another, by their targets, on `63c7fb2c28`, beside three other workers:

| target | cases | failures | seconds | load at its end |
|---|---:|---:|---:|---:|
| `testCodegen`, the compiler track | 2,114 | 0 | 1,096 | 9 |
| `testOtherCompiler` | 119 | 0 | 252 | 8 |
| `testLibrary` | 73 | 0 | 338 | 14 |
| `testPrelude` | 17 | 0 | 50 | 13 |
| `testOneLibrary` | 1,044 | 0 | 1,250 | 9 |

Together 3,367 cases, against 3,293 in climb batch 46's gate, so `gate_compare` sees no fall of the sum. But 56 of them are the one library's fourteen components, compiled once more in each of four tracks, so the sum would also hide the loss of 74 tests. What the batch's gate has to reach, counted from the `.test` files, are the numbers of this table, with 1,045 in `testOneLibrary` for the reader's test, and the batch's own new tests besides.

**The expected failures.** `expected-failures.sh` ran each expected failure once on the final code: 3 cases against the prelude, 752 against the one library, 192 under walk, all as expected. So none is left to promote.

What each expected failure said on the start commit against the prelude was compared with what it says now, `evidence/reasons.txt`. Of the 703 cases that both have, 647 read the same. In the other 56 the library's names, the lists of candidates and the way `assert` prints a value differ, and no reason does. Two need a word:

- `XXXVarargsParamNotItsElement`: the prelude had no type for the parameter `rest`. The one library has one, so the program is refused for what the test is about: 'Function body has type ImmutableArray[\String,ZZ32\], but declared return type is String'. Its key pins that now.
- `ArrayLiteralElementFailsCompiled`: one error fewer after the one that the test is about.

**Under walk** (P-209). Rung G's 26 programs pass. Of rung T's, those that a test runs and whose text changed ran too, 64 of them. They answer as compiled, but for these, and each difference has its entry in the record:

| program | under walk |
|---|---|
| `AnyNativesIntrinsicCompiled`, `Compiled0`, `SimpleOverload`, `SimpleOverload2` to `7` | do not run: `import java` of a helper, R-845, and two of them from one package, F-180 |
| `Compiled4` | is refused at `strToInt(args[0])!`, a call right before a postfix operator. The specification makes that a static error. The compiled path takes it, R-144, `XXXSuperscriptAfterCallRefusedCompiled` |
| `NumeralMostSpecificCompiled` | takes the declaration for `NN32` beside a value typed `Any`: walk chooses by the value (P-59) |
| `DrandomAtomicRetryCompiled` | draws other numbers, as `tests/DrandomAtomicRetry.fss` expects of each path |
| `Compiled7` | was still in its loops when I stopped it after 100 seconds |

## 6. The tools

| tool | what ran | result |
|---|---|---|
| `junit.sh`, from an empty environment | `library_tests/MaybeGetter.test`, `prelude_tests/Shift.test` | each against its library, passed |
| `atomic-runs.sh` | whole, the 24 programs three times each against the one library | 72 runs, all PASS |
| `class-check.py`, the part `suites` | on what the five tracks compiled, with their libraries in the place of the gate's | 7 folders read, nothing new. R-1698's six cases are the prelude's alone now |
| `test_class_check.py` | whole | no problem; it checks too that the tracks are `testFast`'s |
| `gate_compare` | batch 46's summary against one with a `fast-prelude` row and 14 cases fewer in the compiler track | the sum is compared, exit 0 |
| `expected-failures.sh` | whole | section 5 |

The reader ran the other three, each on a small set (READER.md, "The tools"): the byte oracle, the tree check and the class plan's `compare.sh`. **Not run:** `testFast`, `testQuick`, `testUntil` and `testCruiseControl` as wholes.

## 7. The time of testFast

From the runs of section 5 alone. **About 21 to 25 minutes, where climb batch 46's gate took 18.** That is an estimate: the tracks ran one after another here, and run four at once there. `testFast` lasts as long as its longest track, the onelibrary track. It took 21 minutes here, on a machine that three others used too. The design came to 25 minutes by another way.

Of the five tracks' 50 minutes, 27 are the 1,001 runs of programs and 13 are the one library, which each of four tracks compiles for itself (141 to 258 s each). Two things to know, if somebody wants the time back:

- A program compiled against the one library takes about 1.6 s to run, and against the prelude 0.5 s: the medians of 49 programs that ran in both of the comparisons of `evidence/reasons.txt`, 1,645 and 474 ms. The program's own work is the same. I did not look for the reason.
- One compiled library, copied to the four tracks' caches folders, would save three compiles.

## 8. R-462: is a comparison smaller than `Unordered`?

**The sources settle it: yes.** The prelude's answer is the team's later design, so by P-37 the one library takes it.

| when | who | what |
|---|---|---|
| 6 December 2007 | Jan Maessen, `91ab8926ab` | `TotalComparison` in `Library/FortressLibrary.fss`: `CMP` with `Unordered` answers `Unordered`, `<` is `false`. The commit's message says that things are "undoubtedly in an imperfect state". The one library has it still (`:222-224`) |
| 5 and 19 January 2011 | Guy Steele, `4a3f153757`, `2a8afdc5d5` | a test library, `ComparisonLibrary.fss`, copies that order |
| 15 July 2011 | Guy Steele, `b3c2e13425` | `Comparison` and `TotalComparison` come into the compiler's library, with the sentence "The comparison operators `<` and `<=` and `>=` and `>` treat these four values themselves as being totally ordered in the order just given": `LessThan`, `EqualTo`, `GreaterThan`, `Unordered` |
| 22 July 2011 | Guy Steele, `da52915878` | the test `Comparison2.fss` asserts it: `(L CMP U) = L`, `L < U` |
| 5 June 2012 | Guy Steele, `655e65d530` | the form of today, `CompilerBuiltin.fss:1490, :1497`, with `ComparisonTest2.fss`. The team's last commits leave it as it is |

**Why it changed,** the sources say only in that sentence: the four results are values, and these have a total order of their own. A pair of results that cannot be compared does not occur, so `CMP` on them need never answer `Unordered`. That is my reading; no message or paper gives more. The specification is silent (`Specification/advanced-lib/comparison.tex`).

**What the rung would do:** in `Library/FortressLibrary.fss`, `TotalComparison`'s `CMP`, `<`, `<=`, `>=` and `>` as the prelude has them; `tests/ExclusionRemainderRungH.fss:45, :51`, which assert the old half, turned round; `prelude_tests/Comparison.test` back to `library_tests/`. It is small, and it belongs to a rung on the library. Before it, a search for uses of `<` on a comparison in `Library/`.

## 9. Choices made, and what is left open

**Choices that a rung can take back.** No decision of the curator covers them.

1. In `build.xml` the macro's default turned, in place of `library="one"` at each of the tracks. So a new track reads the one library.
2. The one library's components are a suite of their own before each track's tests, since `CompiledSuite` serves five tracks. In the onelibrary track they are therefore compiled twice, 14 cases more; the second time they come from the cache.
3. A key that nothing reads makes one failing test that names it. An exception would have ended the whole track.
4. `testUntil` and `testCruiseControl` ran all the compiled classes in one set of JVMs, without a library's selection. They depend on `testQuick` now.
5. `ComponentOfUnreadLibraryNameLink.test` is not needed after H, which runs a program that a path names. It stays, since H then does not depend on T, and it goes with the prelude.

**Rows whose fault lies in a file that the branch edits, and which stay:**

- R-639, walk's harness cannot hold what a failing `assert` prints: a test compiled against the one library holds it now, as `XXXUnionStaticArgument` does with `run_err_WImatches`. A key for walk's own tests would be a design of its own.
- R-1200, the nine `Syntax…Use` programs that no target runs: they are in the dead spelling of R-268 and do not parse, so running them shows only that.
- R-640's note names `fastTrack`'s `JAVA_FLAGS` as its workaround. The fault is the run time's.

**Open:** items 663, 667 and 692 are with the curator, as the brief says, and `prelude_tests/Shift.test` waits for the first. For the repair of R-144: `Compiled4`, the team's program, needs `(strToInt(args[0]))!` then.

**Defects.** None new. R-1799, the checker's own workings on standard output, has a test now, `compiler_tests/XXX6an.test` and `XXX6m.test`: the team's keys there say that the compile prints nothing. The branch repairs two rows of the harness, and three test files that they had hidden (section 4).

**Sentences of the specification made false.** None.

**For FACTS.** `record.md`, "Facts": those that name a moved test, F-566, which H makes false, and one new.

**A command worth knowing.** `turn.py run X.test Y.test` runs test files against the one library in one JVM, builds nothing, and says for each failure which of the four cases it is. For a file of `prelude_tests/` it is `junit.sh`.

**Rules for the skills.** `record.md`, "Sentences of the skills".

**Questions for the curator.** None of my own.
