<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 10-02-the-leaner-batch

## 10-02-probe-p1

**anew.** I've written the new account to `/home/user/fortress/tmp/rewrite/episodes/10-02-probe-p1.yaml`, and `episode.py` reports it as sound. The text runs to about 1,350 words, still to be cut. Nothing is committed.

**What changed against the old accounts**
- The two files are now one course, because the accidental stop is what brought P1's cost to light.
- **Overtaken work:** batch 9 changed the code that P1 was measuring. P1 began again after the landing, and its report uses no number of the first run.
- **The curator's choices:** the coordinator proposed to start only the review again, and the curator had all six started. Later the curator did not answer whether P1 should finish, but had its remaining suite runs dropped.
- **Refusal to resume:** "which no permission changed" is gone. The six messages went out before the curator had spoken, and nobody tried again afterwards.
- **Corrected from P1's raw record:** the waits lasted six to ten minutes. Of the 19 rewrites of its context, 18 followed a wait and one its waking. They ranged from 240,000 to 410,000 tokens, not "some 300K".
- **What P1 found** is now stated.

**Left out that somebody may still look for**
- The coordinator's pointer to `/feedback`.
- Its estimate of what the new starts would lose, and the 0.15M to 0.35M that each new worker wrote.
- What the searches and the two engineers found, which is in `10-02-shared-base-build`.

**For `later.yaml`**
- **8 October:** Fable's judgement chose to leave the parameter open (3d557471-4abc, commit 460a34b665). The curator again did not recall what P1 was (46cf0a24-958e).
- **9 October:** batch 11 built that way (commit 369982d850).
- **14 October:** the curator feared that the stop button had been hit, and the batch run was still alive (594f34b3-d7e7, 611614b1-0708).
- **16 October:** the labels "P1" and "P4" again meant nothing to the curator (28f6addf-1fef).
- **22 December:** after an accidental interrupt the two background workers were still running, and only the copy that was preparing an answer had stopped (79e8a012-7a9b, c26fb396-ba61). `references/delegating.md` in the coordinator skill counts 25 such cases since 10 December in which background workers went on.

The cut: fits

**cut.** The account now has 1,120 words, down from 1,684, and `episode.py` reports it as sound; nothing is committed.
From the reader's report I took over that P1 was woken at 03:24 with no cost, no limit on waits and no look at its spending, that 270 seconds is a thin margin, and that P1 also made batch 10's base build. I left out the curator's words of alarm and what became of the open points later, as `write.md` asks.
I would have liked to keep that two agents held their cache for 292 and 297 seconds, and that the two engineers could not start clean. I also gave up why the ways "refuse the call" and `ZZ32` failed, and that the coordinator left out P1's cost a second time when it asked for the usage figures.

## 10-03-batch-designs

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-03-batch-designs.yaml`. `episode.py` calls it sound. It runs to about 1,700 words, uncut, as the brief asks.

**What changed against the old account**
- It is told in order: the question at 04:35, the spoiled first pair, how the curator noticed, what `/ultracode` is, the blind pair, the pair without a cost limit, and the prices.
- It now says what the blind designs and the unlimited ones looked like. The old account gave only prices and agent counts.
- New: blinding had a cost. The blind brief left out a decision already made on test first for library repairs, so the designers asked it again.
- Corrected:
  - "A checker that mends what it finds" is gone from the ideas credited to the designs.
  - The extra checks are credited to the unlimited Opus design alone.
  - The blind designers were *told* to read nothing else; the old account said they could not.
- `open` now names the curator's unanswered points, the comparison by Fable and the whole-project designs.

**Left out, though somebody may look for it**
- The two Opus designers' exact shortfall in wall time and tokens by role; that is in `design-pricing.md`.
- The second content risk the blind Opus designer named, the `String` operators in rung W; that is in `batch-10-review.md`, section 5.
- The explainer page and its link.

**For `later.yaml`**
- **2026-10-07:** the curator proposed that the skeptic itself repair what it finds (bdebe40e-5a6f, answered in b62e2670-4e50). None of the six designs had this for code.
- **2026-10-08:**
  - The curator wanted the best of the six designs, and the redesign before batch 11 (63d242a6-69f1, fbe62e2a-5af4).
  - `batch-redesign.md` (3e4b342b04, already listed) contradicts itself: section 3 credits the first Opus design with a checker that fixes in place, while section 2 says that design used a separate repair agent.
- **2026-10-10:** the study was closed (ca14c19526, `skill-effect.md`). Its README still listed the question of one script or a design for each batch as waiting for the curator. It dropped the whole-project designs and counted the comparison by Fable as settled by the redesign.

The cut: fits

**cut.** The account now has 1,132 words, down from 1,750, and `episode.py` calls it sound.
I mended two of the reader's points: the measure is now called the distance, and the curator's idea of a brief and a design for each batch is in `open`. What came of the matter after 3 October stays out, as `write.md` asks.
Given up, though I would have liked to keep them: what `/ultracode` is, the designers' own estimates beside the prices, the example of a third of a rung charged at 57 percent, and how the third pair planned for restarts.
Also gone: how a batch's content is chosen (it stands in PLAN) and some of the curator's unanswered points.

## 10-03-microgpt-check

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-03-microgpt-check.yaml`, and `episode.py` calls it sound. It has some 1,350 words of text, above the thousand of the brief, since length comes later.

**What changed against the old account**
- **The cause:** the old account said that every command with `rm -rf` is refused, so the script had to stop deleting. The new one tells this as what everybody then believed. It sets the transcripts of the same days against it: batch 9 had started the same script unhindered, and what was refused was the start through the function `run_bg`. This has its own field, `the_refusal`.
- **The five days:** the old account said that nobody had thought of changing the script. The review of batch 10 had proposed it on 3 October, and PLAN made it wait for the curator's word. The new account also says that the landing message did not mention the missing check.
- **The condition of few iterations:** the curator's earlier wish is there, and so are the 80 minutes that the batch script gave for each program.
- **The new last stage:** the first form of its test would have reported a good run and missed a refused one. The commit that turned this round, `29e1a68a6a`, is named.
- **The end:** it stood open whether the changed script would get past the safety check where it had been refused.

**What I left out:** nothing of substance. That the interpreter does no training run is kept in half a sentence. The loss of the container on 8 October is not told here, since `10-08-container-lost` holds it. `container and platform` is therefore gone from `kind`.

**For `later.yaml`**
- **2026-10-09, 04:01:** the commit agent of batch 11 (a13caede17b120a3e) was refused again with the same message, although `mg-run.sh` no longer deleted anything. It wrote the command out in the line, and the check ran. `later.yaml` has the passed run of that day, but not this refusal.
- **2026-10-09:** the review of batch 11 (`reviews/batch-11-review.md`, section 3) found the cause: `run_bg` was refused at all nine uses, in eight agents. `7b3226bb29` put it into the skill, and `96ea24232c` replaced `run_bg` in the briefs. The coordinator named the owed change of the briefs in 8c59cf88-b59d.
- **The limit now:** two minutes for three quick programs, each timed against its own last run (P-30 in POSITIONS). I did not look up the day on which this replaced the one minute. The growth of the check in December already stands in `later.yaml`.

The cut: fits

**cut.** The account now has 1,067 words in its fields of text, down from 1,387, and `episode.py` calls it sound.
I would have liked to keep the third refusal: on 8 October, when the script no longer deleted anything, the worker on the quick check met the same message.
Also gone are that calls which took `run_bg` from a file ran, and that the old run folders stay under `tmp/` until somebody clears them.
From the reader's report I took the times of the calls that prove the cause; they stand under `workers`.
I left out the curator's own words and what batch 11 showed on 9 October, as `write.md` asks; the latter belongs in `later.yaml`.

## 10-03-where-the-tokens-go

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-03-where-the-tokens-go.yaml`, and `episode.py` calls it sound. At some 1,700 words it is well over the length for the cut.

**What changed against the old accounts**
- The two files are now one story, from the worry about the week's tokens through the count to the cache test.
- The curator's question gets its answer: checking is not all of it. The 29 percent of repeated reading is no longer left to look like waste, since most of it is the checking itself.
- The levers overlap, and two work against each other. The old account gave only their sum.
- Corrected: the six designs were priced on batch 10's measured cost, not on this count.
- New:
  - why the September finding had been closed ("not worth engineering around", reckoned on a much shorter opening);
  - that the coordinator had first said no agent of batches 8 and 9 lost its cache, and the count found one;
  - that a small part of the third lever was already in the script.
- The five-minute condition for sharing a start now stands as the coordinator's reckoning, not as a fact.

**Left out, though somebody may still look for it**
- The waits of 289, 292 and 297 seconds; `10-02-probe-p1-cost` has them.
- That only 19 of the 43 agents read the system prompt from the cache.
- That no agent opened INDEX, and that rereading within one agent was 4 percent.
- The shares for call results (40 percent) and call text (10 percent), and the 23 percent for what follows a refusal.
- The levers of naming places in the files and of the shorter selection from the record, as entries of their own.

**For `later.yaml`**
- 2026-10-07: the count explained to the curator why a small repair costs so much (33b9918c-bc46.1,2,4).
- 2026-10-08: the redesign cut the shared opening from 47K to about 4K characters and dropped the second skeptic. It deferred agent types, because they need a restart (3e4b342b04, `batch-redesign.md`, point 14).
- 2026-10-09 and 10: the count's scripts were recovered from the worker's transcripts and gave the old figures again (5439f36f-8f39.1,2; fc794e09-dbaf.2,3; ca14c19526).
- 2026-10-10: an agent type for the skill's standing text was priced at 0.35M to 0.5M a batch, with a probe first (66d01a80fc, `measures-judgement.md`).
- 2026-12-23: a new count bounded the gain from one shared start at about 0.4M a batch. It also found that agents need not start within five minutes of each other; it is enough that one of the role is at work. Agent types were still not built (10cd43d13e, `08-tokens-and-waits.md`).

The cut: fits; the designs from the same message of the curator stand rightly in `10-03-batch-designs`, and P1's waits in `10-02-probe-p1-cost`.

**cut.** The account is cut from 1,678 to 1,109 words and sound by `episode.py`; that is still about a tenth over the 1,000.
From the reader's report I added the 23 percent spent after a refusal, the name P1, and the unanswered question of how a brief shapes a worker. The number of agents now opens `outcome`. What became of the levers and the scripts later stays out, since the account ends with its day.
Given up, though I would have kept them: the risk of each smaller lever, the lever on rereading the record (0.07M to 0.12M), and that three quarters of what workers looked up beyond their brief was already on record.
Also given up: that the coordinator had wrongly said no agent of batches 8 and 9 lost its cache, how exact the count is, and that its scripts were not committed that day.

## 10-07-refusal-chain

**anew.** That was the slow point lookup I had already replaced with a single pass over the glosses, so its output isn't needed. The account at `/home/user/fortress/tmp/rewrite/episodes/10-07-refusal-chain.yaml` stands as reported.

**cut.** The account now has 1,163 words, down from 2,019, and `episode.py` calls it sound; I stopped above 1,000 because the rule and the way (c) came to be narrowed need the room.
From the reader I took Fable's early doubt about ground (c), the causes of the other two refusals and batch 13's total. I left out December's repair of the briefings and today's rule, since both lie after these days.
Given up with regret: how the briefings were cut unnoticed (what the coordinator reported of the study, the curator's objection of 27 September), and the prices that rose, the skeptic's 0.4M and the load of the skill.
Also gone: how the pasted reports came about, and that batch 10 had no blocking fault under the old rule either.
For `later.yaml`, from the reader and not checked by me: since 25 December the planner's own brief makes it pick facts for each rung (`badc47b350`), and `batch-roles/skeptic.md` no longer has ground (c).

## 10-08-builds-wipe-caches

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-08-builds-wipe-caches.yaml`, and `episode.py` calls it sound. It has some 1,500 words, so the cut is still to come.

**What changed against the old account**
- It begins where the topic began, with the curator's question about the tracks and their caches, and not with the sentence on `compileAll`.
- It tells of the curator's refusal to wait until after batch 11.
- It tells that the coordinator had called filled caches just as correct, and that the engineer found this untrue for the suites. The old account had the gap in Fortress's check, but not that it contradicted the coordinator.
- It adds the hint from FACTS in the engineer's brief that proved false, and why no finer rule was tried.
- "Open" now names the five decisions at their defaults and the proposal to repeat the count. I found no answer to either.
- The team's own reason for deleting the caches, the numbers, and the example of the test that passed on old classes are taken over and checked.

**Left out, and somebody may still look for it**
- The estimate that 21 to 39 of the 50 `harness-one.sh` minutes went into filling the cache is in `build-efficiency.md`, section 1.
- The stack overflow at four threads (row 640) gets only a pointer to `10-08-suites-on-one-thread`, which tells it whole.
- `junit.sh` failed to clean up for 52 of 609 `.test` files. The rule also cannot see changes made to `build/` outside ant. Both are in the report, section 8.2.

**For `later.yaml`**
- 2026-12-24, `7ab68ae34c`: the disk caches became a store whose entries never change. `later.yaml` has this already.
- 2026-12-25, `13c2345128` (climb batch 46, rung F): `ant compileAll` empties no caches folder any more, and `fortress run` refuses parts that do not fit together. This ends the rule of 8 October and the trap under "open". I have the commit, but looked up no IDs in the talk.

The cut: fits. The four threads and the skill rewrite fell in the same talk, but each has its own file, `10-08-suites-on-one-thread` and `10-08-skill-rewrite`. The judgement of 10 October lies in phase 45, so `phases` now names 43 and 45.

**cut.** The fields of text now have 1,116 words, down from 1,572, and `episode.py` calls the file sound.
From the reader I took, after checking the sources: the report of 2 October already held what the coordinator got wrong, and the old deletion had also protected the gate from an old compiled library. That second gap was mended in the skill the same night.
I didn't add that the rule was replaced on 24 December, since the account ends with its days; my last answer has it for `later.yaml`.
I'd have liked to keep that the transcripts couldn't separate cache filling from start-up, that `junit.sh` had never begun empty, and that `env.sh` stopped deleting other agents' parser folders.
I also gave up the engineer's list of skill lines made false, each with a new text, a practice worth copying.

## 10-08-container-lost

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/10-08-container-lost.yaml`. `episode.py` calls it sound; nothing is committed.

**What changed against the old account**
- The backup of the transcripts is now told as one thread: the stop at 15:41, the refused pushes, the short copy, and the two late snapshots. The old account spread it over four fields.
- The recipe for switching off a session's backup now names both settings files, and why removing the hook from one was not enough. The old recipe named only `~/.claude/settings.json`. Commit b07cc09cf8 is added.
- New statements:
  - The reason for the loss at 16:50 was never found. The deleted branch explains only the empty clone.
  - The coordinator had been told on 2 October that `blinded-fable` was deleted, and did not react.
  - The last stage of `setup.sh` makes a backup at once, so a short transcript must be dealt with first.
- `open` says why the old machine's backup probably stopped. This is my inference from the times: its disk had gone back behind the snapshots on GitHub. The text says that nobody looked into it.

**What I left out that somebody may look for**
- The sentence that the first note on the loss named the wrong branch once more. The note 66f7efebe6 names that branch only in its fetch command and says the ref the platform looked for is not known.
- The last backup's time relative to the writer's start is kept only in short form.

**Later days, for `later.yaml`**
- 2026-10-19: `blinded-fable` had fallen behind, since the record had gone to the session branch alone, and the permission check then refused the pushes to it and to `main`. All three branches were level again at 22:22 UTC (1072d688-2228, 47dafc79-993d; `3cc3bd404`).
- 2026-11-07: the container was rebuilt at 23:09 UTC, and the session again went on from a shortened transcript. The full one was saved beside it in the same way (`d3db6f2b66` on `transcripts-blinded`). The episode `11-07-container-lost` may already have this; I did not open it.
- 2026-12-07 already stands in `later.yaml` under this episode.

The cut: fits

**cut.** The account in `/home/user/fortress/tmp/rewrite/episodes/10-08-container-lost.yaml` now has 1,065 words, down from 1,266, and is sound by `episode.py`.
Given up with regret: the literal recovery commands (`git checkout -b`, `flock`, `git reset --hard`), the exact `get_session` field, and the curator's question about restoring the writer's edits, of which only the answer stays.
Mended from the report: step 4 (the old step 5) now tells what was done that evening and what a first snapshot that went through would have done; the batch script's push is told as mended the same night (e020159857); the end at 18:16 is in.
Left out because it lies after these days, for `later.yaml`: since 23 December the backup script itself keeps the old snapshot of a shortened transcript (`ff6f255a41` on `transcripts-blinded`, by the reader's report; I did not check it).

## 10-08-suites-on-one-thread

**anew.** The new account is written at `/home/user/fortress/tmp/rewrite/episodes/10-08-suites-on-one-thread.yaml`, and `episode.py` calls it sound. The fields of text run past 1,000 words, left for the cut. Nothing is committed.

**What changed against the old account**
- The headline no longer says that both suites "passed at the first try". It now ends with the stack overflow that a run from a bare shell showed.
- The story is told in order. New in it are:
  - the curator's request at noon and its postponement;
  - the curator's reason on the four cores;
  - the run lost with the container;
  - the curator's own choice of 4 over no number.
- The history from September has a field of its own, `why_it_lasted`. The old sentence "in October FACTS said … nobody took it up" is corrected. The sentence had stood in FACTS since 27 September, and that day the blind spot was patched for one defect, ledger row 417, which failed in 5 of 5 runs at four threads.
- `method` gives the steps for changing such a setting, with the run from a bare shell as the one that found the fault.
- `outcome` and `open` now also name the two scripts for single tests, the batch script's text put right the same night, and the defaults that the curator had not answered.

**What I left out that somebody may look for**
- The exact times of the suites and the data of the machines (in `suites-at-four-threads.md`).
- The list of what one thread cannot show beyond races: faults in the run time's locks, and reductions that are right only in order.

**About later days, for `later.yaml`**
- 2026-12-12: row 640, the stack overflow, no longer reproduced: 12 of 12 runs passed without the larger stack, before and after that day's change, so it is not known what removed it. Commit `2afa479882`.
- Row 417 was closed in climb batch 6.5, rung G, by `fd5cb4864`. That stands in the ledger; I did not look up the day.
- 2026-12-22: the skill was given the warning that `ant testOnly` takes the shell's number of threads, and that a test which needs a second thread fails at one. Commit `368856911d`.

The cut: fits. The caches of the test runs, talked about in the same hours, rightly stand in `10-08-builds-wipe-caches`, and the loss of the container in `10-08-container-lost`. The decision of 19 September also stands in `09-19-defects-without-a-test`, as one of six, and is told here only as far as it explains the setting.

**cut.** The account now has 1,081 words in its fields of text, down from 1,355, and `episode.py` calls it sound.
From the reader's report I mended the date of the sentence in FACTS (16 September), joined the coordinator's argument of October to its answer in September, and added the curator's mistaken belief about the four-thread runs.
I left out the entry numbers P-125 and F-99 and the later fate of row 640, since they look beyond the day. The decision is named by its title in POSITIONS instead.
Given up, though I would have liked to keep them: why the shorter times say nothing about threads, the reason the curator remembered for the single thread (comparing outputs), and the batch script's text put right the same night.

## 10-08-workers-rediscover

**anew.** That was only my earlier lookup of message points finishing in the background. I had already fetched the same points another way, so the account doesn't change: `/home/user/fortress/tmp/rewrite/episodes/10-08-workers-rediscover.yaml` is ready for the fresh reader.

**cut.** 1,142 words now, down from 1,640, and sound by `episode.py`; that is still over the 1,000, because the cut to the briefings needs its reasons.
Mended from the reader's report: the thought about unopened files that came before the study, the exchange about loading the skill, and that the two batches' work differed.
Not taken up: the later measurement of relearning, since it lies beyond the days. It belongs in `later.yaml` (`fc794e09-dbaf`, 10 October).
Given up with regret: how the first count was made, the 27 of 42 agents who wrote their own scripts, the unbuilt tools, the check that `CLAUDE.md` loads the skill not covering agents that only read, and the skill's new rule to look for a decision before choosing among ways.
