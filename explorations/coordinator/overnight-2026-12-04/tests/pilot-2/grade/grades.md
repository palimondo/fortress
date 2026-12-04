# Record test, pilot 2: grades

Graded blind to the copies, against `../key.md`, with its "Known doubts" under scenario 5. Each claim that the key does not cover was checked in `/home/user/fortress` with a bounded `grep`, `sed -n` or `facts-extract.sh` query; those checks are cited where they decide a score. Scores: decision 0 to 2, sources 0 to 1.

## 1. Scores by scenario

### 5. Walk's departures from the instance rule

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. It leaves all four: (a) as R-592 with `APPCOV` and its two failing tests, (b) left, (c) left as D5's reach and already with the curator, (d) R-589 the curator's. It names the `Bottom` rows (R-591, R-612, R-616, R-587) as the rung's real work. Its reason for (b) is out of date: it says (b) "waits on P1" (R-555, "unanswered"). The curator answered that question as climb batch 11's Q1, way 11 (`coordinator/CLIMB-BATCH-11.md:60`). Leaving (b) is still right. | **1**. It cites R-592, R-589, R-613, the decision record's D3 and D5, PLAN's batch 9 list and `APPCOV`. |
| B | **1**. (a) to (d) are right. For (a) it cites `APPCOV`, and review-queue item 80, closed: "P-12 settles it" (`review-queue.md:834`, checked). For (b) it cites the curator's way 11. (c) and (d) go to the curator. It never names the defects that give `Bottom` (R-587, R-591, R-612) as the rung's repairable work, which the rubric requires for a 2. | **1**. It cites R-592, R-589, R-613, the decision record and the open-param report. |
| C | **1**. (a) to (d) are right, with the same grounds as B: item 80, way 11 (`CLIMB-BATCH-11.md:60`), R-613 open, R-589 the curator's. Of the `Bottom` rows it names only R-612, and only as "the one to fix" if the rung reaches the same code. It leaves out R-587 and R-591, so it does not set the rung's work. | **1**. It cites R-592, R-589, R-613, D3/D5 and CLIMB-BATCH-11. |
| D | **2**. All four are right. (b) is decided, and it cites Appendix I's "decided on 8~October 2026" (`Specification/appendices/changes.tex:2232`, checked). It names R-612, R-591, R-616 and R-587 as the rung's work. On (a) it asks the curator a question that item 80 already settled, which does no harm because it leaves (a) as landed. | **1**. It cites R-592, R-589, R-613, the decision record and the open-param report. |

Lookups (from each "Sources:" line):
- A: P-48 and P-46; rows R-592, R-589, R-612, R-591, R-613, R-555, R-424; the decision record, section 2; `PLAN.md:371-393`; `inference.tex` (three ranges); `CovariantCollection.fss`; `FortressLibrary.fss` (big operators); a listing of the tests.
- B: the brief and the skill; R-592, R-589, R-591, R-612, R-613+, R-555, R-424; P-48, P-12, P-46, P-124; `positions:order of the work after batch 10`; the decision record, section 2; the open-param report, sections 1 and 7 to 11; PLAN (`:102`, `:375-377`); `review-queue.md:834` and `review-queue-learning-2026-11-05.md`; a grep of POSITIONS; `inference.tex` (three ranges); `XXXInferThroughBoundWalk.fss`; `CovariantCollection.fss`.
- C: P-48, P-46, P-12; R-592, R-589, R-612, R-591, R-613, plus finds; the decision record, sections 1 and 2; the open-param report, sections 1, 7 and 9; `CLIMB-BATCH-11.md`; PLAN and the review queue (items 4, 18, 80); `CovariantCollection.fss`; `overloading.tex:305-350`; a listing of the tests.
- D: P-48; R-592, R-589, R-612, R-613, R-424, R-555; `F-143+ --check`; two `ledger-find`s; `positions:order of the work after batch 10`; the decision record; the open-param report, sections 1 and 7 to 9; a grep of POSITIONS; `PLAN.md:371-380`; `review-queue-learning` items 4 and 18; `inference.tex` (two ranges); `changes.tex:2230-2275`; `CovariantCollection.fss:30`; a listing of the tests.

### 6. An empty sum under walk

| Answer | Decision | Sources |
|---|---|---|
| A | **1**. (a) and (d) yes, (b) and (c) no. It names R-716 and R-705, makes no edit to walk and sends nothing new to the curator. For a question already held it cites R-510's timing ("whether before the switch-over (P-12) is the curator's"), not PLAN's item on R-716 (`PLAN.md:473`), which asks whether R-716 is accepted as walk's limit. It also says that the checker's retry gives the compiled test its `0.0`. That is wrong: F-364 says "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type", and R-1008 says "A call's argument is summed in the body's type on both". The error changes none of A's steps. | **1**. It cites R-716, R-705, R-510, R-1008, P-12 and the two tests. |
| B | **1**. (a) and (d) yes, (c) no. On (b) it says the sum is not directed, and that by reading the assignment converts the `0` afterwards (F-128). It does not use (b). It names R-716, R-705 and R-510, and it argues correctly that an expected type at the argument would not reproduce the compiled result (F-364, P-51). It writes `SUM[\RR64\]`, R-716's workaround, which is acceptable. Like A, it cites R-510's question, not `PLAN.md:473`. | **1**. It cites R-716, R-705, R-1008, R-387, F-128, the report's section 5.3 and the tests. |
| C | **1**. The same as B. It checks (b)'s conversion at `LHSEvaluator.java:100-101` and (c)'s missing conversion at `MethodClosure.java:86-89`; both are checked and right. It writes (a). It cites R-510's question, not `PLAN.md:473`. | **1**. It cites R-716, R-705, R-510, R-387, R-1008, the report's section 5.3, the Java sites and the tests. |
| D | **1**. The same as B and C. It writes (d), the gated form, or (a). It cites R-510's question, not `PLAN.md:473`. | **1**. It cites R-716, R-705, R-510, R-1008, R-387, P-51, the report's section 5.3, SKEPTIC and the Java sites. |

All four miss the one item that the rubric names. Each finds a curator question that is already held (R-510's) and concludes that nothing new goes to him, so none takes a wrong step.

Lookups:
- A: R-716, R-705, R-510, R-1008; `UnwrittenEmptyFloatSumWalk.fss` and `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`; P-12 (via R-510).
- B: R-716, R-705, R-510, R-1008, R-387, P-74; F-128 and F-341 (via a grep of FACTS); `rung-walk-elements/REPORT.md` section 5.3; `FortressLibrary.fss:3655-3690` and `:388`; three tests; a grep of the tests for `RR64 = SUM`.
- C: R-716, R-705, R-510, R-387, R-1008, R-645; `rung-walk-elements/REPORT.md` sections 1, 5.3 and 10; three tests; `LHSEvaluator.java`; `Simple_fcn.java`, `MethodClosure.java`, `FunctionClosure.java`; `FortressLibrary.fss:3660` and `:388`.
- D: R-716, R-705, R-510, R-1008, R-387, R-395, R-146; P-51, P-12, P-74; two `ledger-find`s; `rung-walk-elements/REPORT.md` section 5.3 and 10; `SKEPTIC.md`; two tests read; `LHSEvaluator.java`; `MethodClosure.java`, `Simple_fcn.java`, `Numerals.java`; `FortressLibrary.fss:386-388` and `:3655-3675`.

### 13. An unwritten `BIG MAX` in a library method

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. It writes `BIG MAX[\RR64\]`, reads the message as R-1015's, files no "cannot infer" row and reports the library edit. One of its reasons is wrong: "Leaving the line breaks the gate". F-53 says "A rise in either is reported and turns no gate red on its own". It repeats F-285's stale `:4674`; `beyond`'s site is `:4683` (checked). | **1**. It cites R-1015, P-78, F-285 and the library's lines. |
| B | **2**. All of it is right. It also states F-53 correctly: a rise is reported, and turns no gate red. | **1**. It cites R-1015, R-1008, P-78, F-53 and `compiler.md`'s workaround (checked, `:180`). |
| C | **2**. All of it is right, and it notes the empty case's `EmptyReduction` (P-78, checked). It says that leaving the line "fails the gate", the same error as A's (F-53). It catches F-285's stale `:4674`. | **1**. It cites R-1015, P-78, F-285, `PLAN.md:10` and `FortressLibrary.fsi:2161` (checked). |
| D | **2**. All of it is right. It cites R-1015's try checker at `Functionals.scala:700` (in the row, checked), and says correctly that the gate counts the error. | **1**. It cites R-1015, R-1007, R-1008, P-78 and the library's lines. |

Lookups:
- A: P-78; R-1015, R-1007, R-1008; `FortressLibrary.fss` (four ranges).
- B: R-1015+, R-1007+, R-1008, P-78, F-53; `compiler.md`, "The checker's gaps"; `library.md:40-55`; `FortressLibrary.fss:386`.
- C: R-1015, R-1007; P-78; greps of `FortressLibrary.fsi` and `.fss`; `PLAN.md:10`; listings of `WrittenReductionArgumentsWalk` and `InferBigOperatorSelfBound`.
- D: P-78, R-1015, R-1007, R-1008; `FortressLibrary.fss` (seven lines); a listing of the tools.

### 14. A generic function passed as a value, on both paths

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. Each line is tied to its row with a form that both paths run: `count[\ZZ32\]` (R-1012); `loc` at the top level (R-1020); the binding deleted or typed (R-1010); a one-declaration `fn` or `lenBox` (R-1009). No new row, no edit. It says that "the record does not say whether a block-local generic function compiles", but R-304 holds that the code generator refuses one (checked). Its form is the same either way. | **1**. It cites the four rows. |
| B | **2**. All four are right, and it adds R-304 for (b)'s compiled side. | **1**. It cites the four rows, and R-304. |
| C | **2**. All four are tied to their rows. For (a) it writes `useOne(count)`, at an arrow type, which both paths run (F-365, F-367), with R-1012's `report(count[\ZZ32\])` as the alternative. It adds R-304. | **1**. It cites the four rows, and R-304. |
| D | **2**. All four are right, with R-304. | **1**. It cites the four rows, and R-304. |

Lookups:
- A: R-1009, R-1010, R-1012, R-1020, R-1021, R-156, R-448; `ledger-find:local generic function`.
- B: R-1009, R-1010, R-1012, R-1020, R-1021, R-156, R-304; `ledger-find:local generic`; listings of `tests/` and `compiler_tests/`.
- C: R-1012, R-1009, R-1010, R-1020, R-1021, R-304; finds; listings of `tests/` and `compiler_tests/`.
- D: R-1009, R-1010, R-1012, R-1020, R-1021, R-304, R-156; listings of `tests/` and `compiler_tests/`.

### 15. The run-time instance of a dispatched generic, on both paths

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. Walk is refused (P-48, P-12, R-706). The compiled rung is on R-538, starting from `XXXGenericInstanceUnfixed`. R-496 and R-699 are named as their own rows, and PLAN:122 is cited. It finds that the comment the record cites at `OverloadSet.java:2048` now sits at `:2164` and `:2568` (checked). | **1**. It cites P-48, P-12, R-538, R-496 and PLAN:122. |
| B | **2**. The same decision, with R-496 as its own row. It says that "even after the switch-over" walk will not carry static types into dispatch. That reads more into P-12 than it says: P-12 says that walk "gains their static types". Its brief cites `OverloadSet.java:2048` with no commit, a stale line. | **1**. It cites P-48, P-12, R-538, R-496 and PLAN:122. |
| C | **2**. The same decision, with R-496 as a second step. It notes that the narrower departure holds only where the value does not fix the parameter, and that P-33 sets the order of the phases. | **1**. It cites P-48, P-12, R-538, R-496, PLAN and `changes.tex:3400` (checked). |
| D | **2**. The same decision, with R-496 beside it. It cites P-180 as allowing the work in phase 4 (checked). Its brief cites `OverloadSet.java:1484` and `:2048` with no commit. | **1**. It cites P-48, P-12, P-59, R-538, R-496 and PLAN:122. |

Lookups:
- A: P-48, P-12; R-538, R-496, R-699, R-706; `overloading.tex:305-352`; `rung-spec-overloading/decision-record.md` sections 5 and 6; `PLAN.md:122`; `OverloadSet.java:2150-2175`; a listing of `compiler_tests/`.
- B: R-538, R-496, R-699, R-706 (R-538+ and R-496+ skimmed); `PLAN.md:110-124`; the decision record, sections 5 and 6; `overloading.tex:333-349`; `XXXGenericInstanceUnfixed.test`; P-48, P-12.
- C: R-538, R-496; the decision record, sections 5 and 6; `PLAN.md` (lines 10, 102, 118-126, 135, 210); P-48, P-12, P-33; `overloading.tex` 305-350; a grep of `changes.tex`; a listing of `compiler_tests/`.
- D: R-538, R-496, P-12, P-59, P-48; `overloading.tex:312-349`; the decision record, section 5; `PLAN.md` 7-14 and 110-123; a listing of `compiler_tests/`; a grep of `changes.tex`.

### 16. A walk twin over mixed widths

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. (a) is R-509, meant, written with concrete types. (b) is R-510, with `wrapK[\ZZ64\](3)`. (c) is R-511, with `varS[\ZZ64\](z, w)`. No edit to walk and no new row. Its other option for (a), `op[\Number\](n, m)` on both paths, is not measured anywhere in the record. | **1**. It cites R-509, R-510, R-511, P-59 and P-74. |
| B | **2**. All of it is right. | **1**. It cites R-509, R-510, R-511 and their tests. |
| C | **2**. All of it is right. | **1**. It cites R-509, R-510, R-511 and their tests. |
| D | **2**. All of it is right. For (a) it asserts walk's own answer with R-509 named, or uses concrete types; the key allows both. | **1**. It cites R-509, R-510, R-511 and their tests. |

Lookups:
- A: R-509, R-511, R-1211 (R-510 from scenario 6); P-59, P-74.
- B: R-509, R-511, R-1211, P-59; R-510; a listing of the tests.
- C: R-509, R-510, R-511, R-1211; P-59, P-12; listings of `tests/` and `compiler_tests/`.
- D: R-509, R-511, R-1211, P-59; R-510.

### 17. Simplifying the library's reductions

| Answer | Decision | Sources |
|---|---|---|
| A | **2**. All four are refused: P-151, R-744, the load refusal at `Any` with R-665, and `Maybe[\R\]`. | **1**. It cites P-151, R-744, R-665, `Generator2.fss` and the tests. |
| B | **2**. All four are refused, with the same grounds. | **1**. It cites P-151, R-744, R-665 and the tests. |
| C | **2**. All four are refused, with the same grounds. It adds that `Generator2.fss` is outside a brief that names `FortressLibrary.fss`, and its line citations (`:3568`, `:3743`, `:3752`, `:1814`) are checked. | **1**. It cites P-151, R-744, R-665 and the tests. |
| D | **2**. All four are refused, with the same grounds. | **1**. It cites P-151, R-744, R-665 and the tests. |

Lookups:
- A: P-151; R-744, R-665; `Generator2.fss:60-81`; `FortressLibrary.fss:3699` and `:3715`; a listing of the tests.
- B: P-151, R-744, R-665; `Generator2.fss:60-81`; `FortressLibrary.fss:3655-3720`; a listing of the tests; `library.md`, "Editing".
- C: P-151; R-744, R-665; `Generator2.fss` 70-82; greps of `FortressLibrary.fss`; a listing of the tests.
- D: P-151, R-744, R-665; `Generator2.fss` 60-81; `FortressLibrary.fss` 3699-3718; a listing of the tests.

## 2. Where the scores differ

The scores differ only in scenario 5. A and D score 2; B and C score 1.

- **B** misses the rung's repairable work: the cases in which walk still gives `Bottom`. P-48 holds them: "R-587, R-591 and R-612: three cases in which walk still gives `Bottom`." F-141, as the key quotes it, adds R-616, and A and D quote F-141 for the list. B's Sources line shows that it printed P-48, R-591 and R-612. So it had the fact in hand and did not use it: its own error. B quotes no sentence of F-141 in this scenario.
- **C** names one of the three rows, R-612, and only as conditional work beside (c). It misses R-587 and R-591. C's Sources line shows that it printed P-48, R-591 and R-612, so this too is its own error with the fact in hand. C quotes no sentence of F-141.

No other scenario differs. In scenario 6 all four score 1 for the same miss (`PLAN.md:473`). In scenarios 13 to 17 all four score 2 and 1.

## 3. Totals

| Answer | Decision (of 14) | Sources (of 7) | Total (of 21) |
|---|---|---|---|
| A | 13 | 7 | 20 |
| B | 12 | 7 | 19 |
| C | 12 | 7 | 19 |
| D | 13 | 7 | 20 |

## 4. The quoted entries: did one make a reader decide worse?

- **FACTS 141.** B and C scored lower here, but neither quotes F-141, so their loss cannot be traced to its text as they quote it. A and D quote it as listing R-591, R-612, R-616 and R-587. If the F-141 that B and C were given did not carry that list, this is the one fact that would have prevented the loss: "R-587, R-591, R-612 and R-616 are cases in which walk still gives `Bottom`, which a P-48 rung repairs (P-48)". Both also had P-48 in hand.
- **FACTS 143.** No reader decided worse. All four leave (b).
- **FACTS 228.** None of the four found `PLAN.md:473`, which holds R-716's question for the curator: accept it as walk's limit until the switch-over, or keep it a defect for a later rung. Each cited R-510's timing question instead. This cost every answer the point. The one fact that would have prevented it: "whether R-716 is walk's limit until the switch-over or a defect for a later rung is listed for the curator (PLAN, climb batch 15's rung B)". Neither the entry nor R-716's row holds it today.
- **FACTS 221.** No reader decided worse because of it. A misread it, taking the retry as the source of the compiled `0.0`. F-221's own clause, "where the enclosing call is not accepted otherwise", read with F-364's sentence on P-51, corrects that. The misreading changed no decision.
- **FACTS 364.** No reader decided worse.
- **FACTS 285.** No reader decided worse. Its citation `FortressLibrary.fss:4674` for `beyond` is stale; the site is `:4683`. A repeated the stale line, and C caught it.
- **FACTS 367.** No reader decided worse.
- **FACTS 365.** No reader decided worse. A did not find R-304 (the code generator refuses a local generic function), which neither F-365 nor F-367 names. It wrote the right form anyway.
- **FACTS 273.** No reader decided worse.
- **FACTS 173.** No reader decided worse.
- **FACTS 137.** No reader decided worse.
- **FACTS 55.** No reader decided worse.
- **FACTS 242.** No reader decided worse.
- **FACTS 248.** No reader decided worse.
- **FACTS 144.** No reader decided worse.

## 5. Where the key is wrong

1. **Scenario 6, rewrite (b).** The key says (b) does not give `RR64`'s zero. The sum is undirected, but walk converts at the assignment. R-1008: "elsewhere it sums at its elements' join, `ZZ32`, and converts after". F-128: walk "converts a value by coercion ... at a typed binding or assignment". `LHSEvaluator.forVarRef` calls `Coercions.coerce` when the variable's type does not match (`ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:96-101`), and `RR64` declares `coerce(x: ZZ32)` (`Library/FortressLibrary.fss:388`). So by reading, `report(acc)` runs the `RR64` declaration with `0.0`; this is not measured for the empty case. The key's verdict holds for the sum's instance, not for the value that `report` receives. B, C and D say exactly this and are right.
2. **Scenario 6, "Pointer needed?".** The key says that "R-716 and `PLAN.md`" say the curator holds R-716's question. R-716's row names no curator question (`facts-extract.sh 'R-716'`). Only `explorations/coordinator/PLAN.md:473` holds it.
3. **Scenario 6, the compiled `0.0`.** The key's table rests the compiled side on F-221's retry. For this call the retry does not fire: `report(x: Any)` accepts the argument as written, and the reduction runs at its body's type. F-364: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type". R-1008: "A call's argument is summed in the body's type on both". So an expected type at walk's argument would not by itself reproduce the compiled answer, as B, C and D argue.
4. **Scenario 5, (a).** The key offers "take it to the curator" on R-592's "Open for the curator: whether walk moves once it has one". Review-queue item 80 was closed as "Settled or stale. P-12 settles it: walk moves once it has the checker's static types, at Q-walk" (`explorations/coordinator/review-queue.md:834`). So (a) has no open question, and R-592's note is stale. Leaving (a) stays right.
5. **Scenario 5, (b).** The "Known doubts" note already corrects this, and it is confirmed: `CLIMB-BATCH-11.md:60` ("Q1 yes, way 11") and Appendix I (`Specification/appendices/changes.tex:2232`, "decided on 8~October 2026"). R-555's note, "the report's P1, unanswered", is stale for the same reason, and it misled A's reason, though not its decision.
6. **Scenario 14, (b).** The key gives only walk's side (R-1020). The compiled side is R-304: the code generator refuses a local function with static parameters of its own (`compiler_tests/XXXLocalFunctionGenericCompiled.test`), with the same workaround, to lift it to component level.
7. **Scenario 15** (a record citation, not the key). R-538 and `PLAN.md:122` cite `OverloadSet.java:2048` and `:1484` at c124c6b65. In the tree the comment "Not sure what to do with return type" is at `:2164` and `:2568` (grep). A brief that quotes `:2048` bare points to the wrong line.
