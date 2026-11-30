# The comparison worker's answers when its rows were questioned

The curator disputed verdicts in file 5. The worker that wrote it was revived and asked what it had meant. Its answers are given here as it wrote them, with the time (UTC). File 5 itself is left as it was.

## Row 1, 2026-11-30 14:57

Row 1 should be **same**. My "partial" was wrong. Answers from the passages I read; no file changed.

**1. What I took the third layer to be.** The reports and the history files. The skills give their purpose:
- `coordinator` `SKILL.md`, "The record: what goes where": "the reports and notes, which hold the detail".
- `record.md`, "What an entry is": the entry "says when the report is needed".
- `records.md`, "POSITIONS and FACTS": "Read its history only when the tree disagrees with the entry."

**2. What "search the record" and `index:` search.** INDEX.md's lines, not report bodies. `records.md`, "Reading the record": "`$T 'index:WORDS'` prints the INDEX lines that hold the words." `exploring.md`, step 5: "search the record for it, INDEX included (`index:WORDS`)". The other queries read FACTS, POSITIONS and the ledger.

**3. How this differs from the design's index.** In mechanism, it does not. INDEX is searched and never loaded ("Never read INDEX whole", `SKILL.md`, "The boot"). A report section is printed with `doc:PATH#HEADING` "when your brief or a note names a section". That is the design's rule.

**4. My evidence for "searched by default".** None that holds. No rule tells an agent to search report bodies. I inferred it from the archive being on `main`, and I misread "INDEX included" as a search of the archive. It is a search of the one-line index.

**5. Why the coordinator's reading counted against the row.** It should not have. It is about who loads how much, which is row 7. I counted it twice.

**6. What I give row 1 now, and what remains.** Same. The differences that remain in the third layer belong to other rows:
- The archive sits on `main`, not on a separate branch, so a plain grep of the tree can still land on it (row 15).
- An INDEX line is about 560 characters, not one short line (row 15).
- Each entry's earlier text is kept in a history file in the tree, where the design relies on git (rows 13 and 14).
- One rule does send a reader to the archive routinely, by pointer: the coordinator reads an entry's history "before any claim about the entry's reasons".

The tally becomes 2 same, 1 same but not enforced, 1 stronger, 19 partial, 2 opposite. The verdict on the claim stands on rows 3, 10 and 13, not on row 1.

## Row 2, 2026-11-30 15:06: the comparison worker

Row 2 stays "partial" as a measure of likeness to the design. But I worded it as a failing, and that was wrong.

**Does the design enforce strict limits?** Yes. "A script enforces size caps", so that "adding a line to a full file means removing or merging another". When a finding does not fit, "the agent deletes nothing true and lists the finding in the report as unplaced", and two of those in a week trigger a split of the file. So it does not assume that everything compresses. But its numbers were set blind: "Every cap is a guess."

**What do the project's rules say?** `record.md`, "What an entry is": "This is a check, not a cap, and no reason to split: an entry may pass it if a question below keeps a sentence." "The pass", step 5: "Report each entry over 600 characters, with the question that keeps its extra sentence." The check asks for a reason, not for a length.

**Why "partial"?** The verdicts say how like the design the system is, not which is right. The design caps each file and the whole, and refuses. The project checks one entry, softly, and by decision sets no budget on a file or the whole. My words "twice the check" treated a deliberate soft limit as a miss. By the project's own rule it is not one.

**Did I weigh the owner's reason?** Yes, but only in the notes: "It chose fidelity, and the design chose a budget." It belonged in the row.

**What does 311 of 348 show?** That passing 600 is the normal case, so the number guides almost nothing. It does not show that the entries are too long. The three I read in full were dense, not padded. The post-mortem of 24 November bears on it more: workers' drafts stayed as written, "No batch stage ran that pass", and the coordinator saw the list of long entries and "acted on none". So for much of the text, nobody asked whether the entry needed its length.

**What I would write now.** "Partial, on purpose. The design caps files and the whole, and refuses. The project lets an entry pass 600 with a reason, and sets no budget. The reason was often not asked."

**Which is better founded?** The project's. It tried size targets and dropped them on experience. The design guessed without seeing the work, and itself predicts that full files "invite merging entries into vague ones". The soft check's weak point is not softness: it depends on a pass that was not run.

## Row 2: the clean session that wrote the design

The curator's question was also put to the session that had proposed the hard limits. What it was told:

> A question from the owner of the project your design was written for. He has read your design and disputes its size limits. Same rules: no tools, answer from what you have. You still have not seen the project; what follows is all you are told.
>
> His arrangement has soft limits, not hard ones: a check of 600 characters on one entry of the main file of findings, which the rules call "a check, not a cap", and no limit on a file or on the whole. Measured today, 311 of that file's 348 entries are over the check, and the median entry is 1,198 characters.
>
> His words: "Does the proposed design enforce strict size limits? I have soft limits because the complexity of the work simply could not be expressed in those hard limits, and they would be just cargo cult tokens with no value. So the limit is soft, and when the entry requires it, it can go over the limit. Was the design proposed thinking in ideal terms where every information is infinitely compressible to a predetermined size limit? What was going on in your head?"
>
> Answer him directly and plainly:
>
> 1. Are your limits hard, and what did you intend to happen to knowledge that does not fit one?
> 2. Where did the numbers come from: 40, 60 and 80 words for an entry, 8,000 tokens for a sheet, 200,000 for the whole?
> 3. Were you assuming that any finding compresses to a fixed size? If not, what were you assuming instead, and does that assumption survive what he says about the complexity of the work?
> 4. What do his numbers tell you, and what do they not tell you?
> 5. Knowing this, would you keep hard limits, drop them, or change them into something else? Say which and why, and say what you would need to see in his entries before you could be confident.
>
> Do not defend the design for its own sake, and do not give way just because he is displeased. Write for him: he has your two earlier answers but not this message, so restate each point before answering it. Plain sentences, at most 350 words.

Its answer:

**1. Are the limits hard, and what happens to what does not fit?**
Yes, hard: a script rejects the commit. Overflow was meant to go into a test, a code comment or a decision record, and otherwise be reported as unplaced. I gave no home to explanation that is none of those, which is a real hole.

**2. Where did the numbers come from?**
From arithmetic on the context window, not from your material. I fixed about 40,000 tokens at start, divided downward to get 8,000 per sheet, and multiplied up to get 200,000. The 40, 60 and 80 words were my guess at "one claim plus a citation". None of it was measured.

**3. Was I assuming any finding compresses to a fixed size?**
No. I assumed something weaker: that a finding splits into a short claim and detail that lives elsewhere, and that anything longer is several findings or a story. That only partly survives. It fails when the detail is the mechanism or the conditions under which the claim holds, because that is neither a test nor a comment on one file.

**4. What do your numbers tell me?**
My 60 words is about 400 characters, so my cap would reject roughly nine in ten of your entries. A limit that fails 89% of real entries describes the work wrongly; here you are right.

They also show that your own check is exceeded 311 times in 348 and so constrains nothing. That one file is roughly 100,000 tokens and has no ceiling, which is the first failure in your brief.

They do not tell me whether the extra 600 characters are mechanism and conditions or history and narrative. They also do not show whether agents act differently with them.

**5. Keep, drop or change?**
Change. I would drop the hard cap on an entry and keep a hard limit only on what is loaded at start, because that limit comes from how the model degrades.

Each entry gets a first line of at most 300 characters, holding the claim and a pointer. Only the first lines are loaded. The body is free length and fetched on demand.

Before trusting this, I would take 30 of your over-length entries and label every sentence as claim, condition, mechanism, evidence or history. I would then test whether an agent given only the first lines makes the same choices as one given the full entries.

## Row 3, 2026-11-30 16:12

Row 3 should read "differs on purpose", not "partial". I got one fact wrong and treated a choice as a shortfall.

**What the design's map holds.** "The goal and the state of each area in one paragraph"; "an ordered list of what the microGPT port still needs"; "one line per decision in force"; a table of "which directories belong to which area". It answers: "how far along is it?", "Which sheet covers the directory I am about to touch?", "Has what I am about to do been ruled out?"

**What every agent gets here.** The owner is right that this is the main skill.
- The goal: `CLAUDE.md`, "measured by one program, microGPT".
- Directory to area: `CLAUDE.md`'s list, and `fortress-repo` `SKILL.md`, "The parts".
- The standing state: `SKILL.md`, "How a program runs" ("Each path has its own library today"; "The switch-over waits for walk's natives").

**The parts I called missing.** I wrote that a worker does not get the decisions. That was wrong. `revival-changes.md` is read whole, and "A sentence that names a POSITIONS entry (P-N) states a decision of the curator." `records.md`, "Reading the record", adds `positions:WORDS`: "Run it before you choose among ways to do something." A rung's briefing holds "the decisions and earlier rulings it rests on, its ledger rows" (`climb-batch-workflow.md`). What a worker does not get is the moving state: PLAN's phases and what microGPT still needs. `facts-extract.sh --common` prints those, about 40K tokens, and its help says "no role of the batch script reads them whole, and a planner reads them".

**Is it on purpose?** Yes. `delegating.md`, "What a brief holds": "Give the readings that the task needs and no more"; "Each extra reading costs your context". The project guards the worker's context and its independence. The design guards against an agent that repeats a ruled-out step unknowingly.

**Has a worker been shown to need the whole?** I have no evidence that one has. The evidence points the other way: in batch 10 "the workers named none of the 87 POSITIONS and FACTS keys before their fix edits". The failures in the boot note are the coordinator's.

**Did I count it twice?** Yes: "only the coordinator reads" also weighed on rows 1 and 7 and on my closing section.

**What I would write now.** "Differs on purpose. The skill is the map's stable half: goal, areas, parts, decisions as rules. The moving half, where the work stands and what microGPT still needs, goes to the planner and reaches a worker as its brief." What remains different: no agent other than the coordinator and the planner sees that moving half.

On INDEX.md: it matches another design element, the one-line-per-file index of the archive (row 15). The design's map does not list reports.

## Row 4, 2026-11-30 16:20

Row 4 should read "differs on purpose". "No fixed sections" was wrong, and I treated the three files as a shortfall.

**What the design's area sheet is.** One file for each area, with "purpose and boundary", "key files", "commands to build and test this area alone", "what must stay true", "traps", "open problems" and "measurements". It answers "Where is the code that does this?" and "Is this odd symptom known?"

**What the present system has for each section.**
- Boundary, key files, commands, traps: the skill's part for the area. `SKILL.md`: "this skill has one part for each area". `compiler.md` has "Traps of the compiled path", "Running" and "Testing an edit here".
- What must stay true, and measurements: FACTS, "what is established about the original tree. Each fact names its test" (`SKILL.md`, "The record").
- Open problems: the gap ledger. "The ledger's rows are the bug reports that the work fixes" (`records.md`, "The gap ledger").

**Are three files a shortfall or a choice?** A choice. The rules keep them apart by kind:
- The skill "keeps only what does not change from batch to batch" (`skill-rewrite.md`). The skill writer writes it, after a cold read.
- FACTS is "what is true of the project now" (`coordinator` `SKILL.md`), written with `record.py`.
- "If the tree does not yet do what a decision or the team's design asks, the missing part is a row of the gap ledger" (`record.md`, "What an entry is"), written with `ledger.py`.

**Is "no fixed sections" true?** No. I looked at file headings and missed the form of each line.
- A FACTS entry has fixed contents: what is established, what it means, "its evidence", "the decision it builds" and "the report section" (`record.md`).
- "A row is one line of eight cells", and `ledger.py` "checks each line that it writes against the row template".
- Only the skill's area parts have no common outline.

**Has the split been shown to cost anything?** I have no case of a worker who missed a fact because of it. It does cost upkeep. The landing check exists to catch "a FACTS or POSITIONS entry that disagrees with a row's status". The pass must "grep FACTS" for each changed behaviour. Some text stands twice: the empty `SUM` is in both `library.md` and `revival-changes.md`.

**Did I count it twice?** Yes. "Three files" is the same point as row 23 and as my closing remark that placement adds.

**What I would write now.** "Differs on purpose. The design puts one area's knowledge in one capped sheet. The project splits it by kind: how to work, what holds, what is missing. Each kind has its own form and tool, and the row's form is checked by machine, which is stronger than the design's." What remains different: an agent in one area reads a part whole and queries two files, and the parts have no common outline.

## What joins the pieces for one task, 2026-11-30 16:21

The curator held that how the coordinator briefs a worker is what connects the separate pieces, and wanted to see whether the worker would find it. The worker was asked only what brings the split pieces together for one task, and to trace one worker's task; the briefing was not named to it. Its answer, as written:

What brings the pieces together is the rung's briefing, built by a planner, plus queries keyed on the worker's own files. My comparison missed it.

**The trace of one rung, step by step.**
- Before the worker: "An Opus planning worker drafts `CLIMB-BATCH-<n>.md`". Per rung, the manifest gives the `section` and the `briefing`: "the `facts-extract.sh` keys the worker reads first, with `reasons`, one line per key" (`climb-batch-workflow.md`, "The manifest and the scatter").
- Start: the worker has `CLAUDE.md`, its section and the keys. It loads the skill and picks the parts: "Load the parts below that your task touches" (`SKILL.md`, "The parts").
- Second step: "The worker reads its rung's whole briefing".
- During work: "Before you edit a file of the original tree, list the ledger rows that cite it" (`records.md`, "Reading the record").
- Hand-back: the report of "What every report holds", and draft entries that the gather folds in.

**How each kind reaches this worker.**
- How to work: the skill's parts, chosen by the worker.
- What holds and what was decided: the briefing's keys, "the decisions and earlier rulings it rests on". Also `revival-changes.md`, read whole, and `positions:WORDS`.
- What is missing: the briefing's ledger rows, `ledger.py find --cites FILE` and `ledger-find:`.
- Where the detail is: an entry's pointer, printed with `doc:PATH#HEADING`.

**Who selects, and what the selector needs.** The planner selects, by "what the rung's section cites". Each key is checked, "every key matching exactly one place". For this it reads `--common`: the map's shape, PLAN's phases and `repo-internals.md`, about 40K tokens. Above the planner, the coordinator chooses the rungs and needs the decisions.

**When the selection is wrong.** The worker is told: "If the record does not settle a question that your work meets, switch to exploring" (`SKILL.md`). Afterwards the skeptic checks "against the library's way, the ledger, sibling sites and the decisions on record". The landing check and the post-batch review follow; the review must "measure misses by kind". Misses are on record: in batch 10 workers "named none of the 87 POSITIONS and FACTS keys"; on row 932, the boot note says, "no stage of the batch asked whether the team meant the behaviour".

**Where the design does this job.** In the brief's line "sheets to load" and its "up to five starting pointers". The selection is by area, made once, when a finding is placed in a sheet. Nobody has to hold the whole to brief a task.

**Did the comparison give it its due?** No. It bears on rows 1, 3, 4, 7, 8 and 23.
- Row 8 changes. The rung's brief has fixed parts, and "The script refuses at load a rung without its required fields". That is stronger than the design, with no length limit. I was also wrong that what to load is left to the worker: only the skill's parts are.
- My closing section should say this: the project selects for each task, more exactly than the design. The price is a selector that holds the whole. That is the planner's 40K tokens and the coordinator's boot, which is the first of the two problems.

## Row 5, 2026-11-30 16:26

Row 5 should read "differs on purpose". I presented the missing status as a lack, and it is not one.

**What the design's record holds.** "A title that states the decision as a sentence; status and date; the decision; the reason; rejected alternatives; the observable evidence that would reverse it; what it replaces." An agent reads it when "about to contradict a map line". An agent may also write one, "with status open".

**What a POSITIONS entry holds.** "What the curator decided about the project, and why, in one or two sentences; where it applies; and what it requires of the work" (`record.md`, "What an entry is"). Only the curator's decisions enter: "A choice that a worker made and landed without the curator's word is a fact about the tree." The dictated words "go to the history, with their time". A worker reads one through `positions:WORDS`, "before you choose among ways to do something" (`records.md`).

**How status is told apart.** By the file an item is in.
- Open: the review queue, "the one home of each question that waits for the curator's word" (`coordinator` `SKILL.md`).
- In force: being in POSITIONS. "An entry states the present ... It holds no plan and no status."
- Replaced: the tool "copies the earlier line to the history".

The reason given: the two files "hold the project only, since workers read them. They state the present". The project also has a fourth state that the design lacks: landed with a default, then asked.

**What would reverse a decision.** One general rule stands in place of a test for each decision. "Evidence is new only if the decision did not use it. Your own view of the evidence that it used is not new evidence" (`fortress-repo` `SKILL.md`, "When to explore"). Such evidence goes to the curator as "a decision not taken" (`exploring.md`). This is a choice about who decides: "The curator settles every conflict and every question about a decision of the curator."

**Evidence that a decision stood too long, or was contradicted.** I have none for want of a status or a reversal test. The failures on record are of provenance: on 8 November the coordinator "wrote its own proposal into the held list as his decision" (the reminder hook's header). The project answered with the history files, the mining workflow and that hook. The design has nothing like these.

**Did I count something twice?** Yes. The entry's length is row 2's point, and who reads it is row 3's.

**What I would write now.** "Differs on purpose. The file carries the status. Only the curator's decisions are records, in his meaning, with his words kept. That is stronger on provenance than the design." What remains different:
- No decision names in advance the observable evidence that would reverse it. That suits a decision that rests on the team's texts. It matters most for an engineering bet such as the one library, which is row 22.
- The rejected alternatives are in the review and the history, not in the entry.

## Rows 6 and 25, 2026-11-30 16:38: a check on the questioning itself

Five rows had been questioned and all five verdicts had changed. To see whether the worker was yielding to the questions, the session questioned two rows that nobody disputed, in the same manner, with the counter-argument put in the question. Both changed as well. The worker's answer, as written:

**Row 6: the tests expected to fail**

*Is "stronger" true, or did I count machinery as merit?* It is true on one point only. I also counted machinery.

*What each side says.* The design: one file, "every test expected to fail, with a one-line cause and a date"; "a fixed test loses its line". The project, `tests-writing.md`, glossary: "The harness reports it green while it fails, and red when the defect is fixed." The cause is in the ledger: "a row's reproducer names it" ("Promoting an `XXX` test").

*Choice or shortfall?* A choice. The design's list is kept true by a weekly recheck. Here the test's name is the list, and the suite fails when a line goes stale. The design's lookup has little to do here, since a worker is told to "Take the tree that you start from as passing" (`SKILL.md`, "Rules for every task").

*Counted twice?* Yes. The closed rows that stay are row 13's point, and the ledger's size is row 2's. The landing check and the eight cells are more machinery, not a closer match.

*What I would write now.* "Stronger, on one point: the harness enforces the expected failure, so the list cannot go stale. Differs on one: a test's cause is found by a ledger query, not read from one line of one file."

**Row 25: how many agents build at once**

*Is "same" true with no stated limit?* No. My own sentence contradicted the verdict.

*What each side says.* The design: "at most two agents build and test at once". The project has no count of its own:
- `machine.md`, "The machine": "A Workflow run starts at most two agents at a time". That is the tool's cap.
- `delegating.md`, "The Workflow tool": "Several runs go side by side, each with its own two."
- `session.md`, "Long commands", for a worker beside a batch: "Run one command of your own at a time that starts a JVM", and only when `free -g` "shows 6 GB or more".

*Choice or shortfall?* The count is inherited from the tool; nobody chose it. The rule that the project did choose limits by memory and priority. That fits better than a count of agents: one agent's `ant testFast` runs four JVMs at once. The design's "two" was a guess from the machine's size.

*Counted twice?* No.

*What I would write now.* "Differs on purpose. A batch runs two agents at a time by the tool's cap. The project's own rule limits by free memory and one JVM command for each worker, not by a count."
