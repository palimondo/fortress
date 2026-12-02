# The present system against the clean-run design

## Verdict on the claim

"What we use is basically this design" is true of the shape and false of the economy. The present system has a counterpart for all 25 elements, but only four are the same or stronger; fourteen are partial, five differ by a stated choice, and two are the reverse on purpose. The two reversals and the weakest partial rows are the design's means of staying small (caps, deletion, no reports in the tree) and its project map, which are the parts that bear on the two open problems.

Count: same 1, same but not enforced 1, stronger 2, differs on purpose 5, partial 14, opposite 2, absent 0. An asterisk marks a row that rests on a skill part I was told not to read.

## The 25 rows

| # | Verdict | Where the counterpart lives | The difference |
|---|---|---|---|
| 1 | partial | `fortress-repo` `SKILL.md` core and "The parts"; `records.md`, "Reading the record"; the history files | Workers get the three layers, but the coordinator loads POSITIONS whole and, at a landing, FACTS whole, and the archive stays on `main`. |
| 2 | differs on purpose | `coordinator/references/record.md`, "What an entry is"; `postmortem-2026-11-24-record-regrowth/REPORT.md`, section 5 | Sizes are stated per entry and per row, never per file or for the whole, by the curator's word of 09-29 that fidelity matters and the token target does not. |
| 3 | partial | `CLAUDE.md`; `fortress-repo` core; `PLAN.md`, "Where we stand"; `explorations/coordinator/map/README.md` | The pieces of a map exist in four places, and no worker loads one that gives each area's state, the decisions in a line each, or what microGPT still needs. |
| 4 | partial* | `fortress-repo` area parts; FACTS's seven sections; the ledger's 15 sections | Know-how is split by area in the skill and facts by topic in FACTS; the skill's citations sit apart in `sources.md`, and no section has a size. |
| 5 | partial | `POSITIONS.md`; `record.md`, "What an entry is"; `review-queue.md` | One short entry per decision with its reason, but no entry says what evidence would reverse it; status is shown by which file holds the decision, by rule. |
| 6 | stronger* | `explorations/fortress-gap-ledger.md`; `records.md`, "The gap ledger"; `ledger.py landing-check` | The ledger covers gaps without a failing test too, a tool checks every row, and the landing check ties each `XXX` test to its row; closed rows stay. |
| 7 | partial | `coordinator/SKILL.md`, "The boot"; `fortress-repo`, "The parts" | No target is stated; a worker starts near 50,000 tokens and the coordinator's light boot near 85,000, by file sizes. |
| 8 | partial | `delegating.md`, "What a brief holds"; rung sections of `CLIMB-BATCH-<N>.md` | Rung briefs have fixed parts in practice, but no length limit: one rung section is 9.4K characters, after a 4K head and a briefing. |
| 9 | partial | `coordinator/SKILL.md`, glossary ("rung") and "The boot"; `.claude/settings.json`, the compact hook | One rung has one worker, worktree and branch; but sessions are compacted on purpose and boot again, with no token stop. |
| 10 | opposite | `coordinator/SKILL.md`, "The record: what goes where"; `records.md`, "Writing to the record" | Reports are kept in the tree as the home of an entry's detail, and the boot note and held list are kept session notes. |
| 11 | partial | `ledger.py` (`note`, `rewrite`); `record.py check` | The ledger tool refuses a long row at the write; `record.py` only lists long entries; no commit hook exists and no file has a cap. |
| 12 | partial* | `fortress-repo` core, "Rules for every task"; `records.md`, "POSITIONS and FACTS" | Tests come first and each fact names its test, but the fact is still written as prose as well, and no rule prefers a comment at the code. |
| 13 | opposite | `record.md`, "The pass" and `record.py check --base`; `records.md`, "The gap ledger" | The pass runs at every landing but rewrites and never deletes; numbers are permanent, fixed rows stay, and the earlier text is kept in history files in the tree. |
| 14 | differs on purpose | `records.md`, "POSITIONS and FACTS"; `coordinator/SKILL.md`, "The curator's role and decisions" | The wrong entry is rewritten in place with no "corrected" note, but its old text and provenance go to the history file, which the coordinator must read before any claim about reasons. |
| 15 | partial | `record.md`, "A consolidation"; `INDEX.md` | The record was distilled several times and checked against its sources, but the material stays on `main` and INDEX is 404 KB. |
| 16 | same, not enforced* | `fortress-repo` core, "Fortress as a language"; `references/revival-changes.md`; `tools/orientation/README.md` | The orientation admits an item by wrong default, correction and mistake prevented, with a regression quiz; its budget is 8K to 12K characters and the file is 34.5 KB. |
| 17 | partial* | `fortress-repo` core, "Rules for every task" (the library's way); `batch.md`, "The roles" | Following the team's code is a rule and a review check, but there is no index by construct. |
| 18 | partial | `facts-extract.sh 'doc:PATH#HEADING'`; `map/spec-to-implementation.md`; `map/design-intent-sources.md` | The specification is printed by section on demand and surveyed by chapter; the papers are listed; no generated index of library declarations was found. |
| 19 | differs on purpose | `fortress-repo` core, "Rules for every task"; `batch.md`, "The roles" | Programs are tested through the harness on both paths with values asserted inside the test; comparing printed output is forbidden, and walk does not type check. |
| 20 | stronger | `batch.md`, "The roles" and "The landing", step 3 | A skeptic for each rung, the merged-diff review and the post-batch reviewer all check against the library's way, and model lines go to the curator. |
| 21 | differs on purpose | `coordinator/SKILL.md`, "The curator's role and decisions" and "Talking to the curator" | The curator decides only consequential decisions, many after they land with a default; there is no reading target and no weekly page. |
| 22 | partial | P-37 and P-39 in `POSITIONS.md`; `batch.md`, "The checker count and the distance" | The distance is measured at every gate, which is more often than weekly, but no threshold is written that would reverse the one-library decision. |
| 23 | partial | `records.md`, "What every report holds"; `coordinator/SKILL.md`, the sorting of findings; `record.md`, the six questions | Findings are routed by kind and sentences by six questions, but there is no single ordered procedure, no "write nothing" for a fixed bug, and a full-destination rule only for ledger rows. |
| 24 | differs on purpose | `references/analysis.md`, "Measuring"; `record.md`, "A consolidation"; `skill-rewrite.md` | Quizzes and cold reads test each change to the record or a skill, and each batch is measured; `analysis.md` says to design no elaborate evaluation. |
| 25 | same | `climb-batch-workflow.md`, "The manifest and the scatter"; `delegating.md`, "The Workflow tool" | Two agents run at once on the machine and the two suites never run together; only writing passes run more. |

## Notes on rows

**Row 1.** For a worker the layers are the design's: the `fortress-repo` core (23 KB), then parts by area and record entries by query, then history "only when the tree disagrees". The coordinator breaks the first layer. Its boot reads POSITIONS whole (121 KB), the FACTS entries that POSITIONS cites (three parts; the first is 27.6 KB), and FACTS whole at the first landing.

**Row 2.** The stated measures are per unit:
- A FACTS entry is "near 600 characters. This is a check, not a cap". `record.py` line 126 says "reported, never refused". The median entry is 1,198 bytes, twice the measure, and the longest is seven times it.
- A ledger row is capped at 1,200 characters, and the tool enforces it.
- The orientation has a budget of 8K to 12K characters, "a target", and stands at about three times the upper end.

The post-mortem's own finding is: "No rule on length was enforced: the checks print lists." Its section 5 records the choice: "the target token count is not the important thing. Important thing is the fidelity of the record", which became "no size target in any rule". On 11-24 the proposal to trim FACTS was rejected.

**Row 3.** Four files each hold part of the design's map:
- `CLAUDE.md` gives the goal and a table from directory to language.
- The `fortress-repo` core gives how a program runs and where the record is. It does not change from batch to batch, by rule.
- `PLAN.md`, "Where we stand", is 6.5 KB. Only the coordinator reads it, at boot step 2.
- `map/README.md` is 22.5 KB and was assembled on 2026-09-16. It has "The shape of the system, in thirteen facts", "The gaps on the path, in dependency order" and "Touch this, and that moves". It is reached by query, the planner draws rung briefings from it, and its last two changes were 10-13 and 11-24.

The bold titles of POSITIONS alone come to 14.8 KB, about 4,000 tokens. That is the design's "one line per decision in force", already written and loaded by no worker.

**Row 5.** The 107 entries average 1.1 KB, inside the design's 300 words. `record.md` forbids status in an entry on purpose ("no plan and no status"). An open question lives in the review queue, a decision in force in POSITIONS, and a replaced one in the history. The reversal test has no counterpart: one line in POSITIONS matched reversal wording. The general rule in the `fortress-repo` core ("Evidence is new only if the decision did not use it") stands in for it.

**Row 6.** The ledger has 1,171 rows in 888 KB. Of these, 523 are closed (488 FIXED, 28 DUPLICATE, 7 RETIRED) and remain in the file. The design removes a fixed test's line.

**Row 7.** The estimates use the ratio in your measurements, four bytes to a token.
- A fix of walk needs the core and nine parts, 153 KB, plus the brief.
- The light boot reads about 340 KB: the two skill entry files, three parts, POSITIONS, the cited FACTS, the plan's first section, the boot note and the held list.

**Rows 10 and 13.** These are one choice seen twice. An entry "points to the report section that holds the detail", so reports must stay. `record.py check --base` "shows that nothing was lost", so the pass cannot delete. The consolidation's four dispositions are keep, reword, reorganize and investigate; none is delete. The result is in the tree:
- `explorations/` holds 3,377 Markdown files.
- The four history files hold 8 MB.
- Three FACTS entries were removed in five weeks.

**Row 12.** A rough search finds a test path in 109 of 348 FACTS entries; the rest cite a command, a report or a row. The design's order would end at the test for many "Landed semantics" entries (98 entries, 138 KB). The present rule writes the entry as well: "When a decision lands, write it in FACTS."

**Row 16.** The orientation workflow's admission test ("the default assumption a worker would hold, the correction, the consequential mistake it prevents, and the evidence of that mistake") is the design's card rule in other words. Its regression quiz does the job of the card's tests. I did not read the part itself.

**Row 19.** The design trusts the interpreter as the reference. The present system trusts neither path: a ledger row says which paths show a defect, and the team's sources are the standard.

**Row 21.** The review queue is 384 KB. The design's bound on reading has no counterpart. The register rules (short sentences, one ask per message, pages with Select) manage how the curator reads, not how much.

## What the present system has that the design has no place for

1. **The coordinating session and its boot** (boot note, held list, calibration check). It carries state across compactions and stands between the curator and the workers.
2. **Rules for talking to the curator** (phone register, the form of an ask, quiet times, pages, the profile). They fit a reader who listens on a phone and dictates.
3. **The review queue and the three ways a decision reaches the curator.** They let work land on a default without waiting.
4. **The three principles and the nine steps.** They settle a fork from the team's own evidence, not from taste.
5. **History files with provenance, the mining workflow and the curator-words reminder hook.** They keep an entry traceable to the curator's words and catch an agent's summary passed off as a decision.
6. **The batch workflow's stages** (skeptic, judge, repair round, gather, merged-diff review, gate, commit stage, post-batch review, landing check). They land several rungs as one checked merge.
7. **Model tiers, the model check and spend in tokens written.** They control which model writes what, and catch a silent change of model.
8. **The skill-maintenance method** (skill writer, cold read, lint, `sources.md`, the pages of landed changes, the baseline interview). It keeps rules readable by a new agent and seen by the curator.
9. **Post-mortems, the transcript backup and archaeology.** They find out what happened from the source.
10. **Platform survival** (process stops, check-ins, resuming runs, the git-check switch). It keeps long runs alive.
11. **Building and exploring as named modes.** They tell a worker when to stop and gather evidence, and which choices are its own.
12. **PLAN's phases and parked items, and the public revival page.** They give the road and its public account.

## What bears on the two problems

**The record a session must load has passed 500,000 tokens.**

- **Nothing leaves.** The design removes solved problems and lets git keep them. The present system keeps every number, every closed row and every earlier wording in the tree. Growth of 5.5 KB a day against three removals is this rule working as written.
- **No destination is ever full.** The design's cap makes each addition pay with a removal or a merge. The 600 measure prints a list and exits 0. The one cap a tool enforces, the ledger row, is the one that held.
- **A fact is written twice.** The design lets a passing test be the record and writes nothing for a bug the task fixed. The present system writes the test, then the FACTS entry, then the report section, then the INDEX line.
- **An entry must read on its own.** That asks for conditions, evidence kind, pointers and what it means for the work, which comes to about 1.2 KB. A sheet line in the design is 40 to 60 words and leans on the cited test.
- **Detail lives in reports.** That needs the reports and the 404 KB INDEX on `main`. The design has no reports in the tree, so no index of them grows.
- **One agent is built to hold the whole.** The design has no reader of everything; its human reads a 10,000-token map. The coordinator's rule to read FACTS whole at a landing turns the file's size into a load.
- **The choice is stated.** The size follows from "fidelity of the record" over a token target. Adopting the design's caps would reverse that word, not tidy a gap.

**An agent started without the record never sees the project as a whole.**

- **The whole lives only in POSITIONS and in the coordinator's context.** A worker gets the core, which holds no state, and its rung brief, which holds the rung.
- **The design's map is the missing piece, and its parts already exist.** The POSITIONS titles (about 4,000 tokens), "Where we stand" (about 1,600), and the territory map's thirteen facts and gaps in dependency order would make it. None is loaded by a worker, and the territory map has barely changed since October.
- **The orientation is the nearest thing every worker reads whole.** It covers how the language departs from expectation. It does not say where the project stands or what has been ruled out.
- **The design makes the human approve every change to the map.** That is what keeps a short map true. Here the equivalent texts change by workflow and are shown after.
- **The design names its own risk.** "A short map that is confidently wrong is worse than none." The September territory map is the case in point.
