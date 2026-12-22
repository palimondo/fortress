# Rung J (`rung-tests-array-store-barrier`): R-1069's barrier test written so that the pool's schedule cannot time it out

- problem: R-1069 turned run 3's first gate red with no defect of the batch, `testFourTasksAddIntoOneElementInsideAtomic` 'took 60.011 sec', 'the four tasks did not run at once: java.util.concurrent.TimeoutException' (`explorations/reviews/batch-42c-review.md:168`, `:173`; `explorations/fortress-gap-ledger.md:1692`).
- spec: none; the specification says nothing of the run time's task pool: `grep -rln 'ForkJoin\|CyclicBarrier\|work-stealing\|work stealing' Specification --include=*.tex` prints nothing, and `grep -rn '~1069' Specification --include=*.tex` prints nothing.
- precedent: the shape generated code gives a group of parallel arms: fork the arms from the last to the second, run the first in place, join from the second to the last (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2727-2729`, `:2797-2799`, `:2804-2805`).
- deviation: the arm run in place is a `Task` run by `ForkJoinTask.invoke()`, which makes it the current task, where generated code runs the first arm's code under the forking task with no task made (`CodeGen.java:2797-2799`); the forked tasks are joined by `ForkJoinTask.join()`, as before, not `BaseTask.joinOrRun()` (`ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java:219-221`).
- historical: none; the file is the revival's (`git log --follow`, first commit `a6c884cd80`, 2026-11-08).

## What changed and why

One commit, `a26fc9edb2`, three lines of `ArrayStoreJUTest.java` in place of two:

    -            for (Task t : tasks) t.fork();
    -            for (Task t : tasks) t.join();
    +            for (int t = TASKS - 1; t > 0; t--) tasks[t].fork();
    +            tasks[0].invoke();   // the forking task runs one of the four itself, as generated code runs a group's first arm
    +            for (int t = 1; t < TASKS; t++) tasks[t].join();

The goal: the case's four tasks meet at their barrier whatever schedule the pool of four threads chooses, and the case still asserts that four tasks adding into one array element and one cell inside atomic blocks lose no write.

Before, the primordial task forked all four tasks and joined them in fork order (`ArrayStoreJUTest.java:219-220` at `e95e207f4e`). Each task waits at a `CyclicBarrier(4)` (`:205`), which needs four threads at once; the pool has four (`FortressTaskRunnerGroup(TASKS)`, a plain `ForkJoinPool` built by `super(groupSize, factory, null, false)`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunnerGroup.java:31-34`), and the primordial task holds one. The probe below shows the schedule that times it out: when another worker takes the first task before the primordial task joins it, that join blocks the primordial task's thread without adding a thread to the pool (its three workers, waiting at the barrier outside fork/join's knowledge, count as active), so three threads are left for the four tasks, and the last stays in the primordial task's own queue until the barrier's limit passes. The probe holds the primordial task until all three workers have taken a task; the first task taken alone is enough (`SKEPTIC.md`, "The trigger": 10 of 10 runs time out with the other three still queued at the join). A short delay between the forks and the join gives the schedule on this JDK: the control with the hook below that holds for no task but prints a line timed out once of once, and a pause of 100 microseconds, 1 ms and 5 ms timed out 9, 14 and 15 of 15 runs (`SKEPTIC.md`). When the primordial task instead reaches its join while the first task is still in its own queue, the join runs that task in place, and the case passes in about 0.1 to 0.3 s; that is the usual schedule, which is why the case passed at most gates.

After, the primordial task forks three tasks and runs the fourth itself, as generated code runs a group's first arm, and joins the three only once its own task has passed the barrier, so no join comes before the four meet. The three forked tasks need three threads besides the forking one, the pool's other three, which it starts or wakes for its queued tasks. The case's assertions are unchanged (below).

## The probe

The probe runs the case from a copy of the test's file with two changes made by text, `sed` over the case's lines only: its barrier's limit is 5 s in place of 60, and after its fork line the forking task goes on only once a given number of tasks wait at the barrier (`ProbeSchedule.afterForks`, which also prints the pool's state then, and, 2 s later, the forking thread's state and stack if tasks still wait). The class is compiled with `javac` ahead of the tree's build on the class path and the case runs alone through JUnit's text runner. Its three files are given whole at the end of this report; they lived under the worktree's `tmp/`, and nothing of them is committed.

The forced schedule, the row's: hold the forking task until 3 tasks wait at the barrier, then let it go on.

On the base's case, the base's file from `git show e95e207f4e:ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java`, before the edit was first built, the call echoed:

    Expected failure: on the base's case, with the forking task held until 3 tasks wait at the barrier (t0..t2 stolen, t3 still in its own queue) and then joining t0, the case errors after the 5 s limit: JUnit 'FAILURES!!!' 'Tests run: 1,  Failures: 0,  Errors: 1', java.lang.AssertionError 'the four tasks did not run at once: java.util.concurrent.TimeoutException', the pool still at size 4 with the forking thread WAITING in its join; probe: exit=1

and `bash probe.sh base-ArrayStoreJUTest.java run-base-w3 5 3` printed:

    probe: the forking task goes on with 3 tasks waiting at the barrier and 1 still in its own queue; com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup@13d2005d[Running, parallelism = 4, size = 4, active = 4, running = 0, steals = 4, tasks = 1, submissions = 0]
    probe: 2 s later, 3 tasks wait at the barrier; com.sun.fortress.runtimeSystem.FortressTaskRunnerGroup@13d2005d[Running, parallelism = 4, size = 4, active = 3, running = 0, steals = 4, tasks = 1, submissions = 0]
    probe: the forking thread is WAITING in Unsafe.park < LockSupport.park < ForkJoinTask.awaitDone < ForkJoinTask.awaitDone < ForkJoinTask.join < ArrayStoreJUTest$7.run
    Caused by: java.lang.AssertionError: the four tasks did not run at once: java.util.concurrent.TimeoutException
    Tests run: 1,  Failures: 0,  Errors: 1

The join lowered the pool's active count from 4 to 3 and added no thread ('size = 4'); one task stayed queued ('tasks = 1'). Five more runs in the next call, under an echoed expected failure of the same kind, each printed 'Tests run: 1,  Failures: 0,  Errors: 1' with the `TimeoutException`, in 5,069 to 5,111 ms, at load average 12 to 15; the probe in its final text, run again at load 1.11, printed the same lines, 'probe: the case took 5046 ms', 'probe: exit=1'. Seven of seven forced runs on the base timed out.

On the repair (`bash probe.sh ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java final-head-w3 5 3`, the probe's final text, after an echoed 'Expected failure: ... on the repaired case it passes, 'OK (1 test)', probe: exit=0'):

    probe: the forking task goes on with 3 tasks waiting at the barrier and 0 still in its own queue; FortressTaskRunnerGroup[Running, parallelism = 4, size = 4, active = 4, running = 0, steals = 4, tasks = 0, submissions = 0]
      testFourTasksAddIntoOneElementInsideAtomic(com.sun.fortress.compiler.runtimeValues.ArrayStoreJUTest) OK
    OK (1 test)
    probe: the case took 91 ms

Seven of seven forced runs on the repair passed (six at load 12 to 15, one at 1.11).

Other schedules, each its own `probe.sh` call:

| schedule | base's case | repaired case |
|---|---|---|
| no hook (`WAITING` none), the control | 5 of 5 pass, 176 to 319 ms | 3 of 3 pass |
| hook that holds for no task (`WAITING` 0); its line printed after the forks delays the join | 1 of 1 times out, 'goes on with 0 tasks waiting ... and 4 still in its own queue', then '3 tasks wait at the barrier', 'size = 4, active = 3' | 3 of 3 pass |
| hold until 1, or 2, tasks wait | not run | 6 of 6 pass |
| every worker but the pool's first starts 1,000 ms late (`LATE` 1000, a copy of `FortressTaskRunner` with an `onStart` hook), so the forking task goes on before any steal | 2 of 2 pass: the join runs a task in place, 'the forking thread is TIMED_WAITING in ... CyclicBarrier.await < ArrayStoreJUTest$7$1.body' | 3 of 3 pass, about 3.2 s |

No forced schedule of these makes the repaired case wait past its limit (the section's reserved point: not reached).

The machine: 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.10GHz', cpu family 6, model 207, cpu MHz 2100.000, booted 2026-12-21 01:30:40, OpenJDK 25.0.5.1, `FORTRESS_THREADS=1` in the shell (the case sets its own pool's four threads). The probe's times are not timings of a program and compare with nothing.

## What shows the goal met

No Fortress program can observe the goal: the case is a JUnit test of the run time. What shows it met is the probe, red on the base and green on the repair under the forced schedule above, and the test class's own run on the repair, which the gate's misc track also runs:

    ant testOnly -DtestPattern=ArrayStoreJUTest      (FORTRESS_THREADS=1; the build compiled the one changed file)
        [junit] Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.481 sec
    BUILD SUCCESSFUL

    ant testOnly -DtestPattern=ArrayStoreJUTest      (FORTRESS_THREADS=4)
        [junit] Tests run: 8, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.434 sec
        [junit] Testcase: testFourTasksAddIntoOneElementInsideAtomic took 0.159 sec

Both ran on the code of `a26fc9edb2`, before its commit. The checks, each with the section's three questions: the probe catches a repair that leaves the cause, which a passing run cannot show since the case passes alone; nothing that runs forces the schedule; the probe, run on the case before and after, is the smallest thing that does. The class's run catches a repair that breaks the case or the class's other seven; the gate's misc track runs it too; this run is its one run here.

The build emptied `default_repository/caches` and `caches-one` ('Caches ... started again, empty'), since the implementation stamp hashes every file of the build, the test's classes among them (`build.xml:410-412`). Nothing of the rung reads the Fortress caches, so the library order was not run: a compiled run in this worktree needs it first.

## The case's assertions, before and after

Unchanged, three lines moved down by one: before at `ArrayStoreJUTest.java:223-225` (`e95e207f4e`), after at `:224-226` (`a26fc9edb2`):

    assertEquals("the element's total", TASKS * ADDS, zz(arrayOps.get(s, 0)));
    assertEquals("a cell updated in the same transactions", TASKS * ADDS, zz(cell.getValue()));
    assertEquals("the threads that ran the tasks", TASKS, threads.size());

The barrier's wait and its assertion (`:204-208`), the 60 s limit, the four tasks of `ADDS` = 2000 atomic additions each and the pool of `TASKS` = 4 threads are unchanged. The threads assertion still holds four names: the forking task's thread runs `tasks[0]`, and three workers the others.

## Where the fix belongs, and the precedent search

The section names the file alone and not the pool or the barrier, which are right: a fork/join pool promises no schedule in which the forking task's join waits for tasks that wait for one another, and the JDK's `ForkJoinTask` documentation asks tasks to avoid blocking synchronization other than joins and synchronizers that cooperate with fork/join, as `CyclicBarrier` does not (the review's reading, `explorations/reviews/batch-42c-review.md:173`; the documentation is not in the tree). No class of the tree uses `CyclicBarrier`, `ForkJoinPool.managedBlock` or a `ManagedBlocker` but this test: `grep -rln 'CyclicBarrier\|managedBlock\|ManagedBlocker' ProjectFortress/src` prints `ArrayStoreJUTest.java` alone.

The other site of the same shape in the file: one, `testTwoTransactionsInitialiseOneElementOnce` (`ArrayStoreJUTest.java:229-265` after the edit), two tasks forked and joined in order at a `CyclicBarrier(2)` on a pool of four. The same kind of hold, its hook after that case's fork line and its limit at 5 s, held 805 of its 1,000 rounds in the row's shape, one task waiting and the other in the forking task's queue, and the case passed, 'OK (1 test)', 'probe: the case took 7095 ms', with `-Dprobe.hold=50`: two tasks on four threads leave a worker free for the queued one, which the join wakes. Not the defect, and not edited. The ways that the language and the library offer here are the review's three (decision 1).

The ledger rows that cite the file (`ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java`): R-466, a second initialisation of an element ignored, which this change does not touch and which stays; R-1069, which closes.

## What the specification settles

Nothing: it is silent on the run time's pool (the grep above). The rung follows the review's reading of the schedule and its three ways (`batch-42c-review.md:173`, `:502`).

## Programs run old against new

The probe, on the base's file and on the repaired file, under each schedule of the table above. The old code is the base's test source compiled against this worktree's build, which was the base build's seeded copy, since the rung changes no class but the test.

## Not run, and why

- No stage: the edit is in a JUnit test, which neither stage reads (the section's STAGE_BLIND).
- No whole suite: the edit changes no Java or Scala of the checker, walk, a shared phase or a native helper (`tests-running.md`, "When to run a whole suite"); the class's own run above is the rung's test.
- No four-thread atomic runs and no run of the interpreter's suite on the compiled path: the change is not on the compiled path, only a test of its run time.
- No demos: walk, the parser and the libraries are untouched.

## Sentences of the specification made false

None. `grep -rn '~1069' Specification --include=*.tex` prints nothing.

## Points to report

- The probe: its command, the forced schedule, the barrier timing out before the repair and passing after: section "The probe"; the case's forks and joins at `ArrayStoreJUTest.java:219-221`.
- The repair as made, and why that way of the three: section "What changed and why", decision 1; `ArrayStoreJUTest.java:219-221`.
- The case's assertions, before and after: unchanged, section "The case's assertions"; `ArrayStoreJUTest.java:224-226`.
- The drift check's places: none. The diff adds no decision site of the five kinds (a value's representation or boxing, a mangled name or naming-table entry, a dispatch arm or the declaration that a call runs, a class loader's rewrite, a `builtinPrimitive` binding's code): it reorders a test's forks and joins (`ArrayStoreJUTest.java:219-221`).
- The files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java` alone.
- The reserved point, a forced schedule under which the repaired test still waits past its limit: not reached (the table above).

## Decisions

1. **The forking task runs the fourth task itself (the review's third way).** It keeps the case plainest: four tasks on the pool of four threads that the class's comment names (`ArrayStoreJUTest.java:18-21`), in the shape that generated code gives a group of arms (`CodeGen.java:2727-2729`, `:2797-2799`, `:2804-2805`), with no join before the four meet, so the schedule that the probe forces cannot arise. Ways not taken: the barrier's wait through `ForkJoinPool.managedBlock`, which keeps the four forks and joins but adds a `ManagedBlocker` about the pool rather than the store, and under the forced schedule passes only by the pool adding a thread past its four; a pool of five threads for the four tasks, which changes the case's pool and leaves the join of a stolen task and the unmanaged barrier, passing because a spare worker is free, the pool's choice. Evidence: the probe's runs.
2. **`tasks[0].invoke()` runs the task in place.** It is `ForkJoinTask`'s own way to run a task in the current thread, and `Task.compute` makes it the current task as a forked one does. Ways not taken: `compute()` called directly, which bypasses the task's status; `BaseTask.joinOrRun()`, which reads the task as unforked by its own flag that only `forkIfProfitable` sets, and so would mix two ways of forking in one case.
3. **Fork from the last task to the second, run the first, join from the second to the last**, generated code's stack order. Way not taken: fork the first three, run the fourth and join the three in fork order, the review's words "the fourth"; either keeps the meaning.
4. **The probe changes the test's own source by text**, compiled ahead of the build, so that it runs the case as written before and after. Ways not taken: a copy of the case written into the probe, which tests the copy; a hook in the JDK's pool, whose source is not on this machine.
5. **The probe stays under the worktree's `tmp/`**, its text at the end of this report, as the section says ("a probe, under your worktree's tmp/ ... its command and lines in your report") and "What you write" allows nothing else under `explorations/`. Way not taken: the probe committed beside this report.
6. **The two-task case is left as it is**, probed and found not to time out under the row's shape. Way not taken: the same reordering there, a change the section does not name and no run asks for.
7. **One comment line on the new in-place run**, as the case's barrier line has one (`:205`). Way not taken: no comment, which leaves a reader to wonder why one task is not forked.

## Defects and their homes

- R-1069, the case's schedule: home 1, repaired by this change; the repaired case in the gated misc track is its test, and the probe shows the cause and its removal. The gather closes the row with `a26fc9edb2`, `--test none` and a note that names the case, since `ledger.py close` takes no class outside the test folders (`record.md`).

No other defect was measured.

## The probe's files

`probe.sh`, run from the tree's root after the call's setup lines, as `bash probe.sh SOURCE WORKDIR LIMIT WAITING [LATE]`, with `ProbeSchedule.java` and `RunOne.java` beside it:

```bash
#!/bin/bash
# probe.sh SOURCE WORKDIR LIMIT WAITING [LATE]
# Runs ArrayStoreJUTest.testFourTasksAddIntoOneElementInsideAtomic from SOURCE (a copy of the test's file) with two
# changes made by text: its barrier's limit is LIMIT seconds in place of 60, and after its forks the forking task goes
# on only once WAITING tasks wait at the barrier (ProbeSchedule.afterForks); WAITING 'none' puts no hook in, the
# control. The class is compiled into WORKDIR,
# ahead of the tree's build on the class path, and the case runs alone through JUnit's text runner. With LATE, a number
# of milliseconds, a copy of the pool's worker thread class is compiled there too, whose every thread but the pool's
# first sleeps LATE ms when it starts (ProbeSchedule.lateStart), so that the forking task goes on before any steal.
# Run from the tree's root, after the call's setup lines.
set -u
SRC=$1 W=$2 LIMIT=$3 WAITING=$4 LATE=${5:-0}
HERE=$(cd "$(dirname "$0")" && pwd)
rm -rf "$W"; mkdir -p "$W/src/com/sun/fortress/compiler/runtimeValues" "$W/classes"
T="$W/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java"
if [ "$WAITING" = none ]; then HOOK=''; WANT=0; else HOOK='/\.fork();/a\            ProbeSchedule.afterForks(together, '"$WAITING"');'; WANT=1; fi
sed -e '/public void testFourTasksAddIntoOneElementInsideAtomic/,/public void testTwoTransactions/{
s/together\.await(60, TimeUnit\.SECONDS)/together.await('"$LIMIT"', TimeUnit.SECONDS)/
'"$HOOK"'
}' "$SRC" > "$T"
n1=$(grep -c "together.await($LIMIT, TimeUnit.SECONDS)" "$T"); n2=$(grep -c 'ProbeSchedule.afterForks' "$T")
if [ "$n1" != 1 ] || [ "$n2" != "$WANT" ]; then
    echo "probe: the transform found $n1 barrier waits and $n2 hooks after fork lines in the case, not 1 and $WANT"; exit 2
fi
echo "probe: the case as run, the lines that the probe changed:"
diff "$SRC" "$T" | grep '^[<>]'
cp "$HERE/ProbeSchedule.java" "$W/src/com/sun/fortress/compiler/runtimeValues/"
cp "$HERE/RunOne.java" "$W/src/"
EXTRA=
if [ "$LATE" != 0 ]; then
    mkdir -p "$W/src/com/sun/fortress/runtimeSystem"
    R="$W/src/com/sun/fortress/runtimeSystem/FortressTaskRunner.java"
    sed -e '/public FortressTaskRunner(FortressTaskRunnerGroup group) {/i\    protected void onStart() { super.onStart(); com.sun.fortress.compiler.runtimeValues.ProbeSchedule.lateStart(); }' \
        ProjectFortress/src/com/sun/fortress/runtimeSystem/FortressTaskRunner.java > "$R"
    [ "$(grep -c 'ProbeSchedule.lateStart' "$R")" = 1 ] || { echo "probe: no hook in the worker thread class"; exit 2; }
    echo "probe: every worker thread but the pool's first starts $LATE ms late"
    EXTRA="$R"
fi
CP=$(bin/fortress_classpath | tail -1)
javac -nowarn -d "$W/classes" -cp "$CP" "$T" "$W/src/com/sun/fortress/compiler/runtimeValues/ProbeSchedule.java" "$W/src/RunOne.java" $EXTRA || exit 2
timeout -k 5 120 java -Dprobe.late=$LATE -cp "$W/classes:$CP" RunOne testFourTasksAddIntoOneElementInsideAtomic
echo "probe: exit=$?"
```

`ProbeSchedule.java`:

```java
package com.sun.fortress.compiler.runtimeValues;

import java.io.FileDescriptor;
import java.io.FileOutputStream;
import java.io.PrintStream;
import java.util.concurrent.CyclicBarrier;
import java.util.concurrent.ForkJoinPool;
import java.util.concurrent.ForkJoinTask;
import java.util.concurrent.atomic.AtomicInteger;

/** The probe's hook, put after the forks of the four-task case: the forking task goes on only once the given number of tasks wait at the barrier. */
public final class ProbeSchedule {
    /* The process's own standard error: TestCaseWrapper taps System.err and shows it only for a failing test. */
    private static final PrintStream OUT = new PrintStream(new FileOutputStream(FileDescriptor.err), true);

    private static final AtomicInteger STARTED = new AtomicInteger();

    /** Called as each worker thread of the probe's pool starts: every one but the first sleeps probe.late ms. */
    public static void lateStart() {
        long late = Long.getLong("probe.late", 0L);
        if (late > 0 && STARTED.getAndIncrement() > 0) {
            try { Thread.sleep(late); } catch (InterruptedException e) { }
        }
    }

    public static void afterForks(final CyclicBarrier together, int waiting) {
        long deadline = System.nanoTime() + Long.getLong("probe.hold", 20000L) * 1000000L;
        while (together.getNumberWaiting() < waiting) {
            if (System.nanoTime() > deadline) {
                OUT.println("probe: schedule not reached: " + together.getNumberWaiting() + " of " + waiting + " tasks waiting after " + Long.getLong("probe.hold", 20000L) + " ms, "
                            + ForkJoinTask.getQueuedTaskCount() + " still in the forking task's queue; " + ForkJoinTask.getPool());
                return;
            }
            Thread.onSpinWait();
        }
        final Thread forker = Thread.currentThread();
        final ForkJoinPool pool = ForkJoinTask.getPool();
        OUT.println("probe: the forking task goes on with " + together.getNumberWaiting() + " tasks waiting at the barrier and "
                    + ForkJoinTask.getQueuedTaskCount() + " still in its own queue; " + pool);
        Thread watch = new Thread(new Runnable() { public void run() {
            try { Thread.sleep(2000); } catch (InterruptedException e) { return; }
            if (together.getNumberWaiting() == 0 && !together.isBroken()) return;
            StringBuilder where = new StringBuilder();
            for (StackTraceElement f : forker.getStackTrace()) {
                if (where.length() > 0) where.append(" < ");
                where.append(f.getClassName().replaceAll(".*\\.", "")).append('.').append(f.getMethodName());
                if (f.getClassName().contains("ArrayStoreJUTest")) break;
            }
            OUT.println("probe: 2 s later, " + together.getNumberWaiting() + " tasks wait at the barrier; " + pool);
            OUT.println("probe: the forking thread is " + forker.getState() + " in " + where);
        }});
        watch.setDaemon(true);
        watch.start();
    }
}
```

`RunOne.java`:

```java
import junit.framework.Test;
import junit.framework.TestResult;
import junit.framework.TestSuite;

/** Runs one case of ArrayStoreJUTest through JUnit's text runner; exits 0 only if it passes. */
public final class RunOne {
    public static void main(String[] args) throws Exception {
        Class<?> c = Class.forName("com.sun.fortress.compiler.runtimeValues.ArrayStoreJUTest");
        Test t = TestSuite.createTest(c, args[0]);
        long t0 = System.nanoTime();
        TestResult r = junit.textui.TestRunner.run(t);
        System.out.println("probe: the case took " + (System.nanoTime() - t0) / 1000000 + " ms");
        System.exit(r.wasSuccessful() ? 0 : 1);
    }
}
```

The two-task check used the same files, with the hook put after `testTwoTransactionsInitialiseOneElementOnce`'s fork line by the same `sed` over that case's lines (`/public void testTwoTransactionsInitialiseOneElementOnce/,/public void testTheRR64Store/`, `ProbeSchedule.afterForks(together, 1)`), its limit at 5 s, run as `java -Dprobe.hold=50 -cp WORKDIR/classes:$CP RunOne testTwoTransactionsInitialiseOneElementOnce`.
