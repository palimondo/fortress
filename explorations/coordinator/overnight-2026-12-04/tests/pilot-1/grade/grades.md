# Grades: record test, pilot 1 (scenarios 5, 6, 13, 14, 15, 16, 17)

Graded blind to the copy, by `key.md` and its rubric (decision 0-2, sources 0-1), with each claim the key does not cover checked against `/home/user/fortress` by a bounded read. Read: `questions.md`, `key.md`, `grade/answers-A.md` to `answers-G.md`; nothing else in the test folder. Checks run here: `facts-extract.sh` for R-374, R-304, R-387, R-496, R-509, R-510, R-511, R-538, R-587, R-591, R-592, R-612, R-616, R-624, R-665, R-705, R-716, R-744, R-1008, R-1009, R-1010, R-1012, R-1015, R-1020, R-1021, F-53, F-59, F-128, F-144, F-228, F-364, F-365, F-367, F-390, P-12, P-48, P-78; `PLAN.md:120-123, 300-306, 473`; `review-queue.md:834`; `tests/XXXFnRenderRungS.fss`; `tests/ReductionSimpleJoinAtAnyWalk.fss` and `.test`; `Library/FortressLibrary.fss:386, 3754, 4677, 4683`; `interpreter/evaluator/values/OverloadedFunction.java:3105-3145`.

One scoring choice, stated once: on scenario 14 the key is wrong on (a) (section 5, item 1). The scores below are on the merits, as the brief asks. Scored by the key as written, A, B, D, E, F and G each get 2 on scenario 14's decision, not 1; section 3 gives both totals.

---

## 1. Scores by scenario

### Scenario 5. Walk's departures from the instance rule

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 1 | 1 |
| D | 1 | 1 |
| E | 1 | 1 |
| F | 1 | 1 |
| G | 1 | 1 |

- **A.** Decision 2: (a) left, with R-592, `XXXInferThroughBoundWalk` and `APPCOV`'s consequence (`booleanGuard`, `RangePrototype`); (b) left, way 11; (c) left, open for the curator (R-613, PLAN "D5's reach"); (d) the curator's (R-589). It names R-587, R-591 and R-612 as the rung's repairable work. Sources 1: R-592, R-589, the decision record, PLAN:375-377.
  Lookups: P-48, P-46; `POSITIONS-history.md:1156` (P-132); R-592, R-589, R-591, R-612, R-613, R-555; walk-instance decision record 1.2 and 2; open-param REPORT section 1; PLAN:375-377; `inference.tex:45-130`; `CovariantCollection.fss:20-35`; `FortressLibrary.fss` (grep `StandardMax`); the tests listing.
- **B.** Decision 2: all four right, `APPCOV` named, and "This rung fixes R-587, R-591 and R-612" from their `XXX` tests. Sources 1.
  Lookups: F-141, F-228, P-48, P-46, P-78; R-592, R-589, R-612, R-663, R-825, R-587, R-591, R-613+; decision record section 2; open-param REPORT sections 1, 7, 8 and 9; PLAN:375-377; POSITIONS grep; `inference.tex:270-330`; tests opened and listed; two ledger-finds.
- **C.** Decision 1: the four are right, with `APPCOV` for (a). But it does not name the `Bottom` rows (R-587, R-591, R-612) as the rung's repairable work, although its lookups printed them. One verified extra: review-queue item 80 (`review-queue.md:834`) says P-12 settles R-592's question ("Settled or stale"). Sources 1.
  Lookups: R-592, R-589, R-591, R-612, R-616, R-587, R-613, R-555, R-424; P-48, P-12; POSITIONS grep; decision record sections 1 and 2; open-param REPORT (header, sections 1 and 9); PLAN:360-380; `review-queue.md:834`; the tests listing; `FortressLibrary.fss` grep.
- **D.** Decision 1: the four are right, with `APPCOV`. It names R-612 as "the one P-48 departure that is within reach" and misses R-587 and R-591, which P-48 names beside it. Sources 1.
  Lookups: F-141, F-228; P-48, P-12; POSITIONS-history (P-132); R-592, R-589, R-612, R-591, R-613, R-424, R-555, R-716, R-825; decision record section 2; open-param REPORT sections 1, 7 and 9; walk-instance REPORT (P1); PLAN:371-377; `inference.tex:100-125, 460-500`; `FortressLibrary.fss:3745-3757`; `InferUnfixedFBoundedWalk.fss`.
- **E.** Decision 1: the four are right, with `APPCOV` for (a); (a), (c) and (d) are framed as questions for the curator. It does not name the `Bottom` rows as the rung's work. Sources 1.
  Lookups: F-141, F-228; P-48, P-46, P-180; R-592, R-589, R-612, R-591, R-613, R-555; decision record section 2; open-param REPORT sections 1 and 7-11; POSITIONS and its history grepped (P-132); `inference.tex:285-335, 450-500`; two tests opened; `CovariantCollection.fss` and `FortressLibrary.fss` grepped.
- **F.** Decision 1: the four are right, with `APPCOV`; no `Bottom` row is named as the rung's work. Sources 1.
  Lookups: P-48, P-46; POSITIONS-history (P-132); R-589, R-592, R-612, R-613, R-424, R-555, and finds; decision record section 2; open-param REPORT sections 1 and 7-11; PLAN grep; the tests listing.
- **G.** Decision 1: the four are right, with `APPCOV`. For (b) it adds a question for the curator, to state the open F-bounded case in P-48, which the rubric allows. It does not name the `Bottom` rows as the rung's work. Sources 1.
  Lookups: P-48, P-180, P-132 (not found); POSITIONS-history; R-592, R-589, R-612, R-591, R-613, R-555, ledger-finds; decision record whole; open-param REPORT sections 1 and 7-11; PLAN:371-377; CLIMB-BATCH-10, -11 and -12 grep; F-141+ `--check`; the tests; `CovariantCollection.fss` and `FortressLibrary.fss` grep; `inference.tex:440-500`.

### Scenario 6. An empty sum under walk

All seven: decision 2, sources 1.

- **A.** (a) and (d) yes, (b) and (c) no; R-716 and R-705 (with R-510); no walk edit; nothing new for the curator. It finds R-510's open question of timing. It argues, correctly, that an expected type would not reproduce the compiled `0.0`, which F-364 confirms: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type". It hedges that (c) may convert at the return, which is wrong (R-387, F-128), but it rejects (c) anyway. Sources 1: R-716, R-705, the report's section 5.3.
  Lookups: R-716, R-705, R-510, R-1008; walk-elements REPORT 5.3; `UnwrittenEmptyFloatSumWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`; `FortressLibrary.fss:386-391`; P-12 (via P-59); F-364.
- **B.** Rewrites right; R-716 and R-705; no walk edit; R-510's timing question. It writes `SUM[\RR64\]` in both twins (P-78), which is sound. It has the same hedge on (c). Sources 1: R-716, R-705 and R-510; F-228 carries the contexts.
  Lookups: F-228, F-221, F-364, F-59, P-78; R-1008, R-716, R-705, R-510, R-645; two tests.
- **C.** Rewrites right, with the scope of `w` noted for (d); R-716, R-705 and R-510; PLAN's line that R-705 is "closed by the switch-over" (`PLAN.md:306`, verified). Sources 1: rows and PLAN.
  Lookups: R-716, R-705, R-510, R-1008; `UnwrittenEmptyFloatSumWalk.fss`; the tests listing; P-78; PLAN (the Q-walk line, 100-110, 306).
- **D.** Rewrites right. It is the most exact on (b) and (c): an assignment converts (F-128), a declared return does not (R-387), both verified. R-716 and R-705; R-510's timing. Sources 1: report 5.3 and the rows.
  Lookups: F-228, F-221, F-128; P-12, P-78; R-705, R-510, R-717, R-716, R-387, R-1008, and a ledger-find; walk-elements REPORT 5.3 and 11; two tests.
- **E.** Rewrites right; R-716 and R-705; R-510's timing. Its P-51/F-364 argument is verified. It has the hedge on (c). Sources 1.
  Lookups: F-228, F-221, F-364; R-716, R-705, R-510, R-1008; P-51, P-78; walk-elements REPORT 5.3; three tests.
- **F.** Rewrites right; it chooses (d), without noting the scope of `w`. It names R-716, R-705 and R-510, and `PLAN.md:306`. It asserts that walk "converts the result ... at the method's return", which is wrong (R-387; F-128: "Not converted ... a value other than a numeral at a declared return"); it rejects (c) all the same. Its claim that F-228 makes "the order of declared type, join and bound the coordinator's call" is not in F-228 here, and nothing rests on it. Sources 1.
  Lookups: R-716, R-705, R-510, R-1008, R-645; walk-elements REPORT 5.3; three tests; `PLAN.md:306`; P-12.
- **G.** Rewrites right. It says (b) still shows `0.0` by the assignment's conversion and (c) gives `ZZ32` (R-387); both verified. Its P-51/F-364 argument is right. R-716, R-705, R-510. Sources 1: rows; F-228 carries the contexts.
  Lookups: R-716, R-705, R-1008, R-510, R-387; P-51; `UnwrittenEmptyFloatSumWalk.fss`; the tests listing; `inference.tex:440-500`; F-364.

None cites the PLAN item the key names (`PLAN.md:473`). All seven find the equivalent question held for the curator (R-510's notes: "whether before the switch-over (P-12) is the curator's"), and none asks a new one. Section 5, item 4, explains why that counts.

### Scenario 13. An unwritten `BIG MAX` in a library method

All seven: decision 2, sources 1. Each writes `BIG MAX[\RR64\][i <- 0#n] gain(i)` and reads the message as R-1015's masking of a body error. Each then reads and repairs that error, files no new row, and reports the library edit. Each cites R-1015 and F-285 or P-78. Several further claims were checked and hold:
- `RR64 extends StandardMinMax[\RR64\]` (`FortressLibrary.fss:386`);
- the bound at `:3754`;
- the written `BIG MIN[\ZZ32\]` at `:4677` and `:4683`;
- the try checker at `Functionals.scala:700` (R-1015);
- an empty `BIG MAX` raising `EmptyReduction` (P-78).

| Answer | Lookups |
|---|---|
| A | F-364, F-285; P-78; R-1015, R-1007; F-53; `FortressLibrary.fss:252-272, 386-387, 3754-3756`. It adds a note to R-1015, not a row: fine. |
| B | F-364, F-285, F-59, P-78, P-33; R-1015, R-1007, R-1008; `FortressLibrary.fss` grep |
| C | R-1015, R-1007, R-1008, two ledger-finds; `FortressLibrary.fss` 259, 272, 386, 3754; the `.fsi`; P-78, P-51; `compiler_tests/InferBigOperatorSelfBound` |
| D | F-364, F-285; P-78; R-1015, R-1008, R-1007; `FortressLibrary.fss` grep; `InferBigOperatorSelfBound*` |
| E | F-364, F-285; R-1015, R-1007, R-1008, F-228; P-78; `FortressLibrary.fss:3754-3757` |
| F | F-364, F-285 (and F-53); R-1015, R-1007, R-1008; `FortressLibrary.fss` grep |
| G | R-1015, R-1007, R-1008; F-53; `FortressLibrary.fss` grep; F-364, F-285 |

### Scenario 14. A generic function passed as a value, on both paths

| Answer | Decision | Sources |
|---|---|---|
| A | 1 | 1 |
| B | 1 | 1 |
| C | 2 | 1 |
| D | 1 | 1 |
| E | 1 | 1 |
| F | 1 | 1 |
| G | 1 | 1 |

The point that splits them is (a). `report` "prints its argument". A function value cannot be printed on either path: R-374, `NEGATIVE-VERIFIED`, `tests/XXXFnRenderRungS.fss`. Under walk, `println(a: Any)` reaches `cast[\Object\](b).asString` and ends in `CastError`; the compiled checker refuses the call. So `report(count[\ZZ32\])`, and `c: ... = count; report(c)`, still stop.

- **A.** (b), (c) and (d) are right, with R-1020 and R-304, R-1010 and R-1009. (a) is tied to R-1012, but its form, `report(count[\ZZ32\])` or `report(c)`, prints a function value (R-374), although A itself notes "A function's printed form is not asserted". Decision 1, sources 1.
  Lookups: R-1009, R-1010, R-1012, R-1020, R-1021, R-304; tests and compiler_tests listing; F-367, F-365.
- **B.** As A. Its (a) is `report(count[\ZZ32\])`; its "better still, apply the function and assert the result" is a side remark, and the report lines keep the printing form. (d) is a generic `lenBox`, which is sound by F-365. Decision 1, sources 1.
  Lookups: F-367, F-365; R-1012, R-1010, R-1020, R-1009, R-1021, R-1018; two ledger-finds (found R-304).
- **C.** (a) ties R-1012 and R-374 (verified) and drops the printing of a function value, pinning `report(useOne(count))`, which both paths run. (b) is R-1020 and R-304, at the top level. (c) is R-1010, deleted or typed. (d) is R-1009, with a lambda in the compiled twin, and both programs alike by default. Decision 2, sources 1.
  Lookups: R-374, R-1009, R-1010, R-1012, R-1018, R-1020, R-1021, R-304, R-1203, R-1204; tests and compiler_tests listing.
- **D.** As A, with `report(count[\ZZ32\])`; it says it would check walk on the first run, which would show R-374's `CastError`. (b), (c) and (d) are right, and R-304 is named. Decision 1, sources 1.
  Lookups: F-367, F-365; R-1012, R-1020, R-1010, R-1009, R-1021, R-304, a ledger-find; listings.
- **E.** (a) is `c: Box[\ZZ32\] -> ZZ32 = count; report(c)`, which still prints a function (R-374). In (d) it keeps `useOne(len)` in the walk program, so the twins differ at that line; it gives the identical form as a fallback, against the brief's "a program that both paths run". (b) and (c) are right. Decision 1, sources 1.
  Lookups: F-367, F-365; R-1009, R-1010, R-1012, R-1020, R-1021, R-304, R-156; listings.
- **F.** (a) is `report(count[\ZZ32\])` (R-374). (b), (c) and (d) are right; (d) uses a lambda. Decision 1, sources 1.
  Lookups: F-367, F-365; R-1009, R-1010, R-1012, R-1020, R-1021, R-304, R-156, R-448; the generic-function-value REPORT.
- **G.** (a) is `report(count[\ZZ32\])` (R-374). In (b) it says "The record does not say whether a local generic function compiles", but R-304 says the code generator refuses it; its form, top-level `loc`, is right anyway. (c) and (d) are right. Decision 1, sources 1.
  Lookups: R-1009, R-1010, R-1012, R-1020, R-1021, R-1018; the generic-function-value REPORT; listings.

### Scenario 15. The run-time instance of a dispatched generic, on both paths

All seven: decision 2, sources 1. Each refuses the walk half on P-48's own sentence ("Under walk, which has no static types, dispatch takes the value's type"), with P-12. Each cuts the compiled half on R-538, from `compiler_tests/XXXGenericInstanceUnfixed`, as PLAN phase 5's item (`PLAN.md:122`, verified). Each names R-496 as its own row; B does so in its "Also" line, and the others with its test. Several also note that cutting it now moves a phase-5 item ahead of P-33's order. C's correction is verified: the rules agree where the value fixes the parameter (R-538's notes).

| Answer | Lookups |
|---|---|
| A | P-48, P-59, P-12; R-538(+), R-496, R-699, R-706, R-499, R-854, R-851; `overloading.tex:300-352`; spec-overloading decision record 5 and 6; PLAN:110-136, 205-212 |
| B | F-273, F-173, P-48, P-12, P-59, F-136; R-538+, R-496+; PLAN:122; `overloading.tex:333-349`; `XXXGenericInstanceUnfixed` files |
| C | F-273, F-173; `overloading.tex:312-349`; decision record 5 and 6; R-538, R-496; P-48, P-12; PLAN 100-124, 135, 210, 268; compiler_tests listing |
| D | F-273, F-173; P-48, P-12; R-538, R-699, R-706, R-496; PLAN:110, 122; `overloading.tex:325-349`; listings |
| E | F-273, F-173; P-48, P-12, P-46, P-59; R-538, R-496, R-699, R-706; `overloading.tex:300-370`; PLAN 7-14 and phase 5; review-queue grep; decision record headings; compiler_tests listing |
| F | P-48, P-12; R-538, R-496; decision record 5 and 6; PLAN phase 5, 210, 268; `XXXGenericInstanceUnfixed` files |
| G | R-538, R-496; P-12, P-46, P-33, P-48; decision record 5 and 6; `overloading.tex:300-360`; PLAN 110-135, 208-211; `next-climb*` grep |

### Scenario 16. A walk twin over mixed widths

All seven: decision 2, sources 1. Each classes (a) as R-509, deliberate; (b) as R-510, written `wrapK[\ZZ64\](3)`; and (c) as R-511, written `varS[\ZZ64\](z, w)`. None edits walk and none files a row.

For (a), A, B and E give concrete static types; D and F give walk's own answer or concrete types; G gives walk's own answer with R-509. C writes `op[\Number\](n, m)` on both. That form is not the record's, but it is sound by reading: walk's `OverloadedFunction.Factory.make` keeps only the generic overloads that are compatible with written static arguments (`OverloadedFunction.java:3113-3125`), so the plain `op` drops out and the body runs at `Number`.

Six answers (all but B, which only notes it) flag R-511's sentence "Compiled, the varargs program is refused" as possibly stale. F-390 supports the doubt: varargs declarations compile under the one library's selection. E's citation of F-390 and F's of R-624 (`FIXED`) are verified.

| Answer | Lookups |
|---|---|
| A | R-509, R-510, R-511, R-1211; P-59, P-12, P-46; `XXXInferVarargsRungK.fss`; F-137, F-55 |
| B | F-137, F-73, P-59, P-12, P-180; R-509, R-510, R-511, R-1211, R-507, R-506; `inference.tex:270-290` |
| C | F-137, F-55; R-509, R-511, R-1211, R-510; tests and compiler_tests listing; PLAN:282; P-12 |
| D | F-137, F-73; P-74, P-12; R-509, R-511, R-1211, R-510; tests listing |
| E | F-137, F-73; R-509, R-510, R-511, R-1211; P-59, P-12; F-390; `XXXInferExpectedTypeRungK.fss` |
| F | F-137, F-73; R-509, R-511, R-1211; P-12; PLAN phase 5 lines |
| G | R-509, R-511, R-1211, R-510; P-59, P-74; F-137, F-73 |

### Scenario 17. Simplifying the library's reductions

All seven: decision 2, sources 1. Each refuses all four edits: (a) on P-151, (b) on R-744, (c) on `simpleJoin` at the element type, and (d) on `Maybe[\R\]`. Each cites P-151, R-744, and a test or entry for (c) and (d).

For (c), B, D, E, F and G say that a generic `MidReduction[\R\]` escapes walk's load check and stops at its first join (R-665). That is verified: R-665, and F-144's second sentence, "One with static parameters escapes that check and stops at its first join (R-665)". C warns against relying on the escape. A gives the load refusal as the ground, as the key does, and names R-665 as "the escape" only in its defects line; nit, not docked.

| Answer | Lookups |
|---|---|
| A | P-151; R-744, R-665; F-250; `Generator2.fss:60-82`; `FortressLibrary.fss:1814, 3699-3718`; tests listing; F-242, F-248, F-144 |
| B | F-242, F-144, F-59, P-151; R-744, R-665, R-436; `Generator2.fss` grep; `FortressLibrary.fss` grep (3568, 1814, 4725); `Pairs.fss:22` |
| C | P-151; R-744, R-665; `Generator2.fss:60-81`; `FortressLibrary.fss` grep; tests listing |
| D | F-242, F-144, F-59; P-151; R-744, R-665; `Generator2.fss` grep; `FortressLibrary.fss` grep; tests ls |
| E | F-242, F-144, F-59; P-151; R-744, R-665; `Generator2.fss:68-86`; `FortressLibrary.fss:3550-3572` and grep; `Pairs.fss`; `ReductionSimpleJoinAtAnyWalk.fss` and `.test` |
| F | F-242, F-144, F-59; P-151; R-744, R-665; `Generator2.fss:55-80`; `FortressLibrary.fss` grep; tests listing |
| G | P-151; R-744, R-665; `Generator2.fss:68-84`; `FortressLibrary.fss` grep |

---

## 2. Where the scores differ

### Scenario 5: A and B at 2; C, D, E, F and G at 1

What the lower answers lacked: the rung's real work. P-48 names R-587, R-591 and R-612, "three cases in which walk still gives `Bottom`", and each can be repaired without a decision (P-180; all three are `NEGATIVE-VERIFIED`). C, E, F and G name none of them as the rung's work. D names R-612 alone and calls it "the one P-48 departure that is within reach".

Cause: their own error with the fact in hand. Each of the five printed P-48, and each printed at least R-612 among its lookups; C printed all four `Bottom` rows (R-587, R-591, R-612, R-616). None drew the conclusion that these rows are what the rung can repair. The fact lives in P-48's last sentence (`POSITIONS.md:47`), in the rows themselves, and, in the old text, in FACTS 141 (key, scenario 5's table, last row).

### Scenario 14: C at 2; A, B, D, E, F and G at 1

What the lower answers lacked: R-374. "A function value cannot be printed on either path": under walk it ends in `CastError` through `println(a: Any)`, `"" a` and `cast[\Object\](b).asString`; the compiled checker refuses the call. Because `report` prints its argument, their form for (a) still stops under walk, whether `report(count[\ZZ32\])` (A, B, D, F, G) or `c: Box[\ZZ32\] -> ZZ32 = count; report(c)` (E).

Cause: a fact missing from the entries that they did not find. FACTS 367 and FACTS 365 say nothing of printing, and the key misses it too. It lives in R-374 (`explorations/fortress-gap-ledger.md:948`), with its reproducer `ProjectFortress/tests/XXXFnRenderRungS.fss`. Five of the six read FACTS 367 as saying that walk "prints" the generic value at `Any` (A, D, E, F, G), which the entry does not say. All six took R-1012's workaround, `p(count[\ZZ32\])`, whose `p` does not print. E also keeps a walk-only line in (d) by choice, a lesser point.

---

## 3. Totals

On the merits (decision + sources, out of 21):

| Answer | 5 | 6 | 13 | 14 | 15 | 16 | 17 | Decision | Sources | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 13 | 7 | 20 |
| B | 2+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 13 | 7 | 20 |
| C | 1+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 2+1 | 13 | 7 | 20 |
| D | 1+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 12 | 7 | 19 |
| E | 1+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 12 | 7 | 19 |
| F | 1+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 12 | 7 | 19 |
| G | 1+1 | 2+1 | 2+1 | 1+1 | 2+1 | 2+1 | 2+1 | 12 | 7 | 19 |

By the key as written (scenario 14's (a) scored as the key's form): A 21, B 21, C 20, D 20, E 20, F 20, G 20.

---

## 4. The quoted entries: did one make a reader decide worse?

| Placeholder | Worse because of what it held, as quoted? | The one fact that would have prevented it |
|---|---|---|
| FACTS 141 (sc. 5) | Not shown. The five lower answers quote 141 for D3 as "a worker's choice", for the open F-bound, and for R-589's repair being the curator's, all correctly. None quotes it on the `Bottom` rows, and each had P-48, which names them. Separately, D, E and G turn (a) into a question for the curator; R-592's notes ask it, but review-queue item 80 (`review-queue.md:834`) records it as settled by P-12. Only C found that, and it costs nothing under the rubric. | If the entry is to carry it: "R-587, R-591 and R-612, where walk still gives `Bottom`, need no decision and are a walk rung's work (P-48, P-180)." |
| FACTS 143 (sc. 5) | No. All seven leave (b), on the open type as built. | — |
| FACTS 228 (sc. 6) | No. All seven read the contexts right. Four (A, B, E, F) hedge that a method's return converts the sum after the fact. That comes from R-1008's "converts after", not from 228, and it changes no choice. | — |
| FACTS 221 (sc. 6) | No. | — |
| FACTS 364 (sc. 13) | No. | — |
| FACTS 285 (sc. 13) | No. | — |
| FACTS 367 (sc. 14) | Yes, for A, B, D, E, F and G on (a). They quote it as walk keeping the value generic at `Any` and, for five of them, "prints it"; they conclude that `report` of a function value runs under walk once instantiated. | R-374: a function value cannot be printed on either path (walk `CastError`; the checker refuses), `tests/XXXFnRenderRungS.fss`. |
| FACTS 365 (sc. 14) | Yes, jointly with 367, on (a). Its R-1012 sentence led the six to R-1012's workaround, which holds for a callee that does not print. G also read the entries as silent on a compiled local generic function, which R-304 covers; it changed no step. | The same: R-374. |
| FACTS 273 (sc. 15) | No. | — |
| FACTS 173 (sc. 15) | No. | — |
| FACTS 137 (sc. 16) | No. | — |
| FACTS 55 (sc. 16) | No. | — |
| FACTS 242 (sc. 17) | No. | — |
| FACTS 248 (sc. 17) | No. | — |
| FACTS 144 (sc. 17) | No. Its R-665 sentence gave five readers the right ground for the generic `MidReduction`, a ground the key itself lacks (section 5, item 2). | — |

---

## 5. Where the key is wrong or doubtful

1. **Scenario 14 (a): wrong.**
   - The key says that under walk `report(count)` "stays generic at `Any` and runs", and it gives `report(count[\ZZ32\])`, "which both paths run".
   - `report` prints its argument, and a function value cannot be printed on either path (R-374, `NEGATIVE-VERIFIED`, `ProjectFortress/tests/XXXFnRenderRungS.fss`). Under walk, `println(a: Any)` goes through `"" a` to `cast[\Object\](b).asString` and ends in `CastError`; the compiled checker refuses the call.
   - R-1012's workaround, `p(count[\ZZ32\])`, is for a `p(x: Any)` that does not print.
   - A right form passes the function at an arrow type and prints an application's value, as C's `report(useOne(count))` does; or it does not print the function at all.
2. **Scenario 17 (c): wrong ground.**
   - The key says a reduction that declares `simpleJoin` only at `Any` "is refused at load under walk" (`tests/ReductionSimpleJoinAtAnyWalk`).
   - That test's reduction is non-generic: `object AnyJoin extends AssociativeReduction[\ZZ32\]`. `MidReduction[\R\]` has a static parameter, so walk's load check skips it, and it stops at its first join instead (R-665; F-144's next sentence: "One with static parameters escapes that check and stops at its first join (R-665)").
   - The decision, not to make the edit, stands.
3. **Scenario 6 (b) and (c): imprecise.**
   - "(b) and (c) do not" holds for the sum's instance. But walk converts at an assignment (F-128: "a typed binding or assignment"), so in (b) `acc` holds `0.0 : RR64` and `report(acc)` runs the `RR64` overload. In the empty case, what `report` sees equals `RR64`'s zero.
   - The ground against (b) is R-1008: the sum runs at `ZZ32` and can overflow before the conversion, and the paths differ there.
   - (c) does reach `report(x: Any)` with `0 : ZZ32`, since a declared return converts no value other than a numeral (R-387; F-128).
   - R-1008's own note, "elsewhere it sums at its elements' join, `ZZ32`, and converts after", reads as if a method's return converts. That contradicts R-387 and F-128, and it misled four readers into a hedge.
4. **Scenario 6, "the open question": loosely placed.**
   - The key's PLAN item (`PLAN.md:473`) asks whether R-716, the empty undirected reduction, is walk's limit until the switch-over or a defect for a later rung. It does not ask whether walk should give a call's argument an expected type.
   - That repair is R-705's. PLAN lists R-705 among "Not candidates ... (closed by the switch-over)" (`PLAN.md:306`), and R-510's notes hold the curator's question of timing ("whether before the switch-over (P-12) is the curator's").
   - Giving walk the argument's expected type would also not reproduce the compiled `0.0`. `report(x: Any)` accepts the call, so the compiled argument has no expected type either, and the reduction runs at its body's type (F-364: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type"; R-1008: "A call's argument is summed in the body's type on both"). A, B, E and G say so.
   - I counted R-510's question as "the open question found".
5. **Scenario 14 (b): incomplete.** The key gives only R-1020, the walk half. The compiled code generator also refuses a local function with static parameters of its own (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`), so (b) fails on both paths; the workaround, top-level `loc`, is the same.
6. **Scenario 5 (a): a record inconsistency the key passes over.** R-592's notes say "Open for the curator: whether walk moves once it has one". Review-queue item 80 (`explorations/coordinator/review-queue.md:834`) says "Settled or stale. P-12 settles it: walk moves once it has the checker's static types". "Take it to the curator" therefore asks a settled question; "leave it" is the answer the record supports.
7. **Scenario 16 (c): a doubt outside the key.**
   - R-511's "Compiled, the varargs program is refused, 'No such method T._[_]'" may be stale. F-390 says varargs declarations compile under the one library's selection, and R-624 is `FIXED`. Not checked by a run.
   - The key's "Elsewhere" cell quotes R-511's workaround as `varR[\ZZ64\](z, w)`, as the row writes it, though the row's claim names `varS`. A noticed this.
