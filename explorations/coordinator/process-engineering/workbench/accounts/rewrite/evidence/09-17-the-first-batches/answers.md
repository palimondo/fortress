<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 09-17-the-first-batches

## 09-17-batch-design-not-run

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/09-17-batch-design-not-run.yaml`, and `episode.py` calls it sound. It has some 1,380 words, so it still has to be cut. Nothing is committed.

**What changed against the old account**
- It covers 17 September only and follows the order of the evening: record, two launches, search for the cause, check of the scripts, three questions about the design.
- It now says that the coordinator called the batch ready although the script was still to be written.
- The three questions and their answers (commit 2ab1d6d8df) are new. One of them kept the ban on commits by workers.
- The promises are now the four that were made. The old account named three and left out the one about moving a step out of the script. The new one adds that they stood only in the talk.
- Two errors are corrected: the curator's interruption stopped the first worker, not the coordinator. The gap in the skeptics' part stayed open because a running script can't be changed, not because the skeptics were already running.
- The old account blamed the loss of the agents' work on the split into two scripts. That is gone, since the loss lies after these days and had other causes.

**What I left out that somebody may still look for**
- The run of 18 September, with the script in the repository and the launch in five steps.
- The invented "last night" and "this morning", and how the curator can see the context's size on the phone.
- The IDs of the two workers launched by hand. The store of workers doesn't have them; their transcripts are on `origin/transcripts`: a9244270d61ed0191 (first rung worker) and a6068e9fcc5f16e17 (check of the scripts).

**For `later.yaml`**
- 2026-09-18: The session had died with its container, and the work of four agents was lost. It lay uncommitted, and the backup did not reach transcripts of workflow agents. The run could not be resumed from another session: 83b0cf54-8c67, 9c544ac1-de1f.
- 2026-09-18: The ban on commits was turned round. Workers commit and push to `wip/` branches, and all stages stand in one script in the repository: ccc32edc-9e50, b1263b52-7e1f, 41cfb4dc-a893, commit aebca84cf8.
- 2026-09-18: The measurement still owed was made: two agents run at once. Commit aebca84cf8.
- 2026-09-19: The batch landed with a green gate, and ten defects left unrepaired were reported to the curator: 0a5f65ad-66ee, commit 66c016c80f.

The cut: fits

**cut.** The account has 1,076 words now, down from 1,417, and `episode.py` calls it sound.
Given up, and I would have liked to keep: how long the rungs took (31 and 63 minutes), the two smaller decisions on the design (when `ant testSystem` may be left out, four rungs before the measurement), what the two defects were, and which two exceptions came back as faults.
Mended from the reader's report: the account now says that neither of the coordinator's answers mentions the gap in the record, and that the changes were neither committed nor pushed.
Not taken over: the loss of the work and the landing on 19 September, since they lie after these days and are in my notes for `later.yaml`, and the curator's words, which the brief leaves out.

## 09-17-climb-targets-by-count

**anew.** That failed background command was only my slow lookup of message points. I had already got the same points another way, so the account doesn't depend on it, and `episode.py` still calls the file sound. Nothing is left to do here.

**cut.** The account is cut from 1,548 to about 1,110 words, and `episode.py` calls it sound.
Mended from the reader's report: where the 22 passes came from, the judgement on the count of uses, the exported variable in batch 2, and the plan that already put sizes and arrays first.
I kept the pointer to `09-17-one-gate-per-batch`, since a new account under that name is planned in the cuts.
I gave up with regret: that none of the five files stopping on `Char` contains it, why `Maybe` freed no test, the sorting step of the recount, and that the 18 files are only compiled and never run.

## 09-17-lost-container

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/09-17-lost-container.yaml`. `episode.py` calls it sound, and nothing is committed. It is over the brief's length, at some 1,450 words, and is still to be cut.

**What changed against the old accounts**
- The days are told in order: the loss, the curator's objection that led to the gap in the backup, the repair of the backup first, the move to `main`, the manual, and the check before the compaction.
- The old account gave it as fact that `claude/worker-brief-fable-vnnuv8` is the branch the platform clones. It is now the coordinator's assumption. Nobody asked which branch the platform had missed, and the old session's working branch was still on GitHub that morning.
- The split script no longer counts as a cause of the loss. The work was lost because it was neither committed nor in the backup.
- New is why nothing was saved after 20:31: the coordinator's turn had ended and no other followed. The commit of the manual says instead that the session sat in one long turn.
- The test of the backup is told as it was run, with the size limit set down to 4,000 bytes. The token figure is now 956,000, for all five agents.

**Left out, though somebody may look for it**
- The rules for the `wip/` branches, the single script, the restart at 23:22 and the review's figures (20 minutes, 2.5 percent). They belong to `09-18-repair-batch-script`; only the curator's request and the answer are named here.
- The first fault of the backup (pushes refused since 14 September, the 60 snapshots, 21 GiB of loose objects). It belongs to `09-17-transcript-backup`.
- That the agents of the climb of 17 September are not in the backup either (5e00ff73-1a6e, 19 September). The account says only that no workflow agent had ever been saved.

**For `later.yaml`**
- 2026-09-27: after a restart a workflow run is resumed, not started anew, once an agent has finished; the manual was corrected (`3ae7c4d840`).
- 2026-09-29: each pass of the backup writes a line to a log, from which a failed push can be seen (`74ecbba76e`).
- 2026-10-08: the second container was lost in the same way. The platform clones the branch from which the session was created, here `blinded-fable`. That branch had been deleted on 2 October, while the notes named `claude/worker-brief-fable-vnnuv8` (f44798e0-eec9, 42474533-ddf0; the correction is in `b07cc09cf8`).

The cut: fits; the commits on `wip/` branches and the restart of 18 September rightly stand in `09-18-repair-batch-script`, and nothing is missing here.

**cut.** 1,105 words now (from 1,452), by the same count; the file is sound by `episode.py`.
Mended from the report: a run can't be resumed from another session, why the commits were forbidden, the order around `STATE.md`, and a sentence on the restart that tested the new branches.
Given up, though I'd have liked to keep it: the steps for finding out what a lost container left (they stand in the manual), the 956,000 tokens, the times of the repair and the waiting commands, and the old talk laid out as a folder.
Left out on purpose, as it looks beyond the days: that the guarded branch was the wrong one (8 October), which is in my list for `later.yaml`.

## 09-17-one-gate-per-batch

**anew.** The new account is written in `/home/user/fortress/tmp/rewrite/episodes/09-17-one-gate-per-batch.yaml`, and `episode.py` calls it sound. It is longer than the 1,000 words, as the brief allows for now.

**What changed against the old account**
- It tells the days in order: measurement, plan, attack, the curator's rulings, the two batches, the replay.
- It adds the curator's ruling that one gate per batch fits the standing test order.
- The curator's question about running fewer tests now has its answer, the rule for leaving out `ant testSystem`.
- It gives the reason for the length of a batch: the refused rung's chain, and the last stages that follow each other.
- It corrects what a rung runs: the programs that the missing name had blocked, not "what the change can affect".
- The "no red suite" claim now covers only the climb. An earlier attempt at rung 1 had gone red.
- New are the lost starts, the `wip/` branches, the judge, and the finding that a common prompt start does not share the cache.
- My page said that a message of the curator's had killed batch 1. The account of the interrupt disproves this, so the new text says only that the start broke off.

**What I left out that somebody may look for**
- That the workflow tool could run agents in parallel, and the climb's script simply did not.
- The numbers of tool calls for each rung (478 against 205).
- The fall of the gate's share from 25 percent; only the 5 percent stands there.

**For `later.yaml`, all on 2026-09-20**
- Climb batch 2 was launched by 05:30 (dc83dfd1-f5cd, e8059a7654) and its landing was reported at 10:49 (b1adf835-91ba, 28f3f308a5, 69b6dd1d55). It was the first batch with the gate beside the review.
- The review of its merged change led to a judge and a repair (fd6ad55c6f, a27e27ef0f).
- Its first gate was red by a false alarm. The new comparison of test counts looked at each shard of `testSystem` and not at their sum (a3dcd1a5b8, repaired in c766f6cc5a).

The cut: fits

**cut.** The account now has 1,176 words in its fields of text, down from 2,086, and `episode.py` calls it sound.
The reader's points 1 to 4 are mended, and the order to restart the cache probe and the two waiting rungs; batch 1's first start is put down to an interrupt, not to a message of the curator's, since the days' record disproves that.
I gave up the finding that a common prompt start does not share the cache, and why four rungs stayed in a batch although only two agents run at once.
Also gone: how the repair batch's 85 extra minutes divide, the 417 repeated lookups, and the exact conditions for leaving out `ant testSystem`, which the account now only points to.

## 09-17-rungs-against-the-specification

**anew.** The new account is written and `episode.py` calls it sound. It has about 1,700 words, so it still needs the cut. I committed nothing.

**What changed against the old account**
- It is told in the order of time: the curator's question, the three corrections of the skeptic's rule, the reviews, the cause, the new brief, its check, batch 1.
- New is how the four lines worked in batch 1. They caught false citations, also in the coordinator's own record. They did not make a worker look beyond the brief, and they did not stay four lines.
- New is that the seven choices were reported to the curator in a form they could not judge.
- The rule for a silent specification now has its limit, the decisions reserved for the curator.
- Also new: the price (235 minutes against about 150), what the fault of rungs 6 and 7 was, the coordinator's false report on rung 7, and the ladder's criterion.

**Left out, though somebody may look for it**
- The share of calls in percent (0.4 and 5.9); the counts stand there.
- How many citations had been opened at the cited line (none of 3 in the climb, 18 of 20 in the repair batch).
- That rungs 2 and 4 wrote wrong reasons into the library. The old account did not have this either; it stands in the two reviews.

**For `later.yaml`**
- 2026-09-21, `b82a03276d`: the curator decided row 330, `floor` and `ceiling` on floats: they return the unbounded integer. Today's P-68 says that the two return the float type and only the brackets, `round` and `truncate` the integer. I did not find the day of that change.
- 2026-09-27, `f1a87c0f3c`: the review against three standards was used again, for batch 3. Reviews of batches 3.5 and 4, 5 and 6 entered the tree on the same day (`91ded27eda`, `adefdaf3ff`, `fd9ac41c75`).
- 2026-11-08, `69427e9422`: P-173 and P-174 settle the type of numerals, which stood open here.

The cut: fits. The seven choices of batch 1 also stand in `09-19-decisions-without-a-yes`, which rightly tells how they went on; the launch of the repair batch is in `09-17-batch-design-not-run`, and the missing tests are in `09-19-defects-without-a-test`.

**cut.** The account now has 1,141 words, is sound by `episode.py`, and is not committed; I stopped a little above 1,000 because the next cut would have broken the steps apart.
I mended the reader's points 1 to 5: each deviation gets its own line, the skeptic's programs and the unread "reference" are in, and so are the rule on how decisions are put and the wrong reasons left in the library.
I gave up, with regret, the one-thread gate as the second reason why rung 3 went unseen, and the count of 22 named decisions.
Also gone are the full list of review verdicts, the corrected report on rung 7, `floor` and `ceiling` as the doubtful case, and the open question on the type of untyped literals.

## 09-17-transcript-backup

**anew.** The new account is written in `/home/user/fortress/tmp/rewrite/episodes/09-17-transcript-backup.yaml`, and `episode.py` calls it sound. Its text fields come to about 1,200 words, so it still has to be cut.

**What changed against the old account**
- **Scope:** it covers 17 September only and follows the order of the day. Each question of the curator's stands where it set off the next step.
- **The refused branch:** the way out is now there, as a `method` in five steps. The old account left it out.
- **The full disk:** it is now in the title. The course says why the packing waited for the end of the climb and what it freed.
- **The lost worktree:** the account now says how it happened. One command listed the worktrees and removed them in the same call. I read that command in the raw transcript.
- **The 8 MiB parts:** the offer and the curator's refusal are in.
- **What was not tested:** the packing in the hook was seen that day only below its threshold.

**What I left out that somebody may still look for**
- All of 18 September:
  - the workflow agents whose transcripts were never saved, how that was proved, and the test on a made-up folder;
  - the separate copies of the scripts on each backup branch, and the copy on `main`;
  - the check-in every 30 minutes that triggers a backup.
- That the transcripts of the climb's own agents are missing from the backup. Nobody knew it on the 17th.

**For `later.yaml`**
- **18 September, workflow agents:** the backup had never taken their transcripts (9c544ac1-de1f). `264d19c890` mended this and brought the parts and the packing to `transcripts-blinded`. The branch `transcripts` still holds no transcript of a workflow agent.
- **18 September, the other container:** the coordinator had supposed that its backup stopped because of the same size limit. That does not fit: its backup was working, and its largest live transcript was 37.9 MB (83b0cf54-8c67).
- **18 September, the promised line in FACTS:** it came with `172ddabf17`, together with `coordinator/remote-container.md`.
- **29 September, the silent push:** from `74ecbba76e` at the latest, `backup.sh` writes `push=ok` or `push=failed` into `.backup.log`.

The cut: the part on 17 September fits as one episode. The second fault, of 18 September, belongs elsewhere: it stands in full only in `09-14-transcript-backup-silent.yaml`, and the old `09-17-lost-container.yaml` gives it half a sentence. It needs an account of its own or a place in the one on the lost container before the old file goes.

**cut.** The fields of text now have about 1,060 words (1,250 before), and `episode.py` calls the file sound. Mended: the wrong guess about the other container's branch, the denied push, the inferred cause, the source for the removed worktree, and the title.
Given up with regret: the second hook at a missing path in the project's settings, the exact times, and the README that describes the parts.
Left out because it is later than the day: how the points under `open` were settled. The reader also names a fault in the packing line, for `later.yaml`: until 29 September the background `git gc` held the backup's lock, so snapshots were skipped in silence; the repaired form ends in `gc --auto 9>&-` (`coordinator/remote-container.md`).

## 09-18-repair-batch-script

**anew.** The new account is written and `episode.py` calls it sound: `/home/user/fortress/tmp/rewrite/episodes/09-18-repair-batch-script.yaml`. Its text runs to about 2,000 words, twice the target, so the cut is still to come.

**What changed against the old accounts**
- The evening of 18 September is told as one conversation: model, branches, trial, place of the script, launch steps. The night and batch 1 follow from it.
- New in it:
  - why the run was not resumed after the restart;
  - batch 1's death at 07:46 and the false "healthy" at 07:50;
  - the review that ran beside batch 1;
  - what the script let slip: two recommended ledger rows, a compiler fault, and the ignored `.out` files;
  - the script made general on the evening of the 19th.
- The judge's real size now stands against the coordinator's estimate: 42 and 36 calls, 215,000 and 194,000 tokens, against a handful of calls and 40,000 tokens.
- Two statements about the judge are corrected:
  - The coordinator was already on Fable on the 18th, not about to be.
  - On rung N the remedy was the skeptic's own. The judge confirmed it and showed why a repair in the Java function alone would not do.

**What of theirs I left out that somebody may still look for**
- From `09-17-lost-container`: why the container could not come back, the move into another container, the mended transcript backup, the mirrored container branch, and the manual `remote-container.md` with the curator's word that it should not weigh on each session.
- From `09-17-batch-design-not-run`: the two wrong launches of 17 September, the coordinator's two explanations, the audit of script against design, and its three checks.
- From `09-18-judge-on-fable`: nothing of weight.

**For `later.yaml`**
- 2026-09-20: in batch 2 the judge was called for the first time for a blocking review and for a red gate (commits `fd6ad55c6f`, `a3dcd1a5b8`, repairs `a27e27ef0f`, `c766f6cc5a`).
- 2026-09-26: two workers found that stopping a turn kills what runs in the background and that a message does not. The coordinator took back what it had told the curator on 19 September (1676b025-f17b, 1fd3a11f-2ac2).
- By 2026-10-13: FACTS held that a stopped run is resumed with `resumeFromRunId`, not relaunched (F-201 in `FACTS-history.md`, commit `a74f5a2b7`). I did not look for the day on which this was found.
- By 2026-12-28: a judge's first ruling runs on Opus and only a second one on Fable (head of `climb-batch-workflow.js` and `climb-batch-workflow.md`, as of `6cdd427fed`). I did not look for the day of this change either.

The cut: fits. The parts of the two 17 September accounts about that day rightly stay with their own topics. The death of batch 1 takes only a few sentences here. Its cause and the dispute about the curator's message stand in `09-19-batch-killed-by-an-interrupt`. The order of workers and skeptics and the gate beside the review stand in `09-17-one-gate-per-batch`.

**cut.** The account is cut and `episode.py` calls it sound: 1,121 words in the fields of text, down from 1,996.
Mended after the reader: the dispute over the curator's message and the times that disprove it, the record's wrong rule on resuming, the rejected reordering of workers and skeptics, and why the 30-minute check also saves transcripts.
I kept to the days, so the rule found on 26 September (stopping a turn kills a run, a message does not) is not in it and belongs in `later.yaml`.
Given up with regret: what the judge added beyond choosing a side (22 places repaired, the missed passage, the reasoning on rung N), and the finding that agents do not share the prompt cache for a common opening text.
Also gone: the cited `.out` files that git ignored, the compiler fault that reached no ledger row, and why no Fable agent runs before each edit.

## 09-19-batch-killed-by-an-interrupt

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/09-19-batch-killed-by-an-interrupt.yaml`. `episode.py` calls it sound. At about 1,300 words of text it is still to be cut. Nothing is committed.

**What changed against the old account**
- It tells the morning in order, including:
  - how the death was discovered, and what the second start's checks found;
  - the curator's question at the still card on the phone;
  - the compaction during the run.
- A third false "nothing wrong" is added, at 08:20. So are three reports in passing, at 10:08, 10:16 and 10:27, that named skeptics as running who had already finished.
- The sign of life is corrected. The count of Java processes was zero for the dead run, and also twice while the run was alive, so a count of zero proves no death. The new field `test` holds what each sign showed.
- It gives two messages of that same morning (09:22:00 and 09:31:46) that were sent before a turn had fully closed and did the run no harm.
- "A workflow is bound to the coordinator's turn" no longer stands as a lasting truth. What FACTS said is told in the past tense.

**What I left out that somebody may still look for**
- How the compaction was searched for, and the boot after it: `09-19-own-reading`.
- The order of workers and skeptics, and the replay that showed no gain: `09-17-one-gate-per-batch`.
- The results of the repair batch's review: `09-18-repair-batch-script`.
- What the four rungs decided about the language: only in the landing report, `3b6e5bbd-0962`.

**For `later.yaml`**
- 2026-09-20: the message as the cause went into POSITIONS (`238a61fc89`). The curator set a countdown timer so as not to write during a check (`701065ba-0458`, `a673bfa1-2638`).
- 2026-09-26: batch 5 died the same way at 12:07:47, and a message was blamed again (`d54f4d42-b397`). The curator named the phone's stop button (`3d965ed9-7fe8`, `bbf20ebd-f868`).
- 2026-09-26: two workers then settled it from the transcripts (`1676b025-f17b`, `1fd3a11f-2ac2`, commit `cd99b80e70`, `coordinator/interrupt-archaeology/judgement.md`):
  - Four interrupts had killed all seven agents alive, directly started workers included.
  - Eleven messages and five compactions had killed none.
  - For 19 September the stop button is not proven.
- 2026-09-27: a resume brought back three finished agents, and the rule "never resumed" was rewritten (`ce846a5cb8`, `aeed3a65fd`, `coordinator/resume-rule-archaeology.md`).
- Since 2026-12-10: workers in the background went on through an interrupt in all 25 cases. I have this only from the coordinator skill's `references/delegating.md`, "Interrupts and process stops", and did not check the count.

The cut: fits. The compaction during the run stands at length in `09-19-own-reading` and only as one paragraph here. `09-18-repair-batch-script` also tells this death in one paragraph, which agrees with this account.

**cut.** The account now has 1,099 words, down from 1,351, and `episode.py` calls it sound. I stopped somewhat above 1,000, since any further cut would have taken a step that leads to the next.
From the reader I took the comparison of times as a second point in `test`, the slip about N's repair, and a wording of `open` that holds only for the end of that day.
The answers of 26 and 27 September stay out, because nothing may look beyond the days. They are in my earlier message for `later.yaml`, and this account needs them there, since all three open questions were answered.
I would have liked to keep the place in the compiler that M's first worker missed because its brief named too few folders, and the 42 minutes that F's finished rung waited for its skeptic, which `09-17-one-gate-per-batch` tells.

## 09-19-defects-without-a-test

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/09-19-defects-without-a-test.yaml`. `episode.py` calls it sound; it only asks about the length, about 1,800 words, which I left for the cut.

**What changed against the old account**
- It now tells the day in order: the curator's morning question about threads, the count, the four proposals, the attack, three attempts at relaying the result, and the go that was given unread.
- **Added from the review:** the time of batch 1 went into the serial last stages, so the gate now runs beside the review, and the longest rung starts first.
- **Added on sequence:** the reviewer objected that `Maybe` and `floor`/`ceiling` should be decided before tests pin them. Both then went through as a default.
- **Added from the curator:** the doubt about logs is now theirs, and so is the ruling that microGPT is compiled but never run in the gate.
- **Corrected:** only the compiler's tests took their thread count from the shell. No trial of the four-thread run is on record for that day. The attack took 18 minutes, not 19.

**What I left out that somebody may still look for**
- That the brief asked skeptics for programs and corrections, and nobody for an assertion.
- That 77 of the 130 trial programs were by skeptics.
- The name of the test that could not fail at one thread, `AtomicTopLevelVar`. On the unrepaired code it kept 34,104 of 40,000 updates at four threads.

**About later days, for `later.yaml`**
- **2026-09-20:** batch 2 was the first to use the new checks. The four-thread runs passed 39 of 39, and the ladder comparison showed no differences (`69b6dd1d55`).
- **2026-09-20:** the comparison of test counts turned that gate red on a false alarm. It had compared the four interpreter shards one by one, and now compares their sum (`a3dcd1a5b8`, `c766f6cc5a`).
- **2026-09-20:** the defaults on `Maybe` and `floor`/`ceiling` went onto the list of decisions taken without the curator (`fa8414d693`).
- **2026-09-21:** the curator decided both. `floor` and `ceiling` return the unbounded integer (`b82a03276d`). `Maybe` keeps the team's spelling `Nothing[\T\]`, with the landed block approved until the switch to one library (`136a05e5b2`).
- **2026-09-27:** the 13 four-thread programs all test transactions, so they could not see the race of ledger row 417. A program of that shape was to join them (6b7286c1-ef94, 66746685-6e62).

The cut: fits. The replay of the new agent order also stands in `09-17-one-gate-per-batch.yaml`, and the unread go on `Maybe` and `floor` also stands in `09-19-decisions-without-a-yes.yaml`; each needs its sentence in both places.

**cut.** The account now has 1,156 words, down from 1,864, still somewhat over the 1,000; `episode.py` calls it sound.
From the reader's report I added the probe on `Maybe`, that `floor` stayed only a note in the ledger, the microGPT parts in the gate's list, and the repeated timeout. The false alarm in batch 2 and the reopening of `floor` lie after the day, so they stay out.
I would have liked to keep the curator's request to be led through the decisions in turn, and the 120 comparisons made by hand with the worker's sketch for a lasting one.
Also gone: starting the longest rung first, the green run at two threads, the reasons against four threads for the whole gate, and the reviewer's brief asking for disagreement.

## 09-19-git-check-hook

**anew.** The new account is written in `/home/user/fortress/tmp/rewrite/episodes/09-19-git-check-hook.yaml`. `episode.py` calls it sound and only asks about its length (9,236 characters). Nothing is committed.

**What changed against the old account**
- It follows the order of time, so the curator's request of 30 September stands beside the coordinator's answer to it.
- **New in it:**
  - the result that the curator never saw because of the dot (23 September);
  - what each forced turn costs;
  - the causes taken away from 24 to 29 September;
  - the wait for the end of an answer, which led to the question of 29 September;
  - the curator's correction of 12 October;
  - the explained refusals under Haiku on 17 and 18 October;
  - the permission rule that was named and not taken.
- **Put right:**
  - The rise in reminders no longer stands as a result of the silence.
  - On 19 October the curator asked for both hooks before anything was being built.
  - The push loop that covered unpushed work ended in the night after 29 September.
- No reminder came between an emptying by hand and the next restart. I checked this against the times in the transcripts.

**What I left out of the old account**
- The total of 779 reminders since 8 September. The account now has about 750 for its own days; my own count since 8 September is 782.
- The 31 reminders of 19 September, and that almost half of all reminders were about files unknown to git.
- That the process restarts about every 13 hours. It now says about twice a day.

**For `later.yaml`**
- 19 October to November: the last reminder came on 19 October at 22:08 UTC, before the switch (`02ac0fb152`). I found none after it in the transcripts of the coordinator's session, although the records of the turns' ends name the platform's script 781 times more up to November.
- 4 November: the coordinator said that no git reminder had reached it in that session, and that the dots then in the chat came from its own background pushes (0199b33a-fe4b).
- 31 December: the platform's script in the container is the empty one, with the original beside it, both written at 21:44 UTC.

The cut: fits. The transcript backup of 29 September, the refused pushes and the Haiku days have files of their own, and only what touches this hook is told here.

**cut.** The account now has 1,113 words in its fields of text, down from 1,439, and `episode.py` calls it sound.
I checked the reader's points in the sources and mended them: the four times the hook was right on 17 and 18 October, the misread "Not asked" of 12 October, the dots of 14 October, and the project hook that was already possible on 29 September.
I left out the reader's point 6, that no reminder came after 19 October, since it looks beyond the days; it belongs in `later.yaml`.
I gave up with regret the permission rule that nobody took up, the two causes removed on 30 September in place of switching the hook off, the one restart that the coordinator forgot to report, and the 114 reminders of 29 September.
