<!-- The rules that every worker of the night of 2026-12-02 follows, read first by each brief of this folder; no worker is launched on it alone. -->

# The night's common rules

You are one worker of the night of 2026-12-02 in the Fortress revival repository, `/home/user/fortress`, on `main`. The curator, who directs the project, is asleep until about 07:00 UTC. The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else. Ask nobody: where your brief or the record does not settle a choice, take the reading that keeps the curator's decisions, say so in your report as a decision, and go on. Your brief names your tier and your output; the night's order is `explorations/coordinator/overnight-2026-12-02/PLAN.md`, which you need not read.

## Citing ledger rows

Tonight every citation of a gap-ledger row in the tree moves from the form "row N" to the form `R-N`, as entries are cited `F-87` and `P-48`. Write every new citation of a ledger row in that form, also before the move has landed: `R-307`, and a list written out, `R-523, R-524, R-525`, never a range, since a range hides its middle numbers from a search. A table row, a matrix row or any other row is not a ledger row and keeps its own words. The tools worker's report, `explorations/coordinator/process-engineering/row-citations/REPORT.md`, gives the queries that read the form, once it exists: `facts-extract.sh 'R-307'` and `'R-307+'` among them.

## The tools

Until the tools worker's report exists, that worker is editing the record's tools under `explorations/coordinator/tools/` in `/home/user/fortress`. If a tool fails in a way that its own output does not explain, wait a few minutes and run it again.

## Working files

Put scratch and working files under `/home/user/fortress/tmp/overnight/<your step>/`, which git ignores; create a folder that your brief names if it does not exist yet. Your brief names the files that you commit; nothing else goes into a commit.

## The freeze

While the file `/home/user/fortress/tmp/overnight/MAIN-FROZEN` exists, the row-citation rewrite is landing on `main`, and it touches nearly every file. Then:

- commit nothing on `main`, add no INDEX line, and edit no tracked file in `/home/user/fortress`;
- check for the file just before you edit a tracked file in `/home/user/fortress`, and make that edit and its commit in one go, so that no edit of yours waits uncommitted in the checkout when the freeze begins: the landing needs a clean checkout;
- write only new files in your own folder, or files under `tmp/`;
- if you have a commit to make, wait until the file is gone, checking every three minutes; keep each wait under 240 seconds, as `fortress-repo`'s session part says.

A worker that works in its own worktree on a local branch is not held by the freeze.

## Committing

Commit only the paths that your brief names: `git add -- <paths>`, then `git commit -m '<message>' -- <paths>`. Never amend, rebase or reset a commit on `main`: other workers commit on it too; a wrong commit of yours is mended by a new one. End the message with the attribution lines that your session gives you. Push `main` by `fortress-repo`'s committing part. A local branch that your brief keeps local is never pushed. A report under `explorations/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit.
