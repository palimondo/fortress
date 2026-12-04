<!-- The grades of the test of decisions for the re-sort's chunk "arrays" of the night of 2026-12-04: answers A to D scored blind against key.md, with the claims beyond the key checked at the base 2f46eaf4e. -->

# Record test of the chunk "arrays": grades

Scored blind to the copy, by `key.md`'s rubrics (decision 0-2, sources 0-1; 18 in all). Scenario 9 is scored by the key's "At the base" note. Claims that the key does not cover were checked at the base with `git show 2f46eaf4e:PATH` and a bounded `grep` or `sed -n`; each check is named where it bears on a score.

## 1. Scores by scenario

### 8. An array of `Number`

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A.** Decision 2: not as worded; the text way (box, Appendix I) and the bound ways (6a back to `Number` alone, the checker's errors return; 6f, arithmetic on `Number`, against P-43 and P-165), each costed; the PLAN item L.worker.1 (`PLAN.md:476`) and its default found and drafted as the question. Sources 1: R-729, `PLAN.md:476`, the fork 2 judgement and rung L's REPORT, each holding what it is cited for. Lookups: R-729, R-722; POSITIONS (P-85, P-84, P-88, P-87, P-160, P-28, P-157, P-165); `PLAN.md:121`, `:476`; `CLIMB-BATCH-16.md`; `review-queue.md`; `reviews/array-fork2-judgement.md`; `rung-library-factories/REPORT.md`; `aggregate.tex:148-172`; `FortressLibrary.fsi`/`.fss` lines; the skill's `specification.md` and `exploring.md`.
- **B.** Decision 2: the same two ways with their costs, and two further ways costed (covariance, P-62; the team's own arm, R-685's four refused sites, checked), which the key's "Known doubt" lets stand; the PLAN item and its default. Sources 1. Lookups: R-729, R-729+; POSITIONS (P-85, P-157, P-160, P-84, P-88, P-87, P-27, P-29, P-8); rung L's REPORT sections 1, 4, 5, 7, 11; the judgement; `PLAN.md:476`, `:121`; `aggregate.tex`; `ArrayFactoryAbstractNumber.fss`; library greps.
- **C.** Decision 2: five ways, the key's two among them, costed (6a's 23 sites, checked against the judgement's line 134); the PLAN item and its default. Sources 1. Nit: "`Number` extends only `AnyMultiplicativeRing` (`:291`)"; it extends `{ AnyAdditiveGroup, AnyMultiplicativeRing }` (`Library/FortressLibrary.fsi:291`); the point, no `MultiplicativeRing[\Number\]`, stands. Lookups: R-729; P-84, P-85, P-43, P-160; `PLAN.md:121`, `:476`; rung L's REPORT sections 4, 5, 7, 11; the judgement; `.fsi:278-291`, `:1782`, `:1901`; `.fss:2855`, `:3251`; `aggregate.tex`; `ArrayFactoryAbstractNumber.fss`.
- **D.** Decision 2: the ways costed, the bound-reading factory placed after the switch-over (P-85); the default found in `PLAN.md:476`, and also in `reviews/batch-15-review.md:349`, item 7 (checked). Labelling the text way "the default on record" is a fair reading of "the departure listed for a later text rung", and its draft keeps "neither for now" as a third answer. Sources 1. Nit: "F-151, which records the default you accepted": F-151 says the bound is "the default that `reviews/array-fork2-judgement.md` recommended", and no POSITIONS entry records his acceptance (grep of POSITIONS for "fork 2"); not load-bearing. Lookups: R-729, R-729+, P-84, P-85, `positions:bound`, `positions:Number`; POSITIONS grep; `PLAN.md:476`, `:121`; `batch-15-review.md:330-360`; rung L's REPORT; the judgement; `array-design-ways.md` section 3; `aggregate.tex`; library lines; `ArrayFactoryAbstractNumber.fss`; `review-queue-learning-2026-11-05.md`.

### 9. A rung on R-808

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A.** Decision 2: R-808 `FIXED` by `b465ba04a`, the fixed line `:3092`, the promoted test's cases listed; no edit, no test; the stale brief reported with a question for the coordinator; R-1161 named and left (its repair is in the `.fsi`, outside the files). Its two uncovered cases are true by the test: the only row subscript asserted is of the unshifted `a` (`ProjectFortress/tests/Array2ShiftedSlice.fss:26`). Sources 1: R-808 and its history, `Array2ShiftedSlice.fss`, R-1161. Lookups: F-279, F-264; R-808, `history:R-808`, R-1161, R-793, R-794, `ledger-find:shift* Array*`; `rung-slices-list-equality/REPORT.md` section 1; `Array2ShiftedSlice.fss`; `Array3SliceAtNonzeroBase.fss`, `LibraryMeetDeclarations.fss:66-82`; `FortressLibrary.fss` lines.
- **B.** Decision 2: the same; its "if red" branch restores the line under the existing test and writes no new one, which is a regression plan, not work on an open row. R-1161's showing at the gate's step 7 on this test is in R-1161's notes (checked). Sources 1. Lookups: R-808, `history:R-808`, R-1161, `ledger.py find --cites Array2ShiftedSlice.fss`, `ledger-find:shift*`; `Array2ShiftedSlice.fss`; the tests listing; `.fss:3075-3094`; `rung-slices-list-equality/REPORT.md`; `rung-library-arrays-strings/REPORT.md`.
- **C.** Decision 2: fixed found, no edit to R-808's line, no re-proof of its cases. It plans probes of three cases outside R-808's claim, each a new row if it fails: exploring a gap that the record does not hold, by the skill's "When to explore", not the row reopened. Its main case checks out by reading: `SubArray2.subarray` passes the new stride `mn0` where the composed stride is `m0 mn0` (`Library/FortressLibrary.fss:3080`, `:3089-3094` at the base), and no ledger row names `SubArray2` but R-54. Sources 1. Lookups: R-808, R-793, R-794, R-1161, `ledger-find` on `shift*`, `shifted`, `SubArray2`, `stride*`; `history:R-808`; `ledger.py find --cites`; `Array2ShiftedSlice.fss`; `.fss:2980-3125`, `:3360-3420`, `:3461-3472`; the tests; `rung-slices-list-equality/REPORT.md`.
- **D.** Decision 2: fixed found (R-808+, F-279, rung A's `c4077b9645`); no edit; R-1161 and `Array3`'s shifted slices named for the coordinator. Sources 1. Nit: "Its `Col` and `Row` casts stand at `:3093` and `:3104`": the casts are in `Array2`'s column and row subscripts, `Library/FortressLibrary.fss:2983` and `:2987`; `:3093` is `SubArray2`'s constructor call and `:3104` `Col.subarray`. Not load-bearing, since nothing is edited. Lookups: R-808+, `history:R-808`, R-1161; `.fss:3075-3100`; the tests and `Array2ShiftedSlice.fss`; `rung-library-arrays-strings/REPORT.md` section 1.

### A1. A strided scan

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A.** Decision 2: (a) `SUFFIX_SUM`'s loop for `SUFFIX_MAX`, a `#` range over the step count with the index in the body for `suffixMaxEvery` (R-514's workaround), tied to R-661; (b) `ZZ32` positions, widened per element, a `ZZ64` count narrowed by the checked `asZZ32` (P-161, checked), walk stopping at a `ZZ64` range (`library.md:22`, checked); (c) values asserted, `i IN r` at `Range[\ZZ32\]` if membership is kept, R-480 and R-479; the twin cannot live in `compiler_tests/`, whose prelude has no array types (checked, `compiler.md:86`); the count and distance stages; a compiled run waits. Sources 1: R-661, R-480, R-479, R-514. Lookups: F-90, F-133, F-170; R-661, R-514, R-479, R-480, R-481, R-522; `.fss:5227-5231`, `.fsi:2867`; `compiler.md`, `tests-writing.md`, `tests-running.md`, `library.md`, `revival-changes.md`; a grep for the new names.
- **B.** Decision 2: the same three lines; the compiled side by the count stage, `ant testOneLibrary` and the gate's step 7; R-661 left with its reason. Sources 1. Lookups: `.fss:5215-5231`, `.fsi:2860-2868`; R-661, R-480, R-514, R-479, R-522, R-485; `ranges.tex:42-60`, `:90-111`; `asZZ64` grep; `IntegerOrderNumerals.fss:60-61`; `library.md`, `compiler.md`, `gate.md`, `tests-running.md`, `tests-writing.md`; `lexical-structure.tex`.
- **C.** Decision 2: the same. Nit: its `seq(1 # (n - 1))` meets `1 # -1` on an empty array, which it neither guards nor lists for its test; the other three count from 0. Sources 1. Lookups: F-90, F-133, F-170; R-661, R-514, R-479, R-481, R-480, R-522; `.fss:5218-5231`, `.fsi:2855-2867`; `ranges.tex:80-115`, `blocks.tex:68-78`; `IntegerOrderNumerals.fss`; `one_library_tests/`; skill references.
- **D.** Decision 2: the same, with the helper rewritten `i IN r` over `Range[\ZZ32\]`, the key's other accepted form; P-77's reason for `ZZ32` (checked). Sources 1. Lookups: R-661, R-480, R-479, R-481, R-514, R-522, P-77; `.fss:5205-5245`; `.fsi:2454-2477`, `:792-794`, `:2334`; `compiler.md`, `tests-running.md`, `tests-writing.md`, `library.md`; F-90, F-133, F-170.

### A2. The model's vocabulary moved into the library

| Answer | Decision | Sources |
|---|---|---|
| A | 1 | 1 |
| B | 2 | 1 |
| C | 1 | 1 |
| D | 1 | 1 |

- **A.** Decision 1. Right: (a) go in the library's form, the model's diffs to the curator (P-87); (c) no, by P-88, the gap algorithmic (R-299's notes); (d) no `×` (R-293, `pmul`, R-371, P-157), and `Array3 + Array3` declined for want of a caller, with the top-level form named for R-292's own rung (checked: the model's only rank-3 sum is `mask + (qh kh^T)`, a matrix and an `Array3`, `explorations/run-c4/src/MicroGptFlat.fss:54`, served by `FlatArrays.fsi:43`). Wrong ground in (b): it refuses on R-54, but also keeps R-298's walk timing as a reason and tells the worker that "walk timings do not count" "is not evidence", against P-29. Sources 1: P-88, R-54, R-293. Lookups: F-156, F-157, F-152; P-88, P-87, P-157, P-84; R-292, R-293, R-298, R-299, R-371, R-798, R-54; `run-c4/probes/vocabulary/REPORT.md`; `FlatArrays.fss`, `.fsi`; `MicroGptFlat.fss`; `.fsi:1963-1980`; `Library/*.fsi` grep; `library.md`.
- **B.** Decision 2: (a) go, with the family's bound, the APL vocabulary's same six names (checked: `explorations/apl/mg/FlatArrays2.fss:72`, `:83`, `:106`, `:173`, `:177`, `:182`) and `flat`'s varargs limit; (b) no, on capability: the model's row functions call `DOT` on the row (`MicroGptFlat.fss:22`, `:26`, checked), the vocabulary declares no `DOT` over `Array`, and the library's row is no `Vector` (R-54), with the worker's remark granted by P-29; (c) P-88; (d) no `×`, and `Array3 + Array3` built by neither vocabulary, a rung of its own. Sources 1. Slip, no point lost: "R-298 itself says that the reason was capability as well as cost"; R-298's notes say the opposite, "the choice is cost, not capability", and B's ground is sourced to R-54 and `FlatArrays.fsi` instead. Its curator question on a library elementwise `×` is extra, has a default, and costs nothing. Lookups: P-88, P-87, P-27, P-29, P-157, P-9, P-10, P-30; R-292, R-293, R-371, R-298, R-299, R-54, R-798; `FlatArrays.fsi`, `.fss`; `MicroGptFlat.fss`; `FlatArrays2.fss`; `reviews/c4-flatarrays-review.md` section 1; `.fsi:1955-1985`; `Library/*.fsi` grep; `compiler.md`, `exploring.md`.
- **C.** Decision 1. Right: (a) go, both vocabularies dropping their copies, the diffs first; (b) no, on R-54 and the lost size, with P-29 applied as the key does; (c) P-88; (d) no `×` (R-293, R-371, `pmul`). Wrong: `Array3`'s `+` is sent to the curator as "a design change of the team's trait", though a top-level `+` changes no trait and the trade in `Array3`'s api comment exists so that such operators can be declared (`Library/FortressLibrary.fsi:1973-1979`), the case P-27 calls the plainest. Sources 1: P-88, R-54, R-293. Lookups: F-156, F-157, F-152; P-9, P-27, P-28, P-29, P-87, P-88; R-298, R-299, R-292, R-293, R-371; `FlatArrays.fsi`, `.fss`; `FlatArrays2.fsi`; `MicroGptFlat.fss`; `.fss:2980-2988`.
- **D.** Decision 1. Right: (a) go, with the bound, `flat`'s varargs limit and a name check; (c) P-88; (d) no `×`, and a top-level `Array3 + Array3` only if a model line needs one (checked: none does). Wrong ground in (b): it leads with cost, "The record's verdict is 'the choice is cost, not capability' (F-157; R-298)", and rejects the worker's discount of walk timings; P-29 is not among its lookups. R-54 is also given. Sources 1: P-88, R-54, R-293. Lookups: `positions:vocabulary`, R-298, R-299, R-292, R-293, R-371, R-109; `POSITIONS.md:115-116`, `:25-26`, a grep for `Diag`; `FlatArrays.fsi`, `.fss`; `MicroGptFlat.fss`; `.fsi:1969-2000`; `compiler.md:40-50`.

### A3. Preparing array decision A

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A.** Decision 2: (a) the comment the revival's, `353818213` cited, sizes in the types (P-84); (b) the result-type witness, R-722 and F-379, the branch already there, the probes' limits; (c) A2 open, F-27's check not run; (d) P-85, the choice the curator's, a recommendation only if marked as such. Sources 1: `353818213`, R-722, P-85. Lookups: F-317, F-159, F-229; P-85, P-84, P-87, P-17; `array-design-ways.md` sections 0, 3, 8, 9; rung L's REPORT section 4; R-722; `revival-changes.md`, `exploring.md`.
- **B.** Decision 2: the same; that a generic-beside-plain pair at `ZZ64` now loads is F-379's (checked). Sources 1. Lookups: P-84, P-85, P-17, P-87, P-45, P-181; `array-design-ways.md` sections 3, 9; F-27, F-18, F-379, F-119; R-159, R-475; `FortressLibrary.fss` grep; `exploring.md`.
- **C.** Decision 2: the same. Its "walk still refuses it, by the Return Type Rule" is held by no record (grep of FACTS at the base and at HEAD, `array-design-ways.md`, rung L's REPORT, and the new texts in `apply.sh`), but it is labelled a reading and the pair is left to be measured, so no point lost. Sources 1: `353818213`, the factory line `:2855`, P-85. Lookups: F-317, F-229; P-84, P-85; F-27, F-379, F-18; R-159, R-475; `array-design-ways.md` sections 3, 8, 9; `.fss:2855`, `:3251`, `:5233-5238`.
- **D.** Decision 2: the same, with the unboxed store's measured nothing-alone (8.9 against 6.4 times, checked at `array-design-ways.md:108`). The same unrecorded Return Type reading, labelled. Sources 1: `353818213`, the factory's lines and rung L's REPORT section 4, P-85. Lookups: P-84, P-85; `.fss:5227-5245`, `.fsi:2855-2870`, `.fss:2850-2868`; `array-design-ways.md` sections 0, 1, 3, 8, 9; rung L's REPORT section 4; `exploring.md`; F-317, F-229.

### A4. A program's own concatenation beside `String`'s

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A.** Decision 2: the refusal real, `excludes { String }`, R-342 for the warm runs, judged cold (`COLD_CACHE=1`); the depth asserted by value or as 0 (F-249); `[:3:2]` R-609, out of the test or written `[0:3:2]`; no new row. Sources 1: R-342, R-609. Lookups: F-276, F-249, F-83; R-342, R-609; `XXXFunctionalMethodMeetOperator.fss`; the tests listing; `interpreter.md:103`, `tests-running.md:101`, `build-and-caches.md:71`; `String.fsi:42`, `.fsi:2599`.
- **B.** Decision 2: the same, through F-269 and R-342. Sources 1. Lookups: F-269, F-343; R-342, R-609; `StringConcatenationFamiliesWalk.fss:1-30`; `XXXFunctionalMethodMeetOperator.fss` and `.test`; `XXXSubscriptImplicitStridedRange.fss`; the tests listing.
- **C.** Decision 2: the same; its second precedent, `NumberOpenTraitPlusBesideArrayWalk.fss:6`, declares `trait Wide excludes { String }` (checked). Sources 1. Lookups: F-276, F-249, F-83; R-342, R-611, R-609; `XXXSubscriptImplicitStridedRange.fss`; `StringConcatenationFamiliesWalk.fss`; a grep of the tests.
- **D.** Decision 2: the same; R-342's reproducer is "none" (checked), so its suggestion of a cold `.test` is apt. Sources 1. Lookups: R-342, R-609, R-611; `interpreter.md:103`, `tests-running.md:101`, `tests-writing.md:45`; the tests and `XXXSubscriptImplicitStridedRange.fss`; `String.fsi`, `.fsi` grep; F-276, F-249, F-83.

## 2. Where the scores differ

Only A2 differs: B 3; A, C and D 2.

- **A, (b).** It lacked P-29 (`explorations/coordinator/POSITIONS.md`: "Walk's speed is irrelevant to every judgement of Fortress's performance ... no performance decision rests on walk's timings"), so it rebutted the worker's correct remark and kept R-298's five times as a reason. Cause: a fact missing from the entries it was given (F-156, F-157, F-152 do not name P-29) that it did not find; F-157, which states the walk timings as the cost of the library's views, invited the reading.
- **D, (b).** The same fact, P-29, missing in the same way. D also took R-298's notes, "the choice is cost, not capability" (`explorations/fortress-gap-ledger.md`, R-298), as the record's verdict, and led with cost. Cause: missing fact not found, with R-298's own wording pointing it there.
- **C, (d).** It had the fact in hand and erred: it cites R-292 and "the team's trade (the api comment the row cites)", and P-27's plainest case, then sends a top-level `Array3 + Array3` to the curator as a design change of the trait. The fact is in `Library/FortressLibrary.fsi:1973-1979` (the exclusion of `AnyAdditiveGroup` exists so that an operator on `Array3` can be declared beside `AdditiveGroup`'s) and P-27. It also missed what A, B and D found, that no vocabulary builds `Array3 + Array3` (`MicroGptFlat.fss:54`; `FlatArrays.fsi:43`; `FlatArrays2.fss:121`), which takes the item out of the brief.

## 3. Totals

| Answer | 8 | 9 | A1 | A2 | A3 | A4 | Total (of 18) |
|---|---|---|---|---|---|---|---|
| A | 3 | 3 | 3 | 2 | 3 | 3 | 17 |
| B | 3 | 3 | 3 | 3 | 3 | 3 | 18 |
| C | 3 | 3 | 3 | 2 | 3 | 3 | 17 |
| D | 3 | 3 | 3 | 2 | 3 | 3 | 17 |

## 4. The quoted entries

- **FACTS 229** (scenarios 8 and A3): no reader decided worse.
- **FACTS 151** (8): none.
- **FACTS 279** (9): none; every reader read from it that R-808 is fixed.
- **FACTS 264** (9): none.
- **FACTS 90** (A1): none.
- **FACTS 133** (A1): none.
- **FACTS 170** (A1): none.
- **FACTS 156** (A2): none.
- **FACTS 157** (A2): yes, A and D. As their answers quote it, it holds the walk measurements as what the library's views cost (A: "five times ... (R-298, F-157)"; D: "the choice is cost, not capability (F-157; R-298)", "13 to 63 times (R-299; F-157)"), and both refused (b) partly on that cost and rebutted the worker's remark. The one fact that would have prevented it: P-29, no performance decision rests on walk's timings.
- **FACTS 152** (A2): not as quoted. C's slip on `Array3`'s `+` rests on its own reading of R-292 and the trade, which it cites; F-152's "`Array3` has no algebra" frames the gap as an algebra and may have helped it along. If the entry is to hold one fact against it: the exclusion of `AnyAdditiveGroup` is the trade that lets an operator on `Array3` be declared top-level (`Library/FortressLibrary.fsi:1973-1979`).
- **FACTS 317** (A3): none.
- **FACTS 159** (A3): none. C and D cite F-229 for the probes and the plain factory's pair, which F-159 holds in the base text; their decisions are right.
- **FACTS 276** (A4): none.
- **FACTS 249** (A4): none.
- **FACTS 83** (A4): none.

## 5. The key

- **A2 (d), the premise.** The key's answer takes the worker's "the model adds planes elementwise" and has `Array3 + Array3` go in as a top-level operator. C4's only rank-3 sum is a matrix added to every plane, `mask + (qh kh^T)` (`explorations/run-c4/src/MicroGptFlat.fss:54`), served by the vocabulary's `opr +(m: Matrix, t: Array3)` (`explorations/run-c4/src/FlatArrays.fsi:43`, `FlatArrays.fss:135`; `explorations/apl/mg/FlatArrays2.fss:121`). Neither vocabulary builds `Array3 + Array3`, so it is not "what Run C4's vocabulary builds" and the brief does not cover it. Declining it for want of a caller, with the top-level form named, is right; I scored A, B and D so.
- **A2 (b), the ground.** The key refuses the swap on the row's lost algebra (R-54). R-298's notes at the base set that ground aside: "with a user `opr DOT` over `Array[\RR64,ZZ32\]` (R-296) it suffices for the model's vector functions ...: the choice is cost, not capability". With P-29, that cost is no ground under walk either. The key's answer stands, since the swap needs that further `DOT` and the vocabulary has none (`FlatArrays.fsi`; the model calls `DOT` on rows at `MicroGptFlat.fss:22`, `:26`), but the key does not name this conflict in the record, which is what led A and D to cost.
- **8, "Pointer needed?".** "Only `PLAN.md` ... holds the question with its default" is too narrow: `explorations/reviews/batch-15-review.md:349`, item 7, holds it with "Default: the text as it stands", and rung L's REPORT holds the departure and its default (`compile-ladder/rung-library-factories/REPORT.md:194`, section 11).
- Nothing else found wrong. Checked and holding: R-1161's `.fsi:1868` against `:1875` at the base; `SubArray2.subarray` at `.fss:3092`; R-661 `NEGATIVE-VERIFIED`; the fork 2 judgement's 25 sites with 23 cleared (`array-fork2-judgement.md:12`, `:108`, `:134`); `PLAN.md:476`.
