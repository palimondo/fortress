# Skeptic's check of rung J (`rung-tests-array-store-barrier`): approved, with one commit of corrections, none contested

Head judged: `9164cadd61`. Head after the corrections: `ba42d306f8`, then this file. No code was changed after the worker's `a26fc9edb2`, so nothing was built and no suite was run.

## Verdict

**Approved.** The repair removes the cause: under every schedule forced here the base's case times out and the repaired case passes, and the repaired case still fails where an update loses a write. Three statements of the report and the record were wrong or too wide and are corrected in `ba42d306f8`.

## What was run

The programs are the skeptic's own, not the worker's probe. Each takes the case from git at `e95e207f4e` ("base") or `a26fc9edb2` ("head"), changes it by text, compiles it ahead of the worktree's build and runs the case N times in one JVM through JUnit, as `run.sh VERSION VARIANT TIMES LIMIT_MS`; LIMIT_MS replaces the barrier's 60 s. The rung changes no class of the run time, so both versions run on the same pool, transactions and store. OpenJDK 25.0.5.1, 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.10GHz', family 6, model 207, 2100.000 MHz, booted 2026-12-22 10:35:46, load 5 to 13, `FORTRESS_THREADS=1` in the shell (the case makes its own pool of four threads, which that variable does not reach).

The variants: `plain` changes the limit alone; `each` waits after each fork until a worker took the task, at most 300 ms; `first` forks the first task, waits until a worker took it, then forks the rest and goes on; `delay:N` spins N microseconds between the forks and what follows; `wait3` holds the forking task until three tasks wait at the barrier; `managed` and `five` are `wait3` with the barrier's wait inside `ForkJoinPool.managedBlock`, and with a pool of five threads; `lostelement` and `lostcell` take the element's, or the cell's, update round the transaction. `queued` is the length of the forking task's queue when it goes on.

### The reserved point: a forced schedule under which the repaired test still waits past its limit

Not reached. Schedules that the worker did not force, on both versions:

    base each (limit 2000 ms) : 0 of 6 pass; ... failures {the four tasks did not run at once: java.util.concurrent.TimeoutException=6}
          schedule: queued=0 queued=0 queued=0 queued=1 x6
    head each (limit 2000 ms) : 40 of 40 pass; slowest 243 ms; ... failures {}
          schedule: queued=0 queued=0 queued=0 end-size=4 x40
    head first (limit 1000 ms) : 40 of 40 pass; slowest 289 ms; ... failures {}
    head plain (limit 5000 ms) : 300 of 300 pass; slowest 87 ms; ... failures {}
    head plain (limit 5000 ms) taskset -c 0: 60 of 60 pass; slowest 127 ms; ... failures {}
    head each (limit 5000 ms) taskset -c 0: 60 of 60 pass; slowest 139 ms; ... failures {}

The repair also holds by reading: no join comes before the forking task's own barrier wait ends (`ArrayStoreJUTest.java:219-221`), so until the four meet, the pool's four threads each run at most one of the four tasks, and a queued task always finds a thread that is not at the barrier. What remains is the pool's own promise to run a queued task on a free thread.

### The trigger

    base first (limit 1000 ms) : 0 of 10 pass; ... failures {the four tasks did not run at once: java.util.concurrent.TimeoutException=10}
          schedule: queued=0 queued=3 x10
    base delay:0    13 of 15 pass     head delay:0    40 of 40 pass
    base delay:100   6 of 15 pass     head delay:100  40 of 40 pass
    base delay:1000  1 of 15 pass     head delay:1000 40 of 40 pass
    base delay:5000  0 of 15 pass     head delay:5000 40 of 40 pass
    base plain (limit 1000 ms) : 58 of 60 pass; ... failures {the four tasks did not run at once: java.util.concurrent.TimeoutException=2}
    head plain (limit 1000 ms) : 60 of 60 pass; ... failures {}

One task taken before its join is enough, with the other three still queued. The last pair shows the row's failure with nothing forced: the base's case, its limit alone changed, times out 2 of 60 runs in one JVM; the repaired case none of 360 (300 above, 60 here).

### The case still catches a lost write

    base lostelement : 1 of 15 pass; failures {the element's total expected:<8000> but was:<fewer or other>=11, the four tasks did not run at once: java.util.concurrent.TimeoutException=3}
    head lostelement : 0 of 15 pass; failures {the element's total expected:<8000> but was:<fewer or other>=15}
    base lostcell : 1 of 15 pass; failures {a cell updated in the same transactions expected:<8000> but was:<fewer or other>=9, the four tasks did not run at once: java.util.concurrent.TimeoutException=5}
    head lostcell : 2 of 15 pass; failures {a cell updated in the same transactions expected:<8000> but was:<fewer or other>=13}

Each sum's assertion fails for its own update, and the four tasks still contend: the repair did not turn them into a sequence. The three assertions are the base's, word for word (`ArrayStoreJUTest.java:224-226`).

### The two ways not taken

The report says, without a run, that `managedBlock` passes only by the pool adding a thread past its four, and that five threads pass because a spare worker is free. Both hold:

    base managed (limit 2000 ms) : 20 of 20 pass; ... schedule: waiting=3 queued=1 size=4 end-size=6 x20
    base five (limit 2000 ms) : 20 of 20 pass; ... end-size=5

A fourth way is not in the report's decision 1: `ForkJoinTask.invokeAll(tasks)`, one line, which walk's evaluator uses (`interpreter/evaluator/Evaluator.java:288`, `:379`). It is no trim here: as its documentation reads from memory (it is not in the tree), it promises to run all the tasks, not that the caller runs one, and the case rests on exactly that. The worker's three lines state it.

## Findings and corrections, all in `ba42d306f8`

1. **The trigger was stated too narrowly.** `REPORT.md` ("What changed and why"), `record.md`'s finding and R-1069's new claim said that the case timed out when three workers had taken the first three tasks before the join. `base first` above shows that the first task alone is enough; the worker's own run with 4 tasks 'still in its own queue' at the hook pointed there. The claim, the finding and the report now name that condition. `record.md`'s "any delay of a few milliseconds", which rested on one run, now gives the counts above.
2. **`record.md`'s close command does not run.** On a copy of the ledger, `ledger.py close 1069 --commit a26fc9edb2 --test compiler/runtimeValues/ArrayStoreJUTest.java` printed 'is not a file under the test folders' and exited 1. The command now gives `--test none` and a note that names the case, the form of the closes of R-955 and R-1477; on the copy, after the rewrite, it printed 'row 1069: FIXED by a26fc9edb, test none'. The rewritten line passes `ledger.py check --rows`, '1 rows, 0 fail the template'.
3. **The FACTS hand-over said that "generated code blocks a worker only in its joins".** No run or reading supported it, and the class loader's lock is a counterexample (`runtimeSystem/InstantiatingClassloader.java:252`, F-25). It now says that generated code waits for another task only in its joins, names the monitor, and adds what `managedBlock` does to the pool.

No program can observe a correction of prose; the runs above are what shows each right.

Not in a file, so not corrected: the worker's returned result says that the other schedules passed "18 of 18". Its logs and `REPORT.md`'s table hold 15 (none, 0, 1, 2 and late, three each), all passing.

## The checks

1. **Stages.** None ran. The code diff is `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrayStoreJUTest.java` alone, outside the general list of folders but named STAGE_BLIND by the rung's section; nothing but the test runner reads it.
2. **The goal and its test.** No Fortress program can observe a JUnit case's schedule, so no test was owed first. The probe came first all the same: its 'Expected failure:' line was echoed at 09:54:24 (call 1g5f99) before the command, the run printed 'Tests run: 1,  Failures: 0,  Errors: 1' and the `TimeoutException` by 09:54:34, and the edit came at 09:56:43 (m5Ap6W). After it, the forced schedule passed (hHwhsU, o7YEnm), and the class ran 8 of 8 at `FORTRESS_THREADS` 1 and 4 (2MVseQ, R8311W). One expected line was wrong, that the hook holding for no task would pass (A6HTWr); the worker found the cause, the hook's own print, and ran a control without a hook. The probe's text in `REPORT.md` is the file that ran, by `diff`.
3. **The diff.** Three lines for two. It does what the report says and only that. Its order, forks from the last, joins from the most recent, is the code generator's rule ('ALWAYS fork and join stack fashion', `compiler/codegen/CodeGen.java:2726-2729`), and the arm in place is its arm 0 (`:2797-2799`).
4. **Where the fix belongs, and the sibling sites.** The test, as the section says. The other uses of a synchronizer or a fork in the tests: `testTwoTransactionsInitialiseOneElementOnce`, two tasks on four threads, where a thread is always free; `RTTIsizeJUTest`, eight plain threads behind a start latch, on no pool; `fib_tests/FibTests.java`, no barrier. None has the defect.
5. **The test's own form.** Its assertions cite no specification; the one new comment says why one task is not forked.
6. **The differential.** Above. No Fortress construct is touched, so there is no program to compare under walk and compiled.
7. **The homes.** R-1069, home 1, repaired. The runs here measured no other defect.
8. **The ledger.** R-466 and R-1069 cite the file; R-466 is untouched. No row is filed.
9. **The report.** The five provenance lines hold: the citations opened say what they claim, and the two greps of the specification print nothing. No sentence of the specification is made false. "Revival change: none" is right, since the file is the revival's (`a6c884cd80`).
10. **Names.** The rung adds none.
11. **A loud failure made quiet.** None: the barrier's limit and its `AssertionError` stand, and `invoke()` throws what the task in place threw, as `join()` did.

## The drift check

No decision site. The diff adds or widens no representation or boxing, no mangled name or naming-table entry, no dispatch arm, no rewrite of the class loader and no code of a `builtinPrimitive` binding; it orders a test's forks and joins (`ArrayStoreJUTest.java:219-221`). There is no thing decided to search the tree for.

## The curator's three criteria

- **Slower?** No. Nothing of the compiler or the run time changes, and the case ends within 0.4 s in every run here.
- **Smallest?** Yes: three lines in one test, with no helper, no wider pool and no change of the limit.
- **Correct?** Yes: where the first task was taken before its join, 0 of 31 runs of the base's case pass (`each` 6, `first` 10, `delay:5000` 15), and every run of the repaired case passes.

## Points to report

- The probe, the repair and its way, the assertions, the drift check's places and the edited file, as `REPORT.md` lists them, with the corrections above.
- The reserved point: not reached.
- None holds the push.
