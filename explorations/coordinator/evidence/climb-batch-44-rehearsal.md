# The rehearsal of climb batch 44's run 1

One tree with the whole of run 1, before its launch: the store of components (C), the compiler without leaks and the gate's last step in one JVM (J), the checker's kept answers (D). Its brief is `../CLIMB-BATCH-44.md`, "The rehearsal, before run 1's launch". Made on `main` at `cd811701c6`, 2026-12-23, in the worktree `/home/user/fortress-rehearsal`, branch `wip/rehearsal-44`, one commit for each patch.

## What a rung applies

The files to apply are in `climb-batch-44-rehearsal/`, a folder for each rung, in the order of their numbers, with `git apply --index`. Each folder applies to `main` alone (checked last at `b991b02e0f`).

| rung | patches | against their origin |
|---|---|---|
| C | nine | `../../reviews/component-store-design-2026-12-23/patches/`, 0001 to 0008, as they are there. **0009 is new**: the count of the fresh names, and three tests |
| J | four | `../../reviews/workflow-redesign-2026-12-23/evidence/09-queues/one-jvm/patches/`: 0001, 0004 and 0005 there are 0001, 0002 and 0003 here. 0002 there became two methods of `ComponentStoreJUTest` in C's 0009. 0003 there stays out, since C cures its two leaks. 0004 here is `testFast`'s order of the tracks |
| D | eight | `../../perf-probes/rational-compile/patches/`, 0001 to 0007, as they are there. **0008 is new**: one test |

**For the gather.** The order is C, J, D. `git apply` stops at one place, the end of the case of a reference in `Functionals.scala`. `climb-batch-44-rehearsal/functionals-c-j-d.txt` has the lines that take the place of both sides. They are the ones tested here.

## What ran on the tree

| what | result |
|---|---|
| `ant clean`, `ant compileAll` | BUILD SUCCESSFUL, 5 min 6 s |
| `library-build.sh`, both libraries from empty caches | complete, 781 s at a load of 22 |
| C's tests | `ComponentStoreJUTest` 23, `ComponentFactsJUTest` 3, `NumeralCoercionFoldJUTest` 10 |
| J's tests | `NeighbourCompilesJUTest` 10, `SiblingFolderJUTest` 1 |
| D's tests | `DeclarationChoiceJUTest` 4, `KeptChoiceJUTest` 7, `XXXRefusedEachTime`, `XXXCoercionTieEachTime` |
| the checker's older memories, and the rest of point 2 | `ReductionMemoJUTest` 3, `ExclusionMemoJUTest` 4, `TraitTableMemoJUTest` 2, `AnswersMemoJUTest` 5, `MethodSizeJUTest` 2, `DispatchOrderJUTest` 6, `OpenedSizeTableJUTest` 2, `SyntaxAbstractionJUTest` 1 |
| the prelude's class files against the last landed gate's | 583 compared, 0 differ |
| the one library's fourteen against the same gate's | 3,478 compared, 64 differ: 63 classes of `FortressBuiltin`, where 90 numerals are constants now, and one of `List`, which names its two opened types `E#22` and `E#23`. These are the ones of C's report. J and D change none |
| `after-repair/stages-fit.sh` | the checker count and the distance both fit |

On `main` with one rung alone: C, `ComponentStoreJUTest` 23, `ComponentFactsJUTest` 3, `NumeralCoercionFoldJUTest` 10; J, `NeighbourCompilesJUTest` 10, `SiblingFolderJUTest` 1; D, `KeptChoiceJUTest` 7, `DeclarationChoiceJUTest` 4.

## Where the pieces meet

**One defect, repaired in C's 0009.** C checks a library component in the midst of another's compile, and then gives back the table of opened names. J starts the count of the fresh static parameters' names at each check. Nobody gave that count back, so the compile outside went on from a lower number. No class file or message has shown it. `ComponentFactsJUTest` now asks for it, and was red: "the count of the fresh names after a check of another component expected:<50> but was:<1>".

The other places hold. Each has a test, and I saw each fail on a tree that was broken for it, where D's kept answers lived as long as the JVM and their key did not hold the declarations' order:

| the place | the test | on the broken tree |
|---|---|---|
| C's kept interfaces and D's kept answers, an interface edited between two compiles | `ComponentStoreJUTest.testAnInterfaceEditedBetweenTwoCompilesOfOneJVM` | red |
| the same, an interface of one name in another folder | `ComponentStoreJUTest.testAnInterfaceOfOneNameInAnotherFolder` | green: D's key holds the place of each declaration, the folder included. What it guards is C's part, whose leak is red on `main` without C (`one-jvm/red.txt`, the first test) |
| the order of a call's declarations, which J changes and D counts on | `KeptChoiceJUTest.testDeclarationsInAnotherOrderGiveTheSameOne` | red |

## The whole list of step 7

By J's driver, with C and D under it: **496 of 496 pass**, the last landed gate's 495 and `tests/IntSemanticsRungI.fss`, which joined there. There is no line `SLOW`, `JVM-ENDED` or `COMPILER-JVM-FAILED`.

| | time | largest memory |
|---|---|---|
| 494 compiles on the one library, one JVM | 256 s | 1,580 MiB |
| the whole step | 988 s, at a load of 15 to 20 | |
| `RationalTest`'s compile | 7.2 s | |

The caches now hold links, since C keeps a component's name in `bytecode_cache` as a link to its jar. J's driver moves and deletes them as it does files (`0003-the-driver.patch`).

## The workflow's tools on the real tree

By `../../reviews/workflow-redesign-2026-12-23/evidence/10-build/NOTES.md`, section 9, "Still to be shown":

| tool | what it did |
|---|---|
| `library-build.sh`, a second time | 89 s at a load of 20, and nothing made again. It is not a matter of seconds: six JVMs start and read the library |
| `library-build.sh` after an edit of two `.fss` and one `.fsi` | made three components again, `FlatString`, `OneShotFlag` and `List`; a second time, none |
| `library-build.sh --from-nothing`, after these edits | 903 s at the lowest priority; 583 and 3,478 class files compared, **0 differ**. That is P-211 in small |
| `seed-worktree.sh` | 8 s; the seeded tree's links and libraries hold |
| `spec-pdf.sh`, with the real LaTeX | the PDF, 768 pages, no wrong reference; 4 min 37 s at a load of 19; its tree is gone |
| `after-repair/step7-again.py`, on three programs | 54 s; all three pass, one of them linked; only their rows in the two tables move |
| `after-repair/stages-fit.sh` | both stages fit |
| `gate-beside.sh` | all four jobs, exit 0: the distance 0 as at the last gate (1,069 s, beside step 7), both libraries from nothing with 0 of 4,061 class files different (275 s), the checker count 0 as at the last gate (107 s), microGPT compiled, 3 of 3 with every check passed (459 s) |

**One defect, mended on `main`** (`e2f37189e0`): `library-build.sh`, `gate-beside.sh` and `spec-pdf.sh` took the shell's `JAVA_HOME`, which this container sets to JDK 21. That JVM refuses the options of `bin/fortress`. In a call without the skill's set-up lines, `library-build.sh` compiled nothing, and its last line said that the libraries stand. All three now take JDK 25, as the other tools do.

## What was left out

- By the coordinator's word: the compiled tests as a group. The batch's gate runs them.
- `gate-beside.sh` ran beside step 7 and not beside `ant testFast`. So the length of `testFast` with these jobs beside it is not measured.
- The rungs' tests ran class by class, not as the suites run them. `ComponentStoreJUTest` alone took 562 s at a load of 20.

microGPT's second step took 906 ms in that job, against 150 at the last gate, and the tool says `SLOWER`. The machine's load was the cause. Five runs in turn beside the last gate's own jars, at a load of 13, took 479 to 647 ms on this tree and 425 to 872 on the old one, with 13 to 16 s of processor time against 16 to 18.
