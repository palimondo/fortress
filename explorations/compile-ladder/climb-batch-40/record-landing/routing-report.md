<!-- The routing writer's report for climb batch 40's record-landing (run 1): each routing change of owed.md, with what was done to PLAN, PLAN-history and the review queue and its ground. -->

# The routing of climb batch 40's landing, run 1

The line numbers are PLAN's at `954455b25`, before the edits. Every line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under "## Climb batch 40's landing, 2026-12-10" and under the heading it stood under. A check by `grep -F -x` found all 32 removed lines there, and the fix round's line 44 too. I could not run `plan-moves.py` or `queue-check.py`, because the session's permissions refused `python3`. In `mech-1.md` both pass on the first round, with no `DONE` line.

## The changes of owed.md

- C42, PLAN.md:9 ("Runs."): rewritten. The walk check now runs to climb batch 40's run 1, with the times 57, 49 and 45 s (`climb-batch-40/gate/summary.txt`). "walk is not timed" is replaced by P-30's rule, each program against its own last run, with `mg-run.sh`'s new form owed before run 2's commit stage (the review, "The steps due", step 7). The ladder's count is now run 4's (`ladder-after-run-4.md`, 45 of 53), and the count on run 1's build is the coordinator's step (RECORD.md, "Left for the coordinator"). Ground: owed.md.
- C43, PLAN.md:10 ("The live thread."): rewritten to climb batch 40's gate (`eaf3b4ebc`, run 1 of `CLIMB-BATCH-40.md`; `climb-batch-40/gate/`).
- C44, PLAN.md:11 ("Landed."): rewritten to thirty batches, to climb batch 40 (`eaf3b4ebc`, 2026-12-10).
- C45, PLAN.md:12 ("Next."): rewritten to run 2, climb batch 40b, under his standing go, after run 1's record-landing, the skill update and the record's amendment by run 1's review. Fix round: R-1300 is now named as "the wall that the Fable C5's quick check is expected to meet last (`reviews/batch-40-review.md`, section 6)", not as a fact (check.md, C45).
- C46, PLAN.md:48 (step 2's second target): rewritten to its open part. The walls' list became R-1300 at `seq(m)`, for run 2's D, expected by composition and not yet run. C4 and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes (F-58).
- C47, PLAN.md:50 (the run-1 line): moved. Its landed form is under the landing's heading: "- **Climb batch 40**, phase 4's 30th batch, landed 2026-12-10 at `eaf3b4ebc`; its review is `reviews/batch-40-review.md`." A second bullet lists what landed: 18 rows closed, R-1387 retired, R-996's order, R-1342 in part, three rows traced, 13 opened, and fork M1's outcome in item 634.
- C48, PLAN.md:51 (the run-2 line): rewritten. It now holds the record's current lists, with the rows from finding 7: R-996's two orders and R-1417 in D, R-1404 with R-1405 in C, R-1415, R-1416 and R-1411 in N, R-1412 and R-1413 in W. One more sentence gives what run 1's review routes into the lists at the amendment (steps 5 to 7), and that R-918's checker half and R-1427 wait on item 634. The amendment is not made yet (C95), so the line names the review's routes as routes, not as the record's lists.
- C49, PLAN.md:52 ("After each landing"): rewritten. It now ends: "and a loader's line is a worker's fix that he is told of (P-87)".
- C50, PLAN.md:56 (the model's loaders): moved, built (R-1172 closed by `8b04e7417`; F-475).
- C51, PLAN.md:57 (F-443's walls): rewritten to R-1300 at `seq(m)`, run 2's rung D; R-1161; R-995.
- C52, PLAN.md:59 (step 3): rewritten to its open part: C4 and the APL program stop at their models' `+`, `-` and `×` between arrays without sizes, which only decision D clears (item 634); the loaders' `parseRow` is a worker's fix in run 2 (P-87).
- C55, PLAN.md:87 (walk): rewritten. The R-1427 clause adds that its repair waits on item 634, since it refuses C4's own `×` at load (`FlatArrays.fss:25`) and stops the walk check.
- C56, PLAN.md:88 (the code generator): rewritten. The clauses of R-448, R-1371, R-1368 and R-1388 are cut. R-996's clause keeps the bridges within one name and the locals, for climb batch 40b's D. R-594, R-1300, R-1420 to R-1422, R-1426 and R-1430 stay.
- C57, PLAN.md:89 (the library): rewritten. The clauses of R-1352 and R-1383 are cut. R-1342's clause keeps its open part: the number-first `+` and `-` (R-1424) and `MIN` and `MAX` (item 654). Its expected failure is cut, since `SizedScalarExtensionVectorChecked.test` has lost its `XXX`, and so is its sentence on C5's vocabulary. R-1356's clause gains the ways of its repair, as the coordinator's choice when its rung is briefed (from `:360`; C70, C100).
- C58, PLAN.md:90 (test edits): rewritten. The clauses of R-1377, R-1397 with R-1398, and R-1419 are cut. R-1274 to R-1276, R-1293 and R-1431 stay.
- C59, PLAN.md:112 (decision D): rewritten. C4's old site counts are replaced by: "C4 stops at its model's `+`, `-` and `×` between arrays without sizes, which decision D's sizes clear (F-58)". The diff stays stale.
- C60, PLAN.md:113 (`I extends Index`, item 61): moved, built by rung M (`d093e0bbef`).
- C61, PLAN.md:114 (the exit's program): rewritten. The APL program now "stops at its model's `-` and `×` as C4 does, beside its grammar's function expressions (F-58)".
- C62, PLAN.md:115 (imported components): rewritten to its open part, `FortressAst` and `System`.
- C63, PLAN.md:123: rewritten. "564, 565, 594, 643 and 724" became "594, 643 and 724".
- C64, PLAN.md:159 (item 103): cut to a pointer. It keeps what is asked, the two answers and "No default on record; as landed, (ii)", and ends "Review-queue item 634". Its old text moved. Its whole content is now in item 634 (C74).
- C65, PLAN.md:287 (R.skeptic.2 of climb batch 22): moved, stale. R-825 is closed, and the test of its default now asserts the comprehension's elements.
- C66, PLAN.md:289 (review-routed.1 of climb batch 22): rewritten to its open part, the citation at `InferUnfixedFBoundedWalk.fss:28`. I read that line, and it still cites "The Static Arguments of a Call".
- C67, PLAN.md:353 (H.worker.1 of climb batch 39d): moved, answered by his word of 2026-12-10T15:46:38Z on review-queue item 651 (P-185). Its work is on run 2's line (C48). Fix round: PLAN-history's reason now cites his word with its time (check.md, C67).
- C68, PLAN.md:358 (climb batch 40's list, opening): rewritten. Rung M's ask "is review-queue item 634 (PLAN item 103, ...)".
- C69, PLAN.md:359 (Y.1): rewritten. It now ends "Review-queue item 654."
- C70, PLAN.md:360 (Y.2): moved. Its ways are on `:89`'s R-1356 clause as the coordinator's choice (C57).
- C71, PLAN.md:361 (Y.3): rewritten. It now ends "Review-queue item 655."
- C72, PLAN.md:362 (review.1): rewritten. It now ends "Review-queue item 656."
- C74, review-queue item 634 (`review-queue.md:132`): rewritten. Item 103's evidence joins its opening (F-478, F-58, the five model lines). "Landed" became "fork M1's default; as landed, (ii) below". The ways gain item 103's (i) and (ii). The cost gains R-1427's and R-918's wait. The home gains PLAN item 103 and the rung's REPORT.md, "Reserved points". Its line under "Before microGPT compiles" now holds item 103's question and the landed state. "Needed by" is unchanged. Not moved to (a): there is no word of his on it.
- C75: filed as item 654, under "(b)", "Overloading and the Meet Rule" (now 4). Fix round: its cost under (b) now reads "R-1342's `MIN` and `MAX` half stays open: at a `Vector` they answer an unsized array, which the compiled checker refuses where a sized `Vector` is declared" (check.md, C75).
- C76: filed as item 655, under "(b)", "The library's generators, strings and comparisons" (now 2).
- C77: filed as item 656, under "(b)", "The checker's typing and inference" (now 4).
- The head of the queue: 28 open items. A new group, "Before the checker rung that takes R-1432", holds item 656. "No planned work" is now 11, with items 654 and 655.
- C102: one bullet under the landing's heading in PLAN-history lists the defaults that closed as landed. M1 and M.reserved.1 are named as item 634's.
- C53, C54 and C73: left, as owed.md gives (writer none; each line holds open work).
- INDEX: no change. `checks.md` finds no note without a line (C79).
- Citations of moved lines by line number: none. `checks.md` finds none in the record's own files.

## Not in owed.md

- PLAN.md:46 (phase 4, step 2, the ladder after climb batch 39's run 4): moved. Kind: built. Ground: `compile-ladder/plan-39/probes/ladder-after-run-4.md`, committed in `16f077ee03` (45 of 53, on `f7f7f7edc4`). This is the sort's omission. The ladder after climb batch 40's run 1 (`4908d9bb63`, branch `ladder-after-batch-40-run-1-2026-12-10`) is not on `main`, so "Runs." names it as the coordinator's step.
- PLAN.md:189 ("Work that can start now", climb batch 39b's judge-gate.3): rewritten. Kind: stale. Ground: the script's last change is now `554283d4cc` (run 1's splice), not `4fda056c14`. That splice changes only the manifests' `expectedMoves: []`, so the item is still not built.
- PLAN.md:44 (step 2's first paragraph): rewritten. Kind: built. It is cut to step 2's frame: its title and his word of 18:1x UTC on 2026-12-07, ending with a period. The rest, climb batch 39's target of seven rows, was built by that batch, which landed at `f7f7f7edc`. The old line is in PLAN-history, under the landing's heading and "Phase 4. The switch-over". Fix round, as check.md corrects it.

## Left for the coordinator, not done

RECORD.md's "Left for the coordinator" names no program for step 7's list and no change to a tool, the script or the manual. `TypecaseTypeOnlyElementWalk.fss`, which climb batch 37b's review owed, is on step 7's list (`suite-compiled.tsv:242`), so that item is done. The PLAN lines below each name an item that an earlier batch or review owes, and each is still not done:

- `explorations/coordinator/climb-batch-workflow.js`: a judge's ruled leavers into the gate's command. Climb batch 39b's record and review left it. PLAN, "Work that can start now", judge-gate.3. Last change `554283d4cc`, not this fix.
- `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh` (run by `tools/suite-compiled/run.sh`): link a program that imports a `Library` component outside the fourteen. Climb batch 39's record and review left it. PLAN, the same section, K.worker.5. Last change `98b3593c05`.
- `explorations/coordinator/tools/ledger.py`: `close` takes a `*JUTest.java` under `ProjectFortress/src` as a test. Climb batch 39c's record and review left it. PLAN, the same section, gather.1. Last change `7fb5e256db`.
- `explorations/coordinator/tools/mg-run.sh`: the probe's form, with each program timed against its own last run (P-30). This review left it (step 7, item 649), owed before run 2's commit stage. PLAN, "Runs." (C42). Last change `190640f2dc`.

## Set by the workflow, and other notes

- "Needed by" lines set by this landing: item 654, "no planned work; no rung takes R-1342's open half"; item 655, "no planned work"; item 656, "the checker rung that takes R-1432". Each is marked "(set by the landing workflow)".
- Kinds that owed.md marks as set by the workflow: items 654 and 655 are consequential. No item was moved to (a).
- Defaults that the record does not hold: none. All three new items say "No default on record", with the tree as landed.
- The costs that I wrote for items 654, 655 and 656 are not in the record. Each names only the change that each way makes. Item 656's (a) cost, "the walk test writes its static argument", is my reading. Check it.
- For the coordinator:
  - `BOOT.md` (C103) should name the record-landing as done, the skill update and run 2's amendment as due, and item 634 with item 103 for the curator.
  - Run 2's amendment (C95) makes `:51`'s list sentence the record's own lists; the next landing's routing then drops the routed sentence.
  - `HELD.md`: I did not read it.
