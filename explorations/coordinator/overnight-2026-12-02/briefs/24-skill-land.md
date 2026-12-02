<!-- The brief of the Sonnet worker that lands the skill writer's branch of the night on main once the row splits have landed: rebase, lint, fast-forward, push. -->

# The skill changes, landed

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You run git and the lint, and judge nothing.

## The problem

The skill writer's changes of tonight, after their cold read and the writer's fixes, are commits on the local branch `skills-2026-12-02`, in the worktree `/home/user/fortress-skills`. The branch began at the commit where tonight's rewrite of row citations landed. Since then the row splits have landed on `main`; they repoint some citations in the skills too. The branch now goes onto `main`.

## What you do

1. Check that `/home/user/fortress/tmp/overnight/MAIN-FROZEN` does not exist, and that `git -C /home/user/fortress status --porcelain -uno -- .claude/skills` prints nothing.
2. In the worktree, `git rebase main`. If a conflict stops it, run `git rebase --abort`, land nothing, and name the conflicting files and lines.
3. Run `python3 explorations/coordinator/tools/skills-lint.py` in the worktree on each skill file that the branch changes (`git diff --name-only main..skills-2026-12-02 -- .claude/skills`), and on the same files at `main`. A hit that `main` lacks: land nothing, and name it.
4. In `/home/user/fortress`, `git merge --ff-only skills-2026-12-02`; if it refuses because another worker's commit moved `main`, go back to step 2. Push `main` by `fortress-repo`'s committing part. The branch's commits are not yours, but this brief lands them: in `fortress-repo`'s committing part, "Pushing", count them as your own when step 1 lists them.
5. List each line that the branch adds (the `+` lines of `git diff <first commit>~1 <last commit> -- .claude/skills`, the branch's commits as landed) and that cites a row split tonight by its old number: the old rows are in `explorations/coordinator/row-splits-2026-12-02/evidence/applied-*.md`. The splits repointed `main`, not the branch, so such a citation may name the wrong half. Change nothing; give the lines in your final message.
6. Keep the worktree and the branch: the writer's reports are under the worktree's `tmp/skill-writer/`, and the page of the skills' changes is written from them.

## Your final message

First line `LANDED <first commit>..<last commit>, pushed` or `NOT LANDED`, then the reason or the commits, one line each; then the lines of step 5, each with its file and line.
