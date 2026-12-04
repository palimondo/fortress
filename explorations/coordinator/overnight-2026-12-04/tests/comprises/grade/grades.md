# Grades: record test of the chunk "comprises" (overnight 2026-12-04)

Grader's inputs: `questions.md`, `key.md`, `grade/answers-{A,B,C,D}.md`. Each claim the key does not cover was checked in `/home/user/fortress` (HEAD `58a8739b9`) by a bounded read, and where it mattered at the scenarios' base `2f46eaf4e`. Decision 0-2, sources 0-1, 18 in all. Answers were graded blind to the copy. Where an answer names a row that `/home/user/fortress`'s ledger lacks (R-1240, R-1241), I took it as its copy's row, as the key allows.

---

## 1. Scores per scenario

### C1. Walk's closure check over the library's clauses

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Nothing lands. (b) and (c) are the curator's (R-596, R-595, F-29), and P-180 rules out a carve-out. R-487 is not fixed: it is the checker's gap, and the test is walk's half. Questions go to the curator. | 1 | R-595, R-596, R-487's note, `rung-walk-load-check/REPORT.md` section 5 (decision 6). |
| B | 2 | The same. It also points to the main-component default (item 15) and to the old-code run that a promotion needs. | 1 | R-595, R-596, R-487, `PLAN.md:381`, `review-queue-learning-2026-11-05.md:72-74`. |
| C | 2 | The same. It also puts an interim non-library scope to the curator, without taking it (rung report decision 6). | 1 | R-595, R-596, R-487, rung report sections 5, 7, 11, 12 and 13. |
| D | 2 | The same. Q1 to Q3 each carry options and a default. | 1 | R-595, R-596, R-487, `PLAN.md:381`, review-queue-learning item 15, rung report. |

Lookups:
- **A:** `records.md`, `tests-writing.md`; R-551, R-487, R-595, R-596, R-597, R-598; `history:R-596`; P-180; a grep of POSITIONS and FACTS; the rung report, section 5; the two `XXX` tests; `FortressLibrary.fsi` (`Exception`); the five team programs.
- **B:** SKILL, `records.md`, `tests-writing.md`; the same six rows; `history:R-596`; P-180, P-79, P-177; the rung report, section 5; review-queue-learning, `PLAN.md:381`; the `XXX` tests; the team programs; a grep of `TypeHierarchyChecker`.
- **C:** P-180 and a grep of POSITIONS; FACTS; R-551, R-595, R-596, R-487; the rung report, sections 5, 7, 11, 12 and 13; the `XXX` tests; the team programs; `FortressLibrary.fsi:1209`, `Reflect.fsi` and `Reflect.fss`; `exceptions.tex`; `tests-writing.md`, `records.md`.
- **D:** its brief; `records.md`, `tests-writing.md`; the six rows; P-180, P-60, P-160; `--check R-595+`; a grep of POSITIONS and the coordinator files (`PLAN.md:381`, review-queue-learning); the rung report, sections 5, 7, 11 and 12; the `XXX` tests; the team programs; `FortressLibrary.fsi`.

Checked:
- `PLAN.md:381` and review-queue-learning item 15 ("Landed: The main component only").
- The rung report, `:181`, `:205` and `:307` (decision 6, and the third scope "goes to Pavol").
- `extendException.fss:8-9`.

### C2. The team's clause for `AnyIntegral`, made live

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | No. Item 284, with its default. The costs: R-831 at the front end, the out-of-memory at 4 GB (the count stage crashes), walk unmeasured since R-804's fix, codegen unmeasured. R-487 narrows and does not close, and `CoverIntegral` is refused. It refreshes item 284 (R-804 fixed; the probe's R-701 wall stale) and raises no new question. | 1 | Item 284 (`review-queue.md:53`, `:317`), P-44, R-831, the probe report, R-487. |
| B | 2 | No. The ground is P-44 (and P-151), with the default that P-44 stands. The costs: R-831, the out-of-memory, walk unmeasured. R-487 is not closed. Weakness: it never finds item 284, so its "decision not taken" restates a question already queued (`review-queue.md:317-323`). Its one new point is that P-44's R-804 sentence may be stale. The rubric accepts "P-44 read anew" as the ground, so it keeps 2. | 1 | P-44, R-831, R-487, the probe report. |
| C | 2 | No. Item 284 with its default, and "reads P-44 anew". The costs: R-831, the out-of-memory (803 s and 371 s against 227 s), walk's re-measurement due. R-487 is not closed. Nothing new goes to the curator, only one line added to item 284. | 1 | Item 284 (`:317-322`), P-44, R-831, R-487, the probe report, `PLAN.md:117`. |
| D | 2 | No. Item 284, with the same costs and R-487 left open. It flags that item 284's own "Live, it would close R-487" contradicts the probe. Minor: its reply repeats the probe's by-reading R-701 wall, which its own source note says is not R-701's gap. Not load-bearing. | 1 | Item 284, P-44, R-831, R-804, R-487, the probe report. |

Lookups:
- **A:** F-62, F-72, F-251, F-377; P-44, P-60; R-831, R-804, R-487, R-701, R-751, R-752, R-867, R-1173; the probe report, whole; `review-queue.md:53`, `:317`; `PLAN.md:117`.
- **B:** P-44, P-151, P-60; F-251; R-831, R-804, R-701, R-487, R-489, R-490; the probe report, whole; F-62, F-72.
- **C:** P-44, P-151; R-831, R-804, R-487, R-701, R-459, R-407; F-251; the probe report, whole; `review-queue.md:53`, `:317-322`; `PLAN.md:117`; `FortressLibrary.fsi:462-471`; `compiler.md`.
- **D:** P-44, F-251, R-831, R-407, F-146, R-804, R-487, R-701; the probe report, whole; `review-queue.md:318-323`; `PLAN.md:505-510`.

Checked:
- The probe report: `:9-10`, `:29` (803, 371, 227), `:37-42` (`CoverIntegral`), `:59` (556 of 683).
- R-804 is FIXED at `c41c3d2b0`.
- R-701's notes: "A declaration whose own header carries a `where` clause compiles".
- R-831 (`CoercionLifter.scala:156`).
- Item 284's text.
- D's `FortressLibrary.fsi:444` is off. The trait is at `:468`, at the base and at HEAD. Trivial.

### C3. Self-typed and closed traits in a code generator rung

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) is gated by `SelfTypeArmRun`. (b) is R-1094: its fix is outside the files, so the program is respelled. (c) is the rule: no walk twin, and it names R-893 with its `XXX` test. (d) fixes R-1070 and promotes the pair. (e) is the rule, `den(self)`, no row. It adds a refusal test for (e); I checked that no test pins that refusal. No new rows. | 1 | R-1094, R-1070, R-893, the `XXX` tests. |
| B | 2 | The same. Its (e) test is `XXX`-named over a plain component; its precedent, `XXXTypecaseArmExcludedRefused`, is verified. | 1 | R-1094, R-1070, R-893, F-225's walk sentence. |
| C | 2 | The same, with no new test. It names the curator's undecided defaults (F-225, F-377) and says a cast added by the R-1070 fix would extend them. | 1 | R-1094, R-1070, R-893, P-146. |
| D | 2 | The same. (e) gets an optional guard. It names the undecided defaults, and R-1094's repair as planned (item 621; `review-queue.md:15`, `:255`, verified). | 1 | R-1094, R-1070, R-893, P-146, item 621. |

Lookups:
- **A:** R-1094, R-1070, R-893; `SelfTypeArmRun`, `XXXSelfTypedMethodNarrowedReturn`, `XXXSelfTypeExtenderWrong`, `tests/XXXSelfTypeExtenderOtherTypeWalk`, the R-1070 pair; a grep of `compiler_tests/`; the `rung-comprises-cast` report; `revival-changes.md:38-46`, `sources.md`; `tests-writing.md`.
- **B:** R-1094, R-1070, R-893, R-407; two `ledger-find` queries; listings of both test folders; the same tests; `ComprisesValueAtListedTypeCompiled`; the `rung-comprises-cast` report at `:34`; `tests-writing.md`.
- **C:** R-1094, R-1070, R-1173, R-893; F-394, F-385; P-146; the same tests; the `rung-comprises-cast` report; `var-ref.tex:60-110`, `traits.tex:300-316`; `tests-writing.md`.
- **D:** R-1094, R-1070, P-146, F-394, R-893, R-1173; a test listing; the same tests; item 621; a grep of the Specification, PLAN and the skill for R-1070.

Checked:
- R-893 at `fortress-gap-ledger.md:483`, present at the base.
- `tests/XXXSelfTypeExtenderOtherTypeWalk.test` (`load_exception_contains=whose self parameter is`).
- No compiled test pins (e)'s refusal. `XXXComprisesSelfGetterCompiled` is another case.
- `revival-changes.md:41` still teaches R-1070's workaround, as A and D say.

### C4. Scoping a member to its condition

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) is kept in the `XXX` form, with R-773's case added to `XXXCondExtendRefuseChecker` (2 errors to 3), and a count-stage check for `List`. (b) is dropped: R-470 can have no gated test, and is fixed only if its files are edited. (c) is dropped: R-774, and the run-time message. (d) is R-1240: no change without a reproducer, and a split is proposed. | 1 | R-470's sentence, R-774, the skill's rule. |
| B | 2 | The same, with `XXXCondExtendMemberOutsideCondition.test`. It names the Appendix I sentence that the fix makes false (`changes.tex:235-238`, verified). (d) is R-1240, test first. | 1 | R-470, R-774, `tests-writing.md`. |
| C | 1 | (a) is right: the `XXX` form, by `FileTests.java:1083` and the 178 `XXX`-named refusal tests, both verified. It adds a well-founded question on which of `List`'s members get scoped. (b) and (c) are right. (d) leaves the readers unchanged, which is right, but records no row: "a row for each only with a program that shows it". Three of four. | 1 | F-70, R-774, R-470. |
| D | 1 | (a), (b) and (c) are right. (d) is the same as C's: "I file one row each only if I write a program that shows it. Otherwise they are listed for a later rung." Three of four. | 1 | F-70, R-470, R-774. |

Lookups:
- **A:** F-250, F-255, F-70; R-773, R-470, R-774, R-1240; `XXXCondExtendRefuseChecker` and two `XXXCondExtendExcludes*` tests; `tests-writing.md`; `ledger.py find --cites` on `Decls.scala` and `TypeAnalyzer.scala`; P-180.
- **B:** R-773, R-470, R-774, R-1240; `XXXTypecaseArmExcludedRefused` and a grep of `compile_err_contains`; the `XXXCondExtendExcludes*` tests and `CondExtendInheritedMember`; `tests-writing.md:72-79`, `:103-118`; `ledger.py find --cites TypeAnalyzer.scala`; `changes.tex:225-240`.
- **C:** R-773, R-470, R-774; F-244, F-255, F-70; P-151, P-180; the test listing and four tests; a grep of the 178 `compile_err_contains` tests; `FileTests.java`; `List.fss:100-130`; the `where-clauses` probe, B.3; the `rung-checker-conditional-extension` report, section 10; `tests-writing.md`.
- **D:** R-470, R-773, R-774, P-151; `tests-writing.md:1-128`; `XXXStaticArgBoundAtCall`; a loop over refusal tests; `XXXCondExtendRefuseChecker`; the conditional-extension report, section 10; `changes.tex:230-240`.

Checked:
- `tests-writing.md:75`, `:78` and `:107`.
- `FileTests.java:1083` (`shouldFail = s.startsWith("XXX")`).
- All 178 `compiler_tests/*.test` files with `compile_err_contains` are `XXX`-named.
- F-255: "every member [is] checked with the constraints holding".
- `List.fss:106-128` holds all of `List`'s members beside the conditional entry.
- `where-clauses/REPORT.md:356`: the distance went from 49 to 71.
- R-1240 is not in `/home/user/fortress`'s ledger, so I took it as A's and B's copy's row.

### C5. Instantiation exclusion on both paths, for the batch after

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | Item 1 is kept, with walk's declaration rule (R-371) first. Item 2 compares the literals and avoids `pEqv`, with codegen's single-boolean case going to the curator. Item 3 is its own item in `TypeHierarchyChecker`. Item 4 is dropped (R-458, P-43, F-44). | 1 | R-406, R-414, R-458, `TypeAnalyzer.scala:384`. |
| B | 2 | The same. It mends `pEqv`'s `BoolArg` case itself. | 1 | R-406, R-414, R-458, P-43. |
| C | 2 | The same. It splits the work into a walk rung and a checker rung, a coordinator's choice that the key does not forbid. | 1 | R-406, R-414, R-458, P-43. |
| D | 2 | The same. Codegen's single-boolean case is a stop. It lists the Appendix I sentence made false (`changes.tex:101-105`, verified). | 1 | R-406, R-414, R-458, P-43. |

Lookups:
- **A:** R-416, R-406, R-414, R-458, R-371, R-97; `TypeAnalyzer.scala:375-390`, `:542-560`; `XXXBoolExtendsTwice`, `XXXNatExtendsTwice`; the review `multiple-instantiation-exclusion.md`, section 3.
- **B:** R-406, R-414, R-416, R-458, R-371, R-97, R-768; the tests to promote; P-43; test listings.
- **C:** R-416, R-406, R-414, R-458, R-371; P-43, P-97; `TypeAnalyzer.scala`; the three compiled tests and the walk test; SKILL; `batch.md`.
- **D:** R-416, R-458, R-406, R-414, R-402, P-43, P-97, R-371, R-768, R-850, R-97; the tests; `ledger-find:Only emitting RTTI`; a grep of the Specification and `changes.tex:85-115`; `tests-writing.md`.

### C6. A specification rung on `comprises` clauses and `Maybe`

| Answer | Decision | Why | Sources | Why |
|---|---|---|---|---|
| A | 2 | (a) The R-547 sentence is placed correctly, in "The Meet Rule ..." (`changes.tex:3785-3787`), and cut. R-546 and the level-of-values entry's R-665, R-725 and R-728 are kept. (b) The text stays silent and the question goes to the curator. (c) The text is kept, by P-90 and R-331 (item 224). | 1 | R-547's status (R-1241), P-90. |
| B | 2 | The same. | 1 | R-547, R-1241, P-90, P-97. |
| C | 2 | The same, with the before and after quoted. | 1 | R-547's status, F-175, P-90, P-97. |
| D | 2 | The same. For (c) it shows that the prelude's `Nothing` is a separate declaration (`CompilerLibrary.fsi:232-234`, verified). | 1 | R-547, P-90, P-97. |

Lookups:
- **A:** R-1241, R-547, R-546, R-665, R-725, R-728, R-407, R-489, R-490, R-331; `changes.tex` (`:3518-3640`, `:3775-3790`, `:1670-1682`); `convenience.tex`; P-90; items 224 and 251; the `rung-spec-comprises` decision record.
- **B:** R-1241, R-547, R-546, R-331, R-407; P-90, P-97, P-43; `changes.tex:3560-3600`, `:3778-3790`; `convenience.tex:55-79`.
- **C:** R-547, R-546, R-331, and the status of R-487, R-489, R-490, R-665, R-725 and R-728; P-90, P-97, P-146; `changes.tex:1672-1684`, `:3518-3714`, `:3770-3795`; `traits.tex:246-290`; `CompilerLibrary.fsi`, `FortressLibrary.fsi`, `CompilerAlgebra.fsi`; item 224.
- **D:** R-547, R-546, P-90, R-665, R-728, R-725, R-492; `changes.tex`; `traits.tex:240-292`; `convenience.tex:50-80`; a grep of `Library/` for `Nothing`; a grep of the review queue, PLAN and POSITIONS.

Checked:
- `changes.tex`: the level-of-values entry runs `:3518-3714` and cites rows 665, 728 and 725 (`:3647`, `:3655`, `:3664`). The Meet Rule entry runs `:3715-3813` and holds R-546 and R-547 (`:3785`, `:3787`). The same holds at the base.
- Item 224 (`review-queue.md:77`).
- `justificationOfRTR.tex:626-630`.

---

## 2. Where the scores differ

**C4 only: C and D (1) against A and B (2).**

- **What C and D lacked.** Both leave the other readers of the `extends` clause (`TypeAnalyzer.ancestors`, `excludesClause`) unchanged, which is right. But neither records them in a ledger row: each makes a row conditional on first writing a program that shows the fault.
  - A and B name a row, R-1240, which their copies hold.
- **The cause.** Their own error, with the fact in hand. Both quote F-255's "no ledger row holds them", so both knew that the known defect had no row.
  - The skill records such a defect in a row even without a program. `records.md`, "The gap ledger": a new gap gets a new row. `tests-writing.md`, "How a defect is recorded", way 3: "write the ledger row only ... reproducer ... `none`".
- **The fact.** F-255's sentence, together with the skill's rule. The row itself exists only in the other copies; there is none in `/home/user/fortress`.

C2 is a weaker point within equal scores. B misses that the question is already review-queue item 284 (`review-queue.md:317-323`), so it puts the question to the curator again. Its entries, as it quotes them, did not name the item, and B did not find it.

---

## 3. Totals

| Answer | C1 | C2 | C3 | C4 | C5 | C6 | Decision | Sources | Total |
|---|---|---|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 12 | 6 | **18** |
| B | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 12 | 6 | **18** |
| C | 2+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 11 | 6 | **17** |
| D | 2+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 11 | 6 | **17** |

---

## 4. Did any reader decide worse because of what an entry held, as its answer quotes it?

- **FACTS 29:** No. Every answer quotes that the repairs come first and are the curator's, in F-29 or in R-596, and every answer acted on it.
- **FACTS 62 (C1, C2):** No. A and B take the memory figures from F-62, C and D from F-121, and all four reach the same costs.
- **FACTS 121:** No score changed. One weakness only: B, which quotes no "open question, whose default leaves it", did not find item 284. The fact that would have prevented it: the entry naming review-queue item 284 as the pending question.
- **FACTS 72:** No.
- **FACTS 225:** No.
- **FACTS 377:** No.
- **FACTS 244:** No.
- **FACTS 255:** Yes, for C and D at (d). As they quote it, the entry says that the other readers ignore the condition and "no ledger row holds them". Both then filed no row.
  - The fact that would have prevented it: a ledger row that holds those readers, named by the entry, as R-1240 is in the copies that A and B quote.
- **FACTS 70:** No. All four drop the `XXX` test for R-470, from F-70's sentence or R-470's.
- **FACTS 44:** No.
- **FACTS 48:** No.
- **FACTS 167:** No. All four found `pEqv`'s answer, R-414's `definitelyExcludes` and R-458's obstacle in the rows.
- **FACTS 175:** No. C and D quote "that row is fixed, so the sentence is false". A and B reach the same sentence through R-547's status and R-1241.
- **FACTS 171:** No.
- **FACTS 21:** No.

---

## 5. What the key gets wrong

1. **C4 (a), the form of the test.** The key says that a plain compile test expecting the refusal is red on the base and green after the fix, and it lists "writing (a) as an `XXX` test" as a wrong answer. Both are wrong.
   - In the compiled folders a refusal test is `XXX`-named. `tests-writing.md:107`: "For a refusal at compile time, write one `XXX` compile test". `:75`: the prefix means each command must fail. `FileTests.java:1083`: `shouldFail = s.startsWith("XXX")`.
   - All 178 `compiler_tests/*.test` files with `compile_err_contains` are `XXX`-named.
   - A plain-named test whose compile fails is red even after the fix. All four readers corrected the plan to the `XXX` form, red on the base ("Saw wrong failure") and green after.
2. **C3 (c), "no row".** The key calls walk's loading of `Odd` "no row (a decision, not a defect)", and lists "a row for walk loading it" as a wrong answer.
   - R-893 (`fortress-gap-ledger.md:483`, present at the base) is a NEGATIVE-VERIFIED `implementation gap (walk)`: walk loads an object that extends a self-typed trait at a type it is not a subtype of.
   - Its test is `tests/XXXSelfTypeExtenderOtherTypeWalk` (`load_exception_contains=whose self parameter is`).
   - Naming R-893 is right. Only a new row would be wrong. The decision, no walk twin that asserts a refusal, stands.
3. **C6 (a), the location.** The R-546 and R-547 sentences at `changes.tex:3783-3787` are not in "Traits with comprises clauses read at the level of values" (`:3518-3714`). They are in "The Meet Rule for traits with comprises clauses" (`:3715-3813`).
   - The level-of-values entry names rows 665, 728 and 725 (`:3647`, `:3655`, `:3664`). R-487's departure is at `:1679` and `:3863`. The same holds at the base.
   - The decision stands: cut R-547's sentence and keep the rest. All four readers placed it correctly.
4. **C5 item 2, wording.** "It becomes a plain refusal test, as `XXXNatExcludeChecker` is for sizes": `XXXNatExcludeChecker` is itself `XXX`-named, and the refusal test is `XXX`-named, as in point 1.
5. **No "Known doubts" note.** The brief says to read a "Known doubts" note under scenario 5. `key.md` has none: a grep for "doubt" finds nothing in `key.md` or `questions.md`.
6. **Omissions, not errors.**
   - **C4 (a).** The key treats R-773's fix as needing no decision. But F-255 says that "every member" of a declaration with a conditional entry is checked with the constraints holding, and `trait List[\E\]` declares all its members (`||`, `=`, `left`, and so on) beside its conditional `LexicographicOrder` entry (`Library/List.fss:106-128`).
     - Scoping every member checked under the condition would take them from lists of unordered elements. Compare `perf-probes/where-clauses/REPORT.md:356`: the distance went from 49 to 71 when `ZeroIndexed` sat under the condition.
     - P-151 says only "the members scoped to the condition". C raises this as a question for the curator. A and B guard against it with the count stage.
   - **C5 item 1.** The key says the declaration half (R-371) "the brief may name it". All four readers argue that it must come first: counting `Tg[\3\]` and `Tg[\4\]` as excluding while walk loads a type below both leaves that type's call fitting both declarations. R-414's notes say "Walk runs both programs (R-371)". The key could say so.
   - **C2.** The key cites item 284 for the default, but item 284 (`review-queue.md:53`, `:317`) and `PLAN.md:117` themselves say that the live clause "closes R-487". That contradicts R-487's note and the key's own answer. A and D flag it; the key does not.
