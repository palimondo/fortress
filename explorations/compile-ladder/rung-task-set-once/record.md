<!-- Climb batch 45, rung B: the lines for the project's record. -->

# Rung B: the record lines

## FACTS

**A new entry, under "Execution model":**

- **A compiled task begins and ends in one place, `BaseTask.compute`.** It is final: it makes the task the current one of the worker thread that runs it, calls the task's `body()`, which the code generator writes for a task and for a program's root task, and puts the thread's earlier current task back however the body ends. So a thread that runs other tasks while it waits for one, in `joinOrRun` or `joinIfForked`, has its own current task after the wait, and neither saves the field. Only `runtimeSystem` can set the field (`FortressTaskRunner.task`, `setTask`): `compute`, and `enterArmInLine` and `leaveArmInLine` round an arm that has no task object. On a thread that is no worker of the compiled pool, `compute` runs the body with no current task. The choice a later worker would get wrong: a Java class that extends the compiled `BaseTask` writes `body()`, never `compute()`, and restores nothing after a join. Limit: walk's tasks (`interpreter/evaluator/tasks/`) still each set the current task in their own `compute`, and `Evaluator` puts it back after `invokeAll` at two places (`Evaluator.java:289`, `:380`). Code: `runtimeSystem/BaseTask.java:135-158`; `CodeGen.generateTaskBody`, `generateMainMethod`. Test: `runtimeSystem/CurrentTaskJUTest`. Detail: `compile-ladder/rung-task-set-once/REPORT.md`, "Step 1".

**F-505, a sentence that is now false.** "The draws' limits: a draw inside an `atomic` block that a conflict makes run again draws again, on both paths, and on the compiled path the later draws of its task move with it (R-1471, measured at four threads);" becomes:

- "A draw inside an `atomic` or `tryatomic` block whose evaluation is abandoned, by a conflict or by `abort()`, is drawn again in its own place, on both paths: the task's `gamma` and dot product are kept where the transaction begins and put back where it is abandoned (`BaseTask.keepPlace`, `returnToPlace`; walk's `FortressTaskRunner.doItOnce`), so the block's draws, the later draws of its task and those of the tasks that it makes are those of a block that runs once. A block that commits, that an exit leaves or that an exception leaves keeps what it drew. So a block whose own draw decides that it aborts draws the same value again and never ends. The draws' limits:"

Its tests gain `tests/DrandomAtomicRetry`, `tests/DrandomTryAtomicWalk` and `compiler_tests/DrandomAtomicRetryCompiled`; its citation of `runtimeSystem/BaseTask.java:63-111` still holds, and its `interpreter/evaluator/tasks/BaseTask.java:77` is now `:84`. Its last pointer, "the draw in a retried `atomic` block, `compile-ladder/rung-library-prelude-designs/SKEPTIC.md`", gives way to `compile-ladder/rung-task-set-once/REPORT.md`, "Step 2".

**F-505, a second sentence that changes.** "a top-level variable's initialiser draws in the place of the task that first reads it, read in the code and shown by no run;" becomes:

- "compiled, a top-level variable's initialiser draws in the place of the task that first reads it (the new row below); where that read is inside a block whose evaluation is abandoned, the task's place is put back though the initialiser never runs again, so the task's next draw repeats the initialiser's: `lucky: ZZ32 = drandomZZ32(1000000)`, first read in a block that `abort()` starts again, and the next draw are both 691653, where a block that runs once leaves 656937 for the next draw;"

## Ledger

R-1471 closes: `ledger.py close 1471 --commit 41725f0ba0 --test ProjectFortress/compiler_tests/DrandomAtomicRetryCompiled.test`. Its whole new line:

| 1471 | a draw of `drandom` or `drandomZZ32` inside an `atomic` block that a conflict makes run again draws again, so its value, and on the compiled path every later draw of its task, depends on the schedule, on both paths | FIXED | implementation gap (runtime) | `basic/expressions/atomic.tex`, "Atomic Expressions" | `ProjectFortress/compiler_tests/DrandomAtomicRetryCompiled.test` | climb batch 41 rung P | fixed 41725f0ba0; walk: `tests/DrandomAtomicRetry.fss`, `tests/DrandomTryAtomicWalk.fss`; full text: history, R-1471 |

One new row, in "11. Parallelism, exceptions and control flow":

| ? | on the compiled path a top-level variable that an `atomic` block reads first is initialised inside that block's transaction: where the block throws, or starts again, what the initialiser wrote to other variables is discarded, though the initialiser never runs again | NEGATIVE-VERIFIED | implementation gap (codegen) | `basic/components/initialization.tex`, "Initialization Order for Components" | `ProjectFortress/compiler_tests/XXXInitialiserInAtomicThatThrows.test` | climb batch 45 rung B | siblings: R-1011, R-313, R-1344. The initialiser is the `<clinit>` of the variable's own class (`CodeGen.generateVarDeclInnerClass`, at 41725f0ba0), which the JVM runs once, at the first read, in the reader's task. `count` reads 0 for 1, on both libraries; walk 1. It also draws in that task's place: with `lucky: ZZ32 = drandomZZ32(1000000)` first read in a block that `abort()` starts again, `lucky` and the task's next draw are both 691653, where a block that runs once leaves 656937 for the next draw. The section has the variable initialised before `run`, as walk does. Workaround: read the variable before the block. |

No note on 876, 971 or 979: their lines name no method that is gone.

## The gate's step 7

`explorations/compile-ladder/gate/suite-compiled.tsv` gains `tests/DrandomAtomicRetry.fss`, `one`, in this branch.

## Revival change

Revival change: none. The tree now does what the team's text says of an abandoned evaluation, that its effects are discarded (`Specification/basic/expressions/atomic.tex:90-93`, `Specification/advanced/parallelism-locality/transactions.tex:15-18`); no text of the team's speaks of a draw. Step 1 changes nothing that a program can see.
