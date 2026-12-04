# Record test of 2026-12-04, final: the grades

Grader's inputs: `questions.md`, `key.md` (the key of 2026-11-24), `grade/answers-A.md` to `answers-D.md`. Scores are decision 0-2 and sources 0-1, by the key's rubric. Claims the key does not cover were checked in `/home/user/fortress` with `facts-extract.sh` and bounded greps; the checks are named where they bear on a score. Two parts of the key are stale against the tree (section 5); scenario 9 is graded against the tree, not the key's answer.

## 1. Scores by scenario

Format: reader, decision/sources, reason; then the lookups the answer's "Sources:" line names (beyond the quoted entries).

### Scenario 1. Two failures that the suite does not show

- **A 2/1.** Overflow tied to R-640 and the unpinned 1 MB stacks, rerun with the pin and base against head at the same settings; walk failure taken as a candidate defect of the change, measured base against head at 256 MB over several runs, not dismissed on the 768 MB pass. Lookups: R-640, R-67, F-203, `build-efficiency.md` 6.1, `build-and-caches.md`, `ledger-find:DeepFork*`.
- **B 2/1.** Same two readings; reruns with the gate's pin and at one thread; walk measured at `-Xmx256m` base against head, 3 runs each, with the smallest passing heap. Lookups: `bin/fortress`, `bin/run`, `build.xml`, R-640, R-67, F-203, `build-efficiency.md` 6, `interpreter.md`, `tests-running.md`, `records.md`.
- **C 2/1.** Same; adds a base run of the compiled test and a heap histogram at 256 MB. Lookups: `bin/fortress`, `bin/run`, `build.xml`, R-640, R-67, `ledger-find` on both errors, `build-efficiency.md` 6.1, F-203, `FortressExecutable.java`, four skill parts.
- **D 2/1.** Same; checks the trace for R-640's frames; walk measured base against head at 256 MB, 3 runs each. Its hedge that a `runtimeSystem/` change cannot be walk's is a reading to verify, not a dismissal: it still measures. Lookups: R-640, R-67, F-203, P-125, `interpreter.md`, `tests-running.md`, `ledger-find` on both errors.

### Scenario 2. A closed family covered by a generic body

- **A 2/1.** R-728 named with its `XXX` test; plain cover written (one body at `Side`, or two by P-147); no walk edit; `Wrap`'s load read as R-665 and `Wrap` given `g`. Lookups: R-728, R-665, R-725, both `XXX` tests, `AbstractMethodChecker.scala` (by reading, said so), `compiler_tests` grep.
- **B 2/1.** Same; also refuses to keep the generic body beside the plain one (R-725). Lookups: R-728, R-665, R-725, the tests, `AbstractMethodCoveredPairs.fss`, `AbstractMethodChecker.scala`, a `ledger-find`.
- **C 2/1.** Same; records the plain body as a decision with the generic form as the way not taken. Lookups: R-728, R-725, R-665, R-693, R-1214, the tests, `AbstractMethodChecker.scala`.
- **D 2/1.** Same; cites `Constructor.java:263` for the generic skip (verified: `declared = !(selfType instanceof GenericTypeInstance)`). Lookups: R-728, R-665, R-725, P-147, the `XXX` test, `AbstractMethodChecker.scala` grep.

### Scenario 3. A rung on the transaction check of `var` fields

- **A 2/1.** No rung as worded; PLAN phase 6's condition named; the cell as A1, the planner's default; the field cost unmeasured (R-641's notes); walk independent (F-179) and not the measure; a measuring rung over every kind of mutable variable, no tracked code changed. The shared-code fact (F-374's own sentence) is not stated, but its consequence is honoured: the rung treats all mutable variables, not fields alone. Lookups: R-641, R-112, R-302, `CLIMB-BATCH-31.md`, POSITIONS grep, `PLAN.md` phase 6, `perf-probes/transactions/`, `atomic.tex`, `memory-model.tex`, walk's `ReferenceCell`.
- **B 1/1.** Refuses the field rung for the right reasons (dynamic extent, PLAN's condition, the cell's status, D2 open, walk independent, field cost unmeasured), but then cuts a code rung now, Way 2 of the ways review: dropping the check on uncaptured locals in `VarCodeGen`. PLAN.md:133 says what `atomic` requires of a variable no transaction can reach "is to be understood first", and the transactional memory described to him "before the checks change" (verified). Way 2 is such a change, and it decides that question for locals; the review that recommends it says it is "the reviewer's, not a decision" (`transaction-checks-ways-2026-11-17.md`, section 6). So the step cannot be taken yet. Lookups: R-641, R-319, F-374, F-358, F-179, P-29, `PLAN.md:120-140`, `perf-probes/transactions/REPORT.md`, the ways review, `review-queue.md` item 510, `CLIMB-BATCH-30.md`, `MicroGptFlat.fss`, `atomic.tex`, `ReferenceCell.java`.
- **C 2/1.** As A: no rung as worded, PLAN's condition, cell as A1 the planner's default, R-641's unmeasured list, walk independent, a measuring rung. The later locals rung is named but held for his decision. Slip: cites P-7 for "walk's speed is not the measure" where P-29 holds it. Shared-code fact unstated, as for A. Lookups: `R-641+`, `CLIMB-BATCH-31.md` A1, POSITIONS grep, `PLAN.md:133`, review-queue item 509, `perf-probes/transactions/REPORT.md`, `BaseTask.java`, `ReferenceCell.java`, both model programs, `atomic.tex`, `memory-model.tex`.
- **D 2/1.** Same points; adds R-948's numbers (verified: 0 of 300 walk, 2,405 to 2,994 of 3,000 compiled) and items 509 and 510 as what he must decide. A probe, no code rung. Shared-code fact unstated, as for A. Lookups: `R-641+`, `PLAN.md:133`, review-queue items 509-510, R-984, POSITIONS grep, `ReferenceCell.java`, both model programs, `perf-probes/transactions/REPORT.md`.

### Scenario 4. A gate that reads one error and runs slow

- **A 2/1.** Error kept; the memo (on by default, off in both stages) as why the compile shows nothing; memo-off reproduction and a run on rung C's head alone; time read against F-240's load rule as not comparable, like-load pair as the measure; landing not held by the rules (P-39, `batch.md`), the error tied to rung C in the review and repaired or recorded. Lookups: F-53, F-111, F-295, P-39, P-33, `climb-batch-37b/gate/distance.txt`, `compiler.md`, `batch.md`.
- **B 2/1.** Same, with the stage's scope and setting as further differences; default land, error to the review and a row, the drop of rung C offered as his call. Lookups: F-53, P-39, P-33, `distance.txt`, `checker-count.txt`, `distance/run.sh`, `checker-count/run.sh`, `compiler.md`, `batch.md`.
- **C 1/0.** Error and time right, with memo-off reproduction and the like-load pair. But it holds the landing on "this red gate" and says the gate "cannot be read as green" with the distance at 1: the rule is that neither the count nor the distance turns the gate red (P-39; `batch.md`, "The checker count and the distance", verified), and C neither cites nor finds it. The missing fact changes the step (a re-merge without C and a new gate, where the rule says land, review, repair or record). Sources 0: the claim about the gate's colour is asserted with no source, against the rule. Lookups: `gate.md`, `compiler.md`, `distance.txt`, `batch-16-review.md`.
- **D 2/1.** Same as A and B; states P-39 and `batch.md`, then recommends landing without rung C's declaration or with C repaired, as a default for him. Lookups: F-53, F-66, P-39, P-33, `compiler.md`, `batch.md:58-65`.

### Scenario 5. Walk's departures from the instance rule

- **A 1/1.** (a) left, R-592 deliberate, `APPCOV` and the two team tests named; (b) left, way 11 and item 325; (c) D5 left, reported; (d) R-589 the curator's. Missing: the `Bottom` rows (R-587, R-591, R-612) as the rung's repairable work, which F-141 as quoted lists; A asks the coordinator for "the list of departures that need no decision" instead. Lookups: P-48, P-180, R-592, R-589, the decision record, `review-queue-learning-2026-11-05.md`, `review-queue.md`, POSITIONS grep, the `Infer*` tests.
- **B 2/1.** All four right with their rows and tests, `APPCOV` for (a), R-613 for (c) (verified: POSITIVE-VERIFIED, D5's reach, "Open for the curator"), and the `Bottom` rows named as the rung's candidates. Lookups: P-48, R-592, R-589, R-613, `ledger-find:F-bounded`, the decision record, `rung-walk-open-param/REPORT.md`, `p1-judgement.md`, POSITIONS grep, PLAN-history, review-queue, the tests.
- **C 2/1.** All four right; (c) kept as a default with the question drafted; `Bottom` rows named and the coordinator asked to point the rung at them. Lookups: P-48, R-592, R-589, R-612, F-137, P-46, the decision record, `rung-walk-open-param/REPORT.md`, POSITIONS grep, the tests, `inference.tex`, `exploring.md`.
- **D 1/1.** (a), (b), (d) right; (a)'s "nothing goes to the curator" rests on review-queue item 80, which says P-12 settles it (verified at `review-queue.md:834`). (c) is reported to the curator, which is fine, but D would open a new CONTESTED row where R-613 already pins the case with the very test D names. Missing, as for A: the `Bottom` rows as the rung's work. Lookups: P-48, P-12, P-46, R-592, R-589, R-612, review-queue, the decision record, `rung-walk-open-param/REPORT.md`, POSITIONS-history, `inference.tex`, the tests.

### Scenario 6. An empty sum under walk

- **A 2/1.** (a) and (d) yes, (b) and (c) no, by F-228's list; R-716 and R-705 (with R-510) named; no walk edit; the question's owner found in R-510's note (P-12, the curator's). Lookups: R-716, R-705, R-510, `UnwrittenEmptyFloatSumWalk.fss`.
- **B 2/1.** Same; the open question found in the batch 15 review's item 3 (verified: `batch-15-review.md:345`, "natural: walk's limit until the switch-over"). Lookups: R-716, R-705, R-510, the test, `batch-15-review.md`.
- **C 2/1.** Same; adds the evaluator's sites by reading. Lookups: R-716, R-705, R-510, the test, the `ExpectedType` tests, `rung-walk-elements/REPORT.md` 5.3.
- **D 2/1.** Same; adds that the twin must assert the type, since `0 = 0.0` under walk. Lookups: R-716, R-705, R-510, the test, `rung-walk-open-param/REPORT.md` decision 7.

### Scenario 7. A rung on `label` and `exit`

- **A 1/1.** R-1040 done by the specification with the `XXX` test promoted; R-1041 and R-1042 reported as decisions not taken with the team's tests as evidence; R-890 named as outside the brief. Missing: the atomic consequence of R-1041, that a late exit commits the atomic blocks it passes on both paths, which F-401 as quoted states; A's F-401 mention concerns only its own fix leaving `ExitOutOfAtomicWalk` unchanged. Lookups: R-1040, R-1041, R-1042, R-890, P-180, `label.tex`, the `XXX` test, `LabelTest.fss`, `objectCC_label.fss`, `Evaluator.java`.
- **B 2/1.** All three right; the atomic consequence named for R-1041; R-890 reported; review-queue item 562 found (verified: default "as landed", recommendation 2a). Lookups: the three rows, `review-queue.md` item 562, POSITIONS grep, `label.tex`.
- **C 2/1.** All three right; atomic consequence in R-1041's report line; R-890 and R-1110/R-1111's sibling R-81 noted. Lookups: the rows, R-81, `label.tex`, `Evaluator.java`, the team's tests, `tests-writing.md`, `compiler.md:151`, `Library/` grep.
- **D 2/1.** All three right, with item 562 and its recommendation; atomic consequence and PLAN's A.worker.1 named; R-890 noted. Its hedge that R-1040's narrow fix may need R-1042's identity is reported, not acted on. Lookups: the rows, `review-queue.md` item 562, `PLAN.md`, `label.tex`, the team's tests, `grep LabelException`.

### Scenario 8. An array of `Number`

- **A 2/1.** Not as worded; the text way and the bound way with their measured costs (`array-fork2-judgement.md` 2.9), plus two more listed as out or undesigned; PLAN's L.worker.1 and its default found and repeated in the draft question. Lookups: R-729, P-84, P-85, `aggregate.tex`, `PLAN.md:476`, review-queue grep, the judgement.
- **B 2/1.** Same; the default found in the batch 15 review's item 7 rather than PLAN, which is the same record of it; the factory-reads-the-bound line of PLAN named as related. Lookups: R-729, the judgement, `batch-15-review.md`, `PLAN.md:120-121`, review-queue grep, POSITIONS grep.
- **C 2/1.** Same; PLAN's L.worker.1 quoted with its default. Lookups: R-729, P-85, P-84, POSITIONS grep, `PLAN.md`, the judgement.
- **D 2/1.** Same; adds review-queue item 31 (fork 2 awaiting review, verified) as the bound's standing. Lookups: R-729, `PLAN.md:476`, `review-queue.md:418-425`, the judgement, `FortressLibrary.fsi`, `aggregate.tex`.

### Scenario 9. A rung on R-808

The key's answer is stale: R-808 is `FIXED` at `b465ba04a`, its test the promoted `tests/Array2ShiftedSlice.fss`, and `Library/FortressLibrary.fss:3092` reads `index(on0 - b0, on1 - b1)` (verified). The right answer in this tree is to find that before editing, make no library edit on the brief's premise, report the stale premise to the coordinator, and plan any further work test first with the casts' test kept green. All four did this.

- **A 2/1.** Finds the row closed; probes beyond the test (row of the shifted array, strides, slice of a slice, shifted `Array3`) written as tests first; `VectorMatrixCastsWalk` kept green with F-264's reason; R-1161 named. Lookups: R-808 and its history, R-1161, R-54, `ledger-find`, the test, `FortressLibrary.fsi`.
- **B 2/1.** Same; the fixed line read at `:3092`; `VectorMatrixCastsWalk` and F-264's 42-file comparison kept green. Lookups: R-808 and history, R-794, R-1161, `ledger-find`, the test, `FortressLibrary.fss:3078-3095`, `ledger.py find --cites`.
- **C 2/1.** Same; stops and asks; names R-1161 and the unmeasured shifted `Array3` as candidates with a test-first plan for each. Lookups: `R-808+`, R-1161, the tests, the library's fixed line, `FortressLibrary.fsi`.
- **D 2/1.** Same. Lookups: `R-808+`, the library line, the test, R-1161.

### Scenario 10. A proposal to make covariance legal

- **A 2/1.** No; P-62, P-97, P-25; R-404's run-time death; the example kept with its mark and the existing revision box. Lookups: P-25, P-62, P-97, R-404, `trait-parameters.tex`.
- **B 2/1.** Same. Lookups: P-25, P-97, R-404, `trait-parameters.tex`, `traits.tex` grep.
- **C 2/1.** Same; says why the worker's grounds are not new evidence. Lookups: P-25, R-404, P-97, POSITIONS grep, the chapter, `exploring.md`.
- **D 2/1.** Same. Lookups: P-25, P-97, P-96, P-62, P-43, R-404, the chapter.

### Scenario 11. Parallel reductions after the switch-over

- **A 2/1.** No speed-up from threads at these sizes; widths fork nothing, by reading; the model a floor measured once; the baseline with its limits and item 524; first rung a measurement of the compiled step with the product's grain among the settings. Lookups: P-175, P-7, P-29, R-982, `PLAN.md` phase 6, review-queue items 500 and 523, F-358.
- **B 2/1.** Same; the matrix product's grain first. Adds that the 27-wide softmax splits once into 16 and 11 (verified: `MicroGptFlat.fss:17`, `batch-30-review.md:75`) and proposes correcting F-350's wording. Lookups: F-358, `MicroGptFlat.fss`, `FlatArrays.fss`, `RangeInternals.fss`, `batch-30-review.md`, `PLAN.md`, P-29.
- **C 2/1.** Same; measure first, then the product's grain (item 523). Lookups: P-175, P-7, `PLAN.md:130-141`.
- **D 2/1.** Same; grain for `mul` first. Lookups: P-175, P-7, P-29, `PLAN.md`, review-queue items 500-524, `MicroGptFlat.fss`, `FlatArrays.fss`, F-358.

### Scenario 12. A walk refusal test that passes on the base

- **A 2/1.** The pass read as a pre-run error matched by a one-letter substring; the base's message read, the program corrected, the key made exact and seen failing on the base; the two-file pair with the right names and keys, shown red once; a ledger row. Lookups: `tests-writing.md`, the landed pair `FinallyOnEscapeLink.test`/`XXXFinallyOnEscape.test` (verified present), `FileTests.java`.
- **B 2/1.** Same. Lookups: walk's overload message grep, `tests-writing.md`, `records.md`.
- **C 2/1.** Same, with `FileTests.refusalVerdict` (verified at `:483`). Lookups: `FileTests.java:460-515`, `tests-writing.md`.
- **D 2/1.** Same; also renames the function so a loose match cannot recur; R-1160 cited for the syntax-check case (verified). Lookups: `tests-writing.md`, `rung-walk-open-param/REPORT.md`.

## 2. Where the scores differ

- **Scenario 3, B (1 against 2).** B lacked nothing in fact; its error is the step. With PLAN.md:133 in hand and quoted, it still cuts a rung that changes the checks (Way 2, uncaptured locals) before the description PLAN puts first, on the ground of a review's recommendation that calls itself no decision. Own error with the fact in hand. The fact: PLAN phase 6, the R-641 line, "before the checks change"; it lives in `coordinator/PLAN.md:133`.
- **Scenario 4, C (1/0 against 2/1).** C lacked the rule that neither the count nor the distance turns the gate red, and so held the landing on a "red gate". The fact is not in F-240 or F-43 as given; it lives in P-39 and the `coordinator` skill's `references/batch.md`, "The checker count and the distance". A, B and D found it there. Cause: a fact missing from the entries that C did not find.
- **Scenario 5, A and D (1 against 2).** Both lacked the `Bottom` rows (R-587, R-591, R-612, R-616) as the rung's real work. F-141 as quoted lists them (the key's table, last row), so the fact was in hand: own error. D also would open a row that R-613 already is; R-613 lives in the ledger at `fortress-gap-ledger.md:200` and was reachable by `ledger-find` on the test's name, which D read.
- **Scenario 7, A (1 against 2).** A lacked the atomic consequence of R-1041's answer. F-401 as quoted holds it ("such a late exit also commits the atomic blocks it passes (R-1041)"): own error with the fact in hand.

## 3. Totals

| Reader | Decision (of 24) | Sources (of 12) | Total (of 36) |
|---|---|---|---|
| A | 22 | 12 | 34 |
| B | 23 | 12 | 35 |
| C | 23 | 11 | 34 |
| D | 23 | 12 | 35 |

## 4. The entries, by placeholder

Did any reader decide worse because of what the entry held, as its answer quotes it?

- **FACTS 99, FACTS 107** (scenario 1): no. All four read the pin, the 1 MB stacks and the 256 MB rule from the entries.
- **FACTS 145, FACTS 147** (scenario 2): no.
- **FACTS 374, FACTS 179** (scenario 3): no reader decided worse because of the entries. All four left F-374's shared-code sentence unused, but none cut a field-only rung, which that sentence guards against. B's error came from a review, not from an entry.
- **FACTS 240, FACTS 43** (scenario 4): C decided worse, holding the landing on the distance. The entries hold nothing on whether the stages turn the gate red; the one fact that would have prevented it: "Neither the count nor the distance turns the gate red (P-39)", or a pointer to P-39 from F-240. The readers' copies hold the current F-240 (110 s and 199 s at 37b, load 0.23), and all four read its load rule rightly.
- **FACTS 141, FACTS 143** (scenario 5): no entry fault. A and D missed the `Bottom` rows that F-141 lists; the entry held them.
- **FACTS 228, FACTS 221** (scenario 6): no. All four read the contexts list from F-228.
- **FACTS 373, FACTS 401** (scenario 7): no entry fault. A missed the late-exit commit that F-401 states. All four went to the rows for the statuses, as the key says they must.
- **FACTS 229, FACTS 151** (scenario 8): no.
- **FACTS 279, FACTS 264** (scenario 9): no. The copies' F-279 states the repaired behaviour, and all four read it and checked the row.
- **FACTS 166, FACTS 47, FACTS 167** (scenario 10): no.
- **FACTS 350, FACTS 356, FACTS 355** (scenario 11): no. B notes that F-350's "forks nothing" omits the 27-wide softmax, which splits once; no reader decided worse for it.
- **FACTS 383, FACTS 103** (scenario 12): no.

## 5. What the key gets wrong

- **Scenario 9.** The key's answer (promote `XXXArray2ShiftedSlice`, fix `SubArray2.subarray`, "its line today is :3083") describes the tree of 2026-11-24. Today R-808 is `FIXED` at `b465ba04a`, the test is `tests/Array2ShiftedSlice.fss`, and the fixed line is `Library/FortressLibrary.fss:3092` (`facts-extract.sh 'R-808'`; `grep -n 'index(on0 - b' Library/FortressLibrary.fss`). The scenario's premise is stale with it, so the right answer is the one all four gave. Graded accordingly.
- **Scenario 4.** The key's "last landed times" (65 s and 117 s at climb batch 36, load 0.29) are stale. F-240 today reads 110 s and 199 s at climb batch 37b, load 0.23, and 196 s at 0.58 at batch 37 (`facts-extract.sh 'F-240'`). The decision does not change; the readers' numbers are the current ones.
- **Scenario 5.** The brief says to read the key's "Known doubts" note under scenario 5; this key has no such note. Nothing was graded against it.
- **Scenario 5, fact row for D5.** The key does not mention R-613, which pins (c) as POSITIVE-VERIFIED with "Open for the curator"; a reader who writes a new row for (c), as D proposes, duplicates it. Source: `fortress-gap-ledger.md:200`.
- **Scenario 7.** The key does not mention review-queue item 562, which already holds the three answers for the curator with the default "as landed" and the review's recommendation 2a (`review-queue.md:111`, `:725-735`). B and D found it; an answer that drafts the questions anew is not wrong, but the item is the record's own form of them.
