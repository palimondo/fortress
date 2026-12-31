# The container's rebuild in the night to 8 December 2026: my page from the days

Times are UTC. The curator's time is one hour later.

**What brought it up.** On the evening of 7 December climb batch 38b (run 2 of batch 38; rungs O, T, V and M) was running. Its gather had merged the rungs onto the local `main` (21:25 to 22:21), and its gate and review had begun. The batch keeps that merge unpushed until both have passed, so the coordinator held everything else back too. A worker's correction of the arrays review was committed on the local `main` at 21:35 and not pushed: "It goes out with the batch's push" (`56ad34ec-a3f7`). The skill changes that the curator approved at 22:16 and 22:24 lay on a branch whose tasks said "do not push" (`f0ba510b-5577`). At 22:39 the curator asked "Compaction now?", and the coordinator answered that the main tree was frozen and the night's changes were only in scratch notes (`39f5c618-8679`, `fd338e7d-3727`).

**What happened.** At 23:35:24 the session woke on a new machine with a blank disk. The notice spoke only of a restart. The coordinator loaded the skill `cloud-container`, saw from `uptime -s`, the missing folders and the missing `ant` that it was a rebuild, and restored in this order (`eb32602d-41c3`, `f3b8e8a9-904b`):

- `main` fetched, `setup.sh` run, and `main` pushed to all three names. The new machine had cloned `blinded-fable`, which stood at 17:3x, since the evening's pushes had moved `main` alone (`56e54874-3e74`).
- The skill page's source read back from the published page (`c92485b45d`), and the lost skill changes redone by a fresh writer and landed (`793ed1d85f`, `3e76915c48`, `73dcb93092`).
- The base build made anew, and the batch launched again at 23:45 as a new run (`a5ad45bd-dfd3`). The old run's journal was gone from the disk. The rungs, the skeptics and one judge had pushed to their `wip/` branches, so each role took over its earlier work. A copy of the journal as of 22:50 lay in the transcript backup. Its fetch was still running at the launch, and nobody tried to resume from it.
- The boot note rewritten whole and pushed, and only then "You can compact now" (`a115211fe2`, `56e54874-3e74`). The backup ran again at 23:54. By 00:08 the arrays correction was redone and review-queue item 635 filed (`53d9edcb-2cfa`).

**The count.** At 00:25 the curator went to bed and asked for the token cost of "sloppy Anthropic engineering", as a report by Sonnet (`c68a9939-5655`). Sonnet counted, and an Opus worker checked the count and wrote the report, since it found redone work counted twice (`3696164c-6ef7`, `f82ff063-3f31`; `process-engineering/rebuild-cost-2026-12-08/REPORT.md`). About 4.2M tokens were wasted, against 5.3M estimated for the whole run. 2.0M of that was measured and 2.2M projected. By part: 2.74M for repeating rungs, skeptics and judge that were safe on GitHub, only because the journal was lost; 1.36M for work that was really lost, of which 971K for gather, gate and review; 96K for the restoration. The project's own share was 393K: the arrays correction (306K) and the skill changes (87K), committed and never pushed.

**What came after.**

- A VM restart at 02:26 killed the relaunched gate and review. This time the disk and the journal were kept, so the run was resumed within a minute and a half, with 10 of 10 results from the cache. The batch landed at 02:50 (`342b01da6d`, `b2b2d457-3a40`).
- The review of the batch (`reviews/batch-38b-review.md`) gives what the count could only project: the relaunch wrote 3.84M, of which the takeovers 2.13M, and the whole run 9.12M in 9 h 17 min. The relaunched gate and review began at 01:57, not at 02:35. The second skeptic of rung V found a defect that the first launch had passed (`35b3eb4fc`), so the repetition was not all waste.
- The new machine still differed for hours: a shallow clone and no matplotlib stopped the revival page at 04:49, the JDK was a newer one, and a warning on the trust flag came up at 06:56 (`99abda23-38d0`, `d70d9b00-1b2f`). The curator had the flag set (`74ee5025-6fc2`).
- The session had gone on from a shortened transcript, and the first backup pass at 23:54 replaced the full one with it on the branch. Nobody noticed until 23 December, when a month of talk seemed to be missing. It was in the commit before, `3888790576`. The backup script now keeps the old copy by itself (`9bb6f5c8-2bd7`, `f53f02f97a`).
- The ban on pushing outlived the night. On 8 December the curator asked twice why commits waited (`375c2b82-2b59`, `9d987a4c-c760`). A study of 26 December counted this night among the costs of the ban, and since 28 December whoever commits pushes at once, and the main tree is closed only while the gather merges (`527adb05-e782`, `211302d8-fcef`, `9507654c8f`).

**What I would tell a colleague.** Push every commit at once, to all three names. Look first at `uptime -s` and the folders, to tell a rebuild from a restart: after a restart resume the run, after a rebuild launch it anew over the pushed branches. Look after the backup's old copy of the transcript before the first pass. Open question: whether a run can be resumed from a journal copied out of the backup. It would have saved most of the 2.74M, and no record shows that anybody tried.

---

# The account held against the days

The account is `episodes/12-07-container-rebuild.yaml`. Its course of the night is right, and so are the times and figures that I checked. Its faults lie in what it says about the time after, in one reason, and in what it leaves out.

**1. The part "open" is no longer true, and it is what a later reader acts on.** It says: "Both habits stayed, and no rule came of the loss on either." That held on 8 December. On 26 December a study took this very night as evidence against the ban on pushing (`process-engineering/commit-and-push-2026-12-26/REPORT.md`, 1.13; `527adb05-e782`). Since 28 December the skills say that whoever commits pushes at once, the skill writer too, that no brief says "do not push", and that the main tree is closed only while the gather merges (`211302d8-fcef`, `9507654c8f`). A reader of the account would take the two habits for today's practice, or propose a remedy that exists. The one who was there would miss the outcome of the loss.

**2. The reason given for the held push is not the reason of that night.** The account says that the merge stays local "so that no untested code goes out". The batch manual of 7 December gives other reasons: the gather needs a clean tree, and git refuses the batch's push if `origin/main` has moved ahead (`git show 45b0b4bff4:.claude/skills/coordinator/references/batch.md`, line 79). The study found that "untested code" came into the skill only with the rewriting of 25 December. The coordinator called the ban and that reason its own (`527adb05-e782`). The account so carries on a justification that has been taken back, and makes the ban look better founded than it was.

**3. The damage to the transcript backup is missing.** After the rebuild the session went on from a transcript that began at the last compaction. The first backup pass, at 23:54, put this short copy in the place of the full one on the branch. A month of talk seemed lost until 23 December. It was found in the commit before, `3888790576`, and the backup script now keeps the old copy itself (`9bb6f5c8-2bd7`, `f53f02f97a`). It was the third time, and the only time that nobody mended it by hand. The account speaks of the backup twice, for the journal and for the 45 minutes without a copy, but not of this. It is the longest-lasting damage of the night.

**4. What else the new machine lacked is missing.** After `setup.sh` it was still a shallow clone without matplotlib, and that stopped the revival page five hours later (`b2b2d457-3a40`, `99abda23-38d0`). It had a newer JDK, so timings before and after the rebuild are not alike (`reviews/batch-38b-review.md`, Part 1, finding 6). The trust flag of the repository was not set, and the curator had it set (`d70d9b00-1b2f`, `74ee5025-6fc2`). The skill's part on a lost container names none of these four today. So this is what the account could teach beyond the skill. As it stands, it says that the setup script restores the machine, and the next reader would believe that it is then complete.

**5. The curator is almost absent.** The account mentions them only for the words that they had approved. Left out are:

- the question "Compaction now?" and the wait for a safe moment, which the rebuild ended (`39f5c618-8679`, `56e54874-3e74`);
- the order for the count, for "sloppy Anthropic engineering that killed the run", given on the way to bed (`c68a9939-5655`). The account says only "a report of that night".

These two places are how somebody who was there would know the night again. The order also explains why there is a count, and why the report separates the platform's part from the project's.

**6. The second stop is told only as a cost.** At 02:26 the machine restarted and kept its disk. The run was resumed within a minute and a half, and all ten finished results came from the journal. Set beside 23:35 this is the most useful lesson for the next case: look first whether the disk and the journal are there, then resume or launch anew. The account has both halves, and does not put them together.

**7. The 4.2M is not taken apart.** The account gives 393K for the project's habits and says "The rest was the run itself". The largest part, 2.74M, went to repeating rungs, skeptics and a judge whose work was safe on GitHub, only because the journal was gone. Pushing more would not have saved it. A reader could conclude that the two habits were the main cost, when the work redone because of them was about a tenth of it.

**8. One source does not carry its sentence.** For the check-ins that survived the rebuild, "worked" cites `8e52c5df-d5b2`. That message is from 18:21, five hours before the rebuild, and speaks of a /clear. The source is the cost report, "What the platform did".

**What it has that is not of these days' matter:** nothing that disturbs. The paragraph on the workers who pushed to branches of their own on 8 December belongs to the next batch, but it shows how to go on during a closed tree.

**What it has better than my page:**

- It explains why the relaunch with the same arguments worked: each role looks first for its pushed branch.
- It gives the measured delay to the gate and review, 3 hours 36 minutes, where the report had projected 4 hours 15.
- It sets the takeover beside the first time: 1 h 23 min and 2.13M against 3 h 52 min and 3.65M.
- It noticed that the task for redoing the lost changes again said "do not push". I had missed that.
- It explains the terms (rung, skeptic, check-in, boot note) in passing, so that a stranger can follow it.

## The three things

**Would somebody who was there find the days again?** Mostly. The rebuild, the losses, the stale branch, the relaunch and the count are there in the right order. The curator's evening, the wish to compact and the anger at the platform are not, and neither is what the night led to.

**What would somebody with the like work before them do differently because of it?** They would push all three names, keep nothing on one machine, and relaunch over the pushed branches without fear. That is good, but the skills already say it. They would not learn to look for the shallow clone, the missing library and the other JDK. They would not learn to choose between resume and relaunch by the journal. And they would think that the two habits still stand.

**Grade: 3.** It is sound and readable. It needs a new "open", the right reason in "why", and the points 3 to 6.

**What in its build brought this about.** The account stops at the end of its days, yet its field "open" speaks as if of today, and nobody held it against what came later. The reason in "why" seems to come from the skill's text of 25 to 28 December, not from the text of the night. The fields "wrong, why, done, worked" ask for faults and remedies, so there is no place for what the curator asked and why. The main sources are the coordinator's own messages of that night and the cost report, which was written at 00:41. What showed only later, such as the machine's gaps and the cut transcript, is in neither. The review of the batch is listed, but only its costs and the skeptic's find were used, not its finding on the JDK.
