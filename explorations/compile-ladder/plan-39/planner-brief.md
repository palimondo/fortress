<!-- The brief of the Opus planner of climb batch 39: the walls under the one library on microGPT's path, rank 1 first, then ranks 2 and 3, then a size made at run time; the curator's go of 19:33 UTC on 2026-12-08. -->

# Planning climb batch 39

Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md`, `references/compiler.md`, `references/library.md`, `references/tests-writing.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "The manifest and the scatter", "Preparing a batch record" and "Before the launch". The last batch's record, `explorations/coordinator/CLIMB-BATCH-38.md`, its brief `explorations/compile-ladder/plan-38/planner-brief.md` and its generator, `explorations/compile-ladder/plan-38/manifest/`, are the form to follow. You write PLAN's change, the batch record and its generator, and commit and push them. You make no fix.

## What the batch is for

Phase 4, the switch-over, is the live thread. Its step 2 is this batch: the walls under the one library on microGPT's path, toward the step's first milestone, a matrix and the library's `DOT` compiled on the one library in a landed tree, under the gate (`explorations/coordinator/PLAN.md`, "Where we stand" and "Phase 4. The switch-over", step 2).

The base is `690f0eaa69`, climb batch 38c's landing. No commit since then touches the original tree. Its build is at `/home/user/fortress-base39`: read it, run programs on it with a private caches folder, but compile nothing there and edit nothing there. The ladder was run again on that build: `explorations/compile-ladder/plan-39/probes/ladder.md`, section 3, gives the walls in the order that they now stand, each with its programs and its model lines.

## The target

The curator's go, at 19:33 UTC on 2026-12-08, was for these seven rows, the coordinator's proposal of 13:10 UTC that day. His point of 13:05 UTC sets their order: take the ranks in increasing complexity, sizes on the small case first.

1. Rank 1: R-1169 (a nullary big operator as another call's argument), R-643 (a `Vector`'s `+` and `-`) and R-1170 (an array's generic `map` or `ivmap` through `Array[\E,I\]`).
2. Ranks 2 and 3: R-1054 in the library's own `Array2` and `Array3` (every matrix and rank-3 array fails the JVM's verification as its class loads), then R-1234 (`m[i,j] :=` on `Matrix`) and R-1171 (`w[i,j]` on an object below `Matrix`), which stand behind it.
3. R-1173: a size that `reflect` makes at run time dies at load, as in the one library's `array[\E\](n)`. Every form of microGPT needs it for the corpus's row count, which comes from a file.

Read each row whole first (`facts-extract.sh 'R-N+'`).

## What to plan

0. **PLAN first.** PLAN puts R-1173 in step 3, phase 5. His go moves it into this batch. Before you plan, rewrite PLAN's phase 4, step 2, to name this target and its order, with his go, and take R-1173 out of step 3 and out of phase 5's own paragraph where it names it as that phase's. Move each line that you change or remove word for word to `explorations/coordinator/PLAN-history.md`, under a heading "Moved at his go for climb batch 39's target, 2026-12-08". Commit and push that change on its own.
1. **The rows.** Take the seven. By P-180, a rung also fixes each open row that cites a file that it edits and needs no decision; list each one that it leaves, with why. Add the milestone's own tests where the rungs make them possible: a matrix program and the library's `DOT` over vectors as gated run tests on the one library, each judged by its own asserts. No timing: at the curator's word of 19:4x UTC, the timing against Java leaves this batch and PLAN's phase 4, and belongs to phase 6 (sent to the planner as a message after its launch). Read also the rows that the two probes of today filed: R-1332, R-1333 and R-1334 (`plan-39/probes/owed-rows/REPORT.md`), and R-1335 to R-1338 (`plan-39/probes/static-hyperparameters/REPORT.md`; F-450, F-451). Take each that sits in a file that a rung edits.
2. **Leave out,** each with one line that says why: a row whose fix needs a choice among ways that the record does not settle and the design's intent does not settle either; a row that the switch-over itself closes (P-38); a fix in a tool under `explorations/` (list these for the coordinator). The other walls of PLAN's step 2 (R-1172, R-1278, R-1279, R-1280, R-1161, R-995) are not this target: take one only where a rung edits its file and the fix is small.
3. **Rungs and runs.** Group the rows into rungs by the files that the fixes edit, so that no two rungs of one run edit the same file, and one worker can hold a rung's area. A run holds four rungs. Where a fix rests on another's result, as R-1234 and R-1171 rest on R-1054, put the second in a later run on the tree that the first lands, as climb batch 38, 38b and 38c were. Say what each run rests on.
4. **For each row in a rung,** the brief names what `plan-38/planner-brief.md`, "What to plan", item 4, names: the failing test first, or the `XXX` test promoted; the fix, with today's file and function; the tests whose asserts change; the close through `ledger.py close`; each sentence of Appendix I's Effects that the fix makes false; each FACTS entry and each passage of the worker skill that names the row or teaches a way around it, listed for the landing. Each rung runs its own row's ladder programs from `ladder.md` before and after, and reports which move.
5. **Probes.** Where a row's cause is not known well enough to brief its fix, probe it before you write the rung: in a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from the base build, never in the base build or the main tree. Write each probe's result under `explorations/compile-ladder/plan-39/probes/`.
6. **Forks.** The curator gave the go for this target. Where a rung meets a fork, first reason from the team's design and the library's own way; most forks settle there. Give only what stays open as a fork of the record, in the form of climb batch 36's section 3, with its ways, your default and what each way changes for microGPT.
7. **The briefings and the generator** as the manual's "Preparing a batch record" asks: each rung's keys checked with `facts-extract.sh --check`; `gen39.py`, `lists39.py` and `check39.js` in `explorations/compile-ladder/plan-39/manifest/`, on the model of plan 38's; the record's section on how it is run. Do not splice the block into the batch script: the coordinator does that.
8. **The record's section for the curator,** in the form of climb batch 38's, pitched as `explorations/coordinator/curator-profile/PROFILE.md` says: for each run, each rung with one small Fortress program that shows its wall today and after, and its other rows in a few words each; then the forks, if any; then what was left out and why; then how far the batch moves the ladder's count and the milestone.
9. **Two lists at the record's end, for the coordinator:** the rows found stale or whose text is wrong, with the evidence; the walls that the next batch would take, in the ladder's order.

A separate worker drafts a shorter canonical microGPT, "C5", in `explorations/run-c5/`; its report will be `explorations/run-c5/REPORT.md`. It runs walk and the checker, not the compiled path. The plan does not wait for it.

## Your report

PLAN's change, `explorations/coordinator/CLIMB-BATCH-39.md` and the generator, committed and pushed with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable`, as a Bash call of its own (fetch and merge `origin/main` with no edit if the push is refused). Your final message: the runs and their rungs with the rows of each; the forks; the count of rows taken and left out; the probes and what each found; anything that should stop a launch. Keep every wait under 240 seconds.
