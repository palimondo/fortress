# The session that froze on 17 September, and the day after it in another container

## The days, read before the account

**The evening of the 17th.** The repair batch (two repairs, R1 and R2, each by a worker in its own worktree and then judged by a skeptic) was the first trial of the batch script. The coordinator first launched workers by hand, and the curator stopped that (`58b49fbe`). The script ran from 19:26, but it ended after the skeptics: the coordinator had kept merge, review and gate for itself. The curator objected (`e7897bdb`), and the coordinator wrote the missing stages into a second script, to be attached later by resuming the run (`95d14458`). The workers were forbidden to commit, so all their work lay uncommitted in the worktrees. At 20:29 the curator asked "Stalled?!?" (`c5975069`), and the coordinator answered "Not stalled" (`bd3fa10a`, 20:31). That is the last record of the session. The curator's screenshot of the next morning shows that the run went on: R1's skeptic finished, a repair of R1 began, and its counter and those of four waiting commands stood at over 13 hours (`ab233a45`). When and why it froze nobody knows.

**The morning of the 18th.** The session could not be started again. The platform tried to clone its branch and reported that "the requested branch or commit was not found" (screenshot in `755541fd`). The curator went to another session, in the container of the blinded microGPT run, and asked it to become the new home, with a discussion first and no action. Its first answer said that the agents' work was gone (`83b0cf54`). The curator objected that finished agents should be in the transcript backup, and that their edits could be replayed from there (`ac7b2fe7`). The check showed that the method was sound, but that the backup had never looked into the folder where Workflow agents write, one level deeper (`9c544ac1`). So four finished agents, about 798,000 tokens, were lost, and a fifth that was at work (956,000 in all). Saved were the pushed commits, the talk up to 20:31, the launched script, which stood whole in the transcript, and `REPAIR-BATCH.md`, which had been written for a session that was not present.

**The repair.** The curator ordered the backup first (`b6fea56f`). It now takes in Workflow agents, splits large files and packs git's objects, and it was tried on a made-up folder before it ran on the real one (`1341c7e3`). The container went onto `main`. The procedure went into `remote-container.md`, and the recovered script, until then only in a scratchpad, was committed (`4588a324`, `35a470f4`).

**The curator's trouble with the coordinator that day.** The answers were walls of text with lists of numbered choices, and the curator got lost in them (`f3c96bdf`, `06270a93`, `c9a4a242`). The coordinator also wrote the accident into what every session reads at its start, `CLAUDE.md` included, and invented a `STATE.md`. The curator wanted one file stored away with the procedure, not "traumatizing every next session" (`29f40ea7`). That was taken back (`8c9ae3da`).

**The new launch.** After a compaction and a change of model, the curator asked whether the workers could commit as they go, since the ban had cost everything (`fe12b7c5`). The coordinator saw that the ban had only protected the form of the final commits, and that the workers' branches never need to be merged (`ccc32edc`). The curator gave an explicit yes to pushes on `wip/` branches (`b1263b52`). All stages went into the one script, and a check-in every 30 minutes gave the backup a turn to run on (`41cfb4dc`). The run began at 22:57. At 23:22 the platform restarted the machine. The disk survived, the run did not. R1's tests and fix and R2's test were on the pushed branches, and at 23:28 a new run went on from there (`78db2f7b`). When the curator asked why it was not resumed, the answer was that a resume gives back finished agents only, and none had finished (`d2ca515a`). The batch landed at 03:26 on the 19th with a green gate (`0a5f65ad`).

**What later days showed.**
- The branch that was kept level with `main` against a repeat was the wrong one. The session had been created from `blinded-fable`. That branch was deleted in October, and on 8 October the same loss happened again (`42474533`). On the 18th nobody had asked the platform which branch it clones, and the branch of the dead session was never identified either.
- "A run is relaunched, never resumed" went into the record on the 18th and was too wide. On 27 September a resume in the same session gave back all finished agents (commit `ce846a5cb8`).
- The record said that the lost session had sat in one turn for 14 hours. Its last turn had ended at 20:31, and the backup ran then. No further turn came, so no further backup.

## The account held against the days

I read the talk from 19:13 on the 17th to the end of the 18th, and the batch's last messages on the 19th. I also read the screenshots, the commits and the two sets of questions that were put to the curator. The account is careful: nearly every figure and quotation that I checked stands in the sources. What it lacks weighs more than what it has wrong.

### What it lacks

1. **A run cannot be resumed from another session, and the plan had depended on that.** The account does not say this anywhere. The running script ended after the skeptics, and the coordinator meant to attach the other stages in the evening by resuming the run (`95d14458`, `bd3fa10a`). The next morning it found that only the session that launched a run can resume it (`83b0cf54`), and drew the lesson: write all stages into the one script (`9c544ac1`, step 5 of the manual's recovery list). In the account the batch had to run again only because the transcripts were missing. Somebody who was not there would try a resume in the new container, or split a script in the same way again. Somebody who was there misses the reason why the script had to be completed before the new launch. The account cites the message `95d14458`, but no sentence of it tells what that message says.

2. **The end of the story.** The account stops at the plan to commit on pushed branches. On the same evening, within its days, the plan was put to the test. The new run began at 22:57, the platform restarted the machine at 23:22, and at 23:28 a new run went on from what the branches held: R1's tests and fix, and R2's test (`78db2f7b`). That is the best evidence in these days that the remedy works. It also shows its limit, since R2's fix was not yet committed and survived only because the disk did. The account does not say that the batch ran again and landed on the 19th (`0a5f65ad`). If another account tells this, one sentence here should point to it.

3. **What became of the guard on the branch.** The account says well that nobody asked which branch the platform had missed. It does not say that the guard failed for just this reason. The platform clones the branch from which the session was created. For this session that was `blinded-fable`, and not the branch that was kept level. When `blinded-fable` was deleted, the same loss came again on 8 October (`42474533`). This lies outside the days, so the writer may have left it out on purpose. But a reader months later takes "keep the container's branch level with `main`" for a remedy, and does not learn how to find the right branch: `get_session` names it. One sentence would do.

4. **Why the workers had been forbidden to commit.** The account names the ban and its cost. The reason was the form of the final commits, one for each repair with its record, and not any conflict between the workers. The coordinator found that the ban had never been needed for this, because the workers' branches are not merged: their net change is applied to `main` (`ccc32edc`). Without this, a reader who has the same wish for clean commits could bring the ban back.

### What it has wrong

1. **The order around `STATE.md` is turned round.** The account tells of `STATE.md` and the curator's objection first, and then begins "Last, the coordinator checked what a session without this talk would find". In the sources this check came first, at 17:55 to 17:57 (`817bb781`, `4588a324`), and `STATE.md` was its result: the handover note was out of date, and the coordinator filled the gap with a new file (commit `4aae6fdf5e`). The objection came at 18:09 and the undoing at 18:12. So the account hides a small lesson, that the old note should have been brought up to date instead. Somebody who was there would stumble here.
2. **"Both were put right before the compaction"** is true only of the end state. The handover note was put right when `STATE.md` was dissolved into it, which the account tells earlier and as a separate matter.

### What is not needed

The paragraph "Look for the last record ..." and the other steps under `method` stand in almost the same words in the manual that the account names. They do no harm. The space would serve points 1 and 2 above better.

### What it has better than my page

- It explains how the gap in the backup was proved: the old session had itself read its workflow's files, so its transcript held their path, and none of the 176 saved workers was later than 19:54. This is a method that one can use again.
- It tells how the repaired script was tested, with the limit set down to 4,000 bytes, and that a small workflow of four agents was the first real proof. My page has only half a sentence on this.
- It states that each container runs the copy of the scripts on its own backup branch, and that a failed push still gave no sign.
- It saw that the branch on which the old session had worked was still on GitHub that morning, which speaks against the explanation that was written into the record.
- It corrects the record's "one turn for 14 hours", as I do, and says why it matters.
- It says what helped the curator to decide: few questions, with the cost of each answer. I checked this. The tool was used twice that day, with three questions and then one, and both times work followed from the answers.

## Three things at the end

**Would somebody who was there find the days again?** Yes, for the morning and the afternoon of the 18th: the curator's objection about the transcripts, the order of the work, and the anger about the start of each session are all there. For the evening no. The launch, the second stop and the new run from the branches are missing, and so is the curator's quarrel of the 17th about the stages that were left out of the script, which made the loss larger in its consequences.

**What would somebody with the like work do differently because of it?** They would look for the last saved record, take the script out of the transcript, and test whether the backup really holds what they count on, before they say that it is lost or safe. They would have workers commit and push as they go. They would keep the recovery procedure out of what each session reads. They would not learn that a run cannot be resumed from another session, nor how to find the branch that the platform clones.

**Grade: 3.** What stands there is sound and readable, and two or three added sentences and one changed order would make it a 4 or better.

**What in the way it is built brought this about.** The title sets the matter as "what could be recovered" and the backup. So the account follows the backup closely, with a section each for its proof and its test, and treats the batch as the occasion. What belongs to the batch's script (the missing stages, the resume, the new launch) falls between this account and whichever one tells the batch, and no sentence points there. The fixed end at the curator's afternoon also cuts off the one event that tested the remedy. The wrong order comes from telling by theme: "the lesson went too far" and "the last check" are two themes, but in the days one was the cause of the other.
