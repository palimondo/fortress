# Rung E of climb batch 39d: the code generator's exits, finally clauses and tasks, a field read in a later field and a dispatch method's order

- problem: the review queue's triage of 2026-12-08, items 562, 501 and 511 (`explorations/reviews/review-queue-triage-2026-12-08.md:54-60`), and R-1349 and R-996 routed to run 4 (`explorations/reviews/batch-39c-review.md:156-170`); the rows' reproducers at `explorations/fortress-gap-ledger.md:1154`, `:1171`, `:1174`, `:1276`, `:1292`, `:1380`
- spec: `Specification/basic/expressions/try.tex:84-100`; `Specification/basic/expressions/label.tex:39-78`; `Specification/basic/expressions/atomic.tex:59-70`; `Specification/basic/evaluation/parallelism.tex:68-70`; `Specification/basic/objects.tex` "Field Declarations"; the dispatch order and `drandom`: none (`grep -rni 'random\|identity hash' Specification/basic` names neither)
- precedent: `CodeGen.joinForkedArms` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2435`) for a handler of every `Throwable` that keeps the escaping one in a compiler local; `BaseTask.joinOrRun`'s forked branch (`ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java:196-222`) for the restore; `LocalTransactionCheckJUTest` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/LocalTransactionCheckJUTest.java:69`) for a JUnit test that reads a compiled class; `TopSort.prioritized` (`ProjectFortress/src/com/sun/fortress/useful/TopSort.java:90`) and `CodeGen.PLACE_ORDER` (`CodeGen.java:1323`) for a comparator-ordered sort
- deviation: R-876's test asserts one sum against the schedule-free value, not two sums against each other (`ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.fss:14`); R-876's fix is in `BaseTask.joinOrRun` (`BaseTask.java:175-196`), not in the generated `compute`; R-1041's fix also edits `compiler/runtimeValues/LibraryNames.java:39`, a file the section does not name; a group unforks its unstarted arms on a JVM error before it joins (`BaseTask.java:137`)
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ParallelismAnalyzer.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java`; none else (`runtimeSystem/LabelExit.java` and `compiler/runtimeValues/LibraryNames.java` are the revival's: `git cat-file -e a874948ac:<path>` fails for both)

The rung took its seven steps in its section's order, one commit each, every test seen failing through the harness before its fix was built, and added one walk test for a defect that step 2 measured. One launch worked the rung. The worktree was seeded from `/home/user/fortress-base39d` (`seed-worktree.sh`, exit 0; the base build is `5591d372a1`, whose code is the base `4fda056c14`'s: `git diff --name-only 5591d372a1 4fda056c14` names no file outside `explorations/`, `.claude/` and `docs/`).

## What changed and why

| step | row | commit | file and member | test |
|---|---|---|---|---|
| 1 | R-890, R-891 | `a135d47f86` | `CodeGen.forTry` (`CodeGen.java:3048`) | `compiler_tests/FinallyOnEscape` (promoted from `XXXFinallyOnEscape`), `TryFinallyNoCatch` (promoted from `XXXTryFinallyNoCatch`) |
| 2 | R-1041 | `0d37c02012` | `CodeGen.forLabel` (`:2576`), `forExit` (`:2624`); `LabelExit.of`, `completed`, `leave` (`runtimeSystem/LabelExit.java:45-64`); `LibraryNames.exceptionClass` (`compiler/runtimeValues/LibraryNames.java:39`) | `compiler_tests/ExitAfterLabelCompletedCompiled`, rewritten |
| 2 | NEW-E-1 | `08b29740aa` | none (walk's half, measured) | `tests/XXXLateExitDiscardsAtomicWalk.fss` |
| 3 | item 501 | `90f4dff953` | `CodeGen.joinForkedArms` (`:2435`); `BaseTask.unforkIfNotStarted` (`BaseTask.java:137`) | `compiler_tests/GroupJoinsOnJvmErrorCompiled` |
| 4 | R-876 | `729d4a2527` | `BaseTask.joinOrRun` (`:175-196`) | `compiler_tests/DrandomScheduleFreeCompiled` |
| 5 | R-987 | `e5c65dcc46` | `ParallelismAnalyzer.forComponentDoFirst`, `for_RewriteFnAppOnly` (`compiler/codegen/ParallelismAnalyzer.java:202`, `:218`) | `compiler/codegen/ForkByWorkJUTest` |
| 6 | R-1349 | `8267b60524` | `CodeGen.forObjectDecl`'s field loop, step 4 (`:6061`) | `compiler_tests/FieldInitializerReadsEarlierField` (promoted from `XXXFieldInitializerReadsEarlierField`) |
| 7 | R-996 | `60eda9af65` | `OverloadSet.split`, `ARM_ORDER` (`compiler/OverloadSet.java:394`, `:502`) | `compiler/codegen/DispatchOrderJUTest` |
| 7 | R-996 | `85e5eb1568` | `CodeGen.dumpMethodChaining`, `inWrittenOrder` (`CodeGen.java:1107`, `:1193`) | `compiler/codegen/ForwarderOrderJUTest` |

1. **R-890.** `forTry` emitted the `finally` block once, after the label that the block's normal completion and a taken `catch` reach; the rethrow and `throwForbiddenException` threw before it, an exit (a `LabelExit`, no `FException`) passed it, and a `catch` body that threw skipped it. Now one copy of the `finally` block runs after the normal ways, and a handler of every `Throwable` (type `null`) over the block and its clauses, written after the clauses' code so that nested entries come first, keeps the escaping throwable in a compiler local, runs the same copy, and throws it on. A `try` with only a `finally` clause no longer installs the `FException` handler that fell into the `finally` block with the exception on the stack, which was R-891's `VerifyError`. One copy, not one per way out as javac writes, since a `finally` block can hold a function expression or a local declaration whose class or name a second copy would write again.
2. **R-1041.** `LabelExit.Target` records, in a `volatile` field, that its evaluation of the label block has completed: `forLabel` marks it after the body completes normally, and its handler, which now takes every throw, marks it and answers its own exit's value or throws anything else on (`LabelExit.leave`). `forExit` calls `LabelExit.of`, which returns the `LabelExit` while the evaluation runs and, once it has completed, the library's `LabelException` as an `FException` (`Utility.makeFortressException("LabelException")`), which a `catch` takes and an `atomic` block's handler treats as any exception (`BaseTask.leaveTransaction`: `TXLeave`, the writes discarded). The prelude declares `LabelException` in `CompilerLibrary` (`Library/CompilerLibrary.fss:191`), as it does `FailCalled`, so the prelude's copy of `LibraryNames.exceptionClass` names that class; the one library's copy (`ProjectFortress/src-one/...`) already names `FortressLibrary`. The test covers a label block that completed normally, by its own exit and by an exception, and the discarded write.
3. **Item 501.** The handler of a group skipped the joins on a `VirtualMachineError`. Now, for such an error, it takes back each arm that this thread forked and that has not started, last forked first (`ForkJoinTask.tryUnfork`, which succeeds for the top of the thread's own queue), so that no arm runs on a stack or heap that the error found exhausted, and then joins every arm, as for any exception; the first-exception rule (fork P1) and the analyzer's marking (fork P2) stand. `unforkIfNotStarted` sets the arm back to unforked, so that `joinIfForked` does not wait for a task that nothing will run. The triage's words are "cancels its other arms and joins them".
4. **R-876.** An unforked task runs inline through `joinOrRun`, whose generated `compute()` points the worker's current-task field at the task and never restores it, so the joiner's later draws advanced the finished task's pedigree and its later tasks took it as their parent. `joinOrRun` now saves and restores the field round the inline run, as its forked branch did round `join()`.
5. **R-987.** The analyzer added a function's name to its costly set when the visit reached the declaration, and `forFnDeclOnly` removed the declaration's node, not its name, so every function declared above a call counted and none below. `forComponentDoFirst` now runs a pre-pass over the whole component: for each named function, the loops (`While`, `For`) in its bodies and the names it calls (`_RewriteFnApp` of an `FnRef`, a function expression's body counting for the function that holds it); the costly set is the greatest set in which each function loops or calls one in the set, found by removing the others until nothing changes, so recursion and mutual recursion count. `for_RewriteFnAppOnly` counts a call where its function is in that set; the rest of the marking is unchanged. The unused `removeFromComputeIntensive` goes.
6. **R-1349.** The constructor's scope held the value parameters only, so an initializer that named an earlier declared field found no binding and `isSizeInValuePosition` read the `ZZ32` reference as a size, calling `CONST`. Each declared field now also enters the constructor's `CodeGen`, as its `FieldVar` (or `MutableFieldVar`), which reads `this.field`; the constructor evaluates and stores the initializers in the fields' order (`forExprsSerial`), so an earlier field holds its value when a later initializer reads it.
7. **R-996.** `split` filled its array from a hash set of `TaggedFunctionName` (hash: a `Functional`'s identity hash) and `TopSort.depthFirstArray` kept that order among unordered arms. It now sorts by `TopSort.prioritized(Arrays.asList(pofuns), ARM_ORDER)`; `ARM_ORDER` is `TaggedFunctionName.compareTo`, then the static parameters as they print (`T extends Ka`), the return type, the declaration's line and column, and the file's name without its folder; two arms alike in all of these throw a `CompilerError` rather than lose one in `prioritized`'s `BASet` (no valid program has two: they would be one declaration twice). The edges are unchanged, so the most specific arms still come first. Then the method order: traced from `CompilerBuiltin$Boolean$DefaultTraitMethods`, whose `OR` and `AND` forwarders swapped between the two hash modes, to `dumpMethodChaining`'s loop over `STypesUtil.allMethodsNotReplaced`, a relation whose tuples hash by the `Functional`'s identity; `inWrittenOrder` sorts the pairs by name, the declaration as it prints, the declaring type, line and column (a stable sort). The other sites are reported (R-996's new line in `record.md`): the closure-table fields of a component class, written in a loop over a `HashSet<Functional>` (`CodeGen.java:2910-2913`); bridge methods within one name (`RangeInternals$LeftScalarRange`'s `imposeStride`); a generic function class's local slots (`FortressLibrary⚙$+...`: `aload 5` against `aload 9`), not traced.

## The tests: failing runs and passing runs

Each harness command ran from the worktree's root after the setup lines of the skill; `junit.sh` is `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` with `ONE_JVM=1`; `OLD` is `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base39d $PWD/tmp/old-caches`.

**R-890, R-891** (2026-12-10T02:51:15Z, the base's build before any edit was built):

    Expected failure: FinallyOnEscapeLink and TryFinallyNoCatchLink pass (the link succeeds on the base); FinallyOnEscape.test fails its run, an assert on log 'finally' failing since the finally clause does not run when Boom passes the catch; TryFinallyNoCatch.test fails with VerifyError: Bad return type at class load
    $ ONE_JVM=1 junit.sh r890base ProjectFortress/compiler_tests FinallyOnEscapeLink.test TryFinallyNoCatchLink.test FinallyOnEscape.test TryFinallyNoCatch.test
    FAIL:   =/= finally; try.tex, section "Try Expressions": the finally clause runs after a try block that an exception leaves
    Exception in thread "main" java.lang.VerifyError: Bad return type
    Tests run: 6,  Failures: 2,  Errors: 0

Passing, after the edit (the same list with `TryFinallyValueCompiled.test`): `OK (8 tests)`.

**R-1041** (02:54:58Z, the old code):

    Expected failure: on the base's code the link passes and the run of ExitAfterLabelCompletedCompiled fails: the first kept() ends the program with the uncaught com.sun.fortress.runtimeSystem.LabelExit 'exit from a label block that has completed', no PASS
    $ $OLD junit $PWD/ProjectFortress/compiler_tests/ExitAfterLabelCompletedCompiled.test
    com.sun.fortress.runtimeSystem.LabelExit: exit from a label block that has completed
    Failed to satisfy run_out_contains; expected
    Tests run: 2,  Failures: 1,  Errors: 0

Passing: `junit.sh r1041edit ... ExitAfterLabelCompletedCompiled.test LabelExitCompiled.test ExitOutOfAtomicCompiledLink.test ExitOutOfAtomicCompiled.test FinallyOnEscapeLink.test FinallyOnEscape.test LabelNumeralValueCompiled.test`: `OK (12 tests)`; and `FORTRESS_THREADS=1 bin/fortress run ExitAfterLabelCompletedCompiled`: `PASS`.

**Item 501** (02:57:46Z, the tree at `0d37c02012`, R-890 and R-1041 built, before the group's edit; on the batch base the test fails another way, the `finally` clause that prints the line not running there, R-890):

    Expected failure: on the tree before the group's edit (R-890 and R-1041 built, at 0d37c02012), the link passes and the run fails run_out_contains: the finally clause prints 'at the group's end: started 1, flag 0', since the group throws the StackOverflowError on without joining the started arm
    $ ONE_JVM=1 junit.sh g501before ProjectFortress/compiler_tests GroupJoinsOnJvmErrorCompiled.test
    . run ProjectFortress/compiler_tests/GroupJoinsOnJvmErrorCompiled (494ms) at the group's end: started 1, flag 0
    Failed to satisfy run_out_contains; expected
    Tests run: 2,  Failures: 1,  Errors: 0

Three more runs before the edit: 'started 1, flag 0' each. After: 4 of 4 'at the group's end: started 1, flag 1', `OK (2 tests)`; with `AlsoArmThrowsJoinsCompiled.test` and `CallArgumentsForkCompiled.test` beside it, `OK (6 tests)`. At one thread, run by hand: 'at the group's end: started 0, flag 0', `StackOverflowError`, rc 1: the arm is never forked and never runs, and nothing hangs.

**R-876** (03:03:53Z, the old code, three runs):

    Expected failure: on the base's code, at the harness's four threads, the link passes and the run fails: assert prints 'FAIL: <sum> =/= 4114035', the sum differing from run to run, and run_out_contains=PASS is unmet
    $ $OLD junit $PWD/ProjectFortress/compiler_tests/DrandomScheduleFreeCompiled.test
    FAIL:  4114731 =/= 4114035; the sum where each node draws before its group, which no unrestored task reaches
    Tests run: 2,  Failures: 1,  Errors: 0

The three runs gave 4114731 each. Passing: four runs of `junit.sh r876edit$i ... DrandomScheduleFreeCompiled.test`, `OK (2 tests)` each; one thread by hand: `PASS`.

**R-987** (03:07:45Z, before the analyzer's edit; the test class built, the analyzer the base's):

    Expected failure: before the analyzer's edit, ForkByWorkJUTest runs 3 tests with 2 failures: testCheapCallsDeclaredAboveDoNotFork (expected 0, was 1) and testLoopingCallsDeclaredBelowFork (expected 1, was 0); testRecursiveCallsFork passes
    $ ant testOnly -DtestPattern=ForkByWorkJUTest
    [junit] Tests run: 3, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 5.378 sec
    [junit] forks of two calls of spin, declared below them, which loops expected:<1> but was:<0>
    [junit] forks of two calls of next, declared above them, which does no work expected:<0> but was:<1>

Passing: `[junit] Tests run: 3, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`.

**R-1349** (03:11:58Z, the old code):

    Expected failure: on the base's code FieldInitializerReadsEarlierFieldLink passes and FieldInitializerReadsEarlierField's run dies building Pair, 'NoClassDefFoundError: CONST', with no PASS
    $ $OLD junit $PWD/ProjectFortress/compiler_tests/FieldInitializerReadsEarlierFieldLink.test $PWD/ProjectFortress/compiler_tests/FieldInitializerReadsEarlierField.test
    Caused by: java.lang.NoClassDefFoundError: CONST
    Failed to satisfy run_out_contains; expected
    Tests run: 3,  Failures: 1,  Errors: 0

Passing: `OK (3 tests)`.

**R-996, the dispatch order** (03:16:22Z and 03:17:13Z, before `OverloadSet`'s edit; the test class built, `OverloadSet.java` the base's):

    Expected failure: before OverloadSet's edit (OverloadSet.java as on the base), DispatchOrderJUTest under ant's JVM, the default identity hashes, runs 6 tests with failures, each failing one printing its draw's order of tests in place of [Ka, Kb, Kc, Kd, Ke]; with six sets of five arms, no draw is expected to pass them all
    $ ant testOnly -DtestPattern=DispatchOrderJUTest
    [junit] Tests run: 6, Failures: 6, Errors: 0, Skipped: 0, Time elapsed: 4.596 sec
    Expected failure: the same test before the edit, run by hand under -XX:hashCode=0, fails its six tests, each with another draw's order
    $ (cd ProjectFortress && java -XX:+UnlockExperimentalVMOptions -XX:hashCode=0 -Dfortress.caches=<a copy of the caches> -cp "$CP:third_party/junit/junit.jar" junit.textui.TestRunner com.sun.fortress.compiler.codegen.DispatchOrderJUTest)
    Tests run: 6,  Failures: 6,  Errors: 0

The order of tests that each draw wrote, f1 to f6:

| set | default hashes | `-XX:hashCode=0` |
|---|---|---|
| f1 | Kc, Kd, Kb, Ka, Ke | Kd, Kc, Ka, Kb, Ke |
| f2 | Ka, Ke, Kb, Kc, Kd | Ka, Ke, Kd, Kc, Kb |
| f3 | Kc, Kb, Ka, Ke, Kd | Ke, Kd, Ka, Kb, Kc |
| f4 | Kb, Ke, Ka, Kc, Kd | Ka, Kd, Kc, Ke, Kb |
| f5 | Ke, Kc, Kb, Ka, Kd | Kb, Kd, Ka, Kc, Ke |
| f6 | Ka, Kb, Ke, Kd, Kc | Ke, Kb, Kc, Ka, Kd |

Passing: `OK (6 tests)` under each mode by hand, and `[junit] Tests run: 6, Failures: 0` under `ant testOnly`.

**R-996, the forwarders** (03:45:44Z and 03:46:17Z, before `dumpMethodChaining`'s edit):

    Expected failure: before dumpMethodChaining's edit, ForwarderOrderJUTest under ant's JVM (default identity hashes) runs 4 tests and fails them, each printing its draw's order of the forwarders of mN in place of [Ka, Kb, Kc, Kd, Ke]
    $ ant testOnly -DtestPattern=ForwarderOrderJUTest
    [junit] Tests run: 4, Failures: 4, Errors: 0, Skipped: 0, Time elapsed: 5.17 sec
    Expected failure: the same test before the edit, by hand under -XX:hashCode=0, fails its four tests with another draw's orders
    Tests run: 4,  Failures: 4,  Errors: 0

Default: m1 Ke, Kb, Kd, Kc, Ka; m2 Ka, Ke, Kd, Kc, Kb; m3 Ke, Kd, Kc, Kb, Ka; m4 Ka, Ke, Kb, Kd, Kc. `-XX:hashCode=0`: m1 Kb, Kd, Kc, Ke, Ka; m2 Kc, Ka, Kb, Ke, Kd; m3 Ke, Kd, Ka, Kc, Kb; m4 Kd, Kc, Ka, Kb, Ke. Passing: `OK (4 tests)` by hand under `-XX:hashCode=0` (with `DispatchOrderJUTest`, `OK (6 tests)`), and `[junit] Tests run: 4, Failures: 0` under `ant testOnly`.

**NEW-E-1** (walk, 03:33:41Z): the first `XXX` test that the rung adds, run twice through `harness-one.sh`:

    Expected failure: under walk the assert on g fails, 'FAIL: 7 =/= 0', so the harness reports the XXX test as an expected failure (green)
    FAIL: a ZZ32: 7 =/= a ZZ32: 0; atomic.tex, section "Atomic Expressions": the LabelException discards the block's write
     OK Saw expected exception
    OK (1 test)

With the assert set to 7 for one run, then restored: ' Missing expected failure', 'Tests run: 1,  Failures: 1,  Errors: 0'.

**Neighbours run beside the fixes:** 19 compiled tests of `try`, labels and atomic blocks after step 1 (`junit.sh trysubset`: `OK (30 tests)`); 10 of forks, exits and `finally` after step 5 (`OK (18 tests)`); 15 of fields after step 6 (`OK (27 tests)`).

## R-987's forks in the bytecode

The probe (`tmp/` only, the same source as `ForkByWorkJUTest`'s), `javap -c -p ForkByWork.class`, the calls of `forkIfProfitable` by method. On the base, compiled with the old code:

    cheapPair(FZZ32) :: 13: invokevirtual #61 // Method ForkByWork$task0.forkIfProfitable:()V
    fib(FZZ32) :: 34: invokevirtual #95 // Method ForkByWork$task1.forkIfProfitable:()V
    run() :: 9: invokevirtual #131 // Method ForkByWork$task2.forkIfProfitable:()V
    run() :: 21: invokevirtual #135 // Method ForkByWork$task3.forkIfProfitable:()V

On the edit:

    fib(FZZ32) :: 34: invokevirtual #74 // Method ForkByWork$task0.forkIfProfitable:()V
    loopPair(FZZ32) :: 13: invokevirtual #105 // Method ForkByWork$task1.forkIfProfitable:()V

`run()`'s `cheapPair(3) + fib(10) + loopPair(100)` no longer forks: each operator has one costly operand.

## R-996: the two compiles under the two hash modes

Cold compiles of `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), once under the default identity hashes and once under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, by `old-fortress.sh` for the base and by the tree's `bin/fortress`, each run's classes compared by bytes and then by `javap -c -p` with the constant-pool indices blanked (members compared as a multiset for "order only"):

| code | prelude `CompilerBuiltin` | the one library's 14 components |
|---|---|---|
| base | 14 of 241 differ (1 order only) | 161 of 2,211 differ |
| `60eda9af65` (dispatch order) | 7 of 241 (4 order only) | 64 of 2,189 |
| `85e5eb1568` (and forwarders) | 3 of 241 | 37 of 2,189 |

The one library's classes fall from 2,211 to 2,189 with R-987's change: fewer task classes. The classes that still differ at `85e5eb1568`: in the prelude, `fortress/CompilerBuiltin.class` (its closure-table fields and static initializer) and two generic function classes, `CompilerBuiltin⚙$...Condition☝nest...` and `...Some☝nest...`; in the one library, `CovariantCollection.class`, `List.class`, `RangeInternals` (14: bridges in `LeftScalarRange`, `OpenScalarRange`, `ExtentScalarRange`, `RightRange2D`, `RightRange3D`, `StridedFullSeqScalarRange` and the range traits' `DefaultTraitMethods`, and `BoundedRange2D`'s, `BoundedRange3D`'s and a function expression's code), `fortress/FortressBuiltin.class`, `fortress/FortressLibrary.class`, 3 `DefaultTraitMethods` or object classes in order only (`Condition`, `ImmutableArray`, `SimpleMappedIndexed`), and 11 generic function classes (`+`, `-`, `=` twice, `CAP`, `FORWARD_CMP`, `SQCAP` four times, `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`, counting the `List` one). Where a "code" class's instructions are the same, its offsets moved with its constant pool (an `ldc` against an `ldc_w`), which follows its members' order. On the base, the one library's 161 included 117 of `FortressLibrary`'s, most of them dispatch orders. By reading, none changes which method runs.

## Where the fix belongs, and the precedent search

The feature table's rows (`map:spec-to-implementation.md`) put `try`, `label` and `exit` in `CodeGen`, tasks in `runtimeSystem/BaseTask.java`, the analyzer in `codegen/ParallelismAnalyzer.java` and dispatch in `OverloadSet`. The precedents: `joinForkedArms`'s handler of every `Throwable` with a compiler local (one site; `forTry` follows it); `joinOrRun`'s save and restore (two sites in `BaseTask.java`, `joinOrRun`'s forked branch and `joinIfForked`, now three); `PLACE_ORDER` and `byPlace` for a comparator-ordered pass (three passes in `CodeGen.java`, rung D's); `LocalTransactionCheckJUTest` for a JUnit test that compiles a program and reads its class (one; now four). Ways the tree offers, by step:

1. `finally`: one copy with a stored throwable (taken); a copy per way out, as javac does (not taken: a second copy writes a function expression's class twice); a desugaring into nested `try` blocks (not taken: the code generator's own `try` has no form without `catch`).
2. late exit: the check at the exit, with a completion flag (taken); the check at the label's handler and a conversion at the program's top (not taken: a `catch` between them would not see a `LabelException`); naming the library class in the generated code (not taken: `LibraryNames` is the run time's place for such names).
3. JVM error: unfork then join (taken: the triage's "cancels ... and joins"); join only, running an unstarted arm inline (not taken: on a stack that just overflowed); `ForkJoinTask.cancel` (not taken: it marks a running task done, and the join would not wait).
4. `drandom`: restore in `joinOrRun` (taken: one site, as the forked branch); restore in every generated `compute()` with a handler (not taken: more bytecode in every task, the same effect).
5. analyzer: a pre-pass with a greatest fixed point over loops and calls (taken); fixing `forFnDeclOnly` to remove the name (not taken alone: the expression rules do not look through local declarations or loops, so `pause` and `slow` of the gated tests would count as cheap and `CallArgumentsForkCompiled` would fail); all calls of the component's functions counting (not taken: two cheap calls would still fork).
6. field: the field in the constructor's scope (taken); rewriting the reference as `self.f` (not taken: `self` is not in scope in an initializer, `CodeGen.java:271-276`).
7. order: `TopSort.prioritized` with a comparator (taken, the brief's form); sorting `pofuns` before `depthFirstArray` (not taken: the depth-first stack reverses and interleaves); `PLACE_ORDER` (not taken: absolute paths).

## What the specification settles

`try.tex:84-100`: the `finally` clause runs after the `try` block and any `catch` or `forbid` clause, whichever way they complete; `label.tex:73-78`: the `finally` clauses between an exit and its label run. `label.tex:39-78` with `atomic.tex:59-70`: an exit completes abruptly to its label, and only an exit to an enclosing label keeps an atomic block's writes; the triage reads a late exit as the library's `LabelException`. `parallelism.tex:68-70` and `:102-107`: each argument in an implicit thread; a group completes when each thread does not run, completes, or is terminated early. `objects.tex`, "Field Declarations": the earlier fields are in scope of an initializer. The specification is silent on `drandom`, on which calls fork and on the order of a dispatch method's tests; the triage and the curator's word decide those.

## Programs run old against new

`ForkByWork` (`javap`, above); `DispatchOrderProbe` (`f1(K)`'s tests Ke, Kd, Kc, Kb, Ka by default and Kd, Kc, Ka, Ke, Kb under `-XX:hashCode=0` on the base, a probe before the gated test); `MethodOrderProbe` (the forwarders of `m` Ka, Kc, Ke, Kb, Kd and Kc, Ka, Ke, Kd, Kb on the base); `DrandomDrawFirst` (the draws-first tree: first sum 4114035 at one thread and in three runs at four on the base, second sum 4097539, 4114909, 4092493, 4078887; on the edit 4114035 and 4105698 in each); the cold compiles above.

## Sentences of the specification made false

None: `grep -rn '~890\b\|~1041\b\|~876\b\|~987\b\|~1349\b\|~996\b\|~891\b' Specification --include=*.tex` prints nothing, and `grep -rn -i 'exit\b.*compiled\|compiled.*exit\b\|LabelException\|finally clause.*compiled\|compiled.*initiali' Specification --include=*.tex` prints only `appendices/changes.tex:5634`, on the initialization of a component's class, which the change leaves true.

## The stages, and STAGE_BLIND

None run, as the section says. The files this rung edits, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ParallelismAnalyzer.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/LabelExit.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/BaseTask.java`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/LibraryNames.java` (beyond those named), three JUnit tests under `compiler/codegen/`, the compiled tests under `ProjectFortress/compiler_tests/`, `ProjectFortress/tests/XXXLateExitDiscardsAtomicWalk.fss`, and `explorations/compile-ladder/gate/suite-compiled.tsv`. None is a file of the checker; the code generator and the run time are not read by the count or the distance stage.

## The interpreter's suite on the compiled path (step 10)

The programs of `ProjectFortress/tests/` that the list does not hold and that stopped at link or run in `compile-ladder/suite-compiled-2026-11-24/programs.tsv` and use `finally`, `exit` or `label`: `tests/FinallyOnEscapeWalk.fss` and `tests/TryFinallyNoCatchWalk.fss` (`tests/ExitOutOfAtomicWalk.fss` and `tests/XXXExitThroughCatchWalk.fss` are listed already); none holds a field initializer that reads an earlier field (a scan of the 329). `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-exits-tasks/suite-candidates.tsv - tmp/rung-compiled-exits-tasks/suite tmp/rung-compiled-exits-tasks/suite-out`:

    LISTED	4	PASS 4	FAIL 0	LEAVES 0	GONE 0
    tests/FinallyOnEscapeWalk.fss	one	listed	PASS
    tests/TryFinallyNoCatchWalk.fss	one	listed	PASS

Both join `explorations/compile-ladder/gate/suite-compiled.tsv` under the one library (they pass under the prelude too).

## The atomic runs

The gate's atomic runs (24 programs, three runs each at four threads), on `85e5eb1568`'s build, since the change touches the run time's tasks: 72 of 72 `PASS`.

## The whole tracks

Once each, on `85e5eb1568`'s code, after the last edit of code, from the worktree's root:

    $ ant testQuick                       # 2026-12-10T04:01:06Z
    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 86.039 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 123.044 sec
    [junit] Tests run: 2060, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 504.182 sec
    BUILD SUCCESSFUL
    Total time: 8 minutes 26 seconds
    $ ant testOneLibrary                  # 04:09:38Z
    [junit] Tests run: 166, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 318.732 sec
    BUILD SUCCESSFUL

The misc track's tests that read the build, by `ant testOnly -DtestPattern=<class>` on the same code: `MethodSizeJUTest` 'Tests run: 2, Failures: 0', `LocalTransactionCheckJUTest` 'Tests run: 3, Failures: 0', `ForkByWorkJUTest` 'Tests run: 3, Failures: 0', `ForwarderOrderJUTest` 'Tests run: 4, Failures: 0'; `DispatchOrderJUTest` 'Tests run: 6, Failures: 0' on `60eda9af65`'s code and 'OK (6 tests)' by hand under `-XX:hashCode=0` on `85e5eb1568`'s.

## Points to report

- Each row's fix, by file and member: the table in "What changed and why".
- Each test, failing and passing, each promotion: `XXXFinallyOnEscape` to `FinallyOnEscape`, `XXXTryFinallyNoCatch` to `TryFinallyNoCatch`, `XXXFieldInitializerReadsEarlierField` to `FieldInitializerReadsEarlierField` (each with its `Link` test's `tests=` line), above.
- A row closed beyond the section's: R-891, by step 1's fix, which cannot run a `finally` clause on an escape without removing R-891's handler; its `XXX` test turned red and is promoted (`ProjectFortress/compiler_tests/TryFinallyNoCatch.test:1-4`).
- A row not wholly closed: R-996 (closure tables, bridges, generic locals; its whole new line in `record.md`); R-1041's walk half filed as NEW-E-1.
- Lines of tests whose asserted value or pinned message changed, all the revival's tests, no team line: `ExitAfterLabelCompletedCompiled.test`, before `run_exits_nonzero=true`, `run_out_contains=REACHED`, `run_out_does_not_contain=the exit returned`, after `run_out_contains=PASS`, its program rewritten to assert the `LabelException` (`ProjectFortress/compiler_tests/ExitAfterLabelCompletedCompiled.fss:34-56`); `XXXFinallyOnEscape.test`'s `run_out_contains=REACHED` and `XXXTryFinallyNoCatch.test`'s `run_out_does_not_contain=REACHED`, after `link`, `run`, `run_out_contains=PASS`; `XXXFieldInitializerReadsEarlierField.test`'s `run_out_contains=REACHED`, after `run_out_contains=PASS`, the program's `println("REACHED")` dropped and a typed field's case added (`FieldInitializerReadsEarlierField.fss:10-18`); `FinallyOnEscape.fss` gains the case of a `catch` clause that throws (`:20-28`, `:56`, `:67-70`).
- R-987's forks in the bytecode, before and after: above.
- R-996's test under each hash mode with each draw's order; the two compiles of the prelude and of the one library's fourteen components, before and after, each class that differs; the method order's site, traced to `dumpMethodChaining` and given one order: above.
- Reserved point reached: classes of the prelude (3) and of the one library (37) whose bytes still differ between the two hash modes after the fix (above, "R-996: the two compiles").
- Reserved point checked: no program of the compiled tracks changed its verdict besides this rung's tests (the whole tracks, above; the step-10 programs join the list).
- Sentences of the specification made false: none (above).
- Open rows that cite the edited files, beyond the section's (P-180; fork X3): "Open rows of the edited files", below.
- The files edited, for STAGE_BLIND: above; `compiler/runtimeValues/LibraryNames.java` is a file beyond those named.

## Open rows of the edited files, by P-180

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` at `85e5eb1568`:

- `CodeGen.java`, 42 open rows. Taken: R-890, R-891, R-876, R-996 (in part), R-1349. R-1389, read at its site: `generateGenericMethodClosureFinder`'s table is named by `NamingCzar.genericMethodName` over the erased header (`CodeGen.java:3604-3608`, `Naming.cacheTableName`), and its fix is a naming of generic methods that reads their `where` bounds at the declaration and at every call site, in `NamingCzar` and the finder's callers, past this section's members, with R-1212's duplicate jar entry for top-level generic functions its sibling; climb batch 40's code-generator line. R-1082: rungs C and H. R-1300, R-1357: climb batch 40. The rest as section 5's list for G gives them (`CLIMB-BATCH-39.md`, "The open rows of the rungs' files"): constructs the code generator has no case for, the type assumption's forms, `typecase` and `try` on the compiled path (R-526, R-964, R-1067, R-1070 stay: a `try` as a later operand, `typecase`), the tuple convention, dispatch across components, generic overrides, not the code generator's fix, sites not traced, R-995, R-1344, R-1345.
- `OverloadSet.java`, 12 open: R-996 taken in part; R-1353, climb batch 40; R-448, R-499, R-509, R-538, R-724, R-851, R-854, R-1086, R-1228, as P's list gives.
- `ParallelismAnalyzer.java`: R-987 taken; R-982 stays (the prelude's own calls excluded by their file's path, `ParallelismAnalyzer.java:194-198`, a decision of what the prelude forks before the switch-over that deletes it).
- `BaseTask.java`: R-876 taken; R-640 stays (worker threads' stack size at four threads, a run-time setting the `fastTrack` pin works round, not a defect of `joinOrRun`'s logic).
- `LabelExit.java`, `LibraryNames.java`: none.

## Decisions

1. R-891 closed with R-890, not left: the fix of R-890 for a `try` without `catch` is R-891's fix; ways not taken: leaving the broken handler for a later rung (it would keep R-890 open for that case). Evidence: the row's reproducer turned red.
2. R-1041's walk half filed as a new row, NEW-E-1, with an `XXX` walk test, not R-1041 rewritten to it: the walk half is another gap in another path's code (`FortressTaskRunner.java:133`); ways not taken: a rewrite of R-1041 (its claim is the compiled path's, and fixed), leaving it unrecorded.
3. Item 501: unfork, then join (above, way 3).
4. R-876's test against the schedule-free value, not two sums asserted equal: two sums in one program advance one task's pedigree and cannot be equal, schedule-free or not; the value 4114035 is the draws-first tree's, measured on the base at one thread and at four, before the fix, and a reading of the pedigree scheme gives the draws-after tree the same draws; the fix's passing run confirmed it. Ways not taken: a constant measured after the fix (test after the fix); a JUnit test of `BaseTask` alone (it would test a model of the generated code).
5. R-876's fix in `joinOrRun`, not in the generated `compute` (above, way 4).
6. R-987's work measure: loops and calls, a greatest fixed point (above, way 5); its gated form a JUnit test that reads the compiled class, written within the hour.
7. R-996's comparator past `compareTo`: static parameters, return type, line and column, file name without its folder, then a `CompilerError`; ways not taken: the index in the hash-ordered array (an identity-hash order), the absolute path (the brief rules it out).
8. R-996's method order: the forwarders' site fixed, small and in `CodeGen.java`; the closure tables, bridges and generic locals reported, not fixed (fork X3): the closure tables' loop is small too, but each site needs its own test first and the brief gives the method order one step; the bridges are rung D's passes, which the brief keeps as run 3 landed them.
9. `LibraryNames.java` edited, beyond the section's files, for the prelude's `LabelException`; ways not taken: the class's name in `LabelExit` (it would hold a second copy of the run time's library names), the library class named in the generated code (more code at every exit).

## Defects and their homes

- R-890, R-891, R-1041 (compiled), item 501, R-876, R-987, R-1349: home 1, each repaired with its plain gated test.
- R-996: home 1 for the dispatch order and the forwarders (`DispatchOrderJUTest`, `ForwarderOrderJUTest`); home 3 for the rest, its whole new line in `record.md` with no reproducer, since no program's result shows the order and the comparison is a command.
- NEW-E-1, walk's late exit commits the atomic block: home 2, `tests/XXXLateExitDiscardsAtomicWalk.fss` and its row; the rule settles it (`atomic.tex`, the triage's item 562).
- R-1212 (two generic functions of one name whose type parameters share a name and differ in bounds, 'duplicate entry', met by a probe of the comparator's tie): already recorded, no new row.

## Commands

- Two cold compiles of a library under two identity-hash modes: a copy of the build's caches without the component's entries (`find <copy> -name '*CompilerBuiltin*' -exec rm -rf {} +`), or an empty folder for the one library, named by `FORTRESS_CACHES`, and `JAVA_FLAGS` with `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0` for the second; `old-fortress.sh` for the base. Then the jars compared class by class: bytes, then `javap -c -p` with `#<n>` blanked, then the members as a multiset for an order-only difference.
- A JUnit test of the build under another hash mode, by hand: `(cd ProjectFortress && java -XX:+UnlockExperimentalVMOptions -XX:hashCode=0 -Dfortress.caches=<a copy of the caches> -cp "$(../bin/fortress_classpath | tail -1):third_party/junit/junit.jar" junit.textui.TestRunner com.sun.fortress.compiler.codegen.<Class>)`; `ant testOnly` passes no JVM flag to the test's JVM.

## Rules for the skills

The `fortress-repo` skill's `compiler.md`, "Traps of the compiled path", holds three passages that this change makes false (the skill writer's, after the landing): "A `try`'s `finally` clause does not run when one of these leaves the `try` block ... (ledger R-890)" and "A `try` whose block can throw, with a `finally` clause and no `catch` or `forbid` clause, fails with a `VerifyError` at class load (ledger R-891)": it now runs, and the `try` loads; "An `exit` that runs after its `label` block has completed ... ends a compiled program with the Java exception `LabelExit` ... (ledger R-1041)": it now throws `LabelException`, which a `catch` takes and which discards an enclosing `atomic` block's writes, where walk keeps them (NEW-E-1); "A call's arguments and an operator's operands fork ... where two or more of them are calls, written `f(x)`, of functions that the program declares": they fork where two or more are calls of the component's functions that do work (a loop, or a call of such a function, recursion included).
