<!-- The brief of the Opus planner of climb batch 41: all three microGPT programs compiled and running on the one library, with the naive costs of the compiled step removed, in one run; the curator's word of 2026-12-11. -->

# Planning climb batch 41

Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md`, `references/compiler.md`, `references/library.md`, `references/interpreter.md`, `references/tests-writing.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "The manifest and the scatter", "Preparing a batch record" and "Before the launch". The last batch's record, `explorations/coordinator/CLIMB-BATCH-40.md` (run 2's sections), its brief `explorations/compile-ladder/plan-40/planner-brief.md` and its generator `explorations/compile-ladder/plan-40/manifest/` are the form to follow. You write the batch record, its generator and a proposed change of PLAN, and commit them on your branch. You make no fix.

## Where you work

- Your worktree is `/home/user/fortress-plan41`, branch `plan-41-2026-12-11`, cut from `main`'s head. Commit there by named paths and push only that branch. Do not touch `/home/user/fortress`, and do not commit on `main`.
- Do not edit `PLAN.md`. Write the change that PLAN needs, line by line with each moved line, in `explorations/compile-ladder/plan-41/plan-change.md`.
- Do not write the gap ledger. Write each row you need filed, in the row template's form with `?` in its number cell, in `explorations/compile-ladder/plan-41/rows-to-file.md`, each with its reproducer's run. Cite such a row in the record as "draft row D-n". Among them are the naive-costs probe's three draft rows.
- **Build the batch's base build first,** as the manual's "Before the launch", step 2, gives it: `/home/user/fortress-base41`, detached at `main`'s head when you start, with `ant compileAll`, the library order, the one library's jars and one walk run. Then leave it alone: read and run programs there only with a private caches folder. Seed your probes' worktrees from it with `explorations/coordinator/tools/seed-worktree.sh`. Name the commit it is at in your report.

## What the batch is for

The curator's words of 07:59 UTC on 2026-12-11: "pack the next batch to the rim with smart decisions, eliminating naive work, eliminating all the gaps, rows that were detected that are blocking us, so that we get everything compiled. I mean, all the 3 programs compiled and running relatively fast-ish". He chose one run with everything: "I'm still leaning 1 run with everything", since the probes already measured each fix on patched trees.

**The target:** the quick checks of all three programs, C4 (sized), C5 and the APL program, run 7 of 7 compiled on the one library with no workaround. The naive costs of the compiled step go too.

## Its inputs, each to read
- **Today's probes,** each with its patch and test beside its report:
  - `explorations/compile-ladder/plan-41/probes/r1435/`: C4's wall, the missing dispatch through a later supertrait (R-1435, R-1457).
  - `explorations/compile-ladder/plan-41/probes/r1436/`: C5's wall, the checker's name capture (R-1436, R-1458).
  - `explorations/compile-ladder/plan-41/probes/apl-compiled/`: R-1063 and R-1441.
  - `explorations/perf-probes/naive-costs/`: R-1460, the lookup table per call site; the arm run in place where nothing forks; walk's `do … also` check, which gained nothing.
  - `explorations/perf-probes/microgpt-compiled/`: the step's time split, and section 8 on `mul`'s leaf.
  - `explorations/compile-ladder/plan-41/probes/prelude-harvest/`: the prelude's designs that the one library lacks.
- **The curator's decisions:**
  - **P-186:** one run-time grain knob, read on both paths, which the scalar ranges, the strided ranges and `mul`'s new leaf take. The compiled path's knob is read by `nativeHelpers/runtime.loopChunk()`. The coordinator's proposal for its meaning, not his decision: "a dimension of at most N elements runs in sequence", so that `mul`'s leaf is a block of at most N by N by N. Plan that, or give a better reading as a fork.
  - **P-187:** `drandom` and `drandomZZ32` move into the one library, with the tasks' pedigree.
- **The post-batch review's list for the batch after:** `explorations/reviews/batch-40b-review.md`. Its finding that no stage of a batch compiles microGPT means the gate needs a step that compiles and runs the three quick checks, report-only beside the walk check. Write that step's design, as a change to the gate's scripts and the workflow's manual, in `explorations/compile-ladder/plan-41/gate-step.md`; the coordinator applies it to the workflow.
- **PLAN:** phase 4, step 2; phase 5; phase 6's new order, which opens with the measured costs. Take, by P-180, the open rows that cite the files a rung edits.

## What to plan
As `plan-40/planner-brief.md`, "What to plan", items 1 to 4 ask, with these changes:
1. **One run.** Size its rungs so that no two edit the same declaration. The four wall fixes and the lookup table touch `CodeGen.java`, the checker and the parser: say how the gather orders them.
2. **The model's text.** No rung changes a model line (P-87). The probes needed none.
3. **Not in this batch:** the array design and the unboxing work, which two probes measure beside it (`explorations/perf-probes/unboxing-plan/`); the harvest's D3 and D4, which wait for the curator; and the switch-over's own step.
4. **Forks.** Reason from the team's design, the library's own way and plain sense first. Give only what stays open as a fork, with its ways, your default and what each way changes for microGPT.
5. **The generator** goes in `explorations/compile-ladder/plan-41/manifest/` (`gen41.py`, `lists41.py`, `check41.js`, on the model of plan 40's). Do not splice its block into the batch script.

## Your report
Commit on your branch, and push the branch:
- the record `explorations/coordinator/CLIMB-BATCH-41.md`;
- the generator;
- `plan-change.md`, `rows-to-file.md` and `gate-step.md`;
- your probes' notes, under `explorations/compile-ladder/plan-41/probes/`.

Your final message:
- the rungs, each with its rows;
- the forks;
- the base build's commit;
- the count of rows taken and left out;
- the estimate in tokens and hours;
- anything that should stop a launch.

Keep every wait under 240 seconds.
