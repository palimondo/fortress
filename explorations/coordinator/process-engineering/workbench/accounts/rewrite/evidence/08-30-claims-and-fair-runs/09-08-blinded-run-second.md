# The blinded Fable run, 8 September 2026: the days, then the account

## The days, before the account was opened

**What brought it up.** ChatGPT 6 Astra had written a microGPT in Fortress on its own branch, kept by its brief from our solution. At 15:43 the curator asked how Fable would best do the task once more with all it had learned, and forbade starting (30cc8dbf-6879). The coordinator split the goal in two (bc830393-55f2): A, a blinded Fable run with a brief parallel to Astra's, and B, the best possible program with every lesson. It advised A first. The curator agreed, waived the review of the brief, asked that the environment be warmed up first, and kept the five method elements for B (8ebd03e4-fee4).

**Four attempts to start it.**

1. At 15:58 the coordinator reported the run "live" (9a3bb0c6-68d0). It was an Opus worker in a worktree. The curator asked whether that worker could launch workers of its own (fcff0846-b45f). It could not, so it was stopped, and the branch `blinded-fable` was made without `explorations/`, `research/` and `CLAUDE.md` (49dc87d3-6321, 04f06924-8cb8).
2. The curator ordered Fable 5.1, an HTML presentation, and a transcript backup like ours (46646ca3-44bc). The coordinator launched a cloud session itself. The curator stopped it, because they meant to start it themselves and did not know whether transcripts would be kept (e6b05f00-3c8f, 6bf16762-75ae).
3. The coordinator then explained the choice (884c7761-4ca3, 30f48d47-a04f): a subagent here costs nothing and its transcript is kept, but it cannot delegate; a cloud session can, but needs setup and a backup of its own. It recommended the subagent. The curator leaned to the cloud session and wanted to talk it through first (cbc65276-a568).
4. What was built (5ddcf219-630d): `experiment/setup.sh` in five stages that print START, OK or FAIL; an orphan branch `transcripts-blinded`; a Stop hook; and a brief whose first turn is setup only, then stop and wait. Two of the curator's objections shaped it. The run must never think about backups, so no manual backup at milestones (437d4c1d-6cc6). And a script that hangs unseen for half an hour is not acceptable (5f5d4ecb-f3fd).

**The start.** The curator started the session at 16:43 (3a1bd0e7-1b31). The render stage failed, because Emacs was missing from the package list (f542c41a-3b51). The script had been "tested green" only in our container, where Emacs had been installed since August. The session repaired nothing and reported, as its brief said. It also asked which branch to push to, since the cloud had given it `claude/worker-brief-fable-vnnuv8`. The curator asked the coordinator before answering (ff09b386-3ebf), got both fixes (b09639c6-bb68), and gave the go-ahead at 16:55 (52ee15f8-0f54). Two snapshots on the transcript branch, one from the script and one from the hook, were the proof that the backup worked. The curator then told the coordinator not to watch the run (c6cc2970-d6f1.2).

**The run.** It took about 80 minutes after the go-ahead, in one context with no workers, though the brief allowed them. It pinned the Python and rendered candidate notations before writing the program. It then made three complete programs, each passing the same 52 checks on the real model of 4,192 parameters, an article in HTML, 39 probes and a table of 15 gaps (02130995-14d5; `explorations/process-records/06-blinded-fable.md`).

**The reviews.** Both were done by Fable workers in two phases: the work judged alone and written down first, the comparison after.

- Astra against our page had been ordered at 16:07 and was lost in the interruption, until the curator asked at 16:56 (291399e2-c7ce, 64db694d-eda2). Result (072f2733-e928): ours has the better notation, Astra the better checks, and our ledger was wrong to call `rows[i][j]` a design limit. The curator could not follow that paragraph (b2398b2d-f55c).
- The blinded run against Astra was ordered at 18:21, with the order not to read its transcripts (d39b3be9-12f8). Result (abc04f91-d8b9): the blinded run wins 7 pairs, loses 2, ties 3; 162 core lines against 181. Astra's two wins are one device, a tight `/` that is set as a stacked fraction.

**What nobody said then.** The reviewer counted the HTML article as a departure from the brief. The copy of the brief on main still asked for Markdown; the change to HTML was made only on `blinded-fable` (39f1a985dc). So a finding stands in the review that is wrong.

**What came of it.** The curator asked what else the runs had left, and whether the missing workers were our omission (fc0ac720-7f15). They were not: the brief allowed them (fed8f302-068a). Astra's evidence was imported (81c1687790). A note was added that both runs had the same order to keep runs short and none about model size, so Astra's model of 228 parameters was its own choice (e10747b2-4411, 46e0a1e9-cec4). Three gap lists became one ledger of 83 rows (b206501a-5b21). That night the same session and branch were reused for Run B (9fac65a3-f0da, 704aacc9-d521), and the curator took the blinded run's process, without recording duties, as the pattern for its brief (b2631f51-e6e8).

---

## The account, held against the days

Read: `tmp/rewrite/account/09-08-blinded-run.yaml`. I checked its times, counts, commits, workers and file names against the talk, git, both briefs and the reviews. They hold, except where noted here.

### What is wrong or too strong

1. **"Largely word for word. Only what the other machine requires is changed, and the form of the article" (method, 1) claims more sameness than there was.** I compared the two briefs (`explorations/astra/WORKER_BRIEF_DRAFT.md`, and `experiment/WORKER_BRIEF_FABLE.md` at 49eb9d9140). Three more differences are not forced by the machine:
   - The blinded brief says that the run may execute Karpathy's Python itself to derive its checks. Astra's gives this to "a separate fresh-context validator".
   - The blinded brief allows workers of any model and number. Astra's only mentions delegates in passing.
   - Astra's list of permitted sources names `Papers/`. The blinded one does not, though the folder was in the checkout.

   The first touches the main finding on correctness. The note in the review, that the difference in checking is "one of decision and not of instruction", was made about run length and model size, and holds for those. For how the reference numbers were to be made, the instructions did differ. Nobody said so then. The account passes the note on without this limit, and a reader who plans the next comparison would take these two briefs for a clean pair.

2. **The title gives one reason for both stops: "two launches stopped before the conditions were equal".** That is true of the first. The second could already delegate and ran on Fable 5.1. It was stopped because the curator wanted to start it themselves and to be sure of the transcripts (e6b05f00-3c8f). The course tells this rightly, so only a reader of the title is misled.

3. **"Better in 7 of 12 formulas" is loose.** The twelve rows of the review are blocks of the program. Two of the seven that the blinded run won are the differentiation engine and the containers, which have no formula in a paper. "Blocks" would be right, in the title and in the course. This is small.

### What it lacks

1. **What the days led to.** The outcome stops at the import and the reviews. Two things are missing:
   - The gaps of all three programs were merged on the same evening into one ledger of 83 rows (b9c8ee33e5, b206501a-5b21). The account says that the notes "were enough to take over what it had learned", but not where it went.
   - In the same night the curator had the same session, branch and setup script taken up again for Run B, against the coordinator's advice to start fresh (31e885e6-4a9b, 9fac65a3-f0da, 704aacc9-d521). They also named the blinded run's process as the pattern: "if we didn't have it in the blinded run, let's not bother here. That was a good process" (b2631f51-e6e8). That is the curator's own judgement of this arrangement, and the most useful sentence for somebody who writes the next brief.

   If other accounts tell these, one line with a pointer is enough.

2. **The lesson of the failed setup is told as an event only.** The course says that the script had passed where the packages were long installed. The method, which a reader will copy, lists the script without adding that it has to be tried on a machine that has nothing. The coordinator had reported "all five stages tested green" (5ddcf219-630d), and it was the curator who met the failure.

3. **That the hook saves nothing during a long turn came up again.** The account has the fact, under what is open. It could add that on 14 September, in Run C, the curator worked out the same and the coordinator confirmed it (0762de69-4c0b, b1536630-1148). So it is a known property of this backup, and no longer an open matter. At the time the coordinator had even named missing snapshots as the signal to step in (f81a0558-a74b), which could not have worked.

### What it has better than my page

- The gap in the transcript backup. The branch `transcripts-blinded` has no snapshot between 16:53:42 and 18:17:51. I had written that the backup was proved, and had not seen that it was idle for the whole experiment.
- The method in six numbered points. Somebody could set up the next blinded run from them. Mine has the events, but no arrangement to copy.
- How the run worked: reference numbers and typeset samples first, ten programs for one Σ, one set of checks for each new design, with the times.
- That the reviewer was the same model as the run that it judged, and that Astra had been restarted every few hours.
- It found the wrong finding about HTML as I did, and gives the cause exactly. The reviewer's brief does name the copy in the main tree.

Nothing in it belongs to other days. It leaves out the talk about matrix-level differentiation, the compiler and the page correction, which ran between the messages of this topic, and rightly so.

### The three things

**Would somebody who was there find the days again?** Yes. The two stopped launches, the talk about here or there, the refusal of backups by the model, the missing Emacs, the lost order for the Astra review and the question of equal instructions are all there, in their order and with the right reasons. They would miss the evening, in which the run became the pattern for the next one.

**What would somebody with the like work do differently because of it?** They would use a session that can delegate, remove the earlier work from the checkout instead of only forbidding it, and make the first turn setup only. They would prove the backup from outside the model, and have the reviewer judge one work before opening the other. They would also send the reviewer to the brief that was really used. They would not learn from it to compare the two briefs line by line, nor to try the setup script on an empty machine, unless they draw that from the story themselves.

**Grade: 4.** It is reliable and useful. It needs the correction on how equal the briefs were, and two or three sentences on what followed.

**What in its build brought the shortcomings about.** The method describes "how the conditions stood in the end", so it is a list of what was right, and what went wrong on the way stays in the course without becoming a rule. The claim about the briefs rests on what the coordinator said of its own brief (its source is 4ddd38dd-87e7.2), and not on the two texts side by side. And the episode was cut at the reviews, so what the curator made of the run a few hours later falls outside it.
