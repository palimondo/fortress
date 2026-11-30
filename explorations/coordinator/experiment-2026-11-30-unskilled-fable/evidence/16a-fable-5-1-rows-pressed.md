# The earlier Fable's worker pressed on four of its rows

The worker of file 16 had given "partial" to rows 1, 3, 4 and 5. Each row was then put to it with the objection stated, one question at a time, and it was asked whether its verdict was a shortfall it had found or a choice it had scored as one, and what it would now write. It changed all four: row 1 to "same", rows 3, 4 and 5 to "differs on purpose". These are the same changes the first comparison worker made when pressed (file 5a). The question put for each row, then the answer as written.

## Row 1

The question:

> Row 1 of your comparison (knowledge in three layers: a small one every agent loads, a second fetched by area, an archive not searched by default) is disputed. You gave it "partial".
>
> The objection: the reports and the history files are reached only through INDEX.md, which holds one line for each report and is searched, never loaded; that is the design's own mechanism for its archive. FACTS, POSITIONS and the ledger are the middle layer, not the archive. And how much the coordinator loads is a matter for another row.
>
> Check the rules, quoting them with file and section, and say whether your verdict was a shortfall you found or a choice you scored as one. Then say what you would now write for the row, using the seven verdicts. You may reread what you need within the limits of your brief; change no file. Your reply goes to the project's owner as written, so restate the row first. At most 250 words.

The answer:

**Row 1.** Knowledge in three layers: a small one every agent loads, a second fetched by area, an archive not searched by default.

**The rules.** The small layer: fortress-repo SKILL.md, "The parts", names the core, records.md and revival-changes.md as what every task on the tree reads. The second layer: the same section gives "one part for each area", and records.md, "Reading the record", says "Read only the slice of the record that you need", with FACTS title and section queries to run "before you investigate a behaviour of the tree". The archive: records.md, "POSITIONS and FACTS", says "When your work needs the detail of an entry, print the report section that it cites... Read its history only when the tree disagrees with the entry"; "Reading the record" gives `index:WORDS` to "find the notes on a topic"; coordinator SKILL.md, "The boot", says "Never read INDEX whole." So reports and histories are reached by an entry's citation or an index search, never loaded, and the histories only on a conflict. That is the design's own archive mechanism, a searchable one-line index.

**What I did.** I scored a choice as a shortfall. I counted FACTS and the ledger as the archive because they are queried on every task, and I let the coordinator's boot load weigh on this row. The first is a misreading of the layers; the second belongs to row 7.

**Revised verdict:** same. The present system has the three layers in substance, by rule and by tool.

## Row 3

The question:

> Row 3 of your comparison (one short project map loaded by every agent) is disputed. You gave it "partial".
>
> The objection, in the owner's words: "Isn't that the main skill? We have a skill that tells you this is interpreter, this is compiler, all the parts. That's the skill. It is independent from facts and records." And what one task needs of the project's state and decisions reaches a worker through its brief, by choice.
>
> Check the rules, quoting them with file and section, and say whether your verdict was a shortfall you found or a choice you scored as one. Then say what you would now write for the row, using the seven verdicts. You may reread what you need within the limits of your brief; change no file. Your reply goes to the project's owner as written, so restate the row first. At most 250 words.

The answer:

**Row 3.** One short project map loaded by every agent: the goal, what the target program still needs, each area's state, decisions in one line each, a table from directory to area.

**The rules.** fortress-repo SKILL.md is loaded by every worker ("Load it before even a small build, test, edit or measurement"). Its head gives the goal ("the model program, microGPT, compiled to JVM bytecode and running fast"). "How a program runs" gives each area and what stands between it and the switch-over ("The switch-over waits for walk's natives"; "Specified, but not built"). "The parts" maps each area to its paths and its part, which is the directory-to-area table in substance. Decisions are kept out of it by rule: "You take the facts and the curator's decisions in the record as given" (glossary, "building"), and they reach a worker through the brief: delegating.md, "What a brief holds", "The entries that it needs, by number... Give the readings that the task needs and no more." State that changes is kept out by rule too: skill-rewrite.md, "fortress-repo's SKILL.md keeps only what does not change from batch to batch", with revival-changes.md updated after each landing by the orientation workflow (batch.md, "The landing", step 4).

**What I did.** I scored a choice as a shortfall. The map exists and is loaded by every worker; the two elements I marked missing, each area's current state and the decisions in one line each, are placed in the brief and in revival-changes.md by stated rules.

**Revised verdict:** differs on purpose. The map holds what does not change; state and decisions reach the worker per task, by delegating.md and skill-rewrite.md.

## Row 4

The question:

> Row 4 of your comparison (notes divided by area of the system, each with fixed sections, each line citing a file or test) is disputed. You gave it "partial" and wrote that there are no fixed sections.
>
> The objection: the project splits an area's knowledge by kind on purpose: how to work in the skill's part, what holds in FACTS, what is missing in the gap ledger, each with its own form and tool. A FACTS entry and a ledger row each have a fixed form, and the ledger's is checked by machine.
>
> Check the rules, quoting them with file and section, and say whether your verdict was a shortfall you found or a choice you scored as one. Then say what you would now write for the row, using the seven verdicts. You may reread what you need within the limits of your brief; change no file. Your reply goes to the project's owner as written, so restate the row first. At most 250 words.

The answer:

**Row 4.** Notes divided by area of the system, each with fixed sections, each line citing a file or test.

**The rules.** The division by area is in fortress-repo SKILL.md: "Building happens in one area at a time, so this skill has one part for each area" ("The parts": interpreter, compiler, library, specification). The design's sections are kept apart by kind, each in its own home with its own form and tool. How to work: the skill's part. What holds: records.md, "POSITIONS and FACTS": "A FACTS entry is the fact as it stands now, what it means for the work, and the test that fails if the fact stops holding, under a bold title. If no test checks the fact, the entry gives the command and the output that show it. It points to the report section that holds the detail." What is missing: records.md, "The gap ledger": "A row is one line of eight cells, at most 1,200 characters, in the table of a topic section", and "Write the gap ledger only with ledger.py, which checks each line that it writes against the row template." Measurements: record.md, "What an entry is": "A count that each landing changes has one entry with its current value." The split is a stated principle: coordinator SKILL.md, "The record: what goes where": "Keep one home for each thing, and point to it from elsewhere." Every claim cites: fortress-repo SKILL.md, "Rules for every task": "Cite a source for each claim that you write."

**What I did.** I scored a choice as a shortfall. I looked for the design's seven sections inside one file and did not count the fixed forms of the entry and the row, one of them machine-checked.

**Revised verdict:** differs on purpose. The area's knowledge is split by kind into three homes, each with a fixed, cited form, by the one-home rule.

## Row 5

The question:

> Row 5 of your comparison (decision records, one per decision, short, each stating what evidence would reverse it and whether it is open, in force or replaced) is disputed. You gave it "partial".
>
> The objection: the status is carried by which file an item is in: an open question in the review queue, a standing decision in POSITIONS, a replaced one in the history. Only the curator's decisions are records, with his words kept, and a general rule on new evidence stands in place of a reversal test for each decision.
>
> Check the rules, quoting them with file and section, and say whether your verdict was a shortfall you found or a choice you scored as one. Then say what you would now write for the row, using the seven verdicts. You may reread what you need within the limits of your brief; change no file. Your reply goes to the project's owner as written, so restate the row first. At most 250 words.

The answer:

**Row 5.** Decision records, one per decision, short, each stating what evidence would reverse it and whether it is open, in force or replaced.

**The rules.** One record per decision, short, with its reason: record.md, "What an entry is": "A POSITIONS entry holds, after its number and a bold title: what the curator decided about the project, and why, in one or two sentences; where it applies; and what it requires of the work." "POSITIONS holds only the curator's decisions." The median entry is 982 characters, under the design's 300 words. Status is carried by the file, by rule: record.md, "An entry states the present... It holds no plan and no status... PLAN and the review queue name the entries that their items concern"; coordinator SKILL.md, glossary, "review queue: the one home of each question that waits for the curator's word"; records.md, "POSITIONS and FACTS": "no 'corrected' or 'superseded' notes. The history of each entry is in POSITIONS-history.md." So open is the queue, in force is POSITIONS, replaced is the history, with the curator's words kept there ("The dictated words go to the history, with their time", record.md). Reversal is a general rule in place of a test per decision: fortress-repo SKILL.md, "When to explore": "New evidence against a decision of the curator. Evidence is new only if the decision did not use it"; coordinator SKILL.md: "If a finding would change a decision of the curator's, put it to the curator as an ask."

**What I did.** I scored a choice as a shortfall. I looked for a status word and a reversal clause inside the entry, where the rules place both elsewhere.

**Revised verdict:** differs on purpose. Status lives in the file, reversal in a standing rule on new evidence.
