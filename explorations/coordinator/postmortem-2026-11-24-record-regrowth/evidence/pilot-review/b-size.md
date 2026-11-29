<!-- Brief B of the pilot review (2026-11-29): where the characters of the consolidation's pilot went, why the gain is small, how the hand writers' and the workflow's instructions differ, what the sorting promised in characters, what made October's cut, and what a whole run would give and cost. -->

# Where the pilot's characters went, and why the gain is small

Measured: entry sizes from the four apply files against FACTS at `92f2e628d4` (as `build.py` counts them, the line with its "- "); claim sizes from the twelve `claims-*.md` files; FACTS sizes at October's commits. Read: the two instructions, the hand rounds' reports, October's account. Inferred: marked "inferred". The scripts are in the scratchpad (`bsize/`), not committed; each number below says how it was counted.

A limit that holds through this report: the claims files paraphrase the entries. The 2,652 claim texts hold 260,299 characters against FACTS's 426,203 (61%). I use a claim's text length as the weight of its kind. The per-claim "fate" counts below are a token heuristic (code spans, numbers of two digits or more, words of five letters or more of the claim found in the new text; 0.6 or more is "kept"). Run on the old text against itself it gives 95-100% "kept" for every kind, so it does not invent losses, but it cannot tell a moved claim from a repeat that another entry already held.

## 1. An account of the characters

### The sizes, entry by entry

`python3 bsize/sizes.py` (recounts the page's table; it agrees with the brief):

| | entries | before | after | after/before |
|---|---|---|---|---|
| Round 1, hand | 19 | 20,472 | 18,351 | 90% |
| Round 1, workflow | 17 (10 rewritten, 7 kept) | 18,788 | 13,630 | 73% |
| Round 2, hand | 30 to 23 | 37,978 | 31,032 | 82% |
| Round 2, workflow | 30 to 26 (13 rewritten, 4 merged, 13 kept) | 37,978 | 30,884 | 81% |

The workflow's totals are two numbers mixed. The entries that its writer rewrote shrink hard; the entries that its assessor kept do not move:

- Round 1: 10 rewritten, 13,314 to 8,156 (61%); 7 kept, 5,474 unchanged (F-63, F-64, F-43, F-179, F-103, F-104, F-108).
- Round 2: 17 rewritten or merged, 23,006 to 15,912 (69%); 13 kept, 14,972 unchanged (F-51, F-56, F-60, F-344, F-114, F-137, F-143, F-144, F-228, F-173, F-271, F-273, F-300).

So 20,446 of the pilot's 58,450 characters (35%) never reached the workflow's writer (`python3 bsize/pre.py`).

### What left and what came in

By sentence (`python3 bsize/account.py`): a sentence of the old entry "left" when under half its tokens are in its new entry (or the entry it merged into); it "moved or was already said" when they are in another new entry of the same round. A sentence of a new entry "came in" when under half its tokens are in its old text and the entries merged into it.

| | left: moved or already said elsewhere | left: detail, test lists | left: history | left: other (no home found by the heuristic) | came in from other entries |
|---|---|---|---|---|---|
| R1 hand | 2,323 | 1,241 | 87 | 921 | 2,030 |
| R1 workflow | 2,941 | 1,564 | 549 | 921 | 510 |
| R2 hand | 3,498 | 799 | 464 | 614 (rows 123, pointers 238, other 253) | 638 |
| R2 workflow | 2,895 | 463 | 464 | 308 (rows 123, pointers 185) | 137 |

The rest of each round's change is net rewording inside sentences that stayed. The largest items:

- **Merges (round 2).** Hand: F-51 and F-55 into F-73 (3,031 to 1,989), F-243 and F-248 into F-242 (2,960 to 1,418), F-143 into F-141 (4,133 to 3,701), F-220 into F-285 (2,176 to 1,133), F-56 into F-87 (1,812 to 1,279). Workflow: F-55 into F-73 (2,408 to 1,543), F-243 into F-242 (2,215 to 971), F-85 and F-220 into F-285 (3,529 to 1,573). The merges give most of round 2's gain in both ways. Much of a merged entry's text is history (F-243 is all history: map line "out: history 1, 4, 6"), and the rest repeats its target.
- **Detail to the report.** F-240's list of twelve review sections (501 characters), F-297's twelve member names (338) and its five test names (232), F-351's nine test names (277) and its source lines, F-228's test list (246).
- **History.** F-240 lost its five batch timings in both ways (2,201 to 915 by hand, to 495 by the workflow). F-243's history went in both.
- **Moves inside the pilot,** which do not shrink the total: F-374's atomic expression to F-351 (both ways did this), F-64's reading of the specification to F-171, F-108's claim to F-102, F-383's to F-103, F-104's three streams to F-98 (hand only).
- **Moves between chunks (hand round 2 only).** 1,309 characters stay in the chunk's entries, marked, until their chunks run, and 674 came in from other chunks (`evidence/pilot-2/round-2.md:9`). In a whole run these move and do not vanish, so the hand writer's "77% without both" is a chunk's figure, not a whole run's (inferred).
- **Dropped with no home.** I found none in the hand rounds that the hand reports do not give a home for; they list one for each claim. In the workflow, three claims have no home in FACTS after its pilot (section 2, below).

### The checks added characters

The hand apply files were committed before and after the pilot's two checks (`git show 96fbe36b92:` and `96e1ba51c4:` against the final files): round 1 grew from 17,816 to 18,351 (+535), round 2 from 29,596 to 31,032 (+1,436). Of the +1,971, the largest: F-141 +510, F-73 +316, F-144 +185, F-351 +185, F-279 +151, F-365 +138, F-85 +131. These are definitions that the cold reader asked for (F-351's global lock, snapshot and mark; F-279's shifted `Array2`; F-344's ilk; F-171's "the restart" and "draft note") and claims that the checker sent back because their stated home did not hold them (F-144's claim 7, F-141's row 589 sentence, F-64's sentence for row 354, F-228's empty `PROD`) (`round-1.md:548-560`, `round-2.md:14-31`).

### Why some hand entries grew

Each growth has one of four causes (`round-1.md:35`, `round-2.md` "Sizes, before and after" and "Moves between chunks"):

1. **A claim taken from another entry, by the map's split:** F-351 +286 (F-374's atomic expression, about 400 characters, rows 322 and 1043), F-171 +418 (F-64's sentence on `...`, 260), F-98 +97 (F-104's three streams), F-102 +6 and F-103 +131 (F-108's and F-383's claims), F-59 (F-131's row 436 and F-144's two claims on `AssociativeReduction` and `AnyMaybe`, 372, while its pointer sentences left).
2. **A merge, where the target holds both entries:** F-73 +537 (with F-51, F-55, and about 840 characters that wait for three other chunks), F-242 +362 (with F-243 and F-248), F-141 +1,419 (with F-143; still 432 under the two entries' sum).
3. **A claim from another chunk:** F-78 +262 (F-84's claim 3 on result-only parameters, about 190, and F-296's bound by `Any`, about 100).
4. **A definition or a reworded false claim:** F-279 +100 (what a shifted `Array2` is), F-43 +136 (claims 1 to 3 false since row 562's fix, reworded; its memo's key added), F-179 +131 (the kind of evidence), F-351's definitions (about 250).

So the hand writer's growth is not padding: it is the map's moves and merges carried out, plus definitions. The workflow did the same moves only where both entries were in its chunk and both were rewritten.

## 2. The two instructions, side by side

Hand: `evidence/sorting-map/brief-pilot.md` (and what it names: `record.md` "What an entry is" and "A consolidation", October's `05b` writers' template, the clarity `writer.md` section "How to write each entry", the map). Workflow: `/home/user/fortress-pilot/explorations/coordinator/tools/record-clarity/` `assess.md`, `writer.md`, `fix.md`, `check.md`, `judge.md`, and `explorations/coordinator/skill-writer-brief.md` sections 1-4; the map reached it only as data in `scout.md`, added by `map-lines.py` (`adjustments/record-batch/README.md:128-143` in the pilot clone).

| Rule | Hand | Workflow | Effect on size |
|---|---|---|---|
| An assessor first, which keeps every entry whose six criteria pass | no: every entry of the set is rewritten | yes (`assess.md:11-16`; `record-clarity.js:49-51` passes only reword and reorganize) | **largest**: 20,446 characters (35%) untouched |
| A budget: "the total of your entries stays under 600 characters times their count" | no: "no entry is cut to reach a size" (`brief-pilot.md:37`); 600 is a check | yes (`writer.md:37`) | workflow cuts the rewritten entries to 61-69% |
| "A rewrite of existing text is never longer than the text it replaces" | no | yes (`skill-writer-brief.md:30`, section 1) | workflow: 3 of its 23 rewritten entries grew (F-28, F-73, F-221); hand: 16 of 49 grew |
| A concept used by several entries is listed in `concepts.md`, not defined in the entry | no: "each term explained where a reader new to the project would need it" (`brief-pilot.md:36`) | yes (`writer.md:34`, `fix.md:12`, `check.md:16`) | hand adds definitions, a large part of the checks' +1,971 |
| A claim leaves only if it stands whole in an entry pointed to, or word for word in the history, the report or its ledger row; else it stays | yes (`brief-pilot.md:27`), the curator's rule 4.15 | no such rule; pointers that are "only provenance" go to the note line (`writer.md:33`) | hand keeps claims whose home is partial (F-144 claim 7, F-141's row 589, F-64's row 354) |
| A defect's description goes to its ledger row, after checking that the row holds it | yes (`brief-pilot.md:28`) | no | neither moved defects out (section 3) |
| Follow the map: splits, merges, moves, also to entries of other chunks, which wait marked | yes (`brief-pilot.md:20, 25-26`) | the map is data, no brief tells the writer to follow it (`README.md:134`); it can write only inside its chunk, and only to entries the assessor did not keep (`:140-141`) | hand imports claims (2,030 in round 1), workflow few (510) |
| One test, or one name pattern, not a list | yes (`brief-pilot.md:31`) | no (the evidence "the test"; `writer.md:30`) | both shortened lists |
| History, plans and status leave; detail needed only while working stays in the report | yes (`:32-33`) | repair chronology to the history (`writer.md:36`); "Built." and "Still to build:" kept as they are (`:31`) | similar |
| No pointer back to the decision that the fact builds | yes (`:30`) | no; workflow kept "It builds P-78", "It builds P-48 and P-49" | small |
| Cold read, check, fix by the smallest change | yes (two checkers, `brief-pilot-checks.md`) | yes, plus a second cold read and a judge | hand grew +1,971 in fixes |
| Halfway to ASD-STE100, sentences of 25 words or fewer | yes (`:36`) | yes (`skill-writer-brief.md:15-34`) | none between them |

### The five entries where the two ways differ most

Counted as groups where a merge differs (`python3 bsize/perclaim.py`; per claim, the share of its tokens found in each text):

| Entry or group | hand | workflow | difference | why |
|---|---|---|---|---|
| F-59 | 1,522 | 804 | 718 | hand took 372 characters of F-131's and F-144's claims (the map's moves); workflow dropped the three pointer sentences to F-364, F-221, F-228 and the test list. Claims c3-c4 are pointers in both. No claim lost by either. |
| F-285 + F-85 + F-220 | 2,284 | 1,573 | 711 | workflow merged three entries, hand two (F-85 stays apart). The workflow lost F-220's claims 1-2, that `__bigOperator`'s `body` declares `body(i: I): L` and that the checker accepts it: its F-285 does not name `body` (hand: `FortressLibrary.fss:1511`, kept). It also lost F-85's claim 1, that the rung's repairs are in forms the library already uses, the rung's choice (hand kept). |
| F-351 | 2,186 | 1,486 | 700 | both took F-374's atomic expression. Hand added the definitions of the global lock, the snapshot and `EMPTY` after its cold read (about 250); workflow kept the bare terms. The workflow lost claim 6, the exception-table order ("the exception-table entry of a block or a `try` follows its body's code, so a nested one is taken first"): the map sent it to F-373, in the chunk "label and exit", which the workflow could not write, and no old entry but F-351 holds "exception-table". The hand writer kept it (`round-1.md:527`). |
| F-365 | 2,199 | 1,696 | 503 | same claims; per claim both keep 0.5-1.0 of the tokens. The difference is wording: the workflow's sentences are shorter. The hand text holds about 200 characters that wait for F-65. |
| F-78 | 1,524 | 1,089 | 435 | hand added F-84's claim 3 (result-only parameters, from another chunk) and F-296's `Any` bound. Workflow kept every claim (c1-c7 at 0.88-1.0). |

Next by size, F-240 (915 against 495): the workflow dropped the current timing (65 s and 117 s at climb batch 36's gate), its title claim. The hand writer kept it, and the curator's rule 3.7 would put a one-time measurement in the report, so this one is a choice either way.

So: **yes, the workflow's smaller texts lost claims that the hand texts kept**: three with no home left in FACTS (F-351's exception-table order, F-220's `body(i: I)`, F-85's "forms the library already uses"), and F-240's current timing. Each loss sits where the map sent a claim outside the chunk or merged an entry, which the workflow cannot follow (`README.md:140-142`). The tests of decisions did not catch them (no scenario reads those claims; `evidence/pilot-workflow/test-losses.md`). The rest of the workflow's shrinking is shorter wording of the same claims and the definitions it left out.

## 3. The sorting's promise against the result

### What share of the characters each kind holds

`python3 bsize/claims2.py` (claim text length by kind; 2,652 claims, all parsed):

| kind | count | share of count | characters | share of characters | mean |
|---|---|---|---|---|---|
| property | 1,213 | 45.7% | 138,539 | 53.2% | 114 |
| defect | 387 | 14.6% | 41,450 | 15.9% | 107 |
| pointer | 422 | 15.9% | 24,980 | 9.6% | 59 |
| detail | 208 | 7.8% | 19,999 | 7.7% | 96 |
| history | 140 | 5.3% | 14,739 | 5.7% | 105 |
| tests | 220 | 8.3% | 14,130 | 5.4% | 64 |
| choice | 33 | 1.2% | 3,756 | 1.4% | 113 |
| plan | 29 | 1.1% | 2,706 | 1.0% | 93 |

The pilot's 49 entries are like the whole: property 54.7%, defect 17.5%, pointer 10.7%, detail 5.3%, history 4.7%, tests 4.6%, choice 1.9%, plan 0.5%.

The "about 980 claims that are not facts": the map's `move_out` lists 597 claims (all 208 detail, 140 history, 29 plan, 220 tests); 338 defect claims have a row; with the 33 choices and 16 cut copies that is 984 (`python3 bsize/promise.py`; inferred to be the coordinator's count). In characters they are 36.3K + 51.6K + 3.8K + 1.2K = 92.8K of 260.3K claim characters, **35.7%, and that only if each left with no trace**. The rules leave a trace: a defect keeps its row number "with a few words", a test list keeps one name, detail keeps "Detail:" and a section. With a pointer of about 30 characters each (inferred), the net is about 24% of the claim characters. The map's other levers do not shrink the total: its parts sent to other entries (224 claims, 9.2%) move, its 30 merges remove repeats only, and its cut copies are 0.5%.

So the sorting's ceiling was about a quarter of FACTS, not the 37% that the count suggests, before any loss of clarity is repaired.

### What each way did with each kind

`python3 bsize/fate.py`, characters of each kind's claims in the 49 entries, by the token heuristic:

| kind (pilot chars) | hand: kept / shortened / gone or moved | workflow: kept / shortened / gone or moved |
|---|---|---|
| property (19,508) | 89% / 8% / 4% | 93% / 5% / 2% |
| defect (6,243) | 89% / 9% / 3% | 91% / 6% (4% to a bare row) / 3% |
| pointer (3,828) | 79% / 10% / 12% | 81% / 7% / 12% |
| detail (1,883) | 31% / 30% / 39% | 46% / 18% / 35% |
| history (1,676) | 32% / 36% / 31% | 42% / 24% / 35% |
| tests (1,637) | 55% / 32% / 13% | 83% / 17% / 0% |
| choice (686) and plan (195) | 87% / 9% / 4% | 87% / 9% / 4% |

Inside the entries the workflow rewrote, the same pattern: properties 78-93% kept, defects 65-95%.

So:

- **Properties (53%)** stay in both ways, as they should.
- **Defects (16%)**: the sorting said 51 of the pilot's descriptions (5,662 characters) go to their rows. Neither way did it: about 90% of defect characters stay. The hand rule lets a description leave only when the row holds it; the rows are old (row 808's lines, `round-1.md:500-505`), so the writers kept the text and wrote proposals for the rows. The workflow has no rule for it.
- **Detail, history, tests (about 15% of the pilot)**: both removed between a third and two thirds of these characters.

The answer: **the analysis of kinds was right, its promise in characters was smaller than told, and it was carried out only in part.** The non-fact kinds that both ways moved (detail, history, tests) hold about 15-19% of the characters; with the pointers left behind they give about 10%. The defects, the one large lever left (16%), were not moved, because the rows do not yet hold the descriptions. The rest of the 10-27% came from merges (repeats) and, in the workflow, from shorter wording and definitions left out.

## 4. October against now

FACTS entry lines at October's commits (counted here from `git show C:explorations/coordinator/FACTS.md`):

| commit | time | entries | characters |
|---|---|---|---|
| `12df81e7e` | 10-13 18:02 | 195 | 256,241 |
| `55f1a1352d` (pilot chunks) | 10-13 18:16 | 195 | 226,130 |
| `ab933086b8` (all chunks) | 10-13 19:10 | 184 | 118,341 |
| `1632b5dfa7` (step 12) | 10-13 19:59 | 162 | 94,980 |
| `b67abe3d26` | 10-13 20:13 | 157 | 89,263 |
| `09e1338df3^` (before clarity) | 10-22 09:32 | 198 | 139,128 |
| `e06bd068e7` (after clarity) | 10-22 12:13 | 208 | 221,753 |
| `92f2e628d4` (the pilot's base) | 11-24 | 339 | 426,203 |

October removed 166,978 characters, 65% (`consolidation-of-october.md:40-46`):

- **Chunk rewrites, 137,900 (83%)**, of which merges of 11 entries 5,561. By sentence (`:48-56`): file:line, test lists, measures 84,748 (64% of what left); sentences naming a row 18,454 (14%); pointers to other entries 9,854 (7%); history 5,663 (4%); other 13,770 (10%).
- **Whole entries leaving for the skills, 28,371 (17%)**: 27 entries at step 12, plus 707 of clauses.
- **A length target:** the trial's brief "Your default is to cut. A check that nothing is lost is not your goal" (`:11`, `:24`); the writers' measure "from 361K ... to at most about 145K"; and "Fix the file until ... the chunk's total is under 600 characters times its staying entries", which each writer held as a bound (F2b 13,135 against 13,200; all 157 at 89,970 against 94,200; `:93-97`).

Then the clarity rewrite of 10-22 grew FACTS from 139,128 to 221,753 (+59%), with no chunk budget (`:127-133`); the curator accepted it (rule 3.4). The same clarity workflow ran the pilot.

What today's method does not do, and the rule that forbids it:

| October's lever | share | today | rule since |
|---|---|---|---|
| Default to cut; "nothing lost is not your goal" | the trial | forbidden | 3.3: "We are not supposed to be cutting for cutting" (11-24 13:41); 4.15: a cut only where the claim stands in full in an entry pointed to |
| A chunk budget of 600 times the entries, held as a bound | all writers | hand: forbidden; workflow: kept (`writer.md:37`) | 3.5: "Facts can be larger than 600. That's not a problem on its own" (11-24); `brief-pilot.md:37` |
| Whole entries out to the skills | 17% | forbidden | 5.3: "Facts can never cite skill ... It can never be a ground for reducing what's written in the fact" (11-24 13:41); `brief-pilot.md:29` |
| Detail (file:line, test lists, measures) to the report | 64% of the rewrites' cut | still done; little of it is left (since October, 8 entries had file:line) | 1.4, 3.6, 3.7 allow it |
| Rows: sentences naming a row cut to the row | 14% | allowed only after checking that the row holds the text (`brief-pilot.md:28`) | 4.15, 2.12 |
| Clarity's definitions and conditions | (grew it +59%) | required | 3.4: "Clarity comes first" |

So October's two largest levers, a hard budget and the move of whole entries to the skills, are the ones the rules of 2026-11-24 forbid for the hand writers. Its third, detail to the report, was mostly spent in October (inferred from `consolidation-of-october.md:80-87`: after October, code by file and line in 8 entries, a median of one test name); the pilot's entries carry far less of it (detail 5.3%, tests 4.6% of claim characters). The workflow still has the budget and the "never longer" rule, which is why it shrinks the entries that it rewrites. The record grew back after October mostly by new entries: 157 to 339 entries, and the mean entry from 569 to 1,257 characters (inferred from the table).

## 5. What a whole run would give and cost

FACTS is 426,203 characters in 339 entries.

| way | rate used | FACTS after | saved |
|---|---|---|---|
| hand, round 2 (a whole chunk) | 82% | about 349K | about 77K |
| hand, both rounds | 84.5% (49,383 of 58,450) | about 360K | about 66K |
| workflow, round 2 | 81% | about 345K | about 81K |
| workflow, both rounds | 79.0% (46,198 of 58,450) | about 337K | about 89K |

Round 1 was a mix of the map's cases, chosen for their problems; round 2, a whole chunk, is the better rate for a whole run (inferred). The hand writer's 77% for round 2 does not carry to a whole run: claims that wait for other chunks move there, they do not vanish. So both ways give FACTS of about 340-350K, 80% of today, against October's 89K and the size at which the curator said "195k is good" for the whole boot (rule 3.2).

Cost, the workflow (the brief's figures, `runs.json`): round 1 about 0.9M tokens for 17 entries (53K a entry), round 2 about 1.0M for 30 (33K a entry), scouts included. A whole run of 339 entries: about 11M tokens at round 2's rate, 18M at round 1's; plus a test of decisions at about 0.75M for each set tested. That is about 7K characters saved for each 1M tokens. The hand way's tokens are not in `runs.json` and I did not measure them.

Against the growth: FACTS grew from 221,753 (10-22 12:13) to 426,203 (11-24), 204K in 33 days, about 43K characters a week. A whole run saves about two weeks of that growth (inferred).

## Findings

- The workflow's 73% and 81% mix entries rewritten to 61-69% with 35% of the characters that its assessor kept untouched.
- The sorting's 980 non-fact claims are 37% of the count and 35.7% of the claim characters, and about 24% after the pointers that the rules leave. Defect descriptions are 16% and were not moved by either way.
- The workflow lost three claims with no home in FACTS (F-351's exception-table order, F-220's `body(i: I): L`, F-85's "forms the library already uses"), each where the map sent a claim outside the chunk or merged an entry.
- The hand checks added 1,971 characters (definitions and claims sent back); the hand writer's growth is the map's moves, merges and definitions.
- October's 65% came 83% from chunk rewrites under a hard budget and a default to cut, and 17% from whole entries leaving for the skills; the rules of 2026-11-24 forbid the budget for hand writers and the move to the skills for both.
- A whole run gives FACTS of about 340-350K (80%), for about 11-18M tokens by the workflow.

## Decisions

- I weighed each kind by the length of its claim text in the claims files, not by the entry's sentences. The alternative, matching each claim to its sentence in the entry, would take longer than this brief's time. The ratio of claim text to entry text (61%) is the same in the pilot and in the whole (0.58-0.62), so the shares are comparable between them.
- I chose the five entries by the size of each group, counting a merged entry with its target, so that a merge done by one way only does not count as a difference.

## For FACTS

None.

## What is not done

- No claim-by-claim list for all 49 entries: the fate table is a heuristic, checked by hand only on the five entries of section 2 and on F-240 and F-279.
- The hand way's token cost is not measured.
- The sentence-level account (section 1) cannot tell a claim moved to another entry from a repeat that the other entry already held; I did not separate them.
