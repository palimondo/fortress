<!-- This note is the token cost of the container rebuild of 23:35 UTC on 2026-12-07, for the curator. It builds on a Sonnet worker's count, evidence/counts.md, checked and corrected here against the transcripts, the backup branch, BOOT.md and git log. -->

# The rebuild of 7 December: what it cost

Times are UTC, then CET, your time. "Tokens written" means input tokens plus tokens written to the prompt cache. Cache reads aren't in it. Run 2's estimate uses the same unit.

## The headline

- The rebuild wastes about 4.2M tokens written. That's about four fifths of run 2's whole estimate, 5.3M (BOOT.md, "Climb batch 38: its record").
- About 2.0M of it is measured. About 2.2M is projected, for stages of the relaunch that haven't run yet.
- Run 2 reaches its review about 4 h 15 min late, give or take 30 min: at about 02:35 UTC (03:35 CET), not 22:21 UTC (23:21 CET). Run 3 starts after run 2 lands, so it moves back as much.

## Where it went

Each piece of work counts once.

- Work done again that wasn't lost: 2.74M. The relaunch runs the disk check, the four rungs, their four skeptics and one judge again. A rung is one worker's set of fixes, on its own branch; a skeptic checks it; a judge rules where a skeptic contests it. All their work was already on GitHub. 1.48M is measured to 00:30 UTC (01:30 CET), and 1.26M is projected.
- Work lost, then done again: 1.36M, counted at the cost of the redo.
  - The gather, gate and review: 971K, projected. The gather merges the rungs' branches onto main. The gate fully checks the merged tree. The review reads the merged batch.
  - The arrays review's correction: 306K, measured.
  - Tonight's skill changes: 87K, measured.
  - The first copies of this work cost 1.58M. Count them instead of the redos, and the total is 4.4M.
- Restoration: 96K, measured. That's the coordinator's own turns from the rebuild to 00:08 UTC (01:08 CET): setup, base build, backup, page source, boot note and relaunch.

## The causes

What the platform did:

- At 23:35:24 UTC (00:35 CET) the session came back on a new machine (`uptime -s`). Its environment log starts a second later, in session mode "new". The disk was blank: no worktrees, no run folder, no ant (the coordinator's checks, a minute later).
- That took the run's journal, its unfinished gate and review, the gather's merge and every unpushed commit. The journal is the run's log of finished agents. A resume needs it, so the run had to start over.
- It kept the conversation and the check-ins. Its notice said only that the container was restarted. No record shows when the old machine stopped: after the last backup, at 22:50 UTC (23:50 CET), and before the rebuild.

What made the loss larger on the project's side:

- The batch keeps its gather's merge on the local main until the gate and review pass. The main tree stays frozen from the gather's start, 21:25 UTC (22:25 CET), to the batch's push (BOOT.md). So other work waited unpushed. The arrays correction was committed on the local main at 21:35 UTC (22:35 CET). Its agent didn't push, because main held the batch's unpushed commits (its report). The boot note and item 635 waited in scratch notes (the coordinator, at 22:39 UTC, 23:39 CET).
- Each skill-writer task from 22:17 to 22:29 UTC (23:17 to 23:29 CET) said "do not push". Its branch never reached GitHub.
- Those two choices cost the 393K of redos, and part of the 96K.
- The backup held a copy of the journal, as of 22:50 UTC (23:50 CET). The coordinator began to fetch it, then relaunched at 23:45 UTC (00:45 CET) while the fetch still ran. No record shows a run resumed from a copied journal. That copy also names the gather's merge, which was gone. The 2.74M of pushed work done again follows from the journal's loss.
- The transcript backup runs only when a turn of the main session ends. The last turn ended at 22:50 UTC (23:50 CET), at a check-in: a timed reminder that wakes the session. Check-ins came 45 min apart, so the next was due at the minute of the rebuild. Nothing after 22:50 is in the backup. That lost no work. It hides what the gate and review did and spent in their last 45 min.

## What isn't counted, and why

- Projections: 2.23M. Stages not yet run are priced at the first launch's cost. So are the two skeptics still running at 00:30 UTC (01:30 CET).
- Floors: the gate and review are cut at the last backup. Their true cost is higher, by up to 45 min of work.
- The page agent's 740K. The page it published survived. Only its source file was lost, and the coordinator read it back from the page. Most of the 740K was its cache, written again after idle spells, before the rebuild.
- The cold read's 120K. Its findings went into the brief for the redo of the skill changes.
- The compaction at 00:13 UTC (01:13 CET). You asked about it at 22:39 UTC (23:39 CET), before the rebuild.
- This count and this report. Sonnet's count wrote 148K.

## Corrections to Sonnet's count

- Its "restoration" 488K holds two redos, 306K and 87K, of work it also lists as lost. Adding both counts that work twice, as with the gather, gate and review.
- It lists the cold read as lost. Its findings survived, as above.
- The skeptics' remaining 182K belongs in the projection. It is now in.
- The relaunch's rungs took 30 min, not 1 h 29 min.
- The finished agents read 34.8M from the cache, not 31.8M.
