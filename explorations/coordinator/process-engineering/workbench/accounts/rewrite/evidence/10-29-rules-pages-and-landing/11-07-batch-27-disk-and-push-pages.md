# Climb batch 27 on the day it ran: the disk, and the push (2026-11-07)

## The days, from the sources

Times are UTC. "The review" is `explorations/reviews/batch-27-review.md`, section 7, at commit `209192b67`.

**The launch.** The curator had approved climb batch 27 in advance, with ten rungs (pieces of work, each done by one worker in a worktree of its own). It started at 06:35. The batch's plan had a step for the disk: read `df` against ten worktrees "about 206 MB each" (`CLIMB-BATCH-27.md`, "Before the launch", 5). Nobody took that reading. The last known figure was 5.3G free, from 18:39 the evening before (the review, point 2).

**The disk ran out during the run.** The worktrees grew to between 296M and 1.1G, 5.2G in all, mostly by test caches and scratch. From 08:32 calls died with "No space left on device", and until 10:45 the disk stood between 31M and 443M free. Rungs S and T never started. Rung N lost its skeptic (the worker that checks a rung), and landed on a judge's reading of the diff. Rung C could run neither checker stage. The first gate stopped at its own disk check. The run's journal has a broken line, so a resume from it would have failed. About 0.42M tokens went into agents that could do nothing.

**The coordinator did not see it for two hours.** Its check-ins at 08:51, 09:36 and 10:21 counted the journal's lines and looked at the newest file times, which kept moving (work blocks 25138b20-b07d, 1a5093cf-5667, af411d0e-41c6). It read `df` first at 10:44, and only because the curator asked whether there was enough for a next batch (265be1d3-45ac). It removed two old test worktrees and reported 633M free as if that were enough, with the loss of S and T as the third point of a list (858de188-09d7). The curator: "That's too little disk space. Can you run the Git consolidation? ... you should have several gigabytes free now" (d8b0c15d-676d). Then the pip and uv caches went (3.5G) and git was packed into one pack (3.2G to 1.6G): 5.6G free at 10:52 (5ab5081b-1db3, 07304a8f-8405). The gate after the repair had the room it needed. At 13:56 the curator thought of a speech-to-text model (e3c9db08-3185). No model was left, but its Python packages held 5.3G (99b0a517-9d23). With the rung worktrees gone after the push, 16G were free.

**The push was held.** Rung N had given `ZZ32` more `=` declarations, and one team demo, `turnersParaffins0`, stopped on the merged tree, by a defect of the interpreter that was already in the ledger (row 921). The curator has decided that every team demo keeps running (P-79), so the review of the merged diff marked the point as one that holds the push. The judge ruled to mend the interpreter and leave the demo as the team wrote it (2bc68245-7b04). By 11:34 all 52 demos ran again, and the gate after it was green. The batch script held the push all the same, since it read the review's points and not what the repair had done about them.

**It then waited two hours for a word.** At 12:01 the coordinator asked whether to lift the hold: now, or once the post-batch review finds nothing against it, which it recommended (d5bd2251-3591). The gate's table had also shown two new checker crashes. The review and a probe found that they hide nothing today; they became ledger row 929 (e641927d-8bc3). At 13:14 the coordinator wrote that nothing stood against the push, and still asked for a "go". The curator, back at 13:56: "What was holding the push? You have a go" (2e0114a5-1536). `209192b67` was pushed by 14:02 (ab2d1285-0624).

**What came of it.**
- The curator called the hold "pretty lawyerly reading ... When it was fixed, then it should land" (e6fdf2cf-c15f). The coordinator skill already said so; the script did not do it (7ccc4dd9-f7d2). Since `3ef9a5fc9` (14:21) a repair reports with evidence which held points it settled, and the script drops them. Only a point that cannot be undone, one that still acts against a decision, or a red gate holds (1aa59dd5-9e41).
- The same commit makes the script read the free disk before any rung starts. Under 1.5G a rung plus 4G it stops. That check is still in the script.
- The curator chose the second option for later holds: push once the review finds nothing (fe9b7824-ac1c). It was approved as draft 33 and stood in the skill from 23:29 (51bb6d2f-51be).
- The curator also ended all talk of model names in commit footers, which the coordinator had reported as a slip beside the push (4c754391-09d4).
- The curator had lost the thread among the messages and asked whether the batch had landed at all (371d37df-018e). The answer: eight of ten rungs, natives on glue code from 143 to 102 (4efaf6bc-d846). S and T went into climb batch 28 and landed there on 11-08.

**What I would hand on.** Read the disk at the launch, against what the last batch really used, not what a fresh worktree weighs. Let a check-in ask whether agents fail, not only whether files change. A failure that costs two rungs is the first thing to say. A hold ends when its ground is gone, and nobody needs to be asked again.

## The two accounts, held against the days

I read `11-07-disk-ran-out.yaml` and `11-07-held-push.yaml` after the page above was saved. I checked their figures and claims against the talk, the review and the commits. I found one passage that misleads and no figure that is wrong.

### What is lacking or wrong, the weightiest first

1. **Disk: that nobody noticed is told nowhere.** From 08:32 to 10:44 the coordinator did not know, or did not say, that the disk was full. It looked in three times (08:51, 09:36, 10:21), counted the journal's lines and file times, and found the run alive (25138b20-b07d, 1a5093cf-5667, af411d0e-41c6). Clearing at 08:51 could have saved the checks of rungs N and C and the first gate, and perhaps S and T by a repair. This is the lesson that the new check at the launch does not cover, since a disk can also fill later in a run. Both readers miss it: the one who was there would remember it, and the one who was not will look in the same way.
2. **Disk: the skipped step is not named.** The account says that the plan reckoned with 206 MB, and that the last look was the evening before. It does not say that the same plan told the coordinator to read `df` before the launch, and that this was not done (`CLIMB-BATCH-27.md`, "Before the launch", 5; the review, point 2: "No `df` was taken at the launch"). As told, the cause is a wrong estimate. Both came together. By its own estimate the plan needed about 2G for the worktrees, so a look at 5.3G might have passed; but the step existed, and nobody took it.
3. **Disk: "After the first gate had stopped, the coordinator removed the two old worktrees" misleads.** In time it is right, but it reads as if the stopped gate had brought the coordinator to act. What did was the curator's question at 10:44 whether there was enough for a next batch (265be1d3-45ac). The coordinator then reported 633M free without calling it a problem (858de188-09d7), and the curator said that it was one (d8b0c15d-676d).
4. **Held push: the one real reason to look again is left out.** The gate's table showed two new crashes of the compiled checker. The coordinator named them in its question at 12:01 and had them probed until 13:14 (d5bd2251-3591, 41578aee-3882, e641927d-8bc3). They hid no error and became ledger row 929. Without them the account reads as two hours of waiting for nothing. With them the lesson is sharper: the hour until 13:14 had a ground, the 45 minutes after it had none, since the coordinator's own condition was met and it asked once more.
5. **Between the two: neither says what became of the batch.** Eight of ten rungs landed, natives on glue code went from 143 to 102, and S and T landed a day later with climb batch 28. The disk account says only that they "went into the next batch". Neither account points to the other, though it was one run, one review and one commit (`3ef9a5fc94`) that mended both. The confusion of the afternoon, when the curator asked whether the batch had landed at all (371d37df-018e), is told in neither. It is a small loss.
6. **Held push: the rule under "done", point 2, no longer holds.** Since `87e8b75d30` (2026-12-28) nothing holds a push. The account is right for its day, but a reader months later could take the rule for a living one. If the form allows a word on what came after, it belongs here.

### What the accounts have better than my page

- The disk account gives the causes with their sizes, and sorts what was freed into what came before the gate and what came after it. Somebody with a full disk can work from that list at once.
- It says why the losses grew: the script went on to start a skeptic, a judge and a repair for rungs that had never begun. My page gives only the sum.
- It names what stayed undone: a rung that clears its test caches, and a skeptic started again before a judge rules. My page leaves that out.
- The held-push account explains clearly why the script and the skill disagreed, and how a finding is now settled with evidence. It also names the test of the change; the four new cases are in the commit (H4 to H7).

Nothing in either account is foreign to these days. The quarrel over the main tree, the talk of commit footers and the probes for the next batch are rightly left out.

### The three questions

**Would somebody who was there find the days again?** Yes, for both events. The held push is there almost whole. Of the disk they would find the facts and the clearing, but not that it stood full for two hours unseen, or what brought it up.

**What would somebody with the like work do differently?** With the disk account they would reckon with 1.1 GB a rung and know what can be deleted safely. They would not learn to read the disk during a run, or to look in a check-in for agents that fail. With the held-push account they would let a mended finding go, and would check that a script does what the skill says.

**Grade.** Disk: 3. Held push: 4. Taken together: 3, close to 4.

**What in the way they are built brought this about.** The disk account rests on the review, and the review reports on the run and its agents. The coordinator's own conduct, its check-ins and the skipped look, lies in work blocks and not in messages, and the account's sources (`from`) are messages only. The field "why" was filled with what filled the disk, and nothing asked why it was not seen. The cut into two files by theme left the result of the batch and the link between the two without a place.
