# The proposed design and the present system, compared

## Verdict on the claim

Only in part. The two share several aims: one worktree for each task, a test before a fix, a record that states the present, an index of notes, and a list of expected failures that a machine can read. The design's core is missing, though. The design has a small layer that every agent loads. Size caps that a script enforces keep it small, and so does deleting whatever is solved. The present system keeps reports, solved ledger rows and earlier text on `main` on purpose. It has no cap on FACTS or on the record as a whole, and workers get no project map.

## The 25 rows

| # | Design element | Verdict | Present counterpart | Difference |
|---|---|---|---|---|
| 1 | Three layers | partial | fortress-repo SKILL.md "The record"; records.md "Reading the record"; the history files | The layers exist but none has a size bound. The middle layer is cut by query, not by area, and the coordinator loads it whole. |
| 2 | Size limits on files and on the whole | partial | record.md "What an entry is"; ledger.py; orientation README | The limits cover entries, ledger rows and one skill part only. None covers FACTS, POSITIONS, PLAN, the review queue, INDEX or the whole. |
| 3 | Project map loaded by all | partial | CLAUDE.md; PLAN "Where we stand"; the boot note; map/README.md | Every agent gets the goal. Only the coordinator gets the state, the ladder and the decisions. |
| 4 | Area notes | partial | fortress-repo interpreter.md, compiler.md, library.md, specification.md | These four parts have traps, gaps and commands. They have no fixed sections, no rule that each line cites a source, and they run up to 46 KB. |
| 5 | Decision records | partial | POSITIONS; review-queue.md; Appendix I and decision-record.md | One numbered line per decision, with its reason. No entry says what evidence would reverse it, and status lives in other files. |
| 6 | Known-failures list | stronger | XXX tests (tests-writing.md); gap ledger; `ledger.py landing-check` | The harness enforces each expected failure inside the test, and a ledger row gives the cause. The rows are long. |
| 7 | 25K–40K starting context | partial | coordinator SKILL.md "The boot"; fortress-repo "The parts" | A worker starts near 40K–55K tokens. The coordinator starts at 85K–120K, and about 110K more when it reads FACTS whole, by choice. |
| 8 | Task brief with a cap | partial | delegating.md "What a brief holds"; the rung sections of a batch record | Mission, decisions and ordered tests are there. There is no length cap, no stop condition, and a rung carries several rows. |
| 9 | One task per session; stop at 250K | partial | rungs; worktrees.md; committing.md | A worker gets one rung, one worktree and one `wip/` branch. The coordinator is compacted, then boots again. |
| 10 | Report not kept in the tree; no session notes | opposite | records.md "What every report holds"; committing.md | Reports, reviews, batch records and post-mortems are committed, because FACTS points into them. |
| 11 | Caps checked at commit | same, not enforced | `record.py check`; `lengths.py`; landing judge | The check runs before each commit and lists entries over 600 characters, then exits 0. Only `ledger.py` refuses. |
| 12 | Test, then comment, then note, then map | partial | tests-writing.md "How a defect is recorded"; committing.md | The test comes first. Rationale goes to commit messages and reports, never to comments at the code. |
| 13 | Recheck; delete what is solved | opposite | ledger statuses; record.md "A consolidation"; the history files | Solved rows stay, marked FIXED. A consolidation rewrites entries; it does not delete them. |
| 14 | A correction replaces the entry, leaving no trail | same | records.md "POSITIONS and FACTS"; `record.py set` | The entry is rewritten in place in one commit. The old line goes to the history file. |
| 15 | Distil once, move off `main`, keep an index | partial | INDEX.md; explorations-inventory.md; the consolidations | INDEX exists and FACTS was consolidated. Nothing was moved off `main`. |
| 16 | Card of Fortress mistakes | partial | fortress-repo "Fortress as a language"; revival-changes.md | The corrections exist, many with tests, but not as wrong/right/test triples, and they are mixed with this tree's defects. |
| 17 | Index of the team's code by construct | partial | library.md "Designing a change"; map/spec-to-implementation.md | There is a rule to copy the library's way, but no index of the team's Fortress by construct. |
| 18 | Generated indexes | partial | `facts-extract.sh 'doc:…'`; research/extracts/; map/design-intent-sources.md | Queries by heading and hand-written extracts. No declaration index is generated from the `.fsi` files. |
| 19 | Type-check and run under walk; walk's output is the reference | partial | SKILL.md "Rules for every task"; gate.md step 7 | Behaviour is reproduced before it is reported. Comparing printed output is forbidden. |
| 20 | Second agent reviews idiom | stronger | batch.md "The roles" | Skeptics, judges, the merged-diff review and the post-batch review check every rung against the library's way. |
| 21 | What the human reads and decides | partial | coordinator SKILL.md "Talking to the curator", "Pages"; review queue; revival page | Asks and one-line landings. No per-task table of tests, no weekly page, no reading target. Defaults land without the curator's word. |
| 22 | Library decision with a reversal test | partial | P-37, P-33; the distance and checker count at each gate; the plan-38 ladder | Progress is measured every batch, but no written test would reverse the decision. |
| 23 | Rule for placing one finding | partial | records.md "What every report holds"; record.md's sentence questions; SKILL.md's sorting of findings | Sorting rules exist. There is no single chain, no "write nothing" outcome and no rule for a full destination. |
| 24 | Measuring whether it works | partial | record-test kit; orientation regression quiz; baseline interview; cold reads | Quizzes exist. There are no seeded trap tasks and no paired real tasks. |
| 25 | Limit on agents that build at once | partial | session.md "Long commands"; cloud-container machine.md | Builds wait for 6 GB of free memory, and each agent runs one JVM command at a time. There is no cap on the number of agents. |

## Notes on the rows that need more

**Row 1, the layers.** The present record does have tiers. The skill core is loaded. FACTS and POSITIONS are read by query: by number, by title, by section. The history files and the reports are the "debug build", which P-130 named before it moved into the skills on 2026-10-13. The tiers differ from the design in three ways. None has a size bound. The coordinator's boot reads POSITIONS whole, plus the FACTS that POSITIONS cites (76 KB, by the script's own count), and reads FACTS whole at the first batch landing after a boot. And the archive tier is searched by rule: "An entry's history is part of that search."

**Rows 2 and 11, the limits.** The stated limits are these:
- An entry should be near 600 characters, "a check, not a cap".
- A ledger row may hold 1,200 characters and its notes cell 700. `ledger.py` refuses anything longer.
- The orientation workflow's update mode keeps the sections it rewrites within 8K–12K characters, for a part that "every worker reads whole".

The measured files run far past the limits that are only reported. FACTS has a median entry of 1,198 characters, twice the 600 mark, and 299 of its 339 entries were over 600 on 11-24. `revival-changes.md` is 34.5 KB, about three times the top of that budget. No file and no total has a limit. On 2026-09-27 the curator refused a FACTS target under 25K, and P-130 then read "no size target". The regrowth post-mortem says it plainly: "No rule on length was enforced: the checks print lists." For example, the landing judge let 140 of 155 growths pass. The design's rule, that adding to a full file means removing something, has no counterpart.

**Row 3, the map.** The nearest things to a map are:
- the five lines of CLAUDE.md;
- PLAN's "Where we stand", about 6.5 KB, which is mostly pointers into batch reviews;
- the boot note's "ladder" (8 of 53 programs run compiled, with the first errors ranked by how many microGPT lines stand behind each). This is the design's "what microGPT still needs" in substance;
- the territory map, built on 2026-09-16, which is 370 KB and fetched by query.

Only CLAUDE.md reaches a worker. Workers do not load POSITIONS. They get entries by number from the brief. The skill's glossary and parts list name each area's directories, which gives part of the design's directory-to-area table.

**Row 4, the area notes.** fortress-repo's four area parts come closest to the design's area sheets: directories, commands, "Traps of the compiled path", "The checker's gaps". Each claim cites a ledger row or a P-/F- number. They live in the skill, not in a knowledge folder. There are four areas, not twelve, and `compiler.md` is 46 KB.

**Row 5, decision records.** A POSITIONS entry is one line with a bold title that states the decision. The 107 entries have a median of 982 characters, inside the design's 300 words. No entry says what would reverse it: the words "would reverse", "reversal" and "reopen" appear in none of them. Open questions sit in the review queue, which is 384 KB. Replaced decisions go to the history file. The specification's revision form is the one place with the design's full shape: every Appendix I entry says "what a reversal … would need".

**Row 6, known failures.** The present system goes further on enforcement. An `XXX` test asserts the specification's answer, and the harness reports it green while it fails and red once the defect is fixed, so a fix cannot go unnoticed. `landing-check` flags an `XXX` test deleted while its row is open. Workers must search the ledger before they investigate. The cost is the form. The ledger is 908 KB with 1,171 rows, and it keeps 523 closed rows (488 FIXED, 28 DUPLICATE, 7 RETIRED). A row holds up to 1,200 characters, not 20 words.

**Row 7, the starting context.** At 4 bytes per token, the rate behind the FACTS figure, a walk fix's own list of parts comes to about 152 KB. That is roughly 40K tokens, or about 55K at the skill's own estimate of 2.5–3 bytes per token. A normal coordinator boot reads about 340 KB: both skills' entry files and three parts, POSITIONS, the cited FACTS, PLAN's first section, the boot note, the held list and the profile. That is about 85K–120K tokens, before FACTS whole adds about 110K. This is chosen, not drift. The light boot of 2026-11-16 skipped FACTS and POSITIONS, and the curator caught error after error for 110 minutes.

**Row 8, the brief.** Rung K of climb batch 37 is about 1,400 words and covers seven ledger rows. It has the design's parts in substance: the mission, the decisions it builds, and each step with its test. It has no stop condition and no cap. Delegating.md rules out giving the expected answer, which the design does not address.

**Row 9, sessions.** Workers match the design. The coordinator is the opposite: one long session, compacted (on 11-16 at 696K of 1M) and booted again from the boot note.

**Rows 10 and 13, keeping things.** These are deliberate. A FACTS entry must name "the report section that holds the detail" (328 of 348 entries carry a "Detail" pointer). So reports are part of the record, and moving them off `main` would break the pointers. Ledger numbers are permanent, and a fixed row is closed with its commit and test, not deleted.

**Row 12, placement order.** Test first matches: 263 of 348 FACTS entries name a test file or a command. The comment step is reversed on purpose. The rule is "Put provenance and rationale in commit messages and reports, not in source comments."

**Row 19, the reference output.** The design compares compiled output against walk's output. The present system forbids that: "Compare no test's printed output with an earlier run, and add no expected-output files." Each program asserts its own values on both paths (gate step 7). Walk does not type-check, so programs are not type-checked before they are reported unless the work is compiled.

**Row 21, the curator's reading.** The curator decides POSITIONS, the batch go and the consequential asks. Reversible decisions land with their defaults and wait in the review queue, so the curator does not decide every decision. Most skill changes land after a cold read without the curator's yes. There is no daily word budget, and the queue and the batch records' "For the curator" sections are large.

**Row 25, agents at once.** The Workflow tool runs two agents per run, but runs go side by side: "four or five runs at once, eight or nine agents, ran to the end". Builds are gated on free memory, not on a count.

## What the present system has that the design has no place for

1. **The curator protocol.** It covers the order of an ask, one ask at a time, the held list, quiet times, phone-ready pages with Select buttons for iOS Speak, and the curator profile. It is for a curator who dictates and listens on a phone and must stay the one who decides.
2. **The review queue and its defaults** ("landed, then asked"). Work does not stall on a reversible question.
3. **The test for a consequential decision, and its three routes.** These decide what reaches the curator and when.
4. **The history files.** They keep provenance and the curator's dictated words, so the curator's meaning can be checked later.
5. **The doctrine for weighing sources.** It covers the team's later word (P-26), the three principles, the nine steps and the design-intent map. It resolves the team's contradictions without redesigning the language.
6. **The specification's revision form.** Appendix I entries and `\revision` callouts keep the text and both paths in agreement, with any departure named.
7. **The batch pipeline:** scatter, skeptics, judges, gather, merged-diff review, commit stage, the record-landing workflow and the post-batch review. It lands several rungs as one checked tree.
8. **The gate.** It runs both suites, the specification examples, the atomic runs at four threads, the interpreter suite on the compiled path and the landing check. A tree lands only whole.
9. **Base builds, seeded worktrees and old-code runs.** These make test-first affordable on a slow build.
10. **Hooks a machine enforces:** the model check, the boot check and the curator-words reminder. They guard against a wrong model, a skipped boot, and the coordinator writing its own proposal as the curator's word.
11. **Platform resilience:** the transcript backup, check-ins across the 13-hour stop, and recovery from a disk rollback or a lost container.
12. **Rules on which tier runs what.** Opus writes, Sonnet digs, Fable judges sparingly. This protects the record's prose and the usage limits.
13. **Skill governance:** the skill writer, cold reads, the baseline interview for each model, change pages, and the changes that need the curator's yes. It keeps the rules from drifting unseen.
14. **Cost and growth accounting:** tokens written, `spend.py`, the record-growth charts, the revival page and post-mortems. They make the process measurable and its failures explained.
15. **Authorship rules.** No credit is claimed, and the third-party port gets no credit. This keeps the history honest.

## The differences that bear most on the two problems

**The record that must be loaded has passed 500K tokens.**
- Nothing caps the file. The design's main control is a cap that refuses, plus deletion. The present system has only a 600-character mark that is reported and exits 0, and the curator refused a total target in September. The post-mortem names the result: 58% of FACTS's growth came from rung draft entries left at full length, and nothing had the job of cutting.
- Workers are told to write long. The records part says, "Spend no effort on the entry's wording: it is rewritten". No stage in a batch shortened those entries. New entries still arrive at about 1,700 bytes.
- There is no "write nothing" outcome and no deletion path. Nothing is ever deleted, and nothing landing removes a line: since 22 October, three entries were removed. The design deletes a solved problem's lines in the commit that solves it. Here the ledger keeps them as FIXED and FACTS keeps them as "landed semantics".
- The boot loads the middle tier whole, by choice. The design loads one 10K-token map and fetches the rest by area. The present boot reads POSITIONS whole and the cited FACTS, and FACTS whole at landings. So the cost of the boot grows directly with FACTS.
- A light boot failed because nothing stood in for the record. On 11-16 the light boot dropped FACTS and POSITIONS and put nothing short in their place. The design's answer is a curated map that replaces them, not one that simply leaves them out. The experiment that cut the boot did not test that.

**An agent started without the record never sees the whole.**
- There is no map that every agent loads. The facts that describe the whole exist: PLAN's "Where we stand", the boot note's ladder, POSITIONS' "The goal", the territory map. But they are spread across coordinator-only files, mixed with session state, and 6–400 KB each. A worker gets CLAUDE.md's goal, its area parts and a brief.
- Briefs are narrow by rule. Delegating.md says, "Give the readings that the task needs and no more". Batch.md concedes, "none reads it in its first turn", about the mission briefing. The design deliberately adds the same 10K-token map to every brief.
- The whole lives only in the large files. Because POSITIONS and FACTS are the only full statement of where the project stands, seeing the whole costs the full boot. The design separates "the whole, in brief" (the map) from "the detail" (area sheets and records). The present system has no file whose job is the first of these.
- The nearest fix inside the present system is a short file, loaded by every agent, assembled from PLAN's "Where we stand", the ladder, POSITIONS titles and the area table in fortress-repo, with a cap that refuses growth.
