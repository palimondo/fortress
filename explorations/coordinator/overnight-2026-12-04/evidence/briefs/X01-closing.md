<!-- The brief of the Opus worker that closes the night of 2026-12-04: it waits for the last apply and the last landing, makes sure that nothing is left half-applied and everything is pushed, and writes the night's report for the curator. -->

# The night closed, and its report

Read `explorations/coordinator/overnight-2026-12-04/briefs/00-common.md` first, then `GOAL.md` beside it. Tier: Opus, effort high. The coordinator launches you at 08:30 UTC, its last launch of the night.

## First, the report's parts that are final now

Read the night's files under `explorations/coordinator/overnight-2026-12-04/`: `judge/`, `reports/`, `tests/*/gate.md` and `tests/*/grade/grades.md`, `args/runs.json`, and `QUEUE.md` if it exists. Draft the report (below) in your scratch folder.

## Then, wait for the last work

Wait until `/home/user/fortress/tmp/overnight-12-04/FINISH` exists, which the coordinator writes when the last applier and the last landing have ended, or until 09:35 UTC, whichever comes first: run `python3 explorations/coordinator/tools/record-clarity/wait.py /home/user/fortress/tmp/overnight-12-04/FINISH 230` again until it exits 0 or `date -u` passes 09:35.

## Then, close

1. `git -C /home/user/fortress status --porcelain -- explorations/coordinator/`: if FACTS, POSITIONS, the ledger or their histories show an uncommitted change, an apply was cut off: restore them with `git checkout --`, and say so.
2. Commit each folder under `runs/` and `tests/` that no apply committed, and every other file of `explorations/coordinator/overnight-2026-12-04/` not yet committed, without logs, so that a VM restart that rolls the disk back loses no output; name each in the report as not applied.
3. Remove every worktree that a test or a check left: `git worktree list`, the paths `/home/user/rt-*` and `/home/user/fortress-k-*`. Keep `/home/user/fortress-workflow-drafts` and `/home/user/fortress-skills-1204`.
4. Finish the report with the numbers as they now stand, give it one INDEX line from the first sentence of its header comment, commit both, and push `main` by `fortress-repo`'s committing part. `git log origin/main..main` must then list nothing.

## The report

`explorations/coordinator/overnight-2026-12-04/REPORT.md`, for the curator, who reads on a phone: plain short sentences, halfway to ASD-STE100, lists not tables, numbers as K or M.

1. What landed: each chunk applied, with its commit, its test score old against new, its holds; each chunk not applied, and why; the landing workflow's and the skills' branches, landed or not.
2. FACTS against the night's base: characters, entries, the openings' characters, claims moved, sent to rows and removed, rows rewritten, entries over 600; and the test of the whole, if it was graded, old against new, with the 2026-11-24 scores beside it (old entries 35 and 36, the rewrites 32 and 33).
3. The form of an entry and the consolidation's steps, as the Fable judges designed them and the pilot proved them, in a few lines, with the judgement files named.
4. The landing: the three replay tests, the replay of climb batch 37b's landing, and what every later landing now does.
5. What waits for the curator: each point that a judge or writer said bends a decision of his, as a decision not taken (`fortress-repo`'s `references/exploring.md` gives the form); the queue items in `QUEUE.md`.
6. What waits for the morning: each run or chunk not finished, with its folder and the step that comes next.

## Your final message

The report's commit, and its sections 1 and 5 in short, one line each.
