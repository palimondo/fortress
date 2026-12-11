<!-- The three naive costs of a compiled microGPT step, on climb batch 40's run-2 tree (f3a61e53ab), probed 2026-12-11 by a delegated worker for the curator: for each cost, its cause in the code, why the team built it so, the smallest fix that keeps the team's design (a scratch patch), and its gain on C4's and C5's compiled step at 1 and 4 threads (walk's quick checks for the walk cost); then the three together, and four threads against one. Commands: session.sh, table.py, walk-session.sh and walk-table.py beside this file. -->

# The naive costs of a compiled microGPT step, and their fixes

Tree: `f3a61e53ab` (climb batch 40's run 2, merged and repaired), four worktrees seeded from `/home/user/fortress-base40b`: the base and one for each variant (a, b, and all three). The programs are the speed probe's hacked forms, C4h and C5h (`4db74d73cc:explorations/perf-probes/microgpt-compiled/REPORT.md`, section 2), since R-1435 and R-1436 still stand. `FORTRESS_LIBRARY=one`.

## 1. The answer

| cost | cause | fix (scratch patch) | gain at 1 thread, C4h / C5h | gain at 4 threads, C4h / C5h |
|---|---|---|---|---|
| (a) fresh lookup table | `CodeGen.openedSizeCall` emits `new BAlongTree` at the call (`CodeGen.java:9795-9797`), so every call at a run-time size misses and goes to the class loader | one static table per call site, made at its first run (`a-opened-size-table.patch`, 59 lines): the team's static tables' design | **5.6 ms (21 %)** / 0.2 ms (1 %) | 5.1 ms (16 %) / 1.2 ms |
| (b) a task where nothing forks | `genParallelExprs` makes each arm's task before `forkIfProfitable` asks whether to fork (`CodeGen.java:2567-2574`; `BaseTask.java:26-37`) | ask first (`BaseTask.armInLine`); where no fork, run the arm in line at its join under a reusable stand-in that takes the task's pedigree, its value taken at the group's start (`b-arm-in-line.patch`, 202 changed lines) | **2.7 ms (10 %)** / **2.2 ms (11 %)** | about 0 / about 0 |
| (c) walk's `do … also do` | `Evaluator.forDo` makes every block a `TupleTask`, with no `TupleTask.worthSpawning` test (`Evaluator.java:252-295`) | the team's tuple test in `forDo` too (`c-walk-do-worth-spawning.patch`, 19 lines) | walk: no gain measured (step 2 within the rounds' spread) | walk: step 2 slower in 5 of 6 pairs |
| all three | | the three patches together | **8.4 ms (31 %)**: 26.9 → 18.2 ms / **2.2 ms (11 %)**: 20.0 → 17.7 ms | 5.3 ms (17 %): 31.9 → 26.9 ms / 1.2 ms: 23.0 → 21.7 ms |

These are the compiled step's minimum time (step and Adam, steps 100 to 300 of a 300-step run) in the session of the final patches: three rounds, each running the four trees in turn, at a load of 1.8 to 3.7; a gain is the median of the rounds' paired differences. Section 5 gives why the minimum, the medians, and two more sessions that agree: six rounds with (b)'s first form (a 5.4, b 3.1 and 2.5, all three 8.2 and 2.6 ms at one thread), and four more C5h rounds at one thread (b 2.3, all three 2.7 ms). Each patched tree compiled its own one library, and all 156 timed runs printed the goldens' losses at steps 1 and 2.

- **(a)** removes the lookups: 9,628 misses in 40 steps of C4h become 24, one for each distinct instance (the speed probe's counting shadow, section 2). Its gain equals the speed probe's class-path shadow (5.75 ms). C5h makes about 3 such calls a step, so it gains little. A rung could take it test first: `a-test-OpenedSizeTableJUTest.patch` fails on the base and passes with the fix (section 6).
- **(b)** removes the task object of every arm that does not fork, while every arm stays a child in `DeterministicRandom`'s pedigree, numbered in the same order, as the team's design needs: its first form, which took the pedigree's value at the join, failed `DrandomScheduleFreeCompiled` (section 3). At four threads most arms fork, so it gains nothing there. It is not small (two runtime classes and the code generator, and the arm's code compiled twice): described for a rung in section 6, not written test first.
- **(c)** is the team's own test, but walk's quick checks do not show its cost: at one thread the two forms are within the rounds' spread, and at four the fix was slower in 5 of 6 pairs, read as lost parallel slack. Not worth taking for speed as it stands (section 4).
- **Four threads stay slower than one.** With all three patches, C4h's step is 26.9 ms at four threads against 18.2 ms at one, and C5h's 21.7 against 17.7 (minima, same session); the base's gaps are 5.1 and 3.0 ms, so the fixes widen them, since (b) saves at one thread only. `FORTRESS_SPAWN_THRESHOLD=0` against the default 5 changes the four-thread step by less than 1.5 ms. What remains is inferred to be the grain of the forked work (section 5): the matrix product forks down to single elements (F-356), which the other probe measures. The fix is a grain, not small: described.

## 2. Cost (a): a fresh table of instances at every call at an opened size

### The cause

A call of a generic function whose static arguments hold a size that the checker opened (the fresh `n#k` of a value passed where `N[\n\]` is expected, as `reflect(n)` gives) is compiled by `CodeGen.openedSizeCall` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9728`). It instantiates the callee when the call runs, through `RTHelpers.loadClosureClass(BAlongTree, String, RTTI...)`. The table that it hands over is made at the call itself, each time the call runs (`CodeGen.java:9795-9797`):

    mv.visitTypeInsn(NEW, Naming.CACHE_TABLE_TYPE);
    mv.visitInsn(DUP);
    mv.visitMethodInsn(INVOKESPECIAL, Naming.CACHE_TABLE_TYPE, "<init>", "()V");

So the table is always empty, and every call takes the miss path of `RTHelpers.loadClosureClass` (`runtimeSystem/RTHelpers.java:160-182`): the class name is built with `Naming.mangleFortressIdentifier`, which runs regular expressions; the class loader is asked for the class (`RTHelpers.java:128-158`), and `InstantiatingClassloader.loadClassHoldingLock` searches its whole load history, a `Vector<String>`, under a lock (`InstantiatingClassloader.java:110`, `:250-261`); then `cl.newInstance()` makes a new closure object, which the table, dropped after the call, keeps for nobody.

In C4 the site is `Array1`'s `opr[r: Range[\ZZ32\]]` (`Library/FortressLibrary.fss:2712-2717`), whose `__subarray(self, N[\0\], s, l, m)` takes the `reflect`ed sizes, reached from the row views' `[:] :=` (`Library/FortressLibrary.fss:2468-2479`): about 240 calls a step (the speed probe's count, `4db74d73cc:explorations/perf-probes/microgpt-compiled/REPORT.md`, section 5).

### Why it was built so

The team's design keeps instances in tables that outlive the call. The component class holds one static final table for each top-level overloaded generic function, made in its static initializer, "to avoid always invoking the classloader" (`CodeGen.java:2942-2979`, the team's comment "Dynamic inference caching tables"); a dispatch method's generic arm reads it with `GETSTATIC` (`compiler/OverloadSet.java:1866-1869`); a generic method's finder keeps its own static table (`CodeGen.java:3786-3871`, `generateGenericMethodClosureFinder`, whose comment shows `private static BAlongTree sampleLookupTable`). Every table of the team's is a static field.

`openedSizeCall` is the revival's, from `c27be39363` (climb batch 39b's rung S, "a size made at run time"). Its comment says that it instantiates the callee "as a dispatch method's generic arm instantiates its declaration (OverloadSet, RTHelpers.loadClosureClass)", but it makes the table in place of reading one. Neither the comment nor the commit gives a reason. Read in the code: the callee of such a call need not be an overloaded top-level function, so no component table need exist for it, and the call site is often inside a template class (here `Array1⟦⟧$DefaultTraitMethods`, a generic trait's springboard), where a field must be declared on the class being written. The fresh table was the shortest way to satisfy `loadClosureClass`'s signature, not a choice against the design.

### The fix (`a-opened-size-table.patch`, 59 lines)

One table per call site, a static field of the class that holds the call, made at the site's first run by a synchronized static method beside it: the pattern of `CodeGen.genericNumeralPlace` (`CodeGen.java:9426-9462`), which already keeps a per-instantiation value in a template class this way. The key stays the team's, the hash of the static arguments' descriptors, and a per-site table holds the instances of one callee, as the component's table holds one function's. In an interface, which can hold no such method at this class-file version, the old fresh table remains (read in the code, not counted: a trait's bodies are compiled into its springboard class, an abstract class, not into the interface). The patch adds `openedSizeTable()` and a component-wide counter for the field names; `openedSizeCall` calls it in place of the three lines above.

The patched library's `Array1⟦⟧$DefaultTraitMethods` holds the tables (`javap -p -c` on the class from variant a's `fortress.FortressLibrary.jar`):

    public static com.sun.fortress.runtimeSystem.BAlongTree \=openedSize\%table\%8;
    47: getstatic     #65   // Field "\\=openedSize\\%table\\%8":Lcom/sun/fortress/runtimeSystem/BAlongTree;
    55: invokestatic  #70   // Method "\\=openedSize\\%table\\%init\\%8":()Lcom/sun/fortress/runtimeSystem/BAlongTree;

### The gain

The speed probe's counting shadow (`shadow-count-lookups.patch`, beside this file), 40 steps of C4h at one thread, `run.sh <tree> steps c4h 1 40 count-c4h cn`:

    base:      DIAG loadClosureClass(RTTI[]) calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623
    variant a: DIAG loadClosureClass(RTTI[]) calls 603852 misses 24 distinct miss keys 24 distinct trees 16

Every distinct instance now misses once, in one of 16 tables, where before each call missed in a table of its own. The base's line is the speed probe's, to the digit.

The timed pairs: in the final session (section 5, three rounds) C4h's minimum step goes from 26.87 to 21.08 ms at one thread, a gain of 5.59 ms (21 %), and C5h's by 0.23 ms. The first session's six rounds (`table.py tmp/naive/out 100 min`):

    ## c4h at FORTRESS_THREADS=1: min ms of step + Adam over steps >= 100
    base    26.29   26.73   26.78   26.15   26.34   25.81   median   26.32
    a       23.05   21.13   20.95   21.39   20.87   20.48   median   21.04   base - a per round:   3.25   5.59   5.82   4.77   5.47   5.33   median   5.40 ms ( 20.5% of base)
    ## c5h at FORTRESS_THREADS=1: min ms of step + Adam over steps >= 100
    a       19.64   19.40   19.24   19.64   19.21   18.66   median   19.32   base - a per round:   0.71   0.40   0.44   0.75   0.21   1.37   median   0.58 ms (  2.9% of base)

At four threads C4h gains 5.1 ms in the final session and 6.9 ms in the first (minima), as much as at one or more; read in the code, not measured apart: a miss also takes the class loader's locks (`InstantiatingClassloader.loadClass`, `synchronized (getClassLoadingLock(name))`, `:250-255`, and the `Vector`'s own in `history.contains`), which the workers share.

## 3. Cost (b): a task object for every arm, also where nothing forks

### The cause

Compiled, every group of parallel parts (the arms of `do … also do … end`, which also carry the one library's split of a parallel range, the elements of a forked tuple, the operands or arguments that `ParallelismAnalyzer` marks) goes through `CodeGen.genParallelExprs` (`CodeGen.java:2515-2600`; its loop over the arms after the first, `:2544-2575`). Arm 0 is compiled in place. For each other arm it emits, at the group's start:

    new <task class>(free variables)       // CodeGen.java:2567, constructWithFreeVars
    dup; astore t_i
    invokevirtual forkIfProfitable          // :2574

and at the arm's join `t_i.joinOrRun()` and `getfield result` (`:2593-2596`). The decision to fork is made only after the task exists: `forkIfProfitable` (`runtimeSystem/BaseTask.java:165-174`) forks only where `unsafeWorthSpawning()` holds (`:142-145`: more than one thread, and a surplus of queued tasks of at most `FORTRESS_SPAWN_THRESHOLD`, 5); otherwise `joinOrRun` (`:175-221`) runs the task's `compute()` in line. At one thread `unsafeWorthSpawning()` is always false, so every task is made, run in line, and dropped. Each costs more than its bytes: the constructor `BaseTask(BaseTask)` (`:83-94`) reads the current task and takes its pedigree (`makeNewChild`, `MagicNumbers.trulyRandomLongNumbers`), the generated `compute()` writes the worker's `volatile` current-task field (`BaseTask.setTask`, `CodeGen.java:6635-6660`), and `joinOrRun` writes it back. Since `compute()` stores `this` in that field, the task escapes and HotSpot cannot scalar-replace it.

In the step, these are the matrix product's `do … also do` arms, which recurse to single elements (F-356), and the range splits: 25 to 27 % of the allocated bytes and 12 % of the samples at one thread in the speed probe (its section 4).

### Why it was built so

- `BaseTask.java:26-37`: "We shy away from the 'easiest thing of all': forking in the constructor. Given the plethora of final fields in the usual Fortress task, such a step would be a memory model disaster! Instead, we generate code like: `Fib$task0 tmp = new Fib$task0(arg); tmp.forkIfProfitable(); … tmp.joinOrRun();`". The object is made first so that it is fully built before any other thread can see it; the profitability test is a method of the made task.
- `d6bf064d50` (Jan-Willem Maessen, 2009-07-27): "Task spawning no longer requires an arraylist and proceeds straightforwardly; one task in each parallel group is performed in line and doesn't require a task class to be generated." This brought `worthSpawning`, `forkIfProfitable` and `joinOrRun`, and arm 0 in line: the team's own step against the cost of tasks.
- `56d7b89811` (Maessen, 2009-12-11) made `numThreads` and the new `FORTRESS_SPAWN_THRESHOLD` static final, and says of the threshold: "This setting is meaningless if FORTRESS_THREADS=1, as no task is ever spawned in that case." The team knew that nothing forks at one thread; the object was still made.
- `268718eea9`, `655354e47f`, `1642a5d12c` (Claire Alvis, July 2012) gave each task a pedigree, in the constructor, for `DeterministicRandom` (`nativeHelpers/DeterministicRandom.java:51-56`, the prelude's `drandom`): a draw is a function of the current task's pedigree, so that it does not depend on the schedule. This is the reason that an unforked arm cannot simply run in its parent's task: the arm must still be a child in the pedigree. `compiler_tests/DrandomScheduleFreeCompiled.fss` asserts it (4114035 at every schedule).

So the design is: make the task, then ask; every arm after the first is its own task, a child in the pedigree, joined in order; never fork in a constructor.

### The fix (`b-arm-in-line.patch`, 202 changed lines)

Ask the same question before the task is made, and where the answer is no, run the arm in line at its join, as arm 0 runs, under a stand-in that is the child that its task would have been:

- `BaseTask.armInLine()`: in the pool and `!unsafeWorthSpawning()`, exactly the case in which `forkIfProfitable` neither forks nor hands the task to the pool. Outside the pool (a class initializer), the task is made as before.
- `BaseTask.childGamma()`, called where the task would have been made, at the group's start: the current task's `makeNewChild()`, the pedigree's value that the task's constructor takes. The code generator keeps it in two `int` locals (its compiler locals take one slot each) until the join.
- `BaseTask.enterArmInLine(high, low)` and `leaveArmInLine(saved)`: the worker keeps one reusable stand-in, `BaseTask.ArmInLine`, for each depth of arms in line (`FortressTaskRunner.pushArmInLine`). `enterArmInLine` gives it what `BaseTask(BaseTask)` gives a new task, the transaction, the depth, the next magic number and that gamma, and makes it the current task; `leaveArmInLine` makes the parent current again, as `joinOrRun` does. A draw of `DeterministicRandom` in the arm, and a task that the arm makes, see the same pedigree whether or not the arm was forked.
- `CodeGen.genParallelExprs`: at the group's start, `if armInLine() then (gamma := childGamma(); t_i := null) else make, store, forkIfProfitable`; at the join, `if t_i = null then run the arm here (runArmInLine) else joinOrRun, result`. `runArmInLine` wraps the arm in `enterArmInLine`/`leaveArmInLine` with a catch-all handler that restores the current task and rethrows. `joinForkedArms`, the group's abrupt path, skips a null task.
- The task class is still generated, and the fork path is unchanged: where a fork can pay, the code is the team's code.
- An arm that holds a `try`, a `label` block or an `atomic` block or expression keeps the old path (`mayRunInLine`): its handler resumes with an empty operand stack, and the results of the arms before it can be on the stack at its join (R-322 is the same wall for a call's later arguments).

**The pedigree's order is part of the design.** The first form of this patch took the gamma at the join, in `enterArmInLine`. Then arm 0's own children were numbered before the later arms, not after them as the constructors at the group's start number them, and `DrandomScheduleFreeCompiled` failed at four threads (`junit.sh`, `ONE_JVM=1`, b tree):

    FAIL:  4110706 =/= 4114035; the sum where each node draws before its group, which no unrestored task reaches
    Tests run: 39,  Failures: 1,  Errors: 0

The form in the patch takes it at the group's start; the same 39 tests pass (`OK (39 tests)`), and the program prints `PASS` at `FORTRESS_THREADS=1`, where every arm runs in line, and at 4 (section 6). The timed session's six rounds ran the first form; three later rounds ran this one (section 5).

The arm's code is now compiled twice, in its task class and in line. Numeral sites and closures inside it get a second copy (a program's own numeral coercion in such an arm would run twice in the static initializer, against P-176's one value made once). The quick checks print the same losses and gradients in every variant (section 5).

### The gain

The final form, in the final session (section 5, three rounds, minima): C4h 26.87 → 23.54 ms at one thread (2.74 ms, 10 %), C5h 20.01 → 17.78 ms (2.20 ms, 11 %), and in four more C5h rounds 2.33 ms (12 %); at four threads −0.55 and 0.48 ms. The first form, in the first session's six rounds (`table.py tmp/naive/out 100 min`):

    ## c4h at FORTRESS_THREADS=1
    b       23.35   23.36   23.63   23.82   23.39   22.26   median   23.38   base - b per round:   2.95   3.37   3.15   2.33   2.95   3.55   median   3.05 ms ( 11.6% of base)
    ## c5h at FORTRESS_THREADS=1
    b       17.98   17.98   17.10   17.55   17.62   16.82   median   17.59   base - b per round:   2.38   1.81   2.58   2.85   1.80   3.21   median   2.48 ms ( 12.5% of base)
    ## c4h at FORTRESS_THREADS=4
    b       51.55   46.32   36.57   36.47   32.90   30.88   median   36.52   base - b per round:   2.57   5.76   1.25   1.36  -1.55  -0.01   median   1.31 ms (  3.5% of base)
    ## c5h at FORTRESS_THREADS=4
    b       37.72   37.15   21.22   21.08   21.75   20.03   median   21.49   base - b per round:  -0.95   1.22  -1.83   1.22  -0.01   1.94   median   0.61 ms (  2.7% of base)

At one thread every arm after the first that holds no handler now runs in line, and the step loses 12 % in both programs, about what the speed probe sampled in the task code (12 %). At four threads the idle workers keep the surplus of queued tasks low, so `armInLine()` is false for most arms, the task is made and forked as before, and the gain is within the spread. The share of allocated bytes was not measured again (no JFR run here).

The patch keeps the pedigree: `compiler_tests/DrandomScheduleFreeCompiled` passes on the b tree (section 6), with the compiled tests of groups, exits, `atomic` arms and forked arguments.

## 4. Cost (c): walk makes every arm of `do … also do` a task

### The cause

`Evaluator.forDo` (`interpreter/evaluator/Evaluator.java:252-295`) makes a `TupleTask` for every block of a group of two or more and runs them with `TupleTask.invokeAll`, whatever the pool's state. Each `TupleTask` is a walk `BaseTask` with its own environment (`TupleTask.compute`: `eval.e.extendAt(expr)`, a new `Evaluator`), forked and joined by `invokeAll`, and the current task is set and restored round it. The one library splits a parallel range into `do … also do` blocks (`Library/RangeInternals.fss`; F-350), and its matrix product recurses through such groups, so every parallel `for` loop and every product of the model pays this at every level of its split.

For a tuple's elements and a call's arguments, `evalExprListParallel` (`Evaluator.java:350-376`) asks first: `if (sz < 2 || !TupleTask.worthSpawning()) evalExprList(...)`, where `TupleTask.worthSpawning()` is `ForkJoinTask.getSurplusQueuedTaskCount() <= 3` (`tasks/TupleTask.java:119-121`). `forDo` has no such test (F-350).

### Why it was built so

`426b7f10e0` (Jan-Willem Maessen, 2009-04-07, "[interpreter] Tweaked spawning a bit, added depth-bounding for tuples. Ever-so-slight performance improvement.") added `TupleTask.worthSpawning` and the test in `evalExprListParallel`, and in the same commit only reformatted `forDo` and moved its exception handling into `getResOrException`. The history shows no reason for leaving `forDo` out; read as an omission of a tuning pass that looked at tuples (its title says "for tuples"), not a decision. The compiled path asks for every arm (`forkIfProfitable`), so the two paths differ here.

### The fix (`c-walk-do-worth-spawning.patch`, 19 lines)

Ask the team's question in `forDo` too: where `!TupleTask.worthSpawning()`, run the blocks here, in order, each as its task would run it (an atomic block as `forAtomicExpr` of its atomic expression, any other in a new `Evaluator` over `extendAt(block)`), and return `()`. A block that completes abruptly ends the group and the blocks after it do not run, as an element does in `evalExprListParallel`'s sequential path and as an arm not yet forked does compiled (F-350); `Specification/basic/evaluation/parallelism.tex:102-107` allows it ("Every thread in the group will either not run at all, complete …"). Walk has no pedigree, so no stand-in is needed.

### The gain

`walk-session.sh` ran the tree's own `mg-run.sh` (the three quick checks under walk, each from an empty private cache) in the base tree and in the tree with all three patches (walk runs only (c)), at one and four threads, two rounds, the variants' order reversed in the second. `walk-table.py tmp/naive/walk`, the ms of each check's second timed step (its own total in seconds), and the load at its start:

    ## MicroGptFlatQuick at FORTRESS_THREADS=1
    base    7296 ( 27) rc=0 3.46 |   7377 ( 27) rc=0 1.95
    abc     7382 ( 28) rc=0 2.08 |   7326 ( 28) rc=0 2.29
    ## MicroGptAplQuick at FORTRESS_THREADS=1
    base    7509 ( 28) rc=0 2.54 |   7713 ( 30) rc=0 1.83
    abc     7186 ( 27) rc=0 1.90 |   8412 ( 30) rc=0 2.27
    ## MicroGptQuick at FORTRESS_THREADS=1
    base    6706 ( 21) rc=0 2.14 |   8974 ( 26) rc=0 2.10
    abc     6842 ( 21) rc=0 1.86 |   7710 ( 24) rc=0 2.16
    ## MicroGptFlatQuick at FORTRESS_THREADS=4
    base    6783 ( 54) rc=0 1.80 |   7317 ( 59) rc=0 6.62
    abc     6268 ( 57) rc=0 2.88 |   9626 ( 59) rc=0 3.08
    ## MicroGptAplQuick at FORTRESS_THREADS=4
    base    5800 ( 55) rc=0 2.58 |   7484 ( 65) rc=0 3.92
    abc     7323 ( 62) rc=0 2.92 |   7742 ( 53) rc=0 7.11
    ## MicroGptQuick at FORTRESS_THREADS=4
    base    4111 ( 27) rc=0 2.78 |   5015 ( 33) rc=0 3.60
    abc     5122 ( 32) rc=0 2.78 |   6538 ( 32) rc=0 6.34

All 12 runs passed their 7 checks (`-- ALL PASS`, `rc=0`).

- At one thread the two forms differ by less than the spread between rounds (MicroGptQuick's base, 6706 and 8974 ms). Walk's step costs seconds of interpretation; a `TupleTask` and an `invokeAll` per group are too small a share to show. Read, not measured: at one thread, the one worker's deque holds a task for each enclosing group not yet joined, so the test cuts in only below depth 3 of a split; the one library splits a range only above 16 elements (F-350), so most of the step's loops make no group at all.
- At four threads the fixed form's second step was slower in 5 of 6 pairs, by up to 31 % (MicroGptFlatQuick's second pair, 9626 against 7317 ms, at loads of 3.1 and 6.6). Inferred, not measured apart: where the local deque holds more than 3 surplus tasks, the fix runs a group's blocks one after another on that worker, and a worker that falls idle later finds nothing to steal below it; the `TupleTask` path keeps every block stealable. With walk's large blocks the slack is worth more than the task.
- The fix keeps walk's tests of groups green: `harness-one.sh` on `AlsoDo`, `AtomicNestedReadsKeptWalk`, `LocalFunctionGenericContextWalk`, `atomic5`, `zeno`, `ParRangeGrainWalk`, `ExitOutOfAtomicWalk`, `LateExitDiscardsAtomicWalk`, `LocalRevertsInAtomicWalk`, `FileWriteStreamParallelWalk`, `NestedReductionFusion` in the abc tree: `OK (11 tests)`.

The fix is small and the team's own, but the quick checks do not ask for it, and at four threads it may cost. A rung that wants the two paths alike (P-180; the compiled path asks `forkIfProfitable` for each arm) can take it test first only through a test that observes no value: a group's blocks may run in any order, and the spec lets a block not run at all after another completes abruptly (`Specification/basic/evaluation/parallelism.tex:102-107`), so no Fortress program tells the two forms apart reliably.

## 5. The three together, and four threads against one

### How the step was timed

`session.sh` runs the speed probe's drivers (`C4Steps`, `C5Steps`: the quick check's model, weights and documents, one document a step, then Adam, 300 steps) through `run.sh <tree> steps`, in rounds; each round runs C4h and C5h at 1 and 4 threads, and at each the four trees one after another: `base`, `a`, `b`, `abc` (all three patches; (c) does not touch the compiled path, so `abc` is a and b compiled). Every run printed the goldens' losses at steps 1 and 2 (3.365966947584851, 3.4242727838717717) and ended `rc=0`.

The machine was shared. Under a load of 9 to 13 on 4 CPUs (the first session's rounds 1 and 2), the median step of a run moved by up to 9 ms from round to round, and paired differences changed sign; the minimum over the steady steps did not (C4h's base minimum lay between 24.4 and 27.1 ms in all nine rounds of the two full sessions). Time slices of other processes only add to a step, so the minimum stands for the step's own cost; the medians are given beside it. A gain is the median, over the rounds, of the difference inside each round, which is not the difference of the medians.

### The final patches (`tmp/naive/out2`, three rounds, load 1.8 to 3.7)

Minimum (`table.py tmp/naive/out2 100 min`), ms of step and Adam, the gain in brackets:

| program, threads | base | a | b | abc | base − abc |
|---|---|---|---|---|---|
| C4h, 1 | 26.87 | 21.08 (5.59) | 23.54 (2.74) | 18.24 (8.36) | 31 % |
| C4h, 4 | 31.93 | 26.64 (5.06) | 32.74 (−0.55) | 26.86 (5.33) | 17 % |
| C5h, 1 | 20.01 | 19.73 (0.23) | 17.78 (2.20) | 17.70 (2.16) | 11 % |
| C5h, 4 | 23.04 | 20.91 (1.18) | 22.27 (0.48) | 21.72 (1.19) | 5 % |

Median (`table.py tmp/naive/out2 100 median`):

| program, threads | base | a | b | abc | base − abc |
|---|---|---|---|---|---|
| C4h, 1 | 30.11 | 23.81 (6.30) | 26.43 (3.61) | 20.65 (9.55) | 32 % |
| C4h, 4 | 40.27 | 33.49 (6.77) | 43.59 (−2.74) | 33.40 (7.45) | 19 % |
| C5h, 1 | 21.88 | 21.82 (0.06) | 23.75 (−1.21) | 23.27 (−1.40) | −6 % |
| C5h, 4 | 29.64 | 26.34 (2.93) | 28.68 (1.21) | 28.50 (1.20) | 4 % |

C5h's one-thread medians are the exception: two of the three `b` and `abc` runs had wide spreads (`steps.py`: the second `b` run's quartiles 21.0 and 30.1 ms around a minimum of 18.4). Four more rounds of C5h at one thread, base, b and abc only (`tmp/naive/out3`, load 2.3 to 2.5), settle it:

    ## c5h at FORTRESS_THREADS=1: min ms of step + Adam over steps >= 100
    base    20.19   20.44   19.82   19.91   median   20.05
    b       18.05   17.02   17.30   17.91   median   17.61   base - b per round:   2.14   3.42   2.52   2.00   median   2.33 ms ( 11.6% of base)
    abc     17.69   17.52   16.96   17.33   median   17.42   base - abc per round:   2.50   2.92   2.86   2.58   median   2.72 ms ( 13.6% of base)
    ## c5h at FORTRESS_THREADS=1: median ms of step + Adam over steps >= 100
    base    22.28   24.10   22.28   22.17   median   22.28
    b       20.03   19.54   19.65   20.11   median   19.84   base - b per round:   2.25   4.57   2.63   2.06   median   2.44 ms ( 11.0% of base)
    abc     19.51   19.41   19.33   19.13   median   19.37   base - abc per round:   2.77   4.70   2.96   3.03   median   2.99 ms ( 13.4% of base)

### The first session (`tmp/naive/out`, six rounds, (b)'s first form)

Six rounds ran before (b) was reworked (section 3); rounds 1 and 2 at a load of 8.9 to 13.1, round 3 at 2.2 to 8.7, rounds 4 to 6 at 2.3 to 4.1. Minimum (`table.py tmp/naive/out 100 min`):

| program, threads | base | a | b (first form) | abc | base − abc |
|---|---|---|---|---|---|
| C4h, 1 | 26.32 | 21.04 (5.40) | 23.38 (3.05) | 18.44 (8.23) | 31 % |
| C4h, 4 | 37.83 | 30.97 (6.86) | 36.52 (1.31) | 27.73 (10.21) | 27 % |
| C5h, 1 | 19.91 | 19.32 (0.58) | 17.59 (2.48) | 17.25 (2.60) | 13 % |
| C5h, 4 | 22.14 | 21.13 (0.98) | 21.49 (0.61) | 21.13 (1.07) | 5 % |

Its medians (`… median`) give the same picture at one thread: C4h a 4.98, b 3.81, abc 9.36 ms; C5h a 0.93, b 3.33, abc 3.57 ms. The two gains add up in C4h at one thread (5.40 + 3.05 = 8.45 against 8.23 measured together). The speed probe's base on the same machine and boot, 27.7 ms (median, load 0.3 to 5), matches this probe's base median in rounds 4 to 6, 28.76 ms.

### Four threads against one

| program | base, 1 thread | base, 4 threads | all three, 1 thread | all three, 4 threads |
|---|---|---|---|---|
| C4h, min | 26.87 | 31.93 | 18.24 | 26.86 |
| C4h, median | 30.11 | 40.27 | 20.65 | 33.40 |
| C5h, min | 20.01 | 23.04 | 17.70 | 21.72 |
| C5h, median | 21.88 | 29.64 | 23.27 | 28.50 |

(the final session; the first session's rounds 4 to 6 give the same order: C4h 26.15 / 31.35 / 18.55 / 26.08, C5h 20.03 / 21.97 / 17.21 / 20.71, minima.)

**Yes, four threads stay slower than one**, by 8.6 ms (C4h) and 4.0 ms (C5h) at the minimum with all three patches, more than the base's 5.1 and 3.0 ms: (b) saves at one thread only.

The spawn threshold is not the cause. Two rounds at four threads with `FORTRESS_SPAWN_THRESHOLD=0` against the default 5 (`tmp/naive/thr`, load 2.5 to 4.0, `table.py tmp/naive/thr 100 min`):

    c4h  base5 30.97  base0 30.85  abc5 26.30  abc0 26.09
    c5h  base5 21.23  base0 21.11  abc5 21.40  abc0 19.96

With idle workers stealing, the surplus of queued tasks stays near zero, so almost every arm forks whatever the threshold. What a fork buys is then the arm's work, and in the step the forked arms are mostly the matrix product's, which recurses down to single elements (the speed probe: 60 to 65 % of the step inclusive, its recursion's own code 30 to 33 %; F-356's Java model of the library's fork/join shape gets worse with threads). A fork, a steal and a join cost more than one boxed multiply-add. Inferred from those measurements and the threshold pairs, not measured apart: the brief leaves `mul` to the other probe.

The fix that would make four threads pay is a grain: fork only work large enough to repay the fork. It is not small. In the library, the matrix product would stop its split at a block size, as the one library's range split already stops at 16 elements (F-350); that is `mul`, the other probe's. In the code generator, a fork could be offered only where the arm's work is large, which the code generator cannot see for a recursive local function. So this probe describes it and writes none.

## 6. What a rung could take test first

- **(a), small: written test first.** `a-test-OpenedSizeTableJUTest.patch` adds `compiler/codegen/OpenedSizeTableJUTest.java`, in the form of `ForkByWorkJUTest`: it compiles a component whose `opened(): ZZ32 = size(mk())` opens a size (the program of `compiler_tests/NatOpenRun.fss`), reads the method `opened` from the jar, and asserts that it makes no `BAlongTree` and reads one from a static field. Run with the class in a scratch folder ahead of the tree's class path, against a private copy of `caches-one`, `FORTRESS_LIBRARY=one`:

      base tree:  1) testTheCallMakesNoTable … tables that the call of size makes, each time it runs expected:<0> but was:<1>
                  2) testTheCallReadsItsTableFromAStaticField … expected:<1> but was:<0>
                  FAILURES!!! Tests run: 2,  Failures: 2,  Errors: 0
      a tree:     OK (2 tests)

  The rung would add the test, see it fail, apply `a-opened-size-table.patch`, see it pass, and run the one-library track (its `OneLibraryRunArrayRunTimeSize` makes arrays at sizes computed at run time) and `compiler_tests/NatOpenRun`, whose call opens a size. No program can observe the fix: it changes speed only (and makes the callee's closure once per instance instead of once per call), so a bytecode test is its only test.
- **(b), not small: described.** 202 lines over `CodeGen`, `BaseTask` and `FortressTaskRunner`. A rung would take it test first in two parts: a bytecode test like `ForkByWorkJUTest` that a forked group's method asks `armInLine` before it makes the task; and run tests at `FORTRESS_THREADS=1`, where every arm runs in line, of what an arm in line must keep: the pedigree (`DrandomScheduleFreeCompiled`, which the suites run at four threads only), an exception out of an arm in line restoring the current task (a draw after it), and an `exit` out of one. Its open points: the arm's code is compiled twice (code size; a program's own numeral coercion inside such an arm runs twice in the static initializer, against P-176's one value made once); arms with a `try`, `label` or `atomic` keep their task (R-322's stack); the stand-in's `parent` field points at a reused object (nothing reads `BaseTask.parent` today: read in the code, `grep` of `runtimeSystem`).
- **(c), small but not worth it as it stands: described.** 19 lines. No Fortress program can tell its two forms apart (section 4), so its test would be a Java one that counts the `TupleTask`s of a deep group under a one-thread pool. The measurements argue against taking it for speed.
- **Four threads: not small: described** (section 5): a grain for the forked work.

## 7. How it was run, the machine, the loads, the limits

### The trees

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base40b /home/user/fortress-pnaive - f3a61e53ab   # base
    # and the same into /home/user/fortress-pnaive-a, -b, -abc, each then patched with git apply:
    #   a: a-opened-size-table.patch; b: b-arm-in-line.patch; abc: all three
    ant compileAll                                                    # each tree, under nice -n 19: BUILD SUCCESSFUL
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib \
        ProjectFortress/one_library_tests OneLibraryComponents.test   # each tree: OK (14 tests)
    explorations/perf-probes/naive-costs/run.sh <tree> build c4h      # each tree: link, quick check 7 of 7
    explorations/perf-probes/naive-costs/run.sh <tree> build c5h      # each tree: link, quick check 7 of 7

Each variant tree compiled its own one library with its own code generator, so the library's jars carry the patch (FortressLibrary's own compile took 136 s at a low load and 352 to 437 s under the batch's). The base tree's first library fill was killed by the kernel for lack of memory (`exit=137`; four other agents' JVMs held about 9 GB); it was run again.

`run.sh`, `C4Steps.fss`, `C5Steps.fss`, `steps.py` and the two hacks are the speed probe's (`4db74d73cc:explorations/perf-probes/microgpt-compiled/`), copied beside this report unchanged; `c4-r1435-hack.patch` and `c5-r1436-hack.patch` pass R-1435 and R-1436, which still stand at `f3a61e53ab`. Between `8f138278c7` (the speed probe's tree) and `f3a61e53ab`, only the checker's Scala changed (`git diff --stat 8f138278c7 f3a61e53ab -- explorations/run-c5 explorations/run-c4 Library ProjectFortress/LibraryBuiltin ProjectFortress/src`: `STypeChecker.scala`, `Functionals.scala`).

### The timed runs and the checks

    P=explorations/perf-probes/naive-costs; B=/home/user/fortress-pnaive
    $P/session.sh 3 300 $B/tmp/naive/out base=$B a=$B-a b=$B-b abc=$B-abc               # rounds 1-3
    FIRST_ROUND=4 $P/session.sh 3 300 $B/tmp/naive/out base=$B a=$B-a b=$B-b abc=$B-abc # rounds 4-6
    # (b) reworked, b and abc rebuilt; then the final session, and four more C5h rounds at one thread:
    $P/session.sh 3 300 $B/tmp/naive/out2 base=$B a=$B-a b=$B-b abc=$B-abc
    $P/run.sh <base|b|abc tree> steps c5h 1 300 <label> base                          # four rounds, tmp/naive/out3
    $P/table.py $B/tmp/naive/out 100 min        # and median; and ... min 4-6
    FORTRESS_SPAWN_THRESHOLD=<5|0> $P/run.sh <base|abc tree> steps <c4h|c5h> 4 300 <label> base   # two rounds, tmp/naive/thr
    $P/walk-session.sh 1 $B/tmp/naive/walk base=$B abc=$B-abc
    FIRST_ROUND=2 $P/walk-session.sh 1 $B/tmp/naive/walk abc=$B-abc base=$B
    $P/walk-table.py $B/tmp/naive/walk
    $P/run.sh <base|a tree> shadows; $P/run.sh <base|a tree> steps c4h 1 40 count-c4h cn   # the lookups counted
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <abc>/tmp/h1 ProjectFortress/tests/AlsoDo.fss …   # 11 walk tests: OK (11 tests)
    # in the b tree: the library order (five compiles, rc=0 each), then
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh groups ProjectFortress/compiler_tests \
        AlsoArmThrowsJoinsCompiled.test … LocalBindingForkedNumeralCompiled.test   # 21 files, OK (39 tests)
    ant testOnly -DtestPattern=ForkByWorkJUTest                                     # Tests run: 5, Failures: 0
    cd ProjectFortress; ../bin/fortress compile compiler_tests/DrandomScheduleFreeCompiled.fss
    FORTRESS_THREADS=1 ../bin/fortress run DrandomScheduleFreeCompiled               # PASS (and at 4: PASS)

### The machine

- `nproc` 4, `Intel(R) Xeon(R) Processor @ 2.10GHz`, family 6, model 207, `cpu MHz` 2100.000 on all four; boot 2026-12-11 04:19:36 (`uptime -s`): the speed probe's machine and boot, so its timings and these can be set side by side.
- JDK `OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)`; `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<tree>/tmp"`; the environment's `_JAVA_OPTIONS` adds `-XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock`.
- `FORTRESS_THREADS` 1 or 4, as each table says.

### The loads

The 1-minute load average at the start of each timed run (each run's file gives it, with the load at its end):

- compiled rounds 1 and 2 (09:39 to 09:55 UTC): 8.9 to 13.1, other agents' builds and library compiles;
- round 3: 2.2 to 8.7; rounds 4 to 6 (10:03 to 10:16): 2.3 to 4.1; the final session (11:02 to 11:15): 1.8 to 3.7; the four more C5h rounds (11:15 to 11:18): 2.3 to 2.5;
- the threshold pairs (10:16 to 10:20): 2.5 to 4.0;
- walk's quick checks (10:20 to 10:42): 1.8 to 7.1, each run's load in its table row.

### Limits

- **The programs are the speed probe's hacked forms**, C4h and C5h (R-1435, R-1436). Unhacked, C4's rank-3 product would also go through `[:] :=` and may make more calls at opened sizes (not measured: the unhacked form stops).
- **Rough timings, as the brief allows.** One machine, shared; minima and medians of single runs, paired within rounds. At four threads the load decides much of the figure.
- **The first session's six rounds ran (b)'s first form**, which took the pedigree's value at the join; the final form differs in where `makeNewChild` runs and in two `int` locals, and its seven rounds (three, and four of C5h) agree at the minimum (section 5).
- **No JFR run here**: the share of allocated bytes that (b) removes was not measured again.
- **(c) at four threads**: two pairs per check; the direction (slower) is consistent in 5 of 6, the size is not.

## Decisions

1. **Separate worktrees, each with its own build and one library**, rather than class-path shadows. (a) and (b) change the code generator, so the library's jars must be compiled by the patched compiler; a shadow of runtime classes alone (the speed probe's method) cannot carry them. Chosen: four trees seeded as the brief seeds the base, each patched with `git apply`, built, its `caches-one` filled by `OneLibraryComponents.test`, its programs linked by `run.sh build`. Alternative: one tree rebuilt per variant, which forbids interleaved pairs. No decision of the curator covers it.
2. **The minimum step as the headline figure.** The brief allows rough timings; under a load of 9 to 13 on 4 CPUs (the first session's rounds 1 and 2), medians moved by up to 9 ms and paired differences changed sign, while C4h's base minimum stayed within 2.7 ms over nine rounds. Both statistics are reported (section 5). Alternative: only medians from the low-load rounds (also given).
3. **Three sessions.** The first (six rounds; 4 to 6 added when the load fell, `FIRST_ROUND=4`) ran (b)'s first form; after (b) was reworked, b and abc were rebuilt and a final session of three rounds ran all four trees; four more C5h rounds at one thread settled that session's wide C5h medians. The answer quotes the final session. No round was dropped.
4. **(a) keeps a table per call site, not the callee's component table.** `__subarray` is overloaded, so `FortressLibrary` has a component table for each of its declarations (`CodeGen.java:2958-2979`), but `openedSizeCall`'s callee need not be overloaded, and its template name (`Naming.genericFunctionPkgClass(..., schema)`) is not the dispatch arm's (`OverloadSet.java:1876-1881`, which mangles it away from other overloads), so sharing that table could mix instances of two templates under one key. A per-site table holds one callee's instances, as each of the team's tables holds one function's. Its key keeps the team's assumption that the hash of the static arguments' serial numbers names one instance (`RTHelpers.java:160-166`), as every table of the team's does.
5. **(b) runs the arm in line in the parent's method, its code compiled a second time,** rather than moving each task's body into a static method that both `compute()` and the in-line path call. The static method would need a new kind of variable for a captured cell passed as a parameter (`VarCodeGen.MutableTaskVarCodeGen` reads a field of the task); the second compile reuses arm 0's path. Its cost is in section 3.
6. **(b) keeps a task for an arm with a `try`, `label` or `atomic`** (`mayRunInLine`), rather than clearing the operand stack around an arm in line.
7. **(c) is measured with walk's quick checks, as the brief asks,** though the skill's interpreter part says not to time walk; the brief's instruction was followed and the timing is reported as the brief's.
8. **The threshold pairs** (`FORTRESS_SPAWN_THRESHOLD=0` against 5 at four threads) were added to test whether the threshold, rather than the grain, keeps four threads slower.

## Defects

- **The lookup at an opened size (a)**: shown by the counting shadow and the pairs (section 2); draft row below. Its fix is `a-opened-size-table.patch`. Not filed: the brief allows no record edit.
- **A task for every arm where nothing forks (b)**: shown by the pairs (section 3). A cost of the design rather than a departure from the specification; draft row below.
- **Walk's `forDo` without the spawning test (c)**: the two paths decide differently whether a group's arms become tasks (F-350); the difference changes no value a program can observe reliably (section 4). Draft row below, with the measurement that the fix does not pay.
- **The first form of (b) changed `DeterministicRandom`'s numbers** (section 3): not a defect of the tree; a trap for any change that makes tasks lazily, recorded under "For FACTS".
- **No run shows it:** an arm in line's code is compiled twice, so a program's own numeral coercion in such an arm would run twice in the static initializer (P-176 asks for once). No test of this probe has such an arm.
- R-1435 and R-1436 still stand at `f3a61e53ab` (the hacks are needed to run C4 and C5 compiled).

## Points to report

The brief names none. Its rules were kept: no file of the main tree was touched, `main` was not pushed, no record file was changed, and while `pgrep -f 'mg-run.sh|checker-count'` printed anything no build or timing started (`run.sh` and `walk-session.sh` wait; one timed run waited 120 s). Builds and the library's compiles ran under `nice -n 19`; the timed runs at normal priority, as the speed probe's did.

## For FACTS

1. **(a) The fresh table.**
   - Fact: compiled, `CodeGen.openedSizeCall` makes a new `BAlongTree` at each call of a generic function at an opened size (`CodeGen.java:9795-9797`), so each call misses in `RTHelpers.loadClosureClass` and asks the class loader; a static table per call site, made at its first run (`a-opened-size-table.patch`), leaves one miss per distinct instance.
   - Limits: measured on C4h and C5h (`f3a61e53ab` with the speed probe's hacks), `FORTRESS_LIBRARY=one`; a site in an interface keeps the fresh table (a trait's bodies are in its springboard class: read in the code).
   - Would be got wrong: a worker who times a program with views' `[:] :=` charges 20 % of C4's step to the views.
   - Numbers: C4h, 40 steps: misses 9,628 → 24 (calls 603,852); C4h's step at one thread 26.9 → 21.1 ms (minimum, final session; −5.6 ms, 21 %; −5.4 ms over the first session's six rounds), at four −5.1 ms; C5h −0.2 ms.
   - Defect: draft row (a) below, not filed.
   - Evidence: measured; `run.sh <tree> steps c4h 1 40 count-c4h cn` on the base and a trees, and `session.sh`, on the machine of section 7; the test `a-test-OpenedSizeTableJUTest.patch` fails on the base and passes with the fix. Detail: sections 2 and 6.
2. **(b) The tasks where nothing forks.**
   - Fact: compiled, `genParallelExprs` makes every arm's task before `forkIfProfitable` decides (`CodeGen.java:2567-2574`), so at one thread every arm after the first is a task made, run in line and dropped. Asking `BaseTask.armInLine()` first and running the arm in line under a stand-in that takes the task's pedigree (`b-arm-in-line.patch`) takes 10 to 12 % off both programs' step at one thread (C4h −2.7 ms, C5h −2.2 to −2.3 ms, minima), nothing at four.
   - Limits: three rounds of the final form (four more of C5h) and six of the first form (section 5); the patch's own limits in section 6.
   - Would be got wrong: an arm run in line must take its pedigree's value where its task would have been made, at the group's start: taken at the join, `DrandomScheduleFreeCompiled` fails (4110706 against 4114035). Any lazy making of tasks meets this.
   - Evidence: measured (`session.sh`); `junit.sh groups` on 21 compiled tests of groups (`OK (39 tests)`), `DrandomScheduleFreeCompiled` run at 1 and 4 threads, `ForkByWorkJUTest`. Detail: section 3.
3. **(c) Walk's `do … also do`.**
   - Fact: walk's `Evaluator.forDo` makes a `TupleTask` for every block, with no `TupleTask.worthSpawning` test; adding the test (`c-walk-do-worth-spawning.patch`) does not change walk's quick checks at one thread beyond the rounds' spread, and made the second step slower in 5 of 6 pairs at four threads.
   - Limits: two rounds at each thread count, one machine, load 1.8 to 7.1.
   - Would be got wrong: a worker who takes the team's tuple test for the cost of walk's groups; its cost does not show in the model's checks.
   - Evidence: measured (`walk-session.sh`, `walk-table.py`); 11 walk tests of groups pass with it. Detail: section 4.
4. **Four threads against one, all three fixes.**
   - Fact: compiled, with the three fixes, four threads stay slower than one: C4h 26.9 against 18.2 ms, C5h 21.7 against 17.7 ms (minima, load 1.8 to 3.7), wider gaps than the base's (5.1 and 3.0 ms); `FORTRESS_SPAWN_THRESHOLD=0` changes the four-thread step by under 1.5 ms.
   - Limits: the hacked forms; three rounds of the final session, and the first session's rounds 4 to 6 in the same order.
   - Would be got wrong: a worker who tunes the spawn threshold to make threads pay; the grain of the forked work (the matrix product's recursion to single elements) is what remains, inferred.
   - Evidence: measured (`table.py tmp/naive/out2 100 min`, `tmp/naive/thr`). Detail: section 5.

## Draft rows

Each in the row template's form; numbers `?`; not filed (the brief allows no record edit). Each reproducer ran on this probe's trees. Each line passed `ledger.py add … --section "15. Performance and program shape" --ledger <copy> --history <copy>` on a copy of the ledger in `tmp/`, which numbered them 1457 to 1459 there; the third could go to "11. Parallelism, exceptions and control flow" instead.

    | ? | compiled, a call of a generic function at a size opened at run time (as `reflect(n)` gives) makes a fresh instance table at each call (`CodeGen.openedSizeCall`), so every call asks the class loader: about 240 calls in C4's step, 20 % of it | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/perf-probes/naive-costs/a-test-OpenedSizeTableJUTest.patch` | perf probe naive-costs | `CodeGen.java:9795-9797` at f3a61e53ab, against the team's static tables (`:2942-2979`, `:3786-3871`). Counting shadow, 40 steps of C4h: misses 9628, trees 9623; with a static table per call site (`naive-costs/a-opened-size-table.patch`), 24 and 16, and C4h's step 26.9 → 21.1 ms at one thread. From c27be39363. Walk does not run this code. |

    | ? | compiled, every arm of a parallel group after the first is made a task before `forkIfProfitable` decides, so where nothing forks (always at one thread) each arm's task is made, run in line and dropped: 10 to 12 % of C4's and C5's step at one thread | NEGATIVE-BOUNDED | design limit (codegen) | silent | `explorations/perf-probes/naive-costs/session.sh` | perf probe naive-costs | `CodeGen.genParallelExprs` (`CodeGen.java:2544-2597` at f3a61e53ab), `BaseTask.java:26-37`. Asking first and running the arm in line under a stand-in that takes the task's pedigree at the group's start (`naive-costs/b-arm-in-line.patch`) saves 2.7 ms of C4h's 26.9 and 2.2 of C5h's 20.0 at one thread, nothing at four. Taken at the join, the pedigree's order changes and `DrandomScheduleFreeCompiled` fails. |

    | ? | under walk, every block of a `do … also do … end` group becomes a `TupleTask` (`Evaluator.forDo`), with no `TupleTask.worthSpawning` test, while a tuple's elements and a call's arguments ask it, and the compiled path asks `forkIfProfitable` for each arm | NEGATIVE-BOUNDED | implementation gap (walk) | silent | `explorations/perf-probes/naive-costs/walk-session.sh` | perf probe naive-costs | `Evaluator.java:252-295` at f3a61e53ab against `:350-376`; the test came in 426b7f10e0 for tuples only. The test in `forDo` (`naive-costs/c-walk-do-worth-spawning.patch`) leaves walk's quick checks unchanged at one thread and slower at four in 5 of 6 pairs: the difference is in speed only, and the fix does not pay. |

## Commands

- **A test-first JUnit test outside the build**, so that the tree's build and caches stay: `javac -cp "$(FORTRESS_LIBRARY=one bin/fortress_classpath | tail -1)" -d <scratch> X.java`, then, from `ProjectFortress/`, `FORTRESS_LIBRARY=one FORTRESS_CACHES=<copy of caches-one> java $JAVA_FLAGS -Dfortress.caches=<same> -cp "<scratch>:<class path>" junit.textui.TestRunner <class>`. The test compiles against the one library and writes into the private copy only.
- **A lower statistic of a timed run**: `table.py <out> 100 min` (or `q1`), and `table.py <out> 100 min 4-6` for some rounds only.
- **More rounds after a session**: `FIRST_ROUND=4 session.sh 3 300 <out> base=<tree> …` (and `walk-session.sh`).
- **A draft row checked against the template without touching the ledger**: copy `explorations/fortress-gap-ledger.md` and its history into `tmp/`, then `ledger.py add ROW --section TITLE --ledger <copy> --history <copy-history>`; it prints the number it would get, or each rule broken.
- **A class file with a long Fortress name**: `unzip` refuses names over the file system's limit ("File name too long"); read it with Python's `zipfile` into a short name, then `javap -p -c`.

## Rules for the skills

- **When a probe times under a shared load, report the minimum step beside the median.** Here the base's minimum stayed within 1 ms over six rounds at loads of 2 to 13, while medians moved by up to 9 ms and pairs changed sign (section 5).
- **When a change makes tasks lazily, keep the pedigree's order:** take the child's `makeNewChild()` where the task would have been made. `DrandomScheduleFreeCompiled` catches the wrong order at four threads; the suites run only there.
- **`mg-run.sh` runs the three quick checks one after another** (its header: "one after another"), not in parallel as the interpreter part's "The model program" says; each took 20 to 80 s here.
- **When several probes fill `caches-one` at once, a library compile can be killed for memory** (`exit=137` in `junit.sh`'s output, the kernel's OOM kill). Check `OK (14 tests)` before linking, and run it again.

## Questions for the curator

1. **Take (a) in a rung?** It is small, follows the team's static tables, and has its test (section 6). Alternative: wait for the switch-over's work on run-time sizes. Recommended by this probe: take it.
2. **Take (b) in a rung, and with which form?** It saves 12 % at one thread and nothing at four; it compiles each arm twice. Alternatives: the form here; a form that moves each task's body into a static method (no second compile, a new kind of captured variable); or neither, waiting for a grain in the matrix product, which would make most of these arms go away.
3. **Leave (c)?** It is the team's own test, but walk's checks do not show its cost and it may cost at four threads. Alternatives: take it to make the paths decide alike (P-180), or leave walk as it is.

## Files

- `REPORT.md`: this report.
- `a-opened-size-table.patch`, `a-test-OpenedSizeTableJUTest.patch`, `b-arm-in-line.patch`, `c-walk-do-worth-spawning.patch`: the patches, against `f3a61e53ab` (`git apply`).
- `session.sh`, `table.py`: the compiled timed pairs and their table. `walk-session.sh`, `walk-table.py`: walk's quick checks and their table.
- `run.sh`, `C4Steps.fss`, `C5Steps.fss`, `steps.py`, `c4-r1435-hack.patch`, `c5-r1436-hack.patch`, `shadow-*.patch`: the speed probe's, unchanged, so that `run.sh` finds them beside it.

The run outputs (`tmp/naive/out`, `out2`, `out3`, `walk`, `thr` under `/home/user/fortress-pnaive`) and the four trees' builds and caches are not committed.
