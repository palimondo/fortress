<!-- What the builders of the Fortress revival were told, from August to 26 December 2026: the first prompt of every rung worker by script (58 prompts by hand, then 343 rungs), with its length, who wrote what, how far it prescribes, whether it stands above the worker's skill, and each change of the process that touched it, with its reason. The prompts are older than the skill, each past fault added a paragraph, nothing was taken out, and the curator's asks for a lighter brief never reached the batches. Found on 30 December by three clones of the coordinator, for the question whether the batch's prompts override the skill. -->

# What were the builders told, from August to climb batch 46?

## From August to climb batch 10

My task: what builders were told from August to climb batch 10. I measured 58 hand-written builder prompts, plus the last launch of each of the 57 batch rungs. The transcripts of the first workflow (ladder rungs 1 to 8) are not in the backup, so I read its script.

**Answer: the prompts grew from about 4K to about 80K characters. The method was prescribed from the first day, and more in every step. No prompt in this stretch names a skill; the first one was written on 3 October, after batch 10.**

**The course (median characters; "places" = file:line and bare line numbers)**
- 23 Aug, clean ladder, 19 workers: 4.1K by hand, 6 steps, 8 forbidding sentences.
- 24–30 Aug, microGPT, 9: 3.9K, 5 steps, 2 forbidding.
- 11–15 Sep, APL and vocabulary, 14: 4.7K, 2.5 steps, 4.5 forbidding.
- 17 Sep, rungs 0 and 1 by hand: 2.3–3.5K. First workflow: about 3K of rules plus 0.8K for the rung.

| Batch | All | Script | Batch part | Own section | Extract list | Places | Forbidding |
|---|---|---|---|---|---|---|---|
| Repair, 18 Sep | 17K | 12K | 1K | 4K | – | 27 | 19 |
| 1 to 4 | 20–32K | 14–21K | 2–5K | 4–8K | – | 17–57 | 18–27 |
| 5, 6 | 43K, 38K | 21K | 6–7K | 16K, 10K | – | 73, 39 | 35–37 |
| 6b, 7, 7R, 7C, 6.5 | 39–61K | 18K | 3–10K | 7–22K | 10–12K | 26–57 | 34–50 |
| N, 6.5b, 7b | 74–103K | 19–22K | 12–22K | 29–45K | 11–15K | 38–69 | 53–82 |
| 8, 9, 10 | 69–82K | 25–33K | 14–16K | 16–21K | 12K | 30–68 | 63–73 |

What the extract command printed comes on top. I couldn't measure it, because workers sent it to files; it was planned at 10–15K tokens. The numbered steps sit in the script (11, later 18 with the rules), hardly ever in the rung's section.

**What each change did**
- **23 Aug, plan as contract.** Mine; he asked for less copying and more pointing (`76ddff2e`). "The plan is authoritative; do not improvise beyond it."
- **24 Aug, by reference, his order** (`340212ad`: "instead of restating everything"). The same microGPT mission was relaunched at 2.4K in place of 5.0K. It is the one change that made prompts shorter, and it didn't last.
- **17 Sep, first workflow.** The brief was one line: "implement rung i: [description]… Make the smallest edit the test needs". A planner in the same run chose "the smallest change that moves the most files up the ladder". Of all forms, this is nearest to a terse brief.
- **18 Sep, shared prefix (`4aae6fdf5e`, ours).** It answered the review of those eight rungs: two defects, and "In 36 agents of the last climb not one of these [maps] was opened". From here on, each past fault became a standing paragraph with its case. The tail gave the verdict, the edit and the line numbers.
- **19 Sep, planners write the sections (batch 2).** The order was "no shorter than batch 1's". The "three homes" for defects came in too: mend it, or leave a row with an expected-failure test.
- **22 Sep, batch 3 (`d610695c0c`):** the section is "carried below word for word". So the record, with its files, stops and text for the skeptic, became the prompt.
- **26 Sep, batches 4 and 5:** sections went from 6K to 16K. Fable's review of the manifests began then; I didn't check whether it caused that.
- **27 Sep, mission briefing (`7feff615de`).** His idea (`4cf7ddcb`: "just a relevant extract") and his yes (`68c9b12f`), because workers missed decisions and rows on record. He refused required answers: "side quests that it's graded on" (`30fba54f`), "should be flexible" (`e915d598`). The prompt then said "Learn from it how Fortress does things, then do the rung".
- **28 Sep, from batch 6.5, ours:** each briefing entry also gets a line on "why it is there and what you do with it; read the line before the entry and act on it". That is 5–21K more for each rung.
- **29 Sep, post-mortem (`3a4aabdd3b`):** scratch files and proof captures went, yet the script part grew.
- **2 Oct, batch 9 (`256df07e50`), ours:** "It is the whole of what the record asks of this rung, so you need not open the record". It stands in the generator's step that saved reading. It wasn't aimed at a skill, since there was none.

**The other measures**
- **Open ledger rows of the edited files:** no batch prompt asks to mend or list them. The nearest is "count the sites" of the same defect in a file (batch 2 on). Rows are named only if the planner chose them.
- **Goal and reason:** the project's goal is a line in the batch part, if there at all. The rung's reason is always there, as "The problem".
- **Left to the worker:** in batches 1 and 2 some choices outright ("The decision is yours and it must be argued"). From batch 7 the section says "Evidence, not the brief; list every way before you choose", but also "Files it may touch" and "Stops".

**How sure:** I picked the hand-written builders by title. The counts are by pattern, so take them as sizes and not exact values. Repair rounds are left out. I read whole prompts of 23 and 24 August, 17 and 18 September, and most of 6b and 10; of batches 2 and 7b only parts. No file written, nothing committed.

## Climb batches 11 to 36

My task: climb batches 11 to 36, 8 October to 24 November: the first prompt of every worker that built a change, by script, and what changed those prompts.

**Sample:** all 144 rungs of 33 runs, relaunches left out. I read one whole prompt (11/L) and the planner's sections of eight more. The harness's header is not counted. "Places" and "limits" are pattern counts, so good for the trend only.

**The course** (medians, characters)

| Batches | Rungs | Whole | Script | Batch text | Own section | Briefing list | Printed extract (bytes) | Places | Own numbered steps | Limits, script / planner |
|---|---|---|---|---|---|---|---|---|---|---|
| 11–15 | 23 | 33.2K | 13.1K | 5.0K | 8.7K | 7.0K | 71K | 34 | 0 | 22 / 7 |
| 16–20 | 16 | 33.7K | 14.8K | 4.6K | 8.4K | 5.7K | 69K | 25 | 0 | 23 / 10 |
| 21–23 | 16 | 32.3K | 15.3K | 3.9K | 8.2K | 4.3K | 52K | 14 | 0 | 23 / 11 |
| 24–26 | 18 | 31.1K | 17.1K | 4.9K | 6.2K | 2.7K | 57K | 9 | 0 | 25 / 8 |
| 27–29 | 22 | 40.4K | 19.3K | 8.0K | 7.5K | 4.0K | 76K | 16 | 0 | 33 / 12 |
| 29b–33b | 31 | 32.2K | 19.5K | 6.0K | 3.6K | 2.4K | 45K | 5 | 5 | 33 / 5 |
| 34–36 | 18 | 31.9K | 20.4K | 4.8K | 4.2K | 2.3K | 33K | 7 | 4 | 33 / 5 |

- **Who wrote it:** the script part is the coordinator's. Batch text, section and briefing list are the planner's. No role files yet, nothing by hand per rung.
- **Range:** the longest prompt is 27/N (52K). Own sections run from 1.6K to 17.7K.
- **In all 144:** 11 script steps; "Where the brief and the skill differ, the brief holds, and it says so where it does"; "it is the whole of what the record asks of this rung"; "Load it first … open the parts your work reaches".
- **In none:** a request to mend or list other open rows of the edited files. By my word search, no prompt has one.
- **Goal and reason:** a paragraph "The mission" stands in none up to batch 26 and in all 71 since 27. From batch 30 on nearly every section names microGPT, but in those I read only as "a model line: none".

**What the workers did:** all 144 loaded the skill. 114 ran its query for the open rows that cite a file. From batch 26 on 61 of 75 opened `records.md`. So the prompts didn't stop the skill from loading.

**The changes**
1. **8 Oct, `e020159857`, the redesign, coordinator's, on his recollection that the skeptic mends.** It answered cost: every brief of batch 10 had shared a 47K prefix. "Each role's brief carries what that role does in this batch and points to the `fortress-repo` skill for how." The same commit brought in both sentences, "the brief holds" and "the whole of what". I found no fault given as their reason. The day before he had struck a like rule from the skill: "writing a rule that changes nothing is pure waste" (`79d3f415`).
2. **From 14 Oct, the script grows from 13K to 21K, coordinator's.** Most additions I read name a fault of an earlier batch: shared scratch (24), refused report files (24), two waits in one message (26), rows refused for length (26). Nothing of weight was taken out.
3. **From batch 16, "What you build".** Batches 11 to 15 gave rows, files and tests, with the repair inside the rows. From 16 on the section says what to build.
4. **From about 21, decided forks.** The planner settles design choices in the record, and the rung "builds" them: a median of 0 up to batch 20, 4 to 10 in batches 21 to 29, 2 to 3 since. Example (24/G): "the three guards, only", with line numbers.
5. **28 Oct to 2 Nov, his "lighter touch"** (`9a2ff971`, `cc6a0fca`, `9686bda3`). It went into `delegating.md`, for single workers. I found no commit that took it into the batch script or its manual. The briefing lists were already shrinking since 21b, and the script kept growing.
6. **3 Nov, `888712bb61`:** "read whole, before work, the part on how revived Fortress differs", because 9 of batch 25's 20 agents had read it.
7. **6 Nov, batch 27:** "The mission" and "Two rules of this brief beside the skill". The coordinator's brief to that planner: "Each rung section is a worker's brief: its mission briefing from the territory map, the decisions it builds by number, the files and lines it touches, the tests it writes first".
8. **9–10 Nov, 29b and 30: "What you build, in order",** numbered, each step with its test and expected failure. Sections halve, places fall from 16 to 5, and the order of work is now the planner's.
9. **19–20 Nov, `53e7e33eec`, his rule on stating the expected failure.** Adds about 1K.

**Read on each side**
- **11/L:** the section says what each row needs, down to "The repair is s.indices".
- **13/N:** the densest, 78 places and 14K, method by method.
- **24/G:** three guards to change, and what is "Not yours".
- **30/X:** seven ordered steps, each with its test and value; the way is in forks X1 to X5.
- **35/R:** four steps and one fork: test, fix, "whole suites once", stages.
- **36/N:** the design again sits in the forks; "report it and build it outside" where the rung's files end.

**How the form travels:** each planner is told to take the last record "as the form of a batch record; copy its form, never its content" (briefs of 30, 33, 35, 36).

**His question of 16 November** (`51976f3f`), whether briefs suppress the skill's router, went on the held list. I found no answer to it.

## Climb batches 36b to 46

My task: climb batches 36b to 46 (batch 36 as the starting point), the first prompt of every rung worker by script: 142 rungs, repeat launches left out. Numbers are medians in characters.

**In one line:** the prompt grew from 31K to 55K until 42d. It was cut on 23 December and then stood at 24K to 31K. The kind of brief hardly changed: in every batch a planner's section says what to do and where, and the prompt stands above the skill.

**The course** (batch, rungs: whole prompt | planner's part, of it the rung's own section | numbered steps in the section | file:line places in it | printed extract)
- 36, 4: 37K | 15K, 6.2K | 5 | 10 | 29K
- 36b, 4: 31K | 10K, 2.7K | 3 | 3 | 19K
- 37 and 37b, 8: 40K | 18K, 7.8K | 8 | 27 | 31K to 38K
- 38 to 38c, 11: 41K to 47K | 18K to 24K, 8K to 12K | 7 to 8 | 18 to 23 | 42K to 54K
- 39 to 39d, 16: 41K to 45K | 17K to 21K, 6K to 10K | 5 to 9 | 7 to 21 | 43K to 57K
- 40, 40b, 41, 16: 42K, 52K, 46K | 18K, 28K, 22K, section 7K to 10K | 6 to 8 | 11 to 12 | 40K to 62K
- 42 to 42d, 42: 52K to 55K | 27K to 30K, 8K to 10K | 3 to 6 | 5 to 18 | 50K to 80K
- 43, 6: 34K | 10K, 2.3K | 3 | 0 | 12K
- 44, 3: 12K + 12K of role files | 11K, 4.2K | 0 | 0 | 33K
- 44b, 10: 17K + 13K | 17K, 3.9K | 4 | 5 | 23K
- 45, 13: 19K + 13K | 18K, 3.8K | 4 | 6 | 24K
- 46, 9: 15K + 13K | 15K, 2.7K | 0 | 0 | 36K

**By origin:** the script's own text was 21K to 25K until 43: 11 steps of "The order of work", with rules added after single faults ("climb batch 26's gate … went 481 s without a request"). Since 44 it's 0.4K, and the role files replace it. No prompt has a part marked as mine by hand; my words are the script and the role files. In 42 to 42d most of the planner's part isn't the worker's own job: 5K to 7K of batch rules and 9K to 12K describing all the rungs.

**What every prompt of the stretch says or doesn't**
- **The brief goes over the skill:** all 142. Until 43 "Where the brief and the skill differ, the brief holds" (in the script since 8 October). Since 44 "Where they differ from the `fortress-repo` skill, they hold."
- **The section is the whole:** all 142. Until 43 "the whole of what the record asks of this rung" (since 2 October), then "It is the whole of what is asked."
- **The skill:** all are told to load it first, and all did. Until 43 also "open the other parts your work reaches"; since 44 the choice of parts isn't mentioned. They still opened 9 to 11 parts, before and after.
- **Forbidding or limiting sentences:** 42 to 58 until 43, 34 to 45 since, role files included.
- **Open rows of the edited files:** no prompt asks to mend them. 37 to 42d ask for a list with reasons, in 75 of 83 rungs: "Each open row that cites a file you edited, beyond your section's, and why it stays". 36b and 44 to 46: nothing. 43 forbids it.
- **Goal and reason:** each section has its mission or "Wrong today / Right after". The batch's place in the larger goal is one half-sentence at most ("the walls under the one library on microGPT's path", 39). The project's goal stands there only since 44: "this project finishes it".

**The changes that touched the prompt**
- **29 Nov, 37's planner** (`0c1ee941ec`): how to read his order to fix gaps as we go. Each section now sorts six to eight small rows down to the line, "(ExportChecker.scala:878-891)", with the repair. The sentence "report a row that turns out not to be small instead of widening its fix" comes in here and stays through 42d.
- **29 Nov to 8 Dec, the batch reviews' findings** (`20b6332e9b`, `1edad3218a` and others): mine, each for one fault. Each adds a rule and takes none out.
- **17 and 19 Dec, test first** (`84f3077666`, `b052d72a28`): his, against "cargo cult". This is the one passage that got looser: "Sense decides where this practice applies, not the rule's letter".
- **18 Dec, batch 42:** the prompts reach their largest size: eleven rungs a run, each told of all the others.
- **23 Dec, 03:19, batch 43** (`b81a4e33d7`): he asked for "obvious fixes with known solutions". The section falls to a quarter, and new bans come in: "builds nothing beyond them", "no rung repairs a patch's design, and none takes an open row beyond its section's".
- **23 Dec, 17:35, role files** (`e26f6a9bd4`): moving the text into files was his (22 Dec, `f3407786`: "can't we get this flexibility back to alter the prompts"). The new wording was mine, "about a quarter of the old length". It gained "How you get there is your judgement" and kept both sentences that put the prompt first.
- **23 Dec, 18:01, `rung-patch.md`** (`f2b202c4ad`): for finished patches, all of 44 and 46 and one rung of 45: "You do not design it again", "Run nothing that the probe ran".
- **44b and 45** are the loosest in the stretch: "If the code shows a better place, take it and say why" (44b). But also "If a step turns out to need a design, or to be larger than the section says, stop that step" (45).
- **25 Dec, the planner's own file** (`badc47b350`): after the last launch, so no prompt shows it.

**How sure:** the sizes and the fixed sentences are counts. "Forbidding" and "file:line" are word patterns, good for comparing batches and not as absolute numbers. I read one prompt of 36b whole. For 37, 43, 44b, 45 and 46 I read the planner's part whole or nearly so, for 42d its first part, and the role files as they stood at 44. The script's part I compared from batch to batch by a diff. I didn't check who wrote the sections of 43 to 44b, a planner agent or I. The prompts lie in `/tmp/claude-0/s/942566632896/scratchpad/clone-prompts-36b/q.json`, the measures in `m.json`.
