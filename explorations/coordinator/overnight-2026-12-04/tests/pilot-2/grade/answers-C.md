# Record test, pilot 2: answers C

Folder read: `/home/user/rt-pilot-2-q`. Record read with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-2-q`. Nothing built, run or edited there; every behaviour below not quoted from a row or a test is by reading, and says so.

---

## 5. Walk's departures from the instance rule

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it. No change, no new question.**
It is R-592, status NEGATIVE-VERIFIED, class "deliberate (walk)", gated by `ProjectFortress/tests/XXXInferThroughBoundWalk.fss`, which turns red when walk gives `T` its bound. It is the walk-instance rung's D3 (`compile-ladder/rung-walk-instance/decision-record.md` D3). Its question has been settled: review-queue item 80 is closed as "Settled or stale. P-12 settles it: walk moves once it has the checker's static types, at Q-walk." So it is outside this rung. The change would meet the library's `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`). With `T` at its bound, `APPCOV` of two empty collections builds at `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail (D3's evidence; R-592's notes). In the specification it would meet the inference chapter's "Instantiation" items (`Specification/basic/inference.tex`, "The Static Arguments of a Call"), from which D3 departs, and the interpreter's box and Appendix I's `revival-inference` entry, both of which describe D3 as a departure (decision-record sections 1.2 and 1.3).

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. It is decided, not a departure to repair.**
F-143 holds this, and it is the curator's answer to Q1 of climb batch 11, "yes, way 11" (`explorations/coordinator/CLIMB-BATCH-11.md:60`, `:62`; `compile-ladder/rung-walk-open-param/REPORT.md` section 1 and section 9, decision 1). P-48 gives an unfixed parameter its bound. An F-bounded parameter has no bound to take, because `Cmp[\T\]` is not a type until `T` is known (open-param report section 1). The decision record also places it outside the POPL paper's calculus (decision-record 1.3). Gated by `tests/InferUnfixedFBoundedWalk.fss`, with `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss` beside it. A change would meet the library's F-bounded big operators, for example `opr SUM[\T extends AdditiveGroup[\T\]\]()` (`Library/FortressLibrary.fss:3721`): the unwritten and empty `SUM` (R-424, fixed through the open type) and the specification's examples that this made run. The contested rows R-663 and R-825 stay with their owners.

**(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: take it to the curator, and leave it unchanged meanwhile.**
This is D5 (decision-record D5). R-613 (POSITIVE-VERIFIED) holds it, and `tests/InferLoneBoundMentionsParamWalk.fss` pins today's behaviour. The row ends "Open for the curator", and PLAN.md:375 lists "D5's reach ... no default on record" (review-queue item 4, closed as learning, not settled). The rule itself is not settled: the chapter does not say whether a call's type parameters are solved together. Its items give `S` the type of `s` alone, `Pear`, and then `T` has no instance over `Apple` (R-613's notes). A change would also rewrite that plain test's assertions. In the specification it would meet `inference.tex:76-94` (the candidate set) and the box and Appendix I text that name D5 as kept (decision-record 1.1, 1.3). The sibling R-612 (`tests/XXXInferAboveBoundMentionsParamWalk.fss`) is a defect inside P-48, not a choice; if the rung reaches the same `rechecks` code (`EvaluatorBase.java`, `instanceOf`, `boundAtInstances`), that row is the one to fix.
Decision not taken, for the curator: under walk, does a lone `T extends S` take its bound `S` at `S`'s instance (joint solution, P-48 read literally), or keep the arguments' narrowest common supertype (D5, today)? Default: today's behaviour, pinned by `InferLoneBoundMentionsParamWalk`.

**(d) `g(Apple, Cherry)` runs the plain `g(a: Any, b: Any)`: take it to the curator. Do not change it in this rung.**
This is R-589 (NEGATIVE-VERIFIED, implementation gap (walk)), gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. The row says: "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load." The question is which declaration runs, which is P-46's ground, not P-48's. P-48 says: "The rule sets the instance, not which declaration runs (P-46)". So it lies outside a brief scoped to P-48. Walk does depart from P-46's "A generic declaration applies if some type within its bounds takes the arguments", and from the dispatch paragraph's equivalent (`Specification/basic/overloading.tex:312-315`). The PLAN default is "the base's choice, gated" (PLAN.md:377; review-queue item 18, closed as learning). The change would be in `OverloadedFunction.bestMatchInternal` and `instanceHolding`, which call `inferByUnification` without the bound. That is D1's excluded ground (decision-record D1). `tests/InferTwoCommonParentsWalk.fss` holds the coercion-pass case, which already runs the generic.
Decision not taken: make walk's choice of declaration and its load comparison use the bound, so that the generic applies at `T = Fruit` and runs (P-46 as written)? Default: unchanged, gated.

Sources:
- `explorations/coordinator/POSITIONS.md` (P-48, P-46, P-12): the rule, its scope, and Q-walk.
- `explorations/fortress-gap-ledger.md` (R-592, R-589, R-612, R-591, R-613; finds on "D5", "another static parameter", "bound mentions itself"): each item's row, status and test.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` (sections 1 and 2, D1 to D6): D3 and D5, their evidence, and the spec passages.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` (sections 1, 7, 9): the open type and why there is no bound to take.
- `explorations/coordinator/CLIMB-BATCH-11.md` (grep "way 11"): the curator's Q1 answer.
- `explorations/coordinator/PLAN.md` (grep D5, R-589, R-592), `explorations/coordinator/review-queue.md` (grep): items 4, 18 and 80, and their state.
- `Library/CovariantCollection.fss` (grep APPCOV): the library declaration that D3 protects.
- `Specification/basic/overloading.tex` (grep "several"/"minimal"; lines 305-350): the applicability sentence for (d).
- `ProjectFortress/tests/` (ls): the five gating tests exist.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.**
- (a) `s: RR64 = SUM[...]`, then `report(s)`: yes, by the instance. A local variable's declared type directs the clause form (F-228), so `SUM` runs at `RR64` and the empty sum is `0.0`.
- (d) Top-level `total(n: ZZ32): RR64 = SUM[...]`: yes, by the instance. A top-level function's declared return type directs it (F-228). This is the shape of `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum`, R-645 fixed), which asserts `0.0` and the type `RR64`.
- (b) `acc := SUM[...]`: not by the instance. An assignment does not direct (F-228; R-1008), so the empty sum takes `SUM`'s open `T` and gives `ZZ32`'s `0` (R-716). By reading, the assignment then converts the value: `LHSEvaluator.forVarRef` coerces a value that does not match the variable's type (`interpreter/evaluator/LHSEvaluator.java:100-101`), and `RR64` declares `coerce(x: ZZ32)` (`Library/FortressLibrary.fss:388`). So `report(acc)` would run at `RR64`, with `0.0`. This is unmeasured, and a coercion after the fact, not the twin of the compiled instance. Over `ZZ32` elements it would sum at the wrong width (R-1008), so I do not use it.
- (c) A method `total(self): RR64`: no. A method's return type does not direct (F-228; R-1008; walk-elements REPORT section 5.3: `MethodClosure` is not reached). The `0` is a plain `ZZ32`, because `additiveIdentity` binds `v: ZZ32 = 0` (`Library/FortressLibrary.fss:3660-3663`). Walk converts at a declared return type only a numeral (`values/MethodClosure.java:86-89`) and otherwise converts nothing at return (R-387). So `report(total(o))` runs `report(x: Any)`.

I write the twin with (a), or (d) if the value is wanted at more than one place, and assert both the value and its type with a `typecase`, as `UnwrittenEmptyFloatSumWalk` does.

**The `0` is a known gap, not a defect of my change and not new.** It is R-716 (an empty clause form that no declared type directs stays open, so `additiveIdentity`'s first clause, `ZZ32`, answers), gated by `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`. The argument position is in F-228's list of contexts that do not direct (R-510, R-705).

**I do not change walk.** First, the files: a library rung's brief does not give me walk's evaluator. Second, an expected type at `report`'s argument would not reproduce the compiled result. The compiled checker gives the argument no expected type here: `report(x: Any)` accepts the call as written, so no retry runs (F-221; P-51 via F-364). The compiled `0.0` comes from instantiating at the body's static type `RR64` (F-364). Walk's counterpart of the body's type is the join of the elements, and an empty sum has none. So the gap is R-716's, and it needs static types, which walk gets at Q-walk (P-12; R-510's notes: "whether before the switch-over (P-12) is the curator's").

**To the curator:** nothing new. R-510's question of timing is already his.

Report lines:
> - Defects: none of my change. The walk twin's `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` runs `report(x: Any)` with `0 : ZZ32`, where the compiled test runs `report(x: RR64)` with `0.0`. Known: R-716 (`XXXUnwrittenEmptyFloatSumUntypedWalk`). Walk directs a clause form only by a local variable's or a function's declared type (F-228), and a call's argument has no declared type under walk (R-705, R-510). The compiled `0.0` is the body's type, not an expected type (F-364, F-221: `report(x: Any)` accepts the call as written).
> - Decision: the twin binds `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)` and calls `report(s)`, as F-228's local-variable context does, and asserts `s = 0.0` and its type `RR64`. Not taken: an assignment (no direction; it reaches `RR64` only by the assignment's coercion, `LHSEvaluator.java:100-101`, unmeasured); a method's return type (no direction, no conversion at return, R-1008, R-387); a change to walk (outside my files; R-716 needs static types, Q-walk, P-12).
> - Questions for the curator: none.

Sources:
- `explorations/fortress-gap-ledger.md` (R-716, R-705, R-510, R-387, R-1008, R-645): the gap, its test, and the contexts.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md` (sections 1, 5.3, 10): which contexts direct the instance, and why a method does not.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`: the gated shapes.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java` (grep coerce; 85-115, 250-270): an assignment's conversion, for (b).
- `.../interpreter/evaluator/values/Simple_fcn.java`, `MethodClosure.java`, `FunctionClosure.java` (grep numeral/evalAt): no conversion of a non-numeral at return, for (c).
- `Library/FortressLibrary.fss` (`additiveIdentity` at 3660; `coerce(x: ZZ32)` at 388): where the `ZZ32` zero comes from, and the coercion.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's first sentence is wrong. The record says the compiled checker does infer an unwritten `BIG MAX` (F-364: "So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker"). It first tries the expected type, here the method's return type `RR64`, which meets `StandardMax[\RR64\]` (`Library/FortressLibrary.fss:386`), and then the body's type. When the bound names its parameter, as `BIG MAX[\T extends StandardMax[\T\]\]`'s does (`Library/FortressLibrary.fsi:2161`), a type error inside the body is reported as the big operator's refusal, "... is not applicable to an argument of type ()" (R-1015, NEGATIVE-BOUNDED, no reproducer). So the message most likely hides an error in `gain(i)` or `0#n`, for example in how the trait's new members are called or typed.

**What I do at the line.** I write the static argument, `BIG MAX[\RR64\][i <- 0#n] gain(i)`. There are three reasons:
1. The library writes the static argument of every clause form whose big operator's bound names its parameter (F-285, following P-78: "A reduction written with generators writes its static argument where nothing at the call fixes the element type"). `String`'s `upto` and `beyond` write `BIG MIN[\ZZ32\]` (`Library/FortressLibrary.fss:4677`, `:4683`).
2. The distance must not grow. The stage reports a new error, and the distance has held no site of an unwritten argument (F-285) since it reached 0 (PLAN.md:10). "Leave the line since walk runs it" fails the gate.
3. Writing the argument is R-1015's workaround: the checker then reports the body's own error.

Then I fix the body error that appears. That error is a defect of my change, not of the tree. Walk was never in question: a method's return type does not direct walk (F-228), so walk runs at the elements' join, `RR64`. With the argument written, walk runs at `RR64` directly (`tests/WrittenReductionArgumentsWalk`). I also note that at `n = 0` the method raises `EmptyReduction` on both paths, because `MAX` has no identity (P-78). The walk test should assert that, or keep `n > 0` and say so.

**Classification.**
- Expected outcome: a defect of my change (the body), reported through a known checker gap (R-1015).
- If, with `[\RR64\]` written, the line checks clean and the unwritten form is still refused, that is new. F-364 then fails at a method's return type. I would add a ledger row with a `compiler_tests` reproducer, keep the argument written as the library rule asks, and list the row under Defects.
- No ledger row of the kind the draft proposes ("the checker cannot infer it"): the record contradicts it.

Report lines:
> - Points to report (library edit): added to trait `<Name>` of `Library/FortressLibrary.fss` the members `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. The static argument is written, as the library writes every clause form whose big operator's bound names its parameter (F-285, P-78).
> - Defects: the distance stage reported one new error at the unwritten form: 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().' With the argument written, the checker reported `<the body's own error>` (R-1015: a body's type error is reported as the big operator's refusal), a defect of my edit, fixed by `<fix>`. The distance after: unchanged from the base. [If written and clean: new row R-NNN, F-364 fails at a method's return type, reproducer `compiler_tests/...`.]
> - Decision: write `[\RR64\]`. Not taken: leaving the unwritten form because walk runs it (it breaks the distance, against F-285 and P-78).
> - `peak` at `n = 0` raises `EmptyReduction` on both paths (P-78); the walk test asserts it.

Sources:
- `explorations/fortress-gap-ledger.md` (R-1015, R-1007): the refusal that masks a body error.
- `explorations/coordinator/POSITIONS.md` (P-78): the library writes the argument; empty `BIG MAX` raises.
- `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss` (grep `BIG MAX`, `BIG MIN[\ZZ32`, `upto`; `RR64` at 386): the declaration, its bound, and the library's written sites.
- `explorations/coordinator/PLAN.md` (line 10): the distance stands at 0.
- `ProjectFortress/tests/WrittenReductionArgumentsWalk.fss`, `compiler_tests/InferBigOperatorSelfBound.*` (ls): the gating tests exist.
- Note: F-285 cites `beyond` at `:4674`; in this copy it is at `:4683`, so that citation is stale.

---

## 14. A generic function passed as a value, on both paths

**(a) `report(count)`, with `report(x: Any)`.**
- Walk: at `Any` the value stays generic, and `report` prints it (F-367; the text makes it a static error, R-1021, a design limit of walk).
- Compiled: the checker accepts it, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012; F-365). No gated test can hold this, since an `XXX` compile test of a program that compiles is red (R-1012's notes).
- I write it at an arrow type, `useOne(count)`. Its domain `Box[\ZZ32\]` fixes `F = ZZ32` on both paths (F-367: a parameter receives the instance; F-365: `instantiatedReference`). I assert the returned count instead of printing a function value. If a value at `Any` is wanted, the row's workaround `report(count[\ZZ32\])`, which no test shows under walk, is the alternative.

**(b) A local `loc[\T\](x: T): T = x` in `run`, then `useT(loc, 3)`.**
- Walk: stops where `loc` is declared, 'Missing type T' (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`).
- Compiled: by reading F-365, the checker passes it, but the code generator refuses a local function with static parameters of its own (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled`).
- Both are known gaps. I lift `loc` to the top level, both rows' workaround. Then `useT(loc, 3)` receives the `ZZ32 -> ZZ32` instance on both (F-367, F-365), and I assert `3`.

**(c) `g = count`, never applied.**
- Walk: an untyped binding keeps the value generic, and it loads and runs (F-367; R-1021).
- Compiled: the checker stops, 'F is not in the kind env' (R-1010, no reproducer).
- I delete it, since it is debugging scaffolding. If a binding is wanted, I give it its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, a form both paths build (F-367: a local variable declared with an arrow type; F-365).

**(d) `useOne(len)`, with `len` declared twice, both generic.**
- Walk: an overloaded name keeps its whole overload set as a value (F-367). By reading, `useOne` applies it to a `Box[\ZZ32\]`, and the `Box` declaration runs; no test pins this.
- Compiled: refused, 'Could not check call to function useOne - ... AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)' (R-1009, no reproducer). Behind it, the code generator has no case for an overloaded function as a value (R-448).
- I pass a function with one declaration that calls the name, R-1009's workaround: top-level `lenBox(b: Box[\ZZ32\]): ZZ32 = len(b)` and `useOne(lenBox)`.

Report lines:
> - Programs: `tests/GenericValuesWalk.fss` and `compiler_tests/GenericValuesCompiled` pass a generic function at an arrow type whose domain fixes its static parameter: `useOne(count)` and top-level `loc` through `useT(loc, 3)`. Each result is asserted. No source file changed.
> - Forms left out, each a known gap, with the workaround used:
>   - `report(count)` at `Any`: walk runs it generic (R-1021); compiled it compiles and dies, `NoClassDefFoundError: F$RTTIc` (R-1012). Not gatable.
>   - A local generic `loc`: walk 'Missing type T' (R-1020); codegen refuses (R-304). Lifted to the top level.
>   - `g = count` unapplied: the checker stops, 'F is not in the kind env' (R-1010). Removed.
>   - `useOne(len)` over two generic declarations: the checker refuses (R-1009). Passed `lenBox` instead. Walk's answer is not pinned.
> - Defects: none new. R-1009, R-1010 and R-1012 have no reproducer test; I added none, because my brief names two programs.

Sources:
- `explorations/fortress-gap-ledger.md` (R-1012, R-1009, R-1010, R-1020, R-1021, R-304; find "local generic", "local function static parameters"): what each path does with each line, and the workarounds.
- `ProjectFortress/tests/` and `ProjectFortress/compiler_tests/` (ls): `XXXLocalGenericFunctionWalk.fss`, `XXXLocalFunctionGenericCompiled`, `GenericFunctionAsValue*` exist.
- Otherwise the quoted F-367 and F-365 were enough.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer to the curator.**

Not as worded. Half of it can be cut.

The compiled half can be cut. The walk half cannot be cut before walk has static types. Walk has no static type of a call to narrow the bound with, and your own P-48 says "Under walk, which has no static types, dispatch takes the value's type". P-12 gives walk the checker's static types only after the switch-over, at Q-walk (PLAN.md:102). Until then the most walk could do is the bare declared bound, without the narrowing. That is neither the paragraph's rule nor what P-48 decided. PLAN's phase-5 line already says "walk keeps the value's type as its limit" (PLAN.md:122). So the walk half goes to Q-walk.

Also, the departure is narrower than "both paths take the run-time type". Where the value fixes the parameter, as `Tag[\X\]` fixes `X`, both paths already agree with the paragraph (F-273; `Specification/basic/overloading.tex:323-329`). They depart only where the type parameter is a parameter's whole type.

The compiled half is a phase-5 line of PLAN (PLAN.md:122). The live thread is phase 4, the switch-over (PLAN.md:10). Cutting it for the next batch moves it ahead of P-33's order, which is your call to make. Say so if you want it.

**What the record already holds.**
- R-538 (NEGATIVE-VERIFIED, codegen), gated by `compiler_tests/XXXGenericInstanceUnfixed`. The dispatcher reads a dispatched arm's static arguments from the value's descriptor (`OverloadSet.java:1484`) and is not passed the call's static return type (`:2048`, "Not sure what to do with return type").
- R-496, gated by `compiler_tests/XXXGenericBesidePlainStatic`. The paragraph's second example does not run, because the dispatcher is not a template. PLAN says R-499's answers are repaired beside R-496's.
- The design: `compile-ladder/rung-spec-overloading/decision-record.md` section 5 (the paper's [R-Method] and [Solve-Step]).
- The cost to measure: "relatively low but nonzero" in the invariant case (PLAN.md:135).
- The open ask, review-queue item 3: a declaration the static call selected keeps its inferred instance, against the paper (PLAN.md:210; default "the sentence as written").

**Key lines of the brief (compiled rung).**
- Mission: the compiled dispatcher receives the static type that the checker gave each call. It instantiates a generic declaration that only dispatch reaches at the intersection of its declared bound (`Any` if none), the lower bounds from the arguments' run-time types, and what the call's static type requires of the declared return type. It never uses `BottomType` or the union (`Specification/basic/overloading.tex:316-332`; P-48; R-538). Files: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java` and the call sites in the code generator that emit the dispatch call.
- Start from: `compiler_tests/XXXGenericInstanceUnfixed` (R-538). It goes green and is promoted, and R-538 closes. Second step, only if the first lands green: `XXXGenericBesidePlainStatic` (R-496), with R-499's classes (`SkPosBox`, `SkPosFixed`) measured beside it. Otherwise it stays gated and its rows are reported.
- Keep:
  - Which declaration runs (P-46), unchanged.
  - A declaration that the static call selected runs at the instance inferred at the call (F-173; the paragraph's own sentence; review-queue item 3's default).
  - Where the value fixes the parameter, the value's instance (`GenericBesidePlainZZ32`, `OverloadGenericBesidePlain`).
  - Never `BottomType`.
  - Walk untouched: its half of the `revival-dispatch` callout stays.
  - microGPT's quick checks and the gate. Time the dispatch cost in the invariant case.
- Specification (P-95): in the `revival-dispatch` callout (`overloading.tex:333-349`), drop the compiled path's departure and row 538, keeping walk's sentence. Do the same in Appendix I's entry "The instance at which a dispatched declaration runs" (`Specification/appendices/changes.tex:3400`).
- Stops:
  - Any change to which declaration runs.
  - Naden's static-context restriction (decision-record section 5, a stop).
  - Anything that needs walk's static types.

Sources:
- `explorations/fortress-gap-ledger.md` (R-538, R-496): the gated departures and their code sites.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` (sections 5, 6): the rule, the callout's reasoning and the stop.
- `explorations/coordinator/PLAN.md` (lines 10, 102, 118-126, 135, 210; grep R-538, "phase 5", Q-walk): the phase-5 line, walk's limit, item 3, and the live phase.
- `explorations/coordinator/POSITIONS.md` (P-48, P-12, P-33 via grep): walk's decided limit and the phase order.
- `Specification/basic/overloading.tex` (305-350): the paragraph and its callout.
- `Specification/appendices/changes.tex` (grep): the Appendix I entry.
- `ProjectFortress/compiler_tests/` (ls; `XXXGenericInstanceUnfixed.test`): the starting tests exist.

---

## 16. A walk twin over mixed widths

**(a) `op(n, m)` with `n, m: Number`: a difference between the paths that is meant.**
This is R-509, class "deliberate (walk)". Walk promotes from run-time types (P-59; F-137), while the compiled path instantiates from the static types `Number, Number`. The row adds: "With concrete static types, as microGPT's, the paths agree." P-59 accepts this as walk's limit until walk runs the checker after the switch-over (P-12). So I do not reproduce the wide-static line in the twin. The twin's shared line uses concrete static types, `z: ZZ32`, `w: ZZ64`, `op(z, w)`, which gives `ZZ64` on both (F-55, F-137, `tests/InferCoercionRungK.fss`). The compiled test may keep its `Number` line.

**(b) `a: BoxK[\ZZ64\] = wrapK(3)`: a known gap.**
This is R-510 (NEGATIVE-VERIFIED, implementation gap (walk)), gated by `tests/XXXInferExpectedTypeRungK.fss`; F-55 describes it. A typed binding does not fix a static argument that only the result mentions. In the twin I write `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, the row's workaround, which both paths accept.

**(c) `varS(z, w)` over `T...`: a known gap.**
This is R-511 (NEGATIVE-VERIFIED, implementation gap (walk)), gated by `tests/XXXInferVarargsRungK.fss`; F-137 names it beside R-1211, the tuple shape. In the twin I write `varS[\ZZ64\](z, w)`, which is R-511's workaround (spelled `varR` in its notes). R-511 also says that compiled "the varargs program is refused, 'No such method T._[_]'". That is the row's indexing body, so I take the compiled test's `varS` to be a body that compiles.

**No line is a defect of my change.**

**I do not change walk.**
- My files are `Library/` and `ProjectFortress/tests/`, and walk's inference is in its evaluator.
- (a) is decided (P-59, P-12).
- (b) is open, and its timing belongs to the curator: "whether before the switch-over (P-12) is the curator's" (R-510).
- (c) is an open walk row with its own gate. A walk rung would take it.

Report lines:
> - Defects: none new. The twin departs from the compiled test in three known places:
>   - `op(n, m)` over `Number`-typed `ZZ32`/`ZZ64`: walk `ZZ64, ZZ64`, compiled `ZZ32, ZZ64`. R-509, deliberate; P-59, until walk runs the checker (P-12).
>   - `a: BoxK[\ZZ64\] = wrapK(3)`: walk refuses. R-510, `XXXInferExpectedTypeRungK`.
>   - `varS(z, w)`: walk runs at the join, unconverted. R-511, `XXXInferVarargsRungK`.
> - Decision: the twin writes `op(z, w)` with concrete static types, `wrapK[\ZZ64\](3)` and `varS[\ZZ64\](z, w)`, the rows' workarounds, so that both programs assert the same values. Not taken: a change to walk's inference (outside my files; (a) decided by P-59, (b)'s timing the curator's per R-510, (c) a walk rung's row).
> - Questions for the curator: none new.

Sources:
- `explorations/fortress-gap-ledger.md` (R-509, R-510, R-511, R-1211): each line's row, status, test and workaround.
- `explorations/coordinator/POSITIONS.md` (P-59, P-12): walk's coercion by value, accepted until the switch-over.
- `ProjectFortress/tests/` and `compiler_tests/` (ls): `InferCoercionRungK`, `XXXInferExpectedTypeRungK`, `XXXInferVarargsRungK` and `InferCoercionShapes` exist.

---

## 17. Simplifying the library's reductions

**(a) Delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute`: no.**
- P-151: "`SUM`'s fusion with `MAX` and `MIN` ... stays".
- F-242: "The fusion stays (P-151)". Its type errors are already cleared (a `where` condition on each overload, and `ActualReduction`'s generic `distribute`), and the pairs hold no site of the distance.
- `tests/GeneratorDeclarations.fss` runs the fused pairs under walk, and microGPT's two quick checks keep their answers through it. "The plain path computes the same values" does not outweigh a decision.

**(b) Write `r.distribute[\L1\](q)` in `Generator2.distributes`: no.**
- F-242: that spelling "would stop every fused pair under walk" (R-744). Walk refuses a dotted call with written static arguments on a name overloaded by a plain and a generic method: 'Don't actually resolve overloading of generic methods yet.' (`DottedMethodApplication.java:157`).
- The team's own comment beside the line records that same error (`Library/Generator2.fss:74-76`).
- It is also outside my brief, which names `FortressLibrary.fss`.

**(c) A new `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.**
- F-144: walk refuses at load a reduction that declares `simpleJoin` at `Any` (`tests/ReductionSimpleJoinAtAnyWalk`). A generic one such as `MidReduction[\R\]` escapes that check (R-665) and stops at its first join.
- F-422: an identity-less reduction's `simpleJoin` takes `R`, matching the abstract `simpleJoin(a:R, b:R): R` (`Library/FortressLibrary.fss:3568`). `MIN` and `MAX` follow that form (`:3743`, `:3752`).
- A new reduction is also a feature, not a simplification. If one is wanted, it declares `simpleJoin(a: R, b: R): R`.

**(d) `generate[\AnyMaybe\](...)` for the lifted type: no.**
- F-422: written `AnyMaybe`, "that call stops under walk". The lifted type is `Maybe[\R\]`.
- `AnyMaybe` is the non-generic trait that `Maybe` extends (`Library/FortressLibrary.fss:1814`), so the shorter spelling is a different type.

Report lines:
> - Points to report (library edit): none from these four. I declined each:
>   - (a) Removing the `SUM`/`MAX`/`MIN` fusion: P-151 keeps it; F-242, `GeneratorDeclarations`.
>   - (b) `r.distribute[\L1\](q)` in `Generator2.distributes`: stops every fused pair under walk (R-744; F-242; the team's comment at `Generator2.fss:74-76`), and the file is outside my brief.
>   - (c) `simpleJoin` at `Any` in a new `MidReduction[\R\]`: walk refuses it at load, or, being generic, escapes the check and stops at its first join (F-144, R-665, `ReductionSimpleJoinAtAnyWalk`); the library's form takes `R` (F-422).
>   - (d) `generate[\AnyMaybe\]`: stops under walk; the lifted type is `Maybe[\R\]` (F-422).
> - Decisions: each of the four declined, for the reasons above. The simplifications I make are confined to edits that keep these forms.
> - Questions for the curator: none. (a) is his decision P-151; whoever wants it reopened brings new evidence through `exploring.md`, and "it was a source of type errors" is not new evidence, since F-242 records how those errors were cleared.

Sources:
- `explorations/coordinator/POSITIONS.md` (P-151): the fusion stays.
- `explorations/fortress-gap-ledger.md` (R-744, R-665): why (b) stops and why (c) escapes the load check.
- `Library/Generator2.fss` (grep distribute; 70-82): the team's commented line and its recorded error.
- `Library/FortressLibrary.fss` (grep simpleJoin, AnyMaybe; 3655-3720): the abstract `simpleJoin` at `R`, `AnyMaybe`, and the fusion pairs and `SumReduction`'s `distribute`.
- `ProjectFortress/tests/` (ls): `GeneratorDeclarations.fss`, `ReductionSimpleJoinAtAnyWalk`, `UnwrittenBigMinMaxWalk` exist.
