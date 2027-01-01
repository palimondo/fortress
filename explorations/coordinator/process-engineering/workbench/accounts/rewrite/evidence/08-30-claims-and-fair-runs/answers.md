<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->

# 08-30-claims-and-fair-runs

## 08-30-sigma-and-vectors-on-the-page

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/08-30-sigma-and-vectors-on-the-page.yaml`, and `episode.py` calls it sound. Its text fields have about 2,100 words, to be cut later. Nothing is committed.

**What changed against the old accounts**
- The three files are one story in order of time: the claim on Σ, the experiment, Σ in the program, the same question for `Vec` and `Mat`, the report on errors, the mix-up over the page, the refusal to open `Number`, the lost worker and the correction on 8 September.
- New in it is what the mix-up rested on. To the curator, the answer about the second correction sounded as if sums were impossible again.
- The refusal now stands where the short yes-or-no question led to it. The old account had counted that short answer as something that worked.
- The outcome now has the curator's question of 8 September: why must the record of the computation hang on each number? That led to plain matrices and to the design of Run B.
- It also says that the corrected page was announced on 8 September in a way that lost the curator again, and that the five rules stood in the plan for Run B from that evening.
- I checked these in the sources:
  - the end of the worker, in both transcripts and in the platform's record
  - the three attempts of 24 August
  - the worker of 27 August that had tried the library's vectors
  - the minutes of the Σ experiment
  - both blinded briefs

**Left out, though somebody may look for it**
- The four errors on record one by one: ⊕, the parser trap, Σ, and the forecast that was off by seven lines.
- The word counts of the messages, and the label `sigma-regained` as proof of the version.
- The smaller gaps in the library that the vector experiment found. They are in `libvector-report.md`.
- The order for the Astra review that an interrupt swallowed on 8 September.
- The comparison with a worker that the coordinator ended itself, for which a notice did come.

**For `later.yaml`**
- The entry for 8 September under `08-30-claims-of-impossible` (the curator's question, `30b081851d`) is now mostly inside the episode. Only the retired sentence on `opr +` (`b9c8ee33e5`) is still later matter.
- The entry for 8 September under `08-30-link-in-a-long-message` is partly inside too. What remains is the wish for files instead of paths (8ff36487-6364.1,4).
- 8 September, 23:00: the curator asked for the "five step approach" (de6a6acb-d0b7.1), and the coordinator put in the five rules of 30 August instead (`744188b178`). `09-08-run-b-brief` tells this.
- 9 September: both runs made the list of mechanisms (`735de61ed1` for Run B2, `bb2f57f790` for the import of Run B).
- Day not looked up: the revival opened the library's `SUM` to types that can be added (`d846e3644`, R-44).
- Day not looked up: the finding that the library's `Vector` and `Matrix` carry a program's own type in full was retired (R-52). R-53 now describes the lawful way differently: the dot product and the matrix products run as methods, while adding and scaling fail.

The cut: fits, except that the swallowed order for the Astra review in `08-30-dead-worker` belongs to 8 September, beside `09-08-blinded-run`, and is told in neither that account nor this one.

**cut.** The account now has 1,156 words in its text fields (from 2,124), and `episode.py` calls it sound.
I mended what the reader found about the opening (the fault with `Vec` and `Mat` was the page's reason, not the notation) and about the brief with ways to begin with. The library is now told in the past tense, so August is not taken for today; its later changes stay out by the brief and belong in `later.yaml` (d846e3644c, 27 September).
Given up, though I would have liked to keep it: the three barriers in detail, the 25 percent that Σ cost per step, and that Astra's program and the blinded run found the same import.
Also gone: the platform's launch text that says to call a worker running, the seven-minute comparison, and the curator's remark that each of their corrections led to the language's own way.

## 09-08-blinded-run

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/09-08-blinded-run.yaml`. `episode.py` calls it sound, and nothing is committed. It has about 1,780 words, uncut as the brief asks.

**What changed against the old accounts**
- It now follows the order of the days: two stopped launches, the talk about "here or in a container of its own", the refusal of backups by hand, the start, the run, the two reviews.
- New are the curator's hesitation between cheap and equal, how the run worked, and what the review of Astra's program found. Neither old account told that last part.
- New under `open`: the hook saved nothing during the 82-minute run. Also, the second review wrongly faults the HTML article, because its reviewer had been sent to the first draft of the brief.
- The method in six points is kept, slightly shortened.

**What I left out that somebody may still look for**
- The correction of the page on Vec and Mat, and the lost order seen as a fault of interrupts. Both are in `08-30-dead-worker`, and here the lost order has one sentence.
- The coordinator's summary of the Astra review in which the curator got lost (072f2733-e928, b2398b2d-f55c), and the wish for files instead of paths on the phone (8ff36487-6364).
- The five rules of method in full, which are in `09-08-run-b-brief`, and the merge of the gap lists, which is in `09-08-gap-ledger-merged`.

**About later days, for `later.yaml`**
- 2026-09-09: the curator called the reporting of each setup stage "useless" and no longer wanted a stop after a successful setup, only after a failed one (78d20d96-7dbc.1,4,6, 492842c8-adc5.1,2).
- 2026-09-09: Run B used the blinded run's branch and setup script again (0a2279cf-dd6c, commit 848dfd9f20). The blinded run had worked alone and done best, so prescribed delegation and recording duties went out of Run B's brief (46fd8cc1-dac1, 668f10ff-8ef5, b2631f51-e6e8).
- 2026-09-30: the article, the test programs and other files of the blinded run, 166 in all, were removed from the tree (commit 8ae89da31f). They are still in commit af4acf0a13.

The cut: fits. The sentences of 8 September in `08-30-dead-worker.yaml` on the lost order can also stay there, as a second case of what an interrupt swallows.

**cut.** The account now has about 1,100 words instead of 1,773, a little over the 1,000, and `episode.py` calls it sound.
I mended what the reader found: the two briefs were less equal than the note says, the title gave one reason for both stops, "formulas" are now "blocks", a setup script has to be tried on an empty machine, and the evening of 8 September is told.
I gave up, and would have liked to keep: how the order for the Astra review was lost (it is in `08-30-dead-worker`), that it checked all 228 derivatives against our five, and the curator's remark that not every setup line need be reported.
The reader's note on 14 September, when the gap in the backup was found again (0762de69-4c0b, b1536630-1148), lies beyond the days and belongs in `later.yaml`.

## 09-08-gap-ledger-merged

**anew.** The new account is written, and `episode.py` calls it sound: `/home/user/fortress/tmp/rewrite/episodes/09-08-gap-ledger-merged.yaml`. It has about 1,270 words, so the later cut has some 270 to take out. I committed nothing.

**What changed against the old account**
- It covers only 8 September and begins with the curator's question about what the two runs had left. It tells how the coordinator took stock, how Astra's missing archive was noticed through its `.gitignore`, and how the archive came in.
- It says that the coordinator's answer on precedence was wrong for `f()[i]`. It also says that the coordinator had passed on a claim of the blinded run as a fact, and the merge refuted it an hour later.
- It says that the review of Astra's program had already ruled on `x[i][j]` that afternoon. The merge confirmed this and found the cause.
- The old account said that each claim was run again. The new one says that the log holds no run of the programs that rows 5, 41, 75 and 78 name as proof. I checked this by comparing the rows with the log, and did not run the programs.
- The method is kept, checked against the worker's brief.

**What I left out that somebody may still look for**
- The whole second merge of 9 September: the 56 new rows, the cache that hides an overload error, and the table of which run met which gap.
- The note that both runs had the same limit on run time and none on model size (e10747b2-4411, commit 8be87655c7). `09-08-blinded-run` tells it.

**About later days, for `later.yaml`**
- 2026-09-09: Run B looked up two of its own errors in the ledger, rows 8 and 7 (63a97ad0-51ab, 83ce638f-0617).
- 2026-09-09: the second merge's log holds no run of the programs for rows 5, 41, 75 and 78 either (6f97fe3af0).
- 2026-11-23: the lost index, first in the list of repairs on 8 September, was fixed (f8b05668eb).
- 2026-12-08: row 83, the contested claim, was retired, since no attempt could reproduce it (afa2775d4c).

The cut: fits; the second merge belongs to the talk of 9 September, with `09-09-process-records`.

**cut.** The account now has 1,051 words, down from 1,308, and `episode.py` calls it sound; I committed nothing.
Mended after the reader: the form of the ledger was the coordinator's own, how many rows each source yielded (I counted them again: 54 from the project alone, 12 from the blinded run alone, none from Astra alone), and the names of the five statuses.
Given up, though I would have liked to keep them: the blinded run could have used workers and chose not to, and the review of Astra's program had already ruled that afternoon that `x[i][j]` is no limit of the design.
Also given up: the place of the fault in `Evaluator.java`, the separate section for the bytecode compiler, and the order to record a limit of the design if the coordinator was wrong.

## 09-08-run-b-brief

**anew.** The new account is in `/home/user/fortress/tmp/rewrite/episodes/09-08-run-b-brief.yaml`, and `episode.py` calls it sound. Its text has about 1,750 words, so the cut to some 1,000 is still to come.

**What changed against the old account**
- It is told in the order of time, from the curator's question on 8 September to the end of Run B. New in it are:
  - the split into a blinded run and Run B;
  - the curator's decision for the matrix design, against the advice to build both;
  - the decision to use the blinded run's session again, which the coordinator had advised against;
  - the coordinator closing the design question, with an offer to reopen it that got no answer.
- The gate of two skeletons no longer reads as if it found the right design. By the same brief, the coordinator's own run chose the form that Run B had rejected.
- The price of keeping no log is stated: the transcript replaced notes, but 74 of the 115 probe outputs came back incomplete.
- The rule to try the library's own types first is named as never restored.
- The reviewer's own text shows that the `.out` files and the table of contents both came into the brief from the review. It also shows that the reviewer asked git about the specification's PDF, but says nothing of that for the table of contents.

**What I left out that somebody may look for**
- The count of the 18 items to adopt (13 adopted, two refused, two missed, one not applicable). It stands in `09-09-informed-and-cleared-session` and in `reviews/run-b-phase1.md`.
- The exact word count of the brief after the review. The old account says 1,964; I count 1,967 and wrote "just under 2,000".

**About later days, for `later.yaml`**
- 2026-09-10: the curator had the missing table of items to adopt written into the article of the coordinator's run, and three claims corrected with it (fa0cb2a5-8bcf, 58dbd160-5784, fb713a6c-b462, d1ea5524-6a74; commit 4c199391d9). `09-09-informed-and-cleared-session` already tells this, so it may need no entry.
- 2026-09-24: the brief moved with its folder to `explorations/experiment/RUN_B_BRIEF.md` (commit 7bc8177a37).

The cut: fits. The comparison of the two runs stands in `09-09-informed-and-cleared-session` and the recovery of the records in `09-09-process-records`, so this account gives each only a few sentences. Missing in the former is that the two runs chose opposite designs for the derivatives; this account now says it.

**cut.** The account now has about 1,120 words in its fields of text, down from 1,788, and `episode.py` calls it sound.
From the reader's report I mended how the two runs compared, the duties the coordinator's run skipped, the records drawn later from the transcripts, the missing check in a fresh clone, and which of the five rules were really lost.
I gave up that the coordinator closed the matrix design to argument and got no answer to its offer to reopen it, and the curator's reasons of speed for choosing matrices.
I also gave up the 12 of 15 formulas that beat the best earlier versions, the earlier spellings compared for only six formulas, and the transpose found on the library's own types.

## 09-09-informed-and-cleared-session

**anew.** The new account is written to `/home/user/fortress/tmp/rewrite/episodes/09-09-informed-and-cleared-session.yaml`, and `episode.py` calls it sound. Its text is well over the 1,000 words, so there is room for the cut. Nothing is committed.

**What changed against the old account**
- It tells the run in order: the three conditions and the handover before the compaction, the three trial programs, the early publication, and the curator's reminder that was read 41 minutes late. After these come Run B's end, the lighter review that the curator wanted, and the comparison.
- It says that the two sessions came to different designs for the derivatives, and what each design cost. The old account left this out, though the second run was justified by that question.
- It gives two outcomes that were missing: 10 shared gaps out of 55, and 12 better, 2 equal, 1 worse against the best earlier versions.
- Three errors are corrected:
  - The claim about the range did not cost a pair. Only the claim about whole rows cost the two that were lost most clearly.
  - The claim about the range had been given to a worker, but with the failed spelling as the question.
  - Only the first publication came before the seven claims had been tested. The second already carried the correction.
- `open` now says that the two runs also differed in how they used workers, so knowledge and way of working can't be told apart.

**What I left out that somebody may still look for**
- The old account says that the cleared session read its way in for six minutes.
- It gives a figure of 102 probe outputs. The new one says only that the outputs were kept.
- From my own reading: the table added on 10 September gives one item, the fast pre-check, a reason written afterwards. Its closing tally of five missed doesn't fit its own rows, which show three. The account does not mention this.

**About later days, for `later.yaml`**
- 2026-09-14: the pattern was repeated on purpose, with Run C3 by the coordinator beside Run C2 in the other session (950ba089, 21372c78).
- 2026-09-14: `explorations/reviews/run-c2-vs-run-c3.md` ends by saying that the coordinator had not fully applied the lesson of B2. Three of C3's "Fortress cannot" rulings were habits and not probes. I did not look up the commit.
- 2026-09-14: the coordinator cited the section added to B2's article as its model when it appended a correction to Run C's design note after the review (3251afb6).

The cut: fits. The talk about the integration on the morning of 9 September stands in `09-09-process-records.yaml`, the making of the brief in `09-08-run-b-brief.yaml`, and the merge of the gaps in `09-08-gap-ledger-merged.yaml`, so each has only a sentence or two here.

**cut.** The account now has 1,125 words instead of 1,691, and `episode.py` calls it sound.
I mended the reader's main points: after the compaction the coordinator never opened the earlier reviews (I checked this in the transcript), and publishing before the check now stands as a fault. The cost of the design is now told by the training step, and the account says that git's ignore rule had kept Run B's outputs out.
I gave up these with regret: what each run's own gaps were, the two pairs equal and one worse against the earlier versions, and the unbuilt remedy for the cost. Also gone are the worker's three ways around the range claim, and that the curator also saw the two runs as a trial of two ways of working.

## 09-09-process-records

**anew.** The new account is at `/home/user/fortress/tmp/rewrite/episodes/09-09-process-records.yaml`. `episode.py` calls it sound and asks only about its length, 10,537 characters. I changed and committed nothing else.

**What changed against the old accounts**
- The records and the second ledger merge are now one account, since the curator ordered them together as two uses of what the runs had left.
- The old account said that the earlier checks "had hardly paid". It now gives the curator's words, "open to be corrected", and what the morning showed:
  - a gap that neither run had seen;
  - settled contradictions and corrected readings;
  - three refuted statements in Run B2's article.
- It now tells how the right form was found. The curator asked for the form that the project's own explorations already had, and only then did the coordinator look in the repository.
- New are:
  - what the records brought out;
  - the two gaps that all five ports had met;
  - the workers' token figures, which are not by one measure;
  - that no check of a record against its transcript is on file;
  - the curator's decision of 10 September that the model names stay.

**What I left out that somebody may look for**
- The result of comparing Run B with Run B2, and the table added to Run B2's article, stand in `09-09-informed-and-cleared-session`.
- The form of a ledger row, its status and class, the first merge and the question about `x[i]^2` belong to `09-08-gap-ledger-merged`.

**For `later.yaml`**
- 14 September: the same way was used for Run C, with record, ledger merge and review (6d749cd7-2c83, 3251afb6-5778; fbf459b0ee, 2b43a3e7ea). The second message has a small table of time and tokens across four runs.
- 15 September: the records had reached number 14 (42446e2536).
- 19 September: the coordinator planned to clean the model names out of committed files, although the curator had decided on 10 September that they stay (92e1e4d1-6085, 20c26119-3f37; the decision is fa0cb2a5-8bcf.1). The new `09-19-model-names` says that the curator "had yet to confirm" the exception. That was true of the handover notes, but the curator had already confirmed it in the talk, so that account needs a correction.

The cut: fits

**cut.** The account has 1,097 words now, down from 1,619, and `episode.py` calls it sound.
From the reader's report I took the result of comparing Run B with Run B2, with its cost, and corrected the first open point.
Given up: how the two runs contradicted each other on joining matrices, the August audit's finding that two of three claims of impossibility had a way out, and the tally of pairs.
Also given up: the ruling on ledger disagreements, the three lists in the table of gaps, and the coordinator's own exception for model names.
Left out on purpose: the adopt list and "Write it", told in `09-09-informed-and-cleared-session`, and the later use of the format, which lies after these days.
