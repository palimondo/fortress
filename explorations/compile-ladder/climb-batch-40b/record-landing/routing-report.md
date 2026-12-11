<!-- The routing writer's report for climb batch 40b's record-landing: each change of owed.md for the routing writer, what was done to PLAN, PLAN-history, the review queue and the notes, and what is left for the coordinator. -->

# Routing report, climb batch 40b

Every line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under "Climb batch 40b's landing, 2026-12-11" and under the heading that it stood under. The section opens with the landed line: ``- **Climb batch 40b**, phase 4's 31st batch, landed 2026-12-11 at `f0dc7e8ab`; its review is `reviews/batch-40b-review.md`.`` The PLAN line numbers below are those at `9f5ddbc47`. `plan-moves.py` and `queue-check.py` were not run in this session, since its permissions refuse `python3`; I checked by hand that the 27 PLAN lines taken out or changed are the 27 lines appended to PLAN-history. The fix round moved 3 more: `:112`, `:129` and `:162`, under a note at the section's end. The walk line's fix changed only round 1's text, whose earlier form is already there.

## The changes of owed.md

- C62 | `PLAN.md:48` | moved to PLAN-history; the landed line written there, and a summary of the landing (the six rungs with their commits, the 40 rows closed, the 23 opened with 21 open, decision D built, so R-918's checker half and R-1427 wait on nothing) | ground: rows.md; the review's Part 4, step 2.
- C63 | `PLAN.md:12` ("Next.") | moved; rewritten: the batch after climb batch 40's two runs, not yet planned, its first walls R-1435, R-1436, R-1063 and R-1441 with the probes' fixes (F-491); its launch takes his go; the steps still owed from the review's "The steps due before the next launch" | ground: F-491; the review's Part 4 and steps due.
- C64 | `PLAN.md:10` ("The live thread.") | rewritten: climb batch 40b's gate, `f0dc7e8ab`, run 2, `compile-ladder/climb-batch-40b/gate/`; values unchanged | ground: F-53.
- C65 | `PLAN.md:9` ("Runs.") | rewritten: the walk check to climb batch 40's run 2; run 2's times 47, 42 and 33 s, 123 s, over P-30, a probe's JVM beside, review-queue item 657; the ladder's count on run 2's build owed by `climb-batch-40b/RECORD.md`; one sentence on F-491's compiled walls | ground: the gate's `summary.txt:180-185`; F-491.
- C66 | `PLAN.md:46` | rewritten: the R-1300 sentence and the sentence on C4's and the APL program's unsized arrays removed; the target stated not reached, F-491; the two runs landed, their lines in PLAN-history | ground: row 1300; F-58, F-487, F-491.
- C67 | `PLAN.md:53` | rewritten: R-1300 removed; one sentence points to F-491's walls under "Beside the steps" | ground: row 1300.
- C68 | `PLAN.md:55` (step 3) | rewritten: decision D landed by rung Z (`5c15ef575`; F-487) with `parseRow`; C4 no site, the APL program one (R-1441; F-58) | ground: F-58, F-487.
- C69 | `PLAN.md:82` ("The checker") | rewritten: the clauses of R-1372, R-1373, R-1374, R-1375's older clause, R-1378, R-1379, R-1380 with its two cases, R-1381 (the `idg` clause), R-1382, R-1391, R-1395's checker half, R-1396, R-1404, R-1411, R-1415, R-1416 and R-1428 removed; R-1441's clause traced (F-493, `r1441.patch`); R-1436's clause added from `:84`, with its cause in the checker and the probe's fix | ground: rows.md; row 1436's class.
- C70 | `PLAN.md:83` ("Walk") | rewritten: the clause of R-1399 and R-1400 (a folded quotient at a parameter of `RR64` and an `if` of `1` and `7/2`, both fixed by `6c678da92`) removed in the fix round; the clauses of R-1376 (with its review-routed.2), R-1384, R-1385, R-1386, R-1392, R-1405, R-1412, R-1413, R-1423, R-1424 and R-1429 removed; R-1367's 39b clause narrowed to its `opr` half, with its test's present name `XXXGenericArmOprWalk.fss`; R-1427's wait on item 634 replaced by "which no microGPT program declares since decision D sized their arrays (row 1427's notes)"; item 539's clause removed (built, `9c7b8e514`). Items 34 and 461 stay. R-1361 and R-1374 stay named as context only | ground: rows.md; gather.2; row 1427.
- C71 | `PLAN.md:84` ("The code generator") | rewritten: R-1300, R-1353, R-1357, R-1426, R-996's remaining orders and the whole array's printing (R-1434) removed; R-1430's clause: "unchanged by climb batch 40b's rung D, run after its fix of a whole array's printing (row 1430's notes)", its owed test kept; S.worker.3's table pointed to R-1460 and phase 6's line (F-456); R-1435's clause traced (F-490, R-1457, the probe's folder); R-1436's clause moved to `:82` | ground: rows 1430, 1435, 1436, 1457, 1460; F-456, F-490.
- C72 | `PLAN.md:85` ("The library") | rewritten: R-1424 as the reason removed; the vocabularies' size check in `DOT`, `×` and `/` removed (gather.2) | ground: row 1424; gather.2.
- C73 | `PLAN.md:86` ("Test edits") | rewritten: R-1431's clause removed | ground: row 1431.
- C74 | `PLAN.md:87` ("The specification") | rewritten: R-1417's clause removed | ground: row 1417; F-294.
- C76 | `PLAN.md:64` | rewritten: R-1063 traced, with the fix that skips `GrammarDecl` (F-492; `r1063.patch`), the APL program's first compiled wall (F-491) | ground: row 1063.
- C77 | `PLAN.md:97` | rewritten: "for climb batch 40b's rung D" removed; rung D found the fix not small, its settled fix on the code generator's line (D.worker.2, D.skeptic.2) | ground: RECORD.md, D.worker.2.
- C78 | `PLAN.md:105` (phase 5's opening) | rewritten: P-85 alone brings the array design back; decision D came first, by P-87, built by rung Z | ground: P-87; F-487.
- C79 | `PLAN.md:107` (C5) | rewritten: "C4 carries decision D's sizes (F-487)" | ground: F-487.
- C80 | `PLAN.md:108` (decision D) | rewritten to what remains: decided and built, C4 no site and the APL program one (R-1441), `parseRow` unsized and told to him (P-87); it still heads `:109` to `:115` | ground: F-58, F-487.
- C81 | `PLAN.md:109` (the exit's program) | rewritten: the APL program's one site under the checker (R-1441; F-58), and its first compiled wall R-1063 (F-491); the question stays open; the citation of the plan review's line 5 dropped, since it backed the old clause | ground: F-58, F-491.
- C82 | `PLAN.md:158` (item 103) | moved, with its heading line `:156`, which had no other item | ground: P-87; rung Z.
- C83 | `PLAN.md:126` | rewritten: `mul` gets its grain with the first compiled kernel (P-29; item 523, settled at the triage of 2026-12-08) | ground: `review-queue.md:520`.
- C84 | `PLAN.md:137` | rewritten: "review-queue item 524 (the queue's "Before microGPT runs fast"), with its default there" | ground: the queue's head.
- C88 | review-queue item 634, `:40` and `:152` to `:157` | rewritten to its open part, the array design: its head line, the body's last sentence (decision D answered and built, F-487, F-58), "Landed", the ways (item 103's two answers and decision D's parts removed), the cost (the wait of R-1427 and R-918 removed), "Home" (item 103 now in PLAN-history), "Needed by" | ground: P-87; rows 918, 1427.
- C89 | review-queue item 320, `:36` and `:181` | F-333 added: one clause on the head line, one sentence in the body, F-333 in "Home" | ground: F-333.
- C90 | review-queue item 522, `:387` | rewritten: "R-996 held it, fixed by climb batch 40b's rung D (`9c7b8e514`; F-354), which met his word of 15:07:33 UTC on 2026-12-09." | ground: row 996.
- C91 | review-queue item 422, `:497` | rewritten: "were R-1411, fixed by climb batch 40b's rung N (`3b3156b10`; F-325)." | ground: row 1411.
- C92 | review-queue item 651, `:804` | rewritten: "Built by climb batch 40b: the checker's half by rung N (R-1410, `3b3156b10`) and walk's acceptance of a matching whole list by rung W2 (R-1447, `6c678da92`)." | ground: rows 1410, 1447.
- C93 | new review-queue item 657 | filed as item 657, in (b), "How batches run" (now 2), and in the head under a new group, "Before the next landing's walk check"; the head's count 28 to 29 | ground: the review's Part 1, finding 1, and "The decision for you"; P-30.
- C95 | `coordinator/CLIMB-BATCH-40.md:1113` | a sentence added: the five entries FACTS no longer holds, and where each went | ground: `history:F-457`, `history:F-465`; gather.1.
- C96 | `coordinator/CLIMB-BATCH-40.md:599` and `:775` | a note added at each: no JUnit test of the place order existed before run 2; its tests are rung D's `NarrowingBridgeOrderJUTest` and `GenericFinderOrderJUTest` (`9c7b8e514e`), both present in the tree | ground: C.worker.4.
- C97 | `coordinator/CLIMB-BATCH-40.md:498` | a note added: the gather wrote those rows' clauses itself, by its manual | ground: the review's Part 1, finding 10.
- C98 | `compile-ladder/rung-checker-numerals-meeting/REPORT.md:105`, `:110`, `:119`, `:133` | a note added at each: not as landed; the skeptic reverted the fold form and the judge upheld the reversal, with `SKEPTIC.md`, section 6, and `JUDGE.md` | ground: N.judge.2; row 1375.

- C87 (fix round) | `PLAN.md:112` (array design) | rewritten: "with decisions A and B (decision D came first: P-87, rung Z)"; "the six forks of PLAN item 13" became "the forks of PLAN item 13"; the earlier line moved | ground: P-87; `check.md`, C87.
- C1 (fix round) | `PLAN.md:129` (unboxed arithmetic) | repointed: "(F-11)" became "(F-489, the compiled step's split)", since the split moved those figures to F-489; the earlier line moved | ground: `check.md`, C1.
- C55 (fix round) | `INDEX.md:798` | repointed: "F-494" became "R-1459", since F-494 is removed and its claims are R-1459's | ground: `check.md`, C55.

## Not in owed.md

- `PLAN.md:11` ("Landed.") | built | rewritten: "thirty-one batches, … to climb batch 40's run 2, climb batch 40b (`f0dc7e8ab`, 2026-12-11)" | ground: the landing at `f0dc7e8ab`; the brief's rule that the "Landed" bullet counts the batch.
- `PLAN.md:162` (item 13's head) | stale after fork 5's move | rewritten in the fix round: "six forks" became "the forks below"; the earlier line moved | ground: `check.md`, the routing writer's item 13.

- `PLAN.md:165` (item 13's fork 5, "The model's sized types (decision D) ... Review-queue item 37.") | answered | moved to PLAN-history: P-87 answered decision D and rung Z built it (`5c15ef575`; F-487).
- `PLAN.md:156` (the heading line "Before C4 and the APL program compile (phase 5), raised by climb batch 40's rung M") | built | moved with item 103, its only item.
- `PLAN.md:355` (the opening of "Climb batch 40, listed for his review") | answered | rewritten: it said that rung M's ask is item 634, "PLAN item 103, under "Pavol's answers""; now item 103 is answered by P-87, built by rung Z, its line in PLAN-history, and item 634's array design part stays open.
- `PLAN.md:188` (climb batch 39b's judge-gate.3) | stale | rewritten: "the script's last change is `0f595ad34f`, climb batch 40's run 2 spliced", in place of `554283d4cc`. `git log` shows `f3d5bfd10f`, `7190e97f95` and `0f595ad34f` since; none adds a judge's leavers to `expectedMoves`. The item is still not built.
- `PLAN.md` "Work that can start now" | left for the coordinator | a new line after `:190`: climb batch 40b's review.1, a rung that changes the compiled checker, or the gather, runs step 7's listed programs under the one library, and a promoted listed `XXX` program is declared in `expectedMoves`. Not built: the rung brief's step 10 (`climb-batch-workflow.js:811`) runs only the programs that the list does not hold.
- Review-queue item 37, `:34` and `:174` to `:175` | answered | the head line and the body now say that decision D is answered (P-87) and built by rung Z (`5c15ef575`; F-487); "Landed" says the same; the element width and decision A stay open.


## Left for the coordinator, not done

- `coordinator/climb-batch-workflow.js` and its manual | a rung that changes the compiled checker, or the gather, runs step 7's listed programs; a promoted listed `XXX` program goes into `expectedMoves` | climb batch 40b's record (review.1, "Left for the coordinator") and its review (process finding 3) | PLAN, "Work that can start now", the new last line.
- `coordinator/climb-batch-workflow.js` | a judge's ruled leavers reach the gate's `expectedMoves` | climb batch 39b's judge-gate.3 | `PLAN.md:188`.
- `compile-ladder/repair-r1-atomic-static/run-subset.sh` | the driver links a program that imports a `Library` component outside the fourteen; last change `98b3593c05` | climb batch 39's K.worker.5 | `PLAN.md:189`.
- `coordinator/tools/ledger.py` | `close` takes a `*JUTest.java` under `ProjectFortress/src` as a test; last change `7fb5e256db` | climb batch 39c's gather.1 | `PLAN.md:190`.

`tests/TypecaseTypeOnlyElementWalk.fss`, owed by climb batch 37b's review, is on step 7's list now (`suite-compiled.tsv:254`). The older lines of "Work that can start now" (`:172` to `:187`) state no "not built" status that the tree can check, and I did not check them one by one.

## For the coordinator

- "Needed by" that I set: item 657, "the next landing's commit stage, which runs the walk check"; item 634, "microGPT compiles: the array design (PLAN, phase 5, the array design's line)". Each is marked "(set by the landing workflow)".
- The kinds that owed.md marks as set by the workflow: C93's "Needed by", which I used as written.
- Moved to (a): none. Items 522, 422 and 651 were in (a) already; each now cites its fixing commit.
- Defaults not on record: none. Item 657's default, (a), is the review's recommendation and the landed state. Item 634 keeps "No default on record".
- The boot note (`BOOT.md`) needs PLAN's new "Next." and the review's steps 2 to 7 (C125). The held list needs nothing (C126).
- Climb batch 40's run-1 ladder count, owed by run 1's record, has no line that says whether it ran. I wrote the count owed on run 2's build, as run 2's record asks.
- The paragraph and the bullets of phase 4 that moved stand in PLAN-history one after another, without the blank lines that separated them in PLAN, since this session could not split the copy.
