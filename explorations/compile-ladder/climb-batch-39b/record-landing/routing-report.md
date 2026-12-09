<!-- The routing writer's report for climb batch 39b's record landing: what PLAN, PLAN-history and the review queue hold after each change of owed.md whose writer is routing, with its ground, and what is left for the coordinator. -->

# The routing of climb batch 39b's landing

The landing is `2f1b01c2d` (2026-12-09, from `git log -1 --format=%cs`). The lines are those of PLAN.md at `b9bc77376`, before the edits. Each line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under the new heading "Climb batch 39b's landing, 2026-12-09", and under the heading it stood under: "Where we stand", "Phase 4. The switch-over", "Phase 5. microGPT compiles" or "Off the path, parked". That section opens with the landed line: "- **Climb batch 39b**, phase 4's 27th batch, landed 2026-12-09 at `2f1b01c2d`; its review is `reviews/batch-39b-review.md`."

## The changes of owed.md

- C63 | PLAN.md:9, "Runs." | rewritten | run 2's three 7 of 7 (`climb-batch-39b/gate/summary.txt`); the four programs that run since run 2 (`OneLibraryRunMatrixRead`, `OneLibraryRunWholeVectorAssign`, `OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow`, each present); the ladder after run 1, 27 of 53 (`plan-39/probes/ladder-after-run-1.md`, `7475cd239b`); the count after run 2 is the coordinator's step (RECORD.md, "Left for the coordinator"). The Fable C5's "at that landing" became "at run 1's landing", since the line now names run 2.
- C64 | PLAN.md:10, "The live thread." | rewritten | "At the last landed gate, climb batch 39b's (`2f1b01c2d`, run 2 of ...)", its gate folder, and `reviews/batch-39b-review.md` as the last review.
- C65 | PLAN.md:11, "Landed." | rewritten | twenty-seven batches, to climb batch 39's run 2, climb batch 39b (`2f1b01c2d`, 2026-12-09).
- C66 | PLAN.md:12, "Next." | rewritten | run 3, climb batch 39c, rungs D, O, T and V (`CLIMB-BATCH-39.md:592`), R-996 in D at his word of 15:07:33 UTC; the steps due before run 3's launch, from the review's section of that name, steps 2 to 4 and Part 3, less the ledger's rewrites that this landing makes (see "The fix round").
- C68 | PLAN.md:46 | moved | R-1171 closed by `c27be3936`.
- C69 | PLAN.md:47 | moved | R-1173 closed by `c27be3936`.
- C70 | PLAN.md:48 | moved | D2 and wall 5 became R-1363 and R-1364, both closed by `c27be3936`.
- C71 | PLAN.md:49 | rewritten | to its open part: the ladder run again on run 2's landed build, its count reported to him (the review's steps due, step 3); the sentence on each wall's own test cut, since the target's walls are built; his words on timing kept.
- C73 | PLAN.md:51 | moved, the landed line written | the batch's own line. In its place stands the line of the next planned run, "**Climb batch 39c**", not in the landed form, so that `update.py` takes it as the next batch (see C84).
- C75 | PLAN.md:58, step 3 | rewritten | the sentence on R-1173 cut; R-1173 closed.
- C76 | PLAN.md:80, Q-walk | rewritten | "the devices for R-395, R-511, R-1211 and R-1249 and `asif`" became "the device for `asif`", and "R-437's walk half, 395, 511 and 1083" became "R-437's walk half and R-1083"; the four rows closed by `0bd4e6a5b`. Line 81 still names "Q-walk's device for `asif`", which agrees.
- C77 | PLAN.md:86 | rewritten | to its open part, R-1329 (NEGATIVE-VERIFIED, its claim read with `facts-extract.sh 'ledger:1329'`); its line stays in the list, since run 3's rung D takes R-1329 (`CLIMB-BATCH-39.md:324`).
- C78 | PLAN.md:87 | moved | R-1334 and R-1151 closed by `ea661910b`.
- C79 | PLAN.md:88 | moved | R-980 closed, walk's half by `0bd4e6a5b`, the checker's by `ea661910b`.
- C81 | PLAN.md:96, "The checker:" | rewritten | the clause on R-1295 beside R-1151 and R-1245 cut; both closed by `ea661910b`.
- C82 | PLAN.md:96, "The checker:" | rewritten, one sentence added | "Climb batch 39b's review adds (`reviews/batch-39b-review.md`, Part 1, finding 4): the checker's acceptance of `q: QQ = idg(0.5)` and `u: NN32 = idg(5)` for `idg[\T\](x: T): T`, which walk refuses, its row filed after its run on the landed build (settled by P-173 and `Specification/basic/inference.tex:75-90`)." The row is not filed at `b9bc77376` (no ledger line holds `idg(0.5)`), so the line names it without a number.
- C84 | PLAN.md:98, "The code generator:" | rewritten | "R-996, the order of a class's methods by identity hashes;" and judge-gate.2's whole sentence cut; both now stand in the new line of climb batch 39c in phase 4's step 2 (PLAN.md:48), with his words of 15:07:33 UTC from `BOOT.md` and the review's "else climb batch 40".
- C85 | PLAN.md:98, "The code generator:" | rewritten | climb batch 39's review's sentence on the `namesStaticParameter` probe cut; rung S ran it, and no run reaches such an arm (RECORD.md, "Left for the coordinator").
- C86 | PLAN.md:99 | moved | R-1333 closed by `c27be3936`.
- C89 | PLAN.md:106, R-701's line | rewritten | "R-307's run-time size waits until after the switch-over." cut; R-1173 holds it, closed by `c27be3936`.
- C90 | PLAN.md:132, phase 5 | rewritten | "the APL base's `typecase` (R-340), by reading" became "the APL base's `typecase`, by reading against R-340's shapes: a `typecase` body compiles (`compiler_tests/TypecaseBodyCoerceRungG`), and which other shape of R-340 the base meets is not traced". R-340's claim now names a tuple clause spread into a call and other shapes (`facts-extract.sh 'ledger:340'`).
- C91 | PLAN.md:210 | moved | R-983 closed by `c27be3936`.
- C92 | PLAN.md:214 | rewritten | R-1025's clause cut; closed by `0bd4e6a5b`.
- C100 | review-queue item 30 | rewritten, kept open in (b) | "Landed:" gains "Since climb batch 39b's rung S (`c27be3936`) the compiled path runs such a call too: the code generator instantiates the callee when the call runs, the size read off the value (F-456; `compiler_tests/NatOpenRun`)."; "Its cost:" now reads "It holds the library's `array[\E\](x)`, two lines of the model's sized-types diff, and the code generator's call at an opened size, which another way also undoes." The default, "way 4a, as built", and "Needed by: the switch-over" stay.
- C101 | review-queue, new | filed as item 649, in (b), "How batches run" (now 2) | the walk check timed program by program against its own last run. Default as landed: P-30 as it reads. Needed by: climb batch 39c's commit stage (set by the landing workflow). The head gains the group "Before climb batch 39c's commit stage" with its one line, and the count goes from 24 to 25.
- C102 | review-queue, new | filed as item 650, in (a), "Settled or stale at a landing" (now 3) | the numerals audit's open question 1, settled by P-173 and `inference.tex:75-90` (the review, Part 1, finding 4); its home names PLAN's checker line, where the row goes after its run.

The changes whose writer is `none` (C67, C72, C74, C80, C83, C87, C88, C93 to C99, C103 to C123) leave their lines as they are, for the reason that owed.md gives. `checks.md` names no note without an INDEX line and no citation of PLAN by line number in the record's own files, so there is no INDEX line to add and no citation to repoint.

The `LOOK` lines of `plan.md` are all handled: PLAN.md:12 by C66; :46, :47, :87, :88, :99 and :210 moved by C68, C69, C78, C79, C86 and C91. `plan.md` lists no `DONE` line.

## The fix round

- C86 | PLAN.md:93 | the line break restored | the move of line 99 had joined the library's line (C87, kept) to the end of the code generator's line; "- The library: R-1273 ..." stands again as its own line, word for word as at `b9bc77376` (check.md, C86; `plan-moves.py`'s one failure).
- C66 | PLAN.md:12, "Next." | rewritten | "R-996 and R-1280 rewritten in the ledger," cut: they are C49 and C50 of this landing (check.md, C66).
- C81 | PLAN.md:93, "The code generator:" | rewritten | R-1245 put back on a line of PLAN, since the cut clause was its only one and the row is open: "...; R-1300, a generic dispatch at a tuple or arrow static argument; and R-1245, an array literal, which the checker accepts against the one library and the code generator has no case for." (check.md, C81; the row's claim, `facts-extract.sh 'ledger:1245'`).
- PLAN.md:48, the line of climb batch 39c | rewritten | judge-gate.2 cut to its open part: "the candidates of `narrowingBridges`' tie taken in their declarations' place order, its test first (...)"; the traced site is in R-996's notes by C49 (check.md, "The routing writer's 'Not in owed.md'").

`queue-check.py` and `check-index.sh` passed; `cold-read.md` reads the entries writer's text only.

## Not in owed.md

- PLAN.md:192 (new), under "Work that can start now, with no decision" | a line written | kind: left for the coordinator | ground: RECORD.md, "Left for the coordinator", judge-gate.3, a change of the batch script (`climb-batch-workflow.js:2343`, `:1274-1275`), also the review's process finding 2 and owed.md's C148; not done, since the script's only commit after the base is `9ae1a6f08b`, P-30's limit, and `expectedMoves` still comes from the rungs' manifests alone. PLAN held no line for it.
- PLAN.md:48 (new), phase 4's step 2 | a line written | kind: the next planned batch | ground: the brief's rule that a planned batch that has not landed keeps or gets its own line in its phase, and C84's "run 3's line or section D". It holds run 3's four rungs (`CLIMB-BATCH-39.md:592`), R-996 at his word, and judge-gate.2's open part, the place order of `narrowingBridges`' candidates with its test first, from PLAN.md:98 (cut to that part in the fix round).

## Left for the coordinator, not done

- `explorations/coordinator/climb-batch-workflow.js`, the gate's declared leavers: a judge's ruled leavers taken into `expectedMoves`, or a delisting land ruling counted as a repair of the list | left by climb batch 39b's record (judge-gate.3) and review (process finding 2) | PLAN.md:192.
- The lines of earlier reviews under "Work that can start now, with no decision", PLAN.md:176 to 191 and 193 (climb batches 11, 12, 16, 17, 20, 21, 21b, 22c and 34b's reviews, and climb batch 39's K.worker.5 for `run-subset.sh`) | none built in `c065187c3..b9bc77376`: the commits in that range under `coordinator/tools/`, the batch script, its manual and `suite-compiled.tsv` touch only P-30's limit, the README of `suite-compiled` and the list's programs | each keeps its line.

Checked and done: `tests/TypecaseTypeOnlyElementWalk.fss`, owed back on step 7's list by climb batch 37b's review, is on it (`explorations/compile-ladder/gate/suite-compiled.tsv:217`); PLAN names it nowhere, so no line moves.

## Set by this workflow, and for the coordinator

- "Needed by" set by the landing workflow: item 649, "climb batch 39c's commit stage, which runs the walk check".
- Kinds that owed.md marks as set by the workflow: item 649 consequential (C101).
- Moved to (a): none to "Answered by a decision of his". Item 650 is new in "Settled or stale at a landing"; it cites P-173 and `Specification/basic/inference.tex:75-90`, no word of his.
- Defaults that the record does not hold: none. Item 649's default is P-30 as it reads.
- The new head group "Before climb batch 39c's commit stage" is not one of PLAN's phases; it is there because item 649's "Needed by" comes before the switch-over's.
- For the coordinator: `BOOT.md`, "His word of 15:07:33 UTC on 2026-12-09", says that the delisted program returns "once the order is deterministic"; owed.md's C136 says that this is false, since the library's repair is needed too. The open suggestion there is now item 649. `HELD.md` needs no change from this routing.
- For the coordinator: when C60's row for the `idg` acceptance is filed, its number goes onto PLAN.md:91 (the checker's line) and into item 650's home.
- For the coordinator: the review's process findings 1, 3 to 5 and 7 to 9 (owed.md's C147, C149 to C155) have no line in PLAN. Only judge-gate.3, which the record lists, got one here.
