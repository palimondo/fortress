<!-- The routing writer's report for climb batch 42's run 1: each change of owed.md that the routing writer made to PLAN, PLAN-history, the review queue, rungs.csv and the dispatch suite's design, the changes that the sort missed, the items left for the coordinator that are not done, and the Needed-by lines, answers and changes for the coordinator. -->

# The routing of climb batch 42's run 1

Line numbers are PLAN.md's and review-queue.md's at `bde02a523`, before any change. Every PLAN line that left or changed stands word for word in `PLAN-history.md`, under "## Climb batch 42's landing, 2026-12-18" and the heading that it stood under. That section opens with the batch's line in the landed form: ``- **Climb batch 42**, phase 6's first batch, landed 2026-12-18 at `a2c2e06c74`; its review is `reviews/batch-42-review.md`.`` The batch's line stood under phase 6, and no earlier batch has a landed line under phase 6, so the ordinal is "first".

## The changes of owed.md

- C80 to C85 | PLAN-history, the landing section, bullet "The points landed with their defaults" | written: A.reserved.1, Z.reserved.1, T.reserved.1, E.reserved.1, W1.reserved.1 and W1.reserved.2, each with its default; none consequential | RECORD, "Points to report".
- C86 | PLAN.md:9 ("Runs.") | rewritten: the walk check to climb batch 42's run 1; 30, 24 and 21 s, 75 s in all, on a 2.10 GHz host; the same-host ratios 0.92, 0.91 and 1.00; the compiled check 51, 40 and 45 s, 136 s in all | `gate/summary.txt`; the review, section 6.
- C88 | PLAN.md:11 ("The live thread.") | rewritten: batch 42 runs in runs, run 1 landed, run 2 (42b) next; M1 and M2 in run 2; "At the last landed gate, climb batch 42's (`a2c2e06c74`, run 1 of `coordinator/CLIMB-BATCH-42.md`)", distance 0, count 0 | F-53; the review, Part 4.
- C89 | PLAN.md:12 ("Landed.") | rewritten: "then, under phase 6, climb batch 42's run 1 (`a2c2e06c74`, 2026-12-18), its rungs of phases 4 and 6" | git log; the review's title.
- C90 | PLAN.md:13 ("Next.") | rewritten: run 2, climb batch 42b, with its rungs; before its launch the base build `/home/user/fortress-base42b`, the test-first words for his sight, the skill writer's changes, item 694 | RECORD, "Left for the coordinator"; the review, Part 4 and the list for run 2.
- C92 | PLAN.md:87 (the checker's line) | rewritten: "R-1093, R-1071 and R-1072"; the R-1440 clause (C.skeptic.7) cut | R-1073 and R-1440 closed (`fa207e48dd`).
- C93 | PLAN.md:87 | rewritten: R-1555's clause added at the line's end, beside R-398, R-499 and R-1048, settled by `Specification/advanced/overloading.tex:644-653` and P-180 (read: the text names the positional rule a restriction of the compiled implementation) | the review, finding 4; the ledger's row 1555.
- C95 | PLAN.md:88 (walk's line) | rewritten: "R-1313, a dotted generic method's own trait constraint unread at a call" | R-1313's note.
- C96 | PLAN.md:162 (rung F) | moved | built by rung F, `ac1974640d`.
- C97 | PLAN.md:166 (rung H) | moved | built by rung H, `6676e8b210`.
- C98 | PLAN.md:167 (rungs E, T, L) | moved | built, `ab29419b13`, `1b3d62b267`, `88376828fb`.
- C99 | PLAN.md:168 (G and D) | rewritten to G alone: "- **G**, a getter beside an inherited method refused (R-1494). Depends on: none. Section: current." | D landed, `e88e7ecd00`.
- C100 | PLAN.md:169 (rung U) | moved | built by rung U, `de341d88bc`.
- C101 | PLAN.md:170 (W1 and W2) | rewritten to W2: "- **W2**, walk's choice at a call (R-1309, R-1508), with R-1550 (phase 4, walk's line). Depends on: none. Section: current." | W1 landed, `5456aba7eb`; `VarDotInherit` filed and closed as R-1525.
- C102 | PLAN.md:171 (Q) | rewritten: "- **Q**, an ambiguous read refused (R-1491). Depends on: none. Section: current." | R-1113 closed by rung C; Q's section in `CLIMB-BATCH-42.md:387` now names R-1491 alone.
- C103 | PLAN.md:172 (rung A) | moved | built by rung A, `cab4f642ec`; A2's rows already on PLAN.md:87.
- C104 | PLAN.md:178 (rung C) | moved | built by rung C, `0b73ed09d9`.
- C105 | PLAN.md:179 (DR-2) | rewritten: "Depends on: C, which run 1 landed." | C landed in run 1.
- C106 | PLAN.md:180 (the size conditions' Step 1) | moved | built by rung Z, `5ef54866ad`; items 682 and 683 stay open (C127, C128).
- C107 | PLAN.md:202 (suite L1) | moved | built by rung U.
- C108 | PLAN.md:264 (the test-first prompts) | rewritten: "The changed prompt words are drafted (`coordinator/process-engineering/script-test-first-2026-12-18.md`, `481fe14d7a`), and the curator sees the exact words before the script changes and before batch 42's run 2 is spliced (his word ..., held ...)." | the draft is on `main`; his hold stands.
- C109 | PLAN.md:265 (his rule of order and the week's review) | moved | done before the launch; the rule is P-33.
- C110 | PLAN.md:266 (sources checks) | rewritten: the opening "before the planner's update" and the finished checks (R-1486, L1, `SETTLED.md` for R-1491 and R-1113) cut; the owed checks kept | the planner's update ran; R-1113 closed.
- C111 | PLAN.md:267 (the skeptic's drift check) | moved | every skeptic of run 1 wrote one (the review, process finding 2).
- C112 | PLAN.md:268 (owed to the record) | rewritten: the draft row `VarDotInherit` cut; "before batch 42's landing" cut; the append's tool change kept | `VarDotInherit` filed as R-1525 and closed; the rows of batch 42 appended by hand (C122).
- C113 | PLAN.md:269 (the Fable read of the final plan) | moved | done, `coordinator/climb-batch-42-review-2026-12-18.md`.
- C114 | PLAN.md:270 (his go) | rewritten: his two goes, the second read by the coordinator as covering the later runs (`CLIMB-BATCH-42.md`, "The go"); item 694 "meets run 2's launch again" | the review, finding 3.
- C115 | PLAN.md:271 (the probe patches before the launch) | moved | A's and F's patches landed whole.
- C116 | PLAN.md:272 (the skills before the launch) | rewritten to "The page of skill drafts ...": "Done: both skills updated" and the sentence on item 693 cut; the owed page changes kept | item 693 answered; the skills updated.
- C117 | PLAN.md:274 (the value-types overview) | rewritten: the clause on type aliases as rung A cut; "the moved citations (F-502's ...)" cut | built by rung A; F-502's citation moved by the gather.
- C118 | PLAN.md:275 (the dispatch suite) | rewritten: "Climb batch 42's run 2 takes its W2, its C5 as Q and its cases A13 to A15 as K1's guard (`CLIMB-BATCH-42.md`, fork X17)." | U and W1 landed.
- C119 | PLAN.md:324 (item 18's other candidates) | rewritten: R-444 cut from the open list | R-444 closed by rung W1.
- C120 | PLAN-history, the landing section | written: the batch's landed line, then "Landed:" (eleven rungs with their commits, 23 rows closed by number, 20 opened, the gate's red program and its repair); PLAN.md:129, the batch's line, moved, and a line for run 2 written in its place: "- **Climb batch 42b**, run 2 of `coordinator/CLIMB-BATCH-42.md`, on run 1's landed tree: K1, Q, G, S, B, W2, M1 and M2, ...; on his go of about 15:1x UTC on 2026-12-18, which the coordinator reads as covering the later runs ..." (not in the landed form, so `update.py` reads it as the next batch, run 2 of batch 42) | the review, finding 6 and Part 4; RECORD, "Left for the coordinator".
- C122 | `process-engineering/record-growth/rungs.csv` | eleven rows appended, `batch 42,a2c2e06c7,2026-12-18 23:37:58Z`: H 4, A 6, C 4, Z 6, F 6, D 4, L 4, T 4, E 4, U 4, W1 4, each with a short label | RECORD, "Left for the coordinator"; the landing commit's time from `git log`.
- C123 | review-queue item 693 | moved to (a), "Answered by a decision of his" (128 to 129); its text cut from (b), "How batches run" (4 to 3) | his "Option 2" of about 15:1x UTC on 2026-12-18; P-102's block of 15:12Z.
- C124 | the queue's head | rewritten: 64 to 63 open items; the groups "Before climb batch 42's launch" and "Before the rung of the size conditions' Step 1" gone; new groups "Before the amendment of climb batch 42's run 2" (3), its prelude-deletion twin (9), "Before the launch of climb batch 42's run 2" (1); "Before the word rung" 8 to 10; "No planned work" 17 to 18 | the review, finding 5.
- C125 | item 694 | its head line moved to "Before the launch of climb batch 42's run 2"; "Needed by: the launch of climb batch 42's run 2, which meets it again (the review, Part 1, finding 3, and the list for run 2, item 2)" | searched by the sorter: no answer in POSITIONS or INDEX; the "Needed by" is the review's own.
- C126 | items 685, 689, 690, 663 to 669 and 319 | each "Needed by" changed from the planner's update to the amendment of climb batch 42's run 2, marked "(set by the landing workflow)"; the two head groups renamed | the planner's update ran (`fc1b8cb8f4`). Item 692's "Needed by" names no planner's update and stays.
- C127 | item 682 | rewritten: "Landed: on `main` by rung Z of climb batch 42's run 1 (`5ef54866ad`; F-547)"; home gains F-547, the moved PLAN line's pointer cut; "Needed by: the word rung, ... (set by the landing workflow)"; its head line moved under "Before the word rung" | rung Z landed the default.
- C128 | item 683 | as C127; "Needed by: the word rung, whose `2^(2^b)` and `2^(b-1)` the default parses (set by the landing workflow)" | as C127.
- C129 | item 701 | rewritten: "Landed: the patch's `java.lang.Error`, on `main` by rung Z ..."; its cost adds `compiler_tests/NatArithBeyondRun.test:5-8`; home gains F-547, and R-675 named closed (`5ef54866ad`); "Needed by: no planned work; a later rung changes the landed default at his word (set by the landing workflow)"; its head line moved under "No planned work" | as C127; the review, Part 1.
- C130 | item 37 (`:319`) | rewritten: "5d the width named once by a type alias (F-549);" | aliases built.
- C131 | item 420 (`:655`) | rewritten: "R-1113, closed by climb batch 42's rung C (`0b73ed09d9`), which deleted `smaller`." | R-1113 closed.
- C132 | item 101 (`:878`) | rewritten: "R-675, closed by climb batch 42's rung Z (`5ef54866ad`): the loader refuses such a size (F-140)." | R-675 closed.
- C172 | `reviews/dispatch-edge-suite-2026-12-17.md:30` | sentence added: "This order holds across names only: within one name's overload set, walk's own order decides which pair it refuses first (`ProjectFortress/tests/OprParamOverloadRefused.test:2`; F-559)." | U.worker.1, U.skeptic.1.
- C173 | the same, `:216` (O3) | sentence added to its last cell: the table's words are for `+`; on `OTIMES` the object form stops in the code generator (R-1548) and the trait form gives the `ClassCastException` (`OprParamOwnMethodTrait.fss`) | U.worker.4, U.skeptic.4.
- C174 | the same, `:324` (V6) | walk's column rewritten: "refused, 'fails because of ambiguity in overlapping rest (...) parameters', the team's check for a pair with a varargs parameter" | rung U's `REPORT.md`, "V6's walk words".
- C87, C91, C94, C121, C133 | left, weight none, as the sort gives.
- C116, fix round | PLAN.md:260 | line break restored: the rewrite of PLAN.md:272 had glued PLAN.md:273 ("- A Fable 5.1 review of the conversation ...") to its end; that line stands alone again, word for word as at `bde02a523` | `check.md`, C116; `mech-1.md`, `plan-moves.py` FAIL on PLAN.md:273.
- C41, fix round | review-queue item 685, its Home | F-547 added, since F-547 now marks Step 4's choice "the curator's to decide" | `check.md`, C41, coverage.

## Not in owed.md

- PLAN.md:224 ("The machinery, between runs") | kind: built | weight: low | ground: its "before batch 42's launch, the skeptic's standing drift check" is C111's line, built; its "before its landing, the record-landing's append to `rungs.csv`" was the landing's own step (C122) | rewritten: "... made when no batch is being spliced or launched, the record-landing's own append to `rungs.csv` among them ("Work that can start now")."
- PLAN.md:280 (climb batch 17's review, finding 7) | kind: built | weight: low | ground: `ProjectFortress/tests/XXXExpectedTypeFixRungT.fss` no longer exists; `0bd4e6a5ba` renamed it `ExpectedTypeFixMethodField.fss`, whose first line is a description, not a record pointer | moved.
- PLAN, "Work that can start now", a new line after climb batch 41's gather.1 | kind: left for the coordinator | weight: low | ground: RECORD, "Left for the coordinator", W1.worker.2 and W1.skeptic.3: the batch script's `STAGE_BLIND` (`climb-batch-workflow.js:1080-1081`) names no library file of walk's that neither stage reads, such as `Library/PureList.fss` (checked: `tools/checker-count/run.sh:77` targets `FortressLibrary.fss`, and `tools/distance/run.sh:87-90` lists the fourteen components without `PureList.fss`); PLAN had no line | written.

## Left for the coordinator, not done

Each was checked against the worktree; for the manual's rules I searched the manual and the script for the rule's words and found none.

- `tools/record-landing/record-landing.js` | the append of each landed rung to `rungs.csv` (the file has no `rungs.csv`; this landing's rows were written by hand) | the week's review, `w4.md`, W4-5 | PLAN, "Work that can start now", "Owed to the record ...".
- `climb-batch-workflow.js`, `STAGE_BLIND` | walk's library files that no stage reads | climb batch 42's record, W1.worker.2 | the new line above.
- `climb-batch-workflow.js` | the worker and skeptic prompts brought in line with P-102 as restated; held until he sees the draft (`481fe14d7a`) | climb batch 42's review, finding 2 | PLAN, "The batch script's worker and skeptic prompts ...".
- `climb-batch-workflow.js`, `STAGE_BLIND` | `interpreter/env/` and `interpreter/Driver.java` (not in the list at `:1080-1081`) | climb batch 12's review, finding 8 | PLAN, "Climb batch 12's review, finding 8 and measure 5".
- `compile-ladder/rung-flat-tower/machine.sh:9` | the `# machine` line still prints the shell's `FORTRESS_THREADS` | climb batch 11's review, finding 8 | its PLAN line.
- `climb-batch-workflow.md`, "Gather" | climb batch 16's finding 2; climb batch 20's findings 9, 14 and 15; climb batch 21's findings 2 and 3; climb batch 21b's finding 6; climb batch 22c's findings 2, 5 and 11; climb batch 41's C.worker.4 and gather.1 | each review or record named on its line | their PLAN lines under "Work that can start now".
- `tools/batch-measures.py:52` | `LIBRARY_SEG` still reads `fortress compile \S*CompilerLibrary` | climb batch 21's finding 10 and 21b's finding 8 | its PLAN line.
- `compile-ladder/plan-31/probes/planner/codegen-measure.sh` | still present, not retired | climb batch 34b's process finding 4 | its PLAN line.
- `climb-batch-workflow.js` | a judge's ruled leavers into `expectedMoves` (no such code) | climb batch 39b's judge-gate.3 | its PLAN line.
- `compile-ladder/repair-r1-atomic-static/run-subset.sh` | the link of a program that imports a `Library` component outside the fourteen | climb batch 39's K.worker.5 | its PLAN line.
- `tools/ledger.py:542` | still refuses a `*JUTest.java` as a `--test` | climb batch 39c's gather.1 | its PLAN line.
- the script's standing briefs and the manual | step 7's listed programs for a rung that changes the compiled checker | climb batch 40b's review.1 | its PLAN line.
- `merged-tests/junit.sh` | `caches-one` not cleared | climb batch 41's A.worker.2 | its PLAN line.

Done: `tests/TypecaseTypeOnlyElementWalk.fss` is on step 7's list (`gate/suite-compiled.tsv:286`); no PLAN line names it.

## Needed by, answers, defaults and changes for the coordinator

- "Needed by" lines set by this workflow: items 682 and 683, the word rung; item 701, no planned work; items 685, 689, 690, 663 to 669 and 319, the amendment of climb batch 42's run 2. Item 694's is the review's own.
- Kinds that owed.md marks as set by the workflow: C126's run-2 amendment, C127's and C128's word rung, C129's no planned work. Each is marked "(set by the landing workflow)" in the queue, for the coordinator to confirm.
- Moved to (a): item 693, by his "Option 2" of about 15:1x UTC on 2026-12-18 on that item's own question; P-102's block of 15:12Z holds it.
- Defaults the record does not hold: none written. Item 694 keeps "No default on record".
- For the coordinator:
  - `BOOT.md:13` says run 1 is launching; it has landed at `a2c2e06c74` (C153).
  - `HELD.md:92` cites PLAN.md:141, which still reads "The step's other costs, and what follows the representation program:" after this routing, since no line above it was added or removed (C154).
  - `HELD.md:32` keeps the test-first hold; the draft is on `main` at `481fe14d7a` (C152).
  - The review's process findings for the script and the coordinator's practice (C157 to C167, C175, C176, C180) have no PLAN line by the sort; C180, `ant testOneLibrary` beside `ant testQuick` for run 2's checker rungs, goes into the amendment for run 2.
  - The new PLAN line for run 2 and "Next." read his go of about 15:1x UTC as covering the later runs. That is the coordinator's reading, as `CLIMB-BATCH-42.md`, "The go", states it, and not his word.
  - I could not run `plan-moves.py`, `queue-check.py` or `check-index.sh`: this session may not run Python or the check scripts. Instead I checked by hand. PLAN lost 33 lines, and the history section holds those 33, each copied from PLAN at `bde02a523` with `sed`. The queue's open items sum to 63 across the head's groups, and "How batches run" holds three items. The checker's run of `checks.sh` will show any miss. Round 1 found one: the glued line, fixed in the fix round. After the fix, PLAN holds PLAN.md:273 of `bde02a523` once, whole, checked with `grep -F -x`.
  - `mech-1.md`'s two LOOK lines, PLAN.md:82 and :88, stay, by C91 and C94: they name items 34 and 461 by their answer.
