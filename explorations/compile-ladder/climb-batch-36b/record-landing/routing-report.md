<!-- The routing writer's report for climb batch 36b's record-landing: each routing change of owed.md, the file and line it touched, what was done and its ground. -->

# The routing of climb batch 36b

Line numbers are those of the worktree before the edit (`dcd3f310e`), unless the line says "now".

## The changes

- C38 | `PLAN.md:9`, "Runs." | rewritten: the walk check's span reaches climb batch 36b; a new sentence names `OneLibraryRunGenericAsString`, `OneLibraryRunHelperRaiseSingleton` and `OneLibraryAsRR64Getter` (F-410, F-336, F-324), and step 7's `tests/AsRR64GetterWalk.fss` and `tests/BooleanOplusNandNorMajorityWalk.fss` under the one library. The old line is in PLAN-history. | Ground: review, Part 4; `gate/suite-compiled.tsv:22`, `:25`; the gate's `summary.txt:157-160` (7 of 7 each).
- C39 | `PLAN.md:10`, "The live thread." | rewritten: ``At the last landed gate, climb batch 36b's (`c1e4e30855`, run 2 of `coordinator/CLIMB-BATCH-36.md`, its gate on `3815c21612`)``, the gate folder `compile-ladder/climb-batch-36b/gate/`, and `reviews/batch-36b-review.md`, "For the curator", "What the two paths still do differently" first among the paths' differences. The form that `update.py` parses is kept. | Ground: F-53; review, section 5 (the gate on `3815c21612`'s code).
- C40 | `PLAN.md:11`, "Landed." | rewritten: "both runs of climb batch 35 and both runs of climb batch 36 (phase 4's first twenty lines), the last at `c1e4e30855` on 2026-11-29". | Ground: the landing `c1e4e3085`, 2026-11-29.
- C41 | `PLAN.md:13`, "Next." | rewritten: the run-1 and run-2 sentences become one: run 2 launched on `557de08c7d` and landed at `c1e4e30855` on 2026-11-29, on his go of 17:0x UTC, its review `dcd3f310e7`; then the review's "The steps due before the batch after"; then "Next, climb batch 37 clears ...". The rest of the line is unchanged. | Ground: review, Part 4 and the section "For the curator" (the go of 17:0x UTC).
- C42 | `PLAN.md`, after `:61` (now `:62`) | added: the line ``- **Climb batch 36b**, phase 4's twentieth batch, landed 2026-11-29 at `c1e4e30855`, run 2 of ...``, its review, rows 1149 to 1151 on climb batch 36's list, and the list's additions: the row for `QQ`'s getter `asRR64`, review-routed.1 and review-routed.2, each in a few words, with a pointer to their full text in PLAN-history. | Ground: review, Part 4 and Part 5; C36, C51, C52.
- C43 | `PLAN.md:61`, climb batch 36's line | rewritten: row 1151 joins rows 1132 and 1131; rows 1149 and 1150 join rows 1137, 1138 and 643; "if run 2's rung Y does not take it" becomes "which run 2's rung Y did not take". The old line is in PLAN-history. | Ground: review, Part 4, "Open rows", and Part 5; rows.md, rows 1149 to 1151.
- C44 | `PLAN.md:60`, climb batch 35b's line | rewritten: "..., and P-165's getter, which it built, `c1e4e30855`)". The old line is in PLAN-history. | Ground: rows.md (the six rows closed); F-324.
- C45 | `PLAN.md:802` | moved to PLAN-history, under "Climb batch 35b, listed for his review". | Ground: rung B, `8b4f8167fa`; row 1121 closed, `e22f1d8516`.
- C46 | `PLAN.md:816` | moved with its group to PLAN-history; closed as landed, no item. | Ground: review, Part 4 (a worker's choice, D7).
- C47 | `PLAN.md:817` | moved to PLAN-history; its home is the new ledger row (C36, the entries writer's). | Ground: review, Part 1, finding 5.
- C48 | `PLAN.md:818` | moved to PLAN-history; answered by P-173 (2026-11-08), stated in F-342 (C23, the entries writer's). | Ground: P-173; review, Part 4.
- C49 | `PLAN.md:819` | moved to PLAN-history; closed as landed, no item. | Ground: review, Part 4 and "For the curator", B1.
- C50 | `PLAN.md:820` | moved to PLAN-history; rows 1150 and 237 hold it, row 1150 on climb batch 36's list (C43). | Ground: review, Part 1, finding 2.
- C51 | `PLAN.md:821` | moved to PLAN-history word for word; named on climb batch 36b's new line (C42), with a pointer to the full text. | Ground: review, Part 4.
- C52 | `PLAN.md:822` | the same as C51. | Ground: review, Part 4.
- C53 | `PLAN.md:823` | moved to PLAN-history. The history's lead says the citation is corrected at this landing; that rests on C24, the entries writer's. | Ground: review, Part 1, "POSITIONS"; Part 4.
- C54 | `PLAN.md:813-815`, the heading and the lead | moved to PLAN-history with the group's items; the group is gone from PLAN. | Ground: review, Part 4.
- C59 | `review-queue.md:1009`, item 617 in (a) | rewritten: "climb batch 36b's rung Y built it (`4939f0f149`; F-410), and rows 1101 and 1102 are closed." in place of "rows 1101 and 1102 hold the two differences that it leaves." | Ground: review, Part 4; rows.md.
- C60 | `review-queue.md:867`, item 384 in (a) | rewritten: "row 1103 is closed, fixed by `4939f0f149`, and F-336 states the landed form." in place of "row 1103 holds it." | Ground: rows.md, row 1103 `FIXED`.

The new section of `PLAN-history.md` is "Climb batch 36b's landing, 2026-11-29", at the end of the file. It holds a lead, four lines that say what moved and why, and then, word for word under their PLAN headings: the old lines 9, 10, 11 and 13 ("Where we stand"); 60 and 61 ("Phase 4. The switch-over"); 802 ("Climb batch 35b, listed for his review"); and 813 to 823, the heading, the lead and the eight items ("Climb batch 36b, listed for his review"). The lines were copied from `git show HEAD:explorations/coordinator/PLAN.md`, with `HEAD` at `dcd3f310e7`.

## The fix round

- C42 | `PLAN.md:62`, climb batch 36b's line | rewritten, as `check.md` corrects it: "row 1152, `QQ`'s getter `asRR64`, a quotient ..." in place of "the row for `QQ`'s getter `asRR64`, a quotient ...". | Ground: `mech-1.md`, "ledger.py add": row 1152; `fortress-gap-ledger.md:750`.
- C42 | `PLAN-history.md`, the lead of "Climb batch 36b's landing, 2026-11-29", its line for F.worker.2 | rewritten: "now row 1152, `QQ`'s getter `asRR64`;" in place of "now the ledger row for `QQ`'s getter `asRR64`;". | Ground: the same.
- C44 | `PLAN.md:60`, climb batch 35b's line | rewritten, as `check.md` corrects it: "and P-165's getter; it built them all, `c1e4e30855`)" in place of "and P-165's getter, which it built, `c1e4e30855`)". Its text at `dcd3f310e` is already in PLAN-history. | Ground: rows.md, the six rows closed `FIXED`.
- `queue-check.py`'s failure, "How batches run" (b) counting 4 and holding 3 | left: `check.md` gives it to the coordinator, since it was in the tree before this run and is no change of `owed.md`. Its fix: delete the orphan "Home" and "Needed by" lines of item 622 (`review-queue.md:780-781`) and set the heading to "How batches run (3)".
- `cold-read.md` reads only the entries writer's text; nothing in it is for this writer.
- I still could not run `plan-moves.py` or `queue-check.py` in this session.

## Needed by, kinds, (a) moves and defaults

- No "Needed by" line was set: no queue item was filed (C63).
- No kind in `owed.md` is marked as set by the workflow.
- No item was moved to (a). Items 617 and 384 were already in (a); only their text changed.
- No default was written that the record does not hold.

## Not checked

- I could not run `plan-moves.py` or `queue-check.py`: this session was not allowed to run them. The fix round's checks will show any miss.

## For the coordinator

- The queue's head: its group "The batch after climb batch 36" (`review-queue.md:8`, `:15`) still names climb batch 36. Its items 616 and 621 wait for that batch's list, which is still on climb batch 36's line, so I left it. If the head should name the batch after 36b, the change is yours. No item changed, so the counts stand.
- The boot note: run 2 of climb batch 36 landed and was reviewed; the record-landing for 36b is in flight; then the base build of the landed tree and climb batch 37's record read again (`owed.md`, "For the coordinator").
- The held list: no change.
- The landing's one line must name the items that left PLAN as landed: F.worker.1's test names (C46) and B.worker.2's form (C49). PLAN-history's lead says so.
- The new row for `QQ`'s `asRR64` (C36) is row 1152; the fix round put its number on climb batch 36b's line and in PLAN-history's lead.
- The queue's count of "How batches run" and item 622's two orphan lines (the fix round, above).
