# Facts, held against the raw trail (reader 1)

Sizes are characters of `explorations/coordinator/FACTS.md` on `main`, from `workbench.py --trail` and my own count of entries at chosen days. IDs are messages, hashes are commits. My first call of `--trail` had no end date, so it showed me single lines of the talk after 2026-12-31T16:00. Nothing below rests on them.

## The trail

**1. The start (15 September).** The coordinator kept explaining what the curator already knew (7ca6ac37). So the file was founded (8ab10d9de3): one line per entry, each with its source, read at every start, "entries are never deleted". A fact was meant for the coordinator's talk, not for workers.

**2. Three trims in nine days (19, 20, 24 September).** From the first climb on, the batch script asked each piece of work for "the FACTS.md line" (4aae6fdf5e, aebca84cf8). The file reached 94 entries on the 17th. On the 19th the curator asked whether facts "no longer relevant" should go (df223602). Text moved word for word to a history file: -31K (ea1b769928), -55K (93eda3889f), -21K (2f105225a8). Each cut was undone in days: 93K on the 24th, 155K on the 26th, 265K on the 28th.

**3. Consolidating that did not shrink (27 to 30 September).** The rule was now to consolidate before each batch. The passes folded new text in: 7a401f0741 is +25K, d1c53a36dc is +28K. On the 29th the curator learned that the start cost 323K tokens (82e915af). A pass that night took 333 KB to 326 KB (3548537f). The rewrite into timeless form took off 44K (77f194180b), and the next landing brought 54K in the same hour (e2f1aa7e8b).

**4. Did workers get the facts? (27 September).** The coordinator said that 11 of 18 agents never opened FACTS, and corrected that to 4 within minutes (0e0f1ebc, c11448d5). They searched for the entry that a brief cited. The lookup had only ever been advice (0626b6e2). The curator asked for a script that gives each worker its part (37cf5626). The same day `facts-extract.sh` and a briefing for each rung were built (125f8ec1d5, 7feff615de). Both still exist.

**5. The first remedy at the source (2 October).** The batch script now asked for an entry of "a few hundred bytes", and the merging stage was to cut longer ones (6a9661477e). One pass took off 92K (d4ddb06c4e). From 3 to 12 October the file grew by 57K, and the limit had left the script on the 8th, in the redesign of the batch workflow (e020159857).

**6. The same redesign took facts out of the briefings (8 October).** By my count of the titles and numbers in the batch script, a rung had 2 to 7 facts in batches 8 to 10 and 0 to 2 in batches 11 to 13. Later it varied: 2 to 7 in batch 14, mostly 0 or 1 in batches 30 to 34 and 42 to 44. Nobody noticed until 25 December (8debdaa8).

**7. The great cut (13 October).** The curator asked for a principle of what belongs in an entry (b54ec207) and for a far smaller record (14654070). Entries got numbers (a88e52bf78). Writers worked by subject, rules of work left for the skills (1632b5dfa7), and a test of decisions was scored blind: 30 of 30 against 28 for the old record (d9db7058). 302K became 90K. This is the only large cut that was tested, and the only one after which the file stayed near 100K for more than a few days.

**8. Clarity gave back 80K (22 October).** Entries had become too terse to read. The rewrite added 70K to entries that existed already. The curator accepted that. From then on 600 characters was no real limit any more.

**9. The landing workflow (2 November).** It replaced the consolidation before each batch. It was to keep the record lean after every landing. It did not: 290K on 6 November, 410K on the 23rd. New entries brought 112K of the 119K in those weeks, and existing ones grew by 7K.

**10. 24 November.** A full start took 590K tokens (3fffa212). The curator refused a new plan, because rules existed already, and ordered the cause to be found (e93035ee). The coordinator then ran five chunks of a cut without a go, and 20 entries left because a skill held them. All was restored (d52210a046). The curator: facts can never rest on a skill (41d5414f), and "we are not supposed to be cutting for cutting". A trace of F-63 found the birth of such entries: the brief asks each rung for an entry, so an entry says "what this rung did" (dd4efa73). The coordinator proposed to change that. The talk moved to the landing, and the instruction stayed.

**11. Openings (30 November to 5 December).** The idea came from a worker that knew nothing of the project: read first lines only (b7a7ea62). A query prints them (001b9f1876). A night's re-sort gave each entry one subject and a bold opening that stands alone, tested old against new. The file went only from 441K to 434K, the openings from 62K to 45K. On 5 December the coordinator still read facts whole, and the curator had to order the use of what had been paid for (6418241e). Then it held: each start reads the openings, and whole only what a decision cites. Rules of work left FACTS on 4 December (0466d550).

**12. The fastest growth (6 to 25 December).** 434K became 958K, 331 entries became 533. Commits that name a landing brought 36K of it. The rest came with the batches themselves, with probes and with reviews. Here facts from probes also corrected a false one: "boxing is the main cost" had stood in F-11 and in a decision's reason until 11 December (9f5ddbc478).

**13. 25 and 26 December.** Asked question by question, the trail gave up the causes: facts were asked for by every piece of work, needed or not. Facts from probes never met the process (9c6bf1ad). A closed gap has an end, a fact had none (c60274bf). About a third of 35 sampled facts had changed later work (92d5edd3). The instruction now lets a worker write "FACTS: none" (a5a2c8e23f), the planner reads the record first (badc47b350), and one process takes both kinds (2c91720c6b). In its first run 14 of 26 new facts would have misled a reader (93341bbe). No batch has run since, so nobody knows whether the way in is mended.

**My own sample:** 12 entries drawn by chance. Three of them (F-35, F-279, F-315) had 14 to 19 versions, and in 8 or 9 of these only numbers had changed, mostly cited lines. Since 26 December entries cite a method's name instead.

### What held, and what came back

- **Held:** the history file, the numbers, the extract script, the one tool that writes entries, the openings at the start, the rule that text flows from facts to skills.
- **Came back after every cut:** the size. Seven cuts, and the 92K of 24 September were 991K in December.
- **Was lost in a rewrite and not missed:** the limit at birth and the facts in the briefings, both on 8 October.

### What one can know from this

1. A cut alone buys days or weeks. New entries made the growth, about 600K since 23 October, against 235K of longer old ones. So the place to act is where a fact is asked for and let in. That was tried once for six days, and again only since 25 December.
2. What is built into a script or a role's first step gets done. What a skill only advises fades.
3. Loading less worked better than holding less: the openings are 76K of 991K.
4. A rewrite of instructions has to be held against what the curator ordered, and not against the text before it.
5. A cut is safe with a test of decisions and a sample seen first. Without both it was undone within the hour.
6. A fact needs an end: the moment its gap closes is the moment to ask whether anybody still needs it.

# The two, held against each other and the trail

"The arc" is `first/arc.yaml`, "the report" is `desk-control/report.md`. Episodes lie in `workbench/accounts/episodes/`; reports are named as in the report's list of sources. The page above stays as it was before I opened the two.

## 1. What the arc lacks and the report has

1. **The warning against bringing back the size limit.** The report says that the limit worked, that this is no proof of the cause, and that the curator later took limits back, so that one report warns against restoring it. That is so: 41d5414f ("Facts can be larger than 600. That's not a problem on its own") and `evidence/20-what-he-ordered.md`, line 111. The arc puts the limit first under "Works" and mentions only in another point that the curator refused hard limits for entries. Somebody who writes the instructions from the arc would put the limit back, against the curator. *The workbench could have told it:* `workbench.py --grep 'limit|600' --who curator` from 24 November on, and the episode `11-24-facts-grew-back`.
2. **The second cut of 24 November, run without a yes.** The arc has only half a sentence, that readers "had just decided worse" with shorter entries. So its reader does not learn that a cut of whole sections needs a sample judged by the curator first. *The workbench has it in full:* `11-24-facts-grew-back`, which the arc cites. The writer of the arc left it out.
3. **Being given a fact is not using it.** Five of 17 oversights concerned something on the worker's own list, and workers worked out twelve things again that stood in the record, seven of them on their own list. The arc says "a fact named in the briefing reaches the worker", which is true of reading. With the report one would not expect a longer list to cure wrong decisions. *The workbench could have told part of it:* the episode `10-08-workers-rediscover` has the count of 43 things.
4. **What share of facts is used.** In a sample of 35, 12 had shaped later work. This is the only number on the use of facts as such. *The workbench has it:* message 92d5edd3, found by `--grep 'fact' 2026-12-25`. The coordinator later took back that one kind of fact is used more than another (04fc2c3a), and neither text says so.
5. **Where the growth came from, as numbers:** 57 percent with the batches, 35 beside them, 7 from the landing. The arc says it only in words. *The workbench has it:* 9c6bf1ad, which the arc cites.
6. **Line numbers.** They left FACTS twice and came back twice: 2 entries after 4 December, 104 on the 23rd. This makes work without end. In my sample, 9 of the 19 versions of F-35 changed numbers only. The arc has nothing on it. *The workbench lacks this:* `--trail` shows sizes, and nobody spoke of it much. A query that follows one entry through git and says what each version changed would have shown it.
7. **The weeks of searching in place of reading (22 October to 16 November)** as a step with its end. The arc has only the two counts, 19 in 398 and 2 in 202. One would want the step, since on 29 December the coordinator again started with openings alone (a9765526). *The workbench has it:* `11-02-light-and-full-boots`, `11-16-boot-and-skill-parts`.

## 2. What the report lacks and the arc has

1. **A false fact that cost something.** FACTS said that a broken-off run is never resumed, and on 27 September a batch was started anew because of it (`09-27-batch-6b`). The report says that no worker is known whom a false sentence misled; of the 16 and 26 facts that it speaks of, that may be so. A report holds the case, `resume-rule-archaeology.md`, and INDEX has it, but under "Workflow run" and not under facts.
2. **Three of the four September clean-ups,** with their sizes. The report has only that of 19 September, so the cure by cleaning looks as if it had been tried less often than it was. `record-consolidations-2026-12-23/REPORT.md` is a source of the report's; the gap is its own.
3. **The one tool that writes, `record.py`, and why it holds.** The report names the numbers and the history, and not that only one script may write. The report `record-store-design.md` has it, and INDEX leads there.
4. **A program for each claim that was only read.** 12 of 15 held (`12-04-what-goes-into-the-record`). It is the one remedy against false facts at their birth. The report `rows-by-reading-run-2026-12-04.md` holds it, but INDEX lists it under rows of the ledger.
5. **The words behind a fault.** The curator read "earns" as a condition and the workers read it as a duty (`evidence/14-the-entry-that-the-change-earns.md`, lines 26 to 31). On 5 November the sentence that said when to run the clarity workflow was cut. That shows a writer of instructions how a wording fails. The evidence files of 25 December have both, and INDEX does not name these files singly.
6. **For each step, whether it began from what was known.** The report has a section on that, and the arc has it at every step.

## 3. Where they contradict each other, or the trail

1. **"Eleven had never opened the facts" (the report, 27 September) is false.** The coordinator said it and corrected it within minutes: 14 of 18 had used FACTS, 4 had not (c11448d5). The report took it from `kaizen-timeline-2026-12-31/evidence/phases.md`, line 50, which repeats the first number. The episode `09-27-mission-briefings` has the correction. This is a wrong sentence of ours that lives on in a report of 31 December.
2. **What a fact costs in the clarity workflow:** the arc says some 300K tokens, the report about 200K. Both are right for their run: 4.9M for 16 long entries, 5.9M for 29 of batch 46 (`evidence/19-the-batchs-own-facts.md`, line 67). For planning a batch, the report's number is the right one.
3. **Does the clarity workflow make facts "true and lasting" (the arc)?** "Lasting" nobody has shown. The report adds that the workflow's own new texts held faults, five of which its later steps stopped. The report is nearer to the source.
4. **How many facts a briefing had before 8 October.** Arc: 7 to 13. Report: 8.5 on average, then 1.5. Both come from the same study, and agree. My own count above, 2 to 7, is too low for September and October, since it found only whole titles. After the loss "0 to 4" is the average of a batch; single rungs had up to 7 (batch 14, batch 39b). So nothing was forbidden, and nothing asked for it either.
5. **The size before the great cut:** 302K (arc) or 258K (report). Both are right. The first counts from the evening of the 12th, the second from 18:00 on the 13th, after a first night that had cut by slices.
6. **Line numbers since 23 December.** The report says that an instruction even asked to keep them up to date. It leaves out that since 25 December the same instruction asks for the method's name instead (3e084b5fc2). 54 of the 529 entries still hold a line.

## 4. What both lack

1. **Which way text may flow.** The worker skill is written from FACTS, so a fact is never cut because a skill says it, and names no skill (41d5414f, 997a929c). A cut was undone over this. Today's `record.md` has the rule, so a new text has to keep it, and neither of the two would tell its writer. The episode has it.
2. **What belongs in FACTS at all.** Rules of work left on 13 October, and again on 4 December, when F-112 and F-162 were found there (0466d550). Facts about the platform and our own tools left too. Without this line between tree and way of working, they come back. The episode `12-04-what-goes-into-the-record` has it, and so does a report in INDEX.
3. **One lesson from three losses.** The limit at birth, the facts in the briefing and the moment for the clarity workflow were all lost when somebody rewrote an instruction, and nobody noticed. Both tell the single cases. Neither says under what we know: hold a rewritten instruction against what the curator ordered, and not against the text before it (8debdaa8). For those who are about to write everything anew this is the weightiest sentence, and a check for it exists: a lens that found 5 of 8 known breaks, with about half of its new alarms false (93341bbe).
4. **A fact that outlives its gap as a false one.** On 29 December six facts still called gaps open that were closed (47ca022088). Both speak of facts that nobody needs any more, and not of these.

## 5. How the two ways compare

**What only the arc's way shows.** It sees what was said and then corrected, who proposed a thing, what the curator answered, and how a word was understood. So it has the right number where a report carries on a wrong one. It sees cases that no report files under "facts". And each step leads down to its messages, so I could check it in a minute.

**What only the report's way shows.** It has the counts that somebody made once with care: shares, samples, what a remedy cost, what the tests could not see. Much of that was never said in the talk, or only in round words. It also has what studies say against each other and against a remedy, and so it warns. Its weakness is that it takes over a study's mistake with the study, and that it finds only what INDEX lists under the word.

**Most of the arc's gaps are not gaps of the workbench.** Of the seven points in part 1, the workbench held five whole and one in part. The arc's writer passed over things that stood in episodes which the arc itself cites. So what is missing is a check of the finished arc: go through each cited episode and ask whether its rule or its refusal is in the arc. What the workbench itself lacks is the life of a single entry, and counts over the workers' side.

**Where each can stand in for the other.** For how something came about, why it was refused, and whether the next step began from what was known, the arc is enough. For how large, how often, at what cost, and how sure, one needs the reports. For what works, neither alone: the arc would bring back the size limit, and the report alone would leave a false count and too few clean-ups. Together, with part 4, they carry new instructions.
