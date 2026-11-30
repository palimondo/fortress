# The present system against the proposed design

## Verdict on the claim

This is true only in outline. Every one of the 25 design elements has some counterpart today, but none matches in substance. 18 are partial or weaker, 4 differ by the system's own stated choices, and 1 goes further. On the two mechanisms that keep the design small, the present does the reverse. It keeps reports, histories and closed ledger rows in the tree instead of deleting them and leaving git as the only archive. It also enforces no size cap on any record file. The design's centre, one short map that every agent loads, has no counterpart.

Token figures below use the ratio of the given measurements, about 4 bytes a token.

## The 25 rows

| # | Verdict | Present counterpart | Difference |
|---|---|---|---|
| 1 | partial | Core, records.md and revival-changes.md (always read); area parts and `facts-extract.sh` slices (on need); history files and reports | The layers exist, but FACTS is one 441 KB file that isn't split by area, the coordinator's first layer holds POSITIONS whole, and the archive sits on main and gets searched. |
| 2 | partial | record.md "What an entry is"; ledger row template; orientation budget | Limits apply per item, not per file or to the whole, and all are soft except the ledger's. |
| 3 | partial | CLAUDE.md; the core; PLAN "Where we stand"; `map/README.md` | The map's parts live in five files, and none of them is both short and read by every agent. |
| 4 | differs on purpose* | Core "The parts"; FACTS sections; ledger sections; `sources.md` | Knowledge splits first by kind (how to work, fact, gap, decision), then by area, and citations sit outside the reading path. |
| 5 | partial | POSITIONS; review queue; POSITIONS-history | Decisions are short and each has a reason, but none says what would reverse it, and status shows only in which file holds it. |
| 6 | partial* | `XXX` test names; ledger reproducer cell; `ledger-find`; `landing-check` | Expected failures are tied to causes, but through a ledger of gaps, not a list of failing tests. |
| 7 | partial | Core "The parts"; coordinator "The boot" | A worker starts near 40K tokens plus its brief, the coordinator near 85K plus 110K at its first landing, and no budget is stated. |
| 8 | partial | Rung sections of CLIMB-BATCH-N; delegating.md "What a brief holds" | Briefs have fixed labelled parts but run 6 to 9 KB and carry several defects each. |
| 9 | partial* | batch.md (rung, worktree, `wip/` branch); the boot note | Each worker gets one rung, but the coordinator compacts and boots again by design, and nothing stops a session by token count. |
| 10 | opposite | records.md "Writing to the record"; rung `REPORT.md`, batch `RECORD.md`, `reviews/` | Reports are committed and kept as the detail that FACTS entries point to. |
| 11 | partial | `ledger.py`; `record.py check`; `landing-check` | The ledger's limits are enforced when a row is written; FACTS lengths are only listed, and no commit hook checks size. |
| 12 | partial* | Core "Rules for every task"; FACTS entry form; P-180 | Tests come first and each fact names a test, but there's no ranked list of where a fact should live and no code-comment step. |
| 13 | opposite | Ledger `FIXED`/`RETIRED`/`DUPLICATE`; four history files | Closed rows stay in the ledger, marked closed; old text stays in the tree; rechecks cover only the entries a landing touched. |
| 14 | differs on purpose | records.md "POSITIONS and FACTS"; `record.py` | The entry is rewritten with no trail inside it, but its old line moves to the history file in the same commit. |
| 15 | partial | INDEX.md; consolidations | There is a one-line-per-note index, but the material stays on main and was consolidated in several passes, not distilled once. |
| 16 | partial* | Core "Fortress as a language"; revival-changes.md; orientation workflow | The job and the admission test match, but items carry no test and the file is three times its budget. |
| 17 | partial* | Core rule to study the library's way; the three principles | A rule says to model new work on the team's code, but there is no index of that code by construct. |
| 18 | partial* | `map/spec-to-implementation.md`, `map/design-intent-sources.md`; `facts-extract.sh 'doc:'` | These maps were written by hand on 2026-09-16; nothing is generated, and there is no index of library declarations. |
| 19 | differs on purpose* | Core "Rules for every task"; batch.md "The roles" | Tests assert their values inside the program; printed output is never compared, so walk is not the reference. |
| 20 | stronger | batch.md "The roles", "The landing" step 3 | Every rung gets a skeptic that checks against the library's way and fixes what it finds, then judges, a merged-diff review and a post-batch review. |
| 21 | differs on purpose | Coordinator "The curator's role and decisions", "Talking to the curator", "Pages" | The curator decides only consequential questions and batch goes; other decisions land with defaults, and reading is shaped for phone and speech. |
| 22 | partial | P-37, P-33, F-53 | The full-library route is in force with no reversal test, and its progress measure has reached 0. |
| 23 | partial | records.md "What every report holds"; record.md's six questions; the coordinator's sorting of findings | Several routing rules exist, not one ordered procedure, and there is no rule for a full destination. |
| 24 | partial | Orientation regression quiz; consolidation quiz; cold reads; baseline interview | There are quizzes and cold reads, but no seeded trap tasks or paired real tasks, by the rule "Design no elaborate evaluation" (analysis.md). |
| 25 | partial* | delegating.md "The Workflow tool" | The cap of two agents per Workflow run is the tool's limit, not a project rule, and runs may go side by side. |

\* I judged these rows without a skill part this study could not read.

## Notes on the rows

**Rows 2 and 11: the size limits.** Each limit applies to one item, not to a file or the whole.
- A FACTS entry should be "near 600 characters", which record.md calls "a check, not a cap". 311 of 348 entries are over it.
- The orientation's budget is 8K to 12K characters, "a target". revival-changes.md is 34.5 KB, about three times the top of that range.
- Only the ledger's limits hold. `ledger.py` refuses a row over 1,200 characters, and the longest row is exactly 1,200.
- `record.py check` lists long entries and exits 0. No git hook and no hook in settings.json looks at size.

The regrowth post-mortem (`postmortem-2026-11-24-record-regrowth/REPORT.md`) says it directly: "No rule on length was enforced". It traces 58% of the growth to rung draft entries that were never shortened.

A cap on the whole was refused by choice. On 29 September the curator put fidelity above a token target, and on 24 November he rejected trimming FACTS. On 13 October he also called a smaller record "a goal". So adopting the design's cap is his decision to make.

**Row 3: the map.** Each part of the design's map has a home today, but the homes have different readers:
- The goal is in CLAUDE.md, the core and P-7, which every agent reads.
- What microGPT still needs is in PLAN's phases 4 to 6, and PLAN (287 KB) is read only by the coordinator.
- The state of each area is in PLAN's "Where we stand", read only by the coordinator.
- Decisions in one line each are POSITIONS' 107 bold titles. That is 14.6 KB, under 4K tokens, but they come only with the 121 KB file.
- The table from directory to area is in `map/modules-and-phases.md`, section A.6, written before the tree was changed.

Each rung does get a "briefing": a list of 15 to 18 record keys to print. 8 of 8 briefed agents read theirs in batch 37. But the planner picks the keys as the rung's slice of the record, not as the whole picture.

**Row 5: decisions.** POSITIONS entries average about 180 words, under the design's 300. No entry says what would reverse it. The only rule on reversal is general: new evidence against a decision sends the worker into exploring (core, "When to explore"). Status shows only in which file holds the decision: in force in POSITIONS, open in the review queue (384 KB), replaced in POSITIONS-history.

**Row 7: starting context.** For a walk fix, the core's own list of needed parts plus CLAUDE.md and the core come to about 155 KB, near 40K tokens. That is before the rung brief and the batch's shared "How it is run" section of 20 KB. The coordinator's light boot is about 330 KB, near 85K tokens. Reading FACTS whole at the first landing adds 110K, at the curator's word of 7 November. At analysis.md's 2.5 to 3 bytes a token, all of these figures rise by a third to a half.

**Row 8: briefs.** Each rung section in CLIMB-BATCH-37 is 6.0 to 9.4 KB, about 1,000 to 1,500 words, against the design's 500. The labels are fixed: the mission, the decisions it builds, the stages, rows, specification, for the landing, files, reserved points, and overlaps by file. The ledger rows a rung must close stand in for "the test that shows it done". Rung K held seven defects.

**Rows 10, 13 and 14: what is kept.**
- Reports: 330 of 348 FACTS entries cite a report or review section. `compile-ladder/` holds 48 MB and `reviews/` 13 MB.
- History files: FACTS 2.8 MB, POSITIONS 1.0 MB, PLAN 1.7 MB, ledger 2.7 MB. The coordinator must read an entry's history before making any claim about its reasons.
- Closed ledger rows: of 1,173 rows, 523 are FIXED, DUPLICATE or RETIRED (45%). RETIRED rows are "kept so that it is not derived again".

The recheck runs only at a landing, on the entries the landing touched. Consolidation runs on demand and has been paused since 29 November. Whether an entry whose subject the work has passed should leave FACTS is still listed as open (HIS-WORDS.md, 1-A).

**Row 6: known failures.** 1,403 files under `ProjectFortress/` carry the `XXX` prefix that marks an expected failure. A ledger row names its `XXX` test, `ledger-find` is the lookup a worker runs before investigating a defect, and `landing-check` fails if an open row's test is deleted. Also, the row template cites "POSITIONS, 'The gap ledger's form'", and POSITIONS no longer has that section.

**Row 19: the reference output.** The core forbids the design's method: "Compare no test's printed output with an earlier run, and add no expected-output files." Walk also runs no type checker, so "type checked and run in the interpreter" can't be one step here.

**Row 21: the curator's reading.** In CLIMB-BATCH-37, the "For the curator" section alone is 20 KB, near 3,000 words. That equals the design's whole daily target. The post-batch review, the review queue and the pages of landed skill changes come on top of it.

**Row 22: the library decision.** P-37 makes the interpreter's full library the one library, with no reversal test. Its measure, the distance to the switch-over (F-53), was counted at every gate and reached 0 at climb batch 37b. P-33's "microGPT's slice first" is close to the design's subset idea, but as an order of work, not a fallback.

## What the present has that the design has no place for

1. **Defaults and the review queue.** A decision that can be undone lands with its default and waits in a numbered queue, so the work doesn't wait for the curator.
2. **Rules for settling forks.** The three principles, the nine steps and weighing a text by its provenance let most forks be settled without the curator.
3. **Building and exploring.** These two modes tell a worker when to stop building and investigate a gap, a conflict or new evidence.
4. **The batch.** Rungs, skeptics, judges, the gather, the merged-diff review, the gate and the landing check land several tasks under one gate, each checked by other agents.
5. **The boot and the boot note.** They carry a long-lived coordinator's state across compactions and process stops.
6. **The held list.** It holds the curator's points while he reads turn by turn, and never counts one as his yes.
7. **Provenance.** Dated history lines and the mining workflow keep each decision true to the curator's own words.
8. **Skills kept in step with the record.** The record-landing and orientation workflows, the skill writer, cold reads and the pages of landed changes mean no rule changes without the curator seeing it.
9. **Machine guards.** The model check, the curator-words reminder, the git-check switch and the transcript backup were each added after a post-mortem.
10. **Fitting the curator.** His profile, "History he knows", lists instead of tables, and Select buttons for iOS Speak.
11. **Model tiers and cost accounting.** Rules for which model does what, plus `spend.py` and per-batch cost spans.
12. **The specification as a revised text.** Every report lists the sentences of the specification that its change makes false.

## Differences that bear on the two problems

**The record a session must load is past 500K tokens.**
- The weight falls on the coordinator, not on the workers. Workers already start near the design's range and read FACTS by query. The coordinator holds the whole memory by the curator's own words ("make it available in memory in some compressed form", HIS-WORDS 1.3), so it reads POSITIONS whole at boot and FACTS whole at a landing. The design has no such holder: no agent loads more than the map.
- No cap is enforced, and new entries come in long. Workers are told to spend no effort on an entry's wording, and the later pass lets most entries through at full length. The design's cap, checked at commit, makes each addition pay for itself.
- FACTS is one file, so it is read all or nothing. Its largest section, "The checker and the one library", is 190 KB on its own. If it were split by area like the design's area sheets, a landing could read only the areas it touched.
- Deleting the kept stores, as the design does, would not shrink the boot, because the boot doesn't read them. Their weight falls on searching instead: INDEX is 403 KB for about 715 notes.

**An agent started without the record never sees the project as a whole.**
- This is the missing map. Every fact the map needs already exists, but in files only the coordinator reads, or that nobody reads whole. The curator asked for exactly this on 27 September: "forcing global perspective on workers … What they are missing is big picture" (HIS-WORDS 1.5).
- The present system puts the picture in the brief, and workers do read it, but the brief is a slice picked for the task. The design puts the picture in the layer every agent loads before any brief.
- The one layer every worker reads whole, the orientation, covers how the language departs from expectation, not where the project stands. It is also three times its budget.
- A map of the design's size could be built from what exists: the 107 POSITIONS titles (under 4K tokens), PLAN's "Where we stand" and phases 4 to 6, and the directory table of the territory map.
