# The present system against the clean-run design

Read-only study of the rerun checkout, 30 November 2026. Skill paths are under `.claude/skills/`. Record paths are under `explorations/coordinator/` unless they start with `explorations/`. Token figures use 4 bytes per token, as the supplied measurements do.

## The claim

"What we use is basically this design" is true of the skeleton and false of the part the design exists for. The skeleton matches: a small core every agent loads, parts fetched by area, the record fetched by query, tests before prose, one worker per worktree. The design's answer to growth does not match. It caps every file and the whole, deletes what is solved, keeps no reports and gives every agent a short project map. The present system has no cap on any file, keeps everything in the tree, has no such map, and is built around one long-lived coordinating session that the design does not have.

Tally: same 2, same but not enforced 2, stronger 1, partial 18, opposite 2, absent 0.

## The 25 rows

| # | Element | Verdict | Where the counterpart lives | The difference |
|---|---|---|---|---|
| 1 | Three layers | same | `CLAUDE.md`, `fortress-repo/SKILL.md`; its "The parts"; `facts-extract.sh`; the history files and `sources.md` | Same shape, but FACTS, POSITIONS, the ledger, INDEX and the skills come to about 2.2 MB (550,000 tokens), where the design allows 200,000 for everything curated. |
| 2 | Size limits | partial | `coordinator/references/record.md`, "What an entry is"; `fortress-repo/references/records.md`, "The gap ledger"; `tools/orientation/outline.md` | Limits exist per entry and per row, never per file or for the whole, and the entry limit is "a check, not a cap". |
| 3 | Project map | partial | `CLAUDE.md`; `fortress-repo/SKILL.md`; for the coordinator only, `BOOT.md`, `PLAN.md` "Where we stand", `POSITIONS.md` | Every agent gets the goal, the two paths and the rules, but not what microGPT still needs, each area's state or the decisions in one line. |
| 4 | Area notes | partial | `fortress-repo/references/interpreter.md`, `compiler.md`, `library.md`, `specification.md`; FACTS's seven sections | Divided by area, but with no fixed sections, sources kept apart in `sources.md`, and each area's open problems in the ledger and FACTS. |
| 5 | Decision records | partial | `POSITIONS.md`; `review-queue.md`; `POSITIONS-history.md` | One short entry per decision with its reason; none states what would reverse it, and open, in-force and replaced live in three files. |
| 6 | Known failures | stronger | `XXX` tests (`fortress-repo/references/tests-writing.md`); `explorations/fortress-gap-ledger.md`; `ledger.py landing-check` | The harness runs each expected failure and turns red when it is fixed, and the ledger gives each a validated row; fixed rows stay. |
| 7 | Starting context | partial | `fortress-repo/SKILL.md`, "The parts"; `coordinator/SKILL.md`, "The boot" | A worker starts near the design's upper bound with no stated budget; the coordinating session starts several times above it. |
| 8 | Task brief | partial | `coordinator/references/delegating.md`, "What a brief holds"; rung sections of `CLIMB-BATCH-<N>.md` | Rung briefs have recurring parts in practice, but no rule fixes them or limits their length. |
| 9 | One task, one session, stop at 250K | partial | `coordinator/references/batch.md`; `fortress-repo/references/worktrees.md`; `coordinator/SKILL.md`, "The boot" | Workers match; the coordinating session is the reverse, one session compacted and booted again. |
| 10 | No session notes | opposite | `fortress-repo/references/records.md`, "What every report holds"; `INDEX.md` | Reports are committed and hold the detail that entries point to. |
| 11 | Limits checked at commit | partial | `tools/ledger.py`; `tools/record.py check` | The ledger tool refuses a long row; `record.py check` lists long entries and exits 0; nothing checks a file's size. |
| 12 | Order of preference | partial | `fortress-repo/SKILL.md`, "Rules for every task"; `tests-writing.md`, "How a defect is recorded"; `committing.md`, "What to commit" | Test first is the same and stricter; a comment at the code is ruled out on purpose; a finding usually lands in several homes. |
| 13 | Recheck and delete | opposite | `records.md`, "The gap ledger"; the four history files; `tools/record-landing/` | Closed rows stay under their numbers, and earlier text moves to history files in the tree, not to git alone. |
| 14 | Corrections leave no trail | same, not enforced | `records.md`, "POSITIONS and FACTS"; `record.md`, "What an entry is" | Same rule for the live entry; entries holding a date, batch or rung rose from 90 to 267. |
| 15 | Distil once, move off main | partial | `INDEX.md`; `record.md`, "A consolidation" | The one-line index exists and FACTS was cut four times; the material never left `main`. |
| 16 | Fortress card | same, not enforced | `fortress-repo/SKILL.md`, "Fortress as a language"; `references/revival-changes.md`; `tools/orientation/` | Same idea; it stands at 34.5 KB against its own budget of 8K to 12K characters, and items cite rows and decisions, not tests. |
| 17 | Exemplar index | partial | `SKILL.md`, "Rules for every task"; `library.md`, "Designing a change"; `map/spec-to-implementation.md` | The rule "follow the library's way" exists; an index of model programs by construct does not. |
| 18 | Generated indexes | partial | `map/spec-to-implementation.md`; `map/design-intent-sources.md`; `research/extracts/`; `facts-extract.sh 'doc:'` | Hand-made maps and extracts cover the specification and papers; nothing generates a library index from the `.fsi` files. |
| 19 | Check first; interpreter as reference | partial | `SKILL.md`, "Rules for every task"; `tests-writing.md`, "The order"; `gate.md`, step 7; `batch.md`, "The roles" | Running first is stricter here; the reference is the reverse on purpose. |
| 20 | Idiom reviewer | partial | `batch.md`, "The roles" and "The landing", step 3 | The skeptic and the post-batch reviewer check "the library's way" among other duties; nobody reviews idiom alone. |
| 21 | What the human reads and decides | partial | `coordinator/SKILL.md`, "The curator's role and decisions", "Talking to the curator" | The curator decides the order and the consequential decisions, not every record change; there is no reading target. |
| 22 | Library decision with reversal test | partial | P-37, P-33; F-53; `explorations/compile-ladder/plan-38/probes/ladder.md` | The measures exist and run at each gate; no written condition says when to give up the full library. |
| 23 | Placing one finding | partial | `tests-writing.md`, "How a defect is recorded"; `records.md`, "What every report holds"; `record.md`, six questions; `coordinator/SKILL.md` | Four procedures by kind of finding; none ends in "write nothing" or says what to do when the destination is full. |
| 24 | Measuring the organization | partial | `record.md`, "A consolidation"; `process-engineering/record-test/`; `tools/orientation/regression/`; `coordinator/references/analysis.md` | Quizzes and cold reads exist for rewrites; there are no seeded trap tasks or paired tasks. |
| 25 | Limit on agents building | same | `cloud-container/references/machine.md`; `coordinator/references/delegating.md`, "The Workflow tool"; `fortress-repo/references/session.md` | Two agents per run, set by the tool, plus a 6 GB memory check before a worker beside a batch starts a JVM. |

## Notes on the rows

**Row 2, size limits.** Three limits are stated.

- A FACTS entry is kept "near 600 characters. This is a check, not a cap". The median entry is 1,198 bytes and the longest 4,330. On 24 November, 299 of 339 entries were over 600.
- A ledger row is capped at 1,200 characters and its notes at 700. `ledger.py` refuses more, so this one holds.
- The orientation part has a budget of 8K to 12K characters, "a target". `revival-changes.md` is 34.5 KB.

No file has a limit and the whole has none. This is why the verdict is "partial" and not "same, not enforced". The regrowth post-mortem records the curator's words: a FACTS target under 25K was "too aggressive" (27 September), and "the target token count is not the important thing. Important thing is the fidelity of the record" (29 September).

**Row 3, the map.** The name exists; the thing does not. `map/` is the territory map: seven files, 368 KB, assembled on 16 September, printed one section at a time. `compiler.md` warns that "a status or a line number in them can be stale". The design's map is one page that every agent loads.

Much of that page already exists, in files only the coordinator reads:

- What microGPT still needs: `ladder.md`, where 8 of 53 programs run compiled, with the first errors ranked by model lines.
- Where the work stands: `PLAN.md`, "Where we stand", written as pointers.
- The decisions: 107 POSITIONS entries, averaging 1,100 bytes each, not one line each.

**Row 6, known failures.** There are about 1,100 files named `XXX` under the test folders, programs and `.test` files together. The ledger has 1,171 rows: 531 with a negative or contested status, 523 closed and 117 marked `POSITIVE-VERIFIED`. `landing-check` fails a landing when an `XXX` test vanishes under an open row or a fixed row is not closed. The design has none of this enforcement. The cost is size: the ledger is 908 KB and is read only through queries.

**Row 7, starting context.** By the skill's own example, a fix of walk loads `SKILL.md` and nine parts: 153 KB, about 38,000 tokens. The brief and the record queries come on top. That is at the top of the design's range. The coordinating session is the outlier: 58 KB of entry files, POSITIONS whole, the facts POSITIONS cites, the boot note, the held list and three parts. A full boot cost 590K tokens on 24 November, and on 16 November the session was compacted at 696K of 1M.

**Row 8, briefs.** Rung K of climb batch 37 is 1,373 words against the design's 500. It has ten bold parts: the mission, the decisions it builds, what to build in order, the stages, rows, specification, for the landing, files (with a "Not:" list), reserved points and overlaps. So the fixed parts are there in practice, and richer than the design's. `delegating.md` states principles, not parts, and gives no length.

**Rows 10 and 13, keeping.** These two are opposite on purpose. A FACTS entry "points to the report section that holds the detail", so the report must stay. The tree holds 287 `REPORT.md` files and 3,377 Markdown files under `explorations/`, and INDEX has 718 lines in 403 KB. The four history files hold 8.2 MB: FACTS 2.8, the ledger 2.7, PLAN 1.7, POSITIONS 1.0. The design says "solved problems are deleted, not marked solved; git history keeps them". Here a fixed row is marked `FIXED` and keeps its number for good. No stage rechecks entries against the code on a schedule; the record-landing workflow checks only what a batch touched.

**Row 14.** The rule matches the design: entries carry "no dates, no names of who found what, no 'corrected' or 'superseded' notes". Practice departs. The regrowth post-mortem counts entries that hold a date, batch or rung rising from 90 to 267, and entries with a commit hash from 2 to 28.

**Row 16, the card.** This is the closest match. The orientation workflow admits an item by "the wrong default, the correction, the mistake it prevents", which is the design's "wrong form, right form". A regression quiz stands in for the design's test per item. Two differences remain. The design keeps "bugs in this compiler" off the card; `revival-changes.md` carries them, each with its ledger row. And the part is about three times its own budget.

**Row 19.** The design could not know two facts. Walk has no static types, and by default `fortress typecheck` checks against the compiler's prelude (F-9), so "type checked and run in the interpreter" is not one step today. Walk also departs from the rules in listed cases, so it cannot be the reference. Here a test asserts the specification's answer, and "no batch compares the printed outputs of the suites' test programs".

**Row 22.** P-33's "microGPT's slice first" is the design's subset idea, applied as the order of work and not as a fallback. The distance and the checker count are both 0 at the last gate, and the ladder is to be rerun after each batch. What is missing is the design's sentence of the form "if the count stalls for four weeks, port those declarations alone".

**Row 23.** The design's first question is: "Did your own change make it untrue, as with a bug you fixed? If yes, write nothing." Here a fixed defect leaves a promoted test, a closed row, often a FACTS entry, a report section, and lines in the batch record and its review. The regrowth post-mortem attributes 58% of FACTS's growth to rung commits' draft entries.

## What the present system has that the design has no place for

1. **The curator protocol.** Asks one at a time in a fixed order, defaults, holds, quiet times, pages with Select buttons, the register for a phone and Speak, the curator profile. It is for an owner who reads by ear and answers by dictation.
2. **The review queue, the held list and "landed, then asked".** They let work go on while a decision waits, and keep the curator's points without answering each at once.
3. **The boot.** The boot note, the boot steps, the compaction hook and the boot check carry one coordinating session across compactions and stops.
4. **The batch workflow.** Rungs, skeptics, judges, the gather, the merged-diff review and the commit stage land several changes with the specification, the library and both paths agreeing.
5. **The gate and its two measures.** One executable definition of a tree that may land, with the distance and the checker count beside it.
6. **A doctrine for deciding from the team's sources.** The three principles, the late positions, the nine steps, exploring, and whose choice a fork is. It keeps the revival from redesigning the language.
7. **The specification's revision form.** Appendix I, the `\revision` callouts and the frozen copy, so that no disagreement between text and implementation stays hidden.
8. **Provenance.** History files, `sources.md`, the transcript backup, archaeology, post-mortems and the authorship rules, so that a claim or the curator's words can be rechecked at the source.
9. **Model governance.** Tiers by kind of work, the model check and its alarm, the baseline interview. They guard against a session running unseen on the wrong model.
10. **Cost rules.** Tokens written, the prompt cache and check-ins, seeded worktrees, and no build or measurement repeated on one code state.
11. **Platform survival.** The `cloud-container` skill: process stops, a rolled-back disk, a lost container, the three-ref push.
12. **The method for changing the skills.** The skill writer, the cold read, the pages of changes, the lint, and the hooks added after post-mortems.
13. **Ledger rows for gaps no test can show**, and the `CONTESTED` status, for questions the specification leaves open.

## The differences that bear on the two problems

**The record a session must load has passed 500,000 tokens.**

- The design has no coordinating session. Every agent starts at 25,000 to 40,000 tokens, and the human reads 300-word reports. The 500K load belongs to one role: a session that must hold the decisions and their facts to talk to the curator. Workers here are already near the design's range.
- Nothing stops inflow. The design's script refuses a commit over a cap. Here `record.py check` lists and exits 0, and the landing judge let 140 of 155 growths through. Entries are born at about 1,200 bytes because workers are told to "spend no effort on the entry's wording".
- Nothing leaves. Three entries were removed since 22 October. The design deletes whatever a fix makes untrue.
- One finding has several homes joined by pointers. In the regrowth count, ledger-row names, pointers to other entries and "Detail:" pointers are 36% of the added text. The design allows one destination or none.
- An entry must "read on its own", with conditions, kind of evidence, decision and report section. A design sheet line is 40 to 60 words and cites a file or a test.

**An agent started without the record never sees the whole.**

- The worker's loaded core says how to work and what the language is. It does not say where the project stands. The design spends 10,000 tokens on exactly that, for every agent.
- The present safeguard is "search before you state". The post-mortem work order for the light boot of 16 November lists eight kinds of failure, seven of them the coordinator not reading what the record holds. The design bets instead on a small page that is always loaded.
- The design's own warning applies: "a short map that is confidently wrong is worse than none". A map here would need what the design attaches to it: the curator approves every change, and a recheck keeps it true.
