<!-- FACTS: what the arc (`first/arc.yaml`, its part `known`) and the control sample (`desk-control/report.md`, its section 5) say we know, claim by claim, with what each stands on. Checked at commit 842fea5e91; the talk was searched up to 2026-12-31T16:00 UTC. -->

# FACTS: what the two answers say we know, and what it stands on

"Fields" is the arc; the name in code style is the point in it. "Text" is the control sample. Times are UTC, K is a thousand characters. These short names stand for folders:

- `PE/` is `explorations/coordinator/process-engineering/`.
- `QW/` is `PE/question-walkthrough-2026-12-25/evidence/`.
- `roles/` is `explorations/coordinator/batch-roles/`.
- `tools/` is `explorations/coordinator/tools/`.
- `record.md` alone is `.claude/skills/coordinator/references/record.md`.
- `records.md` is `.claude/skills/fortress-repo/references/records.md`.

**What I counted myself:** the size of FACTS at the last commit of each day, the length of the new entries of climb batches N to 13, the entries with a line number, the use of facts given in briefings (the old script, run again), and the citations of removed facts. Everything else I read in the report or the message that is named.

## In short

- Most claims hold. Four would lead somebody wrong as they stand: the size limit (claim 2), the landing's sharper check (claim 5), "asking the author" (claim 4), and two of the things that "nobody has tried" (claims 15 and 17).
- No remedy of 25 and 26 December for what comes in has met a whole batch. I found no climb batch after 46 in the tree or on any branch.
- The boot that the skill prescribes is not the one that the curator last asked for. Neither answer says so.

## The claims on which most would be built

### 1. Cleaning the file does not keep it small

**Who:** fields (`a-clean-up-does-not-last`) and text.

**Shown,** by the sizes in git:

| Cut | Size before | Size after | Back at the old size |
|---|---|---|---|
| 2 October (`d4ddb06c4e`) | 311K | 218K | nearly: 302K on 12 October |
| 13 October (`b67abe3d26`) | 302K | 90K | 7 November, 301K (`d131d92c5e`) |

On 29 December it held 992K (`7443a5ad3c`). The cause that both give is shown too: about two thirds of the growth is new entries at the length at which they were first written (`PE/record-consolidations-2026-12-23/REPORT.md`, section 2).

**Shown for less:** the fields say that the idea fails "while facts come in faster than they leave". That is an inference. No cut has ever been made with the entrance closed, so nobody has seen the other case.

**Today:** no clean-up is ordered. `.claude/skills/coordinator/references/consolidation.md` says how one is done.

### 2. A size limit where facts come in slows the growth

**Who:** fields (`a-measure-where-facts-come-in`: "works"). The text lists it under "does not work", and says elsewhere that it alone worked and that this is no proof.

**Shown for the length of new entries, and better than either says.** I counted the commits of the single rungs:

| Batches | Rungs | New entries | Median length | FACTS grew per rung (mean) |
|---|---|---|---|---|
| N and 7b, before the limit | 8 | 13 | 2,709 | 5.3K |
| 8, 9 and 10, under the limit | 12 | 12 | 1,176 | 1.5K |
| 11, 12 and 13, after it was gone | 14 | 14 | 1,957 | 2.3K |

- The limit came with `6a9661477e` on 2 October. It went with `e020159857` on 8 October, whose message does not mention it.
- **It was never kept.** It asked for "a few hundred bytes", and the shortest of the twelve entries had 1,026 characters.
- **The text's comparison by days misleads:** "19K in five days, and 46K in the two days after". No batch landed between 3 October, 10:58, and 9 October, 03:15, and three landed on 9 October. Per rung the growth rose by half.
- The same redesign changed much else, so the limit may not be the only cause.
- I found no test of whether later work was as good.

**Today: not in force, and refused.** The curator said on 24 November, 13:41, "We are not supposed to be cutting for cutting", and on 30 November that hard limits "would be just cargo cult tokens with no value" (`5713c0ea-260e`). `record.md:25` says "No size is a target". What stands now is a softer form: a worker hands a fact over "in a few lines" (`records.md:23` and `:123`, since 26 December). No batch has run by it.

### 3. A fact that the briefing names by number reaches the worker

**Who:** fields (`a-fact-given-by-number`) and text.

**Shown that it is read.** I ran the script of the report again (`QW/scripts/ways.py`) on the transcripts that are on the disk now. It found 232 agents, where the report had 222.

- 230 of 235 facts given were printed. The report says all 213.
- 175 of the 230 were named later in the work, 76 %. The report says 77 %.
- Of 1,548 facts met in other ways, 509 were named, 33 %. That is the report's figure.

**Shown for less: that it helps.**

- A planner gives what fits, so part of the gap is natural. The text says this, and the fields do not.
- Over the rungs without a finished patch, those with a fact in the briefing had hardly fewer faults: 0.81 against 0.94 a rung in climb batches 14 to 41, and 1.29 against 1.32 in 42 to 45 (`QW/17-would-the-facts-have-helped.md`). Neither answer gives these numbers. The groups were not drawn at random.

**Today:** a fixed step, in force. The worker's first reading is in `roles/rung.md`, "Your briefing", and the script is `tools/facts-extract.sh`. The planner's part is a text, `roles/planner.md` (`badc47b350`, 25 December), and no planner has worked by it yet.

**Passed over:** yes, by the planners. From 8 October to climb batch 46 a briefing held 0.5 to 2.3 facts on average, after 8.5 before (`QW/16-facts-by-reference.md`). In the last run of the script, 102 of 232 agents had none.

### 4. The question whether anybody needs the fact

**Who:** fields (`the-question-of-need`: "nobody looked"). The text has it under "does not work", as "asking the author whether the fact is needed".

**The fields are nearer. The text describes the remedy wrongly.** The author is not the one who is asked. The worker hands in what it found or "none", and the batch's record writer judges each draft (`roles/rung.md:38`; `roles/record.md`, "The pass over FACTS", since `a5a2c8e23f`, 25 December, 21:40).

**What is shown so far:**

- At climb batch 46 the writer refused 1 of 15 drafts, and 1 of 16 at batch 45, before the question stood (`explorations/reviews/batch-46-review.md`, section 8).
- The workers of batch 46 had ended before the question came. So its first half is untried, and its second half was tried once, on drafts of the old kind.
- The same review read the twelve new entries by the question: seven are what it is for, one is half, four are not. The writer had kept all twelve, most with the sentence "The choice that a later worker would get wrong". The review says that this formula "answers the question in form".

**The fields say that an earlier form of the question failed "probably because whoever hands in a fact always finds a reason".** This is a guess, but that review supports it.

**Today:** in force as a text in two role files and in `records.md:116`. The check at the next batch is promised to the curator (`explorations/coordinator/HELD.md:118`).

### 5. The record landing does not keep FACTS small and does not find old false sentences

**Who:** fields (`the-landing-as-a-brake`) and text ("a sharper sentence for the record landing's checker").

**Shown for the size.** From 4 to 23 December the landing took out 80K and put in 104K, so it added 6 % of the growth (`PE/record-consolidations-2026-12-23/REPORT.md`, section 2).

**Shown for less, on the false sentences.** The sharper order was tried on two old landings. It did miss the four faults that it was made for. Neither answer tells the rest: the same two readers reported 48 other faults that those landings had left, 31 and 17. In 19 entries of FACTS and POSITIONS such a fault still stood, and was corrected (`QW/18-what-the-landing-leaves.md`, section 6; `680e900510`). They wrote 0.47M and 0.72M tokens. Whether the new order or only the second look found them, nobody has compared.

**Today:** the landing is a workflow in force (`tools/record-landing/`), and its checker still reads a standing entry only for subject, form and direction. Since 31 December it checks rows of the ledger for truth (`11216ac1ad`), and no landing has run since. For entries, the clarity workflow took the place of the change (claim 6).

### 6. The clarity workflow makes facts true, because it reads each sentence at its source

**Who:** fields (`sources-read-again`: "makes facts true and lasting") and text.

**Shown that it finds misleading sentences:** in 11 of 16 facts and in 14 of 26 (`QW/18-what-the-landing-leaves.md`, `QW/19-the-batchs-own-facts.md`). One assessor set the mark each time, and no worker is known who was misled.

**"True" is shown for less:**

- The judges held back five of its new texts at batch 46, because a sentence claimed more than a run showed.
- The review of batch 46 then read five finished entries against the code, and two of them, F-675 and F-671, still held a wrong or incomplete sentence (`batch-46-review.md`, section 8).

**"Lasting" is only said,** by the fields. The passes are from 25 and 26 December, and no code has landed by a batch since.

**The price:** about 300K tokens an entry for the sixteen long ones, 203K for the 29 of batch 46. The fields give the first and the text the second, and both are right. The 29 entries became 21 % longer.

**Today:** in force as steps 4 and 7 of "The landing" (`.claude/skills/coordinator/references/batch.md:104` and `:107`), to be started by the coordinator. **Passed over:** yes. The sentence that said when to run it was cut on 5 November. It ran once more in December, for the sorting that the curator had ordered, and on 25 December the coordinator did not think of it for the facts from beside the batches (`QW/13-why-the-clarity-workflow-was-forgotten.md`). Seventeen older facts still wait for it (`HELD.md:123`).

### 7. What a fixed step loads is read, and what a rule tells the coordinator to look up mostly is not

**Who:** fields (`a-step-and-not-a-rule`). The text has half of it, as "the coordinator's promise to search fails each time".

**Shown, but the two numbers of the fields do not belong side by side.** 22 of 25 is one file, `delegating.md`, over all models. 33 of 192 is one model, Opus 5.5, over eleven kinds of work. The fair pair stands in the same report: that one file was loaded in 12 of 28 cases before the step named it, and in 22 of 25 after (`explorations/coordinator/postmortem-2026-11-16-light-boot/ANALYSIS.md`, section 1). So a step doubles it. All of this is about parts of the skills, not about facts.

**The corrections, 2 in 202 and 19 in 398,** are shown, over three models and different work. They compare FACTS and POSITIONS together with neither of them. Which of the two helps is not known (`QW/15-why-we-work-this-way.md`, "Nobody knows").

**That the promise "failed each time"** is said by the coordinator. A count supports the direction: it had not searched in 38 to 79 of 100 cases, by model (the same file, section 2).

**Today:** the steps are `.claude/skills/coordinator/SKILL.md`, "The boot", and the hook `.claude/hooks/after-compaction.sh`.

### 8. Whether facts make better plans and decisions, nobody has measured

**Who:** fields (`whether-facts-make-better-plans`) and text.

**Holds.** I searched the notes under `explorations/coordinator/` and `explorations/reviews/`, INDEX and the talk since 15 September for "better plans", "planning ability" and the like. I found only places that say that it was never measured. The search went by words.

**For workers the gain looks small:** of 40 faults a missing fact would have prevented one, at most two (`QW/17-would-the-facts-have-helped.md`). One reader judged it. The report itself allows up to about 17 %. It counts only faults that somebody found.

**What points the other way:** of 35 facts drawn at random, 12 had shaped later work, among them two batch plans (`QW/03-which-facts-changed-work.md`). The text has this and the fields do not. It is one reader's sorting, and the true share can lie between a fifth and a half.

## The other claims

### 9. Fresh readers who decide cases show whether a new text is as good

**Who:** fields (`a-test-by-decisions`) and text.

**Shown for harm that the cases ask about.** It caught a claim cut from F-58 in October, and the words "the curator's to decide" in December (`PE/record-consolidations-2026-12-23/REPORT.md`, section 1).

**Its limits are shown too:**

- On 24 November three lost claims passed it unseen.
- On 26 October it gave 12 of 12 points to texts that the curator then refused.
- One reader's slip costs a point or two. So 30 against 28, or 34 against 35, says only "no clear difference".

**The text's further claim,** that a short text serves decisions as well as a long one, rests on the two passes of 13 October and 4 December. The cut of 24 November lost about three of 36 points. So it holds for those texts and not for shortening as such.

**Today:** a rule in `consolidation.md:11` with a kit in `tools/record-test/`, and no step that runs by itself. **Passed over:** the clarity rewrite of 22 October has no such test on record.

### 10. Permanent numbers and one tool that writes

**Who:** fields (`numbers-instead-of-copies`). The text names it under what held.

**Shown.** I looked at the live texts that cite facts: the skills, the roles, the tools, the ledger and PLAN. Nearly every number still stands in FACTS. The leftover that I found in a live instruction is F-415, in `explorations/coordinator/climb-batch-workflow.md:72`. A few more stand in INDEX, in one brief's example, in the manifest of batch 46 and in old pages.

**Today:** a script, in force. `tools/record.py remove` refuses while a pointer to the entry remains, so part of what the fields ask for is done by the tool. F-415 shows that it does not reach every file, so the search by hand is still needed.

### 11. A claim from reading the code is tested by the smallest program

**Who:** fields (`a-run-before-it-counts`).

**Shown, on gaps of the ledger.** Of 15 claims, 12 held (`PE/rows-by-reading-run-2026-12-04.md`). The claim on Σ stood from 24 to 30 August and fell after 19 minutes of a worker that had not been told of it (`PE/workbench/accounts/episodes/08-30-sigma-and-vectors-on-the-page.yaml`).

**"For 'impossible' it takes a worker that is not told the claim" is in force nowhere.** It stands as advice in `explorations/navigation-retrospective.md`. I searched the skills and the roles for it and found nothing. The case after it, a library "cannot be reused", went the same way in September (text, section 2).

**Today:** for the ledger, a rule: a row is only for a gap that a run shows (`records.md:139`). For FACTS, `record.md:31` asks only that the entry name its kind of evidence. By a search for these words, about 100 of 529 entries say "read in the code" and 38 "inferred". Nobody has counted how many rest on reading alone.

### 12. Printed lists and general sentences change nothing

**Who:** text.

**Shown.** The list of long entries grew from 228 to 285 in November, and nobody acted on it (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md`, `:18` and `:94`). The general order to compare entries missed the known case in two runs of two, and a script that put the two sentences side by side led to it in two of two (`tools/record-landing/evidence/contradicted-entries-2026-12-11.md`).

**Today:** that script is in force in the landing. The list is still printed too, and 508 of 529 entries are over its measure of 600 characters. `record.md` says that it "asks for nothing".

### 13. Smaller claims of the text

- **232 of 249 batch workers and checkers have fetched facts:** said by `QW/05-openings-against-whole-facts.md`, which took it over from another report and did not count it again. I did not either.
- **Words that say that a choice is still open grow old, 44 of 63 on 8 December:** shown, by one sweep (`explorations/reviews/open-markers-sweep-2026-12-08.md`). Twenty entries hold "has not decided" today.
- **Nobody has measured whether better wording helps:** holds. `PE/record-landing-2026-12-25/REPORT.md`, line 163, says the same.
- **Some seventy entries that batch 46 changed in part were not read at their sources:** said by the report itself, and I found no later reading. The threshold is 40 changed words (`tools/record-clarity/unpassed.py`).
- **The start of 29 December was not checked for what it missed:** holds. There is one possible case. On 31 December, 08:35, the coordinator admitted that an answer which it had asked the curator for stood in part in its own skill (`ab5a6139-5951`). Whether the short start caused it, nobody knows.

## What nobody has tried

14. **A limit on what a start loads, enforced by a tool** (fields, `a-limit-on-what-a-start-loads`). **Holds.** `tools/positions-facts.sh` cuts its output into parts of 28,000 bytes, and nothing limits their number. The boot has only the sentence "add nothing to it that can be looked up" (`SKILL.md:213`).
15. **Refusing a fact that a test or a comment already tells** (fields, `what-a-test-already-tells`, and text). **Wrong in part.** The half about tests is an old rule: question 1 in `record.md` asks whether a test holds it already. `roles/record.md` says since 25 December that a repair's "test and the closed row hold that, and the draft does not go in". On 26 December three entries left on this ground, F-295, F-233 and F-261 (`QW/19-the-batchs-own-facts.md`). **New and untried** are the comment in the code, and that the writer notes for each draft what a worker would see without it (`batch-46-review.md`, section 8). I found no decision on that in `HELD.md`, `PLAN.md` or the review queue.
16. **A program that refuses a line number in an entry** (text). **Holds.** `record.py` has no such check. There is only the rule in `roles/every-role.md:23` and step 7 of `roles/record.md`, both from the night of 25 December. By my count, entries with a line number went from 2 on 4 December to 104 on 23 December. They fell to 54 by 26 December, and 54 it is today.
17. **A small start compared with the full one** (text). **Wrong in part.** The light boot from 22 October to 16 November was a small start, and the comparison is the one of claim 7, 19 in 398 against 2 in 202. A start with the decisions alone has indeed not been tried: from 16 November to 5 December the facts under the decisions were read too (`PE/kaizen-timeline-2026-12-31/evidence/the-boot-since-summer.md`).
18. **A signal when the tree changes under a fact** (text). **Wrong in part.** For a fact that names a ledger row there is one: `ledger.py landing-check` and the landing's evidence show it when the row closes. For a fact that names a method I found none, in `record.py check`, `landing-check` or `evidence.py`. This matters more since line numbers give way to names: a moved line was noticed, and a renamed method is not.
19. **Judging at each landing as many old entries as came new** (text). **Holds.** No step does it. The only way out by rule is for an entry whose row the batch closes (`roles/record.md`).

## What is in force and stands in neither

- **Two boots contradict each other.** `SKILL.md`, "The boot", step 4, orders the facts under the decisions whole and POSITIONS whole. On 29 December the curator asked for openings only (`a9765526-469f`) and for the titles of the decisions (`c9041940-18ba`). The boot note in the tree says "no `--grounds`" (`explorations/coordinator/BOOT.md:15`). The facts under the decisions are 71 entries with 148K today. The curator has not said which boot becomes the rule.
- **The planner reads what the coordinator no longer reads.** `roles/planner.md` orders the long load, about 200K tokens. It has a reason: the curator's words of 25 December, 22:23, in `QW/20-what-he-ordered.md`. It has no result yet.
- **The reviewer also checks each new entry against the code as landed** (`roles/reviewer.md:15`). So up to five readers look at a batch's fact: the record writer, the clarity workflow, the landing's writer and checker, and the reviewer. Whether the landing's own fact writer and checker should go is an open question (`HELD.md:104`).
- **The threshold of 40 changed words** in `unpassed.py` is the coordinator's number. Its reason is the price of an entry. Nobody has looked whether the faults lie above it, and it waits for the curator (`HELD.md:106`).
- **A gain measured on a build that favours a named library function is no design** (P-190; `record.md:31`; `roles/record.md`, point 3). The reason given is that a review once proposed such a build again.
- **Two facts hold figures that every landing changes,** F-53 and F-240 (`roles/landing.md`, point 3). That is an exception to "evergreen", and `record.md` allows it for a count that stands in one place.
- **The fixed order of eight parts in the body of a fact** (`record.md`, "An entry of FACTS"). Its source is the pilot of the sorting of 4 December and a ruling of the coordinator (`.claude/skills/coordinator/references/sources.md:680`). I found no result that shows a use of the order itself.

## Where the two would lead to opposite acts

1. **The size limit.** By the fields somebody would put it back, since it "works". By the text they would leave it out. **The text is right about the act,** because the curator refused such limits twice. The fields are right about the effect. What follows is to ask for a short hand-over in words, and to measure the length at birth, where 1,176 was reached once and batch 46 stood at 2,041.
2. **The question of need.** By the text somebody would drop it as failed. By the fields they would wait for the next batch. **The fields are right.**
3. **The landing's check.** The fields call the idea open. The text says that the way failed and points to the clarity workflow. **Neither is enough to act on,** since the 48 other faults are missing in both. A second look at the landing did find something, for about an eighth of the price of the clarity run over batch 46.
4. **A short text.** The text lists short texts under "works", and both list cleaning under "does not work". Somebody could cut again on the first, or never again on the second. **Both hold for different aims:** a cut makes the start smaller for some weeks without worse decisions, and it does not stop the growth.

## What I would hand to whoever writes the instructions anew

1. Work on what comes in and on what leaves, because every cut of the whole file grew back. **Sure.**
2. Put what must be read into a fixed step, and name each fact by its number in the briefing, because this is read nearly always and a general rule mostly is not. **Sure that it is read; not known whether the work gets better.**
3. Keep the question "what would a later worker do wrong without it?" with the record writer and not with the author, and have the next batch count drafts, refusals and lengths before anything is built on it. **Sure that it is untested; that it will work is open.**
4. Hold each new sentence against its source before others read it, and expect that this makes the file longer and still leaves some faults. **Sure for the finding of faults; one assessor judged how grave they are.**
5. Do not bring back a limit in bytes, which shortened entries but was refused by the curator, and settle with them which of the two boots is the rule. **Sure.**

## What I did not check

- I did not recount the 288 pieces of work, the 40 faults, the sample of 35 facts, or the counts of 16 November. I read their reports.
- The run of `ways.py` covers only transcripts that are still on this disk. Its sorting into workers and checkers is rough, so I give no numbers by role.
- New entries in claim 2 are told from old ones by the first 60 characters of their titles. An entry with a changed title counts as new.
