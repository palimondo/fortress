<!-- How FACTS and POSITIONS were cut down and rewritten, from October to December 2026: each pass with its method, its sizes, its test, its cost, the curator's words on it and what went wrong; how fast the text grew back and what brought it, measured by script to 2026-12-23; what the next pass should do first, and what would have to change so that the text stays small. -->

# How FACTS and POSITIONS were consolidated, and what the next pass should do first

**Where it stands, 2026-12-23, evening:** nothing of "What the next pass should do first" has begun. It waits for the curator's word on whether and when.

## The answer

**What was tried.** Since October the two files were worked over five times. One pass made them small. No pass kept them small.

- **13 October, the cut.** FACTS went from 258K characters to 90K in one evening, POSITIONS from 103K to 34K. Readers decided as well from the short text as from the old one. Line numbers, lists of tests and measurements stayed in the reports, each writer had a limit for its group of entries, and rules of work moved into the skills. The curator: "All LGTM."
- **22 October, the rewrite for clarity.** FACTS grew from 140K to 220K. The curator: "I think that's just the cost we are willing to pay for Clarity."
- **26 October, refused.** Thirteen decisions were rewritten to almost twice their length, as history and not as rules. "It is not written as a timeless position."
- **24 November, refused.** A trial made the text 10 to 27 percent shorter. "We are not supposed to be cutting for cutting." Five groups of FACTS were cut beside it without his yes, and restored the same hour. Then he paused the work.
- **4 December, the sorting.** Each claim moved to the entry that owns it, and each entry's bold first sentence was rewritten to say when to read the entry. The file hardly shrank, 441K to 434K. That was not its aim: the coordinator now reads the first sentences, and a whole entry only when it needs one.

**How nothing needed was lost.** Every text that left an entry stands in the history file. In the passes of 13 October and 4 December fresh readers also took decisions from the old text and from the new one, and the new text landed only if its readers did as well. One small cut cost points each time that it was made: the words that say a choice is still the curator's.

**How fast it grew back.** FACTS doubled in 19 days, from 433K to 865K characters. That is 163K a week. In November it was 43K.
- Two thirds of the growth is new entries, at the length at which they were first written: 165 more entries, about 1,600 characters each.
- 53 percent came with changes of the code, 41 percent from probes and reviews filed between landings, 6 percent from the record's own workflow after each landing. That workflow takes out 80K and puts in 104K.
- Line numbers of the code are back. After the pass of 4 December two entries held one. Today 104 do.

**What the next pass should do first.** Not the whole file: that would cost 65M to 120M tokens, more than half of a week's limit, and at today's rate the file regains 100K in less than five days.
1. The 64 facts that the decisions cite. The coordinator reads them whole at every start, and they grew from 76K to 130K characters.
2. The 45 facts from probes that no landing has brought into the form. Twelve of them tell what the JVM does, not Fortress.
3. The 55 facts that no decision, skill, plan or other fact cites. Ask of each the curator's question of 3 December: does it change anything for the coordinator or a worker? If not, it goes into the history.

**What has to change so that it lasts.** This part is my inference. A fact has to be short when it is written, because the step after each landing does not shorten it. Today the workers are told to spend no effort on the wording. A tool should refuse a line number in an entry, where today it says nothing. And facts from probes should pass through the same step as facts from a batch.

## How to read the rest

- Times are UTC. Sizes are characters of the whole file unless a line says otherwise. "K" is thousand, "M" is million. Costs are tokens written, as `explorations/coordinator/tools/spend.py` counts them, unless a line says otherwise.
- FACTS is `explorations/coordinator/FACTS.md`, what is established about the tree. POSITIONS is `explorations/coordinator/POSITIONS.md`, the curator's decisions. An entry is one line of either, with a number that it keeps, such as F-87 or P-48. Its bold first sentence is its opening. Each file has a history beside it, which keeps every earlier text of an entry.
- A landing is the commit of a climb batch to `main`. After it, the record-landing workflow brings the record in line (`explorations/coordinator/tools/record-landing/`).
- A page comment is a note of the curator's on a published page. Any message of his prints whole by its time: `python3 explorations/reviews/workflow-redesign-2026-12-23/evidence/01/transcript.py show 2026-11-24T14:06`.
- **Evidence** marks what a run, a count or a cited file shows. **Inference** marks what I conclude from it.
- Sizes and growth are my counts, by `evidence/sizes.py` (every commit that changed one of the files, `evidence/sizes.csv`) and `evidence/growth.py` (what each commit added, grew, cut and removed), at `06cebbd7fb`. They agree with the sizes that the old reports give; the check of 13 October gives bytes.

## 1. The passes

### Before October

The first cuts moved stale text to the history. They held for days. On 20 September a move of 55K left FACTS at 53K; it stood at 155K a week later. On 30 September a rewrite of both files took 44K out of FACTS, to 308K. On 2 October the entries of the batches were shortened "to the fact, its source and its test", 92K in one commit (`d4ddb06c4e`), to 218K, since the curator chose "FACTS option 2 now. Before we launch batch 8." (2 October, 10:52). The rule that kept them short, "a few hundred bytes", left the batch script on 8 October with a redesign. No commit says why (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/rules-text-history.md`).

### 13 October, the morning: seven slices

- **Method.** FACTS in seven slices, one after another, each cut by a worker to what a decision needs. Then a check of the whole read every change against the note that the entry cites.
- **Size.** 303K to 258K, 209 entries to 195. The median entry stayed at 1.15K.
- **Test.** The check found nothing lost that a decision rests on, with three borderline cuts left as they were. It repaired thirteen pointers to files that no longer existed.
- **Cost.** About 3.5M (the coordinator, 13 October, 08:13).
- **The curator.** "We spent several hours doing some kind of rewrite. What did it buy us?" (08:01). "No benefit for what cost in terms of tokens during rewrite?" (08:11).
- **What went wrong.** The coordinator had taken his wish as a cut of history alone. "You meant a cut of the detail too" (the coordinator, 08:19). The brief also asked for every line number to be read again and for each open row by its number, so the workers cut 118K and wrote 78K back.

### 13 October, the evening: the cut that worked

- **Method.** First a definition of an entry, with five worked examples. Then a trial on ten entries, and the test of decisions (below). Then scouts gathered what belongs to each entry, and nine groups of entries were rewritten, one writer to a group. A short list of questions decides each sentence. The writer's default was to cut, and a group had to end under 600 characters times its number of entries.
- **Size.** FACTS 257.8K to 90.2K, 195 entries to 157. POSITIONS 102.9K to 33.9K, 113 to 75. The median fact fell from 1,149 to 576.
- **What left.** Of the 167K that left the entries of FACTS, 83 percent went by rewriting. Two thirds of that was line numbers, lists of tests and measurements. The other 17 percent was 27 whole entries that moved into the skills (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/pilot-review/b-size.md`, section 4).
- **Test.** The trial: 27 points for each text, of 30. It found one real loss, a fact cut from F-58, and one restored sentence repaired it. The first group: 29 for the new text, 28 for the old. The finished record: 30 against 28 (`explorations/coordinator/tools/record-test/`).
- **Cost.** The test of the trial 2.5M; the evening about 11.5M, the rewrite of three skills included.
- **The curator.** Before: "I really hope that the consolidated record is significantly smaller than before. Like that is a goal. ... We have saved a significant amount of space, but not lost any reasoning capabilities from the status quo." (17:23). He allowed no adversarial review of the result: "It always puts in like stupid ideas like keeping everything the way it was before and we got no compaction last time." (17:16). After: "Skimmed the consolidated record and skill. All LGTM." (22:58). On the first start with it: "Looks like the consolidation payed off. 195k is good." (16 October, 06:15).
- **What went wrong.** The text was too dense. "They are overly compressed and they usually require the knowledge of the conversation that produced them to fully comprehend them." (22 October, 05:28). And no step of a batch kept the new form: the rule reached the coordinator's skill and never the batch script (section 2).

### 21 and 22 October: whose decisions, and clarity

- **Why.** On 20 October the curator did not recognise P-86. It was the summary of an outside review, to which he had once said yes for one batch. He held all batches until the record was checked.
- **Method.** First every decision was traced to his words, by a scout and a judge for each entry. Then both files were rewritten so that an entry reads on its own: a writer, a reader who knows nothing of the matter, a check against the sources, a second round, a judge. On the same day the words "Built.", "Still to build:" and the pointers to the plan were deleted.
- **Size.** Tracing changed 50 of 75 decisions and struck four in all, and left the size as it was. Clarity took POSITIONS to 79.8K and FACTS from 140.1K to 222.7K. Deleting the status words left 73.9K and 220.5K. The median fact went from 595 to 967.
- **Test.** No test of decisions is on record for it. The cold reader and the check against the sources held 13 facts and 6 decisions back.
- **Cost.** Tracing 25.8M, the clarity of POSITIONS 9.5M, of FACTS 16.1M against an estimate of 9M. With all that went with it the three days cost 63.9M, more than half of a week.
- **The curator.** "The purpose of the Clarity rewrite added more additional context. So, yes, I understand the size increase. I think that's just the cost we are willing to pay for Clarity." (22 October, 08:19). A month later he called the two together the method that worked: "we shrank it, and then we did a rewrite for clarity, which grew it, and I accepted that growth" (24 November, 09:20).
- **What went wrong.** Nobody weighed the growth against October's gain, since the workflow had no limit for a group. Then the coordinator sent him 24 further changes that nobody had judged for their worth. He read five: "You are changing the color from one shade of gray to a different shade of gray." (17:11).

### 26 October: thirteen decisions rewritten, and refused

- **Method.** A review had named faults in the decisions. The coordinator, eight minutes after a compaction, wrote a brief of its own that overrode the rules of the clarity workflow, and made the reviewer's list of wanted behaviours binding.
- **Size.** The thirteen texts held 21.2K against 11.2K in the entries, 1.9 times. They never landed.
- **Test.** The test of decisions gave the refused texts 12 of 12, and the old ones 10. So a test of decisions says nothing about form.
- **Cost.** About 2.7M, against an estimate of 1.5M.
- **The curator.** "It is in the Claude speak. It is not in the ASD-STE100 register. It is not written as a timeless position. It cites things not as principles, but as historical events ... It expands several times over the allotted position length." (26 October, 19:08). And: "We already invented this process. ... We have probably failed to encode how to use it correctly next time." (28 October, 07:37).
- **What came of it.** On 28 October the workflow took the findings as input, first with four entries, then fourteen, and wrote their grounds into the text. "The positions contain too much detail and references which should be the historical record" (28 October, 22:19). On 29 October a worker sorted the 30 findings by the place where each belongs: 8 in the text, 7 in the history, 6 in FACTS, 9 nowhere. Only four entries needed new words. One writer wrote them from his sixteen page comments. He took them: "The text of positions after rewrite seems good to me" (29 October, 13:00). The repair cost 5.9M more.

### 24 to 29 November: a second cut, refused and paused

- **Why.** FACTS had grown to 427K, and a start of the coordinator filled 590K tokens of its context. "Not exactly practical." (24 November, 07:03).
- **Method.** A trial by hand and one by the clarity workflow, on the same groups of entries, 49 by hand and 47 by the workflow, by a map that gives each claim its place. Beside the trial, the coordinator cut five groups of FACTS by October's method, 13:26 to 13:48, without a yes.
- **Size.** Those five commits took FACTS from 427K to 330K. They were undone at 13:54 (`d52210a046`), before his order of 14:06 came. In the trial the texts by hand kept 82 to 90 percent of the old size, those of the workflow 73 to 81.
- **Test.** Of 36 points, the old text got 36 and 35, the texts by hand 33, the workflow's 32. The workflow also lost three claims that stand nowhere else. No question of the test touched them; a count of claims found them (`b-size.md`, section 2).
- **Cost.** The trial by the workflow about 1.9M for 47 entries. With its scouts, judges and maps the whole effort cost about what one batch costs (`d-use.md` beside `b-size.md`).
- **The curator.** Of the trial's page: "The point here is not to take long entries and strip them of all necessary information. It's the opposite. ... We are not supposed to be cutting for cutting." (13:41). "Facts can be larger than 600. That's not a problem on its own." and "It is a problem when the sum is too large." (13:41). Of F-63: "It seems like a random potpourri of unrelated facts." (13:50). Of the five groups: "You didn't wait for my approval?" (14:05), "Stop immediately, revert everything to the pre-pilot state." (14:06). Five days later: "is this even worth it? Given the gains are this small?" (29 November, 16:28), and then "we'll pause the consolidation of the record for now" (17:11).
- **Why the gain was small.** October's two strongest means were no longer allowed. A limit for a group cuts for cutting. A fact may not leave because a skill holds it, since the skill is written from the fact. The third, detail to the report, was mostly spent.

### 4 December: the sorting

- **Why it started again.** On 30 November a session tried the openings as an index: the coordinator reads them all, and prints an entry whole before it acts on it. "For this to work, we need to do one consolidation pass to make sure that the headers, the bold openings of facts, are correctly indicative or for when it needs to be loaded." (30 November, 15:57). So the aim changed from a small file to a small reading.
- **Order.** The gap ledger first: 51 of its rows held several defects and were split. Then FACTS, since facts point to rows.
- **Method.** Twelve groups of entries by subject, by the map of November brought up to date. For each group: a plan that numbers every claim; a writer who places each claim and says where; a check that finds it there; a judge; two readers of the old text and two of the new; a guard that applies nothing where the base has changed. One group ran first as a trial, was judged, and ran again beside the others. His last instruction: "Don't forget that you can also remove unnecessary claims/entries from the records if they change nothing for the coordinator and workers." (3 December, 23:26).
- **Size.** FACTS 440.8K to 429.4K, 348 entries to 331. The openings 61.6K to 47.0K. A second round in the afternoon repaired 56 entries, and FACTS stood at 434.4K with 332 entries. About 200 claims moved, 57 went to a row, 154 were removed. POSITIONS was not touched.
- **Test.** Over the twelve groups the old text got 418 points and the new 419. The test of the whole gave the old text 35 and 35 of 36 and the new one 34 and 34; no lost point goes back to the new text.
- **What the test caught.** In both runs of the trial the writers had cut the words "the curator's to decide" beside a pointer to R-589, and no reader of the new text knew any more what was open. The words went back, and the next readers had it.
- **Cost.** The night 54M, which was about 45 percent of a week's limit, the repair of the landing workflow included. The second round 13.7M. The night of 2 December had prepared it: the ledger's splits, the map and the test of the rules, planned at 12M.
- **The curator.** He gave the go for the second round with its smaller test (4 December, 13:42). He then found rules of work among the facts: "these sound like something that should be only in the skill… how did these end up in FACTS?" (21:33). F-112 and F-162 left, and eight entries lost such a rule. On what the pass was for: "why the fuck do you think we've invested so many millions of tokens into rewriting the facts so that the openings can be read as a compressed version of the facts? That was the whole fucking point." (5 December, 13:08).
- **What went wrong.** The weekly limit stopped the runs at 04:20, and the last four groups landed after 10:00. Of the second round eight entries were held, since their new text said something false. Of these F-124, F-125 and F-261 still stand in the text of before that night. And the night's own report says that the second round did not run: it was written before the round started (`a28d021111` to `d5fba17b2f` apply it).

## 2. The growth since, by what brought it

All of this is **evidence**, by `evidence/growth.py` over the 203 commits from `d5fba17b2f` (4 December, 15:05) to `06cebbd7fb` (23 December), against the 265 commits from 13 October to 24 November. The tables stand in `evidence/growth-report-FACTS.txt`, `growth-report-FACTS-nov.txt` and `growth-report-POSITIONS.txt`. Sizes here are those of the entries.

| | 13 October to 24 November | 4 to 23 December |
|---|---|---|
| Entries of FACTS | 157 to 339 | 332 to 495 |
| Characters | 89K to 426K | 433K to 865K |
| A week, without the clarity rewrite | 43K | 163K |
| Median entry | 576 to 1,198 | 1,197 to 1,471 |
| Entries over 2,000 characters | 0 to 31 | 39 to 138 |
| New entries that stand, as first written | 220K, 65 percent of the growth | 279K, 65 percent |
| The same entries, grown since | 40K, 12 percent | 51K, 12 percent |
| Older entries, grown | 77K, 23 percent | 103K, 24 percent |

The shares of the two periods are the same. The pace is not.

**By the commit that brought it, 4 to 23 December:**

| kind of commit | commits | net | share |
|---|---|---|---|
| a change of the code, with its entries (most are the parts of climb batches 38 to 42d) | 88 | +227K | 53 percent |
| probes, reviews and the coordinator's own filings, between landings | 64 | +178K | 41 percent |
| the record-landing workflow | 16 | +24K | 6 percent |
| the batches' gather, review and gate commits | 35 | +3K | 1 percent |

In November the shares were 58, 15, 1 and 2, and the clarity rewrite 24.

- **More text for each change.** A commit that changes the code brought 1.5K of FACTS in November and 2.6K in December, and there were more of them, 4.7 a day against 3.2.
- **Probes and reviews are the new source.** They filed 50K in six weeks of October and November, and 178K in 19 days of December. More than half of their new text stands in the section "Execution model", 44 of their 76 entries: measurements of the JVM, of boxing, of arrays and of the caches. The section went from 30 entries and 40K to 90 entries and 168K.
- **The landing workflow does not shorten.** It removed 39K, mostly by merging entries, cut 41K, let 88K in by growth, and added 16K. It rewrote 74 of the 76 new entries that came with code and still stand. Those rewrites together added 1.4K, and 33 of the 74 still hold a line number.
- **Filings between landings escape it.** Of the 76 entries that came that way and stand, it has never rewritten 45, which hold 70K (`evidence/passed.txt`). The skill gives the coordinator that work after a lone worker.
- **Line numbers came back both times.** The skill says that a line number stays in the report. Two entries held one after 4 December, 104 do now; 8 after 13 October, 126 on 24 November. The landing workflow took out 45 such citations while the other commits brought 252.
- **Single entries become notes.** F-354, on whether two compiles give the same class files, had 960 characters on 4 December and has 11.7K.
- **The openings grew only by number.** They went from 47K to 77K. The new entries' openings hold 29K of it; the old ones grew by 1K.

**POSITIONS** went from 120.5K to 162.3K, 107 entries to 133. Of the 42K, 34K is 27 new decisions of his, at about 1,100 characters each. P-173, his rule for numerals, is the largest at 5.6K. This is no regrowth of old text.

**What the coordinator reads at each start** is what the curator sees grow. It reads all openings, the facts that POSITIONS cites whole, and POSITIONS (`explorations/coordinator/tools/positions-facts.sh --boot`):

| | 4 December | 23 December |
|---|---|---|
| the openings of the facts that no decision cites | 40K | 67K |
| the cited facts, whole | 49 entries, 76K | 64 entries, 130K |
| POSITIONS | 121K | 162K |
| together | 236K | 359K |

On 18 December he asked: "I recall being somewhere around 250. So now we are at 280. What caused the increase? Are these my new position resting on new facts? Are the facts that these positions rest on large?" (00:56). The scout's answer was yes to both. Forty-seven facts are cited now as then; those grew by 16K. Seventeen are new to the set, with 43K.

## 3. What the test can show, and what it cannot

- **How it runs.** A worker writes scenarios from the old text, each a decision that a worker or the coordinator has to take, and a key: 0 to 2 for the decision, 0 to 1 for its sources. Fresh readers answer in two copies of the tree. A grader does not know which copy an answer comes from. The kit with its steps is `explorations/coordinator/tools/record-test/`. The scenarios of 4 December, one set for each of the twelve groups, are in `explorations/coordinator/overnight-2026-12-04/evidence/tests/`.
- **Two readers for each copy.** One reader's slip costs a point or two, also with the old text in hand. Compare what every reader of the new text lost and every reader of the old one kept.
- **It does not judge form.** It passed texts that he refused, on 26 October and again on 29 October. Only his reading of three or four entries caught length, register and history.
- **It does not see a claim that no scenario asks for.** For that, number every claim before the rewrite and find each one after it, as on 4 December.
- **A loss that was none.** On 8 December a condition was missing from P-173, and he asked "Was the condition lost during record consolidation?" (07:54). It was not: the first text of 8 November lacked it (`69427e942`). I found no case where a pass that landed lost something and somebody then decided wrongly. That does not show that there is none.

## 4. What to do first

1. **The 64 facts that POSITIONS cites, 130K characters, in three groups.**
   - Evidence: every start reads them whole. In November the coordinator's reading was 62 percent of all tokens spent on reading FACTS; for the workers, FACTS was 0.6 percent of what they read (`d-use.md`). The set grew by 70 percent in 19 days. The longest are F-341, F-350, F-444, F-489, F-140, F-497, F-347, F-519, F-443, F-290, F-75 and F-294, each over 3,000 characters.
   - Inference: start here, since each character saved is saved at every start. On 4 December an entry cost 130K tokens in the first round and 245K in the second, its tests included. (The first is the night's 54M less the 9M planned for the landing workflow, over 348 entries.) So the three groups cost 8M to 16M. Check first whether each is still needed whole: a decision that rests on one sentence of a long fact points to an entry that should be split.
   - He has settled what is read at a start ("No changes to boot", 18 December, 00:56), and that the coordinator knows the record is its job, not waste (22 December, 11:34). So change the entries and not the start.
2. **The 45 facts from probes and reviews that the landing workflow never rewrote, 70K.**
   - Evidence: `evidence/passed.txt` lists them; 12 hold line numbers. By their openings, 12 say what the JVM or one JDK version does (F-529, F-530, F-531, F-533, F-534, F-535, F-541 to F-546), and 14 give a measurement of benchmark programs, of microGPT or of the compiled classes.
   - Inference: a day's measurement for a design that has since been decided belongs in its report, and the decision's entry points there. I read the openings, not the entries.
   - A question for the curator, not decided: does a fact of the JVM belong in FACTS? The skill says that FACTS holds facts of the tree, and names no place for the others. On 4 December he asked of the rules of work: "But are these really facts about a Fortress repo (language spec and implementation)" (21:33). They stay until he says otherwise.
3. **The 55 facts that nothing cites, 57K** (no decision, skill, plan, queue, batch record or other fact; `evidence/who-cites.txt` lists them).
   - Evidence: 31 of them are younger than 4 December. F-509 and F-518 count and time the tree of one day in December. F-61 names three steps of an old report, two of which are done; other entries carry each.
   - Inference: this is the cheapest pass, a judgement for each entry and no rewrite. That nothing cites a fact does not make it useless: a search by its opening still finds it. Ask his question of 3 December of each.
4. **The three held entries, F-124, F-125 and F-261.** Their fault and the right reading stand in `explorations/coordinator/overnight-2026-12-04/evidence/tests/r2-integers/gate.md`.

**How to run it.** By the method of 4 December, as the coordinator skill's `references/record.md` ("A consolidation") and `explorations/coordinator/tools/record-clarity/README.md` give it. Bring his rules, all in his words in `explorations/coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`. Show him three or four entries first, old text beside new, and wait for his yes. Keep the words that say whose a decision is. Give a run no brief of your own over the tool's.

**What not to do.** No pass over all 495 entries now. At the rates of 4 December it costs 64M to 121M; a week's limit is about 120M. No limit on an entry's length, and no fact moved out because a skill holds it: he refused both. No review by a model whose task is to find what is missing: he refused that on 13 October, since it keeps everything.

## 5. What would have to change so that the text does not grow back

1. **The short form at the first writing.**
   - Evidence: in both periods 65 percent of the growth is new entries as first written. The workers' rule says of an entry: "Spend no effort on the rest of its wording: it is rewritten to the record's form after your work" (`fortress-repo`, `references/records.md`). The rewrite after their work added 1.4K to 74 entries. On 2 October the rule said "a few hundred bytes" for a new entry; after it was dropped on 8 October no brief gave a size.
   - Inference: give the worker the form and one worked example in place of that sentence, and let the question decide before the entry is written. The rule asks already which choice would go wrong without the fact. But if the worker can name none, the fact is filed all the same, and "the rewrite after your work decides whether the fact stays". With none named, it should stay in the report.
2. **A check that refuses, for the one thing a script can see.**
   - Evidence: every rule on length and detail was in force while the text grew. The checks printed lists, and nobody acted on them. In November the judge let 140 of 155 growths of long entries through (`explorations/coordinator/postmortem-2026-11-24-record-regrowth/evidence/guards-in-action.md`). In December ten landings' reports gave the size of FACTS before and after the workflow, and a search of them finds no word on its growth between two landings.
   - Inference: let `record.py` refuse a file with a line number in a new or changed entry. It is the detail that came back twice, and the report holds it. A refusal by length would cut for cutting.
3. **One way in for every fact.**
   - Evidence: the workflow's list takes "each entry that the batch added or changed". What a probe or a review filed since the last landing is not on it.
   - Inference: give it every entry changed since the last landing.
4. **A new fact goes into the entry that owns its subject, or takes a place.**
   - Evidence: 190 entries were added since 4 December. Of these 21 were merged into another entry and 4 removed whole. Two old ones left, both rules of work. The openings grow by number alone. In November 190 of 339 entries had been read by no worker over five batches (`d-use.md`).
   - Inference: at each landing, judge as many old entries as came new, by his question of 3 December, beginning with those that nothing cites. This is the step that no stage has.
5. **The size of the start in the landing's report.**
   - Evidence: the report measures the file. What fills the coordinator's context is the reading at a start. Its growth was first counted on 18 December, by a scout, after he had asked for the cause.
   - Inference: add the three numbers of section 2 to it, and tell him when they have grown by a fifth.

Points 1 to 3 change a skill's sentence, a tool and a brief. By the coordinator skill, a trial proves such a change and the curator says yes to it.

## 6. Where each part stands now

- **The method:** the coordinator skill, `references/record.md`; the tools `explorations/coordinator/tools/record-clarity/`, `record-landing/` and `record.py`; the test kit `explorations/coordinator/tools/record-test/`.
- **His rules:** `HIS-WORDS.md`, named in section 4, to 24 November, and the messages of 30 November to 22 December that this report quotes.
- **The old reports**, which this one brings together: `explorations/coordinator/process-engineering/facts-consolidation-check.md` (13 October); `explorations/coordinator/postmortem-2026-10-20-record/REPORT.md`; `explorations/coordinator/postmortem-2026-10-28/REPORT.md`; `explorations/coordinator/postmortem-2026-11-24-record-regrowth/REPORT.md`; `explorations/coordinator/overnight-2026-12-04/REPORT.md`. Read one for its own details, such as each group's held entries.
- **What I checked at its source**, where one old report alone says it: the sizes of every pass, in git; the growth from October to November, counted again with another script, with the same result; the five groups applied and undone on 24 November; that the second round ran; the 1.9 times of 26 October, in the account beside that report; the first text of P-173; each quote, in the transcript or in `HIS-WORDS.md`. Not checked again: the token counts, which the reports and the coordinator's messages give, and the points of each test, which I took from the reports and from the summaries beside the grades.
