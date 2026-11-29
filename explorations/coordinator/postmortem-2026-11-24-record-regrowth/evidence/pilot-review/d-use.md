<!-- Evidence for the curator's question of 2026-11-29 on the FACTS consolidation, brief D: how FACTS is read in climb batches 34 to 36 and their second runs, by the workers, by the coordinating session and by the record-landing workflow, what that costs in tokens against a batch's whole spend, what a reader does with an entry, and whether a stale or false entry misled anyone; measured by script from the transcripts. -->

# How FACTS is used, and what its size costs

Times are UTC. "Line" is a line of a transcript file. The transcripts are under `/root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d/` (the coordinating session's own file, `fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl` beside that folder, and its `subagents/`). No transcript was printed: every number below comes from a script with bounded output. I say for each point what I measured, what I read and what I infer.

## The sample and the method

- **Batches.** The five climb runs and their five record-landing runs: 34 (`wf_b2847bd4-92c`, landing `wf_df6b93cb-3bf`), 34b (`wf_c13d405d-3be`, `wf_a4427a24-bae`), 35 (`wf_363d0bfa-6d7`, `wf_ec454fa0-c7d`), 35b (`wf_63ab85b2-667`, `wf_0b1e2863-560`), 36 (`wf_5ccaf405-8a5`, `wf_b580ea72-15e`), found by `result.batch` and `workflowName` in `workflows/<run>.json`, as `test-names-use.md` found them.
- **Workers, 67 transcripts.** From the climb runs, each agent whose `meta.json` description is a rung (18), skeptic (20), judge (5), review (5) or repair (3). From the agents the coordinator launched for these batches, by description: the planners (3: "Plan climb batch 34 with rehearsal probe", "Plan climb batch 35, housekeeping", "Plan climb batch 36"), the plan reviews (2, "Fable review of ..."), the post-batch reviews (5), the re-reads of a landed tree (2) and the manifest makers (4). The climb runs' gate, gather, commit and disk agents and four base-build agents (25 transcripts) are counted apart as "mechanical". The landing runs' 117 agent transcripts are counted under point 2.
- **What counts as a read of FACTS.** A tool result that prints an entry line, `F-N **Title.** ...` to the end of its line, whole or cut. Its size is the characters of those lines as printed. A read counts its entry as seen if the printed line has at least 40 characters. The way is the command: a `facts-extract.sh` query ("extract"), a `Read`, `grep`, `sed` or `cat` of `FACTS.md` ("read/grep"), a rung's briefing file, which holds the workflow's extract output ("briefing"), or another command ("other").
- **Queries.** Each `facts-extract.sh` invocation in a Bash command, after here-documents are stripped, with its arguments classed by kind (`F-N`, `ledger:`, `doc:` and so on). A loop over a variable counts once, as "unresolved variable".
- **Tokens.** Each API call's usage, deduplicated by message id: input, cache write and cache read, summed as "input over all calls"; the last call's context as the transcript's "final context" (its unique input). Characters convert to tokens at 2.65 characters per token for entry text: over the 50 calls that took one tool result of more than 8,000 characters, at least 70% entry lines, the context grew by a median of one token per 2.67 characters (quartiles 2.58 and 2.76); over all 1,594 such calls, 2.59. The coordinator's whole read of FACTS at 19:17 on 2026-11-20 checks it: five pages of 398K characters of entry lines raised its context from 445,923 to 602,042 tokens, 2.55 characters per token.
- **What a read costs.** A read enters the context once and is read again from the cache by every later call of that transcript, up to the next compaction. "Carried" tokens are its tokens times those calls. "Cost units" weight tokens by the API's price ratios: fresh input 1, cache write 1.25, cache read 0.1, output 5.
- **FACTS as it stood.** The entry sizes are those of `FACTS.md` at each batch's start (`git rev-list -1 --before=...`): 321 entries and 393,707 characters at batch 34's start, 336 and 421,221 at 36's, 339 and 427,454 today.
- The scripts are scratch, not committed, in `/home/user/fortress/tmp/facts-use/`: `analyze.py` (per transcript), `calib2.py` (characters per token), `aggregate.py` (point 1), `spend.py` (points 2 and 5), `composition.py` (what fills a worker's input), `nextsteps.py` and `after.py` (points 3 and 4), `wrongsearch.py` and `wrong2.py` (point 4).

## 1. The workers

Measured:

| role | workers | facts-extract calls (mean) | workers that printed an entry | (worker, entry) pairs | entry characters printed (mean per worker) | entry tokens, share of final context | share of input over all calls |
|---|---|---|---|---|---|---|---|
| rung | 18 | 172 (9.6) | 17 | 71 | 87,945 (4,886) | 33,187 = 0.40% | 0.36% |
| skeptic | 20 | 155 (7.8) | 14 | 43 | 58,596 (2,930) | 22,112 = 0.30% | 0.31% |
| judge | 5 | 12 (2.4) | 2 | 7 | 8,205 (1,641) | 3,096 = 0.37% | 0.22% |
| review | 5 | 30 (6.0) | 5 | 103 | 150,098 (30,020) | 56,641 = 2.95% | 2.56% |
| repair | 3 | 18 (6.0) | 3 | 15 | 13,698 (4,566) | 5,169 = 0.61% | 0.63% |
| plan | 3 | 52 (17.3) | 3 | 51 | 46,321 (15,440) | 17,480 = 1.03% | 1.31% |
| plan review | 2 | 22 (11.0) | 2 | 11 | 16,882 (8,441) | 6,371 = 1.25% | 1.06% |
| post-batch review | 5 | 43 (8.6) | 5 | 78 | 85,416 (17,083) | 32,232 = 1.07% | 0.68% |
| re-read | 2 | 14 (7.0) | 2 | 25 | 16,702 (8,351) | 6,303 = 0.93% | 0.50% |
| manifest | 4 | 10 (2.5) | 0 | 0 | 0 | 0 | 0 |
| **all 67** | 67 | 528 (7.9) | 53 | 404 | 483,863 (7,222) | 182,590 = 0.70% | 0.61% |

By batch, the share of the workers' input over all calls is 0.45% (34), 0.92% (34b), 0.49% (35), 0.48% (35b) and 0.80% (36). The 25 mechanical transcripts printed 163,792 characters of entry lines, 1.35% of their final context; most of it is the gather's and the review's rewrite of entries.

- **The queries are mostly not of FACTS.** 66 of the 67 workers called `facts-extract.sh`. Their 528 calls asked for: `ledger:` 457, `doc:` 347, `P-N` 186, `code:` 177, `F-N` 174, `ledger-find:` 113, unresolved variable 84, title words 58, `history:` 53, `map:` 50, `positions:` 7, `index:` 1. Of the 430 tool results of these calls, 51 printed an entry, with a median of 2 entries and 2,846 characters each. Entry lines are 7.8% of the 2,588,401 characters that the calls printed; the rest is ledger rows, report sections, code and decisions.
- **Most entry text comes by grep, and is cut.** Of the 182 results that printed entries, 98 were a grep, `sed` or Read of `FACTS.md` (401 entry lines), 51 an extract (139), 30 another command (53) and 3 a briefing file (9). 369 of the 546 entry lines printed were cut below 90% of the entry's length (by `cut -c1-N` after a grep), against a mean entry of 1,231 characters at batch 35's start. So a worker seldom pays for an entry's whole length.
- **What fills a worker's input instead** (`composition.py`, all tool results of the 67 workers, 31,850,726 characters): the record's other files and notes (batch records, reports, the ledger by grep) 26.5%; parts of the skills 22.2%; source and test code 15.7%; other shell output 8.8%; git 8.1%; the non-entry part of extract output 7.5%; other reads 5.0%; builds, tests and logs 4.1%; FACTS entry lines 1.5%. The first API call of a worker, before any tool result (system prompt, tools, brief, loaded skill), has a median context of 75,210 tokens.
- **Which entries.** The workers printed 149 distinct entries. Read by most workers: F-34 (12), F-341 (12), F-377 (11), F-88 (9), F-405 (9), F-315, F-352, F-225, F-396 (8 each), F-369, F-390, F-342 (7 each). These are entries on what the batches changed (the one library's run, numerals, compiled self casts, overrides), and most of these reads are of entries that the batch then rewrote (point 3). 68 entries were read by one worker, 55 by two to four, 26 by five or more.
- **Read by nobody.** 190 of today's 339 entries were printed by no worker; all 190 existed at batch 34's start. Adding the 25 mechanical and the 117 landing transcripts, 126 of the 339 were printed by none of these 209 agents in the five batches (the coordinator's own reads left out). The boot prints 51 entries (those that POSITIONS cites); 21 of them were read by no worker. The three entries the curator named, F-279, F-286 and F-297, were printed by no worker and no landing agent in these batches.
- **Briefs.** No brief quotes an entry line (0 of 67). 45 of 67 briefs name an entry by number; a brief names 1.9 entries on average, whose text at the batch's start was 2,913 characters on average (4,337 over the briefs that name any). The workflow briefs are long (30,093 characters on average; a skeptic's 46,799, a review's 50,700); the coordinator's briefs to planners and reviewers are about 200 characters and name no entry.

## 2. The coordinator

Read: the coordinator skill's boot, `.claude/skills/coordinator/SKILL.md:238` (step 1 runs `positions-facts.sh`, which prints the entries that POSITIONS cites), and `:247-251` (FACTS whole at the first batch landing after a boot, then only what the landing changed). Measured in the session's transcript, in windows from each batch's first agent to the next batch's (34: 2026-11-20 10:00 to 21:58; 34b: to 11-23 09:00; 35: to 11-23 17:26; 35b: to 11-24 00:21; 36: to 11-24 09:30):

| batch | boot reads (entries the POSITIONS cites) | whole reads of FACTS | coordinator's FACTS tokens, unique | carried over its later calls | the coordinator's input over all calls in the window | share |
|---|---|---|---|---|---|---|
| 34 | 1 (11-20 14:55, 3 parts, 65,341 characters, 49 entries) | 1 (11-20 19:17, 5 pages, 398,231 characters) | 177K | 24.2M | 100M | 24% |
| 34b | 1 (11-21 07:53, 3 parts, 65,984 characters) | 0 | 25K | 8.4M | 71M | 12% |
| 35 | 0 | 0 | 0 | 0.03M | 123M | 0% |
| 35b | 1 (11-23 21:31, 70,852 characters) | 0 | 27K | 5.2M | 113M | 5% |
| 36 | 2 (11-24 00:24 and 07:39, 70,940 and 71,134 characters) | 1½ (11-24 06:53, 2 of the pages; a compaction at 07:00; 07:00, 6 pages, 425,866 characters) | 261K | 24.3M | 147M | 17% |

- A boot's read is 25K to 27K tokens. Whole FACTS is 150K tokens at batch 34 and 160K at batch 36. Over the five batches the boot reads carried 31.4M tokens (3.3M cost units) and the whole reads 30.4M (3.5M cost units): a boot's 26K tokens, read again by the hundreds of calls before the next compaction (338 after the boot of 11-21 07:53), cost as much as the whole reads.
- The whole read happened at two of the five landings (34 and 36). The rule of `SKILL.md:249` asked for one at batch 35's landing too, the first after the boot of 11-21 07:53; the transcript holds no read of FACTS in batch 35's window.
- After a record-landing run, the coordinator's reads of what changed ("other" reads, `SKILL.md:250`) hold 0 to 2K tokens of entry lines per batch: it read the changes by `--stat` or by titles, if at all.
- **The record-landing workflow.** Its agents printed 61K to 117K tokens of entry lines per landing (sort, admission, check, judge, cold read): 71K (34), 76K (34b), 69K (35), 61K (35b), 117K (36), carried 2.6M to 4.5M tokens. The whole workflow cost 12.2M to 21.6M cost units per batch, 15.9% of the five batches' spend (83.4M of 525.7M); FACTS reading is 2.2M of that.

## 3. What a reader does with an entry

The frame: the 96 targeted reads by the 67 workers (a tool result that printed at most four entries, each of at least 200 characters, and that was not the worker's own draft, diff or report), drawn at random with seed 20261129. For each I printed the command that made the read, the next seven tool calls and every later line that names the entry (`nextsteps.py`, bounded). Transcript names are under `subagents/` or `subagents/workflows/<run>/`.

| # | worker | line | entries | how read | what followed | class |
|---|---|---|---|---|---|---|
| 1 | 34 rung F, `agent-a602bd9f64b5dad0a` | 351 | F-106, F-183, F-301 | grep of FACTS for "constructor", lines cut | walk's `putNat`, `compare.sh`, the ladder subset; never named again | nothing followed |
| 2 | 36 rung N, `agent-a475fade913c129c6` | 656 | F-74, F-79 | `sed` of two lines, "for sentences on the four numbers" | next call reads the Working Draft's sentence on a `nat` parameter (`Specification-1.0-frozen`); never named again | opened the source; no use seen |
| 3 | 35 post-batch review, `agent-ab67618867fa875c0` | 285 | F-232, F-354 | extract | the rungs' diffs; the entries only in its list of sources (line 518) | cited only |
| 4 | 35 judge:gate, `agent-acfe6fd91cd6df1ee` | 114 | F-232, F-254, F-354 | `sed` of three lines | its ruling (line 135) takes "the likely cause, a hypothesis" from F-354 (two compiles need not give the same bytes), and sends the repair to the step for "identity hashes (FACTS F-354)" (line 146) | changed what it did |
| 5 | 35 repair:gate, `agent-a1721711fd32098a1` | 364 | F-377 | extract | reads `castToTypeBelow` and its call sites in `CodeGen.java`, the mechanism the entry names; its option (c) is "make the code generator cast self (F-377)" (line 723) | changed what it did; opened the code |
| 6 | 34 rung L, `agent-a7546289a6729bef7` | 367 | F-320, F-373 | `sed`, "Read F-320 and F-373 whole" | `ledger.py`'s header, waits, the verifier; never named again | nothing followed |
| 7 | 35b rung M, `agent-a761f8065fba80217` | 63 | F-374, F-377 | briefing extract | the tests of rows 1053 and 815 (from the rows); reuses F-377's `castToTypeBelow` "with no new cast site" (line 805); lists F-377's sentence as made false (line 851) | background to code it read; then upkeep |
| 8 | 35 review, `agent-aec96a33dd075d81d` | 98 | F-397, F-398 | extract | "Verify F-397's line citations" (line 307): new entries of the batch, checked | upkeep |
| 9 | 35b post-batch review, `agent-ad1681b69ee460f3d` | 259 | F-253 | `sed` | "Fix F-26 and F-253 for row 1125" (line 384) | upkeep |
| 10 | 35 rung O, `agent-a220682769e022ed6` | 70 | F-88, F-372 | briefing extract | walk's override check, the batch record; "F-88 is wrong in one sentence" (line 570), made false by its own commit | upkeep |
| 11 | 34 post-batch review, `agent-a9f634dbf370348e6` | 564 | F-34 | grep "for stale String and label claims" | "`String` compiles whole ... F-34 should say that" (line 651) | upkeep |
| 12 | 34 rung P, `agent-a69f2d82d6009760c` | 264 | F-325 | extract, with the phase map | edits `OverloadSet.java` and `CodeGen.java`; F-325's sentence and its `XXX` test made false, F-325 rewritten (lines 488, 497); the test names came first from ledger rows (`test-names-use.md`, case 12) | upkeep |
| 13 | 34b review, `agent-a024cb1e73bd9cae6` | 293 | F-359 | grep for "carrier" and "payload" claims | copies F-396, F-353 and F-336 to rewrite; F-359 never named again | nothing followed |
| 14 | 36 rung K, `agent-a8de26800b82895d2` | 77 | F-377 | briefing extract | locates F-377's `castToTypeBelow` (`CodeGen.java:8255`) and counts its seven callers (line 768); adds a case to F-377 (line 679) | changed what it did; opened the code; then upkeep |
| 15 | 35 repair:gate, `agent-a1721711fd32098a1` | 61 | F-88 | extract of rung O's slice | the judge's ruling, rows 1100 and 996, the gate's output; never named again | nothing followed |
| 16 | 34 rung T, `agent-aa55f20b13a09dd80` | 52 | F-34 | briefing file | runs F-34's measure ("F-34's count on `ba3c7c876d` is 1 refused ... 753 emitted", line 452), and skips the count and distance stages because they "run no code generation (F-34)", `STAGE_BLIND` (line 455) | changed what it did: ran the entry's measure, skipped two stages |
| 17 | 35 rung A, `agent-a73c470ea6cc2edfd` | 61 | F-373, F-374 | briefing extract | reads `BaseTask`, `Transaction` and the atomic code of `CodeGen`; "An exit is a thrown `LabelExit` (F-373)" (line 372); rewrites F-373's "Four limits stand" (line 392) | background to code it read; then upkeep |
| 18 | 35b review, `agent-a4407747862c3492e` | 108 | F-403 to F-406 | grep of the new entries | "Verify F-404 citations" (line 437); "all are true of the code" (line 533) | upkeep |
| 19 | 36 skeptic G, `agent-a9ec60d71dc191974` | 270 | F-26, F-257, F-341 | extract, "the FACTS entries the record corrects" | checks the rung's corrections (line 380) | upkeep |
| 20 | 36 rung G, `agent-a9e81e401364d4b66` | 485 | F-26, F-257, F-341 | `sed`, "in full" | "Entries this rung makes false", with the new words (line 572) | upkeep |

Tally: the entry changed what the worker did in 4 (4, 5, 14, 16); it was background to code that the worker read anyway in 2 (7, 17); the read was upkeep of the entry, checking it or rewriting it, in 8, and in 7 of those 8 the batch's own change had made the entry false; nothing followed in 5; cited only in 1. In 5 of the 6 cases of use (all but 16), the worker went on to read the code itself. Three of the 4 uses take one thing from the entry: a mechanism and its place in the code (F-377 twice), a hypothesis (F-354), a measure and what it cannot see (F-34). None of the 20 needed the entry's history, its test sentence or more than one or two of its sentences.

## 4. Errors against size

Measured with `stale-claims.md`'s 70 entries (its kind lines name 21 false today, 14 beyond their support, 30 citing a thing gone or moved, and the rest):

- 34 of the 70 entries were printed by a worker in these batches, in 82 (worker, entry) pairs. Of the 18 entries with a claim false today, 7 were printed by a worker: F-75 (1 worker), F-100 (1), F-111 (1), F-268 (1), F-292 (4), F-299 (5) and F-396 (8).
- I traced two of them. F-299 says "373 of 401" `builtinPrimitive` bindings (today 372 and 402). 35b rung E (`agent-a95dc2e81...`) printed it once, at line 111, inside a grep result, and no later block of its names F-299 or the count (`after.py`). F-396's false clause lists row 1103 "against the one library". 36 rung C (`agent-a9ca81988bec2e08d`) printed F-396 in its briefing (line 67) and rewrote its list of departures for the rows its fix closed (lines 534, 563); no block of its names row 1103 after its brief. Neither worker acted on the false claim.
- **Workers saying an entry is wrong.** `wrong2.py` looks in the rung, skeptic, judge, repair and review workers' text, reports (`StructuredOutput`), written files and here-documents for an entry number, "FACTS" or "the entry" within 130 characters of a word of error (stale, wrong, false, no longer holds, outdated, disagrees and others): 75 hits. Every one is an entry that the batch's own change made false, said by the worker that changed it or by its checker: F-88 (35 rung O), F-372 (35 rung S and its skeptic), F-363, F-369 and F-387 (35 rung W and skeptic), F-373 (35 rung A's skeptic), F-342 and F-345 (35b rung L), F-377 (35b rung M), F-341, F-342, F-345 and F-347 (36 rung N), F-26, F-257 and F-341 (36 rung G), and the 36 review's seven entries "made false by the batch" (F-334, F-175, F-406, F-390, F-403, F-34, F-352). The one near-exception is 34 rung P (line 497): "F-34's 'so the real compile refuses 2' is of `ba3c7c876d`", a count that its rung moved. Among the coordinator's launched workers, the 34 post-batch review found F-34 stale after the landing (line 651) and the 34b post-batch review found that F-381's ground "no longer holds" (line 515), both again moved by the batches.
- So in these five batches I found no case of a worker misled by a stale or false entry, and no worker that found a stale claim older than its batch. What the workers did find is the other side of the same thing: entries that state the tree's current defects, row numbers and counts go false at each fix. Measured in git (`git diff` of `FACTS.md` across each batch's window): 10, 13, 21, 14 and 32 entries rewritten and 4, 1, 5, 5 and 3 added in batches 34 to 36, 90 rewrites in five batches.
- Inferred, not measured: the stale claims sit mostly in entries that nobody reads (36 of the 70 were printed by no worker), so their present cost is small; their risk is to a reader that meets one later.

## 5. So what costs

Measured, all readers together (the climb runs, the landing runs, the coordinator's launched workers and the coordinator in the window):

| batch | input over all calls | cost units | FACTS carried tokens | share of input | FACTS cost units | share of cost |
|---|---|---|---|---|---|---|
| 34 | 891M | 117.6M | 31.4M | 3.5% | 3.51M | 3.0% |
| 34b | 435M | 56.9M | 14.9M | 3.4% | 1.67M | 2.9% |
| 35 | 918M | 122.3M | 7.1M | 0.8% | 0.87M | 0.7% |
| 35b | 679M | 89.0M | 10.7M | 1.6% | 1.21M | 1.4% |
| 36 | 1,084M | 139.9M | 36.5M | 3.4% | 4.21M | 3.0% |
| **five batches** | 4,007M | 525.7M | 100.6M | 2.5% | 11.47M | 2.2% |

By reader, of the 100.6M carried tokens: the coordinator 62.2M (boot reads 31.4M, whole reads 30.4M), the landing runs 17.0M, the climb runs 16.0M, the launched workers 5.4M.

Inferred from these numbers:

- **A FACTS of half the size** halves each of these reads, as long as readers keep reading the same entries: it saves about 50M tokens of input over five batches, 10M per batch, and 5.7M cost units, 1.1% of the five batches' spend (1.15M cost units a batch). For the workers alone it saves 0.3% of their input, because they read 0.6% of it from FACTS. Most of the saving is the coordinator's.
- **Against the consolidation's own cost.** The pilot on 49 entries took 50 agents launched by the coordinator (the pilots, scouts, chunk writers, judges, claims maps, sorting map, checks and page) of 580M tokens of input and 88.8M cost units, and four record-batch runs and one killed landing run of 11.3M more: about 100M cost units, about one batch's spend (the five batches average 105M). At 1.15M a batch, the pilot alone pays back after about 87 batches. (A whole run's own cost is brief B's.)
- **Cheaper ways to the same saving.** The coordinator's two habits cost more than half of FACTS's reading cost: a boot's 26K tokens, carried over hundreds of later calls, and the whole read at a landing, 150K to 160K tokens carried over the 70 to 125 calls before the next compaction. Reading at the boot only the entries that the boot needs, or having a worker read FACTS whole at a landing and report, would save more of FACTS's cost than halving its size, at no rewrite of entries.
- **The same effort on false and stale claims.** In these batches, no reader acted on one (point 4). Fixing the 93 claims of `stale-claims.md` would remove a risk, not a measured cost. The measured cost of error is upkeep: about 18 entries rewritten per batch because a fix made them false, by the rungs, skeptics, gather, review and landing. That upkeep falls on entries that restate the ledger's defects and the tree's counts, which is the kind of entry the curator named (F-279, F-286, F-297) and that P-180 says to fix in place of carrying. The landing workflow, which does most of this upkeep together with the ledger, the skill and the pages, is 15.9% of the spend; I did not measure the part of it that is FACTS upkeep.
- **The same effort on entries that nobody reads.** 190 of the 339 entries were printed by no worker in five batches, and 126 by none of the 209 agents. They cost their share of the coordinator's whole reads (about 56% of 30.4M carried tokens, 2M cost units over five batches, if the share follows the count) and nothing else that I could see. Cutting them saves at most what the whole read costs; cutting the whole read saves it too.
- **So, on the curator's question.** By these transcripts, the size of FACTS is not what a batch spends on: 2.2% of the spend is reading FACTS, and two thirds of that is two habits of the coordinator. What the workers read is the skill (22% of their tool output), the other record files (27%) and the code (16%). An entry is read to check or rewrite it more often than to use it (8 against 4 of 20), and its use, when there is one, is one or two sentences.

## What I could not measure

- **Why a worker read an entry, and what it would have done without it.** The thinking blocks are empty; point 3 reads actions, not reasons. "Changed what it did" means the next steps named the entry's content; it does not prove that the worker would not have found the same thing in the code or the ledger.
- **FACTS read in other words.** A brief, a batch record, a skill part or a ledger row that restates an entry without its `F-N **` line is not counted. The skill (22% of the workers' tool output) holds sentences that came from entries; I did not measure them.
- **Variables and loops.** A `facts-extract.sh` call in a loop counts once, so the query counts are lower bounds. An entry printed by a command that ran in a loop counts by the output, so the entry counts are not.
- **The coordinator's windows** hold all its calls of the time, also its work on other topics (the speed roadmap and the scouts of 11-20, the drafts of 11-23); its share of a batch is an upper bound.
- **The cost of upkeep of FACTS inside the landing workflow and the gather**, apart from the ledger, the skill and the pages. I counted the entries rewritten, not the tokens spent on them.
- **Price.** The cost units use the API's price ratios, not prices; the batches' `totalTokens` fields in `workflows/<run>.json` count something smaller than the usage I summed (for example 746,725 against 21M input tokens for `wf_61ddbef4-526`) and I did not use them.
- **The transcript backup** (`/home/user/fortress-transcripts-blinded`) was not needed: the live files hold all five batches.

## For FACTS

None. The numbers above are measurements of the process, not facts of the tree.

## Decisions

- The sample of "workers" adds the planners, plan reviews, post-batch reviews, re-reads and manifest makers that the coordinator launched for these batches, since the brief names planners and reviewers and the climb runs have none of the first. The mechanical agents of the climb runs are counted apart, because their reads are the gather's rewrites.
- A read counts at 40 printed characters of an entry line, so that a grep that printed only a number and a few words of a title does not count as reading the entry.
- The batch windows for the coordinator run from a batch's first agent to the next batch's; the alternative, from a climb run's launch to its landing's end, leaves out the planning and the boot before it.

## Questions for the curator

None from this measurement. The recommendation is the coordinator's to make from the five reports.
