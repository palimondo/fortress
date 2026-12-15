<!-- Batch 41's housekeeping step (`reviews/batch-41-review.md`, "The steps due before the next launch"; `process-engineering/pre-launch-inventory-2026-12-15.md`, item 14 and section 5): the leftover worktrees removed before the next batch seeds its trees. Done 2026-12-15 by a delegated worker. -->

# Housekeeping, 2026-12-15: the leftover worktrees

## Result

- **Freed: about 21.7 GiB** (sum of `du -sk` of what was deleted). `df -h /home/user`: before `252G 56G 14G 82%`, after `252G 34G 35G 50%`. On this platform df's Avail reflects a fixed allowance, so its numbers are not the disk's own; Used fell by 22 GB, matching the du sum.
- **Kept:** `/home/user/fortress` (main), `/home/user/fortress-base41` (base build at `b8fccfd90d`, the seed for worktrees), `/home/user/fortress-transcripts-blinded` (the transcript backup). `git worktree list` now shows only these three.
- **No worktree had to be kept for its content** (below: every uncommitted source edit is reproduced exactly by a patch committed in main).
- `/MethodClosure.java.orig` **still exists** (`-rw-r--r-- root root 8744 Dec 11 01:08`); only the curator can remove it.

## How each tree was checked

In each tree: `git status --porcelain` and `git log HEAD --not --remotes` (after `git fetch`); `git log --branches --not --remotes` printed nothing for the repository. No tree held an unpushed commit. For each uncommitted file: its blob was looked up among all objects reachable from the remotes (`git rev-list --objects --remotes`); a file whose content is not there was rebuilt by applying the probe's committed patch(es) to the tree's `HEAD` version in a scratch directory (`git apply --include`) and compared with `cmp`. Every one matched exactly.

## Deleted (`git worktree remove --force --force`, then `git worktree prune`)

| tree | GiB | state | why deletable |
|---|---|---|---|
| fortress-offcost | 4.07 | clean | nothing uncommitted, nothing unpushed |
| fortress-checker-numerals-meeting | 1.94 | untracked `ProjectFortress/demos/tennis051707` | the tennisRanking demo's printed output (scratch) |
| fortress-frames | 1.79 | `ManglingClassWriter.java`, `InstantiatingClassloader.java` modified; untracked `frames-probe/` | its three patches are in main's `explorations/perf-probes/frames-probe/` (differ only in the diff headers' timestamps); BOOT.md marks it deletable |
| fortress-ub2-f0 | 1.76 | test edits, `XXXGenericFunctionalMethodReceiverArgOwnName.*`, `GrammarApiTemplates*`, `GrammarParenGap*` (pushed blobs); `TypeWellFormedChecker.scala`, `STypesUtil.scala` | the two = HEAD + `plan-41/probes/r1436/r1436-fix.patch` + `plan-41/probes/apl-compiled/r1063.patch`, exactly |
| fortress-ub3 | 1.52 | as ub2-f0, plus `CodeGen.java`, `BaseTask.java`, `FortressLibrary.fss` | `CodeGen.java` = HEAD + `r1435/fix.patch` + `naive-costs/a-opened-size-table.patch` + `naive-costs/b-arm-in-line.patch`; `BaseTask.java` = + b; `FortressLibrary.fss` = + `perf-probes/microgpt-compiled/matrix-leaf.patch` (`-p0`); all exact. The sized-bounds probe that used it is reported (`perf-probes/sized-bounds/REPORT.md`) |
| fortress-papl | 1.24 | `ExprFactory.java`, `Transform.java`, `STypesUtil.scala`, tests (pushed blobs); `TypeWellFormedChecker.scala` | = HEAD + `r1063.patch`, exactly |
| fortress-pnaive | 0.98 | 825 tracked files deleted from disk (`Documentation/Specification`, `explorations/coordinator`, `explorations/run-b2`) | deletions only; the content is in git |
| fortress-pnaive-abc | 0.95 | `CodeGen.java`, `BaseTask.java`, `Evaluator.java`, `FortressTaskRunner.java` (pushed blob) | = HEAD + naive-costs a, b, c patches, exactly |
| fortress-p1435 | 0.84 | renames and edits of tests, `CodeGen.java`, new tests | every file's content is a pushed blob |
| fortress-ub3-f0 | 0.76 | as ub2-f0 | as ub2-f0 |
| fortress-mgsh | 0.71 | clean | |
| fortress-pnaive-a | 0.64 | `CodeGen.java` | = HEAD + `a-opened-size-table.patch`, exactly |
| fortress-pnaive-b | 0.59 | `CodeGen.java`, `BaseTask.java`, `FortressTaskRunner.java` (pushed blob) | = HEAD + `b-arm-in-line.patch`, exactly |
| fortress-ladder42 | 0.52 | clean (detached at `b8fccfd90d`) | |
| fortress-p1436 | 0.48 | `STypesUtil.scala`, tests | every file's content is a pushed blob |
| fortress-probex | 0.47 | clean (logs ignored under tmp/) | BOOT.md marks it deletable |
| fortress-ub2 | 0.43 | as ub3 | as ub3, exactly |
| fortress-blind51 | 0.32 | `perf-probes/sized-bounds/REPORT.md` modified; untracked `reviews/sized-bounds-blind-2026-12-12.md` | the review is a pushed blob; the REPORT edit is the blinding for the blind review: it only removes the conclusion's item 5 and the "Questions for the curator" and shortens two lines, so it holds nothing main's REPORT lacks |
| fortress-fork8 | 0.32 | clean | |
| fortress-p190 | 0.32 | clean | |
| fortress-p190rec | 0.32 | clean | |
| fortress-skills-1207 | 0.30 | clean | |
| fortress/tmp/jdk28 | 0.45 | the EA JDK | re-fetchable by the URL and sha256 in `reviews/valhalla-state-2026-12-14.md` |

The trees' branches were left as they are; all are on the remote.
