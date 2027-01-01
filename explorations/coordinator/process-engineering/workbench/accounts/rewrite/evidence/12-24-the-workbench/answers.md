<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 12-24-the-workbench

## 12-24-annotations

**anew.** The new account is written and passes `episode.py`: `/home/user/fortress/tmp/rewrite/episodes/12-24-annotations.yaml`. It has some 2,250 words and is not cut yet. It replaces `12-24-annotations` and `12-24-sessions-without-tools`.

**What changed against the old accounts**
- **Order:** it is told in order of time, from the trial reader of the morning to the stored marks in the night.
- **A mistake put right:** the question of which point repeats or replaces an earlier one went to Sonnet, not to "smaller models". Haiku could not do it.
- **Another put right:** the answers for the four later proof days were written by the worker who had mended the scripts. Only the proof on 8 December came from somebody who had mended nothing.
- **New on the run:**
  - which model does which pass
  - the real price, 141 dollars at list price
  - how the failed proof held the big run back, and what released it
  - the evening on the form of the marks
  - the change of name from "index"
  - the storing in the public backup
  - the evening that was read twice
  - that the curator accepted the small sessions in the end
- **New on the sessions without tools:** a session ID of its own and `FORTRESS_HEADLESS=1` are named.

**What I left out that somebody may still look for**
- The two studies' later estimates, 23M to 27M against 39M to 43M tokens. They are in the report of `a5cff673ab7f4fcd2`.
- That a reader without tools cannot look up a date or an earlier verdict, which suits a blind reader.
- The coordinator's plan to read everything twice with the tokens that were left. It was an offer on a condition, not a promise.
- The limit of four for agents that build or run programs.

**For `later.yaml`**
- **28 to 29 December:** the store refused one stretch of new talk eight times, because a reader's search word, "privacy", stood nowhere in the talk. Mended on 29 December in `55cf98c0a7`.
- **30 December:** the same fault with a word in an explained name, mended in `0e7123db1a`.
- **26 December:** `97a28668dc` is the only commit since 24 December with a line that begins `Closes:`. I did not check whether that line names a point of the marks.

The cut: fits. The two old files tell one run and belong together. Following one matter over the months is rightly a file of its own, `12-24-one-matter-over-weeks`, and so are the workbench, `12-24-workbench`, and the curator's way of asking, `12-24-foreseeing-the-curator`.

**cut.** The account now has 1,157 words, down from 2,299, and is sound by `episode.py`. It stays above 1,000 because more cutting would have broken the steps from one to the next.
From the reader's report I added the scripts that cut out the passages for an agent, the dropped stop at 20 million tokens, the week's share as the curator's measure, the marks that a worker has to be told of, and the note that Opus's reading had helped to make the key.
I also corrected an error of my own: eight of the 19 things owed were missing because the coordinator had already admitted the fault, not because it had said "done".
I would have liked to keep the exact options for a session without tools, the dry run with 24 agents, why each point keeps its number, and the proofs on four later days.
I also gave up the four workers in a row, the page that carried the drift over a compaction, and Haiku's price on single exchanges.

## 12-24-gate-after-a-repair

**anew.** **What changed against the old account**
- **The decision of 23 December is put right.** The old account said the curator had already decided the narrower rerun that day and that only part of it was built. By the talk, everything was to run again after a change of the compiler or the library, and the finer rule was new on 24 December. The coordinator's mistaken answer is told as such.
- **Why nobody ruled on the second red line now has its cause.** The judge had been sent by the review, which runs beside the gate, and the repair's instructions forbade it that line. The price stands there too.
- **New steps:**
  - how both red lines could have been found before the gate in about two minutes, and the run of every expected failure that came after batch 45
  - the repair that departed from its ruling after a run on the old code
  - batch 45 landing without a question to the curator
- **Two things are corrected:** what the tool printed in batch 45, and what the check before a resume showed.
- **The form is the new one,** with `method` and `before_the_gate` as fields of their own. `episode.py` finds the file sound. The fields of text have some 1,600 words, so the cut is still to come.

**Left out of the old account**
- The `open` point that the jobs beside the tests run one after another with no plan for it. The coordinator had said "nobody has planned it yet" only of the queue of 927 tests.

**About later days, for `later.yaml`**
- **2026-12-26:** the shorter gate and the early run of expected failures both worked in climb batch 46.
  - After the repair the gate did not run whole again. The judge had only the class check run again. The run before the gate found four expected failures that had turned.
  - Sources: `reviews/batch-46-review.md` (lines 184, 185 and 236), commits `b9e24189d9`, `9c1c1180e0`, `fba15230e0`. I did not look for message IDs.

The cut: fits; `12-23-batch-workflow-rebuilt` tells the same second run of batch 44 in its last paragraph on the course, which could shrink to a sentence that points here.

**cut.** The account is cut and `episode.py` finds it sound, so this is the last step.

1,119 words now, down from 1,639; that is a little over the 1,000, since further cuts would have taken steps that connect the story.
Taken from the reader: what to do when only a workflow text causes the stop, the unheeded warnings in both batches, who set the eight rounds, the two faults that no test catches, and where the early checks stand.
Given up, though I would have liked to keep it: the coordinator's mistaken answer that the finer rule dated from 23 December (the rule agreed that day still stands there), and that the limit of one repair was older than the rebuilding.
Also gone: why gates were shorter in October, the demos at four at a time, the 1.87 million tokens, and the details of the script's scenarios.

## 12-24-inventory

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-24-inventory.yaml`, and `episode.py` finds it sound. It has about 2,000 words, so the cut is still to come. I committed nothing.

**One mistake of mine.** I stopped a slow `map.py` loop of my own with a pattern that was too wide. It probably also ended two lookups of other workers, for `8f9fb423-d47b` and `9cc7c2d7-03e3`. Their loops should have gone on with the next ID, but those two outputs may be missing. Judging by the IDs in those loops, the workers were probably on `12-24-gate-after-a-repair` and `12-24-probe-session`. They should look up those two IDs again.

**What changed against the old account**
- It tells the days in order: two checks by hand, the curator's idea of linked open points, the trial over old talk, the complaint, the hook, and the first lists.
- The rule "What stands open has a home before you tell the curator of it" now stands there as the answer to the complaint. The old account had only the hook.
- The question on pushing now has its end: it was the coordinator's own to settle, and not the curator's.
- All four lists of 28 December are in, where the old account said "seen once". The three short ones named six things without a home: four came from the message that had just started the reader, and two stood in a file already.
- It says why the reader is a fresh Sonnet, and why the program found more than the run by hand: 15 of its 20 came from workers' reports.
- It adds the limit of 25 things, which both long lists reached, and the test that the commit set for the hook.

**What I left out that somebody may look for**
- The numbers of the other hooks that were tried: a reader of briefs, a check of statements against the evidence, a check whether a text can be followed, and the curator's last five messages. They are in the README of `hook-design` on the branch `wip/hook-design` (`28ea224b39`) and in the report of worker `a12345d0ee45e13b5`.

**For `later.yaml`**
- `inventory.py --log` lists eight more inventories after these days:

| Taken (UTC) | Things | Without a home |
|---|---|---|
| 29 December 09:32 | 12 | 5 |
| 29 December 10:00 | 7 | 6 |
| 29 December 13:22 | 10 | 4 |
| 30 December 02:34 | 15 | 6 |
| 31 December 06:28 | 11 | 6 |
| 31 December 09:37 | 20 | 10 |
| 31 December 20:08 | 25 | 2 |
| 31 December 22:33 | 11 | 4 |

- The list of 31 December 09:37 was the tenth. So the test in `97a28668dc` and `1704ef805f` falls due at the first post-batch review after it. I did not look whether that review has taken place, and I have no message IDs for these days.

The cut: fits. The hook study of 25 December (worker `a12345d0ee45e13b5`) is here only as far as it led to the inventory. I found no episode in the list that has its other hooks as its topic, so their results would have no account.

**cut.** The account is cut and `episode.py` finds it sound: 1,144 words in the fields of text, down from 2,035. I committed nothing.
From the reader's report I added the false "nothing is waiting" of 24 December, the skill rule that came out of the first check, and the limit that the hook does not replace the second check; the unclear sentence under `open` is mended.
Given up, and I would have liked to keep: the broken promise that the check of 26 December brought out (changes that went in without Fable's check), and the 78 like reassurances since August.
Also gone: the form for closing an open point, which has to point to a commit or to the curator's own words, and that Opus named mostly the same as Sonnet for twice the price.
The cut: fits; the scene of 24 December, 10:24 to 10:27, that led to the first check was missing and is now in.

## 12-24-one-matter-over-weeks

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/12-24-one-matter-over-weeks.yaml`. `episode.py` calls it sound; its text fields come to some 1,900 words, still uncut.

**What changed against the old account**
- The traced patch is named, "what a component publishes", and its chain of causes stands in nine steps from 23 August. A `finding` says what was the curator's choice, what others chose, and how little the curator was told.
- It now says who brought things up: the curator's question about the pointers, their idea that topics might suffice, and the order of that night. It also gives the coordinator's measurement on six subjects: topics do find the talk on most matters.
- The reason for a fresh worker instead of a clone is there, and so is how the order was said back before the trace.
- Corrected: the 26 minutes cover the judge and the second step too. "Broken more often than any other rule" is now a count by these ties, and that the curator was never asked is now the worker's finding.
- New: why the ties never reached the backup. The coordinator had ordered it, the worker asked about the curator's yes, and the order was taken back.

**Left out, but somebody may look for it**
- The scores on the two trial matters: clones 28 of 34 repetitions and 8 of 10 breaks; numerals 3 of 3 breaks and 5 of 12 repetitions. They are in `ACROSS.md`.

**About later days, for `later.yaml`**
- 31 December: commit `44551c8048` on the transcript branch is the last change to the list of lenses that the backup keeps, and `across` is not on it. So the ties still lie on one machine. I found no message that put this to the curator, but I searched closely only up to noon of 26 December.
- 26 December: the traced patch is on `main` by commit `13c2345128` (made on 25 December, 22:18 UTC), as part of climb batch 46. I did not look up the hour of the landing.

The cut: fits. The pass and the trace belong together, since the trace was the first use of the ties that the curator asked to see. The larger trace of 25 December, why the project works this way, rightly stands in `12-25-why-the-boot-is-large`.

**cut.** The account is cut to 1,114 words in its text fields, and `episode.py` calls it sound.
- **Mended from the reader's report:** the curator's remark on the clone is no longer told as a question, nor the reason against a clone as proven. What the ties are for, and the open question in the morning brief, are now in it. The reader has the patch landing on 25 December, but it landed at about 00:20 UTC on the 26th, so the account says it was still being tested.
- **Given up, though I would have liked to keep it:** the recipe of the pass with its test questions (now only in `ACROSS.md`), the finds on tokens, commits and delegation, and the step in which the probe session was paused and the curator's word brought the piece back.
- **Also left out:** the gap in the new hook, which names no fresh worker as a third way; it belongs in `12-24-clone-hook`.

## 12-24-probe-session

**anew.** That was the slow lookup of message points from earlier, finishing late. I had already got the same points another way, so nothing changes: the account at `/home/user/fortress/tmp/rewrite/episodes/12-24-probe-session.yaml` stands as I reported it.

**cut.** The account now has 1,121 words in its fields of text, down from 1,615, and `episode.py` finds it sound. That is a little over the 1,000 asked for.
I mended what the reader found at its sources: the curator did get the list of pieces by asking, what came of the dead-code report, the workers' search for faults, the cost, where the second session's talk lies, and phase 105.
I left out that the session was woken on 31 December, since that lies after these days.
Given up with regret: the scripts that resolve merge conflicts, the planner's program that showed the noted limit to be a wrong answer, and the 60 gaps closed and 49 opened.

## 12-24-skills-as-principles

**anew.** The leftover background lookup has finished. I had already read the same points another way, so nothing changes: the account in `/home/user/fortress/tmp/rewrite/episodes/12-24-skills-as-principles.yaml` stands as reported.

**cut.** The account now has 1,100 words (from 1,873), and `episode.py` calls it sound.
From the reader I took the gap in the method's checks, the batch's role files, the share of the week and the landing commit. I also struck my claim that most mistakes happen in a full context, which the count of that same night contradicts.
I had to give up the curator's hope of learning the repository from the skills, why the wish for a revert crossed with the new sentences, and that the coordinator's own task, not an outdated skill, caused the clauses.
Also gone are examples of the lost rules, the test's bar and its faulty case, Fable's second point on the plan, and that the push ban still stood in the skill on 26 December.

## 12-24-two-studies-of-the-talk

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-24-two-studies-of-the-talk.yaml`. `episode.py` calls it sound, and nothing is committed. It is over the 1,000 words, as allowed this time.

**What changed against the old accounts**
- The two are now one course. The pilot fails to guess the curator, and the curator asks for one reading that serves all studies. The agreements that fall apart become a third study, and the goal of Understudy is put right.
- New is the first use of the study at noon on 25 December, when the curator's way of asking was run down as a checklist, and why that failed.
- New is that the test the curator's order called for, the weighing done beforehand on six past moments, was not made in these days.
- New are the checks for hooks tried on old talk, the scripts that had lost most of the missed cases, the clearing of the held list, and where the reports and programs lie.
- Put right:
  - 4,269 places became 4,554.
  - The 34 against 14 of 100 now has its small numbers and the word that nobody tested it.
  - "155 cases" is gone, since its whole was missing.

**Left out, though somebody may still look for it**
- The rates for each month and for each 100 texts of the coordinator's.
- The six patterns behind the kinds of mistakes.
- How the pilot was set up (calm stretch, sorting without dates).
- The look-over (3 of 10 mistakes named).
- The find that looked best and was false.
- The 34 remarks that the curator was to mark.

**For `later.yaml`**
- 2026-12-26: the reader at each cut of the context was built as the inventory, `97a28668dc`.
- 2026-12-26: the curator said that the whole project is public (`ed8dbfc5-8430.2`). That ended the reason for keeping the three reports back, and the coordinator promised to file the earlier studies from its scratch folder (`3ec13b74-815d.2,4`). On 1 January the three reports were still not on `main`, and `wip/study-scripts` was not merged.
- 2026-12-26: the study of how the curator asks was brought up to date with the walkthrough, `be696d3e2b`, file `23-how-he-asks-update.md`.
- 2026-12-30: a clone found that the method stood in three unconnected notes that no skill names, `404cf4c0a3`, file `24-the-method.md`.
- 2026-12-31: the lenses `mistakes`, `agreements` and `way` became permanent, `44551c8048`. `later.yaml` has this already, under the two old names.

The cut: fits. The reading itself stands in `12-24-annotations`, the numbers of the hook checks in `12-24-inventory`, and the walkthrough in `12-25-question-walkthrough`; each has only a few sentences here.

**cut.** The fields of text now have 1,139 words, down from 2,130, and `episode.py` calls the file sound; nothing is committed.
Mended after the reader: the curator's yes to the guessing test, the price, `STUDY-CUTS.md`, the stale README and the 19 missing messages.
Given up with regret: the nine moves in words (they stand in `WAY.md`), the numbers of the hook checks, and the 48 of 59 known mistakes that the mended scripts kept.
Not taken over: that the best hook check became the inventory on 26 December (`97a28668dc`), since it lies beyond the days. It is for `later.yaml`.

## 12-24-weekly-usage

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/12-24-weekly-usage.yaml`, and `episode.py` calls it sound. It has some 1,500 words, uncut, as the brief asks for this round.

**What changed against the old account**
- It now tells the days in order. It starts with the half-unused week, moves through the forecast of too much left and then too little, and ends with the last hours before the reset. The estimate script is the middle part.
- The order of the night now belongs to the curator, in four messages. The curator's correction of the second session's pause is in it too. The old account gave both to the coordinator.
- New are:
  - the curator's choice of work that needs few processors, and the refusal to run Fable only to burn tokens;
  - the dropped cap of 20M tokens;
  - the two remarks that made the estimate part of the workbench;
  - the five idle hours in which an estimate two points too high held work back;
  - the check-in at the reset.
- "It takes this week alone" is corrected: the weeks before are taken in while the new week has fewer than six screens.
- "A cached read counts for far less than its list price" now stands as the range that was found, 0.05 to 0.55.
- The steps of the fit and its test on three unseen screens are taken over.

**What I left out that somebody may look for**
- The accounting on the morning of the 24th, 17.8M tokens counted against 23.6M by the workbench (`61728c2b-2040`, `4b43198a-40a2`). It concerns workers that had started workers, not the share of the week.
- The platform's own cost counter for each session (`week.py --meter`), which the fit does not need.

**For `later.yaml`**
- 2026-12-31: the coordinator had reckoned 68 percent, and the curator's screen showed 65 (`e40bc4b1-51a9`, `00875bd3-d164`).
- 2027-01-01: the screen at 00:17 UTC showed 84 percent (`bfd1b361-86b9`). `workbench.py --week --fit`, which I ran at 00:23 UTC, gave 88.5 for it. Over its 15 screens the script now allows a miss of 5 points, and a cached read counts 0.20 to 1.00 of its list price. So the estimate is less exact than on 25 December.

The cut: fits. The second session has its own file, `12-24-probe-session`, and so does the rewriting of the skills, `12-24-skills-as-principles`. The morning's accounting belongs with `12-24-project-memory-designs`, whose file already holds those numbers or the workers behind them.

**cut.** The account now has 1,090 words in its fields of text, down from 1,548, and `episode.py` calls it sound.
Mended from the reader's report: the morning's 6M counted from Friday, although the curator had used a free reset on 22 December (checked in the script and the screen), and a fresh screen sets a drifting estimate right.
Given up with regret: the kinds of text work that the curator named for the rest of the week, that the unstarted study's first step cost only a third of a point, and how far the weight of a cached read was narrowed (0.05 to 0.55).
Also gone: what the estimate cannot see, such as use of the subscription elsewhere, and that the curator had objected to dollar prices already in September.

## 12-24-workbench

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/12-24-workbench.yaml`. `episode.py` finds it sound. All text fields together have about 2,200 words and are not cut yet.

**What changed against the old account**
- It now tells the day in order. New are the first version, built before the curator had seen the requirements, and the two refusals that turned the work. New too are the nearly two hours in which names, folders, fields and sizes were settled.
- The old account claimed that the curator went on to build on the fourth version of the requirements. That is gone: the curator still saw the aim missed twenty minutes later.
- The old account said that nothing of the episodes and the topic map was built by the evening. That is corrected: they came with the annotations, which are named as the successor.
- The question of what was in hand at a moment, with `--hand`, is now told, and so are the lenses `files`, `commits`, `workers`, `runs` and `entries`.
- The points that came from Fable and from the worker who checked the design are credited to them, no longer to the curator.
- New are the misleading size comparison, the joining of cut transcripts before the split, the pilots started without a clear yes, and the two questions that made the files smaller and the step append.

**What I left out that somebody may still look for**
- From the old account: the 74 MB of the first stored form, against 21 MB for the conversation itself.
- From the days, and not in the old account either: the look at BookMinder's tool `xs`, whose mention the curator had removed from the requirements. Also the failed backup pushes found that morning (325c07c8-7f40.3, 04725475-6e0e.1,2,3), and the idea of a lens for archaeology scouts (856b3355-ba40), which was only proposed.

**For `later.yaml`**
- 2026-12-25: the lens `screens`, on trial, and `workbench.py --week`, commit a9229bdd0b. It may belong to `12-24-weekly-usage`.
- 2026-12-31: `workbench.py --raw` also prints a worker's record, commit eea9b7a037. Seven questions were answered from the lenses, commit 72fa2fc4be. The other changes of that day already stand in `later.yaml`.

The cut: fits. The pilots' results and the annotations have episodes of their own and take only a few sentences here.

**cut.** The account now has about 1,100 words, down from 2,186, and `episode.py` finds it sound.
Given up, though I would have liked to keep them: the measuring of the shortest ID (eleven digits without a repeat, so twelve), the false 44 % comparison, the curator's two questions that made the files smaller, and the fifth lens (now only under `commits`).
Mended from the reader's report: the path to the skill's part, the pilots' results with their reports, the cost of the first version, who each part of the form came from, and why only 17 of 40 points stood in the requirements.
Left out on purpose: the failed backup pushes, which are another matter.

## 12-24-worker-effort

**anew.** The background lookup that just finished was the slow first try at fetching the message points. I had already got them another way, so it changes nothing. The account stands as reported, in `/home/user/fortress/tmp/rewrite/episodes/12-24-worker-effort.yaml`.

The cut: fits

**cut.** The account now has 1,083 words, and `episode.py` finds it sound: `/home/user/fortress/tmp/rewrite/episodes/12-24-worker-effort.yaml`.
From the reader's report I added what the system card suggests for repairs and for the search for faults, the 85 workflow agents at `high`, and the curator's question about the pilot. The title now says that only the documentation advises medium.
I gave up the trial on 109 known points, `ultrathink` for a single turn, and which model and effort the study plan gave to which job.
I also gave up most of the brief for the system card, and the evening edit of 24 December that first loosened the rule.

## 12-25-full-context

**anew.** The new account is written and `episode.py` calls it sound: `/home/user/fortress/tmp/rewrite/episodes/12-25-full-context.yaml`. Nothing is committed. At some 8,750 characters with its sources, it still has to be cut to length.

**What changed against the old account**
- It now tells where the belief came from: the curator's request of 19 December for a review on data, and the sentence in the coordinator skill that gave the belief as a reason for clones.
- It tells what the count changed. The rule on clones stayed, and its reason is now room in the context.
- The curator's wish for a smaller boot stands beside the count, which is no argument against it. The account also says that the curator never answered the result.
- The sign that points the curator's way now has its size, 15 of 16 turns. The needs of a proper test are given, and so is the chance to repeat the count after about 40 more days of marked talk.
- **New, found in the sources:** the coordinator explained the missing 400K limit by an old version of Claude Code, 2.1.263. The session's own transcript names 2.1.357 since 23 December. The changelog, under 2.1.334, calls the new default "rolling out".
- The findings moved from `worked` into `result`, and `course` and `outcome` are new.

**What I left out**
- From the old account, only the exact number of older cases, 2,453. It stands in the report.

**For `later.yaml`**
- **31 December:** the curator again blamed the "dumb zone", at 564K (`1ffdcf07-a977`, `65217fa7-bbff`) and at 459K (`85dba6e7-f629`), and wanted to compact. So the count had not settled it for them.
- **State of the tree on 1 January:** `.claude/settings.json` has no entry for a 1M limit.

**For another file:** the old `12-24-skills-as-principles.yaml` says under `open` "in a full context, where most mistakes happen". That is the coordinator's word from before the count (`ded303f3-0d7f.11`), and the count does not bear it out.

The cut: fits. The trace of the large boot from the afternoon of 25 December stands in `12-25-why-the-boot-is-large.yaml`, and this account only names it.

**cut.** The account is sound and now has 1,055 words, down from 1,420.
Following the reader, I added that a study had already told the curator on the evening of 24 December that a full context does not explain the mistakes, and that the coordinator forgot this within two hours. The unanswered advice to send `/autocompact 1M` is in too.
I gave up, with some regret, that a rise could be hidden if the curator reads less closely late in a context, and how the 400 mistakes were placed (both are in the report).
Also gone is the curator's remark of the afternoon that they would still like to talk in fresher contexts.

## 12-25-orders-lost-from-the-texts

**anew.** The new account is written as one file in place of the two, `/home/user/fortress/tmp/rewrite/episodes/12-25-orders-lost-from-the-texts.yaml`. `episode.py` calls it sound. It runs to about 1,850 words, uncut as the brief asks.

**What changed against the old accounts**
- Both are now one course in the order of the night: the false answer on the boot, the order to mend, the two readers, the mends and the objections, the morning.
- It tells what stood in neither. The boot order was first mended wrongly, with the decisions last; a second Fable worker objected and the mend was taken back.
- It also says that Fable's first reading had passed the boot as sound because the curator had confirmed it, and that only the clone looked at the script.
- "Both were mended" is corrected: the clarity workflow and the record landing now run one after the other, and are not yet the one process that was ordered.
- The skeptic's order is given as the curator gave it: judge the code before running anything. That the worker's report comes after the change was the clone's own addition.
- Reading the marked orders against the texts has its own field, in steps, beside the new lens with its numbers.
- New in `outcome`: the landing's changes to five of the 29 corrected facts, and the price of an entry.

**What I left out that somebody may still look for**
- How the 70 facts were sorted into 29, 36 and 5. `12-25-why-the-boot-is-large` has it.
- That the script's rule would have picked 47 of batch 46's 94 facts, and that the first run came before that rule.
- That the two halves of the boot script were checked to hold the same 529 entries.
- The commit `688d00f327`, which is of 28 December.

**For `later.yaml`**
- 2026-12-28: the first boot after the change ran in the curator's order: the cited facts, then POSITIONS, then the openings. This was the test named in `ae7138bb2c` and `abc171fa94`. Work blocks `10648644-21d9` and `2f77c826-d49d`, message `58247236-a8ef`; these have no annotated points, so `from` may refuse them.
- 2026-12-28: the inventory of open points found that the lens has no moment to run, that orders lost in the talk have no remedy yet, and that two commits that changed the process, `9a040e62ba` and `410cf09a01`, lack the line `Remedy-test:`. Commit `688d00f327`.

The cut: fits; the two old files are one evening's work. The boot order is also told in short in `12-25-why-the-boot-is-large`. The push ban, the inventory and the refused reports are rightly in `12-26-push-ban`, `12-24-inventory` and `12-26-privacy-caveat`.

**cut.** The account now has 1,101 words, and `episode.py` calls it sound.
Mended from the reader's report: the push ban is in as the case that the method missed; the curator described the boot and did not confirm it; the 29 facts are named as the coordinator's own sorting.
Given up, and I would have liked to keep: the broken promise that Fable sees every change, with the fault it then found; the smaller orders that were put back; the price of an entry and of the lens; the trial of readers on the coordinator's answers.
Also left out: the dropped repair of the landing's checker, and the complaint about troubles told without their place, which `12-24-inventory` tells.

## 12-25-privacy-caveat

**anew.** The slow lookup of message points that was still running in the background has finished. I had already got the same points another way, so nothing changes: the account in `/home/user/fortress/tmp/rewrite/episodes/12-25-privacy-caveat.yaml` stands as I reported it.

**cut.** The fields of text now have 1,043 words, down from 1,175, and `episode.py` calls the file sound.
I mended three things that the reader found: a refused call still needs the curator's yes, the rewrite dropped the old sentence of the skill, and the curator's objection set off the search for where the caveat came from.
I would have liked to keep that the coordinator repeated the caveat when it first asked for a yes, and that the notes of the rewrite already said nobody had asked the curator about the new rule.
Also gone are the names of two of the five earlier studies, the one on the hooks and the trial on the size of the context.

## 12-25-push-ban

**anew.** The background lookup that just finished was my first, slow listing of the message points. I had already got the same points another way, so the account does not change: `/home/user/fortress/tmp/rewrite/episodes/12-25-push-ban.yaml` is sound and ready for its fresh reader.

**cut.** The account has 1,118 words in its text fields now, down from 1,592, and `episode.py` calls it sound.
Mended from the report: the request for approval left out the evidence for the ban, Claude Code's own text on commits is named as a possible source, and the two files that hold the rule now are given.
I left out the sharpness of the curator's words on 25 December, since the brief allows no quotes for weight.
Given up, though I'd have liked to keep them: the pattern of three small things that became rules in the curator's name, and the reviewer's second proposal of the lock.
Also gone are the numbers of messages searched and read, and the web pages that lagged behind.
