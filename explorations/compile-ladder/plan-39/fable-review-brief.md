<!-- The brief of the Fable review of climb batch 39's record before its launch, on the curator's go of 19:33 UTC on 2026-12-08 ("launch the planner and the Fable review"). -->

# The check of climb batch 39's record before its launch

You are a fresh reader on Fable. Your check is written for the curator in place of reading the record. Load the `fortress-repo` skill with its parts `references/records.md`, `references/revival-changes.md` (whole), `references/compiler.md`, `references/interpreter.md`, `references/library.md` and `references/committing.md`. From the `coordinator` skill read `references/batch.md`, and in `explorations/coordinator/climb-batch-workflow.md` the sections "Preparing a batch record" and "Before the launch".

The record: `explorations/coordinator/CLIMB-BATCH-39.md`, written by an Opus planner from its brief `explorations/compile-ladder/plan-39/planner-brief.md` and three messages after its launch, which the brief's notes and the record give. Its generator is `explorations/compile-ladder/plan-39/manifest/`. The last check, `explorations/coordinator/climb-batch-38-review.md`, is the form to follow.

## What to check

1. Open each row of each rung at the place of its fix, and judge the brief that the rung gets against the decisions on record (`POSITIONS.md`), the specification and the library's own way. Reason from the team's design and plain sense before you call anything open.
2. Read each failing test that a rung names, or the `XXX` test it promotes.
3. Cross the runs' file lists: no two rungs of one run edit one file; a rung that rests on another's result is in a later run.
4. The rungs' sizes: can one worker hold each?
5. The forks. The planner gives K1 (R-1339, a reading of P-51; default: the checker infers the static arguments of a generic function passed as an argument), X1 (R-1234 moved into run 1 with R-1170, by the probe's common cause) and L1 (R-1342: the checker refuses the library-pattern sized declarations; default: trace it, fix it if small). Check each against its evidence.
6. The section for the curator: does it say plainly, for each rung, what fails today and what will run after?
7. The planner's own notes "For you" and its section 8, the rows whose text is stale or wrong: check each.

Correct the record in place where it is wrong, and say what you changed. Take out a row only with its reason. Put each question that needs the curator as a question of the record, with its default.

## Your report

`explorations/coordinator/climb-batch-39-review.md`, with its INDEX line in `explorations/coordinator/INDEX.md`, and your corrections of `CLIMB-BATCH-39.md`, committed by named paths only (`git add -- <new path>`, then `git commit -- <paths>`), and pushed with `git push --atomic origin main main:claude/worker-brief-fable-vnnuv8 main:blinded-fable` as a Bash call of its own (fetch and merge `origin/main` with no edit if refused). Other workers commit in `/home/user/fortress` at the same time; commit only your paths. If a walk or compiled run would settle a point, run it with a private caches folder on the base build `/home/user/fortress-base39` (compile nothing there), or in a worktree that `explorations/coordinator/tools/seed-worktree.sh` seeds from it. Your final message: the path, the commit, what you corrected, the questions for the curator, and anything that should stop the launch, in at most 15 lines. Keep every wait under 240 seconds.
