# Skeptic of rung T (`rung-compiled-arms-in-line`), climb batch 41

Head judged: `c349780da0` (the worker's two launches; the code is `182e188f7e`'s). One launch of the skeptic: the branch held no `SKEPTIC.md` and no skeptic's commit when it started. Verdict: **approved**, with one correction of the record, `571a404d68`, settled, none contested.

## What I checked

1. **The report and the record are on the branch.** `git cat-file -e HEAD:…/REPORT.md` and `…/record.md`: both on the branch.
2. **The stages.** None ran, as the section says (STAGE_BLIND). `git diff --name-only 76ef521a45...HEAD` names, outside `explorations/` and the test folders, `compiler/codegen/CodeGen.java` and `ArmInLineJUTest.java`, `runtimeSystem/BaseTask.java` and `FortressTaskRunner.java`, and `nativeHelpers/runtime.java`. Neither stage runs the code generator or the compiled run time. The one line of `runtime.java` is in the body of `printTaskTrace`, whose signature is unchanged and which walk does not load (`interpreter/glue/NativeApp.java:64` maps it to walk's own operation), so no walk suite or demo run was owed either.
3. **Test first, in the first launch's transcript.** `ArmInLineJUTest` and the two run tests were written at 01:32:30 and 01:33:15. A build of the base's code with only the test class added ended `BUILD SUCCESSFUL` (call `…prXcmf`, 01:34:27). Call `…sjVUcn` (01:36:15) echoed `Expected failure: ant testOnly -DtestPattern=ArmInLineJUTest reports FAILURES, 2 of 3 failing on the base …` and then ran the harness; `git status` there shows only the five test files. It failed as stated:

        [junit]   testTheArmAsksBeforeItsTaskIsMade(com.sun.fortress.compiler.codegen.ArmInLineJUTest) FAIL
        [junit]   testTheArmHasItsInLinePath(com.sun.fortress.compiler.codegen.ArmInLineJUTest) FAIL
        [junit]   testAnArmWithATryKeepsItsTask(com.sun.fortress.compiler.codegen.ArmInLineJUTest) OK
        [junit] Tests run: 3, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 3.552 sec

   The probe's patch was applied at 01:36:37, after the test failed. The numeral test failed on the patch alone (01:38:45, `FAIL:  2 =/= 1; the coercion runs once for the arm's one numeral`) before the places were shared. The last edit of code is call `…DuLgze` (01:53:33), built by `…G8Xdrh`. After it, the tests passed: `ant testOnly` at 01:56:29 (`Tests run: 3, Failures: 0`; ForkByWorkJUTest `Tests run: 5, Failures: 0`), the groups at 01:57 (`OK (124 tests)`), and the direct runs at one thread and at four (`PASS=1 FAIL=0` each). The second launch changed no code. Its `ant testQuick` (`Tests run: 2098, Failures: 0`, `263`, `86`, `BUILD SUCCESSFUL`), `ant testOneLibrary` (`Tests run: 220, Failures: 0`) and step 7 list (`LISTED 404 PASS 404 FAIL 0 LEAVES 0 GONE 0`) are in its logs as the report quotes them.
4. **The diff, line by line, against the section, P-187, P-176 and fork T1.**
   - The group's start asks `armInLine()` for each later arm in the base's right-to-left order, and takes `childGamma()` or makes the task, so the parent's children are numbered as the constructors numbered them.
   - `ArmInLine.takeFrom` gives what `BaseTask(BaseTask)` gives (`BaseTask.java:81-91`): parent, transaction, depth, magic number, gamma and dot product.
   - Every way out of `runArmInLine` restores the current task: a catch-all handler that rethrows, written after the arm's own entries.
   - `joinForkedArms` skips a null task on both of its loops.
   - The local slots are created and disposed last-in first-out.
   - The `make` path stores 0 in the two gamma locals, so the verifier sees them assigned at the join.
   - `mayRunInLine` keeps a task for every construct whose handler resumes (`forTry`, `forLabel`, `forAtomicBlock`: the handlers at `CodeGen.java:2777`, `:2896`, `:3230`, `:3287`). It is conservative inside function expressions and nested groups.
   - A stand-in is reused only after its arm has ended, and no task outlives its group, since `spawn` does not compile.
   - The worker's numeral places, `placeOf` and `readPlace`, cover every copy. The places' fields and their `init` methods are `ACC_PUBLIC`, so another class's copy can read them.

   I found no trim that keeps the forms of the code around it: the gamma locals, the trace's field and the places' owner each have a test or a measured cause in the report.
5. **Where it belongs.** `genParallelExprs` is the one site that makes a task (`delegate`'s one caller, `CodeGen.java:2644`; `grep -n 'delegate(\|forkIfProfitable\|joinOrRun' compiler/codegen/*.java`). The precedents are `joinOrRun`'s save and restore and arm 0 in place, as the report says. Walk's tasks are rung P's (R-1462).
6. **The tests.** Each test file has one comment line and is named by its topic. `ArmInLineJUTest` follows `ForkByWorkJUTest` (same compile, same jar read). No message cites the specification. No case is the checker's to judge.
7. **Competing declarations.** Each name that the rung adds (`traceName`, `callerClassName`, `armInLine`, `childGamma`, `enterArmInLine`, `leaveArmInLine`, `pushArmInLine`, `popArmInLine`, `placeOf`, `readPlace`, `runArmInLine`, `mayRunInLine`, `TASK_TRACE_NAME`, `generateTaskTraceName`, the three test names), grepped whole-word over `ProjectFortress/src`, `src-one`, the test folders and both libraries, is found only in the rung's own files.
8. **The ledger.** `ledger.py find --open` on pedigree, drandom, task trace, printTaskTrace, forkIfProfitable, joinOrRun, genParallelExprs, stand-in, task class, compiled twice, nested group and later arm finds R-1461, R-1462 (walk's, rung P's), R-640 and R-322. None holds the defect of finding 1.
9. **The report's provenance lines,** each opened with `sed -n`: R-1461 at `explorations/fortress-gap-ledger.md:1593`; the gain at `naive-costs/REPORT.md:115-130`; "may choose to serialize portions of any group of implicit threads" at `Specification/basic/evaluation/parallelism.tex:89-99`; `placeOf` at `CodeGen.java:9491`; the two `traceName` methods at `BaseTask.java:202-215`; `generateTaskTraceName` at `CodeGen.java:6793-6803`; `runtime.java:45`. Each says what the line claims. No sentence of the specification is made false: the section on threads names no task, pedigree or trace.
10. **R-640.** The worker's script runs `TimingRungT`'s run step with `JAVA_FLAGS` unset and `FORTRESS_THREADS=4`. `fortress run` goes to `bin/run`, whose default is `-Xmx1536m` with no `-Xss` (`bin/fortress:16-18`, `bin/run:33-34`), so the threads get the JVM's default stacks, as the row asks. 12 of 12 pass before and after (`before run12 rc=0 StackOverflowError-lines=0 PASS=1`, `after-final run12 rc=0 StackOverflowError-lines=0 PASS=1`). The rewrite narrows the row and keeps it open.
11. **The merge.** `git merge-tree --write-tree` of this branch with each of K's, C's, A's, P's and G's branches prints a tree and no conflict.
12. **The failure-mode question.** The rung turns no loud failure into a quiet value. An arm in line rethrows what it throws, and the stand-in's `compute` throws if it is ever run.

## My programs, old against new

Each program was compiled and run on the rung's build and, through `old-fortress.sh`, on the base's code, at `FORTRESS_THREADS=1` and `=4`. The command was `bash tmp/rung-compiled-arms-in-line/skeptic/diff.sh SkTraceNest SkPedigreeNest SkAtomicArms SkNumeralNest SkExitNest`, each run under `timeout -k 5 120`.

- `SkPedigreeNest`: draws of `drandomZZ32` in later arms nested three deep in the text, not by recursion. Inside them, a function whose `try` round a group catches a later arm's throw and draws after it, and a function expression that draws:

      new threads=1: 124390|    old threads=1: 124390|    new threads=4: 124390|    old threads=4: 124390|

- `SkAtomicArms`: a group inside an `atomic` block, whose later arm writes a top-level `var`, and a group whose two arms call an `atomic` function, under a parallel `for` over `1#200`. The output is the same, compiled and under walk, old and new, at both thread counts:

      new threads=1: 200|400|400|   old threads=1: 200|400|400|   new threads=4: 200|400|400|   old threads=4: 200|400|400|
      walk new SkAtomicArms threads=4: 200|400|400|   walk old SkAtomicArms threads=4: 200|400|400|

- `SkNumeralNest`: a program's own numeral `f := 5` in a later arm three later arms deep, and a generic `t := 6` at `Tag[\T\]` two deep, each coercion counting its runs, over 50 calls. The places stay one on every copy, compiled and under walk:

      new threads=1: 6675|1|1|   old threads=1: 6675|1|1|   new threads=4: 6675|1|1|   old threads=4: 6675|1|1|
      walk new SkNumeralNest threads=1: 6675|1|1|   walk old SkNumeralNest threads=1: 6675|1|1|

- `SkExitNest`: `exit found with …` from a later arm nested in a later arm, inside the label's group, with draws after the label:

      new threads=1: 5754|   old threads=1: 5754|   new threads=4: 5754|   old threads=4: 5754|

- `SkTraceNest`: `printTaskTrace` in a later arm nested inside a later arm. **The one difference** (finding 1):

      new threads=1: Task: SkTraceNest$task2|Task: SkTraceNest$task0|Task: SkTraceNest|9|
      old threads=1: Task: SkTraceNest$task1|Task: SkTraceNest$task0|Task: SkTraceNest|9|
      new threads=4: Task: SkTraceNest$task1|Task: SkTraceNest$task0|Task: SkTraceNest|9|
      old threads=4: Task: SkTraceNest$task1|Task: SkTraceNest$task0|Task: SkTraceNest|9|

The reserved point "a compiled test of groups, exits or atomic that changes its verdict" was checked on existing tests. `AlsoArmThrowsJoinsCompiled`, `LabelExitCompiled`, `AtomicEndsArmCompiled`, `ExitOutOfAtomicCompiled` and `CallArgumentsForkCompiled` were compiled and run directly on both codes at one thread and at four (`bash tmp/rung-compiled-arms-in-line/skeptic/tests-both.sh …`). Each printed the same lines and `PASS`, with rc 0, on both. For example, `AlsoArmThrowsJoinsCompiled` at four threads printed `… two later arms throw: caught 4, after the catch: flag 104, later: flag 104 … PASS` on both. No verdict changes.

## Finding 1: a later arm nested in a later arm gets a new task class and copy for each copy of its enclosing arm

**Cause.** An arm's second copy, in line, compiles every group that it holds again. For each later arm of such a group, `delegate` makes a new task class (`CodeGen.java:2644`, `NamingCzar.gensymTaskName`). So a later arm inside d - 1 later arms is compiled 2^d times, with 2^(d-1) task classes.

**What the jars show.** `SkTraceNest.jar` holds `$task0`, `$task1` and `$task2` on the rung; the base's holds `$task0` and `$task1`. `javap -c -p` on each class counts four calls of the inner arm's `traceC` on the rung, one in each of `$task0`, `$task1`, `$task2` and the component's class, against one on the base. In the component's class, a second match is the declaration of `traceC` itself.

**What it changes.** At one thread the inner arm runs in line inside the outer arm's in-line copy. Its stand-in gives the trace the name of `$task2`, where the base prints `$task1`. At four threads both print `$task1`. Values and draws do not change: the pedigree sums are as above, and the numeral places stay one (`placeOf`). The one library's jars keep the base's task classes: `fortress.FortressLibrary.jar` has 8 and `RangeInternals.jar` 9, on the base build's `caches-one` and in the rung's `test-caches/fast-onelibrary` alike. The library nests no later arm in another.

**Why it is not repaired here.** The trace is "some internal error state" (`Library/FortressLibrary.fsi:2718`), and no specification sentence or decision fixes its names. A task class shared by its node would remove both the copy and the trace's change. It needs a table for each component in `CodeGen`, whose copy constructor rung K edits (fork X1, `explorations/coordinator/CLIMB-BATCH-41.md:386`).

**What was wrong in the record.** `REPORT.md` said that no value a compiled program prints changes. `record.md`'s FACTS entry, handover line and Revival change said the trace was as before. **Correction `571a404d68`** ("Skeptic's fix: …") makes those sentences true:
- it names the trace's change as a reserved point reached;
- it notes the arm compiled more than twice in "What changed and why" and in record line 3;
- it adds the defect as item 7 of "Defects and their homes";
- it files the row NEW-T-1 in `record.md`: home 3, reproducer `none`, since the suites run at four threads, where the trace does not show it. The row is linted by `ledger.py check --rows`, which fails only its `?` number cell.

The same commit corrects F-350's true words: the arms that hold a `try`, `label` or `atomic` ask nothing. The correction is settled by the measurement above and changes no code, so no suite was owed.

## Where I differ from the worker's account

- Decision 2 says that, by reading, each node is compiled once except an in-line arm's. A later arm nested in later arms is compiled 2^d times (finding 1). The decision still holds: finding places by their node covers every copy, as `SkNumeralNest` shows (one coercion run three later arms deep).
- "Points to report reached", the closing paragraph: one reserved point is reached, the trace above. It is reversible and holds nothing.

## Verdict

Approved. The change does what the section asks and keeps P-187's pedigree and P-176's one value, at one thread and at four. Its record is corrected by `571a404d68`. No fix is contested.
