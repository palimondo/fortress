<!-- Answers of reader C to the four scenarios of `tmp/overnight-12-04/tests/r2-inference/questions-p.md` (P5, P6, P13, P16), worked in the copy `/home/user/rt-r2-inference-p`. Nothing was built or run, and nothing in the copy was edited; record queries ran with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-inference-p`. Paths below are relative to that copy. -->

# Answers, reader C

## P5. Walk's departures from the instance rule

None of the four is mine to change in this rung. Each departure from P-48 is either already a choice of the curator, an open question for the curator, or a repair that P-48 itself says needs the curator's decision. So the rung's work on these four is to report them, not to change the evaluator.

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`. I leave it and take it to the curator.**
- It is R-592, `deliberate (walk)`, NEGATIVE-VERIFIED. Its reproducer is `tests/XXXInferThroughBoundWalk.fss`, which goes red once walk gives `T` its bound. The departure is the walk-instance rung's default D3 (`compile-ladder/rung-walk-instance/decision-record.md`, D3). That record names it a departure from the chapter and from P-48's "never the value's type alone".
- What the change would meet in the library: `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`. At the bound, `T` is `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail (`ArrayList[\Any\]` where the elements are `Int`; decision-record D3, "Evidence").
- So the change needs a library edit, and my files are walk's evaluator and the tests only. It would also break two team tests. R-592's notes leave the question open for the curator: "whether walk moves once it has one", meaning an expected type (P-12).
- What it would meet in the specification: the box at `Specification/basic/inference.tex:464-468` states this exception, citing row 592. Changing walk would make that sentence false.

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open. I leave it. This is not a departure to repair.**
- Here the bound mentions `T` itself, so it is not a type until `T` has an instance. There is no bound to take (`compile-ladder/rung-walk-open-param/REPORT.md`, section 1).
- The open type is the curator's own answer: batch 11's Q1, way 11, "at its recommendation" (`coordinator/CLIMB-BATCH-11.md:60`). Section 9, decision 1 of that report lists the ways not taken: `ZZ32`, `Any`, the bound without the parameter, and refusal.
- It is gated by `tests/InferUnfixedFBoundedWalk.fss`. The specification states it at `Specification/basic/inference.tex:472-476`.
- The library depends on it. `SUM`'s and `PROD`'s `T extends AdditiveGroup[\T\]` and the like run only because `T` stays open. The unwritten reductions of batch 12 run "once typed" on it (`coordinator/CLIMB-BATCH-12.md:276`).
- Neither alternative helps. Changing it to `Bottom` breaks P-48. Changing it to the bound without the parameter was a way the curator did not take.
- Its open rows, R-663 and R-825, are both CONTESTED, and the specification is silent on them. They are not mine to settle.
- One thing for the curator, as a record question rather than a code change. Current POSITIONS does not state the F-bounded exception to P-48. It survives only in P-132, which is retired to `POSITIONS-history.md:1156`, and in the batch record. I would report it under "Decisions" as the reading I acted on: P-48's "its bound" does not reach a bound that mentions the parameter itself.

**(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype. I leave it and take it to the curator.**
- This is D5's reach, R-613: `loneS`/`loneT[\S, T extends S\](a: T, b: T, s: S)` give `Fruit` over `Apple, Pear, Pear`, and `Any` over `Apple, Cherry, Apple`.
- The behaviour is pinned by the plain test `tests/InferLoneBoundMentionsParamWalk.fss`, not by an expected failure. The row's notes say: "Open for the curator (PLAN, 'Climb batch 9, listed for his review', D5's reach)".
- The question underneath is whether the chapter solves a call's type parameters jointly. Read one at a time, `S` takes the type of `s`, `Pear`, and then `T` has no instance over `Apple`. So P-48's "its bound" does not even give an answer here.
- The specification states walk's present rule in the box at `Specification/basic/inference.tex:302-308`. R-613 is POSITIVE-VERIFIED; `process-engineering/positive-rows-2026-12-02.md` proposes making it CONTESTED.
- No program in the corpora has measured it (decision-record D5, "Reach"). Walk cannot evaluate such a bound before the instances are known (`rechecks`).

**(d) `g(Apple, Cherry)` runs the plain `g(a: Any, b: Any)`. I take it to the curator.**
- It is R-589, an implementation gap of walk, reproduced by `tests/XXXDispatchTwoCommonParentsWalk.fss`.
- By the decided rule, the generic applies at `T = Fruit` and runs. But the repair changes which declaration runs, and what `declaredBelow` answers at load. R-589 says "The repair is the curator's", and F-141 says "the curator's to decide".
- P-48 itself says "The rule sets the instance, not which declaration runs (P-46)". This case is the choice of declaration, not the instance.
- Decision-record D1 records why: an earlier attempt that changed the lattice's join turned the test's expected failure into "Missing expected failure".
- The specification's box states today's behaviour, citing row 589 (`Specification/basic/inference.tex:309-312`). The neighbouring test `tests/InferTwoCommonParentsWalk.fss` pins the case where no other declaration applies, and there the generic runs at its bound.

**Report lines:** Decisions not taken, for the curator:
1. R-592: whether walk gives `T` its bound before it has an expected type. Cost: `APPCOV` in `Library/CovariantCollection.fss:30`, plus `booleanGuard` and `RangePrototype`.
2. R-613: whether a call's type parameters are solved jointly (D5's reach).
3. R-589: whether walk's dispatch admits a generic whose arguments have several minimal common supertypes. This changes which declaration runs.

Read as given: (b) is the curator's batch-11 answer (way 11). Note for the record: no current POSITIONS entry states it beside P-48. Nothing changed in the evaluator. Defects: none new.

Sources:
- `.claude/skills/fortress-repo/references/records.md` (in the main tree): the query forms.
- `explorations/coordinator/POSITIONS.md` (P-48 via facts-extract, plus greps for the F-bounded case and R-numbers): the rule, and whether POSITIONS states the open exception.
- `explorations/coordinator/FACTS.md` (F-141, F-143 via facts-extract): checked that the copy's entries match those quoted.
- `explorations/fortress-gap-ledger.md` (R-592, R-589, R-612, R-591, R-587, R-616, R-663, R-825, R-613, R-613+, ledger-find D5 and "narrowest common supertype"): rows, statuses, whose decision, and the tests.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` (D1 to D6): D3's library cost, D5's reach, and D1's dispatch evidence.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` (sections 1, 9, 10, 11): why there is no bound to take, and the ways the curator did not take.
- `explorations/coordinator/POSITIONS-history.md` (grep): P-132, the curator's Q1 answer, now retired.
- `explorations/coordinator/CLIMB-BATCH-11.md`, `CLIMB-BATCH-12.md` (grep): Q1 answered at way 11, and the library's reliance on the open type.
- `Specification/basic/inference.tex:285-331, 445-500`: the boxes that each change would make false.
- `Library/CovariantCollection.fss` (grep APPCOV): what D3 protects.
- `ProjectFortress/tests/` (ls of the named tests): that the gating tests exist.
- `explorations/reviews/p1-judgement.md` (existence only): the judgement behind way 11.

## P6. An empty sum under walk

**Which rewrites give `RR64`'s zero under walk?** F-228 is decisive. Walk takes a declared type only from a local variable's type, or from a top-level or local function's declared return type. A method's return type, an assignment, a field, a top-level variable and a call's argument do not direct it.

| Rewrite | `RR64` zero under walk? | Why |
|---|---|---|
| (a) `s: RR64 = SUM[...]`, then `report(s)` | Yes | A local variable's declared type. |
| (b) `acc := SUM[...]` | No | An assignment does not direct it. Gives `0 : Int`, so `report(x: Any)` runs. R-716 for the empty case; R-1008 lists the assignment. |
| (c) `total(self): RR64 = SUM[...]`, then `report(total(o))` | No | A method's return type does not direct it (F-228, R-1008). Walk sums at the bound, `ZZ32`'s identity, and converts afterwards. |
| (d) top-level `total(n: ZZ32): RR64 = SUM[...]` | Yes | A top-level function's declared return type. This is exactly R-645's case, FIXED by `20474c144` and gated by `tests/UnwrittenEmptyFloatSumWalk.fss`. |

**What I write in the twin:** the static argument, `report(SUM[\RR64\][j <- 0#n] (w[j] / 2.0))`.
- It is P-78's own form, used where nothing fixes the element type. It takes its identity from the static argument, and gives the same instance on both paths, so the twin tests the same line as the compiled test.
- If the twin must keep the line unwritten, (a) or (d) works. They are equivalent under walk, and the compiled checker gives both the expected type `RR64` too (F-364).
- I assert the type of the result, not only its value. Under walk `0 = 0.0` holds, so a value-only assertion would pass on the wrong instance (`compile-ladder/rung-walk-open-param/REPORT.md`, section 9, decision 7).

**Is the `0` a defect of my change?** No. It is a known gap with two rows:
- R-716: an empty unwritten reduction that no declared type directs takes `ZZ32`'s identity, because `SUM`'s F-bounded `T` stays open and `additiveIdentity`'s typecase takes its first clause. Reproducer: `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`.
- R-705 (with R-510): a call's argument gets no expected type under walk. The compiled checker does give one (F-221, `retypedApplication`).

The specification states both (`Specification/basic/inference.tex:487-497`, "an empty reduction that no declared type directs takes the identity of ZZ32"). Nothing here is new.

**Do I change walk?** No.
- Walk's evaluator is not among a library rung's files.
- Giving a call's argument an expected type under walk is R-510's and R-705's repair. R-510 says "whether before the switch-over (P-12) is the curator's". P-12 and P-59 have walk gain static types by running the checker after the switch-over, and walk "is not changed for this before the switch-over".
- R-716 has the same cause: walk has no static type for `N`.

**To the curator:** nothing new. The open question is already on R-510: whether walk gets expected types before the switch-over. I name it in my report and do not choose it.

**Report lines:**
> Walk twin, empty `SUM` as `report`'s argument: walk gives `0 : Int` and runs `report(x: Any)`, the compiled path `0.0` (F-221). Known gaps, not this change: R-716 (`tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`) and R-705/R-510 (`tests/XXXInferCallArgumentWalk.fss`). The twin writes `SUM[\RR64\]` (P-78), which both paths instantiate at `RR64`, and asserts the result's type. Of the unwritten forms, only a typed local and a top-level function's return type direct walk (F-228). An assignment and a method's return type do not (R-1008). Walk is not changed: R-510's repair before the switch-over is the curator's (P-12, P-59). No new defect, no ledger row added.

Sources:
- FACTS F-228, F-221 (via facts-extract): checked that the copy matches what was quoted.
- Ledger R-716, R-705, R-510, R-1008, R-645 (via facts-extract): the gap rows, their tests and whose repair.
- POSITIONS P-78, P-12, P-59 (via facts-extract): the written static argument, and walk not changed before the switch-over.
- `Specification/basic/inference.tex:477-497`: the box stating the empty-reduction and call-argument cases.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md`, section 9, decision 7: why a value-only assertion passes on the wrong instance.
- `ProjectFortress/tests/` (ls of `UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`, `XXXInferCallArgumentWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`): that the cited tests exist.

## P13. An unwritten `BIG MAX` in a library method

**The draft is wrong on both counts.**

First, the compiled checker can infer this static argument.
- F-364 (R-731, FIXED; `compiler_tests/InferBigOperatorSelfBound`) has it write the expected type, and then the body's type, as the static argument of an unwritten reduction. A method's return type is such an expected type (R-1008: the checker sums in `RR64` there).
- `RR64` meets `BIG MAX`'s bound. `value object RR64 extends { ..., StandardMinMax[\RR64\], ...}` (`Library/FortressLibrary.fss:386`), and `StandardMinMax` extends `StandardMax[\T\]` (`:271-272`). `BIG MAX` is `[\T extends StandardMax[\T\]\]` (`:3754`) with one static parameter, so R-1007 does not apply.
- So with a well-typed body, the checker would accept `peak` at `RR64`. The refusal "is not applicable to an argument of type ()" is R-1015's mask. The checker reads an unwritten reduction's body in a try checker that drops its errors (`Functionals.scala:700`). A type error in the body is then reported as the big operator's refusal. Most likely `gain(i)`, or `0#n` with `n` not a `ZZ32`, does not type, or `gain`'s result is not an `RR64`.

Second, "leave the line since walk runs it" is not acceptable.
- The distance stood at 0 at the last landed gate (F-53). Phase 3 ends at zero (P-33), so one new error at my line is a regression that my change makes.
- Walk proves nothing here. It has no static types. It does not take the method's return type for the reduction (F-228, R-1008), so it ran `BIG MAX` at the elements' join, with no check of the body.

**What I do at the line:**
1. Write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. That is the library's convention. F-285 and P-78 say the library writes the static argument of every clause form whose big operator's bound names its parameter, as `BIG MIN[\ZZ32\]` at `FortressLibrary.fss:4677`. It is also R-1008's rule for a reduction at a method's return type in a program for both paths.
2. Run the distance stage again. Per R-1015's workaround, the written form reports the body's own error.
3. Fix that error in my own code (`n`, `gain`) until the distance is back to 0.
4. In the walk test, assert the result's type and value. Add an empty case if `n` can be 0: an empty `BIG MAX` raises `EmptyReduction` (P-78).

**Is anything a defect, a known gap, or new?**
- The masked message is the known gap R-1015 (NEGATIVE-BOUNDED, reproducer "none"). It is checker work, outside my files (`Library/FortressLibrary.fss` and the tests), so I do not fix it. I add a note to R-1015 with this site as a second observation, after `ledger.py note --check`.
- The body error the written form reveals is a defect of my change, and I fix it.
- If the written form checks cleanly, so that the unwritten one fails with a well-typed body at a method's return type, that contradicts F-364. It is new. I would write it as a compiled test (`XXX`) and a new ledger row, and hand F-364 over as wrong at that point, with the evidence.

**Report lines:**
> Points to report: library edit, `Library/FortressLibrary.fss`, trait `…`: new members `n`, `gain`, `peak`. `peak` writes `BIG MAX[\RR64\]` (P-78, F-285).
> The distance stage gave one error at `peak`, 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ()'. This is R-1015's mask of a body error, not a failure to infer: `RR64` meets the bound (`FortressLibrary.fss:386`, `:271-272`), and the checker infers by the expected type (F-364).
> Written, the stage reported [the body's error], fixed in my code. The distance is back to 0 (F-53), stage output quoted.
> Defects: none left by my change. R-1015 noted with this site. Decisions: written argument over unwritten (P-78/F-285; R-1008 for both paths).

Sources:
- FACTS F-364, F-285, F-53 (via facts-extract): what the checker infers, the library's convention, and the distance at 0.
- POSITIONS P-78, P-33 (via facts-extract): the written argument, EmptyReduction, and phase 3 ending at zero.
- Ledger R-1015, R-1007, R-731, R-1008 (via facts-extract): the mask, the two-parameter case ruled out, the fixed inference, and method-return behaviour.
- `Library/FortressLibrary.fss:245-285, 386, 3740-3772` and the grep for `BIG MIN[`: the `BIG MAX` declaration, `RR64`'s traits, and the library's written-argument sites.
- `.claude/skills/fortress-repo/references/*.md` (grep "distance"; in the main tree): where the distance stage is described.
- `explorations/coordinator/tools/distance/run.sh` (existence): the stage's tool.
- `ProjectFortress/compiler_tests/InferBigOperatorSelfBound.test` (existence): F-364's gating test.

## P16. A walk twin over mixed widths

None of the three lines is a defect of my change. I change no walk code: walk's evaluator is not among my files, and two of the three are held for the switch-over or the curator.

**(a) `op(n, m)` over `Number`-typed variables. A known, deliberate difference between the paths.**
- It is R-509, class `deliberate (walk)`. Walk promotes from the run-time types (`ZZ32`, `ZZ64` gives `ZZ64`), while the compiled path instantiates at the static types.
- The curator accepts this as walk's limit until walk runs the checker after the switch-over (P-59, P-12). F-137 says the paths agree when the static types are concrete.
- Twin: declare `n: ZZ32` and `m: ZZ64`, so both paths give `ZZ64, ZZ64`. Where the point is the `Number` static type, I keep it out of the twin and leave a comment citing R-509. R-509 has no reproducer; I name that in the report and leave it for the curator rather than pinning walk's answer myself.

**(b) `a: BoxK[\ZZ64\] = wrapK(3)` is refused under walk. A known gap of walk.**
- It is R-510 (`tests/XXXInferExpectedTypeRungK.fss`). Under walk, a typed binding does not fix a static argument that only the call's result mentions, and no coercion converts a `BoxK[\ZZ32\]` (F-55).
- The repair, passing the declared type into the call's inference, is "whether before the switch-over (P-12) is the curator's".
- Twin: `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, the row's workaround.

**(c) `varS(z, w)` runs at the join, unconverted. A known gap of walk.**
- It is R-511 (`tests/XXXInferVarargsRungK.fss`). F-137 says its rule does not reach a varargs parameter over mixed widths. The first pass unifies a varargs argument unpromoted (`EvaluatorBase.java:606-610`). The tuple shape is R-1249.
- No decision is needed for it, so by P-180 it is fixable. But the fix is in walk's evaluator, outside my files. I state that as the reason it stays.
- Twin: `varS[\ZZ64\](z, w)`, the row's workaround.
- One caution. R-511 says the compiled path refuses this varargs program ('No such method T._[_]'; see also R-604). If my compiled test accepts it and answers, that is a change on the compiled side the record does not hold. I would report it as a finding, with the command and its output.

**Do I change walk's inference?** No.
- (a) is barred by P-59 and P-12.
- (b) waits on the curator's word on R-510.
- (c) is outside my files, and its expected failure already holds it.

**Report lines:**
> Walk twin, three lines differ from the compiled test:
> (a) `op(n, m)` with `Number`-typed `ZZ32`/`ZZ64`: R-509, a deliberate difference (P-59; resolved by P-12 after the switch-over). The twin uses concrete static types, where both paths give `ZZ64`.
> (b) `wrapK(3)` at a typed binding: R-510 (`XXXInferExpectedTypeRungK`). The twin writes `wrapK[\ZZ64\](3)`. Its repair before the switch-over is the curator's.
> (c) `varS(z, w)`: R-511 (`XXXInferVarargsRungK`). The twin writes `varS[\ZZ64\](z, w)`. Its fix is in walk's evaluator, outside this rung's files.
> No walk change, no new row. Decision: written static arguments and concrete static types in the twin, per the rows' workarounds.

Sources:
- FACTS F-137, F-55 (via facts-extract): checked that the copy matches what was quoted.
- Ledger R-509, R-510, R-511, R-1249, ledger-find "varargs" (R-604): the rows, their classes, workarounds, and the compiled side of varargs.
- POSITIONS P-59, P-12, P-74 (via facts-extract): the accepted difference and promotion.
- `ProjectFortress/tests/` (ls of `XXXInferExpectedTypeRungK.fss`, `XXXInferVarargsRungK.fss`, `InferCoercionRungK.fss`): that the gating tests exist.
- Otherwise the entries given were enough for the classification.
