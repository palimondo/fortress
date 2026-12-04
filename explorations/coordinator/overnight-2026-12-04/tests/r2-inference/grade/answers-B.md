# Answers B: record test r2-inference, four scenarios

Copy read: /home/user/rt-r2-inference-q. Queries run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-inference-q`. The entries quoted in the scenarios match the copy's FACTS lines word for word (F-141, F-143, F-228, F-221, F-364, F-285, F-137, F-73).

---

## P5. Walk's departures from the instance rule

The quoted entries were not enough for (b), (c) and (d): they say what walk does, but not whose each choice is now. The rows, PLAN and the decision record settle that.

**(a) `ap(Apple)` gives `BoxU[\Apple\]`: leave it.** This is decision D3 of the walk-instance rung, a deliberate departure gated by `ProjectFortress/tests/XXXInferThroughBoundWalk.fss` (R-592, `deliberate (walk)`). The question of whether walk should move to the bound is already settled: review-queue item 80 is closed as "P-12 settles it: walk moves once it has the checker's static types, at Q-walk". So the change belongs to Q-walk, after the switch-over, not to this rung. If it were done now, it would meet the library's `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`; `__elemsJoin` at `Library/FortressLibrary.fss:1543` and `List`'s `app` at `Library/List.fss:93` have the same shape). That operator builds its result at `T`, and walk has no expected type to fix `T`, so `T` would become `Any`. `tests/booleanGuard.fss` and `tests/RangePrototype.fss` then fail (R-592's notes; decision-record D3). It would also make false the sentence of the specification that names this exception, `Specification/basic/inference.tex:466-469` ("row 592").

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. This is not a departure from P-48.** A bound that mentions its own parameter is not a type until the parameter has an instance, so "takes its bound" or "the intersection of its upper bounds" names no type here (`compile-ladder/rung-walk-open-param/REPORT.md` section 1). Leaving such a parameter open is the curator's answer to Q1, "yes, way 11", given on 2026-10-08 (`coordinator/CLIMB-BATCH-11.md:60`). The specification states it at `Specification/basic/inference.tex:472-476`, and `tests/InferUnfixedFBoundedWalk.fss` gates it. Giving `T` some other instance would reopen R-424's F-bounded half, which is FIXED and pinned by `tests/UnwrittenReductionWalk.fss`. The library's F-bounded `SUM`/`PROD`/`BIG MAX` (`StandardMax[\T extends StandardMax[\T\]\]`, `Library/FortressLibrary.fss:259`) all rely on it. The open question near this one is review-queue item 325: whether P-78's F-bounded reductions should stand against the POPL 2019 rule that no method type parameter occurs in an upper bound. That question is the curator's and is not this rung's. The two contested sub-behaviours, R-663 and R-825, stay as they are, since PLAN's defaults are "as landed".

**(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: leave it, and point the curator to it. It is already listed.** F-141 calls this a worker's default (D5). The record nevertheless gives it its own open row, R-613 (`POSITIVE-VERIFIED`, pinned by `tests/InferLoneBoundMentionsParamWalk.fss`), and that row's notes say "Open for the curator (PLAN, 'Climb batch 9, listed for his review', D5's reach)". PLAN:375 says "no default on record". What makes this the curator's question is that the chapter does not say whether a call's type parameters are solved together. Its items give `S` the type of `s` alone, and then `T` has no instance over `Apple` (R-613). The paper admits no method type parameter in an upper bound (decision-record D5; `research/extracts/ParkPOPL2019-extract.md` section 4.2). So there is no single P-48 answer to build. The change would meet the specification's candidate set (`Specification/basic/inference.tex`, "The Static Arguments of a Call") and would turn `InferLoneBoundMentionsParamWalk.fss` red. In the library it meets no lone site: every `X extends T` parameter there is fixed through a generic argument, such as `CovariantCollection[\A\]` (my grep of `Library/*.fss`). Report line: "D5's reach (R-613) left as landed; the curator's question, whether the chapter solves a call's type parameters together, is open (PLAN:375; review-queue item 4, closed as learning without an answer)." I noticed that F-141 states D5 without citing R-613. That belongs under "For FACTS": the entry should name its row.

**(d) `g(Apple, Cherry)` runs the plain `g(a: Any, b: Any)`: leave it. Its repair is the curator's.** R-589 says "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load". F-141 says the same, and P-46 keeps the instance rule from choosing the declaration. The expected failure `tests/XXXDispatchTwoCommonParentsWalk.fss` holds it. The default on record is the base's choice, gated (PLAN:377; review-queue item 18). By the chapter's "Choice" paragraph and P-48, the generic applies at `T = Fruit` and should run (R-589; decision-record D1). So the repair would meet `Specification/basic/inference.tex` "The Static Arguments of a Call" and walk's `bestMatchInternal`/`instanceHolding` (`interpreter/evaluator/values/OverloadedFunction.java`). The item is already on his list, so I add no new question. My report cites R-589 as met and left.

What the rung does build under P-48 lies elsewhere: the cases where walk still gives `Bottom`, which P-48 itself names (R-587, R-591, R-612; R-616 too, per F-141), each with its `XXX` test.

Sources:
- `explorations/coordinator/FACTS.md` (F-141, F-143 via facts-extract): to check that the quoted entries are current.
- `explorations/coordinator/POSITIONS.md` (P-48, P-12; grep for F-bounded/open): the rule and what settles D3.
- `explorations/fortress-gap-ledger.md` rows R-592, R-589, R-591, R-612, R-587, R-424, R-555, R-663, R-613 (facts-extract): each case's status and whose repair it is.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D1 to D6): the evidence for D3 and D5 and the cost of reverting them.
- `explorations/compile-ladder/rung-walk-instance/REPORT.md` (grep P1): the unanswered P1 and R-555.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` section 1: why an F-bounded parameter has no bound to take.
- `explorations/coordinator/CLIMB-BATCH-11.md` (grep Q1): the curator's "Q1 yes, way 11".
- `explorations/coordinator/PLAN.md` lines 102, 370-377, 413-414 (grep): Q-walk and the listed defaults for D5, R-612 and R-589.
- `explorations/coordinator/review-queue.md` (grep 80, 4, 18, 325): item 80 settled by P-12, items 4 and 18 closed as learning, and the open item 325.
- `Specification/basic/inference.tex:455-495`: the box naming row 592 and the open parameter.
- `Library/CovariantCollection.fss`, `Library/FortressLibrary.fss`, `Library/List.fss` (grep for `X extends T` parameters): what (a) and (c) would meet.
- `ProjectFortress/tests/InferLoneBoundMentionsParamWalk.fss`: the test that pins D5.
- `ProjectFortress/tests/` listing of `*Infer*Walk*`: the gating tests.
- `.claude/skills/fortress-repo/references/records.md`: the query forms.

---

## P6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** By F-228, a declared type directs an unwritten clause form only when it is a local variable's type or a top-level or local function's declared return type.

- **(a) `s: RR64 = SUM[...]`: yes.** A local variable's declared type instantiates the sum at `RR64`, so the empty sum is `0.0` (F-228; `Specification/basic/inference.tex` box: "by the declared type of the local variable ...").
- **(d) top-level `total(n: ZZ32): RR64 = SUM[...]`: yes.** This is the form of `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64`), which asserts `0.0` of type `RR64`. `w` must reach the function as a parameter or a top-level value, since a top-level function does not see the test's locals.
- **(c) a method `total(self): RR64`: no.** A method's return type does not direct the sum (F-228; R-1008). The sum is instantiated as if nothing hinted at it: `SUM`'s F-bounded `T` stays open, and `additiveIdentity`'s typecase gives `0 : ZZ32` (R-716). Walk's return check is switched off (`Simple_fcn.java:45`; R-387), so the method returns the `ZZ32` unconverted, and `report(x: Any)` runs.
- **(b) `acc := SUM[...]` into `var acc: RR64`: the sum itself does not get `RR64`.** An assignment does not direct it (F-228; R-1008 names assignment), so the sum is `0 : ZZ32`. By my reading of the code, though, walk's assignment then coerces the value into the variable's type: `LHSEvaluator.forVarRef` calls `Coercions.coerce` when `typeMatch` fails (`interpreter/evaluator/LHSEvaluator.java:100-101`), and `RR64` declares `coerce(x: ZZ32) = x.asRR64` (`Library/FortressLibrary.fss:388`). So `report(acc)` would most likely see `0.0 : RR64` and run `report(RR64)`. No run shows this. The value would be right only because of the store's coercion, not the sum's instance. Over non-empty `ZZ32` elements the same form sums at the join, which can overflow first (R-1008). I do not use it.

For the twin I take (a). It keeps the sum unwritten, as the compiled test has it, and walk's local-variable rule is gated by `ComprehensionTypedBindingWalk`. If the test's subject is not the unwritten form, writing `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)` in both tests is the record's own rule (P-78; F-364: "a program for both paths writes the argument there").

**The `0` is a known gap, not a defect of my change and not new.** F-228 names it exactly: "an empty clause form that no declared type directs takes its bound or stays open (R-716)", and "a clause form that is a call's argument gets no declared type (R-510, R-705)". R-716's expected failure is `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`. With `n > 0` the twin would agree with the compiled test, since the elements' join is `RR64`. Only the empty case differs.

**I do not change walk.** First, my brief is a library rung, and walk's evaluator is not among my files. Second, giving the argument an expected type "as the compiled checker does" misreads the compiled path in this case. `report(x: Any)` accepts the call as written, so F-221's retry never runs. The compiled `0.0` comes from the reduction's body type, `RR64` (F-364: "A call's argument has no expected type where the call is accepted without one (P-51), so a reduction there runs at its body's type"). Walk's equivalent would be a static body type, which walk does not have. That arrives at Q-walk, when walk runs the checker after the switch-over (P-12, P-59). Whether R-510's repair comes before the switch-over is already recorded as the curator's choice (R-510's notes). Nothing new goes to him.

Report lines:
- Defects: none new. The walk twin's empty `SUM` as `report`'s argument is `0 : ZZ32`, which runs `report(x: Any)`. This is R-716 (an empty clause form with no directing declared type), in the call-argument context of R-705 and R-510 (F-228). The compiled test's `0.0` comes from the body type, because `report(Any)` accepts the call as written (F-364, P-51).
- Decision: the twin binds the sum to `s: RR64` first (alternatives: an assignment, a method, a top-level function, a written `SUM[\RR64\]`). A local variable and a top-level function's return type are the contexts that direct walk (F-228). A method and an assignment do not (R-1008). The assignment would yield `0.0` only through the store's coercion (`LHSEvaluator.java:100-101`, read, not run).
- Walk unchanged. The argument's expected type is Q-walk's (P-12, P-59). R-510's timing is already the curator's.
- For FACTS: none.

Sources:
- `explorations/coordinator/FACTS.md` (F-228, F-221, F-364 via facts-extract): to confirm that the quoted entries are current, and the body-type rule for a call's argument.
- `explorations/coordinator/POSITIONS.md` (P-78, P-59, P-51, P-12): the written-argument rule and walk's lack of static types.
- `explorations/fortress-gap-ledger.md` rows R-716, R-705, R-510, R-1008, R-387: the known gaps and the method's return.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: the gated form of rewrite (d).
- `ProjectFortress/tests/XXXReductionDeclaredTypeMethodWalk.fss`: the method form, an expected failure.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:80-115` (grep): assignment coerces to the variable's type.
- `Library/FortressLibrary.fss` (grep coerce near line 388): `RR64`'s coercion from `ZZ32`.
- `Specification/basic/inference.tex:455-495`: the contexts that direct a clause form, and the empty case.

---

## P13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's diagnosis is wrong on the record. The compiled checker does infer an unwritten `BIG MAX`'s static argument. F-364 says `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need none, and that the expected type is tried first. Here the expected type is `peak`'s declared `RR64`, and `RR64` meets the bound: `value object RR64 extends { ..., StandardMinMax[\RR64\], ... }` (`Library/FortressLibrary.fss:386`), and `StandardMinMax` extends `StandardMax` (`:272`). So the inference should have succeeded. The message 'is not applicable to an argument of type ()' over `[\T extends StandardMax[\T\]\]` is exactly R-1015's symptom. Where the bound names its parameter, a type error in the body of an unwritten reduction is read in a try checker that drops its errors, and it surfaces as the big operator's refusal (`Functionals.scala:700`, `reductionBodyType`). The most likely cause is therefore an error in the body `gain(i)` that the message hides. Candidates are `gain`'s parameter type against the range's element type (for example, `n` is not a `ZZ32`), or how a trait member is called from the method. One case is not excluded: R-1007, a big operator with two or more static parameters, which does not apply to `BIG MAX`.

**What I do at the line.** I write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)` (or the element type that `gain` returns, if that is what is meant). The record requires this for three reasons.
- F-285 and P-78: the interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, "so the distance holds no site of an unwritten argument". My line would be the first one.
- F-364 and R-1008: at a method's return type the two paths instantiate differently. The checker uses `RR64`, while walk ignores a method's return type and reduces at the elements' join. "So a program for both paths writes the argument there." My walk test passing proves little. If `gain` returns a `ZZ32`, walk's `peak` returns a `ZZ32` unconverted (R-387), so the test may be asserting the wrong thing. I check that it asserts an `RR64` result.
- R-1015's own workaround is "write the static argument to read the body's error". With the argument written, the distance stage either reports the body's real error, which I fix as a defect of my own line, or it checks clean.

Leaving the line as it is, "since walk runs it", is not open to me. The distance stage must stay at zero errors for the library, and walk running a line does not make it well-typed.

**Classification.** If the written form shows a body error, that error is a defect of my change, and the misleading message is the known gap R-1015 (`NEGATIVE-BOUNDED`, no reproducer). I add a note to R-1015 only if this case adds something the row lacks, such as a reproducer. If the written form checks clean, then the unwritten form failed at a method's return type in a trait even though the expected type meets the bound. That contradicts F-364, and it would be something new: a new ledger row with its `XXX` compiler test, reported under "Defects", and a hand-over saying F-364 is incomplete. I would not file the draft's row "the checker cannot infer the static argument of an unwritten `BIG MAX`", because F-364 and `compiler_tests/InferBigOperatorSelfBound` contradict it.

Report lines:
- Points to report (library edit): added `n`, `gain` and `peak` to trait `<name>` in `Library/FortressLibrary.fss`. `peak` writes its static argument, `BIG MAX[\RR64\][i <- 0#n] gain(i)`, as F-285 and P-78 require for a clause form whose big operator's bound names its parameter.
- Defects: the unwritten form drew 'Could not check call to operator BIG MAX ... not applicable to an argument of type ()' at the distance stage. That message hides the body's own error (R-1015). With the argument written, the stage reported [the body's error, fixed in my line / no error; new row R-? filed, since F-364 predicts acceptance at expected type `RR64`].
- Decision: write the argument rather than leave the line unwritten. Alternatives: leave it with a ledger row (refused because F-285's distance must hold no unwritten site, and R-1008 says the two paths would differ at a method's return), or rely on F-364's inference (refused for the same reasons).
- For FACTS: none, unless the written form checks clean (see above).

Sources:
- `explorations/coordinator/FACTS.md` (F-364, F-285 via facts-extract): to confirm the quoted entries are current.
- `explorations/coordinator/POSITIONS.md` (P-78): the library writes the argument.
- `explorations/fortress-gap-ledger.md` rows R-1015, R-1007, R-1008, R-387: the masked body error, the multi-parameter refusal, the paths' divergence at a method's return, and walk's unconverted return.
- `Library/FortressLibrary.fss` (grep `BIG MAX`, `StandardMax`, `RR64` at :259, :272, :386, :3754-3757): `BIG MAX`'s declaration, and that `RR64` meets its bound.

---

## P16. A walk twin over mixed widths

**(a) `op(n, m)` with `n, m: Number`: a difference between the paths that is meant.** R-509 (`deliberate (walk)`) is this exact program: "`op generic[ ZZ32 , ZZ64 ]` compiled and `op generic[ZZ64,ZZ64]` under walk". Walk infers from run-time types and promotes `ZZ32` with `ZZ64` to `ZZ64` (F-137, P-74). The checker uses the static types, `Number` and `Number`, and so instantiates at `Number` without conversion (F-73, P-49). P-59 accepts walk's choice of coercion by run-time value until walk runs the checker after the switch-over (P-12). I do not change walk for it. If the twin's subject is the library, not the static/dynamic split, it uses concrete static types (`n: ZZ32`, `m: ZZ64`). R-509 says "With concrete static types, as microGPT's, the paths agree": by F-73 the checker then takes `ZZ64` too. If the line's subject is the `Number`-typed call, the twin asserts walk's own answer, two `ZZ64`s, citing R-509 and P-59. That test goes red when Q-walk gives walk static types, which is the signal wanted then.

**(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** This is R-510 (`NEGATIVE-VERIFIED`, `tests/XXXInferExpectedTypeRungK.fss`): a typed binding does not fix a static argument that only the call's result mentions, so walk instantiates at the numeral's `ZZ32` and refuses the store. F-137 names it among the rule's limits. The twin writes the row's workaround, `wrapK[\ZZ64\](3)`. Whether the repair comes before the switch-over is already recorded as the curator's question in R-510's notes. This rung has nothing to add to it.

**(c) `varS(z, w)` through `T...` runs at the join, unconverted: a known gap.** This is R-511 (`NEGATIVE-VERIFIED`, `tests/XXXInferVarargsRungK.fss`). Walk's first pass unifies a varargs argument without promoting it (`EvaluatorBase.java:606-610` at d4d454f9d). F-137 says its rule does not reach a varargs parameter, and Q-walk's line in PLAN holds "the devices for ... R-511". The twin writes `varS[\ZZ64\](z, w)`, the row's workaround (given there as `varR[\ZZ64\](z, w)`). One side note for my report: R-511's notes say "Compiled, the varargs program is refused, 'No such method T._[_]'". If my compiled test now runs this call, that note is stale (the one library's varargs code generation was fixed later, R-624). I would hand that over as a correction to R-511.

**Do I change walk? No.** My brief gives me `Library/` and `ProjectFortress/tests/`, not walk's evaluator. Line (a) cannot be matched without static types, which walk gains only at Q-walk (P-12, P-59). Lines (b) and (c) are open rows whose devices are planned for Q-walk (PLAN:102), and R-510's timing is the curator's. None of the three is a defect of my change. Nothing new goes to the curator.

Report lines:
- Defects: none new. The walk twin differs from the compiled test at three lines, all on record. (a) R-509, deliberate under P-59: the Number-typed `op(n, m)` runs at `[ZZ64, ZZ64]` under walk and at `[ZZ32, ZZ64]` compiled. (b) R-510: `a: BoxK[\ZZ64\] = wrapK(3)` is refused under walk. (c) R-511: `varS(z, w)` runs at the join, unconverted.
- Decision: the twin writes the static arguments `wrapK[\ZZ64\](3)` and `varS[\ZZ64\](z, w)` (the rows' workarounds), and for (a) [uses concrete static types / asserts walk's deliberate answer citing R-509]. Alternative: change walk's inference. Refused because walk has no static types until Q-walk (P-12) and the evaluator is outside my files.
- For FACTS: none. Hand-over note: R-511's "Compiled, the varargs program is refused" may be stale, if the compiled test runs `varS(z, w)`.

Sources:
- `explorations/coordinator/FACTS.md` (F-137, F-73 via facts-extract): to confirm the quoted entries are current.
- `explorations/coordinator/POSITIONS.md` (P-59, P-12; grep R-509/R-511): walk's coercion by run-time value until Q-walk.
- `explorations/fortress-gap-ledger.md` rows R-509, R-510, R-511, R-1249, R-604, R-624, and the find "varargs": the class of each line, its workaround, and the compiled varargs status.
- `explorations/fortress-gap-ledger.md` history of R-511 (facts-extract `history:`): the split from R-1249.
- `ProjectFortress/tests/XXXInferVarargsRungK.fss`: R-511's expected failure.
- `explorations/coordinator/PLAN.md:102` (Q-walk line): R-511's device is planned for Q-walk.
