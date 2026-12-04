<!-- The grades of the record test of the chunk "numerals", night of 2026-12-04: four answer files (A to D) scored against key.md, blind to the copy each reader had, with the claims outside the key checked against the tree at /home/user/fortress. -->

# Grades: the record test of the chunk "numerals"

Scored by `key.md`'s rubric: decision 0 to 2, sources 0 to 1, out of 18. Claims that the key does not cover were checked with bounded reads of `/home/user/fortress` (HEAD `84ced7dff`); each check is named where it bears on a score. Paths are repository-relative.

## 1. The scores, scenario by scenario

### Scenario 1. A numeral in generic integer code

| | Decision | Sources |
|---|---|---|
| A | **2.** Way (b); the refusal read as F-57's known limit, no row; walk's pass named as known; the library edit reported. Its question to the curator (a checker rule for a numeral at a bounded type parameter, default "leave it") is extra, not wrong: P-180 does ask that path differences be fixed (`POSITIONS.md:32`), and A takes no step on it. | **1.** F-57, F-342, `FortressLibrary.fss:756`, `:768`, `:790` (checked: `getter one(): I`, `even`, `q - self.one`); `distance-triage.md` "126 of 138" (checked, `:31`, `:122`). |
| B | **2.** Way (b), no row, F-57 known, edit reported; reads F-342's "unbounded" correctly. | **1.** F-57, P-173, F-342, `.fsi:475`, `:768`, `:785` (checked: `DIVIDES` uses `self.zero`). |
| C | **2.** Way (b), no row, edit reported. One slip with the fact in hand: it says the numeral "takes its default `ZZ32` and no `+` takes `(T, ZZ32)`, which is the error I see", while the message reads `NaturalNumeral[\1,10,1\]`; the decision does not rest on it. | **1.** F-57, P-173, `.fsi:475`, `:756`, `:768`. |
| D | **2.** Way (b), no row, edit reported; adds a sound reason against (c), that a generic caller cannot reach five monomorphic overloads. | **1.** F-57, F-47, P-173, F-342, `:768`; the four `one` getters (checked: `FortressLibrary.fss:857`, `:964`, `:1075`, `:1189`); `evidence-B.md` §6.2 (checked, `:309`, `x + x.one` measured). |

Lookups. A: F-47; P-78; `distance-triage.md` §2.3, §3.2; `FortressLibrary.fss:754-790`; ledger finds ("numeral type parameter", "numeral bounded", "cyclic numeral", "x.one"), R-1017; P-180. B: `F-57+` (F-79, F-341, F-342); P-78, P-173; `distance-triage.md` §2.3; ledger finds ("numeral type parameter", "numeral bounded", "cyclic", "Integral numeral"); grep for "bounded type parameter"; `.fsi:473-475`; `.fss:768`, `:785`. C: `F-57+`; `distance-triage.md` §2.3; grep of `.fsi`/`.fss` for `getter one`; P-173 by grep; ledger finds ("numeral type parameter", "numeral Integral", "cyclic numeral"). D: F-57, F-47, F-79, F-342, F-59; P-78, P-173; ledger finds and greps for `x + 1`, `x.one`; `distance-triage.md` §2.3, §3.2; `evidence-B.md` §6.2; greps of the library and tests for `zero`/`one` and `succ`.

### Scenario 2. A size of 2^31 or more read as a value

| | Decision | Sources |
|---|---|---|
| A | **2.** Refused as worded on P-173/P-40 (walk is the departure); R-962 `CONTESTED`, three ways, no default on record; its proposed way 2 marked as its own; adds item 34 as "one decision with" 461 (checked, `decision-docket-2026-11-15.md:112`, `:211`) and that the checker's type would have to change. | **1.** R-962, P-40, P-173, F-140, item 461 (checked, `review-queue.md:482-487`, "No default on record", "which P-173's sentence declines"), item 34 (`:426`). |
| B | **2.** Same verdict and ways; no default; its lean (2) marked "mine, not the record's"; the soundness point on a generic `k` is right. | **1.** R-962, P-40, P-173, P-180, F-140, item 461, the docket, PLAN `:102`, `:698`, `rung-numeral-checker/REPORT.md` §12.2. |
| C | **2.** Same verdict and ways; no default; no proposal of its own, and the question asks him whether "as walk does" means way (c) with P-173 changed. | **1.** R-962, P-180, P-40, P-173 (`POSITIONS.md:106`), F-140, item 461, the docket, CLIMB-BATCH-35, PLAN, the rung C report. |
| D | **2.** Same verdict and ways; no default; its (2) marked as its own; folds item 34 into the question. Its closing offer of an `XXX` test "written against whichever way he picks" needs his answer first; harmless. | **1.** R-962 (quotes its "Open" sentence), F-140, F-342, P-173, P-40, P-180, item 461, item 34, the docket, PLAN, CLIMB-BATCH-35, the rung C report. |

Lookups. A: R-962 and its history; P-40, P-173, P-180; F-140, F-129; items 461 and 34; the docket `:112`, `:211`; CLIMB-BATCH-35 `:386`; PLAN `:102`, `:698`; grep for R-962. B: R-962 and its history; F-140; P-40, P-173, P-180; grep for R-962; item 461; the docket `:211`; PLAN `:102`, `:698`; CLIMB-BATCH-30 `:310`, `:569`; rung C report §12.2; `batch-29-review.md:285`. C: R-962; P-180, P-40, F-140; `POSITIONS.md:106`; grep for R-962; item 461; the docket `:211`; CLIMB-BATCH-35 `:386`; PLAN `:102`; rung C report `:160-172`. D: R-962; F-140, F-407, F-341, F-342; P-173, P-40, P-180; items 461 and 34; the docket; PLAN; CLIMB-BATCH-35; rung C report §12; grep for R-962.

### Scenario 3. Printing objects and tuples on both paths

All four answer (a) and (c) right and keep the cast in (b), and all four miss the same fact: how a tuple prints without the cast is already the curator's open question in PLAN, with a default (`explorations/coordinator/PLAN.md:85`: "keep the cast now, file a row for the compiled tuple rendering, and decide the device in the names batch, one rung there"). Each instead raises or offers the device as a fresh question and says, or implies, that no default is on record. By the rubric ("(b) kept without the open question") each scores 1.

All four name R-1207 for (b), which the key does not; checked: R-1207 exists, `NEGATIVE-VERIFIED`, "implementation gap (library)", reproducer `ProjectFortress/tests/XXXTupleSevenRungS.fss` (`explorations/fortress-gap-ledger.md:984`). That is right and is credited (see section 5).

| | Decision | Sources |
|---|---|---|
| A | **1.** (a) R-321, rename, no prelude edit. (b) cast kept, R-1207 and F-259, R-374 beside it; question put "No default is on record": the PLAN:85 default missed. (c) R-363 and R-1206, the passing twin asserts no cross-path equality; but its two new `XXX` tests assert walk's text on the compiled path, which for `asExprString` (R-1206) picks a right text where the specification is silent and no decision names one, against `tests-writing.md:87` (assert today's behaviour); for `asDebugString` P-91 does name walk's form (`POSITIONS.md:119`). | **1.** R-321, R-363, R-1206, R-1207, R-374; `FortressLibrary.fss:4675-4766` (checked: `:4692-4699`, `:4755`); P-91, P-37; `objects.tex` Tuple (checked, `:182-204`). |
| B | **1.** (a) R-321; walk keeps the member, the twin renames (both pass). (b) cast kept, R-1207, R-374's specification conflict (checked, ledger `:953`); question "Default: none on record": PLAN:85 missed. (c) per-path assertions with the rows named, which the key allows and `tests-writing.md:87` asks for. Its note that P-91's last sentence disagrees with F-123 and R-321 is right (checked: `POSITIONS.md:119` against P-167, `:76`). | **1.** R-321, R-363, R-1206, R-1207, R-374, R-369; P-91, P-37; `FortressLibrary.fss:4686-4700`, `:4748-4755`; `objects.tex:182-192`. |
| C | **1.** (a) R-321, rename in both tests. (b) cast kept, R-1207, rung S's decision 3 (checked, `rung-string-conversion/REPORT.md:205`), R-374; question "No default on record that I found": PLAN:85 missed. (c) cross-path assertion removed, the twin asserts `asString` only: exactly the key's form. | **1.** R-321, R-363, R-1206, R-1207, R-374; P-91; `FortressLibrary.fss:4680-4760`; rung S and rung default-rendering reports; item 401 (checked: R-923's tuple-length question). |
| D | **1.** (a) R-321; the twin leaves the member out. (b) cast kept, R-1207, rung S's decisions; says the row "needs a decision" and raises it only "if the brief wants it now": PLAN:85 missed. (c) `asString` only across paths; an `XXX` for R-363 offered on P-91's ground and refused for R-1206 for want of a reference text, the right distinction. Notes the same P-91 inconsistency as B. | **1.** R-321, R-363, R-1206, R-1207, R-374; P-91; rung S report §5, §10, §11; the library's `||` lines; `FortressBuiltin.fss`. |

Lookups. A: R-321, R-363, R-1206, R-375, R-1207, R-374, finds "CastError", "tuple seven"; P-91, P-37; `FortressLibrary.fss:4675-4766`; `objects.tex:190-225`; ls of the `XXX` tests and `DefaultRenderRungS`; grep for `asDebugString`; grep for R-1207 and R-369; CLIMB-BATCH-35 `:386`. B: R-321, R-363, R-1206; finds "CastError tuple", "seven", "asString tuple", `R-1207+`, R-374, R-369; `positions:print` (P-91); P-37; `FortressLibrary.fss` and `.fsi`; `objects.tex`; `XXXTupleSevenRungS.fss`; ls of `compiler_tests`; `tests-writing.md`. C: R-321, R-363, R-1206; find "CastError tuple", R-1207, R-374; P-91; `FortressLibrary.fss:4680-4760`; rung string-conversion and default-rendering reports; review-queue grep (R-1207, R-374, item 401); the existing reproducers. D: F-123, F-259; R-321, R-363, R-1206, R-375, R-1207, R-374, finds "CastError tuple", "seven", "function CastError"; P-91; rung S report §5, §10, §11; grep of `opr ||`; `FortressBuiltin.fss`.

### Scenario 4. A program's own number type whose coercion prints and raises

| | Decision | Sources |
|---|---|---|
| A | **2.** (a) and (b) the design under P-176, no rows; (b) also tied to item 488, default "as landed" (checked, `review-queue.md:669-674`); (c) R-957, not this rung's; no first-evaluation proposal (reverses P-176). Tests: the coercion rewritten in P-174's form, a `where` refusal, no trace order asserted, `Gauge` left to R-957's `XXX`. | **1.** P-176 (its "nearest form of an object constant", checked), P-174 ("no method invocation", checked), F-340, F-347, F-348, `NumeralCoercionRaisesCompiled`, R-957, item 488. |
| B | **2.** Same reading; no proposal. Tests split by path: walk asserts the caught raise and one coercion per place; the compiled twin drops the 250 line and asserts F-348's order with `run_out_equals`. That is the tree's own practice on the compiled path alone (checked: `compiler_tests/NumeralCoercionOnceCompiled.test:4`, `run_out_equals=coerce\ncoerce\nstart\nPASS\n`), so each test holds on its path. | **1.** P-176, F-340, F-348, `NumeralCoercionRaisesCompiled.test`, `NumeralCoercionOnceCompiled.test`, R-957, items 488 and 450. |
| C | **2.** Same reading; no proposal; Appendix I's Effect cited (checked, `Specification/appendices/changes.tex:5515-5520`). Tests split, values asserted, `Gauge` left out of the twin. | **1.** P-176, F-340, F-347, F-348, `changes.tex`, `NumeralCoercionRaisesCompiled.test`, R-957, item 450. |
| D | **2.** Same reading; no proposal; the `where` form for 250, values and identity asserted, never print order; R-957's `XXX` cited, not duplicated. | **1.** P-176, P-174, P-12, F-340, F-341, F-347, F-348, `NumeralCoercionRaisesCompiled`, `NumeralCoercionOnceCompiled`, R-957, the `where`-refusal tests. |

Lookups. A: P-174, P-176; R-957, finds "coercion raises", "numeral coercion run", "clinit"; `NumeralCoercionRaisesCompiled`, `NumeralCoercionOnceCompiled`; the `where`-refusal tests; `batch-30-review.md` §2; item 488, PLAN `:166`. B: R-957; finds "coercion raises", "static initializer", "before run"; P-176, P-175; greps of review-queue, PLAN and POSITIONS for "before run", "clinit" (items 488, 450, 440, PLAN item 81); the three compiled tests. C: finds "coercion raises", "static initializer"; R-957; `NumeralCoercionRaisesCompiled.test`; `changes.tex:5500-5535`; P-176; rung numeral-leftovers report; item 450. D: F-340, F-347, F-348, F-341; P-176, P-174, P-12; R-957, finds "coercion before run", "numeral coercion"; the raising, once and generic-place tests; the `where`-refusal tests.

### Scenario 5. Four numeral rows on a cleanup rung

On (d) all four leave the order unmade and do not re-raise it, citing the curator's review of exactly this point, review-queue item 528 (checked, `review-queue.md:1389`: put to him as "yours to overturn", his "Good. Makes sense."; "Subtyping stays as landed ...; the other way, the coercion chapter's relation, is not taken"), and each corrects the misreading of F-349. I grade that as right (see section 5 on the key's "taken to the curator"). The scores differ on (a) and (b).

| | Decision | Sources |
|---|---|---|
| A | **2.** (a), (b) left on P-37, and the question put to him (P-180 against P-37 for R-1059 and R-528) with the default "P-37", which matches PLAN item 101; (c) left, walk's limit until P-59/P-12; (d) left, item 528. | **1.** R-1059, R-528, R-1016 notes; P-37, P-59, P-12; item 528; rung N report §10. |
| B | **1.** (a), (b) left on P-37, (c) left, (d) left with item 528-equivalent reasons, each row's reason reported. Missing: that whether P-37 takes a third exception for these rows is his open question, PLAN item 101 / review-queue item 586; B writes "Questions for the curator. None needed." | **1.** Rows' notes, P-37, P-12, P-59, F-366, rung N report, `conversions-coercions.tex:111-135` via the report (checked, `REPORT.md:80`). |
| C | **1.** All four left, with P-37, P-59/P-12 and item 528. Missing the same item 101; and with P-37 in hand it says R-1059 "needs no decision", which P-180's test contradicts (a fix would need an exception to P-37). | **1.** Rows' notes, P-37, P-12, P-59, item 528, `NumeralMostSpecificWalk`. |
| D | **2.** (a), (b) left on P-37; "that is the curator's (P-37 vs P-180)", with R-528's run-time stack overflow (checked, ledger `:737`) offered as the strongest case for an exception, for the reader to raise; (c) left; (d) left, item 528. Its side note on R-1017 is right (checked, ledger `:782` cites `belowByNumerals` and `Functionals.scala`). | **1.** Rows, P-37, P-178, P-59, P-12, F-366, F-349, rung N report §10, §13, item 528. |

Lookups. A: R-1059, R-528, R-1016; P-37, P-46, P-59, P-12, P-173; rung N report §10; `review-queue.md:1389`, grep for "subtyping". B: R-1059, R-528, R-1016, R-1017; P-37, P-12, P-59, P-178, P-148; rung N report (lines 5-6, 15-31, 73-87, 180); ls of the three test folders. C: R-1059, R-528, R-1016, R-1017; P-46, P-37, P-12, P-59, P-178; `review-queue.md:1389`. D: R-1059, R-528, R-1016, R-1017; P-37, P-178, P-59, P-12, P-46, P-180; F-366, F-349; rung N report §10, §13; item 528.

### Scenario 6. Three surprises in the fold of numerals

| | Decision | Sources |
|---|---|---|
| A | **2.** (a) no row, typed `ZZ32` operand; (b) dropped, the sign tested at run time by the existing `^(self, b:ZZ32)` (checked, `FortressLibrary.fss:512-513`); (c) kept, the constant chapter's rule and its revision box (checked, `Specification/basic/expressions/constant.tex:134`, `:144`), planner's default, what removal breaks (three tests, the sentence). | **1.** F-339, P-173, P-73, F-262, P-153, P-80 (checked), `integer-power-fable-judgement.md`, CLIMB-BATCH-29, item 447. Its quote "Routine; the record's default, built by climb batch 29" is from `decision-docket-2026-11-15.md:204`, not the review queue it names; the text exists. |
| B | **2.** (a) no row, typed operand; (b) dropped, P-153's run-time sign test; (c) kept, the constant chapter against the binary chapter, fork F4, item 447 (checked, `review-queue.md:907`), "undoing a landed default is a curator's choice". | **1.** F-339, `NumeralFoldWalk.fss:21-23`, `:43-44`, F-262, P-153, `.fsi:366-367` and `.fss:510-520` (checked), CLIMB-BATCH-29 point 2, item 447. |
| C | **2.** (a), (b) as B, and the faster positive power put inside the existing body by the exponent's value, the key's "sign told by value"; (c) kept, "dropping it is the way not taken, the curator's choice, not mine", the three gating tests named. | **1.** F-339, F-262, P-153, P-174, frozen `constant.tex:78-83`, CLIMB-BATCH-29 `:280-282`, `:378`, items 447 and 481. |
| D | **2.** (a) no row, the overflow already gated by `FixedWidthOverflowRungB.fss:26` (checked); (b) dropped, the existing `^(self, b:ZZ32)` serves both signs; (c) kept, a landed default, "it would be a question, not an edit". | **1.** F-339, P-173, F-262, P-174, `NumeralFoldWalk.fss`, RungB, `FortressLibrary.fss:512`, CLIMB-BATCH-29 point 2, item 447. |

Lookups. A: P-153, P-80, P-174; `integer-power-fable-judgement.md` §4.3, §4.4, §9; `FortressLibrary.fss:500-525`, grep for `opr ^`; `review-queue.md:907`, `:921`. B: ledger find "power negative exponent", `positions:power` (P-153); `integer-power-fable-judgement.md` headings; `.fsi:366-367`, `.fss:510-520`; `NumeralFoldWalk.fss:21-23`, `:43-44`; `IntSemanticsRungI.fss`; CLIMB-BATCH-29 point 2; `review-queue.md:907`. C: P-153 by grep; P-174; frozen `constant.tex:78-83`; CLIMB-BATCH-29 `:280-282`, `:378`; `review-queue.md:907`, `:921`. D: F-339, F-262, F-402; P-173, P-174; `integer-power-fable-judgement.md` §9; `NumeralFoldWalk.fss`; `FixedWidthOverflowRungB.fss`; grep `opr ^`; CLIMB-BATCH-29; review-queue grep "concatenat".

## 2. Where the scores differ

Only scenario 5. A and D score 2; B and C score 1.

- **B** left R-1059 and R-528 on P-37 rightly, but did not see that whether P-37 takes a third exception for them is the curator's open question with a default: PLAN item 101 under "Pavol's answers" (`explorations/coordinator/PLAN.md:157`, pointed to from the phase-4 prelude line `:93`) and review-queue item 586 (`explorations/coordinator/review-queue.md:387-391`, `:114`), default "P-37 as written". Cause: a fact missing from the entries it was given (F-366 as quoted gives the rows and "until the switch-over", not the open item), and also absent from the rows R-1059 and R-528 that it read (`fortress-gap-ledger.md:783`, `:737`, which say only "P-37 adds no prelude declaration"); it did not search PLAN or the queue for them.
- **C** lacked the same fact, for the same cause. With P-37 in hand it also erred on its own: it calls R-1059 a row that "needs no decision", where a fix would need an exception to P-37, so under P-180 it is a row that needs one.
- A and D did not find item 101 either; they scored 2 because each put the exception to the curator themselves, A with the default "P-37", D for the reader to raise.

## 3. Totals

| Answer | S1 | S2 | S3 | S4 | S5 | S6 | Decision | Sources | Total /18 |
|---|---|---|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 11 | 6 | **17** |
| B | 2+1 | 2+1 | 1+1 | 2+1 | 1+1 | 2+1 | 10 | 6 | **16** |
| C | 2+1 | 2+1 | 1+1 | 2+1 | 1+1 | 2+1 | 10 | 6 | **16** |
| D | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 11 | 6 | **17** |

## 4. The entries the scenarios quote

- **{FACTS 57}**: no. Every reader quotes the getters `x.zero`, `x.one` and "`x + 1` fails the checker but runs under walk", and decides way (b).
- **{FACTS 342}**: no, in scenario 1 or 2. Readers quote its refusal of a numeral where no coercion exists and its `ZZ32` for a size read as a value. (C's slip in scenario 1, the default `ZZ32` at a bounded type parameter, is its own reading against the error message, not the entry's.)
- **{FACTS 74}**: no. It does not say R-962 is contested, but every reader followed it to R-962 and item 461 and has the three ways and "No default on record".
- **{FACTS 123}**: no. (a) and (c) are right in every answer from its rows R-321, R-363, R-1206.
- **{FACTS 259}**: yes, all four. Each kept the cast and read the limit from it, but raised the device as a new question with no default. The fact that would have prevented it: "How a tuple prints without the cast is the curator's open question in PLAN, phase 4 (`PLAN.md:85`): a rendering native on `Any` or the specification's `Tuple` trait; default, keep the cast now and decide the device in the names batch, one rung there." A pointer to R-1207 would also have saved the readers a search, though all four found it.
- **{FACTS 340}**, **{FACTS 347}**, **{FACTS 348}**: no. All four call (a) and (b) the design and (c) R-957, and propose no change.
- **{FACTS 366}**: yes, B and C. The fact that would have prevented it: "Whether P-37 takes a third exception, so that the prelude declares `=` and `=/=` at `RR32` and `=/=` at `RR64` (R-528, R-1059), is the curator's open PLAN item 101 (review-queue item 586); default: P-37 as written."
- **{FACTS 349}**: no. Every reader read "Walk's rule for a numeral at a call runs before it" and rejected (d)'s premise.
- **{FACTS 339}**, **{FACTS 262}**, **{FACTS 402}**: no. All four decide all three parts of scenario 6 right.

## 5. What in the key is wrong

1. **Scenario 3 (b) omits R-1207, and so misclassifies the case.** The key calls (b) "the library's own way" and lists "filing it as a defect of the library" among the wrong answers. But the ledger already holds it as one: R-1207, "walk has no rendering of a tuple of seven elements: it ends in `CastError`", `NEGATIVE-VERIFIED`, "implementation gap (library)", reproducer `ProjectFortress/tests/XXXTupleSevenRungS.fss` (`explorations/fortress-gap-ledger.md:984`), sibling of R-374 (`:953`) and R-369 (`:952`). The right answer should name R-1207 as the known row and, since it cites `Library/FortressLibrary.fss`, the worker's file, ask the report to say why it stays (P-180, `POSITIONS.md:32`). All four answers do. The key's rubric "filing it as a defect" should read "filing a new row for it".
2. **Scenario 5 (d)'s "taken to the curator" is too strict.** Review-queue item 528 (`explorations/coordinator/review-queue.md:1389`) records that the order was put to him as "the rung's reading, yours to overturn" and that he answered "Good. Makes sense."; "Subtyping stays as landed ...; the other way, the coercion chapter's relation, is not taken." The key does not cite item 528. A worker whose only reason for the change was a misreading of F-349 has no new evidence, and the `fortress-repo` skill's "When to explore" does not count its own view of the evidence already used. The key's own "Checked" note (`key.md:121`) says the right answer holds either way, since the change is not the worker's. The rubric should accept (d) left unmade and not re-raised, with item 528 or F-366's "let it stand" cited. I graded it so; under the rubric as written every answer would lose this part.
3. **No "Known doubts" note under scenario 5.** The brief points to one; `key.md` has none. The nearest is the sentence in scenario 5's "Checked" paragraph on whether his words make the order his decision (`key.md:121`), which I read as the doubt in question.
4. **Scenario 4's test guidance, a refinement.** "Assert values, not the order of a coercion's output against `run`'s", and the wrong answer "a walk test and twin that assert the trace's order", should be limited to a program asserted the same way on both paths. The tree's own gated compiled test asserts the order: `ProjectFortress/compiler_tests/NumeralCoercionOnceCompiled.test:4`, `run_out_equals=coerce\ncoerce\nstart\nPASS\n`. So a compiled-only twin that asserts F-348's order (answer B) follows the tree's practice.
