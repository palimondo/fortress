<!-- The routing writer's report for climb batch 39c's record landing: each change of owed.md for the writer `routing`, what was done in PLAN, PLAN-history, the review queue and INDEX, and what is left for the coordinator. -->

# The routing of climb batch 39c

The landing is `5591d372a`, dated 2026-12-09. Each old line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under the new section "Climb batch 39c's landing, 2026-12-09", under the heading that it stood under. That section opens with the landed line: "- **Climb batch 39c**, phase 4's 28th batch, landed 2026-12-09 at `5591d372a`; its review is `reviews/batch-39c-review.md`." The ordinal follows climb batch 39b's "27th".

I could not run `plan-moves.py`, `queue-check.py` or `check-index.sh`: the session refused each Python run for want of approval. I checked by `git diff` that each line taken out of PLAN stands in the new history section.

## The changes

- C59, PLAN.md:48: moved. The batch's own line went to PLAN-history. Its landed line is in PLAN-history only. Its open part, R-996's byte order, is on the code generator's line (C76). Ground: the review, Part 4.
- C60, PLAN.md:12, "Next.": rewritten. Run 4, climb batch 39d, rungs E, C, H and A, under his standing go of 22:5x UTC on 2026-12-08; before its launch, the steps of `reviews/batch-39c-review.md`, "The steps due before run 4's launch". Where R-996's byte order runs is named as rung E "by the review's reading of his word", since C103 leaves that choice to the coordinator. Fix round: "R-996's row rewritten and" is cut, since this landing rewrites the row; the step now reads "the two walk rows filed after their runs on `/home/user/fortress-base39d`".
- C61, PLAN.md:9, "Runs.": rewritten. "to climb batch 39's run 3"; "as at the landings of runs 2 and 3"; "After run 2, 45 of the ladder's 53 programs ran compiled as written (`compile-ladder/plan-39/probes/ladder-after-run-2.md`, on `2f1b01c2d1`); its count on run 3's landed build is the coordinator's step after the landing (`compile-ladder/climb-batch-39c/RECORD.md`, ...)". The count 45 of 53 is checked against that file, line 5. Fix round: the commit is now `2f1b01c2d1`, the tree that the ladder ran on, in place of `975dd9eb8b`, the commit that wrote the note.
- C62, PLAN.md:10, "The live thread.": rewritten. "At the last landed gate, climb batch 39c's (`5591d372a`, run 3 of ...)", with `compile-ladder/climb-batch-39c/gate/` and `reviews/batch-39c-review.md`.
- C63, PLAN.md:11, "Landed.": rewritten. "twenty-eight batches ... to climb batch 39's run 3, climb batch 39c (`5591d372a`, 2026-12-09)".
- C64, PLAN.md:46: rewritten to its open part: "After the landing of run 3, the ladder runs again on the landed build (launched in `/home/user/fortress-ladder39d`), and its new count and walls, reported to him, show how far the batch reached ... step 3)". His words of 19:4x and 19:5x UTC stay.
- C65, PLAN.md:53: rewritten. R-1280's clause cut; the line keeps R-1279, R-1161 and R-995.
- C66, PLAN.md:77, Q-walk: rewritten. "walk's `ZZ64` for a size of 2^31 or more read as a value, which R-387 holds too, where the triage's answer to review-queue items 34 and 461 gives a `ZZ32` that raises `IntegerOverflow`".
- C67, PLAN.md:83: moved. R-1329 closed by `1232ddc85`.
- C68, PLAN.md:84: moved. R-641 closed by `1232ddc85`; R-985 and R-952 by `b8b4a41d3`. Its last sentence, a local that a task captures, is item 510's fix, which line 86, the triage's fixes, holds.
- C70, PLAN.md:87: moved. R-1130 closed at `229ff3c18`.
- C71, PLAN.md:88: moved. `ExclusionOracle` deleted by rung O, `1821603602`.
- C72, PLAN.md:89: moved. R-1314 closed by `e3c1f5413`, R-871 by `182160360`.
- C73, PLAN.md:90: moved. R-1359 closed by `e3c1f5413`.
- C74, PLAN.md:91, "The checker": rewritten. After R-1382's clause: "before that repair, the test's comment line names R-1382 and the Meet Rule for Dotted Methods, and a JUnit test of `byPlace` and `PLACE_ORDER` (`.../CodeGen.java:1288-1306`) over candidates made in the test outlives R-1382's fix (`reviews/batch-39c-review.md`, Part 1, finding 2)". The citation is checked: `byPlace` and `PLACE_ORDER` stand at `CodeGen.java:1288-1295`.
- C75, PLAN.md:92, "Walk": rewritten. The clause of climb batch 39's gather on R-1358 is cut; R-1358 closed by `e3c1f5413`. The `LOOK` reason, items 34 and 461 in (a), stays: the line names them as the triage's settled answers, which is right.
- C76, PLAN.md:93, "The code generator": rewritten. A clause added: R-996's byte order, run 4's rung E at its amendment at his word of 15:07:33 UTC on 2026-12-09, else this line's batch; `OverloadSet.split`'s order by `TopSort.prioritized` with a comparator (`OverloadSet.java:392-402`, `:466`, read in the code), its test failing on the base under one of the two hash modes, and its comparison over the one library's components and the prelude.
- C77, PLAN.md:92, "Walk": rewritten. A clause added for climb batch 40's walk rung: T's two probes, `ReadSet(ReadSet)` copying nothing (F-466) and an aborted transaction that runs on through its uncaptured locals (F-467), each with its probe and its row filed with its test.
- C78, PLAN.md:94, "The library": rewritten. judge-gate.1's clause is cut: built by rung D, `1232ddc85`. R-1383's clause stays.
- C80, PLAN.md:134, phase 6: rewritten to its open part: "The transaction checks that stay around mutable variables, at a captured local, a top-level variable and a `var` field (F-374; F-460 for a local that nothing captures): their share on microGPT's path, measured when that path is timed (`perf-probes/transactions/REPORT.md`, about 1 to 2 ns a check)." The step that left, the role of the transactional memory described to him first, is done: the role was described to him in `reviews/transaction-checks-ways-2026-11-17.md`, section 7, before his answer to item 635 on 2026-12-08 at 09:0x and 09:3x UTC.
- C81, PLAN.md:141, phase 6: rewritten. The grain's citation is now "(`Library/RangeInternals.fss:20`, `:1348`, `:1365`)", checked in the file.
- C82, PLAN.md:224: moved. Item 9 settled; R-786 closed by `182160360`.
- C83, PLAN.md:260: moved. P-157 settles the checker's half; rung V fixed walk's refusal (`e3c1f5413`). The heading "Climb batch 15, listed for his review" keeps its three other lines.
- C84, PLAN.md:287: moved, with the blank line before it. R-786 closed; `compiler_tests/ExclusionExcludingBoundsBox` asserts the pair valid. The heading "Climb batch 19, listed for his review" keeps review-routed.1.
- C85, PLAN.md:312-316: moved. The heading "Climb batch 24, listed for his review", its opening and review-routed.3 left as one block. R-871 closed by `182160360`.
- C86, PLAN.md:370-373: moved. The heading "Climb batch 39c, listed for his review", its opening and its one ask left. This also clears the `DONE` line at PLAN.md:373. The ask's text is in review-queue item 539 (C89). Fix round: since item 539 is open again and R-1387 is open, the walk line of "Beside the steps" (PLAN.md:86) gains a clause that points to the item: "Climb batch 39c's rung V adds: R-1387, a rank-3 array literal's horizontal elements on index 1 under walk, after his answer to review-queue item 539 (which index is horizontal at rank 3; default: the triage's answer, the last index, which `tests/XXXRankThreeLiteralOrderWalk.fss` holds)." The queue head's group for climb batch 40's walk rung now names a PLAN line that holds the item.
- C87, PLAN.md, "Work that can start now, with no decision": a new line after climb batch 39's K.worker.5 line: climb batch 39c's gather.1, for `coordinator/tools/ledger.py`, the tool to take a `*JUTest.java` under `ProjectFortress/src` as a test. "Not built: the tool's last change is `7fb5e256db`."
- C89, review-queue item 539: moved from (a), "Settled at the triage of 2026-12-08", into (b), "Sizes and arrays", with V's evidence. The number is kept, since the review asks for item 539's evidence on item 539 itself. Default: the triage's answer, as landed. Needed by: climb batch 40's walk rung, as the review states it. The settled half of the item, R-323's rewrite, is kept in the item's text. The counts changed: "Sizes and arrays (8)", "Settled at the triage of 2026-12-08 (75)", the head "26 open items", and a new group "Before climb batch 40's walk rung" with one line for item 539.
- C90, review-queue item 649: "Needed by" moved to climb batch 39d's commit stage, still marked "(set by the landing workflow)", with one sentence on what happened: "Climb batch 39c's commit stage ran it at the default, the three programs at once in about 55 s." The head's group is now "Before climb batch 39d's commit stage". The item stays open.

The `DONE` and `LOOK` lines of `plan.md`: the one `DONE` line, PLAN.md:373, is moved (C86). Each `LOOK` line is moved or rewritten as C67, C68, C70, C72, C73, C75, C80, C82, C83, C84 and C85 give.

INDEX: `checks.md` names no note without a line, and no citation of PLAN by line number in the record's own files. No INDEX line is changed.

## Not in owed.md

- PLAN.md:48, phase 4's step 2: a new line for climb batch 39d, the batch that is planned but has not landed, in the planned form: "- **Climb batch 39d**, run 4 of `coordinator/CLIMB-BATCH-39.md`, rungs E, C, H and A on run 3's landed tree, on his go of 22:5x UTC on 2026-12-08 for all of climb batch 39's runs: E, ...; C, ...; H, ...; A, the specification." Kind: stale (the phase plans no next batch once C59 moves the landed one). Ground: the routing's rule that the next run keeps or gets its own line, which `update.py` reads as the next batch; the rungs' subjects come from `coordinator/CLIMB-BATCH-39.md:616` and `:725-728`. It stands in the place of the old line 48, so the old line's move and this line are one change in the diff.
- PLAN.md:187, "Work that can start now", climb batch 39b's judge-gate.3: rewritten. Kind: stale. Ground: `git log -- explorations/coordinator/climb-batch-workflow.js` gives `229ff3c188`, run 3's block spliced, as the script's last change, and the splice moved the cited lines: `const expectedMoves` stands at `:2344`, `const suiteCommand` at `:1275`. New text: "(`coordinator/climb-batch-workflow.js:2344`, `:1275-1276`) ... Not built: the script's last change is `229ff3c188`, run 3's block spliced." The old line is in PLAN-history under "Work that can start now, with no decision". The checker found this omission (check.md, "The sort's omission").

## Left for the coordinator, not done

- `explorations/coordinator/tools/ledger.py`: `ledger.py close` to take a unit-test class under `ProjectFortress/src` as its `--test`. Left by climb batch 39c's record (gather.1) and its review (Part 1, finding 6). PLAN line: "Work that can start now, with no decision", "Climb batch 39c's gather.1" (new, C87). The tool's last change is `7fb5e256db`, before the batch.
- `explorations/coordinator/climb-batch-workflow.js`: judge-gate.3, a judge's ruled leavers taken into `expectedMoves`. Left by climb batch 39b's gate judge and its review (Part 2, process finding 2). PLAN line: "Work that can start now", "Climb batch 39b's judge-gate.3". The script's only commit since its PLAN line was written is `229ff3c188`, run 3's block spliced, which builds nothing of it. The fix round brought the line's citations and its "last change" in line (see "Not in owed.md").
- `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh`, the compiled suite's driver: link a program that imports a `Library` component outside the fourteen. Left by climb batch 39's record (K.worker.5, K.skeptic.6) and its review (Part 1, finding 5). PLAN line: "Work that can start now", "Climb batch 39's K.worker.5 and K.skeptic.6". The driver's last change is still `98b3593c05`.

Checked and done: `tests/TypecaseTypeOnlyElementWalk.fss`, owed back on step 7's list by climb batch 37b's review, stands on `explorations/compile-ladder/gate/suite-compiled.tsv:226`; no PLAN line names it. `tests/Array2SliceAtNonzeroBase.fss` stands on the list too (`:19`), as judge-gate.1 asked.

## What I set, and what is for the coordinator

- "Needed by" set: item 649's, "climb batch 39d's commit stage", marked "(set by the landing workflow)" as before. Item 539's "Needed by" is the review's, as stated.
- Kinds that owed.md marks as set by the workflow: none.
- Items moved to (a): none. Item 539 moved the other way, from (a) into (b).
- Defaults that the record does not hold: none. Item 539's default is the triage's answer, which R-1387 and `tests/XXXRankThreeLiteralOrderWalk.fss` hold.
- For the coordinator:
  - BOOT.md (C127): "## Now: run 3 (39c), rungs D, O, T, V, running" and "After run 3 lands: ..." are stale; run 2's landing leftovers live only in the check-in file.
  - Where R-996's byte order runs (C103) is the coordinator's to take at run 4's amendment. PLAN's code-generator line holds rung E, else that line's batch, so the line stays true either way.
  - The queue head's new group "Before climb batch 40's walk rung" sits after the group for climb batch 39d's commit stage. That is the order of the work, not the order of PLAN's text, where "Beside the steps" comes after step 4.
  - HELD.md: no change.
  - `record.py check` reports that FACTS-history's provenance of F-342 and F-408 names the queue heading "Settled at the triage of 2026-12-08 (76)", which is now "(75)" since item 539 left it. FACTS-history is not a home of the routing; I left it.
