<!-- The routing writer's report for climb batch 42c's record-landing: each change of owed.md whose writer is routing, what was done to PLAN, PLAN-history, the review queue and rungs.csv, the lines the sort missed, and what is left for the coordinator. -->

# Routing report, climb batch 42c

Line numbers are PLAN's at `369be63bc`, before any change. Each PLAN line that left or changed stands word for word in `PLAN-history.md`, under "## Climb batch 42c's landing, 2026-12-20" and under the heading it stood under. That section opens with the landed line, ``- **Climb batch 42c**, phase 6's third batch, landed 2026-12-20 at `8d7128af67`; its review is `reviews/batch-42c-review.md`.``

## The changes

- C108 | `PLAN.md:9`, "Runs." | rewritten: run 3's walk check (51, 49 and 35 s, 135 s, over P-30's two minutes, on a 2.10 GHz host where the base took 131 s; ratios 1.09, 0.98 and 1.03) and its compiled check (105, 82 and 88 s, 276 s); "to climb batch 42's run 3"; old text moved | ground: `compile-ladder/climb-batch-42c/gate/summary.txt:181-192`; review section 6.
- C109 | `PLAN.md:11`, "The live thread." | rewritten: "runs 1 to 3 have landed, and run 4 follows"; the list for run 4; "At the last landed gate, climb batch 42c's (`8d7128af67`, run 3 ..." with `climb-batch-42c/gate/`; old text moved | ground: the landing `8d7128af67`; F-53.
- C110 | `PLAN.md:12`, "Landed." | rewritten: adds run 3, climb batch 42c (`8d7128af67`, 2026-12-20); old text moved | ground: the landing.
- C111 | `PLAN.md:13`, "Next." | rewritten: run 4, climb batch 42d, on run 3's landed tree; before its launch the list's items 1 to 6: Part 3's skill changes, the queue's items for run 4's amendment sorted by his rules, the research of 2026-12-20 recorded, the three questions' research, rung P at item 709, the base build `/home/user/fortress-base42d` at `8d7128af67`; old text moved | ground: the review's "The list for run 4 of climb batch 42".
- C112 | `PLAN.md:127`, phase 6, the batch's line | moved; its place taken by run 4's planned line, ``- **Climb batch 42d**, run 4 of `coordinator/CLIMB-BATCH-42.md`, ... on his go ...``, not in the landed form; the landed line and the landing's summary lines (rungs, rows, gate, the reserved points D3.reserved.1, W3.reserved.1, Z3.reserved.1 with their defaults, G2.reserved.1 with its ask, rung P after his no of 09:50) written in PLAN-history | ground: `8d7128af67`; `RECORD.md`, "Points to report".
- C113 | `PLAN.md:136`, phase 6, the measures | rewritten to its open part: the correctness halves are four tests whose fate waits on item 709, no pinning program built meanwhile; the timing halves held with the suite's design by his words of 09:50; old text moved | ground: `71e9de47d8`; `HELD.md:74`.
- C114 | `PLAN.md:165`, DR-2 | moved, built | ground: `5e5b0a2616`; R-1582 on the checker's line.
- C115 | `PLAN.md:166`, the 8- and 16-bit types | moved, built | ground: `e143d45f00`; the parts that stay are homed in item 677, rung C1 (P-196), R-1565 with items 21 and 281, and the library's line.
- C116 | `PLAN.md:170`, K2 | moved, built | ground: `53ad3c3598`.
- C117 | `PLAN.md:172`, K4 | moved, built | ground: `de7e04b838`.
- C118 | `PLAN.md:183`, suite C3 | moved, built | ground: `53f6f57e8d`, `27f87c7aa0`, `0ae139f8a4`; V8's walk half is on walk's line (D2.worker.1).
- C119 | `PLAN.md:204`, the pinning programs' correctness halves | moved, built | ground: `71e9de47d8`; their fate is item 709 (C113's line names it).
- C120 | `PLAN.md:85`, the checker's line | rewritten to its open part: cut R-1366 (two clauses), R-1439, rung A's clause whole (R-1536, R-1537 and the deleted alias arm), R-1539, R-1543 with R-1439, rung U's clause (R-1548, beside R-1366 and R-1512), R-1554 with walk's deleted copy of the dotted-and-functional rule, R-1557; kept R-1370, R-1264, R-1438, R-1544, R-1538, R-1553, the one reading of what a type provides and run 3's clauses; old text moved | ground: `RECORD.md`, "PLAN.md and review-queue.md lines that name a closed row"; `f84eda3927` (the alias arm, 'ARM-REACHED 0'); `RECORD.md:58` (G2 deleted walk's copy).
- C121 | `PLAN.md:86`, walk's line | rewritten to its open part: cut the clauses of R-1545, R-1549, R-1551 with R-1552, and R-1564; old text moved | ground: the closes by W3 and Z3. The same rewrite cut one more built clause (below, "Not in owed.md").
- C122 | `PLAN.md:87`, the code generator's line | rewritten to its open part: cut R-1556 from K1's clause and R-1563 from Z2's, Z2's consolidation of a size's fit kept; old text moved | ground: K2's and Z3's closes.
- C123 | `PLAN.md:88`, the library's line | rewritten: R-1578 "repaired ... if the research of the `Map` question finds for the repair, walk's narrower reading standing until then"; old text moved | ground: his rule of 10:0x; the list for run 4, item 4.
- C124 | `PLAN.md:90`, the specification's line | rewritten to its open part, not cut whole: run 3's sentence that called climb batch 42b's W2 clause done is cut, and the W2 clause keeps its Appendix I half; old text moved | ground: `Specification/basic/overloading.tex:365-375` now reads the pair, but `Specification/appendices/changes.tex:4648-4649` still says "its declared parameter types, a dotted method's receiver among them, are strict subtypes of the other's", and `git diff 47ec9dd49 8d7128af6 -- Specification/appendices/changes.tex` does not touch it. The task's ground ("both go") is wrong for that half.
- C125 | `PLAN.md:199` | rewritten: "R-1069, the `ArrayStoreJUTest` case written wrong, four tasks at a barrier on a pool of four threads, whose repair changes the test alone"; old text moved | ground: review section 6.
- C126 | `PLAN.md:208`, the machinery | rewritten: gains step 7's driver for R-1594 and the byte oracle's corpus with the gate's atomic programs; the driver's clause points to climb batch 39's K.worker.5 line (`PLAN.md:271` at `369be63bc`), which owes the same driver change, so that the defect keeps one home; old text moved | ground: review finding 6; `RECORD.md`, "Left for the coordinator".
- C127 | `PLAN.md:459`, D3's fork | moved; its question homed in a new line under "Work that can start now" (below), with its default as landed | ground: his rule of 10:0x; review finding 2.
- C128 | `PLAN.md:460`, W3's fork | moved; homed in the same new line | ground: the same.
- C129 | `PLAN.md:461`, G2's ask | moved; homed in the same new line | ground: the same.
- C130 | `PLAN.md:456-458`, the heading and its intro | moved, the list empty | ground: C127 to C129.
- C135 | `review-queue.md:193-197`, item 698 | rewritten: "Landed" says that D3 landed (b) on the compiled checker against the default (`27f87c7aa0`, `OverloadingChecker.scala:795`); the false "R-1502 asks of the checker" cut; "Needed by" is the amendment of run 4, after research and a Fable read, taken as the review states it (the list for run 4, item 4); Home gains D3's report and the review; the head's line moved from "No planned work" to "Before the amendment of climb batch 42's run 4" | ground: review finding 5.
- C136 | `review-queue.md:28` and item 685 | rewritten: the head says Z3 built within Step 1 and R-1587 waits on Step 4; "Landed" names Z3's `f8e0289570`; "Needed by" names R-1587; Home gains R-1587 | ground: `f8e0289570`; R-1587.
- C137 | `review-queue.md:69` and item 660 | rewritten: the head and "Needed by" say that climb batch 42c's rung P keeps the default, with `tests/XXXDrandomTabulatePathsAgree.fss` the expected failure, and that rung P's own fate is item 709 | ground: `71e9de47d8`.
- C138 | `review-queue.md:121` and item 707 | rewritten: the head says G2 built on it; "Landed" cites `ExprDisambiguator.scala:1033`, `checkAccessorsBesideInherited`; "Needed by" says G2 built at the default, and the item stays his. The research of 2026-12-20 is not recorded here (C182) | ground: `0ae139f8a4`.
- C139 | item 21 | rewritten: "R-1565 (`CONTESTED`), filed by the rung beside R-575, owes the eight edges"; Home gains R-1565 | ground: R-1565.
- C140 | item 281 | rewritten: the same sentence for R-1565; Home gains R-1565 | ground: the same.
- C141 | review queue, new | filed as item 709, in (b), "Code generation and the run time" (now 8), and in the head under "Before the benchmark suite's design" (now 2); counts 69 to 70 | ground: the review's "For the curator", "Rung P, which you asked about", and "What is yours", 1; `HELD.md:74`.
- C143 | `process-engineering/record-growth/rungs.csv:285` | eleven rows appended, `batch 42c,8d7128af6,2026-12-20 15:38:50Z`, in the order applied: I 6, D2 4, D3 4, K2 6, K4 6, W3 4, Q2 4, Z3 4, G2 4, A2 6, P 6 | ground: `RECORD.md`, "For the record-landing workflow".

## Not in owed.md

- `PLAN.md:134`, phase 6, "The batches" | built | rewritten: "the consolidation rungs that depend on no representation rung, K3 and NC", where it said "K2, K3 and K4, and NC"; old text moved | ground: K2 `53ad3c3598` and K4 `de7e04b838` landed.
- `PLAN.md:86`, walk's line, W2's clause for step 7's list | built | cut within C121's rewrite: "the line `tests/ReturnRuleTupleInstanceRefused.fss<TAB>one` is owed to `explorations/compile-ladder/gate/suite-compiled.tsv`" | ground: `suite-compiled.tsv:263` holds it since `87bf8e8f6b` (2026-12-19, before this batch's base); an earlier routing missed it.
- `PLAN.md:250`, his go's line, its last sentence, "Whether the go waives ... is review-queue item 694, which meets run 3's launch." | stale | cut; old text moved | ground: his review of the principle candidates at 09:50 UTC on 2026-12-20 (P-201 to P-206; `HELD.md`), which overtook item 694, not answered (`review-queue.md:1168`). PLAN-history's summary line gives the same reason. Fix round: the kind was "answered", corrected.
- `PLAN.md:163-164`, the heading "Rungs to add, from the probes finished or finishing before the launch" | stale | removed with its two lines (C114, C115), which left it empty; the heading stands in PLAN-history.
- `PLAN.md`, "Work that can start now", new line after the sources checks | the home of C127 to C129's research | written: the three questions of climb batch 42c, each to research and a Fable read by his rule of 10:0x, each with its two ways, its landed reading and its row | ground: his rule (`HELD.md:7`); review finding 2; the list for run 4, item 4.
- `PLAN.md`, "Work that can start now", new line after climb batch 42b's gather.1 | left for the coordinator | written: climb batch 42c's gather.1, review.1 and Z3.worker.4 with Z3.skeptic.7, for the gather and the planner's sections | ground: `RECORD.md`, "Left for the coordinator", "The questions of form"; review process finding 10.
- `PLAN.md:80` and `:86`, the `LOOK` lines (C131, C132) | left: "the triage's answer to items 34 and 461" names an answer, not an open item.

## Left for the coordinator, not done

- `coordinator/tools/byte-oracle/oracle.sh` | its corpus takes the gate's atomic programs | climb batch 42c, K4.worker.1 and K4.skeptic.1 | `PLAN.md`, "The machinery, between runs (not rungs)".
- `compile-ladder/repair-r1-atomic-static/run-subset.sh` | step 7's driver links a program that imports a library component outside the fourteen, R-1594 | climb batch 42c, P.worker.1 and P.skeptic.1; climb batch 39, K.worker.5 | `PLAN.md`, "The machinery" and "Work that can start now", climb batch 39's K.worker.5.
- The batch script's gather and the planner's sections | lint a row that a skeptic extends; read each cited symbol at the branch head; name the file that one display replaces | climb batch 42c, gather.1, review.1, Z3.worker.4 | `PLAN.md`, "Work that can start now", climb batch 42c's line.
- `explorations/compile-ladder/gate/suite-compiled.tsv` | `tests/IntegerConversionsWalk.fss` and `tests/WrapOperatorsRungD.fss`, after R-1293's and R-1277's repairs | climb batch 42c, I.worker.4 | `PLAN.md`, phase 4, the test edits' line.
- The earlier lines of "Work that can start now" for tools, the batch script and its manual: no commit between the base and `369be63bc` touches `coordinator/tools/` (but `distance/shadow-patch.py`, which no PLAN line names), `climb-batch-workflow.js`, `climb-batch-workflow.md` or `run-subset.sh`, so none became done in this range, and each keeps its line. Climb batch 37b's `TypecaseTypeOnlyElementWalk.fss` is on step 7's list (`suite-compiled.tsv:311`), and no PLAN line names it.

## The fix round

- C61 / C141, item 709 | "Its cost" now reads "the claims of rung P's tests cut from F-357, F-130, F-505 and F-97", and "Home" names "F-357, F-130, F-505, F-97" in place of F-581, which this round removed | ground: `check.md`, C61, coverage.
- C135, item 698 | Home gains F-573, the entry that marks the landed (b) as a worker's choice | ground: `check.md`, C135, routing.
- `PLAN.md:250`, his go's line | the reason for the cut is corrected to "stale, overtaken by his review at 09:50 UTC on 2026-12-20", here and in PLAN-history's summary line | ground: `check.md`, the routing writer's "Not in owed.md".
- `mech-1.md`: every check passes; no change. `cold-read.md` reads the entries writer's text; none of it is in my homes.

## Set by the workflow, sources, and the coordinator's changes

- "Needed by" set by the workflow: item 709, "the benchmark suite's design, and before it any rung that builds a pinning program", as `owed.md` C141 gives it. Item 698's "Needed by" is the review's (the list for run 4, item 4), not set here.
- No item moved to (a).
- Defaults: item 709's "the four stand until he answers" is the review's ("Until you say, the four stay"); no default of his. The research line's landed readings are the fork lines' own defaults.
- Run 4's name, "climb batch 42d", follows the series and the base build `/home/user/fortress-base42d`; no record names it yet.
- `HELD.md:98` cites `PLAN.md:141`; that line keeps its number, so nothing is repointed.
- For the coordinator: `BOOT.md` needs run 4 as the next run, item 709 put to him (rung P first, C181), the three questions in research, and the base build at `8d7128af67`. `HELD.md` needs no change for the routing.
- The mechanical checks (`plan-moves.py`, `queue-check.py`) need an approval in this session and were not run. By hand: `diff` of PLAN before and after gives exactly the hunks above, and each line that left or changed is found whole in PLAN-history (`grep -x -F`).
