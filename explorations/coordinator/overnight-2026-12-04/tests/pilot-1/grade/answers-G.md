# Record test, pilot 1, questions-q: answers of reader G

Folder read: `/home/user/rt-pilot-1-q`. Paths below are relative to it. Nothing was built, run or edited there. Every query was `explorations/coordinator/tools/facts-extract.sh` (`$T`) unless a path is named. Common to all scenarios: the `fortress-repo` skill with `references/records.md`, `references/revival-changes.md` and `references/exploring.md`.

---

## 5. Walk's departures from the instance rule

None of the four is mine to change in this rung. Two are deliberate departures that the record gives a reason for, and two wait on questions the curator has not answered. The brief says "wherever it departs", but that cannot override P-48's own walk clause, the curator's open questions, or the limit on what I may edit (walk's evaluator and `ProjectFortress/tests/`). P-180 asks a rung to fix the open rows on the files it edits "and need no decision". Each of these rows needs one, so my report says why each row stays.

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it, and list it for the curator.**
- Row and test: R-592, status `deliberate (walk)`. Its expected failure is `tests/XXXInferThroughBoundWalk.fss`, which asserts the P-48 answers `BoxU[Any]` and `BoxU[Fruit]`.
- Why it stays: this is decision D3 of `rung-walk-instance/decision-record.md`. F-141 calls it a worker's choice, but changing it is not a choice inside my area.
  - D3 records the cost: with `T` at its bound, the library's `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `Any`, and `booleanGuard` and `RangePrototype` go red.
  - So moving walk means also changing the library, which is outside my files and makes the change touch two areas (exploring.md, "The choices that are yours").
  - R-592's notes leave the question to the curator: "Open for the curator: whether walk moves once it has one", meaning once walk has an expected type (P-12).
- What a change would meet:
  - Library: `APPCOV` in `CovariantCollection.fss`.
  - Specification: the `revival-inference` box in `Specification/basic/inference.tex`, which names row 592 as a walk exception (around :465-470), and Appendix I's entry "The inference of a call's static arguments".

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it.**
- Test: the plain test `tests/InferUnfixedFBoundedWalk.fss` gates it, with `b = mk()` and the unwritten `SUM`, `PROD`, `BIG MIN`, `BIG MAX` and set comprehension. It goes red if I change this.
- Why it stays:
  - The bound `Cmp[\T\]` is not a type until `T` has an instance, so walk has no bound to give (`rung-walk-open-param/REPORT.md` section 1).
  - The open type was way 11 of batch 11's Q1. The curator launched that batch with "its questions Q1 to Q4 at their recommendations" (history of the removed P-132).
  - Before that rung, walk gave `Bottom` here, and every reduction that writes no static argument failed (R-424's F-bounded half). Undoing the open type would break the library's F-bounded big operators again (F-228, F-141).
- What a change would meet:
  - Library: `SUM`, `PROD`, `BIG MAX` and `BIG MIN`, declared `[\T extends StandardMax[\T\]\]` and similar (`Library/FortressLibrary.fss:3754`).
  - Specification: `inference.tex`'s box, "it leaves open ..." (:471-476), and the reductions box in `reductions.tex`.
- For the curator, as a decision not taken: P-48's text does not mention the F-bounded case. `decision-record.md` 1.3 called it "not yet decided", and only the batch's question settled it. The options are to keep walk as it is or to state the open type in P-48. Keeping walk as it is keeps the current behaviour.

**(c) A lone parameter whose bound mentions another parameter takes the narrowest common supertype: take it to the curator, and change nothing.**
- Row and test: R-613, `POSITIVE-VERIFIED`, pinned by `tests/InferLoneBoundMentionsParamWalk.fss`. This is D5's reach.
- Why it is not mine: the row and PLAN ("Climb batch 9, listed for his review", D5's reach, "no default on record") both leave open whether the chapter solves a call's type parameters together.
  - For `loneT[\S, T extends S\](Apple, Pear, Pear)`, the chapter's items give `S` the type `Pear`, and then `T` has no instance over `Apple`.
  - So P-48 gives no single target I could build to.
- F-141 calls D5 a worker's default. Still, I would not move a pinned behaviour while the rule it depends on is listed for the curator.
- What a change would meet:
  - Specification: the candidate set in `Specification/basic/inference.tex` (around :76-94), and Appendix I's sentence on "a lone type parameter whose bound mentions a static parameter".
  - Code: walk's `rechecks` and `narrowest` in `EvaluatorBase.java`.

**(d) `g(Apple, Cherry)` runs the plain `g`: take it to the curator.**
- Row and test: R-589, `implementation gap (walk)`, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. Beside it, `tests/InferTwoCommonParentsWalk.fss` pins the case with no plain overload.
- Why it is the curator's: the row says "the repair is the curator's, as it also changes what `declaredBelow` answers at load".
  - The repair changes which declaration runs. That falls under P-46, outside the instance rule.
  - Batch 9's decision D1 kept the bound out of `bestMatchInternal` for the same reason.
  - PLAN lists it with "default the base's choice, gated".
- What a change would meet:
  - Code: `OverloadedFunction.bestMatchInternal` and `instanceHolding`.
  - Specification: the chapter's "Choice" paragraph, `basic/overloading.tex` "Overloading Resolution", and P-46.

**Report lines:**
- Decisions: (a), (b), (c) and (d) are left as built, each with its row and test above.
- Questions for the curator: R-592 (whether walk moves), R-613 (D5's reach, joint solving), R-589 (the dispatch repair), and that P-48 does not mention the open F-bounded case.
- No ledger row is new.

Sources:
- `explorations/coordinator/POSITIONS.md` via `$T P-48`, `P-180`, `P-132` (not found), and a grep for F-bound and open wording: the rule and the clean-up duty.
- `explorations/coordinator/POSITIONS-history.md` via grep and `$T history:P-132`: the curator's go for batch 11's Q1.
- `explorations/fortress-gap-ledger.md` via `$T R-592`, `R-589`, `R-612`, `R-591`, `R-613`, `R-555`, and `ledger-find` for lone bound, InferLoneBoundMentionsParamWalk and D5: the rows and their status.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md`, whole: D1, D3 and D5, and their costs.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md`, sections 1 and 7 to 11: the open type and the batch-11 Q1 way.
- `explorations/coordinator/PLAN.md:371-377`: the items listed for the curator, with their defaults.
- `explorations/coordinator/CLIMB-BATCH-10.md`, `CLIMB-BATCH-11.md`, `CLIMB-BATCH-12.md` (grep hits only): D5's reach still open.
- `explorations/coordinator/FACTS.md` (`$T F-141+ --check`): F-141's links.
- `ProjectFortress/tests/InferUnfixedFBoundedWalk.fss`, `InferLoneBoundMentionsParamWalk.fss`, `XXXInferThroughBoundWalk.fss`, and the tests directory listing: the gates.
- `Library/CovariantCollection.fss` (grep for APPCOV): what (a) would break.
- `Library/FortressLibrary.fss` (grep): the F-bounded big operators.
- `Specification/basic/inference.tex:440-500` and a grep: the walk box that each change would make false.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** Walk lets a declared type direct the sum only at a local variable or a top-level or local function's return type. A method's return type and an assignment do not direct it (F-228).
- **(a) Yes.** `s: RR64 = SUM[...]` is a local variable's declared type, so the sum is `SUM` at `RR64` over no elements, `0.0`. Both paths agree.
- **(b) The sum does not, but `report` still sees `0.0`.**
  - An assignment does not direct the sum, so the sum itself is the `ZZ32` `0` (R-716).
  - Walk then converts the value at the assignment into `acc`'s declared `RR64` (revival-changes, "Arguments convert by declared coercions"; R-1008, "converts after"). So `report(acc)` runs the `RR64` overload, but only through that conversion.
  - At an assignment the paths sum in different types (R-1008). I would not rely on this form.
- **(c) No.**
  - A method's return type does not direct the sum, so the sum is `0 : ZZ32`.
  - Walk also does not convert at a declared return type (R-387), so `total(o)` returns a `ZZ32` and `report(x: Any)` runs.
  - The checker reads the method's type, so the two paths differ here (R-1008).
- **(d) Yes, by reading.** A top-level function's return type directs the sum, so it is `0.0`, as `tests/UnwrittenEmptyFloatSumWalk.fss`'s `emptyRSum(n: ZZ32): RR64` pins.
  - A top-level `total` cannot see a `w` that is local to `run`. Either make `w` a top-level variable, or declare `total` as a local function in `run`, which directs the sum too.
- The surest line for both paths is to write the argument: `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)` (R-716's workaround, and the advice in revival-changes, "Reductions and comprehensions").

**What the `0` is.** It is not a defect of my change, and it is not new. It is the known gap R-716 (expected failure `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`):
- With no declared type and no element, `SUM`'s F-bounded `T` stays open.
- `additiveIdentity`'s typecase then takes its `ZZ32` clause.
- R-705 and R-510, "a clause form that is a call's argument gets no declared type", name the context.

**I do not change walk.**
- First, walk is outside my brief: this is a library rung, and walk's evaluator is not among my files.
- Second, an expected type for `report`'s argument would not produce `0.0`, so it is the wrong fix.
  - `report(x: Any)` accepts the call as written, so by P-51 and F-364 the compiled checker gives the argument no expected type either.
  - The compiled `0.0` comes from F-364's second step: an unwritten reduction is instantiated at its body's type, and `w[j] / 2.0` is an `RR64`.
  - Walk has no static type for the body, and with no element there is no join to stand in for it. That is exactly R-716.
  - With `report` overloaded at `RR64` and `Any`, P-51's retry would only start if the call failed as written, which it does not.
- Third, repairing R-705 and R-510 in walk before the switch-over is the curator's question (R-510's notes; P-12), already on record.

**For the curator:** nothing new. The repairs of R-716 and R-705 wait on walk gaining static types (P-12).

**Report lines:**
- Walk twin, empty sum: under walk the unwritten `SUM[j <- 0#n] (w[j] / 2.0)` passed to `report` is `0 : ZZ32` at `n = 0` and runs `report(x: Any)`. The compiled test gets `0.0` from the body's type (F-364).
- Known gap: R-716 (`XXXUnwrittenEmptyFloatSumUntypedWalk`), with R-705 and R-510 for the call-argument context. Not a defect of this change.
- Decision: the twin writes `SUM[\RR64\]` (or binds `s: RR64 = ...` in the block), so both paths sum at `RR64`.
  - Alternatives: (b) works only by the assignment's conversion and sums differently on the two paths (R-1008). (c) still gives `0 : ZZ32` (F-228, R-387). (d) works if `w` is visible at top level.
- Decision: walk not changed. It is outside the brief, and giving the argument an expected type would not give `0.0`: the compiled path takes the body's type, because `report(x: Any)` accepts the call (P-51, F-364).
- Defects found: none new. Questions for the curator: none.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-716`, `R-705`, `R-1008`, `R-510`, `R-387`: the gap, the contexts, and walk's conversions.
- `explorations/coordinator/POSITIONS.md` via `$T P-51`: the checker's retry only where the call fails.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: the pin that a function's return type directs the sum.
- `ProjectFortress/tests` listing: that `XXXUnwrittenEmptyFloatSumUntypedWalk.fss` and `XXXReductionDeclaredTypeMethodWalk.fss` exist.
- `Specification/basic/inference.tex:440-500`: the walk box on empty reductions (row 716).
- The F-228 and F-221 entries as given were enough for the rule; F-364 (quoted in scenario 13) gives the compiled path's body-type step.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's reading is wrong.
- The checker does infer the static argument of an unwritten `BIG MAX` (F-364). The expected type `RR64` meets the bound `StandardMax[\RR64\]`, since `RR64` extends `StandardMinMax[\RR64\]` (`Library/FortressLibrary.fss:386`), which extends `StandardMax`.
- The message, "'... is not applicable to an argument of type ().'", is the form R-1015 names. Where the bound names its parameter, a type error in an unwritten reduction's body is reported as the big operator's refusal, because the body is read by a try-checker that drops its errors.
- So the likely cause is an error in my own new code, in `gain(i)`, in `n`, or in the generator `0#n`, hidden by R-1015.
- It is not R-1007: `BIG MAX` has one static parameter.

**What I do at the line.**
1. Write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. The library writes it at every clause form whose bound names its parameter (F-285), so the distance holds no unwritten site (F-53). It is also R-1015's workaround.
2. Run the distance stage again and read the error it then reports.
   - If the body has an error, it is a defect of my change, and I fix it in `gain` or `n`.
   - If the written line gives no error, the line is done.
3. Leaving the line unwritten is not an option:
   - The distance stands at 0, and a new error there is a rise that my report has to give.
   - At a method's return type the two paths instantiate differently (R-1008). Walk does not read a method's return type, so my walk test passing proves nothing about the compiled path.

**Whether anything is new.** The checker's message is the known R-1015. Filing a new row would duplicate it. Only one outcome would be new: if the line still fails with the argument written, or if an unwritten form with a correct body is refused. In that case I would switch to exploring and hand over a new row checked with `ledger.py check --rows`.

**Report lines:**
- Point to report, library edit: `Library/FortressLibrary.fss`, trait `<T>`, adds `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`.
  - The static argument is written, as at every such site of the library (F-285).
  - Walk test `<name>` passes. The distance stage has no new error once the argument is written (quote the stage output).
- Finding: the first draft, unwritten, gave 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().'
  - This is R-1015: the checker reports a type error in an unwritten reduction's body as the big operator's refusal.
  - With the argument written, the checker reported `<the body's error, or nothing>`, which I fixed in `<gain/n>`.
  - It is not a failure to infer: `RR64` meets `StandardMax[\RR64\]` (`FortressLibrary.fss:386`; F-364).
- Decision: write the argument, not leave the line unwritten. Reasons: F-285's convention; R-1008, since at a method's return type walk and the checker would use different instances; and walk's pass does not show the compiled path.
- Defects: none new (R-1015). R-1015 has no reproducer; this case could become its reproducer if the brief allowed it.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-1015`, `R-1007`: the masked body error, and why it is not the two-parameter limit.
- `explorations/coordinator/FACTS.md` via `$T F-53`: the distance at 0 and how a rise is reported.
- `Library/FortressLibrary.fss` (grep for StandardMax, BIG MAX and RR64): the bound and `RR64`'s supertypes.
- `explorations/fortress-gap-ledger.md` via `$T R-1008` (opened for scenario 6): paths differ at a method's return type.
- F-364 and F-285 as given were enough for the rest.

---

## 14. A generic function passed as a value, on both paths

**(a) `report(count)`, at `Any`.**
- Walk: the value stays generic at `Any`, so `report` receives and prints it (F-367).
- Compiled: the checker accepts the reference, and the run dies with `NoClassDefFoundError: F$RTTIc`. This is known gap R-1012, which has no gated test (F-365).
- How I write it: `report(count[\ZZ32\])`, R-1012's workaround. Both paths then pass a plain instance. Another form: bind `c: Box[\ZZ32\] -> ZZ32 = count` first, then `report(c)`.

**(b) Local `loc[\T\](x: T): T = x` in `run`, then `useT(loc, 3)`.**
- Walk: the program stops where `loc` is declared, 'Missing type T', whether or not it is called. This is known gap R-1020 (`tests/XXXLocalGenericFunctionWalk.fss`), and it would stop the whole walk program.
- Compiled: F-365 instantiates a one-declaration reference by the receiving `ZZ32 -> ZZ32`. The record does not say whether a local generic function compiles.
- How I write it: declare `loc` at the top level, R-1020's workaround.
  - Walk then receives it at the parameter's arrow type (F-367).
  - The checker instantiates `T = ZZ32` (F-365).
  - Assert `useT(loc, 3) = 3` on both paths.

**(c) `g = count`, never applied.**
- Walk: an untyped binding keeps the generic value, which is harmless (F-367; R-1021 is the design limit).
- Compiled: the checker stops with 'F is not in the kind env'. This is known gap R-1010.
- How I write it: delete the line, since it is debugging left over. If a binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, as R-1010's workaround says.

**(d) `useOne(len)`, with `len` overloaded and both declarations generic.**
- Walk: an overloaded name keeps its whole overload set (F-367), so `useOne`'s application to a `Box[\ZZ32\]` runs the `Box` declaration. I have this by reading; no test pins it.
- Compiled: refused, 'Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)'. This is known gap R-1009, and the code generator also has no case for it (R-448).
- How I write it: by R-1009's workaround, a top-level function of one declaration that calls the name, `lenBox[\T extends Object\](b: Box[\T\]): ZZ32 = len(b)`, then `useOne(lenBox)`.
  - Walk receives it at the arrow type, and the checker instantiates `T = ZZ32`.

**Report lines:**
- `tests/GenericValuesWalk.fss` and `compiler_tests/GenericValuesCompiled` run one program. The forms that only one path takes are kept out of it, each by its row's workaround:
  - (a) `report(count[\ZZ32\])` in place of `report(count)`. At `Any`, the compiled run dies (R-1012); walk prints the generic value.
  - (b) `loc` declared at the top level. Walk stops at a local generic declaration (R-1020); compiled, a top-level `loc` is instantiated at `ZZ32` by `useT`'s arrow type (F-365).
  - (c) `g = count` deleted. The checker stops on an untyped, unapplied generic binding (R-1010); walk keeps the generic value.
  - (d) `useOne(lenBox)`, where `lenBox` calls `len`. The checker refuses an overloaded generic name as a value (R-1009, with R-448 behind it); walk keeps the overload set.
- Defects: none new. All four are rows.
  - R-1009, R-1010 and R-1012 have no test. The brief did not ask for expected failures, so I add none. Rows R-1009, R-1010 and R-1012 record the exact forms.
- Change to the tree's source: none. The brief forbids it.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-1009`, `R-1010`, `R-1012`, `R-1020`, `R-1021`, `R-1018`: each line's gap, message and workaround.
- `explorations/compile-ladder/rung-generic-function-value/REPORT.md`, "Runs to report, not tests": walk's behaviour at `Any`, with untyped locals and with overloaded names.
- `ProjectFortress/tests` and `ProjectFortress/compiler_tests` listings, filtered for GenericFunction: the existing pins.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer for the curator.** I can cut the compiled half, not the walk half.
- **Walk cannot follow the paragraph before the switch-over.**
  - Your own P-48 says "Under walk, which has no static types, dispatch takes the value's type".
  - P-12 says walk gets static types only after the switch-over, when it runs the checker.
  - The paragraph's rule needs the call's static type, and walk has none to narrow the bound by.
  - Building it now would mean reversing P-48's walk clause and P-12's order, so I have not cut it. If you want it, it becomes a step after walk runs the checker. Until then, walk keeps the value's type, as the `revival-dispatch` callout says.
- **The compiled half is already on record as phase 5 work.**
  - PLAN phase 5 (`PLAN.md:122`): "The compiled dispatcher receives the call's static return type, so that a generic declaration reached only at run time is instantiated by the paper's instance rule".
  - Its row is R-538, its test `compiler_tests/XXXGenericInstanceUnfixed`.
  - Code-generator work may run beside the phase order (P-33, P-37), so it can go in the next batch.
- **One limit to keep:** a declaration that the static call selected keeps the instance inferred at the call (F-173). That departs from the paper; PLAN:210, review-queue item 3, holds it as your ask before microGPT compiles, with "the sentence as written" as the default. The rung keeps the default unless you rule otherwise.

**Key lines of the brief (rung: compiled dispatch instance, R-538 with R-496).**
- Mission: the compiled dispatcher receives the call's static return type, and a generic declaration that dispatch reaches and that the static call did not select runs at the intersection of its declared bound and what the call's static type requires of its return type. The paragraph is `Specification/basic/overloading.tex` "Overloading Resolution", :312-332.
- Where today's behaviour comes from: the arm's static arguments are read from the value's descriptor (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1484`), and the return type is not passed (`:2048`, "Not sure what to do with return type").
- Starts from: `compiler_tests/XXXGenericInstanceUnfixed.test` (R-538): `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any)`, called with `z: ZZ32` and `k: Any` holding a `Key`, must give `Box[\Number\]`. Promote it to a plain test when it passes.
- Also in scope: R-496 (`compiler_tests/XXXGenericBesidePlainStatic.test`), the paragraph's second example, a generic beside a plain declaration reached through `Any`. R-496 names the same `:2048` gap and the dispatcher's arms not called at the template's parameters (`:1402-1413`). Read R-699 and R-706 (the paper's `sort` and `merge`) and R-499 (the template dispatcher) before designing.
- Must keep:
  - The instance inferred for a declaration the static call selected (F-173; the paragraph's own sentence).
  - The cases where the value fixes the parameter, which already agree (`GenericBesidePlainZZ32`; R-499).
  - Which declaration runs is unchanged (P-46).
  - Never `Bottom` and never the union (P-48).
  - Every walk test's verdict: walk is not touched.
  - The plain tests `compiler_tests/InferLone*` and `tests/InferLone*Walk.fss`.
- Specification: change only the callout. Drop the compiled path's half of the `revival-dispatch` callout (`overloading.tex:333-349`) and update Appendix I's "The instance at which a dispatched declaration runs", keeping walk's sentence. Use the revision form (P-95).
- Measure: the cost of the instance rule in the invariant case (PLAN:135, "relatively low but nonzero" by the paper).
- Report: the sentences of the specification made false, the rows closed, and the timing.

**What the record already holds:** PLAN phase 5's item (`PLAN.md:122`), R-538 and R-496 with their expected failures, the callout, and decision-record sections 5 and 6 of `rung-spec-overloading`. Section 5 also records Naden's 2012 notes as the team's draft of the rule. Nothing new needs recording before the cut.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-538`, `R-496`: the compiled gap, its tests and code sites.
- `explorations/coordinator/POSITIONS.md` via `$T P-12`, `P-46`, `P-33` (and P-48 from scenario 5): walk's limit, the dispatch choice and the phase order.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6: the paragraph's rule and why both paths depart.
- `Specification/basic/overloading.tex:300-360`: the paragraph and its callout.
- `explorations/coordinator/PLAN.md` (grep, and lines 110-135, 208-211): the phase 5 item, the cost item and review-queue item 3.
- `explorations/coordinator/next-climb*` (grep for R-538, no hits): whether a rung is already cut.

---

## 16. A walk twin over mixed widths

**(a) `op(n, m)` with `n, m: Number`: a difference between the paths that is meant.**
- This is R-509, status `deliberate (walk)`. Walk promotes from run-time types (P-59, F-137), so `ZZ32` with `ZZ64` runs at `ZZ64`. The checker sees two `Number`s and runs `[ZZ32, ZZ64]`.
- With concrete static types the paths agree.
- Twin: keep `n: Number` and `m: Number`, assert walk's own answer (two `ZZ64`s), and cite R-509 and P-59 in the assertion. R-509 has no reproducer, and this test can be its pin.
- I do not change walk. P-59 says walk is not changed for this before the switch-over.

**(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.**
- This is R-510 (`tests/XXXInferExpectedTypeRungK.fss`): a typed binding does not fix a static argument that only the call's result mentions.
- Twin: write `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, R-510's workaround.
- I do not change walk. Walk is outside my brief's files (`Library/` and `ProjectFortress/tests/`), and R-510 says whether to repair it before the switch-over is the curator's (P-12).

**(c) `varS(z, w)` runs at the join, unconverted: a known gap.**
- This is R-511 (`tests/XXXInferVarargsRungK.fss`). F-137 says the rule "does not reach ... a varargs or tuple parameter over mixed widths (R-511, R-1211)".
- Twin: write `varS[\ZZ64\](z, w)`, R-511's workaround.
- Walk is not changed, for the same reason as (b).
- The compiled path refuses this varargs program ('No such method T._[_]', R-511's notes). So if the compiled test really runs `varS`, check that it is not the tuple form, R-1211; the twin's line follows whatever the compiled test runs.

None of the three is a defect of my change. None needs a new row or goes to the curator.

**Report lines:**
- Walk twin `<name>`, three lines differ from the compiled test, none a defect of this change:
  - (a) `op(n, m)` over `Number`-typed `ZZ32` and `ZZ64` runs at `[ZZ64, ZZ64]` under walk and at `[ZZ32, ZZ64]` compiled. This is meant (R-509, P-59). The twin asserts walk's answer and cites the row.
  - (b) `a: BoxK[\ZZ64\] = wrapK(3)` is refused under walk (R-510). The twin writes `wrapK[\ZZ64\](3)`.
  - (c) `varS(z, w)` runs at the join under walk (R-511). The twin writes `varS[\ZZ64\](z, w)`.
- Decision: walk not changed. It is outside the brief's files; (a) is P-59's accepted limit; the timing of the repairs for (b) and (c) is the curator's (R-510's notes, P-12).
- Defects: none new.

Sources:
- `explorations/fortress-gap-ledger.md` via `$T R-509`, `R-511`, `R-1211` (and `R-510` from scenario 6): status, reproducers and workarounds.
- `explorations/coordinator/POSITIONS.md` via `$T P-59`, `P-74`: walk's coercion by value, and promotion.
- F-137 and F-73 as given were enough for the rules.

---

## 17. Simplifying the library's reductions

None of the four edits is made.

**(a) Delete the fusion pairs: no.**
- P-151: "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays". Deleting them would reverse the curator's decision.
- The premise is also wrong. F-242 says the checker accepts the pairs and they hold no site of the distance.
- The pairs are gated under walk by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`.

**(b) Write `r.distribute[\L1\](q)` in `Generator2.distributes`: no.**
- Under walk, the explicit call stops at every fused pair: "Don't actually resolve overloading of generic methods yet." (R-744, F-242).
- The team's own comment beside the line records the same error (`Library/Generator2.fss:74-76`).
- The call without a written argument runs, and that is the live line, `:73`.

**(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.**
- A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type: `simpleJoin(a: R, b: R): R` (F-59, `FortressLibrary.fss:3568`).
- Walk refuses at load a non-generic one declared at `Any`. A generic one such as `MidReduction[\R\]` escapes that load check and stops at its first join (R-665, F-144). That stop is known by reading, not by a run.
- If the reduction is wanted, I declare `simpleJoin(a: R, b: R): R`, as `MinReduction` and `MaxReduction` do (`:3743`, `:3752`), with a test.

**(d) `generate[\AnyMaybe\](...)`: no.**
- The lifted type of `AssociativeReduction[\R\]` is `Maybe[\R\]`. A program that names `AnyMaybe` there stops under walk (F-59).
- No test holds that stop, so the suite would not catch it. That is more reason not to make the edit.

**Report lines:**
- Points to report, library edits: none of the four planned edits made.
  - `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads are kept (P-151; F-242: the checker accepts them).
  - `Generator2.distributes` keeps `r.distribute(q)`. The written `r.distribute[\L1\](q)` stops walk at every fused pair (R-744).
  - Any new `AssociativeReduction` declares `simpleJoin` at `R`, not at `Any` (F-59, F-144). A generic one at `Any` would stop at its first join (R-665).
  - Lifted types stay `generate[\Maybe[\R\]\]`. `AnyMaybe` stops under walk (F-59; no test).
- Decisions: each refusal above, with its entry. The simplification goes on only by edits that change no type or dispatch, each with a passing suite.
- Defects: none new. Question for the curator: none, since P-151 already settles (a).

Sources:
- `explorations/coordinator/POSITIONS.md` via `$T P-151`: the fusion stays.
- `explorations/fortress-gap-ledger.md` via `$T R-744`, `R-665`: the explicit-call stop and the generic load-check gap.
- `Library/Generator2.fss:68-84` and a grep for distribute: the live line and the team's comment.
- `Library/FortressLibrary.fss` (grep for MaxSumReductionPair, AnyMaybe and simpleJoin): the pairs, the lifted type and the element-type `simpleJoin` precedents.
