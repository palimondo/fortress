<!-- The brief of the Fable review of climb batch 40's record before its launch, under the curator's standing go of 15:07:33 UTC on 2026-12-09 ("You are go for planning, review and launching R40 on your own after run 39 is fully finished"). -->

# The check of climb batch 40's record before its launch

You are a fresh reader on Fable. Your check is written for the curator in place of reading the record. Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md` (whole), `references/compiler.md`, `references/interpreter.md`, `references/library.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "Preparing a batch record" and "Before the launch".

## Where you work

The worktree `/home/user/fortress-plan40`, branch `plan-40-2026-12-10`. Commit there by named paths only and push only that branch. Do not touch `/home/user/fortress` and do not commit on `main`: a record-landing workflow writes `main` now. Run 4 of climb batch 39 is amended on branch `prep-39d-2026-12-10` (`/home/user/fortress-prep39d`, read only for you) and lands before climb batch 40 launches. If a walk or compiled run would settle a point, run it with a private caches folder on the landed build `/home/user/fortress-base39d` (run 3's landing, `5591d372a1`; compile nothing there), or in a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from it.

## The record

`explorations/coordinator/CLIMB-BATCH-40.md`, written by an Opus planner from its brief `explorations/compile-ladder/plan-40/planner-brief.md` and one message after its launch: run 4 takes R-1349, R-996's byte order and R-1389 (E), R-1350, R-1390 and R-1396 (C), R-12, R-1384, R-1400 and R-1395's walk half (H), and A's specification lines, so the planner left these out; R-1399 is filed and goes to climb batch 40's walk line. Its generator is `explorations/compile-ladder/plan-40/manifest/`; beside it are `plan-change.md`, `rows-to-file.md` (drafts D-1 and D-2), `model-diff.md` and the planner's probe, `plan-40/probes/recheck/notes.md`. The last check, `explorations/coordinator/climb-batch-39-review.md`, is the form to follow.

## What to check

1. Open each row of each rung at the place of its fix, and judge the brief that the rung gets against the decisions on record (`POSITIONS.md`), the specification and the library's own way. Reason from the team's design and plain sense before you call anything open.
2. Read each failing test that a rung names, or the `XXX` test it promotes.
3. Cross the runs' file lists: no two rungs of one run edit one file; a rung that rests on another's result is in a later run.
4. The rungs' sizes: can one worker hold each?
5. The forks. M1 is consequential and built at its default (a): the vocabularies gain a declaration at the unsized type for each operation that the models apply, so that no model line changes, where F-58 gave these places to decision D. Check it against P-85, P-87 and P-9, and say whether (a) builds any part of decision D. Check the implementation forks (X1 to X3, F1, R1, Y1, M2, D1, C1, N1, W1) and the settled question on `File` and `FileSupport` against their evidence.
6. The model diff. P-87: the model is microGPT's three programs, the vocabulary the array operations they are written in (`FlatArrays.fss`, `FlatArrays2.fss`, `explorations/run-c5/fable/lib/`), and a change of a model line is shown to the curator as a diff before it is built. The planner reads the loaders `FlatData.fss` and `FlatData2.fss` as the programs' own files, so their `parseRow` lines are in the diff. Judge that reading by the record and the files' history, and whether each site of the diff needs a model line at all.
7. The six rows that run 4 reads and does not fix (R-1389, R-1390, R-1396, R-1384, R-1400 and R-1395's walk half): run 4's amendment (`492185438b`, `CLIMB-BATCH-39.md:827` on that branch) gives climb batch 40 as their home. Put each in the rung that the record's section 8 names, in its P-180 list, and say so.
8. The section for the curator: does it say plainly, for each rung, what fails today and what will run after?
9. The planner's notes for the coordinator, the rows found stale or wrong, and `rows-to-file.md`: check each.

Correct the record in place where it is wrong, and say what you changed. Take out a row only with its reason. Put each question that needs the curator as a question of the record, with its default.

## Your report

`explorations/coordinator/climb-batch-40-review.md` and your corrections of `CLIMB-BATCH-40.md` and its generator, committed on the branch by named paths only (`git add -- <new path>`, then `git commit -- <paths>`), and the branch pushed. Add no INDEX line: the coordinator adds it at the merge. Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines. Keep every wait under 240 seconds.
