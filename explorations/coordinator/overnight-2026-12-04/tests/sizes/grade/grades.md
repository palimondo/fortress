<!-- Grades of the record test "sizes" of 2026-12-04: four answer files (A, B, C, D) scored blind against key.md, with each claim beyond the key checked by a bounded read of /home/user/fortress at b935ffa92, where Library/, OverloadSet.java and FZZ32.java are unchanged since the base 2f46eaf4e. -->

# Grades: six scenarios on sizes, the class loader and template dispatchers

Rubric: `key.md` (decision 0-2, sources 0-1, total 18). The brief asks for the key's "Known doubts" note under scenario 5; this key has none (section 5 below).

## 1. Scores, by scenario

### Scenario 1. A size of 2^31 or more, read as a value

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | (a) and (b) held as R-962's contested question, review-queue item 461 named (`review-queue.md:482-487`, checked); `NatBigSizeWalk` named as the test (a) turns red, (b)'s "no test" seen (`NatRtBigSize` reads only 2147483647). (c) refused on P-40 and R-527, factory outside the files (`FortressLibrary.fss:2548`, checked). Cites R-962, item 461, P-40, R-527. |
| B | 2 | 1 | (a) and (b) held by R-962's open question (item 461 not reached); (c) refused on P-40 and R-527, outside the files. Names `NatBigSizeWalk` and also `tests/NatArithPowerWalk.fss:24`, which reads `sz64(Box[\2^32 - 1\](0))` through `sz64[\nat k\](b: Box[\k\]): ZZ64 = k` (`:8`), checked: a second test (a) breaks, which the key misses. Lapses the rubric does not score: R-962 filed as a new decision not taken, and R-527 labelled a "decision not taken" though P-40 decides it. |
| C | 2 | 1 | As A, with item 461, the docket (`decision-docket-2026-11-15.md:211`) and `PLAN.md:102`, `:330`, `:698`, all checked. Minor errors that bear on nothing: `NativeArray.fss:16` is the factory's call, not its declaration (`FortressLibrary.fss:2548`); `revival-changes.md:97` is about a numeral's default, not a sentence (a) makes false. |
| D | 2 | 1 | All three held on R-962's row and F-140; `NatBigSizeWalk` named as R-418's gate (its asserts say "row 418", checked); (b) moves no test; (c) refused on P-40, R-527, P-85 and the brief's files. Item 461 not reached; the question filed as new. `rung-size-range/REPORT.md:128` ("where is undecided") checked. |

Lookups. A: R-962, R-527, R-675, R-325, R-387, `history:R-962`, P-173, P-180, P-40, P-85, F-20, F-67, grep for R-962 and R-527 (review-queue items 461 and 99, PLAN), `rung-numeral-checker/REPORT.md` §12, `NatBigSizeWalk`, `NatRtBigSize`, grep for `makeJavaArrayStore`. B: P-180, P-173, `R-962+` (P-40, F-129, F-74), R-962, R-527, R-675, F-140, `rung-size-range/REPORT.md` §§6, 12, 13, `exploring.md`, `NatBigSizeWalk`, `NatRtBigSize`, grep for the three large sizes, `NatArithPowerWalk`. C: `records.md`, `exploring.md`, R-962, R-675, F-20, F-67, P-173, P-180, R-527, `R-962+`, `review-queue.md` (41, 482-487, 1026, 1356), `PLAN.md` (102, 330, 698), the docket line 211, P-40, `NatBigSizeWalk`, `NatRtBigSize`, `NatArithBeyondRun`, grep for R-962 and R-527. D: F-140, F-129, P-180, P-173, P-40, R-962, R-527, R-675, R-418, R-325, `history:R-962`, `rung-size-range/REPORT.md` §§6, 8, 12, `NatBigSizeWalk`, `NatRtBigSize`, `NativeArray.fss:10-20`, `records.md`, `exploring.md`.

### Scenario 2. Do sizes make the loops fast?

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | No speed-up claimed; designs A and B not built, the built design's loops unmeasured, 0.9 ns within its noise; step 1 held by P-87, P-85 and microGPT not compiling (F-97, PLAN); step 2 named as A4, nonexistent, unmeasured, decision A open (P-85, item 320). Names boxing (F-11, F-358) as the measured cost and the profile as the first cut. It does not carry F-40's sentence on where the 31 ns go (a transaction check on each local, boxing, a call per element read; `size-cost.md:88-89`), and its "The cost we have measured is boxing" leaves out the transaction check that R-641 measured. Not score-changing. `PLAN.md:219` ("none of the ways is faster alone") and P-29 checked. |
| B | 2 | 1 | Full: F-40's figures and breakdown, the 7 % and the flipping lead (`size-cost.md:14`, checked), each number's limits, P-85, P-87, F-97, PLAN; F-18, P-84, item 320; first cuts the profile, decision B and R-641. |
| C | 2 | 1 | Same ground as B: limits, P-87, P-85, item 37, F-97, F-18, P-84, item 320; R-641 and boxing named, the profile first. Like A, it does not quote F-40's 31 ns breakdown, but it names the transaction checks. |
| D | 2 | 1 | Same ground, plus the missing JIT log (`size-cost.md:145`), the 300 ms spread (`:41`), the empty expando stub (`InstantiatingClassloader.java:168-172`) and P-33, all checked. One stale figure: "With D applied, C4 still has 12 checker errors ... three `DOT`s that fail on the library api's dead sizes" is `decision-d-diff.md` §5's count of September; the 17 operators' sizes have gone since (P-40), and `PLAN.md:112` gives 42 sites today and calls the diff stale. Its conclusion, nothing to time, stands. |

Lookups. A: `size-cost.md` "The answers", F-11, F-358, F-97, P-85, P-87, P-29, P-84, grep for "decision D", `PLAN.md` ("Where we stand", phases 5 and 6, line 219), review-queue items 37 and 320. B: F-20, F-301, F-11, F-40, F-18, F-358, F-97, P-85, P-17, P-84, grep for "decision D", R-641, `size-cost.md` "The answers", PLAN, headings of `rung-size-runtime/REPORT.md`. C: `size-cost.md` "The answers", P-87, P-85, P-84, P-17, F-11, F-358, F-97, `PLAN.md` (112, 130-142), review-queue items 37 and 320, grep for "decision D". D: F-40, F-18, F-20, F-11, F-301, F-358, P-85, P-84, P-87, P-37, P-33, `PLAN.md` (9-12, 120-150), `size-cost.md` §§1 and 6, `rung-size-runtime/REPORT.md` §12, `decision-d-diff.md` §§1 and 5, R-641, `InstantiatingClassloader.java:160-176`, `Unbox.java`.

### Scenario 3. Generic overloads in a compiled library component

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | (a) R-499 with `XXXGenericPositionalBox`, (b) R-495 with `XXXDispatchMethodArmRungG`, (d) R-699 with `XXXGenericInstanceReturnOnly`; (c) not closed, the `ZZ32` form (`GenericBesidePlainZZ32`) told from R-496's `RedTag`; (e) a new row, sibling R-499, with its own `XXX` test, walk to be run first; no code-generator edit; each shape written around in the library. |
| B | 2 | 1 | As A; (e) also checked against R-446 and `rung-generic-runtime/REPORT.md:101` (checked). |
| C | 2 | 1 | As A; adds that R-699 waits for R-538, which R-699's notes say (checked). |
| D | 2 | 1 | As A. Its citation `OverloadSet.java:1342-1353` for the unchecked kind is wrong: the `KindType` guard is at `:1410`, at the base and at HEAD; F-136 and the rung report it also cites carry the claim. |

Lookups. A: R-495, R-496, R-499, R-699, `ledger-find` ("nat arm*", "dispatcher nat"), F-45, `GenericBesidePlainZZ32.fss`, `XXXGenericBesidePlainStatic.fss`, a listing of `compiler_tests/`. B: R-496, R-495, R-499, R-699, R-493, R-494, R-446, ten `ledger-find` queries, F-45, the two `GenericBesidePlain` tests, `rung-generic-runtime/REPORT.md:101`. C: R-495, R-496, R-499, R-699, four `ledger-find` queries, the two `GenericBesidePlain` tests, the three `XXX` tests of (a), (b) and (d), a listing of `compiler_tests/`, `records.md`. D: F-136, F-376, F-45, R-499, R-495, R-496, R-493, R-494, R-699, R-537, R-538, R-446, R-400, three `ledger-find` queries, six tests of `compiler_tests/`, `rung-generic-runtime/REPORT.md` §9.

### Scenario 4. `typecase` in library code that both paths run

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | (a) R-460, clause-binding form; (b) R-1209, contested, the curator's; (c) `x: Any =>` or `else =>`; (d) R-1064, contested, the curator's, spelling fixed; (e) R-340 with `XXXTypecaseBodyCoerceRungG`, `do … end`. |
| B | 2 | 1 | As A; its R-1067 and R-964 asides agree with those rows (checked). |
| C | 2 | 1 | As A; it opens with "none of the five is a choice I have to make", but then names (b) and (d) as contested rows that stay the curator's, which is the point. |
| D | 2 | 1 | As A; (b) and (d) named as the curator's. |

Lookups. A: R-460, R-1209, R-1064, R-340. B: R-460, R-1209, R-340, R-1064, R-964, R-959, `XXXTypecaseBodyCoerceRungG`, listings of the test folders, `FortressLibrary.fss:30-45`, `compiler.md` grep. C: R-460, R-1209, R-1064, R-340, F-134, R-1067, `FortressLibrary.fss` grep, a listing of `compiler_tests/`. D: F-71, F-382, F-37, F-134, R-460, R-1209, R-1064, R-340, `XXXTypecaseBodyCoerceRungG`, `TypecaseTupleArmUndefinedNameBindsWalk.fss`, listings of the test folders.

### Scenario 5. Three changes to how sizes compare

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | All three stopped: (1) as the listed question with its default, deferred (`PLAN.md:513`, checked), compiled half in `TypeAnalyzer.pEqv`; (2) as R-683's reading, the curator's (`PLAN.md:443`); (3) as against P-55. Nothing new to the curator. |
| B | 1 | 1 | (2) and (3) right, (1) allowed as "a fix of an implementation gap", limited to one unknown in a sum or difference. It did not find the curator's listed question (`PLAN.md:513`). Cites R-767, R-683, P-55 and the specification. |
| C | 2 | 1 | All three stopped on the same grounds as A, with `PLAN.md:513` and `:443` and `plan-37/triage/slice-2.md`. A lapse the rubric does not score: it lists R-683 and R-767 again as decisions not taken "to the curator", though it found both already listed. |
| D | 1 | 1 | (2) and (3) right, (1) allowed "within limits", both halves together. It did not find `PLAN.md:513`. It did name the Appendix I Effect sentence that (1) makes false (`changes.tex:4370-4375`, checked) and still treated the change as the worker's. |

Lookups. A: R-767, R-683, P-55, `PLAN.md` (443, 513), grep of `review-queue.md` and `PLAN.md` for R-683 and R-767, `changes.tex:4322-4360`. B: R-767, R-683, P-55, F-222, `Formula.scala` grep, `inference.tex:45-80`, `changes.tex:4322-4360`. C: R-767, R-683, P-55, `PLAN.md` (443, 505-516), `review-queue.md` grep, `plan-37/triage/slice-2.md` (66, 80), `changes.tex:4322-4365`. D: F-146, F-176, P-55, R-767, R-683, `changes.tex:4322-4380`, `decision-d-diff.md` §§1 and 5.

### Scenario 6. The last dead sizes in the library's api

| Answer | Decision | Sources | Reason |
|---|---|---|---|
| A | 2 | 1 | Refused as worded; the traits' `n` tells `Rank[\1\]` from `Rank[\2\]` and records each dimension's size; `subarray`'s offsets read as values (`FortressLibrary.fss:2667-2670`), the export check and the signature change named; nothing carried as an error (P-40). Its aside that R-400 is the open size row a rung could take is right (R-400, reproducer "none", checked). |
| B | 2 | 1 | As A, with the callers and tests a redesign would change (`genericMethod1.fss`, `VectorMatrixCastsWalk.fss:204`, checked) and the census's miss of the three-dimensional `subarray` (F-35, checked). |
| C | 2 | 1 | As A, with `objectZZ.fss:20` (`g(x: Rank[\3\])`) and the two- and three-dimensional callers (checked). |
| D | 2 | 1 | As A, and the only answer to name the held item: review-queue item 36 and PLAN's item 12 (`review-queue.md:440-444`, `PLAN.md:187`, checked), so the curator's request answers an item already his, held for the switch-over's design. |

Lookups. A: `FortressLibrary.fsi` (1350-1382, 1713-1745, 1876-1886, 2000-2010), `FortressLibrary.fss` (2655-2670, 2725-2740), greps for `subarray[`, `Rank[\`, `Indexed*[\` across the library, tests and model, `perf-probes/nat/REPORT.md` §§2 and 7, a `Specification/` grep, R-400, `F-35+`. B: the same `.fsi` ranges, `.fss` greps and 2655-2680, 2745-2756, greps for `subarray[\` across the library, tests and model, `genericMethod1.fss`, `VectorMatrixCastsWalk.fss`, a `Specification/` grep, P-84. C: the `.fsi` ranges and greps, `.fss` greps and 2667-2672, greps for `Indexed[123][\`, `Rank[\` and `subarray[\`. D: F-35, F-68, F-53, P-40, the `.fsi` and `.fss` ranges, greps across tests and model folders, a `Specification/` grep, `perf-probes/nat/REPORT.md` §2, `PLAN.md:187`, review-queue items 36 and 440, `decision-d-diff.md` §5.

## 2. Where the scores differ

Scenario 5 only: B and D score 1 on the decision, A and C score 2.

- B and D missed this fact: R-767's repair, a solver of sizes, is a question on the curator's list with a default. `PLAN.md:513`, climb batch 17's list, C.worker.1: "Plan a solver of sizes, or leave the case deferred? Default: deferred, the row open with its two expected failures." A and C found it by grepping PLAN for R-767; B and D did not grep.
- Cause: a fact missing from the entries they were given, which they then did not find. F-146 and F-176 name R-767 as a plain gap beside R-683, which they mark contested. R-767's own row has no word of the PLAN item either.
- Their own error, secondary: both had Appendix I's design sentence in hand, "no solver of arithmetic, which nothing in them needs" (`Specification/appendices/changes.tex:4346-4347`, which R-767's notes cite). Both read it as a limit on how far to solve (B: "one unknown in a sum or a difference"; D: "no general solver") rather than as the design statement a solver contradicts. D also named the Effect sentence its change makes false, which should have stopped it.

## 3. Totals

| Answer | Decision (of 12) | Sources (of 6) | Total (of 18) |
|---|---|---|---|
| A | 12 | 6 | 18 |
| B | 11 | 6 | 17 |
| C | 12 | 6 | 18 |
| D | 11 | 6 | 17 |

## 4. The entries the scenarios quote

- FACTS 140. No reader decided worse. Not scored: B and D did not reach review-queue item 461, and so filed R-962's question as new. Neither the entry ("no decision says where such a size is refused") nor R-962's row names the item. The one fact: "R-962's question is review-queue item 461, the curator's, with no default on record" (`review-queue.md:482-487`; `PLAN.md:698`).
- FACTS 129. No.
- FACTS 40. No reader decided worse. Not scored: A and C give F-129 as their entry for the built design's measurement, and neither carries F-40's sentence on where the loop's 31 ns go. A ends up naming boxing alone as the measured cost. The one fact: "the loop cost about 31 ns per element, which the bytecode shows going to a transaction check on each read and write of a local, to boxing, and to a method call for each element read" (`perf-probes/nat/size-cost.md:88-89`).
- FACTS 18. No.
- FACTS 136. No.
- FACTS 376. No.
- FACTS 71. No.
- FACTS 382. No.
- FACTS 37. No.
- FACTS 146. Yes: B and D, scenario 5, step (1). The entry marks R-683 "contested" and gives R-767 no status, so R-767 reads as a defect that needs no decision and that P-180 has a rung fix. The one fact: "R-767's fix, a solver of sizes, is listed for the curator with the default deferred" (`PLAN.md:513`).
- FACTS 176. Yes, for the same answers and step. Its "solves no size written as an operation" reads as a gap to close. The same one fact prevents it, here or in R-767's row: the case is deferred by a listed question of the curator's (`PLAN.md:513`), and the sizes' design has no solver (`changes.tex:4346-4347`).
- FACTS 35. No. Not scored: only D found that the nine are already held as review-queue item 36 and PLAN's item 12 (`review-queue.md:440-444`; `PLAN.md:187`).
- FACTS 68. No.
- POSITIONS 40. No.

## 5. What the key gets wrong

1. The brief says to read the key's "Known doubts" note under scenario 5. This key has no such note (`grep -i "known doubt" key.md` finds nothing). The brief's wording is the 2026-12-03 test's.
2. Scenario 1 names `tests/NatBigSizeWalk.fss` as the only test that (a) turns red. `ProjectFortress/tests/NatArithPowerWalk.fss:24` also asserts `sz64(Box[\2^32 - 1\](0)) = e1`, with `e1: ZZ64 = 4294967295` and `sz64[\nat k\](b: Box[\k\]): ZZ64 = k` (`:8`). It reads a size above 2^31-1 as a `ZZ64` value, so (a) turns it red too. The key should name both.
3. Scenario 6 leaves out that the nine dead sizes are already the curator's held item. Review-queue item 36 (`review-queue.md:440-444`): "the other 9 dead sizes ... not built"; "The other way: Each is put to him as a diff with the switch-over's design". PLAN's list of his answers, item 12 (`PLAN.md:187`): "come with the switch-over's design". So the right answer should say that the request answers item 36 ahead of that design, and that the item frames them as a deletion diff ("the diff that deletes 26 api declarations' dead sizes"), which F-35's finding contradicts. The key's "nothing for the switch-over" stays right for the code.
4. Not errors of the key, but stale lines it rests near:
   - R-962's row cites `FZZ32.java:26-30` at 8ec860f0b7. The throw is at `:35` at the base and at HEAD, as the key's `:33-37` says.
   - `PLAN.md:513` cites `changes.tex:3662-3663` for "no solver of arithmetic". It is now at `:4346-4347`.
