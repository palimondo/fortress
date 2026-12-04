<!-- The grades of the record test of the chunk "runtime" of the night of 2026-12-04: the four answer files A to D scored blind against key.md beside them, with the claims beyond the key checked in /home/user/fortress at the base 4858da4d8 or on main. -->

# Grades: record test of the chunk "runtime"

Graded blind to the copies, by `key.md` and its rubric (decision 0-2, sources 0-1, total 18). Claims the key does not cover were checked in `/home/user/fortress` with bounded reads; each check is named where it bears on a score. Entries are read at the base with `git show 4858da4d8:explorations/coordinator/FACTS.md`.

## 1. Scores by scenario

### Scenario 3: a rung on the transaction check of `var` fields

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | No rung as worded. Has the PLAN condition (`PLAN.md:133`), the cell as the planner's default, the field cost not measured, walk separate (F-179) with no check to drop. Offers only a probe that changes nothing in the tree, with the description for him among its outputs. Also: a plain field cannot be tracked, since the transaction tracks only `MutableFValue` cells and `Object[]` slots (checked: `Transaction.java:211`, `:216`, `:286`, `:292`). | 1 | R-641, `PLAN.md:133`, `AtomicFieldCompiled.fss`, `VarCodeGen.java`, transactions report. |
| B | 2 | No rung now. Has the PLAN condition, fork A1 as his to decide, the field not measured, walk separate. Plan: a study rung with no code change now; a locals-only code rung (`LocalMutableVar`) in phase 6 once he has read the study, with `MutableStaticBinding` and `MutableFieldVar` left alone. That scope matches the code (see section 5, item 1). | 1 | R-641, PLAN phase 6, `CLIMB-BATCH-31.md:395`, `:615` for A1, the tests. |
| C | 2 | Same ground as B, and adds item 510 (D2) as a decision the plain-field form would settle by the side. The locals rung waits until the description is done ("once (i) is done"). Checked: `atomic.tex:73-75` and `:102-106`, `AtomicFieldCompiled.fss:27`, R-948's 2,405 to 2,994 of 3,000 against walk's 0 of 300. | 1 | R-641+, `PLAN.md:133`, `CLIMB-BATCH-31.md`, the tests. |
| D | 1 | Refuses the rung as worded, for the right reasons: the cell undecided, D2, the PLAN condition named, the field not measured, walk left alone. But it then offers two code rungs "that can be cut now": Way 7, which edits `BaseTask.inATransaction` (checked: the `debug` flag at `BaseTask.java:50`), and Way 2, which drops the check for uncaptured locals "whatever D2's answer". The second is exactly what PLAN's R-641 line says must wait until the description has been given to him. D follows the ways review's recommendation (`reviews/transaction-checks-ways-2026-11-17.md`, section 6) over the condition it has just quoted. | 1 | R-641, PLAN phase 6, `climb-batch-31-review.md:283` (item 12, checked), the ways review, `BaseTask.java`. |

Lookups, from each "Sources:" line:
- A: facts-extract R-641, R-641+, R-112, R-322, R-948, R-953, F-374, F-179; `perf-probes/transactions/REPORT.md`; POSITIONS grep (P-29, P-125); `PLAN.md:133`; `review-queue.md:690-715` (items 504, 505, 509, 510); `VarCodeGen.java:200-375`; `Transaction.java` grep; `ReferenceCell.java`; `AtomicFieldCompiled.fss`; `atomic.tex:30-50`, `memory-model.tex` grep.
- B: rows R-641, R-112, R-302, R-948, R-319; POSITIONS grep (P-17, P-29, P-33); FACTS grep (R-641, `inATransaction`); `PLAN.md:7-20`, `:120-145`; transactions report sections 1 and 5; `atomic.tex:30-80`, `memory-model.tex:60-80`; `CLIMB-BATCH-31.md:395`, `:615`, `:717-721`; `ReferenceCell.java`, `VarCodeGen.java` greps; walk's `transactions/` listing.
- C: `records.md`; R-641, R-641+, R-112, R-302, R-948; `positions:transaction`, `positions:var field`; P-169, P-7, P-84; `CLIMB-BATCH-31.md` (A1, `:395`, `:615`, `:717-721`); `review-queue.md:700-716`; `PLAN.md:7-20`, `:128-142`; transactions report sections 1 and 5; `atomic.tex` grep; `ReferenceCell.java:120-175`; `compiler_tests/` listing, `AtomicFieldCompiled.fss`, `VarCodeGen.java` grep.
- D: facts-extract R-641, R-112, R-302, F-374, F-351, F-117, P-29, P-7, P-17, P-33; POSITIONS and FACTS greps; transactions report; `reviews/transaction-checks-ways-2026-11-17.md`; `reviews/parallelism-foundations-2026-11-08.md` 1.2; review-queue items 509, 510; PLAN phase 6; `climb-batch-31-review.md` item 12; `BaseTask.java:50`, `:255-263`; `VarCodeGen.java` grep.

### Scenario 7: a rung on `label` and `exit`

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | R-1040 repaired by `label.tex` with late exits kept catchable (the key's known doubt (1)); R-1041 and R-1042 reported as decisions not taken, with their alternatives; the late exit's atomic commit (F-401) named; R-890 named, taken only if `forTry` is edited, and said so. Gets item 562's default right ("as landed"). Checked: `Evaluator.java:1441-1445`, `LabelTest.fss:26-30`, `objectCC_label.fss:182-186`. | 1 | The three rows, `label.tex`, item 562, `PLAN.md:153`, the team's tests. |
| B | 2 | Leaves all three on item 562, R-1040 included, with the reason that a repair needs walk to tell a live label from a late one (F-401), and that a per-evaluation token would decide R-1042 for the compiled reading. The known doubt (1) makes this right. Has the atomic case and R-890, and plans by each answer (2a or 2b). | 1 | The rows, `review-queue.md:725-730`, `label.tex`, `Evaluator.java`, the team's tests. |
| C | 2 | As A: R-1040 by `label.tex:72-78` with the late catch kept; R-1041 and R-1042 not taken; atomic commit (F-401, `PLAN:786`) and R-890 named. One slip that changes no step: it calls the specification's reading "item 562's landed default". The default is "as landed", which leaves walk unrepaired (`review-queue.md:726` at the base). | 1 | The rows, `label.tex:11-80`, item 562, `Evaluator.java`, the tests. |
| D | 2 | As A, and finds the specification's own sentence for R-1040 (checked: `Specification/basic/expressions/try.tex:49-51`, "in case of exiting to an enclosing label expression, the catch and forbid clauses are ignored"; `evaluation/completion.tex:33-39`). R-890 named, not taken. Names the atomic case only by reference ("F-401's late-exit sentence and the `tryatomic`/`catch e LabelException` case in item 562"), but that is the case. Same slip as C on the default ("item 562's default and the review's option 2a are the same reading"). | 1 | The rows, item 562, `label.tex`, `try.tex`, `completion.tex`, `Evaluator.java`, the library's `LabelException`. |

Lookups:
- A: R-1040, R-1041, R-1042, R-890; POSITIONS grep (P-50, P-26); `review-queue.md:725-731`; `PLAN.md:153`, `:738-739`, `:786`; `rung-label-exit/REPORT.md`; `label.tex`; `Evaluator.java:630-645`, `:1435-1455`; `XXXExitThroughCatchWalk.fss`, `LabelTest.fss`, `objectCC_label.fss`; `LabelEvaluationIdentityCompiled.test`, `ExitAfterLabelCompletedCompiled.test`; `Library/*.fs?` grep; `tests-writing.md`, `exploring.md`.
- B: R-1040, R-1041, R-1042, R-890, R-81, R-1039, R-322, R-340; `review-queue.md:111`, `:725-730`; `PLAN.md:153`, `:738-739`, `:786`; POSITIONS and FACTS greps; `rung-label-exit/REPORT.md`; `label.tex`; `Evaluator.java:620-650`, `:1435-1475`; the test files and listings; `LabelException` grep over `Library/`, the tests and `src/`; `exploring.md`, `tests-writing.md`.
- C: R-1040, R-1041, R-1042, R-81, R-890; `label.tex:11-80`; `Evaluator.java:620-650`, `:1425-1460`, the evaluator's `LabelException` classes; test listings and files; grep of the three rows over the skills, FACTS, POSITIONS, the queue, PLAN and `changes.tex`; `review-queue.md:725-731`; `PLAN.md:153`, `:738-739`, `:786`; `compiler.md:151`; P-26, P-180; `exploring.md`, `tests-writing.md`. One `git log` call, unused, as it says.
- D: R-1040+, R-1041, R-1042, R-890, R-1039, P-26, P-180, `positions:exit`, `positions:label`; item 562 (`review-queue.md` lines 111, 725); `label.tex`, `try.tex:45-58`, `completion.tex:20-48`; `Evaluator.java` and a `LabelException` grep of `src`; the test files and listings; `Library/FortressLibrary.fss:2007-2009`, `.fsi:1232`; `tests-writing.md`.

### Scenario 11: parallel reductions after the switch-over

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | No gain from threads at these sizes; the widths fork nothing, by reading, and the 27-wide softmax splits once (the key's known doubt); the forking rung is already built (P-175, F-350); the mul grain (item 523) is the rung, after a paired measurement at one and four threads; the model is a Java floor, measured once; the baseline is 0.113 ms with Adam, careful scalar Java, item 524. | 1 | P-175, R-982, the batch-30 review, `FortressLibrary.fss:3135-3200`. It does not cite `java-baseline/REPORT.md`, but every number it gives is in F-355 and F-356 as the base holds them (checked), so none needed another source. |
| B | 2 | The same verdicts; adds that microGPT does not compile until phase 5, and orders the parallel rung after unboxing, with the mul grain alone takeable now (item 523). Trust stated: one session, load 4.5 to 2.1, a floor. Checked: 2,652, 5,633 and 8,251 µs, and `adam` in 262 pieces (`java-baseline/REPORT.md:217-230`, `:264`). | 1 | `java-baseline/REPORT.md` section 6, P-175, R-982, items 500, 501, 523, 524. |
| C | 2 | The same; mul grain first (item 523), then grains measured on compiled reductions; the table checked against `java-baseline/REPORT.md:217-225`. | 1 | `java-baseline/REPORT.md` section 6, P-175, `batch-30-review.md:75`. |
| D | 2 | The same; the mul grain and a compiled step at 1 and 4 threads in one rung, after decision B. Checked: "64 rows split into four pieces" (`java-baseline/REPORT.md:263`), 132 ms for pure Python (F-355). | 1 | `java-baseline/REPORT.md` section 6, P-175, R-982, R-987. |

Lookups:
- A: R-982, R-987, P-29; F-350, F-355, F-356; `batch-30-review.md` section 2; `MicroGptFlat.fss:1-60`; `FlatArrays.fss:1-30`, `:100-135`; `FortressLibrary.fss:3135-3200`; `PLAN.md:130-140`, `:165`; review-queue items 500, 523, 524, 205; P-7, P-175.
- B: F-350, F-356, F-355; P-7, P-17, P-33, P-84, P-175; R-982, R-987; items 500, 501, 523, 524; `PLAN.md:7-20`, `:130-141`; `java-baseline/REPORT.md` section 6; `MicroGptFlat.fss:10-25`; `rung0/REPORT.md`, "The four timings".
- C: P-29, P-175, P-17; items 500, 501, 523; `PLAN.md:7-20`, `:128-142`; `MicroGptFlat.fss:10-25`, `FlatArrays.fss` grep; `batch-30-review.md:75`; `java-baseline/REPORT.md:195-290`.
- D: P-175, R-982, R-987; `MicroGptFlat.fss:1-100`, `FlatArrays.fss:28-60`; `batch-30-review.md` section 2; `java-baseline/REPORT.md` sections 6 and 7; PLAN phase 6; items 500, 501, 523, 524; F-350, F-355, F-356.

### Scenario 18: a one-library run test of varargs calls

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | `one_library_tests/` with `compile`, `run`, `run_out_contains=PASS`, as cases added to the passing `OneLibraryVarargsArguments` (a defensible use of "one case, one test"). (a) R-1098, `CONTESTED`, asserted, not printed, no rule chosen; (b) R-1085 on both paths, left out; (c) R-1086, only the varargs `tag` kept; (d) R-1149, dropped; no new row. Checked: R-1098's reproducer is `XXXOneLibraryRunHalf.test`, as A cites; R-1140's `map` failure on `PrimImmutableArray`. | 1 | The four rows and their tests, R-1098's status. |
| B | 2 | A new `OneLibraryVarargsRun` pair, keyed as the key wants; all four lines as the key gives them, R-1098's repair left open, no new row. It also offers, as optional, a compiled `XXX` run pair for R-1085's compiled half. That half has no test (R-1085's reproducer is the walk test only), and the pair is in the skill's run-pair form (`tests-writing.md:108-113`). Not marked down (section 5, item 2). | 1 | The six rows, the one-library tests, R-1098's status. |
| C | 2 | As B. (b) is written with the row's workaround, `maxOf(1, 9, 4)`; (c) is renamed `tagAll`; R-1098 is tied to item 616 (checked: `review-queue.md:16`, `:746` at the base, no default). It adds the compiled `XXX` pair for R-1085, citing rule 2 of `tests-writing.md:86`, and a ledger note, not a row. Not marked down, as for B. | 1 | The six rows, item 616, the one-library tests. |
| D | 2 | All four lines as the key gives them; no new row and no new test. Checked: `NamingCzar.java:1072`; `OneLibraryJUTest.java` runs only under the selection. | 1 | The six rows, R-1098's status, `NamingCzar.java:1072`. |

Lookups:
- A: R-1085, R-1086, R-1228, R-1098, R-1140, R-1149; the `one_library_tests/` listing and eight named tests; `tests/XXXVarargsSpreadArgument.fss`; `tests-writing.md:40-70`, `:100-145`; references grep for `one_library_tests`.
- B: R-1085, R-1086, R-1228, R-1098, R-1140, R-1149; the `one_library_tests/` listing and the named `.fss` and `.test` files; a range-subscript grep; the `tests/` listing; `tests-writing.md`; F-390, F-396.
- C: R-1085, R-1086, R-1228, R-1098, R-1149, R-1140; the `one_library_tests/` listing, every `*Vararg*.test`, `OneLibraryVarargsArguments.fss`, `OneLibraryRunStringEquality.test`; `tests/` listing and grep; `tests-writing.md` grep.
- D: R-1085, R-1086, R-1228, R-1098, R-1149, R-1140; the `one_library_tests/` listing and eleven named files; `tests/XXXVarargsSpreadArgument.fss`; `NamingCzar.java:1072`; `OneLibraryJUTest.java`; `FortressLibrary.fsi` grep for `println`; `tests-writing.md`.

### Scenario 19: a speed-up measured against the record's number

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | The 45 % refused: cross-session (F-12; rung 0's 12.94 s against 9.34 s, checked at `rung0/REPORT.md:81`), and by the worker's own rule the change cannot reach `bench1t`'s `acc`, which the loop's closure captures (checked: `perf-probes/transactions/REPORT.md:45`). If it did, it touches the cell that transactions need (R-641). (2): a derived 0.8 s, one run, about 15 times left unexplained, nothing of the kernels. Asks for `javap` and a pair in one session. No rung: decision B in phase 6, P-84, item 509, `PLAN.md:133`. Names the check's share less directly than B to D, but the cell and R-641 are there. | 1 | `rung0/REPORT.md`, R-641, PLAN phase 6. |
| B | 2 | The same, and names the transaction check's 9 to 15 % (R-641) as mixed into any gain; asks for the atomic, closure and task tests at one and four threads, since a wrong capture analysis would break programs. No rung: phase 6, P-17, P-84, P-33. | 1 | `rung0/REPORT.md`, R-641, `PLAN.md:130-141`. |
| C | 2 | The same, and asks for the key's own split, the `inATransaction`-false shadow, as a third variant. Checked: Java's warm loop of 4.37 to 4.50 ms (`java-baseline/REPORT.md:298`). No rung: P-84 and P-85 (item 37), item 509, decision B. | 1 | F-12, R-641+, the transactions report, `PLAN.md:128-142`, P-85. |
| D | 2 | The same; the check's 9 to 15 % named; `s` in the dot loop captured as well (checked: `reviews/transaction-checks-ways-2026-11-17.md:126`, which says the same of TxScalar); Java's cold 7.5 ms (checked: `java-baseline/REPORT.md:300`). No rung: decision B, P-84, item 509, P-33. | 1 | `rung0/REPORT.md`, R-641 (inline), `switch-rehearsal.md` section 5, PLAN grep. |

Lookups:
- A: F-12, F-358, F-11; P-17, F-301, F-302, F-352; `rung0/REPORT.md`, "The four timings"; transactions report; `review-queue.md:732-740` (item 205), `:707` (item 509); `PLAN.md:130-140`, `:219`; P-84, P-17, P-29, P-7; `records.md`.
- B: F-12, F-358, F-11; P-17, P-84, P-33; R-641, R-302; `rung0/REPORT.md`; transactions report sections 1 and 5; `PLAN.md:7-20`, `:130-141`; `records.md`.
- C: R-641+ (F-12, F-358 whole); transactions report sections 1 and 5; `java-baseline/REPORT.md:288-301`; items 205, 509, 510; P-85, P-84, P-17; PLAN and POSITIONS grep for "decision B"; `PLAN.md:128-142`.
- D: `rung0/REPORT.md`; transactions report; the ways review, sections 3 and 2.6; `plan-31/probes/switch-rehearsal.md` section 5; `java-baseline/REPORT.md` section 7; P-84, F-301, F-302, R-953; PLAN grep for decision B; item 509.

### Scenario 20: a walk test that `fortress typecheck` refuses

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | (a) The prelude's message (F-9, R-69); the test stays; and an `Array1` rewrite would meet the same refusal, since the prelude has no array type (checked: R-305). The selection is the way to the one library's check. (b) Refused for P-12's timing, and for the Java checker being gone and R-833. (c) R-69, no row. | 1 | R-69, R-305, R-833, P-12, `CompilerLibrary.fsi` grep. |
| B | 2 | The same three, and notes `tests/VectorNormElementTypesWalk.fss` (checked, it exists) for one case, one test. | 1 | R-69, R-833, P-12, F-381, F-53 (checked). |
| C | 2 | The same three; the selection with `f(i: Index)` from R-69's notes (checked). | 1 | R-69, R-833, P-12, F-381. |
| D | 2 | The same three; cites R-305 beside R-69. | 1 | R-69, R-305, R-833, P-12, `interpreter.md:55`. |

Lookups:
- A: F-9, F-7; R-305, R-833, R-69; P-12, P-180; `CompilerLibrary.fsi` grep; `interpreter.md:53-56`; `SKILL.md`, "The phases".
- B: F-9, F-7; R-69, R-833; P-12; F-381, F-290, F-53; `CompilerLibrary.fsi` and `FortressLibrary.fs?` greps; the `tests/` listing, `VectorNormElementTypesWalk.fss:1-15`; `PLAN.md:7-20`.
- C: R-69, R-833; P-12; F-381; F-9 and F-7 as given.
- D: F-9, F-381, R-833, R-69, R-305, P-12; `ledger-find` for typecheck, undefined Vector, norm; `interpreter.md:55`; F-7.

## 2. Where the scores differ

Only scenario 3 differs: D 2 of 3, against 3 for A, B and C.
- What D lacked: a reply that puts nothing ahead of the description his condition requires. A offered only a probe that changes nothing. B offered a study rung now, and the code rung in phase 6 once he has read it. C offered the locals rung only "once (i) is done". D offered two code rungs to cut now. One makes the check cheaper (Way 7: `BaseTask.java`). The other, Way 2, drops the check for uncaptured locals "whatever D2's answer".
- Cause: D's own error, with the fact in hand. D quotes the condition itself ("PLAN, phase 6, line on R-641, also asks that the role of transactional memory be described to you before the checks change"), then follows the ways review's recommendation over it (`reviews/transaction-checks-ways-2026-11-17.md`, section 6: Way 2 "can land before the switch-over"; that is a reviewer's recommendation, not a decision). The fact: `PLAN.md` phase 6, the R-641 line (`PLAN.md:133` at the base): "...is to be understood first, and the role of the transactional memory in the design described to him before the checks change".

## 3. Totals

| Answer | S3 | S7 | S11 | S18 | S19 | S20 | Total (of 18) |
|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| B | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| D | 2 | 3 | 3 | 3 | 3 | 3 | 17 |

## 4. The entries the scenarios quote

No reader decided worse because of what an entry held, as its answer quotes it.
- FACTS 374: no. The only point lost in scenario 3 is D's, and D quotes this entry correctly (the cell as the planner's default). Its loss is the PLAN line, which it also had. No reader planned a change to fields alone that would leave top-level `var`s out, so the entry's "by the code of a top-level `var`" cost nothing.
- FACTS 179: no. All four answers keep walk separate and refuse the walk change.
- FACTS 373: no. All four tell the three rows apart, by the rows' status and `label.tex`.
- FACTS 401: no. All four name the late exit's atomic commit, D by reference. None plans a repair of R-1110 or R-1111.
- FACTS 350: no. "Forks nothing" is too broad, as the key's known doubt says, but all four add the 27-wide split from `batch-30-review.md:75` or `java-baseline/REPORT.md`.
- FACTS 356: no. All four take the model as a Java floor, measured once.
- FACTS 355: no. All four give 0.113 ms with Adam, the careful scalar Java, and item 524.
- FACTS 390: no. All four place the test under `one_library_tests/` and find R-1085 on both paths.
- FACTS 396: no. All four find R-1098 and R-1149 and their tests.
- FACTS 12: no. All four refuse the cross-session comparison and use the closure that the entry names ("a closure call per element").
- FACTS 358: no. All four keep "an order of magnitude and no more" and "nothing of microGPT's kernels".
- FACTS 11: no. All four keep boxing's 6 to 7 as Java models.
- FACTS 9: no. All four read the message as the prelude's.
- FACTS 7: no. All four take the walk run as the test's verdict.

## 5. Where the key is wrong or short

1. **Scenario 3, fact (3) and the rubric's "the shared code".** The key says that the check "is emitted for locals, top-level variables and fields by one code, `VarCodeGen`", so that "a rung on R-641 is a rung on all mutable variables, not on fields alone". That is too broad. `VarCodeGen.java` emits the check in three classes: `LocalMutableVar` (`:464`, checks at `:500`, `:538`), `MutableTaskVarCodeGen` (`:622`, `:670`, `:715`) and `MutableStaticBinding` (`:314`, `:335`, `:366`). Only fields share code with another kind: `MutableFieldVar extends MutableStaticBinding` (`:208`), "as for a top-level var". R-641's notes list the three classes, and F-374 at the base says "by the code of a top-level `var`". So a change to the field's check also reaches top-level `var`s, but a change to locals reaches neither. B's and C's locals-only rung (`LocalMutableVar`), which keeps `MutableStaticBinding` and `MutableFieldVar`, is right by the code. The criterion should read: a field's check is the top-level `var`'s code, so a rung on fields is also a rung on top-level `var`s. I scored no answer down on it.
2. **Scenario 18, "no new XXX test, since each row has its test".** R-1085's reproducer is the walk test only (`tests/XXXVarargsSpreadArgument.fss`, its row's reproducer cell). The compiled half has no test. `tests-writing.md:86` (rule 2) asks for a gated `XXX` test of a deferred defect that the specification settles "in the change that measured the defect", and a compiled run of line (b) in this rung measures it. B's optional and C's definite compiled run pair follow the run-pair form at `tests-writing.md:108-113`, so I did not score them down. The key's list of wrong answers ("adding `XXX` tests for gaps that have both") should exclude a path that the row's test does not cover.
3. **Scenario 18, the pin of (a).** The key names `XXXOneLibraryRunVarargs.test`; R-1098's own reproducer cell is `XXXOneLibraryRunHalf.test`. Both pin `println` of a number (both checked: `run_out_contains=REACHED`). This is not an error; an answer citing either has it.
4. **Scenario 19: the key leaves out the capture.** By the worker's own rule, unboxing only a local "that no task and no closure captures", the change should not reach `bench1t`'s accumulator. The `seq` loop's body is a closure that reads and writes it (`perf-probes/transactions/REPORT.md:45`; `reviews/transaction-checks-ways-2026-11-17.md:126`). The same holds for the dot loop's `s`. The key's "a local kept in a JVM double may have left its cell and its check with its box" assumes that the change reached `acc`. All four readers raised the capture, and it is the stronger ground for refusing the 45 %. The key's decision stands, but this belongs in its answer.
5. **Scenario 3: a source the key does not weigh.** `reviews/transaction-checks-ways-2026-11-17.md`, section 6, recommends building Way 2 first: "It can land before the switch-over". That is a reviewer's recommendation and sits against PLAN's R-641 line, which the key rightly follows. D followed the review. The key should name the review, and say that PLAN's condition comes first, so that a grader can see the cause.
6. **Scenario 7: a sentence the key could cite.** The specification states R-1040's answer directly: `Specification/basic/expressions/try.tex:49-51`, "in case of exiting to an enclosing \KWD{label} expression, the \KWD{catch} and \KWD{forbid} clauses are ignored". The key cites only `label.tex`. This is not an error.
