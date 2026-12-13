<!-- The measurement steps owed before the batch after climb batch 41 (explorations/reviews/batch-41-review.md, "The steps due before the next launch", steps 3 to 5): the base build brought to climb batch 41's landing b8fccfd90d and built; microGPT's two full checks and C5's check beside C4 compiled on the one library, once; the steady step of C4 and C5 at one and four threads, alone; and the compiled ladder of plan-38 again, against run 4's count of 45 of 53. -->

# The base build at `b8fccfd90d`, and its measures

**In short.** The base build `/home/user/fortress-base41` is at `b8fccfd90d`, built, clean. On it, compiled on the one library with no program hack: C4's `MicroGptFlatCheck` 'VERDICT: 40 PASS, 0 FAIL of 40' (40 s), the APL program's `MicroGptAplCheck` 'VERDICT: 40 PASS, 0 FAIL of 40' (52 s), C5's `MicroGptAgainstC4` 'VERDICT: 14 PASS, 0 FAIL of 14' (36 s), as expected; R-1463's close stands, no row filed. The steady step (step and Adam, the fastest of steps 100 to 300, median over five rounds): C4 10.81 ms at one thread and 11.79 ms at four; C5 10.05 ms at one and 10.85 ms at four, so four threads are still slower than one. The ladder: 46 of 53 rungs run compiled as written and print what walk prints, against 45 of 53 at `f7f7f7edc4`; 68 of 75 programs, against 67; `W02FileRead` moved, R-1172 being fixed; the one wall left is the model's own types under the checker (F-58), 7 programs.

## 1. The base build

`/home/user/fortress-base41` was detached at `734c73269f` (climb batch 40b's code), clean, and `b8fccfd90d` descends from it (`git merge-base --is-ancestor HEAD b8fccfd90d` exit 0). Commands, after the skill's setup lines, in the tree:

    git checkout --detach b8fccfd90d                       # HEAD b8fccfd90df9aac9d6e414b92cbd942bd0c835f4
    ant compileAll                                         # 'BUILD SUCCESSFUL', 'Total time: 43 seconds';
                                                           # 'Caches .../caches started again, empty', caches-one alike
    (cd ProjectFortress; ../bin/fortress compile <each of the five>)   # the library order, rc=0 each, 4+10+6+2+1 s, five jars
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh one \
        ProjectFortress/one_library_tests OneLibraryComponents.test     # 'OK (14 tests)', real 2m51.952s
    bin/fortress ProjectFortress/tests/BooleanOps.fss      # rc=0
    git status --porcelain                                 # nothing

`default_repository/caches-one/bytecode_cache` holds 14 jars, `fortress.FortressLibrary.jar` among them. The build's stamp: `b1e3760f2cf3bd22321593de2f2673584d7b15d4 java 25.0.5.1+2-1-24.04.1-Ubuntu`. After all the runs below, `git status --porcelain` in the base build still prints nothing.

## 2. The composition checks, once

    FULL=1 explorations/compile-ladder/plan-41/probes/composition/run3.sh /home/user/fortress-base41 landed

from 01:18:01 UTC, load '1.32 1.06 0.50', the model test's headless calls running beside it; real 2m34.830s. Every compile, link and run exited 0. The program files are those landed: the checks' `assign` line is already `ignore(...)` (`explorations/run-c4/src/MicroGptFlatCheck.fss:71`, `explorations/apl/mg/MicroGptAplCheck.fss:73`).

    ## c4   batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (66 ms): diff 4.440892098500626E-16 PASS
            VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS        rc=0 secs=40
    ## apl  batch 1 step 2 loss 3.4242727838717717 vs 3.424272783871772 (64 ms): diff 4.440892098500626E-16 PASS
            VERDICT: 40 PASS, 0 FAIL of 40 -- ALL PASS        rc=0 secs=52
    ## c5   step 2 loss 3.4242727838717717 vs C4's 3.4242727838717717 (44 ms): diff 0.0 PASS
            VERDICT: 14 PASS, 0 FAIL of 14 -- ALL PASS        rc=0 secs=36

`secs` is the link and the run together (for C5, after its three compiles); they are wall times beside other work, not measurements. The expectation, 40, 40 and 14 (`reviews/batch-41-review.md`, Part 1, finding 7), holds. The APL program's full check passes, so R-1463's close stands and no row is filed.

## 3. The steady step at one and four threads

The programs laid out and linked by `explorations/perf-probes/naive-costs/run.sh /home/user/fortress-base41 build c4` and `build c5` (each quick check 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS'), no hack patch, then five rounds, each C4 at 1 and 4 threads then C5 at 1 and 4, 300 steps a run:

    run.sh /home/user/fortress-base41 steps <c4|c5> <1|4> 300 time-<prog>-t<n>-base-r<round>
    python3 explorations/perf-probes/naive-costs/table.py <tree>/tmp/mgc/out 100 min      # and 100 median

**The machine:** `machine: date 2026-12-13T01:59:21Z, boot 2026-12-13 00:45:50, nproc 4, cpu 'Intel(R) Xeon(R) Processor @ 2.30GHz' (family 6, model 173), MHz 2300.000 2300.000 2300.000 2300.000, load '0.06 0.07 0.43', jdk 'OpenJDK Runtime Environment (build 25.0.5.1+2-1-24.04.1-Ubuntu)'`, `FORTRESS_THREADS` 1 or 4 as named, `JAVA_FLAGS=-Xmx4g -Xss64m`. Nothing else ran: no `claude -p` process and no other JVM at the start; the load rose to 2.65 by the end, the runs' own four threads. The rounds ran 01:59:21 to 02:02:18 UTC, all 20 with rc=0 and the losses 3.365966947584851 and 3.4242727838717717 at steps 1 and 2.

Step and Adam together, ms, over steps 100 to 300 of each run:

| statistic | C4, 1 thread | C4, 4 threads | C5, 1 thread | C5, 4 threads |
|---|---|---|---|---|
| fastest step, rounds 1 to 5 | 10.70, 10.81, 12.13, 9.73, 11.91 | 11.79, 13.02, 12.04, 11.02, 11.58 | 10.12, 10.05, 9.49, 9.93, 10.42 | 13.64, 10.25, 10.55, 11.61, 10.85 |
| **fastest step, median of rounds** | **10.81** | **11.79** | **10.05** | **10.85** |
| median step, median of rounds | 12.60 | 13.71 | 11.07 | 13.21 |
| times F-355's Java step, 0.113 ms (fastest) | 96 | 104 | 89 | 96 |

Read against the review's table (`reviews/batch-41-review.md`, section 6): the landed step at one thread, 10.81 ms (C4) and 10.05 ms (C5), falls at the low end of the predicted 10.6 to 14.4 and 10.1 to 14.1 ms, near "F1 at `whole`" (10.61, 10.05); and four threads stay slower than one for both programs, as every row of the floors was, so the forecast's "four threads faster than one for the first time" (`CLIMB-BATCH-41.md`, "The measures") does not hold on the landed tree. The F1 rows were taken on a machine booted 2026-12-11 23:22:34 (same CPU lines), so by the record's rule they are set beside these, not compared as a measured difference. Against F-488 (27.7 and 20.7 ms before the batch, another boot) likewise.

## 4. The compiled ladder again

The ladder writes jars into the tree's `caches-one` and walk's entries into its caches, so it ran in a worktree seeded from the base build, not in the base build itself (decision 1):

    explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base41 /home/user/fortress-ladder42 - b8fccfd90df9aac9d6e414b92cbd942bd0c835f4
        # 'seeded from /home/user/fortress-base41 (b8fccfd90d) in 5 s'; 14 one-library jars in the copy
    explorations/compile-ladder/plan-38/probes/ladder.sh .        # in the worktree, from 01:20:46 UTC; real 13m53.602s

`EXIT=1` is the last test's status, as in the earlier notes (walk exited 0 on `W04Forward`). All 75 programs ran under walk with exit 0. `git status --porcelain` in the worktree printed nothing after.

**The count.** 68 programs read 'walk=0 compile=0 run=0 same=yes stage=passes' (67 at `f7f7f7edc4`). Of the 53 rungs as written, **46 run** (45 at `f7f7f7edc4`, `plan-39/probes/ladder-after-run-4.md`); every `b` spelling runs, so 52 of 53 as written or respelt (51), `V32Flat` having no sized spelling.

**What moved.** `W02FileRead`, rung 51, now links and runs and prints walk's lines, 'first two lines: emma, olivia; length 6' and 'readLines: 3 lines, the last ava'. Its wall was R-1172, now FIXED by `8b04e7417` (`explorations/fortress-gap-ledger.md:1158`). Nothing moved back. `W04Forward` prints walk's four values, 'loss = 2.0245645145698967' among them.

**The walls.** One wall stands, the model's own types under the checker (F-58, P-87, no row), 7 programs, each 'walk=0 compile=255 run=- same=- stage=checker', with the same first lines as at `f7f7f7edc4` (each program's folder written `DIR`):

    DIR/V12Diag.fss:25:9-92:     Function body has type Array2[\RR64,0,s,0,s2\], but declared return type is Matrix[\RR64,s,s2\].
    DIR/V23Batched.fss:30:23-34: Could not check call to function plane
    DIR/V25Rows.fss:29:22-31:    Could not check call to function row      (V26Rows2 alike)
    DIR/V27Rows3.fss:29:33-46:   Could not check call to function row3     (V28Rows3x2 alike)
    DIR/V32Flat.fss:24:20-25:    Array[\RR64,(ZZ32, ZZ32)\] has no getter called sizes

No program stopped at the class loader, so no verifier-off pass ran.

## 5. Decisions

1. **The ladder ran in a seeded worktree at `b8fccfd90d`, not in the base build.** The brief says "on the base build"; the worktree part of the skill keeps the base build's caches for seeding, and `ladder.sh` writes jars into `caches-one` and walk entries into `caches`. The worktree holds the same commit and a copy of the base build's build and caches, so the code run is the base build's. Run 4's note did the same (`plan-39/probes/ladder-after-run-4.md`, section 1). No decision of the curator covers it.
2. **Five rounds of 300 steps, the fastest step per run and the median over rounds** as the headline, the median step beside it: the review's F1 rows use "the fastest of steps 100 to 300 of a 300-step run". The other choice, the median step, is in the table.
3. **The timings started at 01:59:21 UTC**, a minute before the brief's 02:00, at the coordinator's word that the model test's calls had finished; the load at start was 0.06 and no `claude -p` process was live.

## 6. Defects

None found. No new row: the APL program's full check passes (section 2), and the ladder shows no new wall (section 4).

## 7. For FACTS

- **On climb batch 41's landing `b8fccfd90d`, microGPT's two full checks and C5's check beside C4 run compiled on the one library as written: 40 of 40 (C4 `MicroGptFlatCheck`), 40 of 40 (APL `MicroGptAplCheck`), 14 of 14 (C5 `MicroGptAgainstC4`).** Limits: one run each, at `FORTRESS_THREADS=1`; the checks' `assign` line is the landed `ignore(...)` spelling. Choice it guards: R-1463's close stands; no hack or respelling is needed to run them. Defects: none. Evidence: the command and verdicts of section 2, on the base build at `b8fccfd90d`. Detail: section 2.
- **The landed tree's compiled steady step (step and Adam, fastest of steps 100 to 300, median of five rounds) is 10.81 ms for C4 and 10.05 ms for C5 at one thread, and 11.79 ms and 10.85 ms at four threads: about 96 and 89 times F-355's 0.113 ms at one thread, and four threads slower than one.** Limits: one session of five rounds; the median step is 12.60, 13.71, 11.07 and 13.21 ms; `FORTRESS_LOOP_CHUNK` unset (16); the floors F1 and F-488 were taken on other boots, so they are set beside, not differenced. Choice it guards: the forecast that four threads beat one does not hold on the landed tree; phase 6's next line starts from about 10 ms. The number: 10.81 / 10.05 ms at one thread, for PLAN phase 6's first line. Evidence: `run.sh /home/user/fortress-base41 steps ...` and `table.py ... 100 min`, commit `b8fccfd90d`, machine: 4 CPUs, 'Intel(R) Xeon(R) Processor @ 2.30GHz', family 6, model 173, MHz 2300.000, booted 2026-12-13 00:45:50, load 0.06 at start, OpenJDK 25.0.5.1. Detail: section 3.
- **The compiled ladder of plan-38 on `b8fccfd90d`: 46 of 53 rungs run compiled as written and print what walk prints (68 of 75 programs); R-1172's rung 51 now runs; the only wall left is the model's own types under the checker, 7 programs.** Limits: the ladder's own copies of the vocabulary's operations, not C4's `FlatArrays`; one run. Choice it guards: no ladder wall stands but F-58's sites, which are decision D's matter (P-87). Defects: none new; F-58's sites have no row. Evidence: `ladder.sh` in `/home/user/fortress-ladder42` seeded at `b8fccfd90d`, section 4's verdicts. Detail: section 4.

## 8. Commands

- The timed rounds: a loop over `run.sh <tree> steps <prog> <n> 300 time-<prog>-t<n>-base-r<round>` (five rounds, C4 then C5, 1 then 4 threads), so `table.py` reads them; `run.sh`'s own `session` mode runs only the hack variants `c4h`, `c5h` with the shadows, which the landed tree does not need.

## 9. Rules for the skills

None.

## 10. Questions for the curator

None.
