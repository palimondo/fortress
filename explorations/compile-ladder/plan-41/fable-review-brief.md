<!-- The brief of the Fable review of climb batch 41's record before its launch. The curator's go of 2026-12-12: "go for batch 41 after the Fable review"; the Fable review of each batch record has a go in advance. -->

# The check of climb batch 41's record before its launch

You are a fresh reader on Fable. Your check is written for the curator in place of reading the record. Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md` (whole), `references/compiler.md`, `references/interpreter.md`, `references/library.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "Preparing a batch record" and "Before the launch".

## Where you work

The worktree `/home/user/fortress-review41`, branch `review-41-2026-12-12`, made from `main` after the launch's preparation: the planner's branch merged, the draft rows filed with their numbers, PLAN's change applied and the gate's new compiled step applied to the workflow. Commit there by named paths only and push only that branch. Do not touch `/home/user/fortress` and do not commit on `main`. If a walk or compiled run would settle a point, run it with a private caches folder on the base build `/home/user/fortress-base41` (compile nothing there), or in a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from it.

## The record

`explorations/coordinator/CLIMB-BATCH-41.md`, written by an Opus planner from its brief `explorations/compile-ladder/plan-41/planner-brief.md`. Its generator is `explorations/compile-ladder/plan-41/manifest/`; beside it are `plan-change.md`, `rows-to-file.md` (drafts D-1 to D-4, now filed), `gate-step.md` (the gate's new step that compiles and runs microGPT's three quick checks), and the probes under `plan-41/probes/`: `r1435`, `r1436`, `apl-compiled`, `prelude-harvest` and the planner's `composition`. The speed and cost probes it draws on are `perf-probes/microgpt-compiled/`, `perf-probes/naive-costs/` and `perf-probes/unboxed-store/`. The last check, `explorations/coordinator/climb-batch-40-review.md`, is the form to follow.

The batch's target is the curator's, his words of 07:59 UTC on 2026-12-11: "pack the next batch to the rim with smart decisions, eliminating naive work, eliminating all the gaps, rows that were detected that are blocking us, so that we get everything compiled. I mean, all the 3 programs compiled and running relatively fast-ish". He chose one run with everything. His decisions that the batch builds: P-186 (one run-time grain knob), P-187 (`drandom` and the pedigree into the one library), P-188 (`INVERSE` renamed `CONVERSE` everywhere), P-73 (the saturating operators, which the record leaves to a later step), P-175, P-180, P-87 and P-37.

## What to check

1. Open each row of each rung at the place of its fix, and judge the brief that the rung gets against the decisions on record (`POSITIONS.md`), the specification and the library's own way. Reason from the team's design and plain sense before you call anything open.
2. Read each failing test that a rung names, or the `XXX` test it promotes.
3. The one run: no two rungs edit one declaration, and no rung rests on another's result, since all six run at once and are gathered K, C, A, T, P, G. Check above all P against T: P-187's pedigree and fork R1 speak of T's arm run in line; say whether P can be built and tested on the base alone, and what the gather must do where the two meet. Check the three shared files the record names (X1).
4. The rungs' sizes: can one worker hold each?
5. The forks. G1, P0 and R1 are consequential and go to the review queue at their defaults: check each against its evidence and the decisions (G1 against P-186 and P-175; P0 against P-188, whose words say that `ComparisonTest1` then runs as written; R1 against P-187 and F-350). Check the forks the batch takes (X1 to X3, K1, C1, A1, T1, P1, P2, G2, G3) against their evidence.
6. The target: after the batch, do all three programs compile against the one library and pass their quick checks, by the record's own evidence (the composition probe)? Is a wall, a naive cost or a row on the way left out that blocks the target, or taken in that does not serve it? The record's "Left out, each with its home" says why each is left.
7. The model: no rung may change a model line without a diff shown to the curator first (P-87). Rung K edits one line of each full check program (`MicroGptFlatCheck.fss`, `MicroGptAplCheck.fss`): judge whether those are model lines.
8. The gate's new step as applied (`gate-step.md` and its commit on `main`): does it compile and run the three quick checks as the record says, and can it turn the gate red only where it should? The prep worker says the workflow's manual now states that the session's permission rules let the commit stage run `mg-run.sh` and `mg-compiled.sh`, while `.claude/settings.json` holds no rule for either: correct the sentence to what is true, and say whether anything in the step would be refused.
9. The section for the curator: does it say plainly, for each rung, what fails today and what will run after? Is the cost estimate (8.6M tokens written, 9.9M with the reserve) grounded?
10. The planner's notes for the coordinator (section 8), the rows found stale or wrong, and the filed rows of `rows-to-file.md`: check each.

Correct the record in place where it is wrong, and say what you changed. Take out a row only with its reason. Put each question that needs the curator as a question of the record, with its default. Rerun the generator's checks after your edits, as the record's "Before the launch", step 5, gives them, without `--write`.

## Your report

`explorations/coordinator/climb-batch-41-review.md` and your corrections of `CLIMB-BATCH-41.md` and its generator, committed on the branch by named paths only (`git add -- <new path>`, then `git commit -- <paths>`), and the branch pushed. Write the report file with Bash, in a heredoc with a quoted delimiter. Add no INDEX line: the coordinator adds it at the merge. Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines. Keep every wait under 240 seconds.
