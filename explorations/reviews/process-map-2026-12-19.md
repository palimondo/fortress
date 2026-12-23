<!-- A map of the project's processes for the curator, at the curator's request of 2026-12-19 09:5x UTC: what each process is for, where its method is written, who changes it and by what review, what the curator sees of a change, and the steps that the coordinator does by hand; the kinds of text that rule an agent's work and which of them have a review method; the data for deciding whether the process work is due now (unread landed skill changes, the skills' growth, the intent to shrink them to principles, examples of rules written as triggers and as principles); the fixes and the curator's questions; and a recommendation. Written 2026-12-19 from about 10:00 UTC by an Opus worker at the coordinator's brief, read-only but for this file and its INDEX line, on `main` at `037b2b245b`, while climb batch 42's run 2 ran. Corrected 2026-12-19 after the curator's correction of 10:45 UTC that day: the "hold" of 17 December on the batch script's words, which this map called his, was the coordinator's reading of his answer to one ask, not his rule; the lines that rested on it are corrected in place, and what changes in the questions is in the section "Corrected on 2026-12-19". -->

# The project's processes: a map, and whether now is the time to change them

## Where it stands, 2026-12-23

- **Question 2's case of the batch script is settled:** its roles' instructions went into files of their own, and the curator was shown each rule that left them or changed its words, with the judge's text (`workflow-redesign-2026-12-23/REPORT.md`, section 8). For the other texts that are no skill, the question stays open (review-queue item 703).
- **Questions 1 and 3** are open: when the process work starts (item 702), and how the skills come back to principles (item 704). The curator holds them since 12-19.
- The map's lines on the batch script describe the script before its rebuild.

## Corrected on 2026-12-19

*This map called the coordinator's reading of your words of 17 December your hold: that nothing changes in the batch script until you have seen the exact words. At 10:45 UTC today you corrected it: "I don't recall stating such a thing"; a launch go covers the whole batch, and only a serious issue stops it between runs. At 10:34 you had said of the script's improvised review: "That is the part of the self-improvement of the landing workflow that is fully delegated to the coordinator, which is a process that now works as designed", and that the workflow prompts should not restate what the fortress-repo skill holds (`coordinator/HELD.md`, the line of 00:0x on 12-17 and the first line of 10:34 on 12-19). The lines below that rested on the hold are corrected in place.*

- **No rule holds the batch script for your eyes.** The coordinator changes it between runs on its own, where a run showed a problem. The fixes of today's two reports that edit the script wait for no word of yours.
- **Question 1** does not rest on the hold, and stands as written.
- **Question 2** loses the hold whose scope it was to settle. For the batch script, your words of 10:34 answer it: the coordinator changes the script with no cold read and no page, and its prompts point to the skill, not restate it. The question stays open for the other texts that are not skills (the other workflows' role texts and briefs, the manuals, the standing briefs) and for drafts 180 and 181. The two reports' question of where the batch roles' rules live is its case for the batch script: your rule of 10:34 already settles that the prompts do not restate the skill, and what stays open is where the roles' general rules go, into `fortress-repo` or into a skill of their own.
- **Question 3** does not rest on the hold, and stands as written.

## The answer in plain words

- The project runs about twenty processes. A process here is a piece of work that repeats and has a method.
- Their methods are written in five kinds of text: the three skills, the workflow scripts with their manuals and briefs, the batch record, the briefs that the coordinator writes for one task, and nowhere (the coordinator's judgement).
- Only the skills have a full review method: the skill writer drafts, a cold reader checks, and a page shows you the old words, the new words and the reason.
- Your direct question: the change to the batch script's test-first prompts did not go by that method. The coordinator improvised a review for it: a worker's draft of each passage, old and new words; a check of the patched script; your go at 06:29 today. The skills' method covers only `.claude/skills/`. For the script, the record holds only "improve it between batches"; the "hold" of 17 December was the coordinator's reading, not your rule (your correction of 10:45 today).
- The pattern you point to is real, and it has a direction. The texts nearest the task win where they differ: a rung's section of the batch record wins over the script's role text, and the script's text wins over the skill. Those nearest texts have the least review. Each rebuke of yours on test first from 16 to 19 December traced to such a text, or to the coordinator's own draft of P-102, not to a skill.
- The skills already state your principle. Since 2 November the coordinator skill says that a rule states a goal with its benefit, "not a program of steps and conditions". Yet the skills grew by 45 % since then. The record shows why: the writer's brief does not carry that rule; the step that fixes a cold read's flags after each landing takes every flag, with no guard against a fix that adds cases; no pass over the old text has run; and copies of the rules in briefs and scripts keep the steps without the purpose.
- The data for "now": 186 landed skill changes that you have not read; the skills' rule text at 386K characters, up from 266K on 2 November, when you held that a minimal pass was overdue; that pass was never put in PLAN; one change of the test-first rule cost 31 passages and 15 hours; batch 42 plans about 36 more rungs in its runs 4 and after.
- I recommend a bounded first step now, between batch 42's runs: the fixes that need no decision, one part of a skill rewritten as principles as a pilot, and a proposal for the unread pages. The whole pass waits for batch 42's end. The reasons are last.

## Your retelling, point by point

- "For regular skills, we have a mechanism of pages that shows me the old wording, new wording, why": right for the coordinator skill and `fortress-repo`. A change to `cloud-container` reaches you as a chat message.
- "We now did a review of a skill-like text embedded in the workflow prompts": right.
- "It sounds like output from the skill writer process": no. A worker wrote the draft at the coordinator's brief. The skill writer did not run, and no cold read ran.
- "There is a mechanism of post-landing update of the record, which triggers the skill writing process, and I have a review opportunity using the pages": right, for `fortress-repo`.
- "This was previously a full responsibility of the coordinator ... you have standing rules that allow you to improve the procedure": right. The coordinator skill says "Between batches, improve the script and the manual where a batch showed a problem" (`references/batch.md`, "The workflow"), and "When a tool or a workflow that exists falls short of a step, improve it" (`SKILL.md`, "The standing goal").
- "When these things are proven to work well, we encode them into the workflow": right. The record-landing workflow took over the coordinator's hand work after climb batch 24, and the revival page's update after batch 26 (`tools/record-landing/README.md`).
- "The coordinator's role shrank to reviewing results and tie-breaking, because there was some judge": partly. A judge rules in the batch, in the record-landing workflow and in the orientation workflow. The skills' own method has no judge: the coordinator rules on the cold read's flags by hand, and inside the record-landing workflow the writer rules on them alone.
- "Sometimes you go off the rigid process ... then you as a coordinator take over": right. The last group of the map lists those cases.

## Words used here

- **skill**: a folder of instructions that an agent loads: `fortress-repo` (rules for every worker), `coordinator` (rules for the coordinating session) and `cloud-container` (the platform). A **part** is a file under a skill's `references/`.
- **skill writer**: a headless Opus session that makes every edit of a skill.
- **cold read**: a reading of a changed part by an agent given only the skill, which flags each passage that would send it wrong or make it search.
- **page**: a published web page that shows you changes as items, old and new words with reasons. Two exist for the skills: the page of skill drafts (the coordinator skill) and the page of `fortress-repo` changes.
- **workflow**: a script that the Workflow tool runs, which starts one agent per role and hands each a written brief.
- **brief**: the instructions that an agent starts from.
- **batch**: one run of the batch workflow; **rung**: one task of it, with its own worker; **skeptic**: the agent that checks a rung after its worker and fixes what it finds; **gate**: the full check of a tree before it lands; **landing**: the commit of a batch's work to `main`.
- **batch record**: the planner's document for a batch, `CLIMB-BATCH-<N>.md`. Its rung sections are the rungs' briefs.
- **record**: the project's memory under `explorations/`: FACTS (what is established), POSITIONS (your decisions), the gap ledger (the known gaps), PLAN (the order of work), the review queue (questions that wait for you), the held list (your points held during a reading) and the boot note (what is in flight).
- **probe**: a task that builds and runs a change to answer a question, and does not land it.
- **check-in**: a reminder that wakes the coordinating session every 45 minutes during a long run.

## The map

Each process gives: what it is for; where its method is written; who changes that method, and by what review; what you see of a change; and what the coordinator does by hand around it, where the record shows it.

### Changing the rules

**1. A change to the coordinator skill**

- For: changing how the coordinator works with you and the workers.
- Written in: the coordinator skill, `references/skill-rewrite.md`, "The method" and "The coordinator skill"; `SKILL.md`, "The curator's role and decisions", its last four bullets; the writer's standing brief, `explorations/coordinator/skill-writer-brief.md`; the cold reader's, `skill-cold-read-brief.md`; for a new model, the baseline interview (`baseline-interview/README.md`).
- Changed by: the skill writer, after a cold read. The method is part of the skill, so it changes the same way. A change to your role, the asks, the held list, the review queue or the register waits for your yes to its exact words. Since your go of about 01:3x UTC on 18 December, such a change lands with its default and waits on the page for your review: 13 items so far.
- You see: an item on the page of skill drafts, until you say that you read it; a draft under "Proposed changes" where your yes is needed; one chat line after a landing.
- By hand: the coordinator decides which flags the writer fixes, briefs each task and has a worker update the page. A point held "for the skill writer" waits for some other change to start a task (`process-engineering/held-list-loop-2026-12-16.md`, section 2.2). The six boot rules of 15 December were promised for the page that day and are not on it (PLAN, "Work that can start now").

**2. A change to `fortress-repo` or `cloud-container`, made by hand**

- For: changing a rule that binds every worker, or a fact of the platform.
- Written in: the same part, and `SKILL.md`, "The curator's role and decisions", the bullet that begins "Change the other skills".
- Changed by: the skill writer, after a cold read. It never waits for your yes.
- You see: for `fortress-repo`, an item on its page, and one chat line with the commit and the link. A new rule is named as such at the head of the item's reason. For `cloud-container`, a chat message: what changed, why, and any risk.
- By hand: as in 1.

**3. The skill update after a landing**

- For: keeping `fortress-repo` true after each batch lands. The orientation workflow rewrites the part on revival changes (`references/revival-changes.md`); the writer installs what its judge accepts and corrects the sentences that the landing made false.
- Written in: `explorations/coordinator/tools/record-landing/README.md`, "The skill update", and its briefs `skill-task.md`, `skill-fixes.md` and `page.md`; `tools/orientation/README.md` and its nine briefs. The orientation's consolidate mode runs when that part no longer reads whole.
- Changed by: the landing's briefs change only at your yes (its README). Inside a run, the writer rules on the cold read's flags alone: "Take every flag of high or medium confidence" (`skill-fixes.md`). A new rule is not made here: the writer lists it, and the coordinator later takes or drops it.
- You see: the items on the page of `fortress-repo` changes; one line with the commits and the link; in that message, one line naming the rules that the coordinator dropped.
- By hand: the coordinator judges the listed rules and the orientation's held sections, and publishes the page if the agent could not.

### The climb

**4. Planning a batch, and the Fable read of its record**

- For: writing the batch record toward PLAN's next target, one section per rung.
- Written in: the coordinator skill, `references/batch.md`, "The go"; the batch manual, `explorations/coordinator/climb-batch-workflow.md`, "Preparing a batch record"; each record's own steps, such as `CLIMB-BATCH-42.md`, "Before each later run". The coordinator writes the planner's brief for each batch (for example `85d948cc72`, "Plan 38: the planner's brief").
- Changed by: the coordinator, with no review of the planner's brief. A Fable reader edits each record in place before a launch. A planner amends it before each later run.
- You see: the record's questions as asks, one per message; the Fable read, which is written for you in place of the record; at times a plan page (batch 42's page is stale since run 1).
- By hand: the amendment's checks, the base build, the generation and splice of the batch's block into the script.
- Note: a rung's section wins over the script's general prompt where they differ (`CLIMB-BATCH-42.md`, "Before run 2's launch", step 3), and the script's brief wins over the skill (the script's head: "Where the brief and the skill differ, the brief holds").

**5. The batch workflow**

- For: running a batch: each rung's worker and skeptic, a judge where needed, the merge, the review of the merged change, the gate, the commit and the push.
- Written in: the script `explorations/coordinator/climb-batch-workflow.js` (2,992 lines; about 180 rules of work beyond the skills in its role texts, by today's count in `reviews/batch-workflow-explained-2026-12-19.md`); its manual (about 104K characters); the coordinator skill, `references/batch.md`.
- Changed by: the coordinator, between batches, where a batch showed a problem (`batch.md`). 181 commits changed the script since 19 September, 41 of them in December. A script checks each version mechanically (`tools/workflow-scenarios.js`). No skill gives it a review. The held list gave "Nothing changes in `climb-batch-workflow.js` until he has seen the exact words" as your hold of 17 December 00:0x UTC; it was the coordinator's reading of your answer to one ask, and at 10:45 today you said that you stated no such rule: the script's improvement between runs is the coordinator's (your words of 10:34). Since 17 December, the script changed four times: twice with your words seen, twice by a splice of a batch's block. The manual has no review rule.
- You see: an ask in chat that links a draft. For the test-first change: 22 passages of the script, 9 of the manual and 6 comments, each with its current and new words; then a check of the patched script, which found 3 more passages; then your go. No cold read, no page. You found the draft "not human readable".
- By hand: the draft, the check, the splice, the check-ins, the resume after a stop.

**6. The post-batch review**

- For: checking the landed changes against your decisions and the library's way, the cost, the misses, and listing the work for the next batch.
- Written in: `batch.md`, "The landing", step 3; the manual, "After the landing: the coordinator's routing". The coordinator writes the reviewer's brief for each batch.
- Changed by: the coordinator skill's method (1).
- You see: the review's section "For the curator", and each decision that landed, in one line.

**7. The record-landing workflow**

- For: after the post-batch review, bringing FACTS, POSITIONS, the ledger, PLAN, the review queue and INDEX in line with the landing; then the skill update (3) and the revival page.
- Written in: `tools/record-landing/README.md`, its script, its eleven briefs and its checks.
- Changed by: "The briefs change only at the curator's yes" (its README). A tool that fails is corrected in the coordinator skill's order: a worker finds why, a pilot proves the fix, and the coordinator proposes it to you with the pilot's result (`references/record.md`, "The consolidation tools"). From 2 to 4 December, eleven commits put the coordinator's proposals into the landing's and the orientation's briefs, each marked "Proposal of the coordinator, not approved". The boot note recorded your yes, by its gist, at 13:24 UTC on 4 December (`8bcf477ce3`).
- You see: the proposal in chat; after each run, one line; each change to POSITIONS with its old and new words.
- By hand: the coordinator reads its commits, and decides the sections that it holds.

### Keeping the record

**8. The record workflows**

- For: rewriting entries so that each reads on its own (the clarity workflow); tracing whether a POSITIONS entry is your word (the mining workflow); bringing ledger rows to the present (the ledger pass and ledger clarity); consolidating PLAN.
- Written in: each tool's README and briefs under `explorations/coordinator/tools/` and `positions-audit/`; the coordinator skill, `references/record.md`, "A consolidation" and "The consolidation tools".
- Changed by: the pilot and proposal of 7. The ledger pass's README adds: "Change a brief only at the curator's yes".
- You see: a pilot of three or four entries as a page, each beside its old text; the rest runs on your go.

**9. The pass over the record after a lone worker**

- For: turning a worker's findings into entries of the record's form.
- Written in: `references/record.md`, "The pass". The coordinator does it by hand.
- You see: each change to POSITIONS, with its old and new words, in the next message. Of FACTS, only each decision that landed, in one line.

### Talking with you

**10. The boot**

- For: starting the coordinating session from the record, at a session's start and after a compaction.
- Written in: `SKILL.md`, "The boot"; the boot note.
- Changed by: the coordinator skill's method; it lands after its cold read.
- You see: the calibration check after a compaction.
- By hand: the boot-gap study of 15 December found the boot missing the open questions and the phase states (`process-engineering/boot-gap-2026-12-15.md`); its six rules wait for the page.

**11. Asks, the review queue, the held list and the principle candidates**

- For: bringing you each decision one at a time, and keeping your points and principles until they reach their home.
- Written in: `SKILL.md`, "The curator's role and decisions", "Talking to the curator" and "The record: what goes where".
- Changed by: the skill writer and a cold read, then your yes to the exact words: these are the sections that wait for it. Since 18 December they land with their default first.
- You see: the ask in chat; "holding" during a reading; the principle candidates as one list before a launch.

**12. The pages**

- For: letting you read each landed skill change in its context, and approve drafts.
- Written in: `SKILL.md`, "Pages"; `references/skill-rewrite.md`, "The method", step 7; the landing's `page.md`.
- Changed by: the coordinator skill's method; the landing's page brief at your yes.
- You see: the pages.
- By hand: a worker updates each page; the coordinator reads the comments.

**13. Check-ins and quiet times**

- For: keeping a long run alive across the platform's stops, and keeping the chat quiet while you are away.
- Written in: `SKILL.md`, "Quiet times"; `references/delegating.md`, "Watching a run"; `references/batch.md`, "While it runs"; `cloud-container`, its part on stops.
- Changed by: the method of the skill that holds each rule (1 or 2).
- You see: "." at a check-in during a batch; one message when a landing ends or work waits for your go.

### One-off work

**14. Probes**

- For: answering a question by building and running a change that does not land.
- Written in: `fortress-repo`, `references/exploring.md` and `references/committing.md`; the coordinator skill, `references/delegating.md`, "What a brief holds", and `SKILL.md` (a probe starts without asking; a method of timing goes to you first).
- Changed by: the coordinator writes each probe's brief. No review.
- You see: its result in an ask, where it bears on a decision of yours.
- By hand: the brief. On the night of 16 December, your rebukes on test first traced to such briefs (`reviews/p102-test-first-2026-12-18.md`, section 1c).

**15. Reviews, archaeology and post-mortems**

- For: reports for you, searches of git and the transcripts, and the causes of a failure.
- Written in: `references/delegating.md`; `references/analysis.md`.
- Changed by: the coordinator writes each brief. No review.
- You see: the report's link.

### Repeated reviews with no written method

The coordinator improvised each of these. No skill passage describes them.

**16. Audits of the held list**: 24 November (`postmortem-2026-11-24-held-list/`), 7 December (`process-engineering/held-audit-2026-12-07.md`) and 16 December (`process-engineering/held-list-loop-2026-12-16.md`), each at your ask.

**17. The week review and the inventory before a launch**: the week review of 18 December checked six windows of your messages against the record and PLAN, and the record and PLAN were corrected from it (`process-engineering/week-review-2026-12-18/`). The inventory of 15 December listed every open decision before a launch (`process-engineering/pre-launch-inventory-2026-12-15.md`).

**18. A change to the batch script's role texts**: see 5. The draft, the check and your go were made for that change.

**19. Measuring speed**: no process yet. The coordinator skill says that a method of timing goes to you before it runs. A method was researched on 14 December (`reviews/jvm-benchmarking-method-2026-12-14.md`), and nothing is decided. PLAN parks the benchmark suite's design. Your point of 09:5x today, on the held list, asks for the suite before each workflow improvises its own measurement.

## The pattern: the texts that rule an agent's work, and their review

Each kind of text, with the review that a change to it gets:

1. **The skills.** The writer, a cold read and a page. Most changes land first and wait on the page for you, and 186 wait now. The method is in the coordinator skill.
2. **POSITIONS**, your decisions, which every worker reads. A change states your words; the coordinator tells you each change with its old and new words.
3. **FACTS**, which workers act on. The landing's checker and judge, or the coordinator's pass. You see only the decisions that landed.
4. **The workflows' role texts and briefs.** The batch script: the coordinator's, between runs, with no cold read and no page (your words of 10:34 today; the "hold" of 17 December was the coordinator's reading). The record-landing workflow and the ledger pass: your yes, by their READMEs. The other record tools: a pilot and a proposal, by the coordinator skill. None gets a cold read or a page.
5. **The workflows' manuals and READMEs.** No review method. The batch manual lists 11 checks of the skeptic where the script has 12 (today's two reports).
6. **The batch record.** The planner, a Fable read, and your answers to its questions. It is new for each batch, and it wins over the script.
7. **The briefs that the coordinator writes for one task.** No review. The coordinator skill says what a brief holds (`references/delegating.md`).
8. **The standing briefs of the skill writer and the cold reader.** The coordinator changes them, with no review rule. The writer's brief last changed on 22 October.

What this shows:

- Review runs one way, and authority the other. The skills have the most review, and lose where the script's brief or a rung's section differs. Those two win, and have less review. A brief for one task has none.
- The faults land where review is thinnest. From 16 to 19 December, each rebuke of yours on test first traced to the coordinator's own brief or plan, to the batch record's text for rungs K1, S, M1 and M2, to the script's worker and skeptic prompts, or to the coordinator's draft of P-102 (`reviews/batch-workflow-explained-2026-12-19.md`, "Test first, as the example", from the timeline). The study of 16 December adds that the skill's wording of the time, "every edit", pulled the same way (`held-list-loop-2026-12-16.md`, section 2.3).
- Copies keep the steps and lose the purpose. A worker that fixes a defect reads the test-first rule in five texts, its skeptic in six. The purpose of seeing the test fail first is in none of them (`process-engineering/test-rules-map-2026-12-19.md`, "Where the purpose is lost"). One change of the rule touched 31 passages, reached the script 15 hours after the skill, and missed two passages of the batch record.
- Three rules for one kind of text. A workflow's brief changes at your yes (record-landing, ledger pass), by a pilot and a proposal (the record tools), or between runs with no review (the batch script, by your words of 10:34 today).

## Where today's two reports' questions sit

- **"Where do the batch roles' rules live?"** (`reviews/batch-workflow-explained-2026-12-19.md`: in the script, a skill of their own, agent types, or a mix) and the test-rules map's **Q2** (the same question for the test rules). Both sit at process 5 and at text kind 4. One answer serves both. Both reports recommend the mix: the general rules in `fortress-repo`, the pipeline's rules and wiring in the script. Their side point, whether a hold of 17 December follows the rules to a new home, falls away: the hold was the coordinator's reading, not your rule (your correction of 10:45 today). The question itself is question 2's case for the batch script ("Corrected on 2026-12-19", above).
- **The test-rules map's Q1** (does work that keeps every program's behaviour add a guard test where no test covers it?). It is a question of a rule's content, in `fortress-repo`'s part on writing tests and in the batch records. It does not depend on this map, and can be answered at any time.
- **The readable-draft ask** (drafts 180 and 181 on the page of skill drafts: how a document for your yes opens). It is one piece of question 2 below.

## The data for deciding whether now is the time

### What you have not read

- The page of skill drafts, version 72: 65 landed items that you have not read (items 103 to 179, the oldest landed on 2 December), and drafts 180 and 181. The page says that you read every earlier item and item 148. Thirteen of the 65 hold a change that landed with its default on 18 December, though its kind waits for your yes.
- The page of `fortress-repo` changes, version 34: 121 items that you have not read. Those numbered below 218 first came on the earlier, frozen page. The boot note records no word from you on how far you read since version 31; you read items 285 to 295 on 15 December.
- In all, 186 landed changes unread. On 16 November, at 60 items, you wrote: "I have no idea how am I supposed to go through this ... This seems hopeless." Review-queue item 625 asks what form the page takes, or whether it ends. It has no proposal and no default.

### The skills' size and its growth

The rule text of the three skills, without `sources.md` (each skill's list of where its rules came from), from the git history:

- 5 October: 148K characters.
- 2 November: 266K. That morning the held list took your point that the skills were too large for a minimal set.
- 7 December: 343K.
- 19 December: 386K. That is 45 % more than on 2 November, and 43K in the last 12 days.
- The coordinator skill's `SKILL.md` alone: 23K on 2 November, 44K now. `fortress-repo` in all: 182K, then 248K.
- The provenance lists add 659K more. Agents do not load them for work.
- Beside the skills: the batch script's 2,992 lines and its manual's 104K, which every batch agent's brief draws on.

### The intent to shrink the skills to principles, and where it stands

- 2 November, 06:51 UTC, held list: "The skills are large (several hundred kilobytes) against the aim of a minimal set that leans on the model's trained instincts; a consolidation pass through the lens of what is minimal and declarative is overdue." The same day the coordinator skill gained the rule that now opens `references/skill-rewrite.md` (`5114bfeceb`): "Each rule states a goal or a principle, with the benefit that it brings, and the reader applies it with judgement. A rule is not a program of steps and conditions."
- 17 November, 06:23 UTC, held list, at your comment on draft 39: "put it on a held list that we need to review the skill evolution ... the distribution of instructions between the router, skill MD, and the subpages". "No action right now."
- 24 November: an audit of the held list found the principle in the skill and the pass not run, with no line of PLAN that schedules it.
- 2 December: the coordinator skill gained a guard: "If a flag's fix would be a list of cases, decline the flag, or meet it with a principle that covers the cases" (`skill-rewrite.md`, "The method", step 3).
- 7 December: a second audit found the same: the principle in the skill, the pass neither run nor scheduled.
- 15 December: the inventory before the launch listed the review of the skills' evolution as "Parked at his word, not owed now".
- 16 December: the held-list study argued the other side: "A general principle has no moment." At the moment of a step, the nearest concrete text wins. Its fix was a question asked at that moment, the three questions before a test.
- 19 December, 09:5x UTC: your principle candidate, on the held list.
- Today: no PLAN line and no review-queue item hold the pass.

Why the skills grew against a rule that they hold, from what the record shows:

- The writer's standing brief sends it to the seven writing principles of 8 October (`reviews/skills-writing-principles.md`), not to the rule of 2 November. Two of the seven can pull toward cases and away from reasons: "State a rule for exactly the cases where it holds", and "add a reason only where it helps judge a case the rule does not name".
- After each landing, the writer fixes the cold read's flags with no coordinator between: "Take every flag of high or medium confidence" (`tools/record-landing/skill-fixes.md`). The guard against a list of cases is the coordinator's step, so it does not reach these fixes. A cold read's flag is how "Where the goal already holds on the base, write no new test" entered the part on tests (test-rules map, `378aeead0d`).
- No pass over the existing text has run. The guard and the principle act only on new changes.
- The copies in the briefs, the script and the batch records restate the steps of a rule without its purpose.

### Rules as triggers and exemptions, beside rules as a principle with its purpose

Written as triggers and exemptions (current text):

- The coordinator skill, `SKILL.md:134`, on changing the skill: "A fix of a path or a section name is a change too, except at an approved draft's landing (`references/skill-rewrite.md`, "The method", step 7). The writer's fixes of the cold read's flags land with no second cold read. Then the change lands without the curator's yes, also when you proposed it, unless the bullet after next says that it waits. A line of `references/sources.md` is not a rule, and needs neither a cold read nor a report."
- `skill-rewrite.md`, step 7, on what leaves a page: "Its landing, the commit of the approved words, gets no item, unless it fixed a hit of the skills' lint ... or a wrong path or section name: then one item shows the fix alone. A change of citation form alone ... gets no item either." And: "The curator's word that they read the page up to an item drops a folded item only if the fold was published before the word's time." Seven bullets of such cases make up the step.
- `references/delegating.md:21`, on the Fable tiers: "Run every Fable worker on Fable 5.1 until a Fable newer than 5.2 is released. Run one on Fable 5 only where the curator names Fable 5. The curator did so on 2026-12-18. Run a worker on Fable 5.2 only when the curator asks for Fable 5.2 by name. When a Fable newer than 5.2 is released, this rule lapses."
- Five clauses in the coordinator skill exist only to say which rule wins: "This holds over 'Act on their summaries'" (`SKILL.md:81`), "This holds over the bullet above" (`:168`, and `delegating.md:57`), "This holds over the rest of 'Quiet times'" (`:194`), "The alarm holds over the rules of 'Quiet times'" (`:296`). Each marks two rules that collide.

Written as a principle with its purpose:

- `fortress-repo`, `SKILL.md:167`: "When you probe or debug, change one thing at a time, so that each result has one cause."
- The coordinator skill, `SKILL.md:133`: "Weigh a rule by what it protects against what it costs. If its words would defeat its purpose, do the better thing, say so in one line, and propose a fix."
- The three questions, `SKILL.md:85-90`: the moment ("Before a test, a check or a measurement goes into a brief or a plan"), the questions, and the purpose: "give the wrong outcome as its reason, never a rule's name". The test-rules map calls it the best stated of all the test texts.
- The page rule of `skill-rewrite.md`, step 7, opens with its purpose in one clause: "only the landed changes that the curator has not read, so that no change lands unseen while the curator is away". The seven bullets that follow are the cases.

The record's two views together suggest a form: the principle, its purpose, and the moment at which it applies, written once, with no copy elsewhere. That is my reading, not a decision.

## What each finding needs

### Fixes that need no decision

1. Give the skill writer's standing brief and the cold reader's brief the rule of 2 November in `skill-rewrite.md` (a rule states a principle with its benefit, not a program of conditions), beside the seven principles. No rule asks for your yes to these two briefs.
2. Put the guard against a fix that is a list of cases into the landing's `skill-fixes.md`. The landing's briefs change only at your yes, so its words go to you, but there is no choice to make.
3. Write a default for review-queue item 625, the form of the page of `fortress-repo` changes. The coordinator skill asks a default of every decision.
4. Put the six boot rules of 15 December on the page of skill drafts, as promised that day.
5. The fixes in today's two reports stand as they wrote them: the manual's twelfth check, the six citations of removed POSITIONS entries, the three questions for `fortress-repo`, the definition of a repair round, the list of 24 atomic runs in one home (`batch-workflow-explained`, "Findings that need no decision"); the reason of the failing run in the part on tests, and the other seven (`test-rules-map`, "Fixes"). Their edits of the script are the coordinator's, between runs.

### Questions that are yours

**Question 1. When does the process work start?**

1. Now, as a bounded first step between batch 42's runs: the fixes above; one part rewritten as principles, tested against its old text by a quiz of the decisions it bears on, as the record tests a rewrite of FACTS, and shown to you as a page; and a proposal for the unread pages. The whole pass waits for batch 42's last run.
2. After batch 42's last run lands, and before the optimization phase: the whole pass over the skills and the role texts at once.
3. Now, whole: hold run 3 after run 2 lands, do the whole pass, then go on.

How they weigh: option 1 costs least now and gives the data that a whole pass needs, but leaves most text as it is for weeks. Option 2 keeps the climb's pace, but each landing until then adds page items, and flag fixes with no guard against cases. Option 3 is the cleanest and stops the climb for the length of the pass.

**Question 2. What review does a text that is not a skill get?** This settles drafts 180 and 181. For the batch script, your words of 10:34 today answer it: the coordinator changes it between runs with no cold read and no page, and its prompts point to the skill, not restate it. The question stays for the other texts.

1. One method for all: every text that holds rules of work (the workflows' role texts and briefs, the standing briefs) goes by the skills' method, with an item on a page.
2. A method per kind, written in one place in the coordinator skill. The skills stay as now. A workflow's role texts and briefs go by your yes to a draft that opens with what it achieves and its options, then the exact words (draft 180). The batch record and one-task briefs keep no review of yours.
3. Only the skills hold rules of work. Every other text names the task and its wiring and points to the skill for how to work. A rule found in another text moves into a skill, by the skills' method, and is cut where it was.

How they weigh: option 1 gives every rule one review, and puts more items on pages that already wait. Option 2 is the least change, and keeps three kinds of review to remember. Option 3 cuts the copies at their source and fits the mix that today's two reports recommend, and a rule that moves into `fortress-repo` lands after a cold read, without your yes. Draft 180 fits option 2; draft 181, a page that opens the same way, fits option 1.

**Question 3. How do the skills come back to principles?**

1. The coordinator skill first, by its heavier method: the baseline interview of the current model, a list of the rules kept because their failure is on record, a writer from scratch, and a cold read as the coordinator. Then `fortress-repo`. The distribution between the description, `SKILL.md` and the parts (your point of 17 November) is set in the outline.
2. `fortress-repo` first, part by part, since every worker reads it: each part rewritten as principles with their purpose and moment, each tested by a decision quiz against its old text.
3. No separate pass: each part is rewritten in the new form the next time a change touches it, with the writer's and the landing's briefs changed to carry the form.

How they weigh: option 1 starts where most of your held points land, the coordinator's own work, and costs the most. Option 2 reaches every worker first, and leaves the coordinator's texts as they are longer. Option 3 costs least, and leaves untouched parts as they are, perhaps for good.

## What I recommend you do first, and why

Answer question 1. I recommend option 1, the bounded first step now.

- The cost of waiting grows with each landing. Each one adds items to the pages that you have not read, and its fix step takes every flag of the cold read, with no one to decline a fix that is a list of cases.
- The pages show that the review you have does not work for you: 186 items wait, and on 16 November you called 60 "hopeless". Any review method that you choose in question 2 rests on a page that you can read. A pilot shows whether a part written as principles is shorter, and whether you can read it.
- The record holds a real doubt about your view: the study of 16 December found that a principle with no moment loses to the nearest concrete text. A pilot on one part tests that doubt cheaply, before a whole pass rests on it.
- The optimization phase needs a new process, the benchmark suite's method. Under option 1 it can be the first process written in the new form, not the last one written in the old.
- Batch 42 runs in its own worktrees. The first step changes only skills and briefs in the main tree, outside a run's gather and commit, as the batch's rules allow.

Then answer question 2. For the pilot, I suggest the page rules of `skill-rewrite.md`, step 7: they decide how you read, they are the clearest case of rules by cases, and their purpose already fits in one clause. A pilot on the part on tests would also serve, since the test-first copies start there.

## What I read and ran

- Read: the coordinator skill whole, as a document; `fortress-repo`'s `SKILL.md`, `records.md` and `committing.md`; today's two reports and the timeline; the held list; `skills-writing-principles.md`; the two pages' sources; the READMEs of the record-landing, orientation, clarity, mining, ledger pass, ledger clarity, PLAN consolidation and revival-page tools and of the baseline interview; the skill writer's, cold reader's and the landing's fix briefs; the batch manual's sections on preparing a record and on the landing; the held-list loop study, sections 2.2 and 2.3; the audits of 24 November and 7 December on the held lines of 2 and 17 November.
- Ran: sizes of the skills at twelve points of their git history (`git ls-tree -l`); counts of the pages' items; greps of PLAN, the review queue, INDEX (`facts-extract.sh 'index:principles'`, `'index:minimal'`, `'index:week'`) and the commit messages.
- Not done: I read no transcript, so every word of yours here comes from the held list, the record or today's timeline. The count of about twenty processes is mine; another reader would group them a little differently. I changed no file but this report and its INDEX line.
