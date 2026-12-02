<!-- The brief of the Sonnet worker that verifies the reviewed row-citation rewrite on its branch, independently of the worker that applied the reverts, and lands it on main. -->

# The rewrite, verified and landed

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Sonnet. You check; if every check holds, you land the branch on `main` and lift the freeze. You fix nothing.

## The problem

The rewrite of every gap-ledger row citation to the form `R-N`, reviewed and with its reverts applied, is on the local branch `row-citations-2`, in the worktree `/home/user/fortress-row-citations-2`. Its record is `explorations/coordinator/process-engineering/row-citations/review/REVIEW.md` on that branch. `main` is frozen at the branch's base. The curator wants no review of his; you are the check before it lands.

## The checks

1. Run again, on the branch, the checks a to j of `explorations/coordinator/overnight-2026-12-02/briefs/16-rewrite-reverts.md`, "The checks", and compare each check's verdict with that in `REVIEW.md`: pass or fail, and its counts (failures, findings, reports, tests run). A different verdict or count is a failure; a difference of times, paths or order is not.
2. A second reading: take 100 kept and 100 reverted places at random from the verdict files under `evidence/` (a fixed seed; name it), and judge each again by `explorations/coordinator/overnight-2026-12-02/briefs/15-rewrite-review.md`. More than two disagreements among the kept, or among the reverted, is a failure.
3. `git -C /home/user/fortress status --porcelain -uno` prints nothing, and `main` is at the branch's base.

## Landing

If every check holds: in `/home/user/fortress`, `git merge --ff-only row-citations-2`; push `main` by `fortress-repo`'s committing part (the branch's commits are not yours, but this brief lands them: count them as your own when its step 1 lists them); then delete `/home/user/fortress/tmp/overnight/MAIN-FROZEN`. Keep the branch and the worktree. If a check fails, land nothing and keep the freeze.

## Your final message

First line `PASS <main's head, pushed>` or `FAIL`. Then one line per check with its result; for the second reading, the disagreements, each with its id.
