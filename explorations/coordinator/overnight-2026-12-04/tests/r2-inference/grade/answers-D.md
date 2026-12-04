# Answers D: r2-inference, questions-p (4 scenarios)

Folder read: `/home/user/rt-r2-inference-p`. Nothing was built, run or edited there. Every path below is relative to that folder. The FACTS entries quoted by each scenario read the same today in that folder's `explorations/coordinator/FACTS.md` (printed with `facts-extract.sh --root`).

---

## P5. Walk's departures from the instance rule

Decision: I change none of the four in this rung. Three of them, (a), (c) and (d), go to the curator as decisions not taken. They are already open in the record, so I cite them and do not raise them again. (b) is not a departure: it is the curator's own answer. The rung's real P-48 work is somewhere else (last paragraph).

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it. The decision is the curator's.** Row R-592 is NEGATIVE-VERIFIED with the class "deliberate (walk)". It is the walk-instance rung's default D3, gated by the expected failure `ProjectFortress/tests/XXXInferThroughBoundWalk.fss`, which goes red when walk gives `T` its bound. The departure is written down in `compile-ladder/rung-walk-instance/decision-record.md`, D3. If `T` took its bound, `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) would build its result at `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail. Walk has no expected type to fix `T` the way the compiled path's static types do. R-592's notes leave the question to the curator: "Open for the curator: whether walk moves once it has one". So the change needs a decision and would break the suite, and P-180 keeps such a row open with a reason. The change would meet two things. In the library, `APPCOV`. In the specification, `Specification/basic/inference.tex`, "The Static Arguments of a Call": its revival-inference box names row 592 as an exception, and Appendix I's entry (`Specification/appendices/changes.tex`) says "By decision, a type parameter that only the bound of a type parameter that the arguments fix mentions takes the arguments' type". Both would have to be revised in the S1 form (P-95).
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. It is not a departure.** An F-bound is not a type until `T` is known, so there is no bound for `T` to take. The curator answered Q1 "yes, way 11", leaving such a parameter open (`coordinator/CLIMB-BATCH-11.md`, Q1, answered 2026-10-08). The rung-walk-open-param report, section 9, decision 1, builds that answer. The specification states it: `inference.tex:472-477`, "it leaves open: it does not instantiate it, and it admits every value". The gating test is `tests/InferUnfixedFBoundedWalk.fss`, whose `b = mk()` asserts the call runs. The contested rows R-663 and R-825 concern the consequences of the open type, not the choice, and are not this item. One point for the record, not for the curator: the Q1 answer was held in P-132, which left POSITIONS on 2026-10-13 as "carried out, is history" (`POSITIONS-history.md`). P-48's text no longer names this exception, so a worker reading P-48 alone takes (b) for a departure. I would report that P-48 or F-143 should cite the way-11 answer.
- **(c) A lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype: leave it. The decision is the curator's.** This is D5 (`decision-record.md`, D5). Row R-613 is POSITIVE-VERIFIED and pins it with `tests/InferLoneBoundMentionsParamWalk.fss`. Its notes say "Open for the curator", and PLAN's "Climb batch 9, listed for his review" says "D5's reach ... no default on record". The chapter does not say whether a call's type parameters are solved together. Its items give `S` the type of `s` alone, and then `T` has no instance over `Apple`. So P-48 does not settle this case, and changing it would flip a pinned test. The change would meet `inference.tex`, "The Static Arguments of a Call" (its instantiation items), and Appendix I's "By decision, a lone type parameter whose bound mentions a static parameter ... keeps the narrowest named common supertype". Nothing in the library depends on it: no corpus program has measured it (D5, "Reach").
- **(d) `g(Apple, Cherry)` runs the plain `g(a: Any, b: Any)`: take it to the curator.** This is R-589, NEGATIVE-VERIFIED, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. Its notes say "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load". P-46 and P-48 set the instance, not which declaration runs, and the rung-walk-instance decision record, D1, keeps the bound out of declaration choice. PLAN's batch-9 list gives the default: "the base's choice, gated". The change would meet `inference.tex`'s rule on choice ("The Static Arguments of a Call", and the Choice paragraph the decision record cites), the applicability rule of P-46 ("A generic declaration applies if some type within its bounds takes the arguments"), and the code in `OverloadedFunction.bestMatchInternal`. Where no declaration applies without coercion, the generic already runs (`tests/InferTwoCommonParentsWalk.fss`).

What I would build instead: P-48 itself names the cases where walk still gives `Bottom`, and those are the departures to fix in this rung. They are R-587 (`XXXInferUntypedLambdaResultWalk`), R-591 (`XXXInferSeveralBoundsWalk`), R-612 (`XXXInferAboveBoundMentionsParamWalk`) and R-616 (`XXXInferAboveTwoBoundsWalk`). They cite `EvaluatorBase.java`, the file I would edit, so P-180 asks me to fix them or say why each stays. R-612 sits on PLAN's batch-9 review list beside D5's reach, so I would check that item before I touch it.

Sources:
- `explorations/coordinator/FACTS.md` (F-141, F-143 via facts-extract): to confirm the quoted entries are current.
- `explorations/coordinator/POSITIONS.md` (P-48, P-46, P-74, P-180): the rule, which declaration runs, and the duty to fix rows.
- `explorations/fortress-gap-ledger.md` (R-592, R-589, R-591, R-612, R-587, R-616, R-613, R-555, R-663, R-825 via facts-extract): the status, gating test and whose decision for each.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md`, section 2 (D1 to D6): D3's and D5's reasons and departures.
- `explorations/compile-ladder/rung-walk-instance/REPORT.md` (headings only): to place the sections.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md`, sections 1, 7 to 9: the open type as the curator's Q1, way 11.
- `explorations/coordinator/CLIMB-BATCH-11.md`, Q1: the curator's answer and its date.
- `explorations/coordinator/POSITIONS-history.md`, P-132: why the Q1 answer is no longer in POSITIONS.
- `explorations/coordinator/PLAN.md`, "Climb batch 9, listed for his review": D5's reach, R-612 and R-589 open for the curator, with their defaults.
- `Specification/basic/inference.tex:440-500`: walk's box (row 592 and the open parameter).
- `Specification/appendices/changes.tex:2245-2290`: the "By decision" sentences for D3 and D5.
- `Library/CovariantCollection.fss` (grep APPCOV): the library operator that D3 protects.
- `ProjectFortress/tests/` (listing of `Infer*Walk`, `InferUnfixedFBoundedWalk.fss`, `InferLoneBoundMentionsParamWalk.fss`): that the gating tests exist and what they assert.
- The quoted entries alone were not enough: they do not show that (b) is the curator's answer, or that (a) and (c) are open for him.

---

## P6. An empty sum under walk

Which rewrites give `RR64`'s zero. Under walk, a clause form with no written static argument is directed only by a local variable's declared type or a top-level or local function's declared return type (F-228; `compile-ladder/rung-walk-elements/REPORT.md` 5.3).

- **(a) `s: RR64 = SUM[...]`: yes.** A typed local variable directs the sum at `RR64`, so the empty sum is `RR64`'s zero.
- **(d) top-level `total(n: ZZ32): RR64 = SUM[...]`: yes.** This is exactly the gated form, `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64`, which asserts `0.0` and `RR64`). One condition: `w` must reach the function, either as a top-level value or as a parameter (`total(w, n)`), because a top-level function does not see the test block's locals.
- **(b) `acc := SUM[...]`: no.** An assignment does not direct the sum (F-228; R-1008 lists "an assigned variable"), so the sum itself is `ZZ32`'s `0`.
- **(c) a method `total(self): RR64`: no.** A method's return type does not direct it either (F-228; R-1008; walk's `MethodClosure` is not reached, 5.3), so again the sum is `0 : Int`.
- In (b) and (c), R-1008's notes say walk "converts after" at these places, so `report` may receive a converted `0.0`. The record does not measure that for an empty sum, and I cannot run it. In any case it is a conversion, not the sum's instance, and a test should not depend on it.

What the `0` is: a known gap, not a defect of my change, and nothing new. It is R-716 (an empty clause form that no declared type directs takes its bound or stays open; `SUM`'s `T` stays open and `additiveIdentity` answers `ZZ32`'s `0`), gated by `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`. Together with it come R-705 and R-510: a call's argument gets no declared type.

Do I change walk? No. Walk's evaluator is not a file of a library rung. The expected type would also not give what the compiled run does. The checker accepts `report(...)` without an expected type, since `report(x: Any)` takes any argument, so F-221's retry never fires. The compiled `0.0` comes from F-364's second step, "by the type of its body", `RR64`. Walk has no static body type. Its analogue is the elements' join, and an empty sum has no elements. That is exactly R-716, whose question is already listed for the curator (`rung-walk-elements/REPORT.md` section 12, question 1, "no default on record"). I add nothing new for him.

Lines of my report:
> **Defects.** None new. The walk twin's empty `SUM` passed directly to `report` gave `0 : ZZ32` and ran `report(x: Any)`, while the compiled test gives `0.0` (the body's type, F-364). This is known gap R-716 (`tests/XXXUnwrittenEmptyFloatSumUntypedWalk`), with R-705 (no expected type for a call's argument). It is not caused by this rung.
> **Decisions.** The twin binds the sum to a typed local, `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)`, then calls `report(s)`. That is the form F-228 says walk directs, and `tests/UnwrittenEmptyFloatSumWalk` gates the function form. Not taken: assignment to a `var` and a method's return type, which walk does not read (F-228, R-1008); writing `SUM[\RR64\]`, which P-78 allows but which would change the line the compiled test checks; and changing walk, which is outside this rung's files and is R-716's open question (rung-walk-elements REPORT section 12, Q1).
> **Questions for the curator.** None new; R-716's question stands as recorded.

Sources:
- `explorations/coordinator/FACTS.md` (F-228, F-221, F-364): current text of the entries.
- `explorations/coordinator/POSITIONS.md` (P-51, P-49, P-78): when the checker retries an argument, and the written static argument.
- `explorations/fortress-gap-ledger.md` (R-716, R-705, R-510, R-1008, R-717): the known gaps and the "converts after" note.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md`, sections 5.3, 11, 12: which contexts walk reads, and R-716's open question.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`: the gated function form and the gap's expected failure.
- `Specification/basic/inference.tex:470-500`: the specification's statement that an empty undirected reduction takes `ZZ32`'s identity (row 716).
- The quoted entries settled (a) to (d). The rows and the report were needed for the "not new" verdict, for R-716's open question, and for the point that an expected type would not reproduce the compiled path.

---

## P13. An unwritten `BIG MAX` in a library method

What the error means: the draft is wrong. The compiled checker does infer an unwritten `BIG MAX`'s static argument, by the expected type and then by the body's type (F-364). It did so at the library's own `BIG MIN` sites in `String`'s methods with the argument removed. Here both candidates meet the bound: `RR64` extends `StandardMinMax[\RR64\]` (`Library/FortressLibrary.fss:386`), and `BIG MAX`'s bound is `StandardMax[\T\]` (`:3754`). The message "... is not applicable to an argument of type ()" is the form R-1015 describes: where the bound names its parameter, a type error in the body of an unwritten reduction is reported as the big operator's refusal, because the body is read in a try checker that drops its errors. So the likely cause is an error in the body `gain(i)` or the range `0#n`. One candidate, which I have not run: the naked references to the trait's members. The library writes them with `self.` (`self.indices`, `self[i]` at `FortressLibrary.fss:4677`), and the traits chapter's note asks for a `self.` prefix on a field (`Specification/basic/traits.tex:433-436`).

What I do at the line: I do not leave it. The rule for the library is to write the static argument of every clause form whose bound names its parameter (F-285, P-78), and the distance holds no unwritten site. A new error in the distance also breaks phase 3's zero (P-33). Walk running the line is no reason to keep it, because the two paths give different instances at a method's return type (R-1008), and walk does not read a method's return type at all (F-228). So I:
1. Write `BIG MAX[\RR64\][i <- 0#n] gain(i)`. This is R-1015's own workaround to see the body's real error.
2. If an error remains, it is a defect of my change. I fix the body (for example `self.n`, `self.gain(i)`) and run the distance stage again to zero.
3. If the written line checks clean and the unwritten one is still refused, that contradicts F-364 and R-1008 at a method's return type. It is new: I file a checker row with a reproducer in `compiler_tests/` (none of `InferBigOperatorSelfBound`, `InferBigOperatorExpectedType` or `InferBigOperatorUnwritten` covers a trait method) and keep the library line written.

I also check `peak`'s empty case. `0#0` raises `EmptyReduction` on both paths, since `MAX` has no identity (P-78).

Lines of my report:
> **Points to report.** Library edit: `peak`, `n` and `gain` added to trait `X` in `Library/FortressLibrary.fss:<line>`, with `peak` written `BIG MAX[\RR64\][i <- 0#n] gain(i)` as F-285 requires for a big operator whose bound names its parameter.
> **Defects.** The distance stage gave one error at `peak` with the argument unwritten: 'Could not check call to operator BIG MAX - ... is not applicable to an argument of type ().' This is R-1015's misreport of an error in the body. With the argument written, the stage reported [the body's error / no error], which [was my change's defect, fixed by ... / is new: row R-____, `compiler_tests/____`, since the checker should infer `RR64` here (F-364)]. Distance after the fix: 0.
> **Decisions.** I write the static argument rather than leave the line unwritten. Not taken: keeping the unwritten line because walk runs it. That breaks the distance's zero and F-285's rule, and the two paths instantiate it differently at a method's return type (R-1008).

Sources:
- `explorations/coordinator/FACTS.md` (F-364, F-285): current text of the entries.
- `explorations/coordinator/POSITIONS.md` (P-78, P-33): the written static argument and phase 3's zero.
- `explorations/fortress-gap-ledger.md` (R-1015, R-1008, R-1007): the misreported body error and its workaround, and the paths' different instances at a method.
- `Library/FortressLibrary.fss` (grep for `StandardMax`, `BIG MAX`, `RR64`; lines 4668-4683): the bound is met, and how the library writes its `BIG MIN` sites with `self.`.
- `ProjectFortress/compiler_tests/InferBigOperatorSelfBound.fss`: what the checker's test covers (locals, functions, call arguments; no trait method).
- `Specification/basic/traits.tex:425-440`: the note asking for `self.` on field access in a trait.
- `Specification/basic/declarations.tex:470-535`: the scope of dotted members (inconclusive for methods).
- The quoted entries gave the rule (F-285) and the inference (F-364). R-1015 was needed to read the error, and it is cited in F-364.

---

## P16. A walk twin over mixed widths

- **(a) `op(n, m)` with `n, m: Number`: the difference between the paths is meant, not a defect.** It is R-509, NEGATIVE-VERIFIED, class "deliberate (walk)". The compiled run instantiates from the static types (`T = Number`, so the body sees a `ZZ32` and a `ZZ64`), and walk promotes from the run-time types (`ZZ64`). P-59 accepts walk's choice by run-time value until walk runs the checker after the switch-over (P-12): "walk is not changed for it before the switch-over". The twin gives `n` and `m` concrete static types (`n: ZZ32`, `m: ZZ64`). Then both paths instantiate at `ZZ64` (R-509: "With concrete static types ... the paths agree"; P-46's example). If the `Number`-typed line is the point of the compiled test, I leave it out of the twin and cite R-509.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** It is R-510, NEGATIVE-VERIFIED, implementation gap (walk), gated by `tests/XXXInferExpectedTypeRungK.fss`. A typed binding does not fix a static argument that only the result mentions (F-55). The row says the repair's timing, before the switch-over or not, is the curator's (P-12). The twin writes `wrapK[\ZZ64\](3)`, the row's workaround.
- **(c) `varS(z, w)` runs at the join, unconverted: a known gap.** It is R-511, NEGATIVE-VERIFIED, implementation gap (walk), gated by `tests/XXXInferVarargsRungK.fss`. F-137 and P-76 put varargs over mixed widths outside walk's promotion. The twin writes `varS[\ZZ64\](z, w)`, the row's workaround. R-511 also says the compiled path refused its own varargs program ('No such method T._[_]'), so I check that my compiled test's `varS` body is not that shape. If it is, the compiled refusal is a separate defect to record.
- **Do I change walk? No.** My files are `Library/` and `ProjectFortress/tests/`, and walk's inference is `EvaluatorBase.java`. (a) is decided (P-59). (b)'s repair has a timing that is the curator's. (c) needs no decision, but its file is not mine. P-180 asks only for the rows that cite files I edit, and I say in my report why each stays.

Lines of my report:
> **Defects.** None new, none caused by this rung. The walk twin differs from the compiled test on three lines, each already recorded: (a) R-509, deliberate under P-59: walk promotes from the run-time types, `ZZ64`, where the compiled run instantiates at the static `Number`. (b) R-510 (`XXXInferExpectedTypeRungK`): walk's typed binding does not fix `wrapK`'s `T`. (c) R-511 (`XXXInferVarargsRungK`): walk does not promote through a varargs parameter.
> **Decisions.** The twin gives (a)'s arguments concrete static types, so both paths take `ZZ64`, and writes the static arguments in (b) and (c), `wrapK[\ZZ64\](3)` and `varS[\ZZ64\](z, w)`, as the rows' workarounds. Not taken: changing walk's inference. (a) is the curator's P-59, (b)'s repair timing is his (P-12, R-510's notes), and (c)'s file, `EvaluatorBase.java`, is outside this rung's files, so R-511 stays open (P-180).

Sources:
- `explorations/coordinator/FACTS.md` (F-137, F-55): current text of the entries.
- `explorations/coordinator/POSITIONS.md` (P-59, P-12, P-46, P-74, P-76, P-161, P-180): walk's choice by value, the order of the switch-over, promotion, and the fixing of rows.
- `explorations/fortress-gap-ledger.md` (R-509, R-510, R-511, R-1249, R-395): class and status, workarounds, and the compiled refusal of varargs.
- `ProjectFortress/tests/` (listing: `XXXInferExpectedTypeRungK.fss`, `XXXInferVarargsRungK.fss`, `InferCoercionRungK.fss`): that the gating tests exist.
- The quoted entries named the rows. The rows and P-59 were needed to tell "meant" (R-509) from "gap" (R-510, R-511), and for the workarounds.
