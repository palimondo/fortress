<!-- The brief of the Opus worker of the night of 2026-12-04 who brings the landing workflow's briefs, on the local branch workflow-corrections-draft, in line with the form of an entry that the skill writer put into the coordinator skill, so that every later landing keeps it. -->

# The landing, in line with the entry's form

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. Tier: Opus, effort high.

## The problem

The record-landing workflow's writers, checker and judge read the rules of an entry from their one home, `.claude/skills/coordinator/references/record.md`, "What an entry is" and "The pass" (`explorations/coordinator/tools/record-landing/entries.md` says so). Tonight the skill writer brought those sections in line with the form that the re-sort's pilot settled, on the local branch `skills-2026-12-04` (worktree `/home/user/fortress-skills-1204`): `git -C /home/user/fortress-skills-1204 diff main -- .claude/skills/`. The landing's own corrections of tonight are on the local branch `workflow-corrections-draft` (worktree `/home/user/fortress-workflow-drafts`; `reports/L01-landing.md` and `reports/L04w-landing.md` beside this brief's folder). A brief of the landing that still states a rule the new sections replace, or checks an entry against the old form, makes every later landing write the old form.

## What you do, on the landing's branch

- Find each passage of the landing's briefs, and of the orientation's that judge an entry, that contradicts the new sections or restates them; point it to the section, or bring it in line with the fewest words.
- Make each stage that writes or judges an entry check the entry against the new sections by name: the writer writes to them, the checker checks them, the judge holds what fails them. Each stage keeps the curator's rule of 2026-12-03, 23:2x on removals.
- Change no rule of the entry in the landing's briefs: that is the skill's text. Correct what exists; add no stage.
- Run the tools' tests; parse and stub-run a script that you change, as `L01-landing.md` did.
- Commit on the branch; never push it. Commit your report on `main` and push.

## Your report

`explorations/coordinator/overnight-2026-12-04/reports/L07-landing.md`: each passage changed, old and new words, and why.

## Your final message

The branch head, and the briefs changed, one line each.
