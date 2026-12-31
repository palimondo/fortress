# The container rebuild of 7 December 2026, held against its days

## The days, before the account was opened

Times are UTC. The work under way was climb batch 38b, run 2 of batch 38: four rungs (O, T, V, M), launched at 17:33.

**Before it.** By 21:25 the rungs, their skeptics and the one judge were done and pushed to their own branches. The gather then merged them on the local `main`, and the coordinator held the main tree closed until the batch's push. So other finished work waited unpushed. A worker's correction of the arrays review was committed on the local `main` at 21:35, "It goes out with the batch's push" (`56ad34ec-a3f7`). The skill changes that the curator had approved lay on a branch whose tasks said "do not push". At 22:39 the curator asked "Compaction now?" and was told no, because the boot note could not be written into the closed tree (`39f5c618-8679`, `fd338e7d-3727`). They went to bed waiting to be told when it was safe (`96eb63f9-0346`).

**The loss.** At 23:35:24 the session came back on a blank machine. The platform's notice spoke only of a restart; `uptime -s`, the missing worktrees and the old commit at the head showed the rebuild (`eb32602d-41c3`, `15939d83-4c55`). Gone were the run's journal, the unpushed merge, the gate and review in progress, the review's correction, the skill changes, the source of a page and the scratch notes. The conversation and the timed check-ins survived. The new clone stood at 17:37, because the coordinator had pushed `main` alone in the evening. The rule and the one command to push all three names had stood since October and November, since a rebuilt machine clones one of the other two.

**The repair, about half an hour.** Fetch `main`, run `setup.sh`, push all three names, read the page's source back from the published page, have a fresh skill writer redo the changes, rebuild the base build, launch the batch anew (23:45:38), arm check-ins, rewrite the boot note, and only then say that compaction is safe (`949f8eda-73e8`, `a5ad45bd-dfd3`, `56e54874-3e74`). The backup held the journal as of 22:50. The coordinator began to fetch it and launched anew without waiting for it. Nobody tried whether a run resumes from a copied journal. By 00:08 the arrays correction was redone and review-queue item 635 filed (`53d9edcb-2cfa`).

**The count.** At 00:25 the curator went to sleep and ordered Sonnet to count the tokens of "sloppy Anthropic engineering", with a report "for tarring and feathering of the sloperators" (`c68a9939-5655`). Sonnet counted. An Opus worker wrote the report, because Sonnet writes nothing that the curator reads, and corrected a double count (`3696164c-6ef7`, `f82ff063-3f31`). The report, `process-engineering/rebuild-cost-2026-12-08/REPORT.md`: about 4.2M tokens written, of which 2.0M was measured and 2.2M projected, against 5.3M estimated for the whole run; review reached about 4 h 15 min late. The largest part, 2.74M, was work that was *not* lost: the rungs, skeptics and judge ran again over pushed branches because the journal was gone. Work lost and redone was 1.36M, restoration 96K. The project's own share was 393K, for the two kinds of finished work that had been held back from GitHub.

**To the end of the batch.** At 02:26 the machine restarted again, this time with its disk kept. The run was resumed from its journal within 90 seconds, and ten finished agents were served from it (`2668999c-67fa`). The batch landed at 02:49. The post-batch review (`explorations/reviews/batch-38b-review.md`, section 8) has what the projection could not have: the relaunch wrote 3.84M, 0.57M of it killed by the second restart, and gate and review began again at 01:57, so 3 h 36 min late and not 4 h 15. The whole batch wrote 9.12M. Small things came up for hours: the clone was shallow and matplotlib was missing for the revival page (`99abda23-38d0`, `b2b2d457-3a40`), and the trust flag was unset, which the curator noticed (`d70d9b00-1b2f`, `74ee5025-6fc2`).

**What came of it.** That night only the habit: the three-name push, and a paragraph in the boot note for another rebuild. No skill was changed for the cause. On 23 December it turned out that the session's shortened transcript had also replaced the full one in the backup; the backup now keeps the old copy itself (`9bb6f5c8-2bd7`). On 26 December a study used the 393K as its evidence that the ban on pushing during a batch was the coordinator's own and against the curator's words (`527adb05-e782`). On 28 December the skills changed: whoever commits pushes at once, the main tree is closed only while the gather merges, the gather pushes, and no brief says "do not push" (`9507654c8f`).

**For whoever takes over.** Pushed work is safe, but in a batch it is still run again if the journal is lost, and that was the dearest part. After a "restart", look first whether the disk is the old one: with the journal there, resume; without it, launch anew over the pushed branches.

# The account held against the days

The account agrees with the sources almost everywhere. I checked its times, token figures and causes against the talk, the raw transcript, the cost report and the batch's review. I found one wrong figure and one sentence that says too much. What it mainly lacks is what became of its open points.

## What it lacks

1. **Its open points are told as if they still stood, and two are settled.** A reader months later will take "This was not done, and nobody spoke of it" and "the coordinator found no reason" for today's state.
   - The transcript: on 23 December the missing part, a month of the talk from 7 November to 7 December, was put back, and the backup now keeps the old copy itself (`9bb6f5c8-2bd7`, `f53f02f97a`, `49f08f12f1`). The account also does not say that it was a month, so the damage looks small.
   - The held-back work: on 26 December a study used the 393K of this night as evidence against the ban on pushing during a batch (`527adb05-e782`). On 28 December the skills changed: whoever commits pushes at once, the main tree is closed only while the gather merges, and no brief says "do not push" (`9507654c8f`). This is the largest thing that came of the episode, and the account does not have it. Somebody who reads its first paragraph of `course` could take the old closing of the main tree for the rule in force.
   - The other two points are still open, and it would help to say so. I found no trial of a copied journal. The skill's part on a lost container still names neither the shallow clone, nor matplotlib, nor the trust setting.

2. **The notice invited a resume.** The account says that the notice does not tell a restart from a rebuild. It does not say that the notice of 23:35 called the run one that "may be resumable" and gave the call for it, although the journal was gone. That is the trap for the next reader, and one clause would name it.

3. **The curator's order is flattened.** The account says that the curator "asked for a report on what the rebuild had cost". The words were "sloppy Anthropic engineering that killed the run" and a report "for tarring and feathering of the sloperators", to be counted by Sonnet (`c68a9939-5655`). Somebody who was there remembers the night by these words. They also give the report's finding its point: the curator wanted the platform's fault counted, and part of it turned out to be the project's own. For somebody who was not there, this changes nothing.

## What it has wrong or says too strongly

1. **A comparison of unlike things in `recovery`.** "The four rungs and four skeptics took ... 2.13M tokens this way, against ... 3.65M the first time." The 3.65M holds rung T's judge too, 215K (`explorations/reviews/batch-38b-review.md`, section 7), and the second launch had no judge. Without the judge it is about 3.44M. The saving is then about two fifths.

2. **"What had been pushed made the second launch cheap."** It made it cheaper. The rungs and skeptics alone still wrote 2.13M, and the same section says that 2.74M went on repeating safe work. A reader who takes only this sentence will think that a relaunch over pushed branches costs little, and may not wait a few minutes for a journal.

3. **The 4.2M stands in the title as a fact.** `cost` says rightly that more than half of it was a projection, and gives the later measure of 3.84M for the second launch. It does not draw the sum. By my own reckoning from its figures, without what the second restart killed and without the commit stage, the waste was nearer 3.6M. "Estimated that night at about 4.2M" would be enough in the title.

Nothing in it is foreign to the matter of these days.

## What it has better than my page

- It says for each lost thing where it came back from: a pushed branch, the published page, the kept conversation, a new brief. This is what somebody in the same place needs first, and I had only the order of the steps.
- It gives the two reasons that the manual had for closing the main tree. So the loss reads as the price of a rule and not as carelessness.
- It saw that the task for redoing the lost skill changes again said "do not push", and that the next batch held its notes back in the same way. I had missed both.
- It names what `setup.sh` did not restore, with the newer Java among it, which makes times measured before and after hard to compare. It also found that the coordinator had seen the unset trust setting at 23:54 and left it. The raw transcript confirms this.
- It separates what more pushing would have saved, 393K, from what it would not have, 2.74M. This is the best lesson of the episode, and it is said plainly.

## The three answers

**Would somebody who was there find the days again?** Yes. The closed tree, the "not yet" to the compaction, the blank machine, the stale clone, the relaunch within ten minutes, the count and the second restart are all there, in order and with the right times. Only the curator's anger is missing.

**What would somebody with the like work do differently because of it?** After a "restarted" notice they would look at the disk before they resume. They would push all three names, start `setup.sh` and rebuild the base build beside it, and launch anew over the pushed branches if the journal is gone. They would check the history's depth, matplotlib and the trust setting at once and not five hours later. They would leave no finished work unpushed. They might also believe that the main tree has to stay closed until a batch's push, which no longer holds.

**Grade: 4.** It is sound, complete for its two days, and useful. The two settled points and the wrong comparison need a few changed sentences, not a new text.

**What in its build brought the faults about.** The account ends where its days end, and its section `open` has no place for a date or for what came later. So a point that was open on 8 December reads as open for good. The title was drawn from the report's headline, which was written before the batch had ended, while the later measure reached only the section `cost`.
