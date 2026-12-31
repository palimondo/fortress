<!-- The routing writer's report for the record landing of climb batches 43, 44 and 44b: one line for each change of owed.md in PLAN, PLAN-history, the review queue, INDEX and other notes, then what the sort missed, what is left for the coordinator and not done, and the points that the brief asks for. -->

# The routing writer's report

PLAN line numbers are those after this round, unless a line says "old". Each old line of PLAN that moved or changed stands word for word in `PLAN-history.md`, "Climb batch 44b's landing, 2026-12-24" (from line 6016). I copied those lines out of PLAN before the first edit.

**The checks did not run.** This session may not start Python or `check-index.sh`, so I ran neither `plan-moves.py`, nor `queue-check.py`, nor `check-index.sh`, nor `facts-extract.sh`. I read the first two scripts' rules (a part of each) and compared by hand: the lines that left PLAN against the lines copied, the open items against the queue's counts (58), and PLAN against the numbers of the rows that closed (none is left). `checks.sh` has to confirm it. Its round 1 passed (`mech-1.md`).

## The fix round

- C200 | PLAN:9 | rewritten: `Generator2Demo` met its limit by the machine's speed and a limit of 600 s, since raised to 1,800 | `climb-batch-44/JUDGE-gate.md`; `rung-team-demos/run-demos.sh:33-35`
- C209 | PLAN:85 | rewritten: R-1286 and R-1292 are free, since item 632 was settled at way (a). This answers the `LOOK` line; the item stays named as settled | `review-queue.md:828`
- C229 | PLAN:204 | the pointer to F-634 cut | F-634 no longer says what is left to gain
- C238 | PLAN:211, item 2 | rewritten: `fortress.disable.contravariance` added | `reviews/batch-44-review.md`, section 2, 5; `ProjectProperties.java:358`
- C238 | PLAN:211, item 6 | its open half added | the review's list; `tools/gate-beside.sh` starts microGPT's compiled check with no regard to step 7
- C247 | item 713 | his answer to item 715 cited, as `check.md` advises. The sentence on varargs marked as the batch's choice: `check.md` fails the same claim in P-173 (C192) | `review-queue.md`, item 715; `CLIMB-BATCH-44.md:33`

The other `LOOK` lines stay: PLAN:80, items 34 and 461 are the ground of a rule (C243); PLAN:86, items 34, 461 and 698 (C211); PLAN:262, its four items are named as settled (C244).

The old text of each PLAN line stands in PLAN-history since round 1. The words that this round replaced in PLAN:9, :204 and :211 were round 1's own.

## The changes of owed.md

PLAN:

- C200 | PLAN:9 | rewritten: the times of climb batch 44b's gate, 151 s under walk and 249 s compiled | `climb-batch-44b/gate/summary.txt`
- C201 | PLAN:11 | rewritten: climb batch 44 is closed, the last gate is 44b's, distance 0 and count 0 | the same, and `distance.txt`, `checker-count.txt`
- C202 | PLAN:12 | rewritten: climb batches 43, 44 and 44b counted | the landings
- C203 | PLAN:13 | rewritten: next is climb batch 45, the clean-up of the compiler, then the unboxing. It opens with the words that `update.py` reads when no batch line is planned, since no record of climb batch 45 is in this tree | `update.py:277-283`
- C204, C205, C206 | PLAN-history:6016 | the three batches' lines in the landed form, with their rungs and closed rows; old PLAN:129-130 moved | the three `RECORD.md`; see "Commits of the landed lines"
- C207 | PLAN:165 | rewritten | both runs landed
- C208 | PLAN:63 | rewritten: R-1299 gone; R-1250 does not wait for the names work | R-1299 closed
- C209, C210 | PLAN:85 | the clauses of the closed rows moved; R-1693 and R-1745 added; the two forks point to review-queue items 717 and 718 | the ledger
- C211, C212 | PLAN:86 | the clauses of the closed rows moved; R-1744 added. R-1558's reason named R-1080, which closed; it names R-1705 now | the ledger; `reviews/batch-44b-review.md`, section 4
- C213, C214 | PLAN:87, with 88-92 | the clauses of the closed rows moved; the ten rows and R-1744's half added as five sub-lines | the ledger; the two reviews
- C215 | PLAN:93 | rewritten | R-1654, R-1677 and R-1681 closed
- C216 | PLAN:94 | rewritten | rows closed; step 7's list holds the programs; `NatValueZZ32Walk.test` has the new key
- C217 | PLAN:98 | rewritten | R-1638 closed
- C218 | PLAN:105 | rewritten | R-882 closed
- C219 | PLAN:112 | rewritten | R-1570 closed
- C220 | PLAN:128 | rewritten: R-1711 and R-526 for R-340; R-537 at its new claim | the ledger
- C221 | PLAN:197 | rewritten | R-340 closed
- C222 | PLAN:194 | rewritten | R-882 and R-1067 closed
- C223 | PLAN:235 | rewritten: R-1299 gone, and R-1250 with it | C208's ground
- C224 | PLAN:315 | rewritten | R-757 closed
- C225 | old PLAN:183 | moved | R-1495 closed
- C226 | PLAN:201 | rewritten: the eight defects and rung 10 gone | R-1602 to R-1609 closed
- C227 | PLAN:202 | rewritten to (1) to (4); depends on none | `7ab68ae34c`
- C228 | old PLAN:199 | moved | climb batch 43's rung Q
- C229 | PLAN:204 | rewritten: the target and what is left to gain | `a753eff0a0`
- C230, C231 | old PLAN:201-207 | moved | `82a6177fb4`, `d64982b2c4`; the page by C257
- C232 | old PLAN:208 | moved | climb batch 43's rung D
- C233 | old PLAN:214 | moved | `ff6e636868`
- C234 | PLAN:210 | rewritten to its eight open items | `reviews/batch-43-review.md`
- C235 | PLAN:214 | rewritten: depends on none | `d64982b2c4`
- C236 | PLAN:215 | rewritten: the question on R-340 gone | R-340 closed, R-1690 still fails
- C237 | PLAN:222 | rewritten: R-1712 for R-1620 | the ledger
- C238 | PLAN:211 | new line, climb batch 44's list; corrected in the fix round | its review
- C239 | PLAN:212 | new line, climb batch 44b's list | its review
- C240, C241 | old PLAN:250-256 | moved; filed as items 717 and 718 | C249, C250
- C242 | old PLAN:471-473 | moved with its heading | item 714 answered
- C245 | PLAN:289 | rewritten: A3.worker.4 gone | `tests/typeParamShadowing.fss` is on step 7's list

The review queue:

- C247 | item 713 | moved to (a), "Settled or stale at a landing", **not** to "Answered by a decision of his" as the sort asks: the brief takes an item there only with his word on that same item, and none is on record. The line says so | P-173, `d64982b2c4`
- C248 | item 714 | moved to (a), "Answered by a decision of his" | his words "take its new default", about 00:30 UTC on 2026-12-24 (`HELD.md:27`)
- C249 | filed as item 717 | R-1700
- C250 | filed as item 718 | R-1713
- C251 | the head and the themes | 58 open items as before; the themes hold 10 (numbers) and 6 (the checker's typing)
- C252 | item 621 | rewritten | R-528
- C253 | item 6 | rewritten: R-546 holds the departure | `ff4132d935`
- C254 | item 180 | rewritten | `7ab68ae34c`
- C255 | items 712 and 713's second case | rewritten. The sort says that `300 + b` is 500. The gated test gives 301 for a `b` of 1, so the line says that | `tests/SmallIntegerTypes.fss:263`

INDEX and the notes:

- C257 | `pages/checker-explained.html:185` | one sentence at the head of section 3 | F-599
- C258 | INDEX, after line 753 | four INDEX lines | the notes' headers
- C259 | `climb-batch-44b/JUDGE-gate.md:40` | a note under the sentence, the judge's text kept | `reviews/batch-44b-review.md`, section 2
- C260 | `map/spec-to-implementation.md:211`, `:262` | `DeclarationChoice.scala` added beside `Functionals.scala`, which still checks the call | `DeclarationChoice.scala:121`
- C261 | `record-growth/rungs.csv` | thirteen rows; the labels are mine | the two records; the phases by the sort
- C262 | `tools/link-check/known.tsv` | the two lines gone. I did not run the class check. The review ran it over folders that this gate kept and names only R-1698 and R-1696 as found | `reviews/batch-44b-review.md`, section 4
- C263 | `tools/old-fortress.sh:7-8` | the comment rewritten | `climb-batch-44/RECORD.md`
- C264 | `process-engineering/cache-sharing.md:5` | one line at the head | F-100, F-101, F-589
- C265 | `process-engineering/build-efficiency.md:50`, `:246` | one sentence at each | the same

## Not in owed.md

- PLAN:85, the checker's line | kind: built | the clause of climb batch 42d's rung N: one function for a numeral's default type, and `ZZ32`'s bounds read from the table. Moved | `Naming.integerDefault`, `TypeWellFormedChecker.scala:247`; both by `82a6177fb4`
- PLAN:85 | kind: stale | R-1639 is walk's half alone. Rewritten | R-1639 as rewritten in the ledger
- PLAN:86, walk's line | kind: built | the set `g` of `VarargsExpansionMeetThird` moved into a walk test. Moved | `tests/VarargsExpansionDispatch.fss:8-10`, `c6cb96b66b`
- PLAN:87, the code generator's line | kind: built | the range test of `numberAsZZ32` and its three siblings. Moved | `FZZ.java:67`, `82a6177fb4`
- PLAN:87 | kind: built | the cast after a cell's read made one. Moved | `VarCodeGen.castCellValue`, its three callers; `reviews/batch-44b-review.md`, section 5
- PLAN:9 | kind: stale | "The 52 team demos reach their end on ... each run": `Generator2Demo` met its time limit at climb batch 44's gate. A clause added | `climb-batch-44/gate/summary.txt`
- PLAN:94, a clause | kind: left for the coordinator | rung D's left-out programs, for `tests/CrossComponentDispatchWalk.fss` | `coordinator/CLIMB-BATCH-43.md`, "After the landing"; the file has not changed since 2026-12-22
- PLAN:95 | kind: left for the coordinator | six programs for step 7's list | `climb-batch-44b/RECORD.md`; none is on `suite-compiled.tsv`
- PLAN:96 | kind: left for the coordinator | two programs refused compiled, the reason not looked for | the same
- PLAN:97 | kind: left for the coordinator | R-1506's gated test | the same
- PLAN:213 | kind: left for the coordinator | the class check as a step of the gate | `climb-batch-44/RECORD.md`; `batch-roles/gate.md` does not name it
- INDEX:730 | kind: stale | "which wait for the curator", of items 713 and 714. Rewritten | C247, C248

## Left for the coordinator, not done

- `explorations/compile-ladder/gate/suite-compiled.tsv` | six programs to add | climb batch 44b's record | PLAN:95
- `tests/IntegerOrderNumerals.fss` and `NumberOrderListDeclarations.fss` | why the compiled path refuses them | climb batch 44b's record | PLAN:96
- R-1506 | a gated test from its probe, then the close | climb batch 44b's record | PLAN:97
- `ProjectFortress/tests/CrossComponentDispatchWalk.fss` | the programs that rung D's section left out | climb batch 43's plan | PLAN:94
- `coordinator/batch-roles/gate.md` | the class check as a step, report only | climb batch 44's record | PLAN:213
- The places that still empty a caches folder (P-211) | one by one | climb batches 44 and 44b | PLAN:202, (2)
- `coordinator/tools/ledger.py:550` | `close` refuses a unit-test class as its test | climb batch 39c | its line under "Work that can start now"
- `coordinator/tools/ledger.py:1345-1364` | `xxx-gone` compares file names, not whole paths | climb batch 42b | the same
- `coordinator/tools/batch-measures.py:52` | the library order as agents run it is not read | climb batches 21 and 21b | the same

Done, seen in the tree, and with no line in PLAN:

- the `touch` in `gather.md` and in the manual;
- P-150's exception, one step of the gate in one JVM, which the entry holds;
- the two limits of 900 s (`3a29988923`);
- climb batch 43's judge-gate.1, a count of tests that fell for a good reason, which a judge can clear (`judge-tree.md:22`);
- climb batch 43's judge-gate.2, only what a repair can change runs again (`climb-batch-workflow.md:143`);
- `TypecaseTypeOnlyElementWalk.fss`, back on step 7's list (line 360).

Not checked: the older lines under "Work that can start now" that ask a change of the batch script or its manual, from climb batches 11 to 42c. The roles were rebuilt on 2026-12-23, and I compared only the ones named above. Those lines stay.

## Points that the brief asks for

**Commits of the landed lines.** `owed.md` and `run.env` give `8e093244db` as climb batch 44b's landing. `update.py:171-173` stops unless the landed commit records the gate's `summary.txt`, and `8e093244db` holds only a ledger edit. So the landed lines, "The live thread", "Landed" and `rungs.csv` name the commits "Record the gate's tables": `b4db3ba6be` for climb batch 44 and `54cdbf9971` for climb batch 44b. PLAN-history names the later ledger commits beside them. `c6a052e766` is that commit for climb batch 43.

**"Needed by" that I set:** none. Items 717 and 718 take PLAN's words.

**Kinds that `owed.md` marks as set by the workflow:** items 717 (C249) and 718 (C250).

**Items moved to (a):** 713, by P-173 and `d64982b2c4`, with no word of his on the item; 714, by his word of about 00:30 UTC on 2026-12-24.

**Defaults that the record does not hold:** item 717's second half, `give(one, true)`; the item says "no default on record". Items 717 and 718 have no size for their cost, and say so.

**The long text of items 713 and 714** left the queue. Their settled lines point to it in git (`4c2932f31`) and to the probe's report. The sort asked for P-165's history as its home; that file is the entries writer's.

**For the coordinator:**

- `BOOT.md:32`, `:39` and `:43`: the record landing of climb batches 43, 44 and 44b is made.
- `HELD.md:27-28`: item 714 is closed at the exact value. Items 717 and 718 are new.
- Item 717 asks for a count of calls before it goes to him (`reviews/batch-44-review.md`, its list, item 14). No line of PLAN but the item holds this.
- When climb batch 45's record is on `main`, PLAN needs its line under phase 6, and "Next." changes with it.
- Climb batch 45's plan takes some rows of PLAN:85-88 and :210-212 (`reviews/batch-44b-review.md`, section 9). They leave PLAN when it lands.
- C323: the landing tools give the sources of the last batch alone.
