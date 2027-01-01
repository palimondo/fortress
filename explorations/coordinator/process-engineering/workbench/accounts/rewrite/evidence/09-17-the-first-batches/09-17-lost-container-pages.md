# The frozen session of 17 September, and the day after in another container

## My page, written before the account was opened

**What brought it up.** On the evening of 17 September the coordinating session (`bdff267d`) had the repair batch running as a workflow: two workers, R1 and R2, each in its own worktree, each followed by a skeptic (launched 19:26, 45290800-1642). The workers were forbidden to commit. The four stages below the skeptics (gather, review, gate, commit) had been left out of the script, and the coordinator meant to add them by resuming the run (95d14458-f0d8). At 20:29 the curator asked "Stalled?!?" (c5975069-76e0). It had not stalled; the answer at 20:31:13 (bd3fa10a-3e99) is the last thing the session said. The run went on in the background: R1 was refused by its skeptic, `repair:R1` began at about 20:44, and four waiting Bash commands date from about 20:55 to 21:07. When the freeze came is not known.

**The next morning.** At 10:20 on the 18th the curator came to the container of the blinded microGPT run, called the other session corrupted beyond recovery, and asked this one to be its new home, options first (755541fd-5352). Two screenshots came along: the platform could not clone the repository, "The requested branch or commit was not found", and the task list showed five agents with 956k tokens.

**What was lost.** All pushed work was safe: `main` and the old session's branch both stood at `2ab1d6d8`. The conversation was safe to 20:31:14. The coordinator said the agents' work was gone (83b0cf54-8c67). The curator objected: finished agents should be in the backup, and their edits could be replayed from their tool calls (ac7b2fe7-2777). The coordinator then tested what it had only asserted. The dead session's own last commands named the folder of the workflow's agents, `subagents/workflows/<run>/`; the backup's search pattern stopped one level above it; of 176 agent transcripts on the branch none ended after 19:54 and none named a rung (9c544ac1-de1f). So the curator's method was sound, but no workflow agent had ever been backed up. The script itself, 30,751 characters, was recovered whole from the call that had launched it.

**The repair, in the curator's order: the backup first** (b6fea56f-5c33, go at f3c96bdf-c9a8). Added: the workflow folders with journal and scripts, the splitting of files over 64 MiB, the packing of loose Git objects. A made-up folder with four checks passed before the script touched real data (`264d19c8`, 1341c7e3-fd97). The first real proof came at 19:23, when a snapshot held the four agents of a small probe (`067f3386`). The backup stayed on `transcripts-blinded`, since the other branch can be read from the same repository.

**What annoyed the curator.** Walls of text and trees of options (f3c96bdf-c9a8, 06270a93-ff54), then questions in prose where the question tool was wanted (c9a4a242-259e). Then the coordinator wrote the incident into `CLAUDE.md` and invented a `STATE.md`. The curator: the procedure should be "one file stored away", not "a central thing on the mind of every Claude" (29f40ea7-4089). Both were taken back (`07635bf6`, 8c9ae3da-2bcf). What remained is `coordinator/remote-container.md` (`172ddabf`), a copy of the scripts on `main`, and the state in the existing handover note.

**What changed for the batch.** After a compaction and a switch to Fable the curator asked whether the workers could commit as they go, since that ban was what had cost the work (fe12b7c5-44f5). The answer: yes, on pushed `wip/` branches, never merged, from which the gather composes clean commits (ccc32edc-9e50); explicit yes at b1263b52-7e1f. All stages went into one script in the repository (`aebca84c`), and a check-in every 30 minutes gives the backup its chance to run.

**The test came the same night.** Launched 22:57; the machine was restarted at about 23:22 and the run died. The branches held the pushed milestones, the disk had survived, and the batch was relaunched at 23:28 and told to continue from the branches (78db2f7b-8466). It landed green at 03:26 on the 19th (0a5f65ad-66ee).

**Where the record of those days is itself wrong.** (1) The commit and an early answer say the session sat "inside one long turn" for 14 hours. Its turn had ended at 20:31; the workflow ran in the background and no further turn came, so no backup ran. The later remedy, check-ins, rests on this right reading. (2) The manual says to keep the container's own branch level with `main`, because the old session's branch was gone. But that session's working branch was still on the remote that morning (835f4373-b597), so the missing one was another, and nobody asked which. On 8 October the next container was lost the same way: the platform clones the branch from which the session was *created*, there `blinded-fable`, which had been deleted (42474533-ddf0). (3) The 798k tokens count only the four finished agents; with `repair:R1` it was 956k.

---

## The account held against the days

Two accounts divide these days: `09-17-lost-container` (called "the loss" below) and the part of 18 September in `09-14-transcript-backup-silent` ("the backup"). I checked where they and my page differ. Weightiest first.

### Wrong

1. **The branch to keep level with `main` is the wrong one.** The loss, `done`, point 5, says that the coordinator moves "the branch from which the platform clones its container, `claude/worker-brief-fable-vnnuv8`". That was the coordinator's belief on 18 September, and the account states it as a fact. The platform clones the branch from which the session was created, and for this container that was `blinded-fable` (42474533-ddf0, 8 October, from the platform's own record of the session). It was deleted on 2 October, and on 8 October this container could not come back, just as the first could not. The sign was there on 18 September: the first session's working branch, `claude/handover-reading-vn8zgr`, was still on GitHub while the platform reported its branch missing (835f4373-b597, and the first screenshot at 755541fd-5352). The account's own `why` says rightly that the record does not tell what became of the branch, but it does not draw the conclusion that the remedy was therefore a guess. For somebody who was not there this is the most harmful sentence: they would tend the wrong branch and feel safe. It should say what was done, that it guarded the wrong branch, and how to find the right one: ask the platform which branch the session was created from.

2. **The split script did not cause the loss.** The loss, `why`, puts "The batch had also been cut in two" under "The loss itself came from the design of the batch". When the session froze, R1 was still in its repair, so the missing stages were not yet due, in one script or in two. A run in one script would have died in the same way, and on the next night one did (23:22). The work was lost because it was neither committed nor in the backup. The coordinator made this wrong link itself (9c544ac1-de1f), and the account took it over. The single script is still a good change, but for another reason: the end of the batch no longer hangs on the session that began it.

3. **That the coordinator "had first said, without a look at the files," that the transcripts were gone is not quite so** (the backup, `method`). In 83b0cf54-8c67 the coordinator had looked at the last snapshots, and it named the gap in the search patterns as a suspicion that would be cheap to test. What it had not done was test it before it called the work gone. The lesson is the sharper one: it held the suspicion and still stated the conclusion.

4. **The four checks are not quite the four that were run** (the backup, `method`). The size limit was lowered to 4,000 bytes for the test; no file that was too large was made. And the check on the large file was that the single file disappears once the parts exist. Neither changes much, but the lowered limit is worth having, since it is why the test took seconds.

### Lacking

1. **Resume or start anew after a restart.** The loss says that a run can be resumed only in its own session, and then that after the restart of 18 September "the batch ran again, with new workers". This was the same session, so a reader must wonder why it was not resumed. The curator asked exactly that (2504aebe-a3c0). The answer (d2ca515a-cf25): a resume gives back the result of every agent that had finished, and starts the others from their briefs; here none had finished, so there was nothing to give back. Without this a reader starts anew where a resume would have saved finished workers.

2. **Why no snapshot was taken after 20:31.** Neither account says it. The backup's point 6 gives the general rule, that the hook runs only when a turn ends, but not that this is what happened that night: the coordinator's turn had ended at 20:31, the workflow went on in the background, and no turn followed. The commit `172ddabf17` and 83b0cf54-8c67 say instead that the session sat inside one long turn. A reader who meets that sentence has nothing to correct it with. The loss does not mention the check-in every 30 minutes at all, though it is the second half of the remedy (ccc32edc-9e50); the reader has to know of the other account.

3. **What the day was for the curator.** The curator set the order, the backup before everything else (b6fea56f-5c33), and got lost several times in long answers and trees of options (f3c96bdf-c9a8, 06270a93-ff54, 29f40ea7-4089). The accounts tell only the outcome for the boot files. Whoever was there misses this; whoever was not would learn that after a loss the curator needs a short state and one question at a time. If another account has the walls of text, one clause here is enough.

4. **How to recover, as steps.** The loss says that the script was found in the saved transcript, but the sequence that worked stands only in the manual: what was pushed, the last record of the transcript, edits after the last push, then scripts from the calls. The account names the manual, so a pointer to that section would do.

5. **The number.** The episode's title says 800,000 tokens. This counts the four finished agents. The curator's own figure was 956,000 (29f40ea7-4089, second screenshot), with the repair that had begun. A clause would let the curator recognise it.

### Not of these days' matter, or out of date

- In the backup, `open` says in the present tense that `backup.sh` "still hides its errors". That was so on 18 September. Since 29 September each pass writes a line to a log that shows whether the push succeeded (`74ecbba76e`). A reader months later would look for a fault that has been repaired. It needs a date.
- The review's figures in `worked` (20 minutes, 2.5 percent) come from 19 September. They belong to the outcome and should stay.

### Better than my page

- The loss explains why the ban on commits existed and why it did not follow from its reason. This is the best thing in it, and what a reader can carry over to other rules.
- It shows that the new design was tested on the first night, with its cost and with two faults found in the inherited work, and it says honestly what is still unprotected between two milestones.
- The backup explains why the fault could stay unseen: 176 other workers were all there. It also says that a repair on one branch does not reach the other container.
- Its proof of the second fault can be followed step by step and used again.

### Between the two accounts

The one tells the loss of the files and the other the loss of the transcripts, and each names the other half in one sentence without pointing to the other account. Told in neither: that both had to fail together for the work to be gone (commits would have saved it, and so would transcripts), and that the night's silence came from a session with no turn. The check-ins stand in one, the restart that tested them in the other. The choice to stay on `transcripts-blinded` and to read the old branch from the same repository (afae617b-fa95) is in neither; it explains why the record has been in two branches since.

## Verdict

**Would somebody who was there find the days again?** Mostly. The freeze, the hope of rebuilding from the transcripts, the discovery about the folder, the branches for workers, and the restart that proved them are all there and in the right order. The strain of the day and the curator's leading part in it are nearly gone: the curator appears as somebody who expected, asked and had something taken out.

**What would somebody with the like work do differently because of it?** They would let long-running workers commit and push at every milestone, put all stages into one script, look for a lost script in the transcript, test a backup on a made-up folder, and check whether a backup covers every kind of worker. All of that is right. But they would also keep the wrong branch level with `main`, and after a restart they would start a run anew without asking whether finished workers can be had back.

**Grade: 3.** The loss alone is a 3, because of the branch and the missing word on resuming; the backup's part of these days is a 4. Both need a few sentences changed and no new structure.

**What in the way it is built brought this about.** `done` lists what was decided in those days, in the present tense, and has no place for "this later proved wrong", so a belief of 18 September stands there as a fact about the platform. `why` gathers everything that was criticised at the time, so a flaw that did no harm that night stands beside the one that did. And because the days were cut by subject, into files and transcripts, the one cause that joins them, a session with no turn, belongs to neither.
