<!-- What the curator ordered or designed on facts, briefings, the planner, the landing, the clarity workflow, the batch's workers, skeptics and probes, the boot and the clones, with their reasons, from their own messages, held against what stands in the tree and in practice on 25 December 2026, 23:40 UTC. By a clone, for the overnight repair. -->

# What he ordered, against what stands

**How it was made.** 617 points of the curator's that readers had marked as standing orders since 10 September, on nine matters (`marks.py --who curator --about`, list in `clone-a/standing.lst`), read whole. About 45 of the messages behind them read in full. Then the files of today. Times are UTC, IDs open with `workbench.py ID`.

**Limits.** The marks are readers' work, and the search went by words, so an order in other words can be missing. "In practice" rests on tonight's reports and on counts named here. No program was run, nothing was changed.

## In short

What he designed is one chain. The workers write as it comes and keep their eyes on the code. After each landing one process, the same one that cleaned the whole record, makes good entries of it: evergreen, one subject, merged, split, or gone. The coordinator holds the record while it plans, picks what each worker needs, and passes numbers. The worker fetches the text.

Of eleven gaps, four are the ones that break the chain: 1, 2, 3 and 4.

## The gaps, the heaviest first

### 1. Whoever plans a batch doesn't have the record in front of them

- **His words.** 11-03 06:10 (`e87fc993`): "You need full positions and facts when you are planning the next batch." 11-24 06:58 (`ec49ea78`): "I don't like you without full record in context in landing and planning." 11-30 19:54 (`566e1f6e`): "The facts must be in coordinator's context when it is making decision, planning the next batch". 12-05 13:08 (`6418241e`): whole means all openings, and in full what grounds the positions. 12-25 22:23: "when the coordinator delegates the job of planning to worker needs to adopt its practice."
- **His reason.** 09-27 07:33 (`431f5a05`): "agents are doing local, myopic decisions. What they are missing is big picture."
- **What stands.** `batch.md`, "Planning it", says "The planner knows the whole field". Nothing gives it that. None of ten planners since climb batch 38 ran the script with the openings (evidence 07, 16).
- **Since when.** An Opus planner writes the lists since 27 September. The new start of 5 December changed the coordinator's own reading alone. He asked about exactly this that day, before 15:41, and was told so in passing.
- **Smallest mend.** The planner starts as the coordinator does: `positions-facts.sh --boot`, all parts, then POSITIONS whole, then it plans. One step in `climb-batch-workflow.md`, "Preparing a batch record", and the false sentence in `batch.md` replaced. About 140K tokens a planner.
- **His yes to the words:** no. It is his order of tonight.
- **Tonight's mend (`4cf165b7bc`) falls short:** it gives the planner the openings only, not the decisions. It also leaves a false sentence beside the new one: "In batch 10 the workers named none of the 87 POSITIONS and FACTS keys before their fix edits". By the end they had named 24 (8 facts, 16 decisions; evidence 10). This half-truth is what took the facts off the lists on 8 October. It has to go, or the next writer draws the same conclusion.

### 2. The landing and the clarity workflow are still two processes

- **His words.** 10-22 08:30 (`e6fd71b5`): a workflow "that will use to consolidate it right now, but also after the landing batches should be reusing". 11-24 20:46 (`2a0efcef`): "The clarity workflow and the landing consolidation was supposed to become one single process." 20:49 and 21:28: two modes, one small at each landing, one for the whole. 12-01 07:25 (`b4bc5d41`): "make sure that the very same things are running on each incremental update."
- **His reason.** 11-24 09:20 (`0fa0bba0`): "we have unburdened workers. They are writing in a way that a post-landing workflow should take care of the consolidation". 11-24 22:27 (`2c099692`): otherwise "we will have to reinvent this wheel again."
- **What stands.** Two workflows with briefs of their own. The landing's checker does not hold a standing sentence against its source, and the clarity workflow does. The test on 16 facts shows the difference: 11 misled. Landing 45 made the file 9.4K characters longer (`climb-batch-45/record-landing/diff.md:79`).
- **Since when.** Since the landing workflow was built, on 2 November. The adjustment that would have joined them, number 21 of 24 November, was left for the skill writer and lost. So were 14 and 17 to 20: grouping, pilot, the test of decisions, the step in which whole entries leave.
- **Smallest mend.** In the landing, the entries that the batch wrote new or reworded go through `record-clarity.js` by their numbers, in place of the landing's own entries writer, checker and cold read. The sorter, the routing writer and the rest stay. The coordinator's step 6 then covers what came in beside the batch, by the same tool.
- **What it costs.** Tonight an entry cost about 300K tokens, on 4 December 130K. A landing with some 20 new or reworded entries: 3 to 6M, less what it replaces. My estimate. Try it on one old landing first: the last idea for this place failed its test tonight.
- **His yes:** not to the order. He should hear the cost, and `record-landing/README.md:29` says that the briefs change only at his yes.
- **Tonight's mend (`d046d134bb`, `aa7e09ec8f`) falls short:** it runs the clarity workflow after each landing on the facts from beside the batches alone. The batch's own facts, 57 % of the growth, still never see it.

### 3. Our own instructions keep putting into facts what grows old

- **His words.** 11-24 23:04 (`03fd21cf`): measured numbers, lists of sites and line numbers "stay in the report and then entry names the section", so that a fact "doesn't have to be rebuilt or refreshed whenever we fix things". 09-30 05:24: facts say "what is currently true". 12-25 17:24: "They must be evergreen."
- **What stands.** `batch-roles/record.md`, step 7: "bring the lines that FACTS cites of it up to date". So each batch renews line numbers that should not be there: about 150 times in seven landings, each time with a verdict owed (tonight's report on the landing). 93 of 529 facts hold a line number, 20 machine data (my patterns). `rung.md` still offers "or by a line at `$BASE`". `fortress-repo`, `records.md`, asks for "the commit and the machine" with each measurement.
- **Since when.** Step 7 stands in the roles since 23 December (`737254cad0`), when the batch got its own record writer. The machine since 4 December (`a7476a4f9f`).
- **Smallest mend.** Step 7 turns round: where a cited line moved, the entry names the method or the class, and the number goes. In `rung.md` the half sentence goes. In `records.md` the machine stays in the report.
- **His yes:** no. `records.md` waits for the landing of climb batch 46.
- **Tonight's mend (`a5a2c8e23f`)** changed this very file and left step 7 standing.

### 4. A fact whose gap is closed: one place asks, two places say the opposite or nothing

- **His words.** 12-01 07:49 (`94d7eb3d`): "If a gap is closed and the ledger row is fixed, it is part of the input for the landing workflow [...] So there must be a place to remove obsolete entries from the record". 09-19 (`df223602`): what is "no longer relevant" stays in the history. 11-24 13:17 (`2eb68b05`), what a fact is for: "What is different from what your default assumption would be must be captured in the fact."
- **What stands.** Since 21:40 tonight the batch's record writer asks it. The landing's sorter asks only whether the fact is still true. The rules of the clarity workflow say the opposite: `resort.md:80`, "A closed row's number is cut [...]; the property that it carried stays."
- **Smallest mend.** `resort.md:80`: the property stays if it passes the test of what stays. `sort.md`: one question for each entry that names a row the batch closed. The some 18 facts of today that say only that something works now go through the clarity workflow once, by number.
- **His yes:** no for the question. Who judges has never been put to him as a question (open since 24 November). The record writer is the coordinator's choice, told to him at 21:40.

### 5. The boot reads in another order than he described, and tonight he was told otherwise

- **His words.** 11-17 06:14 (`d6c8d9a7`): "a script that extracts subset of facts referred to in positions, and then the positions." 11-24 12:47 (`378b48f0`): the grounds first, "because otherwise your attention cannot connect those positions to the correct meaning". Tonight, about 23:07: the facts under the positions whole, "And after that, you load the remaining facts only by their openings."
- **What stands.** `positions-facts.sh --boot` prints FACTS section by section, whole entries and openings mixed, 9 parts, and POSITIONS comes after all of it.
- **Since when.** 5 December, 13:09 (`3c8b240c83`), when both reads became one call.
- **So the answer of about 23:09 tonight, "The boot runs exactly as you describe", is wrong in the order.** What is read whole and what by its opening is right.
- **Smallest mend.** The script prints the 70 whole entries first, then the openings. Whether POSITIONS comes between them, as on 17 November, or after both is his to say. The content does not change.
- **His yes:** tell him, since he guards the boot (12-18 00:56, "No changes to boot").
- **Beside it.** To read the grounds by their openings too was put to him on 5 December at 09:24, and his order of 13:08 decided otherwise. The coordinator's "new idea" of tonight was that one again. It is dropped.

### 6. The worker's form for handing over a fact is long

- **His words.** 11-01 23:03 (`ca7878aa`): "we do not want to complicate the Fortress repo instructions on record keeping with special forms", "so that the workers can focus on their job". 10-28 23:07 (`c2511074`): the workers' record keeping is deliberately minimal. 12-25 16:45: they "should do whatever comes to them naturally".
- **What stands.** `fortress-repo`, `records.md`, "Writing to the record": eight points for each fact. Since 4 December (`463dc0d44e`, `a7476a4f9f`).
- **Smallest mend.** The fact, how far it reaches, what a later worker would do wrong without it, the evidence, the report's section. The rest is the clarity workflow's to find.
- **His yes:** no, but he sees changes of this skill on its page. After climb batch 46.

### 7. Test names in facts: his order was begun and dropped

- **His words.** 11-24 13:17 (`2eb68b05`): if the report names the tests, "then they should leave the fact completely"; measure first how workers use them. 13:43 (`82b0558f`): he accepts one rewrite of the reports so that each has a section with its tests, and a tool that prints it.
- **What stands.** The measurement came at 15:27 that day and met his condition: 10 of 450 test runs came from an entry. After that I found no word on it. 316 of 529 facts name their tests today, and `record.md` asks for them.
- **Smallest mend.** None tonight. It is an old order whose worth he should weigh again: the test sentences were 7.5 % of the file. One question to him.

### 8. The part on the revived language is twice as long as he wanted

- **His words.** 11-30 20:07 (`fc3e1b46`): "kept as a small part that every worker reads whole", with a "guard against unchecked growth".
- **What stands.** 24.2K characters against 8 to 12K. On the held list. No guard stops it.
- **Mend.** The orientation workflow's consolidate mode, after climb batch 46. No yes needed.

### 9. A worker with a finished patch: mended rightly, and it should stay

- **His words.** 12-23 17:20 (`fb5b4c77`): the worker "creates the test, sees it fail, applies the patch, sees it pass, and then if the skeptic finds issues with it and fixes it, that's its role."
- **What stands.** `rung-patch.md` says so since 21:03 tonight. The coordinator's later doubt of the same night, drawn from the price of a fault, is no reason to turn it back: the order stands. What the numbers show is a question for him.

### 10. The check of a piece before it goes into the batch

- **His words.** 12-23 16:54 (`037815e4`): "we can check it here, we can double check it, and then it can go into the run." 17:20: the attack happens "In the run, as today".
- **What stands.** For climb batch 46 only the maker checked each piece, a trial merge followed, and two of ten had a second reader. The skeptics then found 21 faults that the pieces had brought. No text asks for the second look.
- **Mend.** Put it to him: his two sentences pull apart. No change tonight.

### 11. The batch's own record writer stands between the worker and the landing

- **His words.** 10-20 17:14 (`1920fbf4`): the record is brought in "by a separate worker with small fresh context", with a sceptical second look at the claims.
- **What stands.** Since 23 December the batch has a writer (`737254cad0`), and the landing a second pass. He settled when it writes, beside the gate. I found no message where he was asked whether two passes are wanted. Gap 2's mend decides this too: the batch's writer files drafts, the one process makes the entries.

## What holds

- Facts go to workers by number, in every batch since 27 September.
- Whole suites run once, at the gate. No worker or skeptic of climb batch 46 ran one.
- A skeptic uses the worker's build, reads the transcript for "test first", and answers his three criteria of 16 December (right, smallest, not slower).
- Warnings leave the skill when their gap closes, 139 of 139.
- The landing commits by itself, and the coordinator reads the diff (11-03).
- The clone goes first, without a reminder (12-22 16:33). The skill, the hook and the boot note say it, and this session does it.
- "Evergreen" stands in `record.md` since tonight.

## What must not be "restored"

- **A few hundred bytes for a fact.** It worked in October, but he took limits back: 11-24 13:41 "We are not supposed to be cutting for cutting", 11-30 15:04 (`5713c0ea`), the limit is soft, and hard ones "would be just cargo cult tokens with no value". Tonight's answers call its loss a loss. By his later word it isn't.
- **A consolidation before each batch.** On 10-28 he said it was meant for what the last batch had added.
