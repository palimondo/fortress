<!-- The routing writer's report for climb batch 38's record landing, run 1: what each routing change of owed.md did to PLAN, PLAN-history, the review queue, INDEX and the batch record, with its ground. -->

# The routing of climb batch 38's landing

PLAN's line numbers are those at 85592da64, before any change. PLAN-history's new section is "Climb batch 38's landing, 2026-12-07" (the date of `git log -1 --format=%cs 31a63ffb3`), at its end. Every line that left PLAN or changed in it stands there word for word, under the heading that it stood under: I checked this against `diff` of the two PLANs. I could not run `plan-moves.py` or `queue-check.py` in this session, since the permission check refused both. The checker runs them.

## The changes of owed.md

- C23 | PLAN.md:9, "Runs." | rewritten: "to climb batch 38"; a reduction over a zip, a `Vector`'s `copy` and a string's `s[2:]` run compiled since climb batch 38 (`OneLibraryRunConditionalReduction`, `OneLibraryRunOpenRangeSubscript`; F-396); a `Vector`'s `+` and `-` (R-643), R-1140 and R-1278 to R-1280 still stop; old text moved | ground: rows.md, R-1137, R-1138; review section 6
- C24 | PLAN.md:10, "The live thread." | rewritten: the last landed gate is climb batch 38's (`31a63ffb3`, run 1 of `coordinator/CLIMB-BATCH-38.md`), `compile-ladder/climb-batch-38/gate/`; `reviews/batch-38-review.md`, "For the curator", "What the two paths still do differently after this run" first among the reviews; old text moved | ground: F-53; review Part 4; the heading is at `batch-38-review.md:586`
- C25 | PLAN.md:11, "Landed." | rewritten: climb batch 38's run 1 added, "phase 4's first twenty-three lines", the last at `31a63ffb3` on 2026-12-07; old text moved | ground: review Part 4
- C26 | PLAN.md:13, "Next." | rewritten: run 1 landed and its review committed (`47f614fe0`); run 2, climb batch 38b, rungs O, T, V and M, next on his go after the steps due (R-1284's fix and the step 9 comparand, run 2's record read again, the base build after `/home/user/fortress-base38` is removed with 10.25 GiB free, the skills' update); the list is for the batch after the three runs; R-1098 by P-182 (item 616 answered); R-1120 closed (`c199610c6`). "No batch is planned", the 37b base-build sentence and "Climb batch 38 is being planned" are gone; old text moved | ground: review "The steps due before run 2's launch", Part 4
- C27 | PLAN.md:60, climb batch 35b's line | rewritten: R-1123 and R-1120 leave the list; a closing sentence names their closes (`b4361557d`, `c199610c6`); R-1126 and R-744 with R-1257 stay; old text moved | ground: rows.md, R-1123, R-1120
- C28 | PLAN.md:61, climb batch 36's line | rewritten in place: R-1136, R-780, R-1139, R-1133, R-1134, R-1137, R-1138, R-1149, R-1150, R-1144, R-1142, R-1145 and R-1123 leave the lists, and one closing sentence names each with its commit (rows.md, "Notes now: fixed"); R-643 and R-1140 stay, R-1140 with R-1170's missing finder as its cause; the rest stays; old text moved | ground: rows.md; RECORD.md, "Left for the coordinator"
- C29 | PLAN.md:62, climb batch 36b's line | rewritten: R-1151 stays on 36's list; R-1149 and R-1150 closed (`d6d3485be`, `9dac09d54`); review-routed.1 respelled by rung W, review-routed.2 traced by rung G to R-1173 and R-1273 to R-1278; R-1152 stays; old text moved | ground: RECORD.md, "Left for the coordinator"
- C30 | PLAN.md:63, climb batch 37's line | rewritten: R-1160 fixed (`c199610c6`); R-1159's open-range half stays, on climb batch 37b's line with climb batch 38's gather; R-1167 and R-1168 closed by rung L; the two routed test edits made by rung W; R-579's numeral half and the other rows stay; old text moved | ground: rows.md, R-1159, R-1160, R-1167, R-1168; RECORD.md:291
- C31 | PLAN.md:64, climb batch 37b's line | rewritten: review-routed.1 owned by run 2's rung V, run once after its fix of R-1147; review-routed.2 stays with the library rung of the batch after the three runs; old text moved | ground: review Part 4, "Rung V (run 2)"
- C32 | PLAN.md, phase 4, new line after :64 | added: "- **Climb batch 38**, phase 4's 23rd batch, landed 2026-12-07 at `31a63ffb3`, ..." with run 2 named ("Its run 2 is climb batch 38b"), the two items that stay, R-1285 closed, R-1284 the coordinator's, and the homes of R-1268 to R-1283, R-1233 and R-1286 on the list for the batch after the three runs. I wrote the ordinal "23rd", not "twenty-third": `update.py`'s `LANDED` reads it as `\w+`, which a hyphen breaks | ground: review Part 4, step 2
- C33 | PLAN.md:77, the code generator over the one library | rewritten: rung G closed R-1137 and R-1138 (`d6d3485be`); what stands now is R-1140, R-643 and R-1278 to R-1280 (F-396); old text moved | ground: rows.md, R-1137, R-1138
- C36 | PLAN.md:106 | rewritten: item 374 dropped from the list; old text moved | ground: C62
- C37 | PLAN.md:108, the phase's paragraph | rewritten: "both runs of climb batch 37, the second as climb batch 37b, and climb batch 38's run 1" added; old text moved | ground: `31a63ffb3`
- C38 | PLAN.md:149, answer 70 | moved, with its lead at :147 (see "Not in owed.md"), with the reason in the section's bullet: settled by P-180 and `source-code.tex:257-259`, `:306`, not by his word | ground: P-180; RECORD.md, gather.1
- C39 | PLAN.md:246 | moved, with both commits, `40302280c` and `5114bfece`, and the skill passage that holds the rule | ground: plan.md's flag; `delegating.md`
- C40 | PLAN.md:295 | rewritten: "779 and 786 to 788, with 780 closed by climb batch 38 (`b4361557d`)"; old text moved | ground: rows.md, R-780
- C41 | PLAN.md:301 | rewritten: "R-779, R-787 and R-788 beside them, R-780 closed by climb batch 38 (`b4361557d`)"; old text moved | ground: rows.md, R-780; review finding 4
- C42 | PLAN.md:305 | rewritten: R-780 out of the open list; "and climb batch 38 R-780 (`b4361557d`)" beside 37's and 37b's closes; old text moved | ground: rows.md, R-780; review finding 4
- C51 | PLAN.md:776 | moved, with its heading (:772) and its lead (:774), since the group held only that item; the reason names item 616's answer, P-182, his words at 01:1x UTC and his "OK" at 01:4x UTC | ground: `review-queue.md:1264`
- C52 | PLAN.md:795 | moved: its default is built by rung L (`c199610c6`), R-1120 closed | ground: rows.md, R-1120
- C53 | PLAN.md:807, the group's lead | rewritten: two items stay, judge-review.1 and W.skeptic.5; the others left at the landing, each with what settles it (PLAN-history, "Climb batch 38's landing, 2026-12-07"); old text moved | ground: review section 3 and Part 4
- C54 | PLAN.md:808, W.worker.4 and W.skeptic.4 | moved: not consequential, closed as landed by the brief's rule; an allow rule his only if he wants one; the skill passage to the coordinator's skill writer. No queue item | ground: review section 3 and Part 4
- C55 | PLAN.md:809, W.skeptic.5 | rewritten in place: "No default on record; P-45 and the text stand as written" becomes the default as landed, both paths accept, by P-45 and F-75, R-1271 holding the calls' answers; a pointer to review-queue item 60; old text moved | ground: review Part 1, finding 5
- C56 | PLAN.md:810, L.skeptic.4 | moved: not consequential, closed as landed with no row, by P-74 and `preamble.tex:77` (F-437). No queue item | ground: review section 3 and Part 4
- C57 | PLAN.md:811, judge-review.1 | rewritten in place: finding 1's second residue added to its costs (`XXXOverrideReturnTypeNotSubtype.fss:13`, `4e874efb3`), the review's options 1 to 3, the default (a) with option 1 now, and "Review-queue item 632"; old text moved | ground: review Part 1, finding 1
- C58 | PLAN.md:812, judge-gate.1 | moved: a tool's mechanism, the coordinator's; way (a) stands | ground: review section 3
- C59 | PLAN.md:813, judge-gate.2 | moved: its rule goes into the judge's brief, the coordinator's manual | ground: review section 3; process finding 2
- C60 | PLAN.md:814, judge-gate.3 | moved: the section's bullet corrects its false clause with both comparisons ('DISTANCE DOWN 253 -> 0' against climb batch 10's table, 'DISTANCE SAME 0' against 37b's); the step 9 fix is the coordinator's before run 2 | ground: review Part 1, finding 3
- C61 | `compile-ladder/climb-batch-38/RECORD.md`, after the gate's step 7 list (:317) | added: a paragraph "The gate's distance comparand" with both comparisons and their sources. The record has no part headed "gate"; the step 7 list in "The review's corrections" is its gate's part | ground: review Part 1, finding 3; `gate/summary.txt:164-165`
- C62 | review-queue item 374 | moved to (a), into a new section "Settled or stale at a landing (1)", placed before "Settled or stale at the cleanup of 2026-11-05"; not under "Answered by a decision of his". Its line under "Before the switch-over" (`:31`) dropped; that count 17 to 16 | ground: P-180; `source-code.tex:257-259`, `:306`; RECORD.md, gather.1
- C63 | review-queue.md:15 and :8 | rewritten: the group is "The batch after the three runs of climb batch 38", pointing to climb batch 36's line and the lines after it; R-1136 dropped; "R-1098, by P-182"; R-1094's dotted form stays | ground: review Part 4; item 616
- C70 | review-queue, (b), "Overloading and the Meet Rule" | filed as item 632, after 631, the queue's last number, at the section's end; the section counts 9 still (374 left, 632 came). A new head group "Run 2 of climb batch 38" holds its line; the head's lines now add up to 98, as before | ground: review Part 1, finding 1; section 3; Part 4
- C71 | review-queue item 60, (b) and its head line | rewritten: W.skeptic.5's pair as its case, with the revision box of `overloading.tex:644-652`, the default for the case as landed, its homes (PLAN's W.skeptic.5, `SKEPTIC.md:36`, `:74`, R-1271), and a "Needed by" for the case | ground: review Part 1, finding 5

The changes with writer "none" in the routing part (C34, C35, C43 to C50, C64 to C69, C72 to C74) were left as owed.md gives them. INDEX: no note lacks a line (checks.md), so no INDEX line was added. No citation of PLAN by line number stands in the record's own files (checks.md), so none was repointed.

## Not in owed.md

- PLAN.md:147, the lead "Before the switch-over, raised by climb batch 27's rungs N and G:" | moved with answer 70 (C38) | kind: stale | ground: answer 70 was its only item, so the lead names nothing after the move; the landing of climb batch 37b moved leads with their groups in the same way
- PLAN.md:60 and :61, "R-1098 after review-queue item 616's default" | rewritten to "R-1098 by P-182 (review-queue item 616, answered)", within the lines that C27 and C28 rewrite | kind: answered | ground: `review-queue.md:1264`, "Answered 2026-12-07: P-182"; C26 and C63 make the same change in "Next" and in the queue's head
- review-queue.md, item 621's "Needed by" line | rewritten: "the batch after climb batch 37" becomes "the batch after the three runs of climb batch 38" | kind: stale | ground: C63, the head group that holds item 621; climb batch 38's run 1 is the batch after climb batch 37b, and it did not take R-1094

## The fix round

From `check.md` and `mech-1.md`, round 1. `cold-read.md` reads the entries writer's text, so it names nothing in my homes.

- C26 | PLAN.md:13, "Next." | rewritten (fidelity): "since 10.25 GiB are free" becomes "which four rungs' 10 GiB need with 10.25 GiB free", so the free space is again the condition, not the reason | ground: review Part 4, step 1a
- C29 | PLAN.md:62 | rewritten (fidelity): the colon after "the list for the batch after" restored, so the line no longer reads "the batch after R-1152" | ground: the line's text at 85592da64
- C51 | review-queue.md, (b), "Code generation and the run time" | count 17 set to 16 (coverage of the sort; queue-check.py's one failure). The answer to item 616 (`5316d5a05`) took the item out and left the count, before this run | ground: check.md, C51; mech-1.md, queue-check.py

PLAN-history needs no new line for these: both PLAN lines' text at 85592da64 already stands there.

## Set by this workflow, and other points

- "Needed by" that I set: item 632, as owed.md C70 gives it ("(set by the landing workflow)"); item 60's case, the walk rung that takes R-1271 (C71).
- Kinds that owed.md marks as set by the workflow: C70's and C71's "Needed by".
- Moved to (a): item 374 only, in the new section "Settled or stale at a landing", citing P-180 and the specification's text; it cites no word of his on the item. No item went to "Answered by a decision of his".
- Defaults that the record does not hold: none. Item 632's default is the review's (Part 1, finding 1, "Default: 1, now"); W.skeptic.5's and item 60's case default is the review's finding 5.
- A section I added: "Settled or stale at a landing" in the queue's part (a). No existing section of (a) fits an item settled by a decision and the text at a landing: "Answered by a decision of his" asks his word on the item, and "Answered by a landed fix or a closed row" asks a closing commit or row, and R-918 is open. The coordinator may prefer another place.
- A head group I added: "Run 2 of climb batch 38", for item 632, since run 2's rung T needs it before the batch after the three runs.
- For the coordinator: `BOOT.md`'s state (owed.md C103: the review committed, R-1285 closed, this run, run 2 waiting on the steps due and his go). `HELD.md` needs nothing (C104).
- For the coordinator: the revival page reads PLAN's batch lines. Climb batch 38's line names "Its run 2 is climb batch 38b", so `update.py` plans 38b next, as "Next" says.
