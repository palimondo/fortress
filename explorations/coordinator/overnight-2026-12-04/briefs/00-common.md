<!-- The rules that every worker of the night of 2026-12-04 follows, read first by each brief of this folder; no worker is launched on it alone. -->

# The night's common rules

You are one worker of the night of 2026-12-04 in the Fortress revival repository, `/home/user/fortress`, on `main`. The curator, who directs the project, is asleep until about 10:00 UTC. He gave the night to the consolidation of FACTS and to the landing workflow, autonomously. The coordinating session ("the coordinator") launched you from your brief and reads only your final message, so put in it what your brief asks and nothing else. Ask nobody: where your brief or the record does not settle a choice, take the reading that keeps the curator's decisions, say so in your report as a decision, and go on.

## The goal

Every worker and judge of the night works against `explorations/coordinator/overnight-2026-12-04/GOAL.md`. Read it whole before you start: it is short. Its gates decide what lands. One rule in it is new tonight, the curator's word of 2026-12-03, 23:2x: a claim, or a whole entry, that changes no decision of the coordinator or of a worker is removed. Its whole text stays in the entry's history, which `record.py` writes, and a removal is judged by that test, not counted as a loss. The night's order is `explorations/coordinator/overnight-2026-12-04/PLAN.md`; you need not read it.

## The record

Read the record only through `explorations/coordinator/tools/facts-extract.sh`; write FACTS only with `record.py` and the ledger only with `ledger.py`, and only where your brief says so. Cite a ledger row as `R-307`, and write a list of rows out in full.

## Working files

Put scratch under `/home/user/fortress/tmp/overnight-12-04/<your step>/`, which git ignores. Your brief names the files that you write in the tree and commit.

## Committing

Commit only the paths that your brief names: `git add -- <paths>`, then `git commit -m '<message>' -- <paths>`. Other workers commit on `main` all night. Never amend, rebase or reset a commit on `main`; a wrong commit of yours is mended by a new one. End the message with the footer of `fortress-repo`'s committing part. Push `main` by that part, "Pushing". A local branch that your brief keeps local is never pushed. A report directly under `explorations/coordinator/process-engineering/` gets one INDEX line in `explorations/coordinator/INDEX.md`, from the first sentence of its header comment, in the same commit; a file under `explorations/coordinator/overnight-2026-12-04/` gets none.

If the harness refuses your write of a report file, put the whole report in your final message instead, and say so in its first line.

## Waits

Keep each wait under 240 seconds, as `fortress-repo`'s session part says. Run a long command in the background with its log under your scratch folder, and poll the log.
