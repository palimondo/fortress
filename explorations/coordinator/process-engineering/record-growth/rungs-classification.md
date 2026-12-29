# Every landed rung in its phase: method and judgement calls

The classification behind `rungs.csv` (this folder), written 2026-12-15 for the curator's progress widget, which reads the CSV raw from GitHub and shows how the plan's phases overlap batch by batch. The phases are the plan's steps of the work (P-33), not the compiler's phases. Its phase 6 is phase 7 since 2026-12-29: the next section holds today's guide and the counts, and the rest of this file stands as it was written on 2026-12-15.

## The phases since 2026-12-29

By the curator's decision of that day (P-33), phase 6 is the consolidation, whose aim is a lower count of bugs before the optimization work starts, and microGPT fast, the old phase 6, is phase 7. His word covers the batches that did this work already.

**The guide for a rung,** which the planner uses too (the `coordinator` skill, `references/batch.md`). Ask what the rung is for:
- **4, the switch-over:** it carries a design of the compiler's prelude into the one library, moves the compiled tests onto it, or takes a step toward the prelude's deletion.
- **6, the consolidation:** it mends a bug, builds something missing that the specification asks for, writes tests that were owed, or brings a decision of the compiler into one place. The checker's own speed counts here too: it serves the work, and no compiled program gets faster.
- **7, microGPT fast:** compiled programs start or run faster by it.

**What was counted anew,** 50 of 346 rungs:
- The five rungs of the old phase 6 before climb batch 42 go to 7: 30 P, 30 X, 39c D, 41 G and 41 T.
- Climb batch 42 opened the clean-up, by his order of 18 December. From there on, the rungs of phase 4 that mended defects go to 6, 44 of them. Six stay in 4: 42b S, B, M1 and M2, 42d V, and 43 T.
- One goes from 6 to 7: 43 K, the class loader's ten slow lines, after which only the time differs.

**Where one could judge otherwise:**
- 30 X repairs the compiled transactions. It goes with 30 P, as before, since both came from the review of the parallelism's foundations.
- 42d I2 carries designs of the prelude, and completes the 8- and 16-bit types. It stays in 6.
- 43 Q and 44 D make the checker faster. They are in 6 by the guide.
- 44b K has five steps, some for speed. It stays in 6 for the first, a failed class that now gives its first error.
- Before climb batch 42, repairs of defects stay in phase 4, or in 3, the phase that they rode in, since nobody had begun a clean-up.

**Counts:** 0: 27, 1: 4, 2: 3, 2b: 4, 3: 81, 4: 126, 5: 19, 6: 76, 7: 6. Together 346.

## The file

`rungs.csv`, header `batch,landing_commit,landing_utc,rung,phase,label`: 263 rows, one per landed rung of each of the 66 landings in `per-batch.csv`. `batch`, `landing_commit` and `landing_utc` are copied from `per-batch.csv` byte for byte, so the two files join on them; the rows follow `per-batch.csv`'s order, and within a landing the rungs follow their order of application in its record. Phase `0` means before the plan: the rungs of the seven landings that predate the plan's approval of 2026-09-26. Every landing has named rungs, so no row carries the rung `-`: the ladder climb's rungs are `1` to `8` (`compile-ladder/CLIMB.md`, "The rungs landed") and the repair batch's are `R1` and `R2` (`compile-ladder/repair-r1-atomic-static/`, `repair-r2-literal-wrap/`). No label of these holds a comma, so no field is quoted. Since 2026-12-28, `tools/revival-page/update.py` adds each landing's rungs, with the phase and the title of the batch's manifest; such a label can hold a comma and is then quoted.

## Method

1. **Which rungs landed.** For climb batches 3 to 41, from each `compile-ladder/climb-batch-*/RECORD.md`: its "landed commits" table or "order the rungs were applied in", its per-rung headings, and its "Not landed" section, which removes the rungs a brief named and the batch did not land (batch 3's P, batch 4's O and S, batch 6's O, which landed in 6b, batch 27's S, batch 30's Y and C). Batches 1 and 2 have no `RECORD.md`; their rungs are their briefs' (`CLIMB-BATCH-1.md`, `CLIMB-BATCH-2.md`), checked against the landing's code commits in `per-batch.csv` (`git log -1` of each: batch 1's four commits are rungs F, M, N and T; batch 2's are X, W and B and one review repair, which is no rung). The ladder climb's and the repair batch's rungs are their commits' (`1bd8d3ad1` to `40216550c`; `42d51c474`, `6a63980bb`).
2. **Two rungs landed after their batch's landing commit, by hand**, and are listed under their own batch: batch 5's D (`ab914b6e0`, "Rung D landed as a follow-up to climb batch 5", `896fae47c`) and batch 6's R (`7278e11f7`, "Rung R landed as a follow-up to climb batch 6"), which git dates before batch 6b's landing.
3. **The target.** Each rung's target is read from its brief: the section 4 heading (`### X. ...`) and, from batch 11 on, its manifest `blurb`; where those did not settle it, its section's "The mission" or "The answers this rung follows". No rung is classified by the files it touched.
4. **The phase.** First the batch's phase as the record assigned it in the landed form (`PLAN-history.md`): the ladder climb and climb batches 1 to 4 under the steps of 2026-09-17 (`PLAN-history.md:717-725`); batch 5 phase 1 and batches 6 and 6b phase 2 (`:22-50`); 6.5 and 6.5b phase 2b (`:52-56`); batches 7 to 22c, with 7R, 7C, N and 7b, phase 3 (`:58` on, closed by 22c, `:1351`); batches 23 to 41 "phase 4's Nth batch" (`:1417`, `:2745`, `:5118`). Every rung of the seven landings before the plan's approval of 2026-09-26 (the ladder climb, the repair batch, climb batches 1, 2, 3, 3.5 and 4) takes phase `0`, by the curator's answer to question 1 (below). Each later rung was put in the bucket that the brief's classification guide gives for its stated target, which differs from the batch's where the target is microGPT's own programs (5) or performance (6).

## Counts per phase

| phase | rungs |
|---|---|
| 0 | 27 |
| 1 | 4 |
| 2 | 3 |
| 2b | 4 |
| 3 | 81 |
| 4 | 120 |
| 5 | 19 |
| 6 | 5 |
| process | 0 |
| total | 263 |

No rung changed only the record, the skills, the tools or the workflow, so `process` is empty: the climb batches change the tree, and the record-only and skill-only work lands outside them.

The landings whose rungs span more than one phase: batch 6 (2, 1), batch 28 (4, 3), batch 30 (4, 6), batch 39 (5, 4), batch 39c (4, 6), batch 40b (4, 5), batch 41 (5, 4, 6). Phase 5 starts at batch 32, the model's notation, and returns at 39, 40, 40b and 41.

## The judgement calls

Each rung whose target could be read in two phases, with the call and its reason.

**Before the plan of 2026-09-26:** no judgement call. All 27 rungs of the ladder climb, the repair batch and climb batches 1, 2, 3, 3.5 and 4 are phase `0`, by the curator's decision (question 1, below), also where a rung built what a later phase owns (batch 4's N, sizes in the checker; batch 3's L and M, the library under the checker; the integer semantics of 3.5 and 4).

**Phases 1 to 3:**

- Batch 6 R, an unknown size in an overload set: **1**, not the batch's 2. Its target is sizes (R-400's compiled half), the run-time size design of phase 1.
- Batch 21b D, the team demos running (P-79): **3**, the batch's phase; it changes no checker error, but the batch's target was phase 3 and no other bucket fits.
- Batches 11 C, 21b E, 22 E, 22c O and A, the export check: **3**, not 4. The guide puts export in 4, but these rungs cleared checker errors of the library toward the distance at zero, inside phase 3.
- Batch 16 S and H, the checker's solver speed and the syntax tree's hashes: **3**, work on the checker that ran the distance, not on the record or tools.
- Walk rungs inside phase 3 batches (the many W, K, G and B rungs of batches 9 to 18): **3**, by the guide's rule for walk-side fixes that mirror the compiled checker.

**Phase 4's window (batches 23 to 30, before the interleaving):**

- Batch 24 G, 25 C, 26 L, 27 G and 28 T, code-generator rungs: **4**. Each brief states its target as walls of F-34, the code generator's refusals over the one library's components; 26 L (local functions, R-304) is also "the first kind on microGPT's path" (`CLIMB-BATCH-26.md`, rung L), but its measure is the fourteen components, so 4.
- Batch 26 S, the specification's NaN comparison sentences (P-159): **4**, not 2. The sentences were made true to the float natives that the batch's helpers carry; the number chapters' phase was closed.
- Batch 26 W and 27 N, `Number` opened (P-160): **4**, library work the switch-over needs, not the tower's flip.
- Batch 28 A, the arrays' store (P-169): **4**, not 6. It moves the arrays' natives onto compiled helpers; its `double[]` class is a representation, but the stated target is the natives.
- Batch 28 K, the checker's sorts by a partial order (R-929): **3**, not 4. Its stated harm is that the distance stage stops inside `Char` and does not check the rest of its body (`CLIMB-BATCH-28.md`, rung K, "The mission").
- Batch 29 and 29b, the numerals: **4**, the numeral switch that the plan routed to phase 4 (Q-walk, `PLAN-history.md`, phase 4 at `:1417`), replacing the 24 `IntLiteral` glue bindings.
- Batch 30 P, forked arms and arguments, and 30 X, the compiled transaction: **6**. Both briefs cite the review of the parallelism's foundations (`reviews/parallelism-foundations-2026-11-08.md`), the only rungs of any brief that do; the guide names forked arguments and parallelism foundations as 6.

**The interleaving (batch 32 on):**

- Batch 32, all seven rungs: **5**, though the record lists it as phase 4's tenth batch. Its record is "the model's notation: the gaps that keep a line of C4 or of its helper file from the form the specification allows" (`CLIMB-BATCH-32.md:1`). It landed on 2026-11-16, a day before item 512.
- Batch 31's A, 35 A, 36b T and 39c T, transactions: **4**, not 6. Their targets are the one library's `OneShot` form or walk's and the compiled path's agreement on `atomic`, not the parallelism's cost.
- Batch 33 C, 35 W, 37 and 37b's small-defect rungs, 38's three runs: **4**. Coherence fixes under P-180 and P-181 on walk, the checker and the code generator, riding phase 4's batches; 35 W fixes walk at two of the model's forms (`m[3,7]^2`, a top-level tuple binding), but as walk's departure from the compiled path, not as a model gap.
- Batch 38c D, a compiled call's dispatch across components: **4**, cross-component dispatch by the guide.
- Batch 39 K and L: **5**. K is "the checker's forms that C5 met"; L, three library defects that the C5 draft met (microGPT's weights in E-notation).
- Batch 39 P, the pair dispatch arm for matrices: **5**, not 4. Its brief calls it "the model's first wall" (`CLIMB-BATCH-39.md`, rung P), though the defect stops every matrix of the library and 32 of the ladder's 75 programs.
- Batch 39 G and 39b S, ladder walls: **4**. The ladder's programs are microGPT-shaped, not microGPT's own, which the guide keeps in 4.
- Batch 39c D, the code generator's transaction check: **6**, not 4. Its first and named target is R-641, the check before every mutable local that costs 64 % of an array loop, which the plan lists under phase 6; its numeral and size rows ride beside it.
- Batch 39d E, exits, finally clauses and tasks: **4**. It also holds the parallelism analyzer's counting (R-987) and `drandom`'s pedigree (R-876), but its target is the triage's answers on exits.
- Batch 40 F, Y, R and 40b D, walls of C5 compiled on the one library: **5**; 40b C, N, W1 and W2, gaps filed by earlier runs and walk's departures: **4**.
- Batch 41 K, C4's wall through a later supertrait and a fresh instance table at each opened-size call: **5**. The table is a naive cost (6), but the rung's first target is C4's compiled wall.
- Batch 41 P, the prelude's two designs (CONVERSE, `drandom`): **4**, a prelude harvest by the guide.

## Defects

None. No run was made; the work read the record and git history only.

## Decisions

- **Pre-plan rungs.** Taken by the curator, not here: every rung of the seven landings before 2026-09-26 is phase `0` (question 1, below). This file's first version had put the prelude rungs in 5 and batches 3 to 4 in phases 1 to 4.
- **Rungs landed after their batch's landing commit** (5 D, 6 R) are rows of their own batch, at that batch's landing columns, not of the next landing. Alternative: the landing whose interval holds their commit (batch 6b for 6 R). Chosen so that a rung stays with its brief; no decision covers it.
- **General code-generator and checker gaps** that the brief ties neither to the one library nor to microGPT's programs take the batch's phase (4 in batches 23 to 41), not 5, though P-33 lists "the code generator's open gaps" in phase 5. The guide's own wording for 5 ("gaps met on the model's path") decided it.
- **Export-check rungs in phase 3 batches** stay 3 (above).

## For FACTS

none

## Commands

- `grep -oE '\b[A-Z][A-Za-z0-9]{0,8} \(`rung-[a-z0-9-]+`' RECORD.md` lists a record's rungs for batches 3 to 30 and 40 to 41; batches 31 to 39d write their per-rung headings as `### Rung X, `rung-slug``, so `grep -E '^### Rung '` lists them. Either list still holds the rungs of its "Not landed" section, which must be removed by hand.
- `awk '/^### [A-Z0-9]+$/{id=$2} /^- \*\*blurb:\*\*/{print id": "$0}' CLIMB-BATCH-N.md` prints each rung's manifest blurb by its letter, for briefs 27 on; briefs 11 to 26 hold blurbs under headings that this pattern does not match, in manifest order.

## Rules for the skills

- A rung named by a batch's brief did not always land in that batch: batch 6's O landed in 6b, batch 4's S was not in the manifest, batch 30's Y and C went to later batches, and run 2 of a brief lands as the next letter (6.5b, 21b, 31b to 40b). A count of rungs per batch reads the record's landed list, never the brief (evidence: the records' "Not landed" sections cited above).

## Questions for the curator

- **Answered: which bucket the pre-plan rungs take.** The first version of this file put the 17 prelude-route rungs (the ladder climb, the repair batch, climb batches 1 and 2) in phase 5, by default. The curator rejected it, in his words that the phase-5 suggestion was ridiculous and that the classification needs common-sense reasoning, not the worker's framing. The answer built on that correction is the coordinator's reading, not his words: every rung of the seven landings that predate the plan's approval of 2026-09-26, climb batches 3, 3.5 and 4 included, takes phase `0`, before the plan, even where a rung built what a later phase owns. The coordinator's reasons: the plan's phases did not exist when this work landed; the prelude climb was stopped at the pivot to the library route, not absorbed into phase 5; the record's landed lines assign phases only from batch 5 on, so putting pre-plan rungs into phases 1 to 5 inflates counts that the record does not recognize; and the widget's handover already counts these seven landings as `batches_before_plan`, so bucket 0 joins it cleanly. The CSV carries it.
- **Batch 32's seven rungs** (stands; he did not object). The record calls it phase 4's tenth batch; its target is the model's notation, so the CSV puts it in 5, a day before item 512 began the interleaving. Alternatives: (a) 5 as here; (b) 4, the record's batch phase. Default: (a).
