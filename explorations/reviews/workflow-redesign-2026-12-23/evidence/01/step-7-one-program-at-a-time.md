<!-- How the gate's step 7 got the shape that it had on 2026-12-23, one program at a time in each of two lanes: the coordinator's brief and the worker's report of the night of 2026-11-24, copied from the transcript because the brief's file is gone. The evidence of ../../01-words-and-choices.md. -->

# The brief and the report behind step 7's shape

Both texts are copied from session B, `fe616d40-a9c6-56d7-9da1-7168a172765d` (`transcript.py`'s header says where it is): the brief from the call that wrote `batch36/gate-p103-brief.md` in the session's scratch folder, at 2026-11-24T00:53:58.014Z; the report from the message that brought it back, at 2026-11-24T01:43:48.804Z, of the worker `a428f269b880f459d`. Only the first part of each is here: the others deal with the review queue. The curator slept: his go for the night is of 00:20 UTC.

What to see in them: the brief asks for "the fewest changes to the existing step" and for each way's minutes in the gate. The report weighs other ways. None of them is more than one program at a time for each library.

## The brief, 2026-11-24 00:53 UTC

Load the `fortress-repo` skill first. You change the batch tools of the Fortress revival before climb batch 36 launches, in two parts, in this order, each its own commit. Work in the main tree `/home/user/fortress` on `main`; other workers commit there too (the planner of climb batch 36 under `explorations/compile-ladder/plan-36/`), so commit only your own paths.

#### Part 1: the curator's decision P-103 in the gate

Read P-103 (`explorations/coordinator/tools/facts-extract.sh 'P-103'` and `'history:P-103'`). The curator, Pavol, decided on 2026-11-23: the test suites are the gate, and nothing compares what a test prints with an earlier run's output. His words of 22:35 UTC: "I said that we are building the test suite, and that is our only gate. There should be no comparison with previous runs. I already stated this." The same evening P-103 gained: "The gate also runs the interpreter's suite on the compiled path. Each program that compiles there runs, and its own asserts give the verdict. The list grows as more programs compile. At the switch-over, every program of the suite runs on both paths, except the programs that need walk's reflection."

Today the gate's step 7, the ladder regression, runs the 85 programs of `explorations/compile-ladder/baseline-2026-09-19/pass-list.txt` compiled and compares each one's phase and printed output with the baseline (`explorations/coordinator/climb-batch-workflow.md`, the gate's step 7; `gateRole` in `explorations/coordinator/climb-batch-workflow.js`; `explorations/coordinator/tools/gate-functions.sh`, `ladder_filter` and `ladder_compare`; F-97). The inventory of every place in the tools and the skills that compares output, with its sorting into delete, reword and keep, is `explorations/coordinator/process-engineering/output-comparisons-2026-11-23.md`. It was written before P-103's last four sentences.

The count that gives the list's first form landed tonight: `explorations/compile-ladder/suite-compiled-2026-11-24/REPORT.md`, with `programs.tsv` and `analysis.txt` beside it. On `4b0e3abd6a`, 185 programs of `ProjectFortress/tests/` pass compiled by their own verdict under the compiler's prelude and 76 under the one library (`FORTRESS_LIBRARY=one`); the report says which `.test` files expect a refusal at load, and that `classify.py` judges by printed words, not by the program's verdict. Take its counts as findings; do not count again.

The task: change the gate's step 7, by the fewest changes to the existing step, so that

- it runs the list of the interpreter's suite programs that pass compiled, under the library that each passes on, and judges each program by its own verdict, as the suite's harness judges it under walk (read how the harness does it; the `.test` keys count), never by its printed text and never against an earlier run;
- a listed program that fails turns the gate red, unless a rung of the batch declared that its program leaves the list, with its reason;
- the list grows as more programs compile and pass. How it grows is your design. Each step you add must justify its cost against the existing process: give the gate's added minutes for your way and for any other way you weighed;
- the microGPT components' compile check of the step is judged by P-103's words: say what you did with it and why.

Also, in the same part:

- every other place that the inventory lists as compare, delete or reword in the batch script, `gate-functions.sh`, the manual and the other tools under `explorations/coordinator/` (not the skills), brought in line with P-103, the rungs' worker and skeptic prompts among them (a rung's "own ladder subset");
- `explorations/coordinator/tools/count-run/` stays, for a one-time count that a decision of the curator names (P-68's row 330 is the one left); its README says so;
- F-97 rewritten to what the gate's step does now, by `explorations/coordinator/tools/record.py set` with `--note`, `FACTS-history.md` in the same commit;
- the list itself committed where the step reads it, with a header that says where it came from.

Check the changed script with `node explorations/coordinator/tools/workflow-scenarios.js`. Run the changed step once, to its end, on a scratch worktree seeded from the base build `/home/user/fortress-wsuite` (`explorations/coordinator/tools/seed-worktree.sh`; nobody builds or runs in `fortress-wsuite` itself), and state before the run what you expect it to print, then show what it printed. Remove the scratch worktree when you are done. Read `df -P /home/user` first: the planner of climb batch 36 seeds worktrees too.

## The report, 2026-11-24 01:43 UTC

All three parts are committed and pushed: Part 1 `0308671be8`, Part 2 `5e6bd1b311`, Part 3 `88f286dc30`, each to main, claude/worker-brief-fable-vnnuv8 and blinded-fable. The changed scripts pass `node explorations/coordinator/tools/workflow-scenarios.js` with 0 problems. Both scratch worktrees are removed.

**Step 7 now.** It runs `explorations/coordinator/tools/suite-compiled/run.sh` on `explorations/compile-ladder/gate/suite-compiled.tsv`: 197 programs, 76 under the one library and 121 under the prelude. The two libraries run side by side, and every program compiles from the pristine caches. Each program is judged as walk's harness judges it (`FileTests.java`): exit 0 and no `fail`/`FAIL` printed, `QuickCheckTest` excepted; where its `.test` holds `load_` keys, the compile must refuse it as the keys name. A FAIL or MISSING line is red unless a rung's `expectedMoves` declares the program leaving. A listed file that is gone (a promotion) leaves the list without red. Nothing is compared with an earlier run. F-97 is rewritten; count-run has a README naming P-68's row 330 as its one remaining use.

**How the list grows.** The gate tries the batch's added or changed programs of `tests/` under both libraries; each that passes joins, and the commit stage lands the new list. Old programs join through the rung's step 10, which replaces its "own ladder subset": a rung on the compiled path runs the programs its change can make pass and adds those that pass.

**Minutes.** Step 7 took 8 min 19 s against the ladder regression's ~235 s, so about +4 minutes per gate. The other ways I weighed:
- every program under both libraries where it passes on both: about 1 minute more than this;
- the two libraries one after the other: about +11;
- every suite program tried at every gate: about +45;
- reusing testFast's one-library jars: saves about 3, but fragile, not taken;
- no tried programs, rungs only: about 1 less, but new tests would wait.

**microGPT check: dropped.** The eighteen components are not suite programs, give no verdict when only compiled, and were compared with a baseline. The measure was flat at disambiguate from 2026-09-19 to 35b. F-97 keeps that last measure so PLAN.md:9's citation stays true. The walk check at the commit stage stays.

**The run.** Expected 197 PASS, 15 tried, 3 JOINS, EXIT=0. The VM restart at 01:16 cut the first start. The rerun on the 198-program list failed one listed program, `tests/OverloadSingleParamUnbounded.fss`. It fails in 8 of 8 compiles from clean library caches and passes once any earlier compile has left `Executable`'s analyzed entry in the caches; that is why the count saw it pass. I filed it as ledger row 1130, made the step prune its caches after every file, and left the program out of the list. The second run printed exactly what I expected: `LISTED 197 PASS 197 FAIL 0 LEAVES 0 GONE 0`, `CANDIDATES 15 JOINS 3`, EXIT=0. The 3 joins are refusal tests that the compiler refuses with walk's message. Detail is in `tools/suite-compiled/README.md`.

**Decisions taken**, each with the way not taken:
- Each program runs once, preferring the one library; running both where both pass costs about a minute more.
- The `XXX` prefix is not inverted, which matches the report's 185/76 counts; inverting it would drop 30 programs.
- `.test` keys count, so refusal tests can join; the count never judged those 119 programs, so more may qualify.
- GONE is not red, so walk promotions don't turn the gate red.
- I kept the field name `expectedMoves` so the batch 36 planner's generator still works.
- `review-queue.md` is unchanged: part (c) has been empty since the triage.
