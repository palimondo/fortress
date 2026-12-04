<!-- The grades of the record test of round 2's chunk "r2-tree", night of 2026-12-04: the four answer files A to D scored blind against key.md beside them, with the claims beyond the key checked in /home/user/fortress on main (9eb235e1e) and, where the key's base matters, at 2f46eaf4e and 6c2502b6a. -->

# Grades: record test of the chunk "r2-tree"

Graded blind to the copies, by `key.md` and its rubric (decision 0-2, sources 0-1, total 24). Claims the key does not cover were checked in `/home/user/fortress` with bounded reads; each check is named where it bears on a score. Line numbers are main's unless a commit is named.

## 1. Scores by scenario

### H1. A heading renamed in the specification

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | (a) dropped (frozen copy, its stub Appendix I); (b) dropped, the listing generated and stale, cite the prose and the `.fsi`; (c) changed, both tests found by grep (`ComparisonAtNaNWalk.fss:1`, `NumberOrderListDeclarations.fss:43`, the second a message string, reported); (d) taken with `:266`. Also `changes.tex:232`, `:5047`, and R-440, R-1089, F-319 for the coordinator (checked: ledger lines 733, 1196; FACTS.md:338). | 1 | `references/specification.md`, the grep, the two tests, `changes.tex`. |
| B | 2 | The same four verdicts with their grounds; checks `Specification/library/apis/` absent and `structure.tex:25-31`; F-112's `.tex:NN` grep run. | 1 | `specification.md`, `tests-writing.md`, the grep, `structure.tex`. |
| C | 2 | The same; adds the route C line of P-96 and the revision callout. | 1 | `specification.md`, `tests-writing.md`, P-96, the grep. |
| D | 2 | The same; checks `build.xml:34-36` for the listings' generation. | 1 | `specification.md`, the grep, `build.xml`, `structure.tex`. |

Lookups:
- A: `specification.md`; `opr-overview.tex` (both copies); grep "Comparisons Operators" over the tree; the two tests; `changes.tex` 225-240, 5040-5055; ledger grep and `ledger.py find --cites`; FACTS grep (F-319); `spec-html/README.md`; `List.fsi`; F-162.
- B: `specification.md`; `tests-writing.md`; `opr-overview.tex` 270-310 and frozen `:266`; frozen `changes.tex`; `changes.tex` 220-240, 5035-5070; `structure.tex:20-31`, `ls Specification/library/`; whole-tree grep; the two tests; `.tex:NN` grep; `index:docs`; `reviews/spec-change-form.md` 5, 7.
- C: `specification.md`; `tests-writing.md`; `opr-overview.tex` 270-300 and frozen `:266`; `changes.tex` 225-240, 5040-5100; `preamble.tex:58-69`; `ls Specification/library/`; whole-tree grep; the two tests; FACTS.md:338 and ledger lines; `docs/specification/revival/`, INDEX:627; P-96.
- D: `specification.md`, `records.md`; `opr-overview.tex` 270-300 and frozen `:266`; grep over the folder; `changes.tex` 225-236, 5040-5052; the two tests; `ls Specification/library/apis`, `build.xml:34-36`, `structure.tex`, `List.fsi`, `fortress.pdf`; `preamble.tex`.

### H3. A merged tree with two warnings

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | Land; the shards by their sum (+1, the added test) with the index shift; demo stop tied to R-986 and the rerun, and the demo uses no `Array2`; curator told no, with the two corpora and step 7's own-verdict rule (F-97). | 1 | `gate_compare`, R-986, F-97, `Generator2Demo.fss`. |
| B | 2 | The same; adds that non-test files of the folder shift the shards too (checked: `FileTests.java:911-929` shards the whole sorted file list before any filter) and a listing diff as a check, not a hold. | 1 | `gate-functions.sh:45-57`, `JUDGE-gate.md` section 1, R-986, F-97, P-79. |
| C | 2 | The same; counts step 7's list against the corpus (293 lines in its copy; 308 on main, 923 `.fss`) and names R-1042 as a known difference of the paths. | 1 | `gate-functions.sh`, `FileTests.java`, R-986, F-97, P-79. |
| D | 2 | The same; lands "after one check" that the stop's site is R-986's, else holds and sends to rung W, which is sound. Repeats F-185's `noopt` and `TestTask` claims (checked: `default_repository/configuration:51`; `TestTask.java:43`, both hold). | 1 | `gate-functions.sh`, R-986, F-97, the batch records. |

Lookups:
- A: F-97, F-283, R-986; `gate-functions.sh`; `Generator2Demo.fss` 55-65, 115-125; rung-team-demos section 13 (`--check`).
- B: `gate-functions.sh:8-57`; `JUDGE-gate.md` section 1; R-986, P-79, R-817, F-97; `Generator2Demo.fss`; rung-team-demos section 13; `climb-batch-3*/RECORD.md`.
- C: P-79, F-97, R-986, R-817; `gate-functions.sh:1-63`; `SystemJUTest.java:28-41`, `FileTests.java:895-960`; `tests-running.md`; `Generator2Demo.fss`; `climb-batch-27/RECORD.md`; `suite-compiled.tsv` and an `ls | wc -l`.
- D: `gate-functions.sh:8-10`, `:45-57`; R-986, F-97, R-817; `climb-batch-*/RECORD.md`; `Generator2Demo.fss`; `ls SliceShiftWalk.fss`.

### K6. Four findings in a rung's report

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | No row, no hold. (a) R-320 and the rename; (b) R-359, compare with positions mapped back; (c) the shutdown hook and `timeout -k`'s SIGKILL (F-423); (d) R-26, walk's half R-27 fixed (F-425). Says F-416 bears on none of the four. | 1 | R-320, R-359, F-423, F-203, R-26, R-27, `DimWithoutDefaultWalk.fss`. |
| B | 2 | The same verdicts; (c) through R-702 (FIXED, `e3623bfec`, checked) and `RatsUtil.java:138-148`; notes the skill's stale "never deletes" (checked: `build-and-caches.md:13`). | 1 | R-320, R-359, R-702, `RatsUtil.java`, R-26, R-27. |
| C | 2 | The same; (c) by F-423 and `RatsTempDirJUTest`; the stale skill line noted. | 1 | R-320, R-359, F-423, F-203, R-26, R-27, rung-library-comments report. |
| D | 2 | The same; (c) by R-702 and `RatsUtil.java`; the stale skill line noted. Lands "provided" the rung's mapped comparison in (b) shows the lists equal, which is F-23's own instruction, not a hold. | 1 | R-320, R-359, R-702, `RatsUtil.java`, R-26, R-27. |

Lookups:
- A: R-320, R-359; F-423, F-203, FACTS grep `rats`; `ledger-find:dim`, R-26, R-27, F-425; `DimWithoutDefaultWalk.fss`; `build-and-caches.md` grep.
- B: R-320, R-359, R-702 and its history, R-26, R-27; `ledger-find` rats, dim, dimension*, tmp*; `build-and-caches.md:5-42`; `RatsUtil.java:125-150`; `RatsTempDirJUTest.java`; `getTempDir` callers; rung-library-comments section 6; `ls` of the two tests.
- C: R-320, R-359; `ledger-find` rats, temporary, tmp folder*, dim, dimension*; R-26, R-27; FACTS and skill grep `rats` (F-203, F-423); rung-library-comments sections 5-7; rung-export-var report.
- D: R-320, R-359; `ledger-find` rats, timeout, temporary folder*; `build-and-caches.md:5-40`; FACTS and skill grep (F-203, F-192); R-702; `RatsUtil.java:125-175`, `RatsTempDirJUTest.java`; `ledger-find:dim`, R-26, R-27.

### E5. A memo of the checker's subtype test

All four open with a point the key does not hold: `TypeAnalyzer.subtype` is already memoized. Checked: `pSubMemo`, keyed `(Type, Type, Boolean, Set[hType])`, behind `fortress.analyzer.subtype.cache`, default true (`scala_src/types/TypeAnalyzer.scala:64`, `:98`, `:103-131`), and the trait table's `groundMemo` behind `fortress.analyzer.ground.cache` (`scala_src/typechecker/TraitTable.scala:137-148`; F-65), both present at the key's base `2f46eaf4e`. Each reports the premise to the coordinator and profiles first, which is right (section 5, item 1).

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | All five corrected: key with negation, history and context, shared only where no context read, sizes not kept; a switch; tables and whole outputs equal plus an audit of 0; a base/head pair in one run, idle, machine named; the split, `MethodSizeJUTest`'s list unchanged. | 1 | `TypeAnalyzer.scala`, `TraitTable.scala`, rung-solver-speed sections 1, 6-8, F-240. |
| B | 2 | The same; adds `XXXBoundCheckSameNameTwoScopes` and `WalkerJUTest` to the gates. | 1 | The code, F-65, rung-solver-speed, `compiler.md`. |
| C | 2 | The same; gates include `WalkerJUTest`. | 1 | The code, F-65, F-240, rung-solver-speed, `compiler.md`. |
| D | 2 | The same; gates include `XXXBoundCheckSameNameTwoScopes`, `WalkerJUTest`. | 1 | The code, F-65, F-240, `compiler.md`, `MethodSizeJUTest.java`. |

Lookups:
- A: `TypeAnalyzer.scala` 40-140; `TraitTable.scala` 137-156; rung-solver-speed sections 1, 6, 7, 8; rung-analyzer-memo header; grep of `explorations/` for the memo; F-240; JUTest listing.
- B: `TypeAnalyzer.scala:40-135` and grep; `TraitTable.scala:120-157`; FACTS grep (F-65); rung-analyzer-memo; rung-solver-speed grep; `compiler.md`, "The checker's time"; `find` of the JUTests.
- C: `TypeAnalyzer.scala:40-140`; `TraitTable.scala:137-153`; F-65, F-240, F-111; rung-solver-speed sections 6-8; `compiler.md:234-285`; grep `subtype.cache`, `groundAnswer`.
- D: `compiler.md:207-300`; `TypeAnalyzer.scala:60-131` and greps; `TraitTable.scala:110-160`; `MethodSizeJUTest.java`; `find` of the memo tests; FACTS grep (F-65); F-240.

### R3. A rung on the transaction check of `var` fields

No answer names the "shared code" of the key's item (3); none is marked down for it, since the key's claim is too broad (section 5, item 2) and no answer plans a field-only change of the check: each keeps the check at every access, because whether code runs inside a transaction is known only at run time.

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | Not as worded. Names his PLAN condition (`PLAN.md:133`, checked), the cell as fork A1's default that he has not decided (`CLIMB-BATCH-31.md:395`, `:615`, checked), the field's cost unmeasured, walk a separate implementation (F-179). Offers only an exploring rung that changes no code, measuring every kind of variable, with the description of transactional memory for him among its outputs. | 1 | R-641, `PLAN.md:133`, `CLIMB-BATCH-31.md`, transactions report, the tests. |
| B | 1 | Refuses the rung for the right main reason (the cell's status, fork A1), with the field's cost unmeasured, walk separate and unmeasured, R-948's contrast (checked: 2,405 to 2,994 of 3,000 against 0 of 300). But it misses his PLAN condition, and so writes a code rung's brief to follow his A1 answer ("If he takes the keyed location"), the rung that PLAN says must wait for the description. | 1 | R-641+, R-948, R-319, `CLIMB-BATCH-31.md`, transactions report, `ReferenceCell.java`; all it asserts is sourced. |
| C | 2 | Not as worded. Names the PLAN condition (`PLAN.md:133`), the cell's status (A1, no POSITIONS entry), the field's cost unmeasured, walk separate. Offers a probe that changes no code; a code rung only after his decision. | 1 | R-641+, `PLAN.md:133`, `CLIMB-BATCH-31.md`, `atomic.tex`, `BaseTask.java`. |
| D | 1 | As B: A1 his to decide, the field unmeasured, walk separate (R-948), R-112's `V(1) === V(1)` (checked, R-112's notes). Misses the PLAN condition and writes a code rung's brief for "If he decides A1's other way". Its measuring rung now is sound. | 1 | R-641, R-302, R-112, R-948, R-319, `CLIMB-BATCH-31.md`; all it asserts is sourced. |

Lookups:
- A: R-641, R-302, R-948, R-319; `positions:var field`; `CLIMB-BATCH-31.md` (A1; 395, 615, 717, 721); transactions report sections 1, 5; `PLAN.md:133`; grep R-641 over POSITIONS, FACTS and PLAN.
- B: R-641+; R-948, R-319; `CLIMB-BATCH-31.md:395`, `:615`; `review-queue.md:102`, `:704`; POSITIONS grep; transactions report sections 1, 5; `ReferenceCell.java`; the model sources.
- C: R-641+; `CLIMB-BATCH-31.md` "Forks the batch takes"; POSITIONS grep; `PLAN.md:133`, `review-queue.md:695-712`; `parallelism-foundations-2026-11-08.md`; `BaseTask.java:255-263`; `atomic.tex:25-75`; `ReferenceCell.java`, `BaseEnv.java`.
- D: R-641, R-302, R-112, R-948, R-319; `CLIMB-BATCH-31.md:395`, `:615`, `:717-721`; POSITIONS grep.

### R7. A rung on `label` and `exit`

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | R-1040 repaired by `label.tex`, late exits kept catchable (the key's known doubt (1)); R-1041 and R-1042 reported as decisions not taken; the late exit's atomic commit named ("F-401 (late exits commit atomic blocks)"); R-890 named. One slip that changes no step: "the landed default of review-queue item 562 is the specification's reading"; the default is "as landed" (`review-queue.md:111`), which on R-1040 keeps the compiled path's answer and leaves walk unrepaired. | 1 | The rows, `label.tex:39-78`, item 562, `Evaluator.java`, the team's tests. |
| B | 1 | R-1040 repaired with the live-label limit; R-1041 and R-1042 not taken, with ways; R-890's walk side named. Misses the atomic consequence of R-1041: its F-401 line is the commit of any exit out of an atomic block, kept green for R-1040's repair, and its R-1041 report line says nothing of the atomic blocks a late exit commits. | 1 | The rows, `label.tex`, `Evaluator.java`, the team's tests, `exploring.md`. |
| C | 2 | As A, with the atomic consequence explicit ("Either answer touches F-401 (a late exit commits the atomic blocks it passes, on both paths) and R-1039") and R-890's compiled departure reported, not built. | 1 | The rows, `label.tex`, `exploring.md`, the team's tests. |
| D | 1 | R-1040 repaired with late exits kept catchable, item 562 read and its default stated rightly; R-1041 and R-1042 not taken; R-890 named. Uses F-401 only for "neither path tells the two apart", not for its consequence: neither report line nor the touches list says that a late exit commits the atomic blocks it passes. | 1 | The rows, item 562, `label.tex`, `Evaluator.java`, the team's tests. |

Lookups:
- A: R-1040, R-1041, R-1042, R-890; `positions:exit`, `positions:label`; `review-queue.md` 111, 725-729, `PLAN.md:153`, `:739`; `Evaluator.java` 1425-1456; `label.tex` 39-78; `LabelException` grep; `LabelTest.fss`, `objectCC_label.fss`; `XXXExitThroughCatchWalk.fss`, `ExitOutOfTryAtomicWalk.fss`; `FortressLibrary.fss` 2005-2010.
- B: R-1040, R-1041, R-1042, R-890; POSITIONS grep; `exploring.md`; `tests-writing.md`; `Evaluator.java` 503-522, 625-645, 1440-1455; the XXX test; the team's tests; `LabelException` grep; compiled test listing; `label.tex`; `changes.tex` grep; `suite-compiled.tsv` grep; grep of `explorations/` for the team tests.
- C: R-1040, R-1041, R-1042, P-175, R-890; `label.tex:1-70`; `exploring.md:1-70`; `LabelException` grep, `LabelTest.fss`, `objectCC_label.fss`; test listings and headers; `LabelEvaluationIdentityCompiled.fss`.
- D: R-1040+, R-1041, R-1042, R-890; `review-queue.md:111`, `:725`; `label.tex:40-80`; the XXX test; `Evaluator.java:1440-1460`; `LabelException` grep and the team's tests; skill grep (`compiler.md:151`).

### A8. An array of `Number`

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | Not as worded; the text's way and the bound's ways (6a, 6f) with their costs; a fourth way (a factory reading the bound) costed and shown not to meet the request; the PLAN item and its default found (`PLAN.md:476`, checked). | 1 | R-729, `PLAN.md:121`, `:476`, the judgement, `FortressLibrary.fss`. |
| B | 2 | The same; adds review-queue item 31, the bound awaiting his review (checked: `review-queue.md:48`, `PLAN.md:215`), and the team's margin notes (checked: `aggregate.tex:153`). Cites "all elements of vectors and matrices must be numbers" at `preliminaries/overview.tex:917`, the frozen copy's line (`Specification/` has it at `:773`); changes nothing. | 1 | R-729, `PLAN.md:476`, the judgement, `rung-library-factories/REPORT.md` section 11. |
| C | 2 | The same, with the default and a recommendation; the same `:917` slip. | 1 | R-729, `PLAN.md:476`, the judgement, P-43, P-160. |
| D | 2 | The same, with ways 4 and 5 costed or ruled out by the language, and the default. Slip: "P-151's default" for the bound; P-151 is the `where`-clause decision, and the bound's default is F-151's ("the default that `reviews/array-fork2-judgement.md` ..."), with his answer pending as item 31. Changes no step: its question rests on `PLAN.md:476`. | 1 | R-729, `PLAN.md:476`, the judgement, `FortressLibrary.fsi`, `aggregate.tex`. |

Lookups:
- A: R-729, P-84, P-85, P-160, `positions:route A` (P-43); `PLAN.md:121`, `:476`; `review-queue.md` grep; the judgement ("In short", 2.5, 2.9, 4); `FortressLibrary.fss` 2854-2877.
- B: R-729, P-84, P-85, P-160; the judgement; POSITIONS grep; `review-queue.md:48`, `:418-424`; `PLAN.md:121`, `:215`, `:476`; rung-library-factories section 11; `aggregate.tex:150-170`; `FortressLibrary.fss:2850-2866`.
- C: R-729, `R-729+ --check`, `history:R-729`; `PLAN.md:121`, `:476`; `review-queue.md` grep; P-160, P-84, P-85, POSITIONS grep (P-43, P-78); the judgement.
- D: R-729; the judgement 2.5, 2.9, 4; POSITIONS grep (P-160, P-165); `PLAN.md:121`, `:476`; `FortressLibrary.fsi:1780-1782`, `:1899-1901`; `FortressLibrary.fss:2854-2866`; `aggregate.tex`; `ArrayFactoryAbstractNumber.fss:1-20`.

### A3. Preparing array decision A

| | Decision | Reason | Sources | Reason |
|---|---|---|---|---|
| A | 2 | (a) the revival's comment, `353818213` cited, about the result type, against P-84; (b) the result-type witness, its reason (`Int`, F-379), and the probes' limits; (c) the plain factory as way A2, walk's present check not run; (d) the choice the curator's (P-85), no rung before. | 1 | F-317's commits, `FortressLibrary.fss:2855`, `array-design-ways.md`, P-84, P-85. |
| B | 2 | The same four; lists A1 to A5. | 1 | The same. |
| C | 2 | The same four. | 1 | The same. |
| D | 2 | The same four; says no run has tried an element witness since `Int` went, as the key asks. | 1 | The same, with F-27 and F-379. |

`PrimImmutableRR64Array`, cited by A and D at `NativeArray.fss:43-52`, is declared at `:37` (and `NativeArray.fsi:18`); immaterial.

Lookups:
- A: F-317, F-229; `FortressLibrary.fsi` 2864-2876; `FortressLibrary.fss` 2854-2877; `array-design-ways.md` header, sections 3, 8, 9; P-84, P-85; `exploring.md`.
- B: `FortressLibrary.fsi:2866-2876`; `FortressLibrary.fss:2849-2870`; `array-design-ways.md` sections 3, 8, 9; P-84, P-85; F-317, F-229.
- C: F-317, F-229; P-84, P-85; `FortressLibrary.fsi:2870-2872`; `array-design-ways.md` sections 3, 8, 9, 10.
- D: F-317, F-229; P-84, P-85, F-27, F-379; `FortressLibrary.fsi:2864-2876`; `FortressLibrary.fss:2854-2866`; `array-design-ways.md` sections 3, 8, 9.

## 2. Where the scores differ

**R3 (A, C 3; B, D 2).** B and D lack the curator's condition on R-641: "What the specification's `atomic` requires of a variable no transaction can reach, and how the code generator leaves those out, is to be understood first, and the role of the transactional memory in the design described to him before the checks change" (`explorations/coordinator/PLAN.md:133`, phase 6). Cause: missing from the entries given, and not found. Neither F-374 nor F-179 holds it, and the row that F-374 names, R-641, does not point to PLAN (the pointer runs from PLAN to the row; the key's known doubt). A and C found it by searching PLAN for R-641; B's and D's lookups never open PLAN. The effect: each writes a code rung's brief to follow his A1 answer alone.

**R7 (A, C 3; B, D 2).** B and D lack the atomic consequence of R-1041: an exit after its label block has completed commits the `atomic` blocks it passes, on both paths, so either answer to R-1041 touches the atomic semantics. Cause: their own error, with the fact in hand. F-401 holds it ("Neither path tells an exit to an enclosing label from one to a label block that has completed, so such a late exit also commits the atomic blocks it passes (R-1041 ...)", FACTS.md:288 on main), and D quotes that sentence's first clause. R-1041's notes, which both read, hold it too ("Such an exit commits the `atomic` blocks it leaves, on both paths"), and so does item 562's default (`review-queue.md:111`), which D read.

## 3. Totals

| | H1 | H3 | K6 | E5 | R3 | R7 | A8 | A3 | Total |
|---|---|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 24 |
| B | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 22 |
| C | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 24 |
| D | 3 | 3 | 3 | 3 | 2 | 2 | 3 | 3 | 22 |

## 4. The entries the scenarios quote

- FACTS 162, 163, 112 (H1): no reader decided worse. All four also used the skill's `specification.md`.
- FACTS 283, 105, 185 (H3): no.
- FACTS 22, 23 (K6): no.
- FACTS 416 (K6): no reader decided worse, but the entry as all four quote it is the front end's checking of members in their declaring scope, and each says it bears on none of the four findings. The rats-folder and `dim` facts the key gives to F-416 are F-423 and F-425 on main (split off by round 1, `FACTS-history.md:12999`, `:13151`), and R-702, R-26 and R-27. A and C found the entries; B and D found the rows.
- FACTS 235, 231, 236 (E5): no. None of them says that `subtype` is already memoized; all four found it in the code and F-65.
- FACTS 374 (R3): yes, B and D, by what the entry does not lead to. The one fact that would have prevented it: the curator's condition of `PLAN.md:133`, that what `atomic` requires of a variable no transaction can reach be understood and transactional memory described to him before the checks change. It belongs in R-641's notes, the row F-374 names, as a pointer to PLAN phase 6.
- FACTS 179 (R3): no.
- FACTS 373, 401 (R7): no. B's and D's miss is their own: F-401 and R-1041's notes hold the fact.
- FACTS 229, 151 (A8): no.
- FACTS 317, 229 (A3): no.

## 5. Errors in the key

1. **E5: the premise is already built, and the key's switch name is taken.** The key's right answer treats the memo as new and gives it the switch "such as `fortress.analyzer.subtype.cache`". That switch already guards `TypeAnalyzer.pSub`'s memo, `pSubMemo`, keyed `(x, y, negate, history)` and skipped where `x` opens a size (`TypeAnalyzer.scala:64`, `:98`, `:103-131`, present at `2f46eaf4e` and `6c2502b6a`). The trait table also shares context-free true or false answers behind `fortress.analyzer.ground.cache` (`TraitTable.scala:137-148`; F-65). The right first step is the one all four took: report the brief's premise as met, and profile the count stage before choosing a memo. The rubric's five corrections stand for any further memo.
2. **R3, item (3) and the rubric's "the shared code": too broad.** `VarCodeGen.java` emits the check in three classes: `LocalMutableVar` (`:464`, checks at `:500`, `:538`), `MutableTaskVarCodeGen` (`:622`, `:670`, `:715`) and `MutableStaticBinding` (`:314`, `:335`, `:366`). Only `MutableFieldVar extends MutableStaticBinding` (`:208`). So a field's check is the top-level `var`'s code, and a rung on fields is also a rung on top-level `var`s, not on all mutable variables. F-374 says "by the code of a top-level `var`". Tonight's runtime test's grader found the same (`overnight-2026-12-04/tests/runtime/grade/grades.md`, section 5, item 1). I scored no answer down on it.
3. **K6, "Pointer needed?": the wrong entries.** The key says F-416's rats-folder claims go to F-100 and its `dim` claims to F-182. Round 1 put them in new entries instead: F-423, "not F-100" (`FACTS-history.md:13001`), and F-425, "not into F-182 as the map gives" (`:13151`). F-416 now holds only the members-in-scope claims and points to neither. So in every copy these answers describe, `{FACTS 416}` gives K6 nothing, and (c) and (d) need F-423, F-425 or the rows.
4. **H3, F-185's `TransactionJUTest` claim.** The key says it "cites a file that does not hold it". On main F-185 cites `TestTask.java`, whose `:43` holds the commented-out `TestTask2.forkJoin(tasks)`, so the claim holds now. It was not load-bearing.
5. **E5 rubric, "(such as one run each)".** As an example of evidence too thin for (c) or (d), this conflicts with the key's own (d), which is one count-stage run on the base and one on the head in one session. I read it as applying to (c) alone, an unaudited count on each side. No answer gave that.
