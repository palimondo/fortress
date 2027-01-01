<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 08-21-first-rules

## 08-21-test-run-time

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/08-21-test-run-time.yaml`, and `episode.py` calls it sound. Nothing is committed.

**What changed against the old account**
- It is told in order of time: the question, the findings, the proposal, one wipe, the side-by-side runs, the results, and the place in the clean series.
- The place in the series no longer reads as a refusal. The speedup became the last step before the first toolchain change, so all those steps had the short runs. Only a still earlier place was not taken.
- It says why the work came in two parts: the coordinator held back what reached into the original code, and the curator had meant all of it.
- New from the worker's report: a way to start each track with a full cache was proposed and not built.
- New from the commits: one line in `bin/fortress_classpath` was changed after the test run and only tried by hand. The run in the clean series included it.
- The 38 seconds won on testSystem are now held against all later steps (2:28 to 3:17), not against one run that still had seven failing tests.

**What I left out that somebody may still look for**
- The testFast run with 223 failures, repeated because its output had been cut off. It belongs to the move to JDK 25 (b2af9a27-a887, 6cf6bfe6-49ef).
- The worker who gathered all measured times (agent-ac5bc1d8). It is in `08-23-green-headline.yaml`.

**Two corrections to my page `08-21-test-run-time.md`, which I have not changed**
- It lists the remembered 25 minutes, the tests that "died early" and the suites never run as missing. `08-23-green-headline.yaml` tells all three, so that is no fault of the old account.
- It says the workers' transcripts are out of reach. They are on the branch `transcripts`, and I have now read those of the two workers the account names.

**For `later.yaml`**
- 2026-10-08, 5aca676c-57f0 (also eed7839b-035c): `FORTRESS_THREADS=1`, set on 21 August for the parts of testSystem (e0f550094e), was extended to testFast on 19 September. The coordinator then pointed out that tests on one thread can't show races, and recommended a measurement with more threads. I did not follow what came of it.

The cut: fits. The questions of 23 August about the 25 minutes, the failing tests and the suites never run stand in `08-23-green-headline.yaml` and belong there.

**cut.** The account has 1,071 words now (1,308 before) and is sound by `episode.py`; nothing is committed.
Mended after the reader: the outdated "since" and "still", the word "only" under `open`, what the proof on 21 August really showed, and two sentences on the 25 minutes that had been an estimate.
Given up, though I would have kept it: that the worker had warned why splitting testSystem would win little, the times of the single suites, and the commit's place as the tag for JDK 8.
Not taken from the reader: what changed on 8 October (4e0f344216), since it lies after these days and belongs in `later.yaml`.
The cut: fits; `testAll` and the suites never run, which the reader missed, stand in `08-23-green-headline.yaml`.

## 08-21-wall-of-text

**anew.** That was my own slow lookup finishing in the background. I had already got the same data a faster way, so nothing changes: the account in `/home/user/fortress/tmp/rewrite/episodes/08-21-wall-of-text.yaml` stands as reported.

**cut.** The account now has 1,096 words, down from 1,408, and `episode.py` calls it sound.
From the reader's report I took the release of the batch, the question that asked for a terse reply, and the softer finding on forgetting: it may have helped the third relapse.
I gave up most of the character counts, including the share of short reports among the last eleven.
I also gave up the explanation of the two Java levels, the coordinator's promise of no long prose unasked, and the exact words of the two unclear decisions.

## 08-22-builds-to-workers

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/08-22-builds-to-workers.yaml`, and `episode.py` calls it sound. It has some 2,000 words, so it still has to be cut to about half. Nothing is committed.

**What changed against the old account**
- It now tells how the second upgrade went from 21 to 23 August. The old account asked only whether delegation spares the coordinator's context.
- New at the start: the occasion (BCEL and the audit of the outsider's port), the worker who read the first upgrade for its lessons, and the move of the base to the team's own last commit.
- New in the course: a missing set of imports that the trial showed and the review had not, the place of the faster tests, and the three changes of the series while it grew, with the method for them.
- New at the end: the forgotten tags, the cut to 14 commits, and the rename and the push of the tags still open.
- Put right: the two workers were not taken for dead because the rule was forgotten, since both summaries held it. The refusals of the permission check gave no reason, so the account no longer states one. The refused forced push is added.

**What I left out that somebody may still look for**
- The detailed count of what filled the coordinator's context: 20 to 46K of its own writing, 14 to 32K of tool results, nine more compactions by 14:28. One paragraph remains.
- The 750K tokens that the workers took in and wrote, which I could not trace to a count.
- The raised limit of a million tokens and the open question whether a full context makes the model worse (15184110-dba4.3,4). The raised limit also stands in `08-21-rules-lost-to-compactions`, the question does not.

**About later days, for `later.yaml`**
- 2026-08-24: with some 740K tokens in the context, the curator had the coordinator write a brief by which a fresh context did the next piece of work (54395b4a-1c08.1,2, 16cf1d54-e1e2.1,5, commit 5f1f92ca58). This stood in the old account and is now in none that I read.
- 2026-09-23: the curator said that the clean series was never renamed to `main` (c209edf3-e064.1,4). On 2026-10-02 the curator pushed the eight tags (fb94990c-5aaa.1,6, commit 7266ed23c4). Both are already noted under `08-23-commit-messages` and belong to this episode too.
- The note of 2026-12-25 under this episode, on mistakes in a full context, no longer has anything here to attach to. It should move with the question of the context limit.

The cut: the old file fits this account as far as the upgrade goes, but its part on the context limit, with 24 August, belongs to an episode on the coordinator's context; `08-23-commit-messages` is the last stage of this same work and could be joined to it, while `08-23-green-headline`, `08-21-test-run-time`, `08-21-wall-of-text` and `08-21-rules-lost-to-compactions` rightly stand alone.

**cut.** The account now has 1,123 words instead of 2,036 and is sound by `episode.py`.
I mended the reader's points on the forgotten decisions and on the commit messages, and removed the reason for the late place of the faster tests. I did not add that the series never became `main`, since that is known only from later days.
Given up with regret: the audit of the port (34 real lines among 1,506 files), the "gaslight" mix-up over the history of one file, and the refused forced push.
Also given up: that the coordinator settled the two gaps before the next step, that long logs are read only at the end, and the coordinator's wrong explanation for its full context.

## 08-22-rules-lost-to-compactions

**anew.** That was the slow first lookup of the message points. I had already got the same list from a faster search, so the account and my report stand as they are.

**cut.** The account now has 1,131 words (from 1,719) and is sound by `episode.py`. I committed nothing.
Mended from the reader's report: only 19 of the 37 rules were marked, and the double work on one step is no longer claimed.
Given up, though I would have liked to keep it: the curator's reversed decision on the generated files, the sharing of pushes and checklist before the curator corrected it, and the hour at which one rule left the summaries.
Left out on purpose: the curator's sentences quoted for their weight, `protocol.md` being retired in October (beyond these days), and the two complaints of 22 August 07:21 and 23 August 22:24, which concern long replies and the form of a page.

## 08-23-commit-messages

**anew.** That was a leftover lookup of message points, which I had already done a faster way. It changes nothing: the new account in `/home/user/fortress/tmp/rewrite/episodes/08-23-commit-messages.yaml` stands as reported, and nothing of mine is still running.

**cut.** The account now has 1,112 words, about a hundred over the mark, and `episode.py` calls it sound.
From the reader's report I added the rule for joining commits, the question to ask first of each passage, and the four changed files; the sentence that was unfair about the 2018 port is gone.
I would have liked to keep three things: the single commits that the curator had put right in the morning, the 2018 port that was to be named nowhere, and the settled points written into the proposal so that no summary loses them.
Also gone are Steele's slides as the source of the operator arrows, and the coordinator's offer to undo the join or make one tag of the three.

## 08-23-green-headline

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/08-23-green-headline.yaml`. `episode.py` calls it sound. It has some 1,250 words, so it still needs the cut. I committed nothing.

**What changed against the old account**
- It is told in the order of the curator's questions: how long the runs take, what had been reported, and why `testAll` was never run. The third question had been one sentence under `worked`. It is now a step of its own, with a field `targets` on what the build file's test targets run.
- New: the coordinator's statement that everything after the first hours "genuinely was green" was false. 223 tests failed on 21 August. The old seven failed again in the trial of 22 August and in the third step of the clean series, three hours before the question. The coordinator's text called that step green.
- Corrected: the coordinator did not answer "from its own knowledge". It had read the baseline report, but not the talk, and the question was about the talk.
- New: the baseline report had listed most of the suites never run on 19 August, under "Not yet run". The message to the curator did not pass that on.
- New: the plain sentence of 00:24, "382 interpreter tests, 7 failures".
- New: what the second worker's brief took for granted, and the later failures that its report missed or did not weigh.

**What I left out that somebody may look for**
- The range of `testSystem`, 2:05 to 3:08. It no longer held a minute after it was given: step R3 took 3:17 (9e2406b3-ea22.1).
- The estimate of a build with both runs, against some 17 minutes in fact, and the nine minutes that the first worker needed.
- How the runs were made faster. That stands in `08-21-test-run-time`.

**For `later.yaml`**
- 2026-10-04: the curator asked whether `testSpecData` had ever been run (ccd6b7ca-28c2, ab1b16fc-894b). Its first whole run had 5 of 130 examples red, for one cause (10299acb-a8b5). It was put on record that it joins the gate at zero red (e47db290-3f72, commit 23863c1d6c). It is a step of the gate today (P-124).
- 2026-10-23: a probe ran the 52 demos of `DemoTests`. 30 reached their end and 22 failed, most of them at one timing line (258f1fec-1019, commit 025b140e8c). Today all 52 are kept running (P-79, F-283).
- I found no run of `testsyntax` as a whole on any later day. I searched the talk for its name, not every worker's transcript.

The cut: fits. The speed-up and the remembered 25 minutes are also told in `08-21-test-run-time`, which needs no more than the sentence it has.

**cut.** 1,075 words now, sound by `episode.py`, nothing committed.
I added the two further failed runs, 458 tests on JDK 11 and two after the change of the parallel library; both are in the talk. The estimate is now called a guess given while measured times were at hand.
Given up, though I would have liked to keep them: the plain line of 00:24, "382 interpreter tests, 7 failures"; the curator's question of 22 August about the seven; what the two library faults were; and that `testCruiseControl` runs more than the coordinator said.
What became of the suites in October stays out, since the account ends with its day. It stands in my last answer, for `later.yaml`.
