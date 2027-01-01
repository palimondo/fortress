<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 12-22-the-batch-rebuilt

## 12-22-role-texts-cut

**anew.** That was my earlier lookup of message points, which I had already replaced with a faster search. It changes nothing: the account at `/home/user/fortress/tmp/rewrite/episodes/12-22-role-texts-cut.yaml` stands as reported.

**cut.** The account is cut and mended, and `episode.py` calls it sound: 1,166 words in the fields of text, 1,126 without the `episode` line, down from 1,707.
**Mended from the reader's report:** how the wrong order got into the skeptics' text in October, the correction through the skill during the run, the two red programs behind the stop on 24 December, the limit of eight rounds, and the judge naming the steps that run again.
**Given up, though I would have liked to keep it:** the sizes of a worker's and a skeptic's instructions, the example of a sentence that went out again, what holds each of the four rules now, and `tmp/to-the-agents.txt` as a way to reach an agent at work.
I didn't add the curator's angry words, which the reader missed, because `write.md` rules them out.

## 12-22-the-end-of-a-batch

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-22-the-end-of-a-batch.yaml`. `episode.py` finds it sound, and I committed nothing. It is about twice the target length, before the cut.

**What changed against the old accounts**
- One account now runs from the question about 54 minutes through the night's haste, the stop and the study to the evening when the rebuilt workflow was on `main`.
- These were in neither old file:
  - the exchange that put the record beside the gate;
  - the curator's bounds: integrity kept, one full gate, and tokens as a second measure;
  - how the gate's last step grew from 8 to 59 minutes;
  - the wrong estimate for three programs at a time;
  - what was decided.
- Corrected:
  - The review ran beside the gate, not after it.
  - The reuse of the old library was already a hole in the running workflow, not a danger that a quick change brought. Batch 43 had a sentence against it.
- The hook and the way the study was organised are much shorter.

**What I left out that somebody may still look for**
- How the hook tells a worker from the main session (`agent_id`), and that a headless session has no such field.
- That a red gate on a closed defect adds a new row, and that programs a skeptic left still run in the gather.
- What the study cost in tokens, and its load on the machine. The coordinator named another cause first, a probe that ran a whole suite (2f2970ee-e0aa). `nice` had no effect between agents (13a8b20551).
- The gate judge's new ruling, which `12-23-gate-judge-no-fault` tells.

**For `later.yaml`**
- 24 December, batch 44 run 1 (`reviews/batch-44-review.md`):
  - Step 7 took 10 min 22 s, and the gather 20 minutes.
  - The jobs beside the suites took 63 minutes against 46 and now set the gate's length.
  - The run took 5 h 30 min where 3 hours were planned.
- 24 December, batch 44 run 2 (78b09f65-1ce5, `reviews/batch-44b-review.md`): the gather took 51 minutes again, about 40 of them builds and tests. The first two rounds found real clashes between changes. Of the third, about 8 minutes repeated what the gate runs. So "no tests in the gather" has a limit.
- 26 December (0bb2a38eca): the gate's tools lost the last fields for losses declared beforehand.
- 28 December (9507654c8f, ddd06df938): the main tree is closed only while the gather merges, and each role pushes its own commits. This changes the rule on who may write there.

The cut: fits for the two old files. The rebuilding itself, its trials and the judge stand in `12-23-batch-workflow-rebuilt` and `12-23-gate-judge-no-fault`, and the one Java for step 7 in `12-23-gate-last-step`. This account gives only their results up to the evening of 23 December. The hook after a compaction is a small matter of its own, and I found no other file for it among the episodes that I read.

**cut.** The account is cut and `episode.py` finds it sound: 1,157 words in all fields of text, down from 2,005. That is still about 150 over the mark, because another cut would have cost reasons and not only moves.
I mended what the reader found: the 20 to 25 minutes are a saving, not a length, and the judge who may clear a red line, the curator's two refused safeguards and the rehearsal's 16 minutes are now in it.
I gave up, and would have liked to keep: the hook that sent the merging agent through a boot, the twelve earlier gathers of 38 to 68 minutes, the 91 of 478 million tokens lost to waits, and the guard in the waiting script.
Also gone are the gate's floor of 50 to 60 minutes, the list of the study's six subjects, and October's refusal of a resident compiler.
The cut: fits; the waits, the judge and step 7 are told in full in the episodes `12-22-waits-past-the-cache`, `12-23-gate-judge-no-fault` and `12-23-gate-last-step`.

## 12-22-waits-past-the-cache

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-22-waits-past-the-cache.yaml`, and `episode.py` calls it sound. Its text fields come to about 1,500 words, to be cut in the next step.

**What changed**
- **Order:** it now tells the days in order. It starts with the curator's question about what was holding the skeptics, and with the coordinator's wrong word that they were nearly done.
- **The suites:** they are named as the second cause, since 14M of the 20M tokens lost went into waits for them.
- **The curator's part:** the account now has the request to see the script, the idea to accept what agents append, and the question whether waits block each other.
- **The study:** its general finding is in: every later loss came in a form beside the function's limits. So is the price of waiting in steps against losing a conversation.
- **First line:** it no longer says that the guard "held".
- **Corrected:** the old sentence that joined 690K tokens with 86 minutes of waiting is gone. The two figures came from different batches.
- **New, from my own count in the transcripts of batches 44 and 44b:** the guard stopped seven second waits, of six agents. It also refused five proper ones, because the next message came after only 1.4 to 1.8 seconds.

**What I left out of the old account**
- the 3,160 waits behind the two-second limit; only the 2.3 seconds are kept
- the hour-long cache, which `11-03-wait-cap` tells
- the 2.6M tokens of the six later skeptics, 0.5M of them written again
- batch 44's 13 agents and 5.6M tokens

**For `later.yaml`**
- **25 December or later, climb batch 45:** five conversations written again, 1.38M tokens (`explorations/reviews/batch-45-review.md:180`).
- **After that, climb batch 46:** two, 0.87M (`explorations/reviews/batch-46-review.md:182`). I did not look up the exact days, IDs or commits of either, and neither line names the form of the loss.
- **Up to 31 December:** `wait.sh` has not changed since `1eb4543dab` of 23 December, so both the gap and the false refusals are still in it.

The cut: fits. The rule on whole suites stands in `12-22-whole-suites-in-rungs`, and one passage here is enough for it.

**cut.** The account now has 1,108 words, down from 1,515, and is sound by `episode.py`.
Taken in from the reader: the ruling of 5 November, and the agents' own `sleep` beside the wait, which I confirmed in the transcripts. The losses of batches 45 and 46 stay out, since they lie after the days.
Given up with regret: that an agent already at work broke the new sentence after reading it, the sharp edge at 312 seconds, and the curator's question whether waits block each other.
Also gone are the 685K against 136K tokens of who waits, and the 2.3 seconds behind the guard's two-second limit.

## 12-22-whole-suites-in-rungs

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-22-whole-suites-in-rungs.yaml`, and `episode.py` calls it sound. It has about 1,700 words, so the cut is still to come. Nothing is committed.

**What changed against the old accounts**
- **One story in order of time:** the lost rule, its half repair, the night it returned, the overload and `nice`, then the one principle for all work. The overloaded night was split over both files before.
- **The curator's turns are in:**
  - the question that started the search
  - "why not now" about the demos
  - the refusal of "only my briefs, not the model"
- **The loss of October is more exact:** a cold read had turned the skill's permission into an order. The review then met a line in the script that still forbade the suite, and settled for the skill. The old title's "unnoticed" is gone.
- **Two arrangements that changed on 23 December are brought up to date:** the role texts are in files, and the demos run in the gate.
- **A count is corrected from the scout's list:** six of the nine probes ran suites by order of their first brief, not five. The coordinator's message 41fc515c-4dc7, the old account and my own page all say five.
- **Added:**
  - the reason that the probe's brief gave for its suites
  - the use of the autogroup line beside batch 43
  - the consequence that one shell call gets one share

**Left out, and somebody may look for it**
- The tokens lost to waits, which stand in `12-22-waits-past-the-cache.yaml`.
- The names of the four batch reviews whose timings rested on `nice` (16, 19, 40 and 41). They are in `evidence/04/nice-was-no-guard.md`.
- The rule's clause of 19 December, which added `testOneLibrary` for changes of the checker (68a92f5fa4).

**For `later.yaml`**
- **24 December:** after a repair, the judge names the gate's steps that run again, and the demos fill the machine once the suites have ended (c6e01eada0).
- **25 December:** the skill was rewritten as principles, and the rule on suites and the autogroup line were reworded (91fccf8516). The exception now also covers an agent that was sent to run a suite.
- **25 December:** in batch 46 no agent had run a whole suite up to 20:57 UTC. Workers averaged 54 minutes, three quarters of it after their tests were green, much of it on the search for faults that is the skeptic's job (0fc9149c-ee37, 4cf165b7bc).

The cut: fits

**cut.** The account now has 1,138 words, a little over the mark, and `episode.py` calls it sound.
From the reader's report I added the measured price of the old rule (batch 41), the one case where a skeptic's suite was needed, the pointer to the cold caches, and why the side worker's pause was lifted.
I would have liked to keep the scout's count of which probes ran suites (six of nine on order, where the chat says five), the probe's reason for its suites, and the percentages that showed `nice` failing.
Also gone are the four old reviews whose timings rested on `nice`, and the point that one shell call gets one share however many programs it starts. Both stand in `nice-was-no-guard.md`, under `docs`.
I left out the reader's point that the gates of batches 42 and 43 showed no harm from the restored rule, since two batches prove little.

## 12-23-batch-workflow-rebuilt

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-23-batch-workflow-rebuilt.yaml`. `episode.py` calls it sound. It is about 2,100 words long, not yet cut.

**What changed against the old account**
- It now begins with its occasion: the judge who had to order a repair although no code was at fault. The new ruling and its first use in batch 44's run 1 follow.
- The talk is told by what the curator turned: declared losses, the two safeguards around the one Java, the emptied folder (P-211), and the skeptic's attack, which stays in the run.
- New are the measurement of finished patches, why `wait.sh` was made, and the conditions that the cutting of the instructions lost.
- New is also run 2's stop on 24 December, with what it changed: repairs until the gate is green, and a judge who names the steps that run again.
- The false sentence in `open`, that nobody had studied the workers' part of the first run, is gone.

**What I left out that somebody may still look for**
- The five numbered trials with their run IDs, and what a resume keeps. Both are in `evidence/10-build/NOTES.md`, section 9.
- The dropped log of load and memory, and the order of the jobs beside the suites.
- `testFast`'s new order, which stayed off `main` until batch 44. The rehearsal did not run `testFast`.
- The merge and landing times of the first run.

**About later days, for `later.yaml`**
- 2026-12-25: the narrower gate failed its first real use. In batch 45 the repair changed code and one test, and the whole gate ran again for 59 minutes where two steps would have done. The script misread two lines of `tests-reached.py`. The mend is `90d118d8c4`, the report `reviews/batch-45-review.md`. The 59 minutes and the misread lines are from the episode `12-24-gate-after-a-repair`; I checked only the commit.

The cut: too narrow. `12-23-gate-judge-no-fault` and `12-23-role-texts-cut` belong wholly to this talk and are now told here. So are the decisions in `12-23-finished-patches`, the script in `12-22-waits-past-the-cache`, and the 24 December part of `12-24-gate-after-a-repair`. The search for the leaks in `12-23-gate-last-step` and the count of lost caches in `12-22-waits-past-the-cache` are work of their own and can stay separate.

**cut.** The account now has 1,140 words, down from 2,131, and `episode.py` calls it sound. The reader's points 1 to 4 and 6 are in; of point 5 only the changed limit is, not that the judge stopped by the letter of its text.
Given up, though I would have liked to keep them: the cut agent that goes on in its old conversation and misses a corrected file, and the count of the checker's errors near its time limit.
Also gone: how many characters each role's instructions lost, why two and then three waits slipped past the brief, and the reasons for dropping the load log.
The cut: still too narrow, as I said before; the reader's report names no other file, and finds nothing foreign in this one.

## 12-23-finished-patches

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/12-23-finished-patches.yaml`, and `episode.py` calls it sound. Its text runs to about 1,300 words, over the 1,000, since cutting comes later.

**What changed against the old account**
- It tells the days in order: the occasion, the measurement, the refused proposal, the rehearsal, the two runs.
- It gives the curator's reason for keeping the attack in the run, and how far the rehearsal reached: for cases like this one, not for every batch.
- The price is in: the probes took as long as the rungs or longer, about 15M tokens before the launch against 5.6M for the run.
- The curator's question of 24 December about the long skeptic is in, with its best find: a valid program accepted in only 12 of 40 compiles.
- Rung G is put right. It had three finished steps and three to be worked out. "Checks left" named one check, not three, and the probe had run one program with a `where` clause itself.
- The coordinator named the three meeting places, not the rehearsal.

**What I left out that somebody may look for**
- The comparison inside batch 42 (11 to 28 minutes against 31 and 89), and the medians of worker and skeptic together (52 against 119). In batch 42 the skeptics took the gain back. All of it is in the report of the 91 rungs.
- How the first patch broke the two programs, which is in `batch-44b-review.md`, section 2.

**For `later.yaml`**
- 2026-12-25: the open point was settled. Step 4 of `rung-patch.md` now has the search for the programs that hold the changed construct (b9612da229). The same commit lets merged patches start one on another (`stackedOn`).
- 2026-12-25: in climb batch 46, nine rungs with finished patches, the workers found 14 faults and the skeptics 29 more. The coordinator had just taken the search away from the workers (4cf165b7bc), and doubted that afterwards (d8316158-c962). The episode `12-25-finished-patches-searched` seems to cover this.

The cut: fits

**cut.** The account now has 1,115 words (from 1,453), a little over the 1,000, and `episode.py` calls it sound.
From the reader's report I added that rung G was a mixed rung outside the method, the workers' five of the thirteen faults, the reason for the 82 minutes, and the clashes at the merge that the trial tree could not show. I left out that the search is a rule since 25 December, because it lies beyond the days.
I gave up the 22 minutes spent compiling the library on the old code in batch 43, how the counter fault arises in a compile inside a compile, and the 1,151 programs that missed the unstable compile.
I also gave up two smaller things: the conflict in the text that the rehearsal settled for the merge, and quoting the probe's failing run where the library would have to be compiled on the old code.

## 12-25-record-landing-cost

**anew.** The new account of the record landing is written in `/home/user/fortress/tmp/rewrite/episodes/12-25-record-landing-cost.yaml`. `episode.py` calls it sound; it is uncut and nothing is committed.

**What changed against the old account**
- It now tells the days in order: the two runs that confused the curator, the question on what holds the clock, the study's two answers, the proposal that wasn't understood, and the refusal.
- The split by phase that the old title promised now has a field of its own, `cost`. The answer to the curator's question stands there: more than half of the cost is the record itself, not the skill or the pages.
- Two findings of the same day now qualify the report: only 7 percent of the growth of FACTS comes from the landing, and its pass over the facts left misleading sentences in 11 of 16.
- One weakness was in no account. "53 percent of the facts needed nothing" was counted from the sorter's own verdicts, as the worker's script shows. In the last landings many such verdicts were filled in without a comparison.
- The old account said that the curator wanted the consolidation plan thought through "first". That order isn't in the message, so it is out. The refusal now stands without a reason, as it was given.
- The repair of the public page's script, `measure.py` and the smaller proposals are new.

**What I left out that somebody may look for**
- In ten cases the next batch waited for the landing. The report adds that this had ended by 10 December.
- The coordinator asked for a yes twice within the hour.
- The breakdown of the 16 chapter runs (five ended early) and the last four quizzes. Both are in the report.

**About later days, for `later.yaml`**
- 26 December: the clarity workflow's first run on a batch's own facts found a misleading sentence in 14 of 26 (`93341bbe-4f38`). The landing of batch 46 then ran with its phases unchanged, from 02:27 UTC (`47f101b2-64f9`) to about 04:18 (`8411f7cbce`).
- 26 December: faults that the two trial readers had reported still stood in 19 entries and were corrected (`680e900510`).
- 28 December: the ban on pushing left the landing's texts (`87e8b75d30`, `0be3b45a3b`).
- 31 December: the landing's checker now also checks for truth the ledger rows that the sorter calls fine, but not the facts (`11216ac1ad`).
- Up to 31 December a word search found no message that takes up the two removals or the trial of the short landing. The script still has both phases.

The cut: fits; the evening's test of the 16 facts belongs to `12-25-question-walkthrough.yaml`, which tells it in full, and stands here only in brief, because it changes what the report's verdict on the facts is worth.

**cut.** The account is cut from 1,790 to 1,145 words and sound by `episode.py`; what is left over 1,000 is the split by phase and the evening's test of the landing.
From the reader I took in the purpose of the landing, the 139 warnings that left the skill, the 48 other faults of the trial, and the price of the added step as it was known that day (4.9M tokens for 16 facts).
I would have liked to keep the two runs that confused the curator (one clause is left), the repair of the public page's script, the landings' 15 percent share of a week, and how the worker's brief was put.
For `later.yaml`, since it lies after the days: on 26 December the clarity workflow's first run on a batch's own facts took 5.9M tokens for 29 entries and found 14 of 26 facts misleading (`93341bbe-4f38`, `ead13210a2`); I have the token figure from the reader's report and did not check it.

## 12-25-safety-stop-of-readers

**anew.** The new account of the readers stopped by the safety check is in `/home/user/fortress/tmp/rewrite/episodes/12-25-safety-stop-of-readers.yaml`. `episode.py` calls it sound. It has about 1,190 words, so some 190 are left for the cut.

**What changed against the old account**
- **The morning is in:** both shares were first reported as missing, with 322 messages. The curator's question at 09:23 led the coordinator to open the transcripts, and a script took in 296 whole lines. That left 19 messages missing.
- **The study's script is in:** after the stop it asked both sessions for the whole answer again. The third stop hit a reply to that demand, not the next answer, as the old account had it.
- **The refusal is told in order:**
  - why no person can approve anything at this check
  - the three requests for Opus 5.5 and the switch of the coordinator's session
  - the statement about the check that the coordinator took back, and why the refusal stood without it
- **The report to Anthropic has a field of its own:** what it held, what it asked for, and where its facts were found.

**What I left out that somebody may still look for**
- The three request IDs and the exact token counts, which stand in `6c5b6355-de43`.
- The curator's anger, and the full wording of the two passages (`14cf72c7-6e54`).

**About later days, for `later.yaml`**
- **2026-12-29:** the curator asked whether the word "privacy" had set off the checks and blocked the annotations of 26 December (`421dc4cb-b46d`). The coordinator answered that no safety check was involved: the project's script had refused a search word that stands nowhere in the talk (`7af47c84-e2ee`).
- **Up to 2026-12-31:** my word searches of the talk found no answer to issue 120489. I did not look at the issue itself.

The cut: fits. The recovery in the morning belongs here and was missing. The study itself, how the curator asks questions, belongs elsewhere, and I did not check which file holds it.

**cut.** The account now has 1,055 words, down from 1,233, and `episode.py` calls it sound.
Mended after the reader: my "No ground was given" was wrong. I checked both transcripts, and each of the three stops carries a reason in `stop_details`, the category `reasoning_extraction`. I also added that a person could have read the missing part, and the curator's ground for the order.
Given up, though I would have liked to keep them: that the curator's morning question was really set off by error lines from the project's own hook, that the 285 saved questions were never sorted into the study's situations, and the open question whether smaller shares would lose less at such a stop.
