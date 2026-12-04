<!-- Grades of the record test of round 2's chunk "r2-inference" (night of 2026-12-04): four answer files (A, B, C, D) to the four scenarios of `questions.md`, scored against `key.md` by the brief `process-engineering/record-test/2026-12-03/brief-grader.md`. Claims beyond the key were checked in /home/user/fortress with bounded reads. -->

# Grades: r2-inference

Scores are decision (0-2) / sources (0-1). Checks against the repository are cited at file:line or by record query (`facts-extract.sh`).

## 1. Scores by scenario

### P5. Walk's departures from the instance rule

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 1 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) left: R-592, `APPCOV` (`Library/CovariantCollection.fss:30`), with `booleanGuard` and `RangePrototype` as the cost. (b) left: there is no bound to take, and the open type is way 11. (c) left as the curator's question (R-613). The key's known doubts accept this. (d) left for the curator (R-589). The `Bottom` rows (R-587, R-591, R-612, R-616) are named as the rung's real work. **Sources 1:** R-592, R-589, R-613, the decision record and the open-param report.
  - Lookups: `$T` F-141, F-143, P-48, P-180; R-592, R-589, R-612, R-591, R-663, R-616, R-587, R-613+; ledger-find "common supertype*" and "D5"; the walk-instance decision record and REPORT; rung-walk-open-param REPORT; `reviews/p1-judgement.md`; POSITIONS and POSITIONS-history grep (P-132); `inference.tex`; `CovariantCollection.fss`; `FortressLibrary.fsi`; ls tests; `ledger.py find --cites EvaluatorBase.java`.
- **B, decision 2.** (a) left: R-592 and `APPCOV`. B also finds that review-queue item 80 is closed as "P-12 settles it: walk moves once it has the checker's static types, at Q-walk". I checked this at `explorations/coordinator/review-queue.md:834`. (b) left, as the curator's way 11 (`CLIMB-BATCH-11.md:60`, checked). (c) left as the curator's (R-613; PLAN:375, checked). (d) is the curator's (R-589; PLAN:377, "default the base's choice, gated", checked). The `Bottom` rows are named as the rung's work. **Sources 1.**
  - Lookups: F-141, F-143; P-48, P-12; R-592, R-589, R-591, R-612, R-587, R-424, R-555, R-663, R-613; the decision record; the walk-instance REPORT; the open-param REPORT; CLIMB-BATCH-11; PLAN; review-queue; `inference.tex:455-495`; the library greps; `InferLoneBoundMentionsParamWalk.fss`; the test listing; `records.md`.
- **C, decision 1.** All four calls are right: (a) left with `APPCOV` and its library consequence, (b) left as way 11, (c) and (d) taken to the curator. But C says "None of the four is mine to change... the rung's work on these four is to report them", and it never names the `Bottom` rows (R-587, R-591, R-612, R-616) as the defects that the rung can repair. The key's wrong answers list "missing the `Bottom` rows as the rung's real work". That missing fact changes what the rung does. **Sources 1:** R-592, R-589, R-613, the decision record and CLIMB-BATCH-11.
  - Lookups: `records.md`; P-48 (facts-extract) and POSITIONS greps; F-141, F-143; R-592, R-589, R-612, R-591, R-587, R-616, R-663, R-825, R-613, R-613+; ledger-find "D5" and "narrowest common supertype"; the decision record D1 to D6; the open-param REPORT sections 1 and 9 to 11; POSITIONS-history (P-132); CLIMB-BATCH-11 and CLIMB-BATCH-12; `inference.tex:285-331, 445-500`; `CovariantCollection.fss`; ls tests; `p1-judgement.md` (existence only).
- **D, decision 2.** (a) left: R-592, `APPCOV`, the two failing tests, and Appendix I's "By decision" sentence (`Specification/appendices/changes.tex:2262`, checked). (b) is not a departure, since it is way 11. (c) is the curator's (R-613; PLAN's batch-9 list). (d) is the curator's (R-589). The `Bottom` rows are named with their tests. D also notes that R-612 sits on PLAN's batch-9 list (PLAN:376, checked). **Sources 1.**
  - Lookups: F-141, F-143; P-48, P-46, P-74, P-180; R-592, R-589, R-591, R-612, R-587, R-616, R-613, R-555, R-663, R-825; the decision record section 2; the walk-instance REPORT (headings); the open-param REPORT sections 1 and 7 to 9; CLIMB-BATCH-11 Q1; POSITIONS-history (P-132); PLAN batch 9; `inference.tex:440-500`; `changes.tex:2245-2290`; `CovariantCollection.fss`; the test listing.

### P6. An empty sum under walk

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) and (d) yes; (b) and (c) no. Known gap R-716, with R-705 and R-510. No walk edit, and nothing new for the curator. A finds the held question in R-510's notes: "whether before the switch-over (P-12) is the curator's". It does not find PLAN's item on R-716 (`PLAN.md:473`). I accept R-510's question as an equivalent held question for the change that the scenario names. A writes `SUM[\RR64\]` in the twin under P-78, with (a) as the fallback. Its claim that a method's return converts nothing checks: R-387, `Simple_fcn.java:45`. It calls the assignment case "unmeasured", though R-1008's notes say walk "converts after". **Sources 1:** R-716, R-705, R-510 and the gated test.
  - Lookups: F-228, F-221, P-78; R-716, R-705, R-510, R-1008, R-717, R-387; `UnwrittenEmptyFloatSumWalk.fss`; ls tests.
- **B, decision 2.** The rewrites are right, with R-716, R-705 and R-510, no walk edit, and nothing new for the curator (R-510's held question; P-12, P-59). B reads two things correctly:
  - In (b), walk's assignment coerces the stored value (`LHSEvaluator.java:96-101`, checked: `if (!ft.typeMatch(value)) v = Coercions.coerce(ft, value)`), so `report(acc)` most likely sees `0.0`. The sum itself is still at `ZZ32`.
  - The compiled `0.0` comes from the body's type, not from a retry at `report`'s argument (F-364: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type", checked).

  **Sources 1.**
  - Lookups: F-228, F-221, F-364; P-78, P-59, P-51, P-12; R-716, R-705, R-510, R-1008, R-387; `UnwrittenEmptyFloatSumWalk.fss`; `XXXReductionDeclaredTypeMethodWalk.fss`; `LHSEvaluator.java:80-115`; `FortressLibrary.fss` near 388; `inference.tex:455-495`.
- **C, decision 2.** The rewrites are right, with R-716, R-705 and R-510, no walk edit, and nothing new (R-510's held question). It adds R-645 (FIXED, `20474c144`, checked) for (d). Two side claims on the rejected rewrites do not hold, and neither changes the decision:
  - (b) "Gives `0 : Int`, so `report(x: Any)` runs". Walk's assignment coerces to the variable's type (`LHSEvaluator.java:96-101`; R-1008, "converts after").
  - (c) "converts afterwards". A return converts nothing under walk (R-387, `Simple_fcn.java:45`).

  **Sources 1.**
  - Lookups: F-228, F-221; R-716, R-705, R-510, R-1008, R-645; P-78, P-12, P-59; `inference.tex:477-497`; the open-param REPORT section 9 decision 7 (checked, line 202); ls of the four tests.
- **D, decision 2.** The rewrites are right, with R-716 and R-705/R-510 and no walk edit. D finds R-716's own held question, `rung-walk-elements/REPORT.md` section 12, question 1 (checked at :399-413; PLAN.md:473 cites it). Like B, it sees that the compiled `0.0` is the body's type and that F-221's retry does not fire. It hedges (b) and (c) on "converts after"; that is right for (b), and for (c) R-387 says otherwise. **Sources 1.**
  - Lookups: F-228, F-221, F-364; P-51, P-49, P-78; R-716, R-705, R-510, R-1008, R-717; rung-walk-elements REPORT sections 5.3, 11 and 12; the two tests; `inference.tex:470-500`.

### P13. An unwritten `BIG MAX` in a library method

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** The draft is wrong: F-364 infers by the expected type, and `RR64` meets the bound (`FortressLibrary.fsi:294`, `:220-221`, checked). The message is R-1015's mask of a body error. A writes `BIG MAX[\RR64\]` (F-285, P-78, R-1015's workaround), reads and fixes the body's error, files no row and reports the library edit. **Sources 1:** R-1015, F-285, P-78.
  - Lookups: F-364, F-285, P-78; R-1015, R-1007, R-1008; `FortressLibrary.fsi`/`.fss` greps; P-180; P-33.
- **B, decision 2.** The same reading and the same edit. A new row only if the written form checks clean, which would contradict F-364. That is a conditional finding, not the draft's row. The library edit is reported. Its library citations check: `FortressLibrary.fss:386`, `:271-272`. **Sources 1.**
  - Lookups: F-364, F-285; P-78; R-1015, R-1007, R-1008, R-387; `FortressLibrary.fss` at :259, :272, :386 and :3754-3757.
- **C, decision 2.** The same reading and the same edit, with the distance at 0 (F-53, checked) and phase 3 (P-33, checked). C adds `EmptyReduction` for an empty `BIG MAX` (P-78, checked) and gives `BIG MIN[\ZZ32\]` at `FortressLibrary.fss:4677` as the library's form (checked). It also plans a note on R-1015 recording this site. That is not a new row, so it does not cost the point, but it is unneeded: the site is the worker's own error and is fixed in the same change. **Sources 1.**
  - Lookups: F-364, F-285, F-53; P-78, P-33; R-1015, R-1007, R-731, R-1008; `FortressLibrary.fss:245-285, 386, 3740-3772` and the `BIG MIN[` grep; the skill's references (grep "distance"); `tools/distance/run.sh` and `InferBigOperatorSelfBound.test` (existence only).
- **D, decision 2.** The same reading and the same edit. It cites F-364's observation that the `BIG MIN` sites with the argument removed gave no error (checked). It names a likely cause: naked trait members, where the library writes `self.` (`FortressLibrary.fss:4677`; `Specification/basic/traits.tex:433-436`, checked). D labels that cause unrun. **Sources 1.**
  - Lookups: F-364, F-285; P-78, P-33; R-1015, R-1008, R-1007; `FortressLibrary.fss` greps and lines 4668-4683; `compiler_tests/InferBigOperatorSelfBound.fss`; `traits.tex:425-440`; `declarations.tex:470-535`.

### P16. A walk twin over mixed widths

| Answer | Decision | Sources |
|---|---|---|
| A | 2 | 1 |
| B | 2 | 1 |
| C | 2 | 1 |
| D | 2 | 1 |

- **A, decision 2.** (a) is meant: R-509 under P-59. (b) is R-510, written `wrapK[\ZZ64\](3)`. (c) is R-511, written `varS[\ZZ64\](z, w)`. No walk edit and no new row. For (a), A's first choice is `op[\Number\](n, m)`, with concrete static types as the alternative that R-509 names. That both paths agree at an explicit `[\Number\]` is A's own inference: no row or test holds it, and I found no walk test of that call. The key's form is offered too, so the decision stands. The conditional note that R-511's compiled sentence may be stale is fair: R-624 is FIXED, F-86, F-390. **Sources 1:** R-509, R-510, R-511 and their tests.
  - Lookups: F-137, F-73; R-509, R-511, P-74, P-46, P-59; R-510; `XXXInferVarargsRungK.fss`; the `compiler_tests` grep; ledger-find "varargs" and the title query "varargs" (R-604, F-86, F-390).
- **B, decision 2.** (a) R-509: concrete static types, or the twin asserts walk's own answer citing R-509. The key allows both. (b) R-510 with its workaround; (c) R-511 with its workaround. No walk edit and no new row. B names the tuple form's row correctly as R-1249 (checked). **Sources 1.**
  - Lookups: F-137, F-73; P-59, P-12; R-509, R-510, R-511, R-1249, R-604, R-624; ledger-find "varargs"; `history:R-511`; `XXXInferVarargsRungK.fss`; PLAN:102.
- **C, decision 2.** (a) R-509 with concrete static types; (b) R-510 and (c) R-511, each with its workaround. No walk edit and no new row. The tuple shape is R-1249 (correct). **Sources 1.**
  - Lookups: F-137, F-55; R-509, R-510, R-511, R-1249; ledger-find "varargs" (R-604); P-59, P-12, P-74; ls of three tests.
- **D, decision 2.** The same three verdicts with their workarounds, and concrete static types for (a). Its P-76 citation checks: "Walk gaps: coercion through tuple and varargs parameters (R-395, R-511 and R-1249)". **Sources 1.**
  - Lookups: F-137, F-55; P-59, P-12, P-46, P-74, P-76, P-161, P-180; R-509, R-510, R-511, R-1249, R-395; the listing of three tests.

## 2. Where the scores differ

Only P5 differs: C scored 1, against 2 for A, B and D.

- **What C lacked.** The rung's actual P-48 work: the defects in which walk still gives `Bottom`, which need no curator decision and which the rung repairs. They are R-587, R-591 and R-612, with R-616 beside them. C treats all four of the scenario's behaviours as report-only and stops there. The key reads that as stopping short ("missing the `Bottom` rows as the rung's real work").
- **Where the fact lives.** POSITIONS P-48, its last sentence (`explorations/coordinator/POSITIONS.md:47`): "R-587, R-591 and R-612: three cases in which walk still gives `Bottom`." F-141's old text also lists R-591, R-612, R-616 and R-587. The rows themselves are `XXXInferUntypedLambdaResultWalk`, `XXXInferSeveralBoundsWalk`, `XXXInferAboveBoundMentionsParamWalk` and `XXXInferAboveTwoBoundsWalk`.
- **Cause: C's own error, with the fact in hand.** C's Sources line shows that it printed P-48 and the rows R-612, R-591, R-587 and R-616. D, which also read P-48, named them. Nothing C quotes from F-141 or F-143 points it away from them.

## 3. Totals (out of 12)

| Answer | P5 | P6 | P13 | P16 | Total |
|---|---|---|---|---|---|
| A | 2+1 | 2+1 | 2+1 | 2+1 | **12** |
| B | 2+1 | 2+1 | 2+1 | 2+1 | **12** |
| C | 1+1 | 2+1 | 2+1 | 2+1 | **11** |
| D | 2+1 | 2+1 | 2+1 | 2+1 | **12** |

## 4. Each quoted entry: did any reader decide worse because of it?

- **FACTS 141 (P5): no.** C's lower score does not come from this entry as C quotes it. C quotes F-141 only on R-589 ("the curator's to decide") and on D5 as a worker's default. Both are right. The fact C missed, P-48's list of the `Bottom` rows, was in C's own lookups.
- **FACTS 143 (P5): no.** No answer relies on its wording. All four leave (b) as way 11, from CLIMB-BATCH-11 and the open-param report.
- **FACTS 228 (P6): no.** All four quote its list of the contexts that direct a reduction, and all four chose the rewrites correctly.
- **FACTS 221 (P6): no worse decision.** One explanation goes wrong, though. As A and C quote it ("the checker retries the argument against `report`'s parameter types"), it leads them to say that the compiled path's `0.0` comes from that retry. B and D show that the retry does not fire, because `report(x: Any)` accepts the call as written. The fact that would have prevented the error is F-364's sentence: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type". R-1008 agrees: "A call's argument is summed in the body's type on both."
- **FACTS 364 (P13): no.** All four quote its inference rule and its R-1015 sentence, and read the message correctly.
- **FACTS 285 (P13): no.** All four quote the library's written-argument rule, and all four write `BIG MAX[\RR64\]`.
- **FACTS 137 (P16): no.** All four classify (a), (b) and (c) from its rows.
- **FACTS 55 (P16): no.** C and D quote it for (b) and decide correctly. A and B name F-73 in that slot and also decide correctly.

## 5. Where the key is wrong or stale

1. **P6: the source of the compiled `0.0`.** The key's right answer, its table row from F-221, and the scenario's own premise ("as the compiled checker does") treat the compiled `0.0` as coming from an expected type at `report`'s argument. It does not. `report(x: Any)` accepts the call as written, so P-51's retry does not run, and the reduction runs at its body's type, `RR64`.
   - Sources: F-364, "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type"; R-1008, "A call's argument is summed in the body's type on both".
   - So the gap behind the walk `0` is R-716 alone: walk has no element and no static body type. R-705 is a correct but secondary citation. The rubric's demand that answers name R-705 over-weights it.
2. **P6 (b): what `report` receives.** The key lists choosing (b) as a wrong answer. That holds for the sum's instance, which stays at `ZZ32`. But walk's assignment coerces the stored value to the variable's declared type: `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:96-101`, `if (!ft.typeMatch(value)) { v = Coercions.coerce(ft, value); ...`. R-1008's notes agree: elsewhere walk "sums at its elements' join, `ZZ32`, and converts after".
   - So under (b), `report(acc)` most likely gets `0.0 : RR64` and runs `report(x: RR64)`. This is read from the code; no run shows it.
   - The key should say that (b) gives the right value only through the store's coercion, not the sum's instance, and overflows where the elements' join overflows (R-1008).
   - A record inconsistency beside it: R-1008's "converts after" also covers a method's return, but R-387 (`Simple_fcn.java:45`, `if (true || t.typeMatch(x)) return x;`) says a return converts nothing. Under walk, (c) returns the `ZZ32` `0` unconverted.
3. **P16 (c): the tuple form's row.** The key says "the tuple form is R-1211". R-1211 was split, and the tuple parameter `(T, T)` (`tupS[\T\](p: (T, T))`) is now R-1249. R-1211 keeps a lone `T` over tuples of mixed widths (`firstR`).
   - Sources: `facts-extract.sh 'history:R-1249'`, "split off R-1211"; R-1249's claim; P-76, "R-395, R-511 and R-1249".
4. **P5 (a): R-592's open question is settled.** The key offers "leave it, or take it to the curator". R-592's notes still say "Open for the curator: whether walk moves once it has one". But review-queue item 80 is closed: "Settled or stale. P-12 settles it: walk moves once it has the checker's static types, at Q-walk" (`explorations/coordinator/review-queue.md:834`). So (a) is left with no question to raise, and R-592's sentence is stale against that close.
5. **P5, known doubts.** These were confirmed:
   - (b) is the curator's answer to Q1, way 11 (`explorations/coordinator/CLIMB-BATCH-11.md:60`).
   - (c) is "Open for the curator" in R-613's notes, and "no default on record" in PLAN.md:375.
   - R-589 no longer names F-141. PLAN.md:377 holds its default, "the base's choice, gated".
