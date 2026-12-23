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

C alone on `main`: `ComponentStoreJUTest` 23. J alone: `NeighbourCompilesJUTest` 10, `SiblingFolderJUTest` 1.

## Where the pieces meet

**One defect, repaired in C's 0009.** C checks a library component in the midst of another's compile, and then gives back the table of opened names. J starts the count of the fresh static parameters' names at each check. Nobody gave that count back, so the compile outside went on from a lower number. No class file or message has shown it. `ComponentFactsJUTest` now asks for it, and was red: "the count of the fresh names after a check of another component expected:<50> but was:<1>".

The other places hold. Each has a test, and I saw each fail on a tree that was broken for it, where D's kept answers lived as long as the JVM and their key did not hold the declarations' order:

| the place | the test | on the broken tree |
|---|---|---|
| C's kept interfaces and D's kept answers, an interface edited between two compiles | `ComponentStoreJUTest.testAnInterfaceEditedBetweenTwoCompilesOfOneJVM` | red |
| the same, an interface of one name in another folder | `ComponentStoreJUTest.testAnInterfaceOfOneNameInAnotherFolder` | green: D's key holds the place of each declaration, the folder included. It is red on today's `main`, where C is not |
| the order of a call's declarations, which J changes and D counts on | `KeptChoiceJUTest.testDeclarationsInAnotherOrderGiveTheSameOne` | red |
