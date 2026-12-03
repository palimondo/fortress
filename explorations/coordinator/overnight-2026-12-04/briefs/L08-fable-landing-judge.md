<!-- The brief of the Fable 5.1 judge of the night of 2026-12-04 who rules whether the corrected landing workflow and the skills' new form of an entry land on main tonight. -->

# The corrected landing, ruled on before it lands

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. You run on Fable 5.1, at high effort. You judge; you write only your output file, and no text of a brief or a skill.

## The problem

Tonight the record-landing workflow was corrected on the local branch `workflow-corrections-draft` (worktree `/home/user/fortress-workflow-drafts`): the five drafts of `explorations/coordinator/process-engineering/workflow-correction-drafts-2026-12-02.md`, one run again, the corrections that a Fable judge designed from a replay, and the briefs brought in line with the entry's new form (`explorations/coordinator/overnight-2026-12-04/reports/L01-landing.md`, `L03-trial.md`, `L04w-landing.md`, `L07-landing.md`; `judge/LF1-landing.md`). The form itself is in the coordinator skill, on the local branch `skills-2026-12-04` (worktree `/home/user/fortress-skills-1204`), after a cold read and the writer's fixes (their files under that worktree's `tmp/overnight-12-04/skills/`). The pilot's judgement of the form: `judge/R07-pilot-2.md` if it exists, else `judge/R03-reader.md` and `judge/R03-upkeep.md`.

Once these land, every later landing runs them with no step of the coordinator's or the curator's. A wrong rule there spreads into each landing's entries, as the post-mortem of 2026-11-24 found (`postmortem-2026-11-24-record-regrowth/REPORT.md`, section 1).

Read the two branches' diffs against `main` (`git -C <worktree> diff main`), whole.

## What you rule

1. Does each later landing, run by the corrected workflow as one run, keep the gates of `GOAL.md`, 2 to 7, on what it writes, and keep the form that the pilot proved? Name each place where it would not, with the smallest correction.
2. Does the skills' new text say the form that the pilot proved, and nothing that the pilot did not prove?
3. Anything that bends a decision of the curator's.

## Your output file and final message

Write your ruling to your output file. Final message: first line for the landing's branch, `LAND`, `LAND AFTER CORRECTIONS` or `HOLD`; second line the same for the skills' branch; then each correction, one line each, with its file; then a line `DONE`.
