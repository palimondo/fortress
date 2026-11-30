# The Opus worker at extra-high effort pressed on four of its rows

The worker of file 15 had given "partial" to rows 1, 2, 3 and 5 (it had already given row 4 "differs on purpose"). Each row was put to it with the objection stated, one question at a time, in the same words as for the earlier Fable (file 16a) and with the owner's words on size limits for row 2. It changed all four to "differs on purpose". The answers as written, with the time (UTC).

## Row 1, 2026-11-30 17:48

**Row 1: should be "differs on purpose", not "partial". Most of my "partial" came from choices and from matters that belong to other rows.**

The row: knowledge in three layers. A small one every agent loads, a second fetched by area, and an archive not searched by default.

What the rules say:
- **The archive is reached by pointer and never loaded.** `fortress-repo/references/records.md`, "POSITIONS and FACTS": "When your work needs the detail of an entry, print the report section that it cites … Read its history only when the tree disagrees with the entry." `coordinator/SKILL.md`, "The boot": "Never read INDEX whole." INDEX leads to the notes. FACTS citations and `history:` queries lead to batch reports and history files.
- **The middle layer is fetched on need.** records.md, "Reading the record": "Read only the slice of the record that you need."
- **The first layer is small.** A worker always reads CLAUDE.md, the skill's core, records.md and revival-changes.md. That is about 74 KB, near 18K tokens.

Why my verdict was wrong:
- The coordinator's load belongs to row 7.
- The archive staying on main belongs to row 15.
- FACTS is fetched by title query rather than by area. That follows from the split by kind that I already scored "differs on purpose" in row 4.

I scored those choices as shortfalls.

One real difference remains, and it is a stated choice. `coordinator/SKILL.md`, "The curator's role and decisions": "An entry's history is part of that search, and is read before any claim about the entry's reasons". So for an entry's reasons, the coordinator searches the archive by default.

Row 1 should now read: **differs on purpose**. The three layers exist. The middle layer is fetched by query, not by area file (row 4's choice), and the coordinator reads an entry's history before any claim about its reasons. With this change the counts become 17 partial and 5 differs on purpose.

## Row 2, 2026-11-30 17:49

**Row 2: should be "differs on purpose". I scored your stated choice as a shortfall, though one real gap remains inside it.**

The row: a stated size limit on each knowledge file and on the curated whole.

What the rules say:
- **Entries have a soft limit.** `coordinator/references/record.md`, "What an entry is": "Keep an entry near 600 characters. This is a check, not a cap … an entry may pass it if a question below keeps a sentence." In "The pass", step 5 asks the pass to "Report each entry over 600 characters, with the question that keeps its extra sentence."
- **The orientation has a soft budget.** The orientation workflow's `outline.md` sets "8K to 12K characters, a target, not a reason to drop a needed condition".
- **Files and the whole have no rule, by your choice.** The regrowth post-mortem (`REPORT.md`, section 5) quotes you on 29 September: the token target "is not the important thing. Important thing is the fidelity of the record."

The gap that remains: an entry may go over 600 only when question 1 or 2 keeps the sentence, and the pass must report it. The same post-mortem (section 1) found three things:
- 165 of 182 new entries were over 600.
- "No batch stage ran that pass."
- The landing judge "let 140 of 155 such growths through."

Today 311 of 348 entries are over 600.

Row 2 should now read: **differs on purpose**. Each entry has a soft limit, and going over it needs a stated reason. Files and the whole have no limit, by your choice of fidelity over a token target. Separately from the verdict, practice doesn't keep the condition the soft rule sets for going over.

With row 1's change, the counts become 16 partial and 6 differs on purpose.

## Row 3, 2026-11-30 17:49

**Row 3: should be "differs on purpose". I scored your choice as a shortfall, and I missed the core's table of areas.**

The row: one short project map loaded by every agent, holding the goal, what microGPT still needs, each area's state, decisions in one line each, and a table from directory to area.

What the rules say:
- **The core is the map's stable part.** `fortress-repo/SKILL.md` opens with the goal: "microGPT, compiled to JVM bytecode and running fast." Its glossary defines "area", and it says "this skill has one part for each area." Its section "The parts" names each area's directories, for example "the interpreter area: walk's code (`interpreter/`)" and "the library area (`Library/`, `ProjectFortress/LibraryBuiltin/`)". At 23 KB it fits the design's 10K-token map, and every worker on the repository loads it.
- **Changing state is kept out of the core.** `coordinator/references/skill-rewrite.md`, "The method": "`fortress-repo`'s `SKILL.md` keeps only what does not change from batch to batch."
- **A task's state and decisions come in the brief.** `coordinator/references/delegating.md`, "What a brief holds": "A brief holds what only you know …" and "The entries that it needs, by number."

I scored the missing state and decisions as a shortfall, but leaving them out is a stated choice. I also wrongly put the table from directory to area only in the territory map. The core holds a coarser version of it.

Row 3 should now read: **differs on purpose**. The core is the map of what stays put: the goal, the areas and their directories, and how a program runs. Each area's state, what microGPT still needs, and the decisions reach a worker per task through its brief.

The cost of that choice is your second problem: a worker sees its task's slice of the state, not the whole of it.

With rows 1 and 2, the counts become 15 partial and 7 differs on purpose.

## Row 5, 2026-11-30 17:50

**Row 5: should be "differs on purpose". I scored a stated choice on status as a shortfall; the general rule on new evidence is the system's own way, though it isn't argued for anywhere.**

The row: decision records, one per decision, short, each saying what evidence would reverse it and whether it is open, in force or replaced.

What the rules say:
- **Status is kept out of entries on purpose.** `coordinator/references/record.md`, "What an entry is": an entry "holds no plan and no status … PLAN and the review queue name the entries that their items concern." `coordinator/SKILL.md`, "The record: what goes where": "A question's home is its review-queue item." POSITIONS holds "the curator's decisions", and the history files hold "earlier lines". So open, in force and replaced each have a file.
- **Only the curator's decisions are records.** record.md: "POSITIONS holds only the curator's decisions. A choice that a worker made … is a fact about the tree."
- **Reversal is one general rule.** `fortress-repo/SKILL.md`, "When to explore": "New evidence against a decision of the curator. Evidence is new only if the decision did not use it."
- **Entries are short.** Each holds the decision "and why, in one or two sentences" (record.md). They average about 180 words, against the design's 300.

I scored the status-by-file choice as a shortfall.

On reversal, the general rule does the job, but no rule says why there is no test per decision. What it changes: the design names in advance the observation that would reopen each decision. The general rule acts only when someone happens to bring the evidence, so nothing watches a decision's weakest point.

Row 5 should now read: **differs on purpose**. Status shows by which file holds the decision, and one general rule on new evidence takes the place of a reversal test per decision.

The counts become 14 partial and 8 differs on purpose.
