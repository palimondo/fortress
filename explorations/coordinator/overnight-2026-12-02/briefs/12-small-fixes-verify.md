<!-- The brief of the Opus worker that verifies the small fixes' commits before the rewrite and pushes them when they hold. -->

# The small fixes, verified

Read `explorations/coordinator/overnight-2026-12-02/briefs/00-common.md` first. Tier: Opus, effort medium. You check, and you land the commits only when every check holds; you fix nothing.

## The problem

A worker made five small fixes of the record as commits on the local branch `small-fixes-2026-12-02`, in the worktree `/home/user/fortress-small-fixes`, with the brief `explorations/coordinator/overnight-2026-12-02/briefs/11-small-fixes.md`; its final message follows your launch message. Run the checks in the worktree, with its own copy of the tools. Tonight's rewrite of row citations starts from them, so they must be right before it starts.

## The checks

- `git log --stat main..small-fixes-2026-12-02`: only the fixes' commits, each with only its own paths.
- F-175 and F-239: each new text is true against its sources (`facts-extract.sh 'F-N'`, `'history:F-N'`, the ledger rows they cite, the commit `ec01be9f5` for F-175), loses no claim of the old text that still holds, and holds no words that it waits for the curator's review.
- R-82: the new line agrees with its notes and with F-418, and the earlier line is in `explorations/fortress-gap-ledger-history.md`.
- The review-queue item for R-746 and its pointers: `explorations/coordinator/tools/record-landing/queue-check.py` passes, and the item names F-239 and R-746.
- The times: `git diff main...small-fixes-2026-12-02 --word-diff=porcelain -- explorations/coordinator/HELD.md explorations/coordinator/record-consolidation-plan.md` changes only time tokens, and each new time agrees with `/home/user/fortress/tmp/overnight/times/times.md`.
- The tools: `cd explorations/coordinator/tools && python3 -m unittest test_record test_ledger` passes.
- Each file changed under `ProjectFortress/` or `Library/` (the stale row labels in tests that the launch message of S11 added) changes only comments, and the commit's message says that it edits the original tree.
- `python3 explorations/coordinator/tools/record.py check --base main`, `python3 explorations/coordinator/tools/ledger.py check`, and `explorations/coordinator/check-index.sh | head -20`: nothing that `main` lacks.

If every check holds, land the branch: if `main` has moved since the branch began, rebase the branch onto it in the worktree; then, in `/home/user/fortress`, `git merge --ff-only small-fixes-2026-12-02`; if it refuses because another worker's commit moved `main`, rebase again and retry. Push `main` by `fortress-repo`'s committing part. The branch's commits are not yours, but this brief lands them: in `fortress-repo`'s committing part, "Pushing", count them as your own when step 1 lists them. Then remove the worktree (`git worktree remove`) and keep the branch. If a check fails, land nothing.

## Your final message

First line `PASS <main's head, pushed>` or `FAIL`. Then one line per check, and for a failure, what is wrong and the fix that it needs.
