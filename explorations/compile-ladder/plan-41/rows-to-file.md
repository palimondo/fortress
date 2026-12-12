<!-- The rows that climb batch 41's planner asks the coordinator to file before the launch, each in the row template's form with its reproducer's run: D-1 rewrites R-1460 with the naive-costs probe's fix and test, D-2 and D-3 are the naive-costs probe's (b) and (c), D-4 is the full checks' line that the planner's composition probe met. Each was checked against the template on a copy of the ledger (`ledger.py rewrite` and `add` with `--ledger` and `--history` on copies under the planner's tmp/), which wrote nothing to the tree's ledger. -->

# Rows to file for climb batch 41

The record cites these as draft rows D-1 to D-4 (`explorations/coordinator/CLIMB-BATCH-41.md`). The naive-costs probe's three drafts are D-1, D-2 and D-3: its draft (a) is the gap that R-1460 already holds, filed from the speed probe on the same day, so D-1 is R-1460's rewrite, not a new row. Each run below is on code equal to the batch's base `734c73269f`: `git diff --stat f3a61e53ab 734c73269f -- ProjectFortress Library` prints nothing, and the naive-costs probe ran on `f3a61e53ab`.

## D-1: R-1460 rewritten, its fix and its gated test named

`ledger.py rewrite 1460 FILE`, the row staying in "15. Performance and program shape"; checked on a copy: 'row 1460: rewritten (993 characters)'.

| 1460 | compiled, a call of a generic function at a size opened at run time, as `reflect(n)` gives, makes a fresh instance table at each call, so each call finds its callee's class by `RTHelpers.loadClosureClass`'s miss path: 21 % of C4's compiled step | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | `explorations/perf-probes/naive-costs/a-test-OpenedSizeTableJUTest.patch` | compiled microGPT speed probe | `CodeGen.openedSizeCall` emits `NEW BAlongTree` at the call (`CodeGen.java:9795-9797` at f3a61e53ab), where the team's tables are static fields (`:2942-2979`, `:3786-3871`). 40 steps of C4h: 'calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623'; with one static table per call site made at its first run (`naive-costs/a-opened-size-table.patch`), 'misses 24 ... distinct trees 16', and C4h's step 26.9 to 21.1 ms at one thread. The patch's JUnit test fails on f3a61e53ab, 2 of 2, and passes with it. From `c27be39363`. Speed only; walk does not run it. |

**Its reproducer's run.** The naive-costs probe's JUnit test, `explorations/perf-probes/naive-costs/a-test-OpenedSizeTableJUTest.patch`, run with the class in a scratch folder ahead of the tree's class path against a private copy of `caches-one`, `FORTRESS_LIBRARY=one`, on `f3a61e53ab` and on the probe's variant tree (`perf-probes/naive-costs/REPORT.md`, section 6):

    base tree:  1) testTheCallMakesNoTable … tables that the call of size makes, each time it runs expected:<0> but was:<1>
                2) testTheCallReadsItsTableFromAStaticField … expected:<1> but was:<0>
                FAILURES!!! Tests run: 2,  Failures: 2,  Errors: 0
    a tree:     OK (2 tests)

and the counting shadow, 40 steps of C4h (its section 2):

    base:      DIAG loadClosureClass(RTTI[]) calls 603852 misses 9628 distinct miss keys 24 distinct trees 9623
    variant a: DIAG loadClosureClass(RTTI[]) calls 603852 misses 24 distinct miss keys 24 distinct trees 16

## D-2: every arm after the first is made a task before it is offered

`ledger.py add FILE --section '15. Performance and program shape'`; checked on a copy: 'row 1461, in "15. Performance and program shape"'. It could go to "11. Parallelism, exceptions and control flow" instead, as the probe said. Rung T closes it.

| ? | compiled, every arm of a parallel group after the first is made a task before `forkIfProfitable` decides, so where nothing forks, always at one thread, each arm's task is made, run in line and dropped: 10 to 12 % of C4's and C5's step at one thread | NEGATIVE-BOUNDED | design limit (codegen) | silent | `explorations/perf-probes/naive-costs/session.sh` | naive-costs probe | `CodeGen.genParallelExprs` (`CodeGen.java:2544-2597` at f3a61e53ab), `BaseTask.java:26-37`, the team's order: make the task, then ask. Asking first and running the arm in line under a stand-in that takes the task's pedigree at the group's start (`naive-costs/b-arm-in-line.patch`) saves 2.7 ms of C4h's 26.9 and 2.2 of C5h's 20.0 at one thread, nothing at four. Taken at the join, the pedigree's order changes and `DrandomScheduleFreeCompiled` fails, 4110706 against 4114035. |

**Its reproducer's run.** `explorations/perf-probes/naive-costs/session.sh 3 300 <out> base=<tree> a=... b=... abc=...` and `table.py <out> 100 min`, the final session on `f3a61e53ab` and its patched trees, three rounds, load 1.8 to 3.7, minimum ms of step and Adam (the probe's section 5):

    | C4h, 1 | 26.87 | 21.08 (5.59) | 23.54 (2.74) | 18.24 (8.36) | 31 % |
    | C5h, 1 | 20.01 | 19.73 (0.23) | 17.78 (2.20) | 17.70 (2.16) | 11 % |

and the pedigree's order, the first form of the fix that took the gamma at the join, `junit.sh` with `ONE_JVM=1` on the b tree (its section 3):

    FAIL:  4110706 =/= 4114035; the sum where each node draws before its group, which no unrestored task reaches
    Tests run: 39,  Failures: 1,  Errors: 0

## D-3: walk's do ... also do makes every block a task, with no spawning test

`ledger.py add FILE --section '15. Performance and program shape'`; checked on a copy after D-2: 'row 1462, in "15. Performance and program shape"'. No rung of the batch takes it (the record's section 5, "Left out, each with its home").

| ? | under walk, every block of a `do … also do … end` group becomes a `TupleTask` (`Evaluator.forDo`), with no `TupleTask.worthSpawning` test, while a tuple's elements and a call's arguments ask it, and the compiled path asks `forkIfProfitable` for each arm | NEGATIVE-BOUNDED | implementation gap (walk) | silent | `explorations/perf-probes/naive-costs/walk-session.sh` | naive-costs probe | `Evaluator.java:252-295` at f3a61e53ab against `:350-376`; the test came in 426b7f10e0 for tuples only. The test in `forDo` (`naive-costs/c-walk-do-worth-spawning.patch`) leaves walk's quick checks within the rounds' spread at one thread and slower at four in 5 of 6 pairs: the difference is in speed only, and no Fortress program can observe it, since a group's blocks may run in any order. |

**Its reproducer's run.** `explorations/perf-probes/naive-costs/walk-session.sh` and `walk-table.py`, two rounds on `f3a61e53ab`, the base and the patched tree, each quick check's second step in ms (the probe's section 4):

    ## MicroGptFlatQuick at FORTRESS_THREADS=4
    base    6783 ( 54) rc=0 1.80 |   7317 ( 59) rc=0 6.62
    abc     6268 ( 57) rc=0 2.88 |   9626 ( 59) rc=0 3.08

All 12 runs passed their 7 checks; at one thread the two forms lay within the rounds' spread.

## D-4: the full checks' if without else

`ledger.py add FILE --section '14. Contracts, tests and tools'`; checked on a copy after D-2 and D-3: 'row 1463, in "14. Contracts, tests and tools"'. Rung K closes it.

| ? | the full checks of C4 and the APL program are ill-typed under the static rules, which walk does not check: `if s = 0 then g0.assign(fn (i: ZZ32): RR64 => g[i]) end`, an `if` without `else` whose clause is not of type `()` | NEGATIVE-VERIFIED | library bug (tests) | `basic/expressions/if.tex`, "If Expressions" | `explorations/compile-ladder/plan-41/probes/composition/run3.sh` | plan 41 composition probe | At `explorations/run-c4/src/MicroGptFlatCheck.fss:71` and `explorations/apl/mg/MicroGptAplCheck.fss:73`. The compiled checker, `FORTRESS_LIBRARY=one`, on 734c73269f with the four wall fixes of plan 41's probes: 'An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ()', so neither full check links; written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end`, each links and runs compiled, 'VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS'. Walk runs both as written. |

**Its reproducer's run.** The planner's composition probe (`explorations/compile-ladder/plan-41/probes/composition/notes.md`, section 3), on `/home/user/fortress-probe41`, seeded from the base build at `734c73269f` with the four wall fixes applied and built, its fourteen jars compiled: `FULL=1 explorations/compile-ladder/plan-41/probes/composition/run3.sh /home/user/fortress-probe41 walls-full`:

    MicroGptFlatCheck.fss:71:9-62:
        An 'if' clause without corresponding 'else' has type Array1[\RR64,0,4192\] instead of type ().
        MicroGptFlatCheck.fss:67:9-23:
          Possibly because s: ZZ32 after argument inference
    File MicroGptFlatCheck.fss has 1 error.
    MicroGptAplCheck.fss:73:9-62: (the same)

and, with the one line written `if s = 0 then ignore(g0.assign(fn (i: ZZ32): RR64 => g[i])) end` in each laid-out copy:

    link rc=0
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS      (MicroGptFlatCheck, 90 s)
    link rc=0
    VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS      (MicroGptAplCheck, 64 s)
