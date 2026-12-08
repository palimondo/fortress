<!-- The routing writer's report for climb batch 38c's record-landing: each change of owed.md that the routing took, what it did in PLAN, PLAN-history, the review queue and the other notes, and what it found beyond owed.md. -->

# The routing report, climb batch 38c

Line numbers are PLAN.md's at 269de2a65 unless a line says otherwise. Every line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under the new section "Climb batch 38c's landing, 2026-12-08", under the heading it stood under. A check with `grep -F -x` found each of the 108 non-blank lines that left PLAN in PLAN-history. `plan-moves.py`, `queue-check.py` and `checks.sh` could not be run in this session: the harness refused every Python or shell-script call.

## The changes

- C45 | PLAN.md:9 | rewritten: "7 of 7 at every landing from climb batch 11 to climb batch 38c" | ground: gate summary, two `microgpt-walk` lines, 7 PASS of 7.
- C46 | PLAN.md:10 | rewritten: the last landed gate is climb batch 38c's (`7a2a4bde8`, run 3), its gate folder and its review `reviews/batch-38c-review.md` | ground: F-53; `climb-batch-38c/gate/summary.txt` (count 0, distance 0).
- C47 | PLAN.md:11 | rewritten: twenty-five batches, to climb batch 38's run 3, climb batch 38c (`7a2a4bde8`, 2026-12-08) | ground: the landing.
- C48 | PLAN.md:12 | rewritten: next is climb batch 39 (phase 4, step 2), at his go, after a base build of the landed tree and the ladder run again | ground: the review's Part 4 and its steps 4 and 5.
- C49 | PLAN.md:44 | moved: step 1's heading | ground: the review's Part 4.
- C50 | PLAN.md:46 | moved: climb batch 38c's line; its landed line written in PLAN-history: "- **Climb batch 38c**, phase 4's 25th batch, landed 2026-12-08 at `7a2a4bde8`; its review is `reviews/batch-38c-review.md`." | ground: the landing; 38b was phase 4's 24th.
- C51 | PLAN.md:50 | rewritten to its open part: the ladder run again on the landed tree, to see walls 1, 5 and 11's kind gone, with their rows named | ground: R-1098 closed.
- C52 | after PLAN.md:90 | a sub-line of "Into climb batch 39": R-1130 closed by the commit that cured it or the ledger's nearest form | ground: the review's Part 1, finding 1.
- C53 | after PLAN.md:90 | a sub-line: `ExclusionOracle` deleted in the checker's rung, with its two unused imports and the import in the count stage's shadow copy of `StaticChecker.java` | ground: finding 1; the review's section 3, which names the shadow copy.
- C54 | after PLAN.md:90 | a sub-line: R-1314 with R-871, one home | ground: findings 5 and 7.
- C55 | after PLAN.md:90 | a sub-line: the probe of the export check's cover of a generic declaration, then its row | ground: finding 4; `ExportChecker.scala:634`.
- C56 | PLAN.md:89 | rewritten: the export rule's method sentence joins R-770's line, a probe and the 2012 commits first | ground: finding 3.
- C57 | PLAN.md:91 | rewritten: "R-834 with R-1098" becomes "R-834" | ground: R-1098 closed by `aa0f065bd`.
- C58 | PLAN.md:91 | rewritten: R-1312 beside R-1303 and R-375's object expressions | ground: finding 5; R-1312.
- C59 | PLAN.md:92 | rewritten: R-1309 added | ground: finding 5.
- C60 | PLAN.md:92 | rewritten: R-1313 added, beside R-777 and R-1290 | ground: finding 5.
- C61 | PLAN.md:93 | rewritten: varargs' run test and R-1098 go; R-1086, R-1228 and R-1085 stay | ground: R-1098 closed; `OneLibraryRunVarargs.test` promoted.
- C62 | PLAN.md:93 | rewritten: R-1306, R-1307, R-1308 and R-1310 as one mechanism with R-1141's fix, R-1308 beside R-1086 and R-1228 | ground: finding 5; `STypesUtil.reachedOverloadings` stands at `STypesUtil.scala:1231`.
- C63 | PLAN.md:93 | rewritten: R-1257, the compiled sibling of R-744, beside R-1290 | ground: finding 5.
- C64 | PLAN.md:94 | rewritten: R-1311 with R-1147's check | ground: finding 5; R-1311's notes.
- C67 | PLAN.md:81 | rewritten: his answer needed for Q-walk is item 232; R-962's clause gives item 461's answer, a size used as a value converts as a numeral does | ground: items 34, 461, 527, 631 in (a).
- C68 | PLAN.md:109 | rewritten: items 21, 30, 35, 212 and 281; for Q-walk, item 232 | ground: the queue's head counts 5 and 1.
- C69 | PLAN.md:120 | rewritten: items 229 and 230 give way to their answers (the preparation is the explainers and ways on file; P-85 holds the wait); item 31 named with its answer, one bound for the whole array family | ground: items 31, 229, 230 in (a).
- C70 | PLAN.md:128 | rewritten: items 6, 37, 60, 320, 325, 545 and 626 | ground: the queue's head counts 7.
- C71 | PLAN.md:511 | moved | ground: finding 1; its work is C52.
- C72 | PLAN.md:512 | moved | ground: finding 1; its work is C53.
- C73 | PLAN.md:508 and :510 | moved, with the heading | ground: C71, C72.
- C74 | PLAN.md:506 | moved | ground: item 636, "Reviewed by him as landed".
- C75 to C89 | PLAN.md:149, :157, :161, :162, :163, :167, :168, :172, :173, :174, :178, :183, :196, :200, :205 | moved | ground: each line's own item settled at the triage of 2026-12-08.
- C90 to C128 | PLAN.md:280, :287, :294, :295, :335, :341, :351, :375, :382 to :384, :390, :397, :403 to :413, :419, :426 to :428, :435, :445, :448, :455, :462, :463, :470, :471, :477, :482, :499 | moved | ground: each line's own item settled at the triage of 2026-12-08.
- C129 | PLAN.md:504 | moved | ground: item 637, his word in P-173.
- C130 | PLAN.md:505 | moved | ground: item 638, settled by P-173.
- C131 to C139 | PLAN.md:276, :331, :378, :393, :399, :415, :466, :473, :501 | moved, each heading with its lead and the blank lines under it | ground: no list line left under it.
- C140 | review-queue.md:8 and :15 | rewritten: the group and its count line are "Climb batch 39", with PLAN's "Next" and phase 4's step 2 as its place; item 634 and its "Needed by" unchanged | ground: the three runs landed, R-1098 closed.
- C141 | review-queue.md:771 | rewritten: R-1098, a gap of the code generator, is repaired by rung D (`aa0f065bd`) as the proposal that he answered "OK" gave it | ground: R-1098 closed.
- C145 | explorations/compile-ladder/gate/suite-compiled.tsv:8-10 | rewritten: the first form had 197 lines; `tests/OverloadSingleParamUnbounded.fss` was left out of it for row 1130, and rung D listed it, since it passes from pristine caches under both libraries | ground: finding 6; the list holds it at `:162`; `judge.py` keeps every `#` line.
- C146 | CLIMB-BATCH-38.md:662 | rewritten: "FACTS holds the rule as F-433." | ground: finding 2, as C14.
- C147 | CLIMB-BATCH-38.md:682 | rewritten: "which F-433 states;" | ground: finding 2, as C14.

## Not in owed.md

- PLAN.md:147, :155, :159, :165, :170, :181, :194, :198 | stale | moved: the lead lines of "Pavol's answers" left with no item under them once C75 to C89 moved their items.
- PLAN.md:63 | a citation of a moved line | repointed: "(PLAN item 12; review-queue item 36)" becomes "(review-queue item 36)"; item 12 moved (C86).
- PLAN.md:96 | left for the coordinator, half built | rewritten to its open part, the postfix case in `PostfixAfterExponentiation.fss`: `TypecaseTypeOnlyElementWalk.fss` is on step 7's list (`suite-compiled.tsv:198`) since `af20a4f29c`.
- PLAN.md:373 (climb batch 24's lead) | a citation of a moved heading | repointed: item 340 "is under "Climb batch 26, listed for his review"" becomes "is in the queue's part (a)"; that heading moved (C133), and item 340 is in (a), "Not consequential".
- PLAN.md:439 | a citation of a moved line | repointed: "item 88 above" becomes what item 88 said, the diff held until the code generator compiles a typed array literal (item 529).
- PLAN.md:460 (climb batch 33's lead) | a citation of a moved line | repointed: "item 102 under "Pavol's answers"" becomes "review-queue item 592".
- PLAN, "Work that can start now", a new last line | left for the coordinator | written: the review's process findings 1, 3, 4 and 5, for the script's briefs and estimate and the manual's gather, before climb batch 39 is launched (the review's "The steps due before climb batch 39 is planned", step 7). No commit since the landing touches the script, the manual or the tools.
- CLIMB-BATCH-38.md:895 | stale | left: it carries the same marker on F-433, but it is rung V's brief of run 2 as it was sent; the review named only :662 and :683.
- review-queue.md, part (a), lines 853 to 959 | citations of moved headings | left: they name parked headings of PLAN (climb batches 6.5b, 18, 26, 28, 29, 29b, 33b, 34) as the homes of settled items; those headings' texts are now in PLAN-history.
- INDEX.md:370 and :374 | a citation of a moved line | left: "PLAN item 45" describes a note; item 45 is in PLAN-history.

## Left for the coordinator, not done

- `coordinator/climb-batch-workflow.js` and `coordinator/climb-batch-workflow.md`, "Gather": process findings 1, 3, 4 and 5 of climb batch 38c's review | PLAN, "Work that can start now", the new last line.
- `coordinator/climb-batch-workflow.js`: `STAGE_BLIND` (`:510`) still lacks `ProjectFortress/src/com/sun/fortress/interpreter/env/` and `interpreter/Driver.java` | climb batch 12's review, finding 8 | PLAN, "Work that can start now", its first line.
- `coordinator/tools/batch-measures.py`: `LIBRARY_SEG` (`:52`) still reads `fortress compile ...CompilerLibrary` | climb batch 21's review, finding 10, and climb batch 21b's, finding 8 | PLAN, "Work that can start now".
- `compile-ladder/plan-31/probes/planner/codegen-measure.sh`: still stands, its last commit `ad20fc2039` | climb batch 34b's review, process finding 4 | PLAN, "Work that can start now".
- The other lines of "Work that can start now", the manual's proposals of climb batches 16 to 22c's reviews, were not checked one by one in this run.
- Climb batch 38c's own "Left for the coordinator": step 7's list is done (`:102`, `:162`, `:227`; `DottedStaticArgsPlainBesideGenericWalk.fss` stays off by R-1257, and `OprParamMethodWalk.fss` falls due with R-1157's fix), and its header is now reworded (C145). P-182's sentence is the entries writer's (C32). The skill's two passages are the skill writer's (C148, C149): both still stand, at `references/compiler.md:59` and `:90`.

## Needed by, kinds, defaults and changes for the coordinator

- No queue item was filed (C144: nothing is consequential), so no "Needed by" was set.
- No item moved to (a).
- No kind in owed.md is marked as set by the workflow.
- Every default that I wrote is the record's: the answers in C67 to C70 are the triage's, as part (a) gives them.
- `BOOT.md` (the coordinator's): "Running: the landing of climb batch 38c" (`:10` to `:14`) ends with this workflow; the next steps are the base build of the landed tree, the ladder run again, the batch tools of process findings 1, 3, 4 and 5, and his go for climb batch 39. `HELD.md` needs no change.
- Phase 4's lead (`PLAN.md:42`) still says "step 3 is phase 5"; the steps now start at step 2, with their numbers kept, as C49 gives.
- R-1130's close (C52, C160): if the coordinator closes it with `ledger.py` before climb batch 39, the sub-line of C52 moves.

## The fix round

The routing failures of `check.md`, each fixed as its correction gives it. `mech-1.md` shows `plan-moves.py`, `queue-check.py` and `check-index.sh` passing; its one failure (`record.apply`) and `cold-read.md` are the entries writer's. After the fixes, a check with `grep -F -x` again found each line that left PLAN since 269de2a65 in PLAN-history. The tools themselves could not be run here.

- C140 | review-queue.md:8 and :15 | fixed: the group "Climb batch 39" goes; item 634's head line moves to the end of "Before microGPT compiles", which counts 8, since its own "Needed by" is phase 5's first batch. PLAN's line of his answers before microGPT compiles names item 634 too.
- The pointers to moved lines | fixed: the leads of climb batch 30 (items 80 to 82), climb batch 32 (items 86 and 88) and climb batch 31 (item 100) lose those clauses; climb batch 38's lead says "One stays: W.skeptic.5." The old texts are in PLAN-history.
- The sort's omission (Not in owed.md) | moved, each with its review-queue item settled in part (a): PLAN.md:149, item 101 under "Pavol's answers", with its lead (item 586, "no, way 1a"); :331, N.worker.1 of climb batch 30 (item 488); :339, fork W of climb batch 32 (item 525); :347 and :348, L.worker.2 and L.worker.4 of climb batch 31 (item 562); :355, R-1059 of climb batch 31b (item 586), with its heading and its lead, which had no line left. Numbers are PLAN.md's before the fix round.
- PLAN.md:70 | rewritten: "whether P-37 takes a third exception ... is item 101 under "Pavol's answers"" becomes "P-37 takes no third exception for R-528 and R-1059 (review-queue item 586)".
- Left: climb batch 31's lead still says "M.skeptic.1 is item 96 under "Pavol's answers"". That pointer was stale before this landing (item 96 is in PLAN-history), and no source names its review-queue item.
- For the coordinator (C163's kind): `plan-moves.py` does not find a finished line whose own item is not the first that it names (item 101 named item 621 first), or one that names a PLAN item "above" beside its own review-queue item.
