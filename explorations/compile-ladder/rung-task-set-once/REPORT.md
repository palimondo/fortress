<!-- Climb batch 45, rung B: a compiled task begins and ends in one place, BaseTask.compute, and an abandoned evaluation of an atomic block leaves its task's place in the sequence of drandom's draws as it was, on both paths (R-1471). -->

# Rung B: a task begins and ends in one place, and a draw in an atomic block that runs again

Two steps, two commits on `4b11603bae`: `be86a00a4e` (step 1) and `41725f0ba0` (step 2). Paths below are under `ProjectFortress/src/com/sun/fortress/` unless they start otherwise.

## Step 1: `BaseTask.compute`

**What was wrong.** The task that a compiled worker thread runs is a field, `FortressTaskRunner.task`. Each generated `compute()` set it as its first instruction and never put the old value back. So `BaseTask.joinIfForked` and both halves of `joinOrRun` saved and restored it round every call that can run another task.

**What changed.**

- `runtimeSystem/BaseTask.java:146`: `compute()` is written once and is final. It saves the thread's current task, makes this one current, calls `body()`, and puts the old one back in a `finally`. The one test `thread instanceof FortressTaskRunner` is there: a thread that is no worker of the compiled pool runs the body with no current task. The field is put back by a field write, not by a call, because the body may have failed for want of stack.
- `body()` is `protected abstract` (`:135`). The code generator writes it: `CodeGen.generateTaskBody` (it was `generateTaskCompute`) and, for a program's root task, `generateMainMethod`. Neither writes the call of `setTask` any more.
- The three copies of save-and-restore in `joinIfForked` and `joinOrRun` are gone, with the comment that gave their reason; `compute`'s comment gives it now.
- `BaseTask.setTask`, the static setter that generated code called, and `FortressTaskRunner.setCurrentTask`, a second public static setter that nothing called, are gone. Both are the team's (`ef7b2bff58`, `5a68404fdf`). Their idea, to say which task a thread runs, is what `compute` now does. `FortressTaskRunner.setTask` and the field are package-private: outside `runtimeSystem` nothing sets the task.
- `enterArmInLine` and `leaveArmInLine` stay; the comment of the second names `compute`.
- Java classes that wrote a `compute()` of their own over this `BaseTask` now write `body()`: `BaseTask.ArmInLine`, which throws; the root task of `FortressExecutable.initializeInRootTask`; the root task of `src-one`'s `FException.errorString`; and `ArrayStoreJUTest`, whose own `Task` class was a copy of this very design and is gone, with its two calls that put the primordial task back by hand.

**Where the section's facts differ from the tree.** The anonymous class in `FortressExecutable.java:113` is a `BaseTask`, so it changed. `src-one/.../FException.java:55` holds another, which the section does not name. `tests/unit_tests/TestTask` and `TestTask2` extend walk's `BaseTask`, so they did not change.

**The way that was followed.** `explorations/reviews/architecture-debt-2026-12-22/evidence/runtime.md`, "T6. The current task", and P-204. Its second method, `enter(work)`, is not built, as the section says.

**What shows it.** No program can see it, so there is no failing program. `runtimeSystem/CurrentTaskJUTest` (new) holds: a task that is run at its join, forked and joined, offered to `forkIfProfitable`, waited for by `quietlyJoin` as `joinIfForked` waits, or run inside another task leaves the waiter's current task as it was, also where its body throws; a worker has no current task after a root task; a thread of no pool runs the body.

- On the change: `OK (7 tests)`, at `FORTRESS_THREADS=1` and at 4 (`junit.textui.TestRunner` on the class).
- Its control, a copy of `BaseTask` with the line `ftr.task = saved;` taken out, put ahead on the class path: `Tests run: 7,  Failures: 6,  Errors: 0`. The seventh is the thread of no pool.

## Step 2: a draw in an atomic block that runs again (R-1471)

**What was wrong.** A draw advances the task's dot product (`runtimeSystem/BaseTask.java:108`, walk's `interpreter/evaluator/tasks/BaseTask.java:68`) outside the transaction. A block that ran again drew the next value, and so did every later draw of its task. `gamma`, which numbers the tasks that a block makes, has the same shape on both paths: each evaluation that makes a task advances it, so the retried block's tasks, and the next tasks after the block, took other places.

**What governs it.** `Specification/basic/expressions/atomic.tex:90-93`: "In general, the evaluation of a conflicting `atomic` expression may be abandoned, forcing the effects of execution to be discarded and execution to be retried." `Specification/advanced/parallelism-locality/transactions.tex:15-18`: `abort()` "abandons execution of the innermost `atomic` expression and rolls back its changes, requiring the `atomic` expression to execute again from the beginning." P-187: a draw depends on its task's place, not on the schedule.

**What changed.**

- Compiled: `startTransaction` keeps the task's `gamma` and dot product in the transaction that it begins (`BaseTask.keepPlace`, two fields of `Transaction`), and `leaveTransaction` puts them back where the block ends by a `TransactionAbortException` (`BaseTask.returnToPlace`): a conflict, `abort()`, a commit that failed, also on an exit, or an abort that names an ancestor. No generated code changes.
- Walk: `FortressTaskRunner.doItOnce` lets the block go on from a copy of the task's `Pedigree`, and puts the kept one back where an `AbortedException` or an `OrphanedException` leaves the block. `atomic` and `tryatomic` both run through it, so a `tryatomic` that fails gives its draws back too.
- A block that commits, a nested block that commits into its parent, a block that an exit leaves and a block that an exception leaves keep what they drew.
- One case is left, on the compiled path alone: a top-level variable that a block reads first is initialised there, in the task's place, and never again ("Defects", below).

**The tests, failing first.** `tests/DrandomAtomicRetry.fss` (both paths), `tests/DrandomTryAtomicWalk.fss` (walk; the compiled path cannot compile `tryatomic`), `compiler_tests/DrandomAtomicRetryCompiled` (compiled, four threads). The first and the third make a block run again at every schedule by `abort()` until a time 50 ms ahead, alone, round a nested block that committed, as a nested block, and round a group that makes a task; then a parallel loop of 2,000 blocks, each with a nested block, whose reads and writes of one variable conflict at four threads.

A sequential loop cannot be the reference, as the section proposed: every place in the tree of tasks draws its own values, so the same loop run sequentially sums other draws. The reference is the old code's own values where no block runs again: the same programs at one thread with the deadline in the past, run on the base.

On the code before the change, `explorations/compile-ladder/rung-inference-walk/harness-one.sh tmp/... ProjectFortress/tests/DrandomAtomicRetry.fss ProjectFortress/tests/DrandomTryAtomicWalk.fss`:

    Expected failure: walk: DrandomAtomicRetry stops at its second assertion, 'the draw of a block that aborts and runs again', the draw another than 656937; DrandomTryAtomicWalk at its third, 'the draw after a tryatomic that failed', 917958 in place of 656937
    FAIL: ZZ32: 917958 =/= ZZ32: 656937; the draw after a tryatomic that failed
    FAIL: ZZ32: 827838 =/= ZZ32: 656937; the draw of a block that aborts and runs again
    Tests run: 2,  Failures: 2,  Errors: 0

and `ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh retry ProjectFortress/compiler_tests DrandomAtomicRetryCompiled.test`:

    Expected failure: compiled at four threads: the link passes, and the run of DrandomAtomicRetryCompiled stops at 'the draw of a block that aborts and runs again', without PASS
    FAIL:  994275 =/= 656937; the draw of a block that aborts and runs again
    Tests run: 2,  Failures: 1,  Errors: 0

After those runs the loop's body gained its nested block, and the values of the loop, and walk's of the group, were pinned again on the base in the way above. (Walk's first pins of the group were wrong: they came from a variant that printed in place of asserting, and a call's arguments count as children under walk.) The loop alone fails on the base at four threads too, on both paths and both libraries, in each of six runs of a variant that never aborts: compiled on the one library it summed 2011389 and 990396 at one thread, and 2007927 and 999336, then 2014140 and 986554, at four.

On the change:

- walk, the same command, twice: `OK (2 tests)`;
- compiled, in the list below: `. run ProjectFortress/compiler_tests/DrandomAtomicRetryCompiled (1295ms) PASS`;
- `tests/DrandomAtomicRetry.fss` compiled on the one library (`FORTRESS_LIBRARY=one`): exit 0 and no output at one thread and in three runs at four. It joins the list of the gate's step 7.
- The row's program, `for i <- 0#4000 do atomic do acc := acc + drandomZZ32(1000) end end`: compiled on the one library 1981790 at one thread and in three runs at four; under walk 1980748 at one thread and in two runs at four. These are the values that the row gives for the old code at one thread.

## The tests that hold the construct, after the last edit

- 38 `.test` files of `compiler_tests/` whose programs hold `atomic`, `also do`, a draw, a task trace or a coercion that makes a task, or an arm in line: `OK (69 tests)`. Four of `library_tests/`, `TimingRungT` among them: `OK (7 tests)`. `TestDrandom` and `atomicTest` of `other_compiler_tests/`: `OK (22 tests)`, and `deterministicRandomTest` prints 463.24514346229864, as F-505 gives it.
- 19 of `one_library_tests/`, with the four that report an uncaught exception, since `FException` changed: `OK (36 tests)`.
- The gate's atomic runs, `explorations/coordinator/tools/atomic-runs.sh`: 72 lines, 72 `PASS`.
- Walk: every program of `ProjectFortress/tests/` that holds `atomic`, `tryatomic`, `spawn`, `drandom` or `drandomZZ32`, 58 of them: `OK (58 tests)`.
- JUnit at four threads: `CurrentTaskJUTest` 7, `ArrayStoreJUTest` 8, `ForkByWorkJUTest` 5, `ArmInLineJUTest` 3, `LocalTransactionCheckJUTest` 3, `TransactionJUTest` 1, `MethodSizeJUTest` 2, all `OK`.
- The gate's step 7 over the 19 listed programs that hold `atomic`, `also do` or a draw, `explorations/coordinator/tools/suite-compiled/run.sh` on that list: `LISTED	19	PASS 19	FAIL 0`.
- The link check, over the caches of both libraries: `new: none` twice.
- A program whose own top-level functions are named `body`, `compute` and `setTask`, compiled on the one library: `PASS` at one thread and at four. Their JVM descriptors answer an object, so they do not meet the task's methods.
- R-640's program, `TimingRungT` with no `JAVA_FLAGS`, so 1 MB stacks, at four threads: no `StackOverflowError` in eight runs, on the base and on the change. `compute` and `body` are two frames where there was one.

**Left to the gate:** the other compiled programs. Every compiled program has a root task whose class changed, and every one of the lists above runs through it.

## The byte oracle

`explorations/coordinator/tools/byte-oracle/oracle.sh`, the base build against this branch:

    TOTAL jars 339, entries 33994, classes 26367, jars differing 60
    FLIPS 52, caught 52

It names 175 differing classes, no class in one side only: 127 have a name with `$task@`, and 48 are component classes. `evidence/TaskDiff.java` read each pair, put the head's `body()` back into the base's `compute()` with its two instructions of `setTask` and its access, and compared the whole classes as text, without their stack-map frames:

    classes 175: alike but for the task's method 175 (task classes 127, components 48), other 0

Each of the 175 extends `BaseTask`, so each of the 48 components is one that exports `Executable`, a main class. All 24 atomic programs, the two CC64 programs and microGPT's three quick checks pass on both sides. The set of classes that the class loader stamps is the same.

## Decisions

1. **`body()` is protected and abstract, not a method with a throwing default.** A task class that forgets it does not compile.
2. **The setters go.** The other way was to leave `BaseTask.setTask` without a caller. It is the hole that let five defects in, and `compute` holds its idea (P-210).
3. **`gamma` is treated as the dot product is**, on both paths, as the section asks where an abandoned block's tasks move it. They do: the test's group in a block that runs again shows it.
4. **`abort()` gives the draws back, as a conflict does.** The other way, to keep them after `abort()`, contradicts `transactions.tex:15-18`, which abandons the execution and rolls back its changes. How often such a block runs again also depends on the schedule, where it waits for another thread's write.
5. **A block that an exception leaves keeps what it drew.** The specification says that such a block completes abruptly (`atomic.tex:59-71`), not that it is abandoned, and it runs once at every schedule. The exception can carry the drawn value out (`atomic.tex:68-71`), and giving the place back would hand the next draw the same value.
6. **Walk keeps the place as a copy of the `Pedigree` object, the compiled path as two numbers in the `Transaction`.** The compiled transaction is begun by one task and read in its handler by the same one, so it can carry them without an object more. Walk's `Transaction` knows no task, and `doItOnce` is one method round the whole evaluation.
7. **The test asserts one of two sets of values, each path's own**, as `tests/DrandomTabulateSplits.fss` does (R-1469). The draws outside groups are the same on both paths and are asserted once.

## Points to report

- **A class file that differs and is no task's and no main class's:** not reached. The 175 classes above are all tasks and main classes.
- **A draw whose value changes for a program that has no conflict:** reached, for one kind of program: a block that calls `abort()` after a draw. On the base its next evaluation drew the next value; now it draws the same. `DrandomAtomicRetry` at one thread shows it (827838 on the base, 656937 now). So a block whose own draw decides that it aborts never ends: `atomic do d := drandomZZ32(1000000); if d = 691653 then abort() end end` printed `ended with 656937` under walk on the base, and now runs until its time limit. `transactions.tex:21-23` names this: "it is possible to induce deadlock or livelock by creating an atomic section that always fails." No other program calls `abort()` and draws: `grep -rlE "\babort(C)? ?\(\)|runtime\.abort"` over the test folders, the demos, the library and the three microGPT programs, piped into `grep -lE drandom`, gives this rung's three tests alone. A program without `abort()`, `tryatomic` and conflict draws what it drew: every pinned test of the draws passes unchanged.

## Sentences of the specification made false

None. `grep -rn "drandom" Specification` finds one list of names in Appendix I, and no text describes a draw in a retried block or how a task is run.

## Defects

One new row, in `record.md`: compiled, a top-level variable that an atomic block reads first is initialised inside that block's transaction, on the base as here. `compiler_tests/XXXInitialiserInAtomicThatThrows` holds it by a write that is lost. The draws of such an initialiser meet step 2: where the block itself draws nothing, the base's next draw was the same whether or not the block ran again; the change puts the task's place back, so after a block that ran again the next draw repeats the initialiser's (`SKEPTIC.md`, "Finding 1").

Read in the code, no run shows it: under walk each task still sets the current task in its own `compute` (`TupleTask`, `EvaluatorTask`, `SpawnTask`), and `Evaluator.java:289` and `:380` put it back after `invokeAll`, not in a `finally`; `TupleTask.compute` lets a `NullPointerException` and an `Error` through, and after one of those the thread's current task is wrong. Both end the program today.

## Scratch left behind

A script of mine ran once with an empty variable, and its harness wrote its cache to `/h2.cache` (39 MB) at the root of the file system. The permission check refused the removal. It can go.
