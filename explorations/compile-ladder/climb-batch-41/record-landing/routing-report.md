<!-- The routing writer's report for climb batch 41's record-landing: each change of owed.md for the routing, with its file, line, action and ground, then the lines that the sort missed, the items left for the coordinator that are not done, and the "Needed by" lines and defaults that the routing set. -->

# The routing of climb batch 41's landing

PLAN line numbers are those at `aab44a09c`, before any change. Each line that left PLAN or changed in it stands word for word in `PLAN-history.md`, under "Climb batch 41's landing, 2026-12-12" and the heading that it stood under. That section opens with the batch's line in the landed form: phase 4's 32nd batch, landed 2026-12-12 at `b8fccfd90`.

## The changes of owed.md

- C58 | PLAN.md:9, "Runs." | rewritten: the walk check's times are now climb batch 41's (35, 30 and 24 s, 89 s, on the 2.30 GHz host, a probe beside C4); the compiled sentence states the three quick checks 7 of 7 compiled, and that the full checks compiled have not run on the landed tree; "Phase 4's step 2 takes its walls" cut. The sentence that `update.py` reads ("On the compiled path, microGPT's 18 components stop at name resolution ...") is kept | `gate/summary.txt:169-181`; F-491; review, findings 1 and 5.
- C59 | PLAN.md:10, "The live thread." | rewritten: the last landed gate is climb batch 41's (`b8fccfd90`), distance and count 0 | F-53.
- C60 | PLAN.md:11, "Landed." | rewritten: thirty-two batches, to climb batch 41 (`b8fccfd90`, 2026-12-12) | the landing.
- C61 | PLAN.md:12, "Next." | moved; new line: no batch is planned yet, its first item P-189's rename, and the steps due before its launch (findings 1 to 3 to him, the base build at `b8fccfd90`, the full checks compiled, the steady step, the ladder) | review, "The steps due before the next launch".
- C62 | PLAN.md:42, phase 4's opening | rewritten: "it is not reached (F-358, F-396)" replaced by what stands: a matrix product compiled on the one library runs in the gate (`OneLibraryRunMatrixProductLeaf`; F-506), and `DOT` runs compiled in C4's step at the commit stage's check, outside the gate (F-41). Whether the milestone is reached is left to the coordinator | owed.md's ground.
- C63 | PLAN.md:46, step 2's second target | moved | the target is reached at this landing (`gate/summary.txt:175-181`).
- C64 | PLAN.md:48 | rewritten to its open part: the ladder after each landing and P-87's rule; the compiled check is now the commit stage's | `plan-41/gate-step.md`.
- C65 | PLAN.md:50, step 2's third target | moved, with its landing recorded in PLAN-history's landed line and its "Landed" and defaults bullets (the nine reserved points, forks G1, R1, P0) | RECORD.md, "Points to report".
- C66 | PLAN.md:52, the batch's rungs | moved | every row it names closed.
- C67 | PLAN.md:53, the commit stage's compiled check | moved | applied to the workflow and run at this landing.
- C69 | PLAN.md:59 | rewritten: its last sentence on F-491's walls cut; R-1161 and R-995 stay | F-491.
- C70 | PLAN.md:61, step 3 | rewritten: no program has a checker site (F-58); the owed run added: `FULL=1 run3.sh <base build> landed`, expected 40, 40 and 14, a new row if the APL program's full check fails | review, finding 7; RECORD.md, "Left for the coordinator".
- C71 | PLAN.md:70 | rewritten to its open part: R-1063's clause and the last sentence cut; no clause tells what closed | `1c23053c8`; F-492.
- C73 | PLAN.md:88, the checker's line | rewritten: climb batch 40b's R-1441 clause (rung N) and R-1436 sentence (rung D) dropped; R-1465 and R-1468 kept | `1c23053c8`, `cd55a3573`.
- C74 | PLAN.md:89, walk's line | rewritten: 40b's "R-470's walk half" item cut from W1's list and joined to R-1467's clause, with the respelling of `ReflectTest.fss:175` kept | R-470 closed; R-1467.
- C75 | PLAN.md:89, walk's line | rewritten: R-1462's clause added, its text from row 1462's notes; plan-change.md section 5's D-3 sentence not put on phase 6's line | review, finding 10.
- C76 | PLAN.md:90, the code generator's line | rewritten: the clauses on R-1460, on R-1435 with R-1457, and on R-1455 dropped; `PLACE_ORDER`'s citation now `CodeGen.java:1369-1377` (checked in the tree); "or a repair on the merged tree" cut from T's clause | `c731a5355`.
- C80 | PLAN.md:93 and after | a line for the parser added after the specification's line, with R-1470 | gather.2; review, finding 10. The list's form is the coordinator's (C164): a line of its own, not R-1470 on the checker's line, since the parser is shared by both paths.
- C84 | PLAN.md:114 | rewritten: "Under the checker no program has a site (F-58)"; no clause tells what closed | R-1441 closed.
- C85 | PLAN.md:115 | rewritten to "Which program the phase's exit means is not stated here: the record leans to C4 (P-9, P-10)."; plan-change.md section 4's claim on the APL program's full check not applied | review, finding 7.
- C86 | PLAN.md:130, phase 6's opening | rewritten: F-488's measurement in the past, its walls unnamed; the probes' floor F1 (12.7 to 14.4 ms, 113 to 127 times, slower at four threads) and the steady step as the next measurement added. Fix round: the ratio corrected from 89 to 113, since 89 is "F1 at `whole`", not F1 | review, section 6, finding 6.
- C87 | PLAN.md:132 | rewritten to its open part: the knob built (F-506; P-186); what stays is P-186's dynamic grain, the knob's value measured at one and four threads, and item 658; the Java model's and the leaf patch's figures kept; the closed item 523's sentence cut. Fix round: the Java model's sentence now names its own shape, the product split to single elements, and blocks of 16 as the case nearest the knob, since "that" had lost its referent | `47804212ca`; F-356.
- C88 | PLAN.md:133 | moved | R-1460 closed by K.
- C89 | PLAN.md:134 | moved | R-1461 closed by T; R-1462 on walk's line (C75).
- C90 | PLAN.md:135 | rewritten: F-497 named for the scratch store's figure; F-500, F-501 and item 661 added | owed.md's ground.
- C91 | PLAN.md:136 | rewritten: F-498's 11 to 14 %, F-497 and item 661 added | owed.md's ground.
- C92 | PLAN.md:137 | rewritten: F-498's pointer added | owed.md's ground.
- C93 | PLAN.md:142 | rewritten: the grain is now the knob, 16 where unset, `RangeInternals.fss:21` (checked in the tree); F-506; P-186 | owed.md's ground.
- C94 | PLAN.md:203, R-640 | rewritten: it overflowed in 8 of 12 runs once and does not reproduce at `76ef521a45`, 12 of 12 before and after rung T (row 640, read now) | row 640.
- C95 | PLAN.md:227, `where` clauses | rewritten: R-470 replaced by R-1465 and R-1467 | `cd55a3573`.
- C97 | review-queue item 657 | rewritten, stays open in (b): climb batch 41's 89 s and the 97 s estimate added; the review's way "kept open until a landing on the 2.10 GHz host" and its recommendation (a) added; home gains the review and item 662; "Needed by" kept as it was. Its head line updated. Fix round: the halved second step is now marked as a reading scaled by the clock across two hosts, inferred and not measured | review, finding 1 and section 6.
- C98 | review-queue, new | filed as item 662, under "How batches run" (now 3): P-30's per-program comparison, ways (a) as built, (b) a clock-scaled ratio, (c) the base's programs on the same host; default (a), as landed; recommended (c) | review, finding 2.
- C99 | review-queue item 660 | rewritten, stays open in (b): "Landed" now (a) by rung P (`7bb4fe9fc9`), R-1469 `CONTESTED`; finding 3's question added to its text, ways and cost; home gains R-1469, F-505, P-186, rung P's report, the review and PLAN's list; new "Needed by" | review, finding 3.
- C100 | review-queue item 658 | rewritten, stays open in (b): "Landed" now (a) by rung G (`47804212ca`; F-506); new "Needed by". The review's corrections close it "as landed"; the item states itself consequential, so it stays open (C167) | the queue's rule for a consequential default.
- C102 | review-queue.md:3-23, the head | rewritten: the group "Climb batch 41" removed; 657 and 662 under "Before the next landing's walk check" (2); 658 under a new group "Before the steady step's measurement on the landed tree" (1); 660 under a new group "Before the rung that takes R-1469's repair or P-186's dynamic grain" (1); 33 open items. Fix round: the group heading "**Before the switch-over** (...)" had been joined to item 660's line, so items 21, 30, 35, 212 and 281 stood under the wrong group. The heading is restored on its own line before item 21 | the items' "Needed by" lines.
- C103 | review-queue item 634 (`:168`) | rewritten: "under the checker no program has a site (F-58)"; its array-design question stays open | F-58.
- C108 | INDEX.md:803 | rewritten: the probe's finding in the past, on its tree, and fixed by climb batch 41's rung K (F-490) | F-490.
- C109 | INDEX.md:804 | rewritten: the probe's finding in the past, fixed by rung C, its pointer to F-503 | F-503.

Changes of owed.md with writer none, left as they are: C68, C72, C77, C78, C79, C81, C82, C83, C96, C101, C104, C105, C106, C107, C110.

`checks.md` names no note without an INDEX line and no citation of PLAN by line number in the record's own files, so nothing was repointed. `plan.md` lists no `DONE` line. Its `LOOK` lines: `:12`, `:52`, `:114`, `:115` and `:133` are handled above (C61, C66, C84, C85, C88). `:83` and `:89` stay, since items 34 and 461 are cited there as a settled rule (C81, C82).

The fix round's `plan-moves.py` adds three `LOOK` lines on the new PLAN:
- PLAN.md:9, "Runs.", item 649 | stays: item 649 is cited for its answer, the form of the walk check (`6151fdbc4d`), a settled rule, beside the open items 657 and 662.
- PLAN.md:76 and :82 | stay: items 34 and 461 are cited as a settled rule (C81, C82).
- PLAN.md:185, climb batch 41's C.worker.4 | stays: it names the closed R-470 only as the case of a refusal test's form, and the form is still owed (see "Left for the coordinator, not done").

## Not in owed.md

- PLAN.md:189, "Work that can start now", climb batch 39b's judge-gate.3 | stale | rewritten: "Not built: the script's last change is `0f595ad34f`" was false, since the script changed at `7e315dfe7e`, `21e8e44f3c` and `9de45034c5`. Now: those changes are the compiled microGPT check and climb batch 41's block, and the leavers' path is still not built (`git diff 0f595ad34f HEAD` holds no change to it).
- PLAN.md:192, climb batch 40b's review.1 | stale | rewritten: its "Not built" clause was false in part. Climb batch 41's block gave rungs K, C, A and T the run of step 7's list (`9de45034c5`), but the script's standing briefs and the manual do not hold it. The review's price, 37 to 75 minutes a rung with nothing caught, is added (process finding 1).
- PLAN.md, "Work that can start now", new line | left for the coordinator | C.worker.4 and C.skeptic.4: the record's and the manual's form for a refusal test. RECORD.md, "Left for the coordinator"; review, finding 4.
- PLAN.md, "Work that can start now", new line | left for the coordinator | A.worker.2 and A.skeptic.2: `climb-batch-N/merged-tests/junit.sh:25` cleans `default_repository/caches` only. RECORD.md, "Left for the coordinator". The file's last change is `4e0f344216`, of 2026-10-08.
- PLAN.md, "Work that can start now", new line | left for the coordinator | gather.1: the manual's order rule. RECORD.md, "Left for the coordinator".

## Left for the coordinator, not done

- `explorations/coordinator/climb-batch-workflow.js` (the script) | a judge's ruled leavers into the gate's command | climb batch 39b's judge-gate.3 | PLAN, "Work that can start now", its line.
- `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh` (step 7's driver) | link a program that imports a `Library` component outside the fourteen; last change `98b3593c05` | climb batch 39's K.worker.5 | its line.
- `explorations/coordinator/tools/ledger.py` | take a `*JUTest.java` under `ProjectFortress/src` as `--test`; last change `7fb5e256db` | climb batch 39c's gather.1 | its line.
- The script's standing briefs and `climb-batch-workflow.md` | step 7's list at a rung that changes the compiled checker, and `expectedMoves` for a promoted listed program | climb batch 40b's review.1 | its line, now with climb batch 41's process finding 1.
- `climb-batch-workflow.md` and the batch record's form | a refusal test as an `XXX`-named `.test` over a plain component | climb batch 41's C.worker.4 | the new line.
- `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` | clean `caches-one` too | climb batch 41's A.worker.2 | the new line.
- `climb-batch-workflow.md`, "Gather" | the order rule's reading for rungs that share no file | climb batch 41's gather.1 | the new line.

Done: `tests/TypecaseTypeOnlyElementWalk.fss` is on step 7's list (`suite-compiled.tsv:258`), owed by climb batch 37b's review. No PLAN line names it.

The review's process findings 1, 2 and 3 are not in RECORD.md's list, and owed.md gives them to the coordinator (C159, C160, C161). I wrote no PLAN line for them; only finding 1 is named, on 40b's review.1 line. The workflow's routing flag (`climb-batch-workflow.js:1216`) and the scripts `mg-run.sh` and `mg-compiled.sh` are unchanged.

## Needed by, defaults and changes for the coordinator

- "Needed by" set by the routing, each marked "(set by the landing workflow)": item 658, the steady step's measurement on the landed tree; item 660, the rung that takes R-1469's repair or P-186's dynamic grain, whichever comes first; item 662, the next landing's commit stage. owed.md marks the last two as set by the workflow. For item 658 owed.md gives the speed run, and this report states it as the steady step's measurement.
- Two groups of the queue's head are new: "Before the steady step's measurement on the landed tree" and "Before the rung that takes R-1469's repair or P-186's dynamic grain".
- Defaults: item 660's second question has no default on record. As landed, the draws depend on the knob's value; the item says so. Item 662's default is the comparison as built, (a), as landed.
- No item moved to (a).
- POSITIONS and INDEX hold no answer of his on items 657, 658 and 660, and none on P-30's comparison across hosts.
- For the boot note (`BOOT.md`), the coordinator's: the steps due before the next launch (C174), which PLAN's "Next." now names, and the housekeeping (C175).
- For the coordinator: whether phase 4's first milestone is reached, since PLAN's opening now states what stands and not a verdict (C62).
- The writer did not run the checks, since running Python needs approval in this session. The workflow's first round ran them (`mech-1.md`): `plan-moves.py` and `queue-check.py` pass. `queue-check.py` did not catch the lost group heading (C102), since the group's count line stayed. The fix round's changes were not checked again in this session.
