<!-- Climb batch 45, rung B, the skeptic: the current task and the draws of an atomic block that runs again hold against seven programs of its own on both paths at one and at four threads; one case is left, a top-level variable that a block reads first, now an expected failure with a drafted row. -->

# Rung B, the skeptic

Judged: `45ffd5225c`. Verdict: **approved**, with two commits, `12f0fa1c47` (two comments) and `a6b34df451` (an expected failure, a drafted row, the report's and the record's lines).

Paths below are under `ProjectFortress/src/com/sun/fortress/` unless they start otherwise. The programs are described here in full; they stay out of the tree. "Old" is the base build through `old-fortress.sh`.

## Is it right?

**Step 2, compiled on the one library.** `MixC`: six parallel loops of 300 to 1,500 rounds whose blocks read and write one shared variable round a wait, so that they conflict at four threads, and each round draws again after its block. The blocks are: a function whose body is a block; an exit out of a block and out of the block nested in it; an exception thrown out of a nested block; three arms in a block, one with a nested block; an atomic expression; a `SUM` of 40 draws in a block. The six sums and a last draw:

    new, FORTRESS_THREADS=1, 4, 4, 4   3005232 2682113 2587404 2300150 2987380 1052469 151702   (four times)
    old, 1                             3005232 2682113 2587404 2300150 2987380 1052469 151702
    old, 4                             3007322 2681286 2594939 2296921 2939026 1055523 339598   (and two others)

With `FORTRESS_LOOP_CHUNK=1`, where every body is a task, the change gives one line at one thread, at four twice, and at four with `FORTRESS_SPAWN_THRESHOLD=50`: `3037833 2688261 2608015 2308427 2977434 1022931 447348`.

**Step 2, walk.** `Mix`, the same with an `atomic` function: `3046479 2702402 2632793 2275062 3006669 1047847 9898` at one thread and three times at four, and on the old code at one; the old code at four gave three other lines. `Spawned`, 600 rounds with a `spawn` and its `val()` inside a block that conflicts, and one after it: `1812004 397442` four times, and on the old code at one; the old code at four gave `1826592`, `1814138` and `1820437`. `WalkOnly`, a `tryatomic` tried until it succeeds, and a `tryatomic` inside a block: the first sum is the same in every run of the change.

The second sum of `WalkOnly` moved in one run of three at four threads. It is no fault of the rung: the program's `catch` of `TryAtomicFailure` runs only where the `tryatomic` met a conflict, and its operands take child places that the other way does not. Written out for each round, the draw of the same round never moved, only those of later rounds of the same task. `Inner2`, the same block over a function of `i` in place of the draws, held in 75,000 rounds each on the old code and on the new.

**Step 1.** The byte oracle's 175 classes, each alike but for the task's method, are the worker's evidence, and `evidence/TaskDiff.java` compares what it says it does: the whole class as text without frames, with the head's method put back into the base's form. `CurrentTaskJUTest` fails six of seven without the restoring line. No other rung's branch adds a class over the compiled `BaseTask` or a call of the setters that are gone (`git diff` of the twelve branches as they stood).

## Finding 1: a top-level variable that a block reads first (left, recorded in `a6b34df451`)

Compiled, a top-level variable is initialised by the `<clinit>` of its own class, at its first read, in the reader's task and transaction (`CodeGen.generateVarDeclInnerClass`). It never runs again. Two things follow.

1. *On the base as here:* where the block does not commit, what the initialiser wrote is lost. `var count: ZZ32 := 0` and `once: ZZ32 = do count := count + 1; 7 end`, `once` read first in a block that starts again or throws: `count` is 0 compiled, on the old code and the new, with either library, and 1 under walk. `Specification/basic/components/initialization.tex`, "Initialization Order for Components", has every top-level variable initialised before the program runs.
2. *New with step 2:* the task's place goes back though the initialiser's draws stay. With `lucky: ZZ32 = drandomZZ32(1000000)`, first read in a block that `abort()` starts again and that draws nothing itself:

       new, the block runs again   lucky 691653 next draw 691653
       new, the block runs once    lucky 691653 next draw 656937
       old, both                   lucky 691653 next draw 656937

   So here a later draw follows the schedule where on the base it did not, and it repeats the initialiser's value. Where the block draws too, the base's draws followed the schedule as well. Walk initialises at load and shows neither.

It is not mended here. A call at the end of the initialiser that moved the kept place would write into every variable's class, and would still miss a variable that a block's child task reads first. The cause is that the initialiser runs in its reader's task. The section of the specification settles the repair, to initialise before `run`, and that is the repair of R-1011, R-1344 and R-1345 too: a rung of its own, since it must also give the initialisers a place in the tree of draws.

Recorded, R-1751: `compiler_tests/XXXInitialiserInAtomicThatThrows` with `InitialiserInAtomicThatThrowsLink.test`, which leaves the block by an exception, so that no timing enters; a drafted row and F-505's second sentence in `record.md`; a line in `REPORT.md`, "What changed", and its "Defects". `ledger.py add` took the row on a copy of the ledger. The harness, on the test as it is and with a read of `once` before the block:

    FAIL:  0 =/= 1; what its initialiser wrote
    Saw expected failure (Exit code != 0)          OK (2 tests)

    PASS
    Did not see expected failure                   Tests run: 2,  Failures: 1

## Finding 2: two comments (mended in `12f0fa1c47`)

`CodeGen.runArmInLine`'s comment said that a task is current again "as joinOrRun restores it", and `FortressExecutable.compute`'s that it "should simply call through to static run()". Neither holds after step 1. Both now name `BaseTask.compute`, and the second names `body()`. After the build, `ProjectFortress/build/implementation.stamp`, the hash of the built implementation, is the one that the worker's build had, `c3c7ae5d96ad...`: no class file changed, so the worker's runs and the byte oracle stand.

## Finding 3: a citation of F-505 (mended in `a6b34df451`)

F-505 cites walk's `interpreter/evaluator/tasks/BaseTask.java:77`, the line that gives a child its place. The change moves it to `:84`; `record.md` says so now.

## The other questions

- **Did the test come first?** Yes. The transcript holds the walk run at 18:09 and the compiled run at 18:10 on the unedited code, each after its `Expected failure:` line and each failing as the line says, and the passing runs after the last edit of code. Step 1 has no program that shows it; `CurrentTaskJUTest` and its control do.
- **Does each test say what the specification says?** The draws after a conflict and after `abort()`: `atomic.tex:90-93`, `transactions.tex:15-18`. The draw after a block that an exception left is a guard: it passes on both codes. The pins of the draws are the old code's at one thread without a retry, which my programs' equality of old at one thread and new at every schedule confirms.
- **Is it where it belongs, and complete?** The two run times each keep the place where the transaction begins. Every way in which a compiled block starts again goes through `BaseTask.leaveTransaction`, and every way in which walk's does goes through `FortressTaskRunner.doItOnce` (`Evaluator.java:201`, `:224`). Finding 1 is the case left.
- **Is it the smallest change, and does it slow anything?** Two fields of a transaction and four assignments; under walk one small object for each evaluation of a block. `compute` does what `joinOrRun` did before.
- **Has a loud failure become a quiet value?** Off the pool, a generated task's `compute()` ended in a `ClassCastException` at its first instruction; it now runs its body, and a body that asks for the task still fails there. The section asks for that. A block whose own draw decides that it aborts, which ended on the base, never ends now: the report lists it, and `transactions.tex:20-23` names such a block.
- **Is the record true?** I opened each `file:line` that the report cites. `grep` for `abort()` beside a draw finds the three tests of the rung and no other program, as the report says.
- **The checker.** Not touched.

## The runs after the last edit

    harness-one.sh, DrandomAtomicRetry, DrandomTryAtomicWalk, DrandomScheduleFreeWalk, DrandomSpawnWalk     OK (4 tests)
    ONE_JVM=1 junit.sh, compiler_tests: DrandomAtomicRetryCompiled, DrandomScheduleFreeCompiled, the new
      pair, NestedAtomicAbortCompiled, ExitOutOfAtomicCompiled, AtomicThrowRevertsCompiled and
      AlsoArmThrowsJoinsCompiled with their link tests                                                     OK (16 tests)
    CurrentTaskJUTest, ArrayStoreJUTest, ArmInLineJUTest, at FORTRESS_THREADS=1 and at 4                    OK (7), OK (8), OK (3), twice

## Points to report

- **A draw whose value changes for a program that has no conflict:** reached, as the report says, for a block that calls `abort()`; Finding 1 is a further shape of it, compiled.
- **A class file that differs and is no task's and no main class's:** not reached.
