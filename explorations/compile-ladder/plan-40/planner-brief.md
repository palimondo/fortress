<!-- The brief of the Opus planner of climb batch 40: microGPT compiled on the one library, the walls that the ladder and probes A and B show after climb batch 39's runs 1 to 3; the curator's standing go of 15:07:33 UTC on 2026-12-09. -->

# Planning climb batch 40

Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md`, `references/compiler.md`, `references/library.md`, `references/tests-writing.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "The manifest and the scatter", "Preparing a batch record" and "Before the launch". The last batch's record, `explorations/coordinator/CLIMB-BATCH-39.md`, its brief `explorations/compile-ladder/plan-39/planner-brief.md` and its generator, `explorations/compile-ladder/plan-39/manifest/`, are the form to follow. You write the batch record, its generator and a proposed change of PLAN, and commit them on your branch. You make no fix.

## Where you work

Your worktree is `/home/user/fortress-plan40`, branch `plan-40-2026-12-10`, cut from `main` after climb batch 39's run 3 review (`e62bfbded2`) with the ladder after run 3 merged. Commit there by named paths and push only that branch. Do not touch `/home/user/fortress`, and do not commit on `main`: a record-landing workflow is writing `main`, and run 4's preparation is on another branch. For the same reason:
- Do not edit `PLAN.md`. Write the change that PLAN needs, line by line with each moved line, in `explorations/compile-ladder/plan-40/plan-change.md`; the coordinator applies it after the landing.
- Do not write the gap ledger. Write each row you need filed, in the row template's form with `?` in its number cell, in `explorations/compile-ladder/plan-40/rows-to-file.md`, each with its reproducer's run. Cite such a row in the record as "draft row D-n"; the coordinator files them and puts their numbers in.

The landed build to read and to run programs on is `/home/user/fortress-base39d`, at `5591d372a1`, run 3's landing: run programs there only with a private caches folder, and compile nothing there. Probes go in worktrees that `explorations/coordinator/tools/seed-worktree.sh` seeds from it.

## What the batch is for

The curator's word at 15:07:33 UTC on 2026-12-09: "After the run 3 lands, I want you to prepare the next climb batch 40 according to our standing priorities. You are go for planning, review and launching R40 on your own after run 39 is fully finished. I mean climb 39 with all its parts." The standing priorities are PLAN's order (P-33): phase 4, the switch-over, microGPT's slice first. Climb batch 39 took step 2's first target: a matrix and the library's `DOT` run compiled on the one library. Climb batch 40's target is the next result on that road: microGPT's own programs compiled and run on the one library, as far as the walls allow, up to one training step of the model compiled, printing walk's values.

Its inputs, each to read:
- The ladder after run 3, `explorations/compile-ladder/plan-39/probes/ladder-after-run-3.md`: 45 of 53 rungs as written; the walls in order, the model's own types under the checker (F-58, 7 programs) and R-1172 (1 program).
- Probe A, `explorations/compile-ladder/plan-40/probes/rehearsal/REPORT.md`: the Fable C5 compiled to one training step in a scratch tree, past the walls by hacks, with the walls met behind climb batch 39's in order, each with its cause and its fix's shape (R-448, R-1172, R-1278, R-1279, R-1300, its drafts D1 and D2). Run 2 fixed R-1173. Check each of its walls against the tree at `5591d372a1` before you plan it.
- Probe B, `explorations/compile-ladder/plan-40/probes/loaders/REPORT.md`: R-1172 and six more causes in `File` and `FileSupport`, a prototype that clears them in three library files, and its question on adding `File` and `FileSupport` to `OneLibraryComponents.test` and to the distance's targets. Decide that question by the record and the design's intent, or give it as a fork.
- The lists for the batch after in the post-batch reviews of runs 1 to 3: `explorations/reviews/batch-39-review.md`, `batch-39b-review.md` and `batch-39c-review.md` (run 3's lists name the rows that go to climb batch 40, not run 4).
- PLAN's phase 4, step 2 ("The step's other walls") and step 3, and the list "Beside the steps", for the rows that a rung editing their files takes by P-180.

Run 4 of climb batch 39 (rungs E, C, H and A of `CLIMB-BATCH-39.md`, amended now on another branch) lands before climb batch 40 launches, and its landing is your batch's base. Take no row that run 4's sections take. The coordinator reads your record again against run 4's landing before the launch.

## What to plan

As `plan-39/planner-brief.md`, "What to plan", items 1 to 9 ask, with these changes:
1. **The model's text.** P-87: the model's text is the notation; a repair that changes a line of microGPT's three programs is shown to the curator as a diff before it is built, and decision D (sized types in C4) waits until after microGPT compiles. So for the wall of the model's own types under the checker, list each error site in C4, the APL program and the Fable C5 with its cause; plan the checker's or the library's or the vocabulary's fix for each that one of them can clear; and write each site whose fix needs a model line as a diff in `explorations/compile-ladder/plan-40/model-diff.md`, with its cause and why no other repair clears it. No rung changes a model line.
2. **PLAN.** Write PLAN's change in `plan-change.md` (above), not in PLAN.
3. **Forks.** Reason from the team's design, the library's own way and plain sense first; most forks settle there. Give only what stays open as a fork, in the form of climb batch 36's section 3, with its ways, your default and what each way changes for microGPT. A named open question that the design's intent settles is not a fork.
4. **The generator** in `explorations/compile-ladder/plan-40/manifest/` (`gen40.py`, `lists40.py`, `check40.js`, on the model of plan 39's). Do not splice its block into the batch script: the coordinator does that.

## Your report

The record `explorations/coordinator/CLIMB-BATCH-40.md`, the generator, `plan-change.md`, `rows-to-file.md`, `model-diff.md` if any site needs one, and your probes' notes under `explorations/compile-ladder/plan-40/probes/`, committed on your branch and the branch pushed. Your final message: the runs and their rungs with the rows of each; the forks; the model diff's sites, if any; the count of rows taken and left out; the probes and what each found; anything that should stop a launch. Keep every wait under 240 seconds.
