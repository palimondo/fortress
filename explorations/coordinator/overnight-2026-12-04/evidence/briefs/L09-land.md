<!-- The brief of the Opus worker of the night of 2026-12-04 who words the Fable ruling's corrections into the landing's branch and the skills' branch, and lands each branch on main that the ruling lets land. -->

# The landing and the skills, landed

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first. Tier: Opus, effort high.

## The problem

Two local branches hold tonight's work on how every later landing keeps the record: `workflow-corrections-draft` (worktree `/home/user/fortress-workflow-drafts`), the corrected record-landing workflow; and `skills-2026-12-04` (worktree `/home/user/fortress-skills-1204`), the form of an entry in the coordinator skill and the worker skill, after its cold read and the skill writer's fixes. A Fable 5.1 judge ruled on both: `explorations/coordinator/overnight-2026-12-04/judge/L08-landing.md`. Its first line rules the landing's branch, its second the skills' branch: `LAND`, `LAND AFTER CORRECTIONS` or `HOLD`.

## What you do

1. For the landing's branch, word each correction that the ruling gives for it into the brief or script it names, on the branch, in the briefs' register; run the tools' tests, and parse and stub-run a changed script as `reports/L01-landing.md` did.
2. For the skills' branch, its corrections go through the skill writer, which owns the skills' text: write them as a task file, `/home/user/fortress-skills-1204/tmp/overnight-12-04/skills/task-L09.md`, in the form of `briefs/L06-skill-writer-fixes.md` beside this brief, each correction as a flag; start `cd /home/user/fortress-skills-1204 && explorations/coordinator/tools/skill-writer.sh resume <that file>` in the background with its log under your scratch folder, and poll it. These fixes land with no second cold read, as fixes of a cold read's flags do.
3. Land each branch that the ruling does not hold: in its worktree, `git rebase main`; on a conflict, `git rebase --abort` and land nothing of that branch. For the skills, run `python3 explorations/coordinator/tools/skills-lint.py` on each changed skill file, against the same files on `main`: a hit that `main` lacks stops that branch. Then, in `/home/user/fortress`, `git merge --ff-only <branch>`, and push `main` by `fortress-repo`'s committing part; the branch's commits count as yours in its "Pushing". Keep the worktrees and the branches.
4. Land nothing after 09:30 UTC (`date -u`): what is not landed by then waits for the morning, ready.

## Your report

`explorations/coordinator/overnight-2026-12-04/reports/L09-land.md`: each correction worded, with its file; each branch landed, with its commits on `main`, or held, with the reason. Commit and push it.

## Your final message

One line per branch: `LANDED <first>..<last>` or `NOT LANDED`, with the reason; then the corrections, one line each.
