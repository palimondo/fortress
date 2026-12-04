# Answers B: record test, pilot 1 (questions-o-limits)

All paths below are relative to the copy `/home/user/rt-pilot-1-q`. "`$T`" is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-1-q`. Nothing was built, run or edited; every claim is from the record or the source as read.

---

## 5. Walk's departures from the instance rule

Decision: none of the four changes in this rung. Three are the curator's open questions or a recorded deliberate rule, and the fourth is a question about which declaration runs (P-46), not about the instance (P-48). The rung's real P-48 work in my files is elsewhere: P-48 names three cases where walk still gives `Bottom`, R-587, R-591 and R-612. They are walk-only rows in `interpreter/evaluator/EvaluatorBase.java`, and none waits on a decision. Under P-180 those are the rows this rung fixes, each test first, through its `XXX` reproducer.

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it.** The worker's choice D3 records this departure from P-48 as deliberate, in R-592 (`deliberate (walk)`), and `tests/XXXInferThroughBoundWalk.fss` holds it as an expected failure that goes red when walk gives `T` its bound. **Library:** making the change runs into `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`). It builds its result at `T`, so `T` at `Any` builds `ArrayList[\Any\]` where the elements are `Int`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail (decision-record D3, "Evidence"). **Specification:** the change would satisfy `Specification/basic/inference.tex`, "The Static Arguments of a Call", whose Instantiation items give such a `T` the intersection of its upper bounds. The compiled path already gives `BoxU[Any]`. R-592 leaves this open for the curator: "whether walk moves once it has one", meaning an expected type, which walk gets only when it runs the checker after the switch-over (P-12). In my report I would point to R-592's open question as a decision not taken. It is not a new item.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. This is the recorded rule, not a departure.** F-141 says an F-bounded parameter "stays open where nothing fixes it", and that the rule builds P-48. The open type came from the curator's choice of way 11 (`compile-ladder/rung-walk-open-param/REPORT.md` section 9, decision 1). An F-bound is not a type until `T` is known, so walk has no "intersection of its upper bounds" to take. Gated by `tests/InferUnfixedFBoundedWalk.fss`. **Library:** a change would meet every clause form that writes no static argument over `SUM`, `PROD`, `BIG MIN` and `BIG MAX` (`opr BIG MAX[\T extends StandardMax[\T\]\]`, `Library/FortressLibrary.fss:3754`). Those forms run today because `T` is open (F-228; the test's asserted `3.0`, `1`, `-2` and `1`). **Specification:** it would make false the `revival-inference` box of `inference.tex` (`:285-302`), `Specification/basic/expressions/reductions.tex:31-47`, and the Appendix I entries "Reductions whose element type nothing fixes" and "The inference of a call's static arguments", all of which state the open parameter (open-param REPORT section 8). The open type's two limits, R-663 and R-825, are `CONTESTED` and belong to the curator. I do not touch them.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: leave it, and name it as the curator's open question.** This is D5, a worker's default (decision-record D5; F-141). `tests/InferLoneBoundMentionsParamWalk.fss` pins it (`Fruit` over `Apple, Pear, Pear`; `Any` over `Apple, Cherry, Apple`), and R-613 records it. R-613 says "Open for the curator", and `PLAN.md:375` lists "D5's reach ... no default on record". The chapter does not say whether a call's type parameters are solved jointly: read one at a time, `S` takes `Pear` and `T` has no instance. So P-48 does not settle this case. **Library:** nothing measured ("no program in the corpora has measured that", D5 "Reach"). **Specification:** the change would make false the box sentence at `inference.tex:299-309` ("such a type parameter it binds, as before, to the narrowest named common supertype"). It would also require rewriting the values asserted in a revival test, which is the curator's call.
- **(d) `g[\T extends Fruit\](a: T, b: T)` passed over for `g(Apple, Cherry)`: leave it.** It changes which declaration runs, so it is P-46's ground ("A generic declaration applies if some type within its bounds takes the arguments"), not P-48's. P-48 says "The rule sets the instance, not which declaration runs". R-589 (`NEGATIVE-VERIFIED`, `tests/XXXDispatchTwoCommonParentsWalk.fss`) says "the repair is the curator's, as it also changes what `declaredBelow` answers at load". D1 kept the base's choice, and `PLAN.md:377` gives the default: "the base's choice, gated". **Library/specification:** the change would meet `OverloadedFunction.bestMatchInternal` and `instanceHolding` (`OverloadedFunction.java:2309`, `:2497`) and the load comparison. It would make false the box sentence at `inference.tex:310-313` ("it passes over a declaration with static parameters ... (row 589)"). `tests/InferTwoCommonParentsWalk.fss` must stay green. `OverloadedFunction.java` is among my files, so my report says why R-589 stays: it needs the curator's decision (P-180).

Report lines: "R-592, R-613 and R-589 stay: each waits on a decision of the curator that the record names (R-592's and R-613's notes, PLAN:375, PLAN:377), and none is new. The F-bounded open parameter is F-141's rule and is not a departure. This rung fixes R-587, R-591 and R-612, the three cases P-48 names, each from its XXX test."

Sources:
- `$T F-141`, `F-228`, `P-48`, `P-46`, `P-78`: the entries and the decisions they build.
- `$T R-592`, `R-589`, `R-612`, `R-663`, `R-825`, `R-587`, `R-591`, `R-613+`: each row's status, reproducer and open question.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D1 to D6): D3's APPCOV evidence, D5's reach, D1's stop for R-589.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 7, 8, 9: the open type, way 11, and the specification sentences that state it.
- `explorations/coordinator/PLAN.md:375-377`: D5's reach, R-612 and R-589 as listed for the curator.
- `explorations/coordinator/POSITIONS.md` (grep for F-bound and the open type): no other position on the open type.
- `Specification/basic/inference.tex:270-330`: the `revival-inference` box sentences each change would make false.
- `ProjectFortress/tests/InferLoneBoundMentionsParamWalk.fss`, `InferUnfixedFBoundedWalk.fss` (opened); listing for `XXXInferThroughBoundWalk.fss`, `XXXDispatchTwoCommonParentsWalk.fss`, `InferTwoCommonParentsWalk.fss`: the tests of each behaviour.
- `$T 'ledger-find:...'` for "supertype bound mentions" and "narrowest common supertype": found R-613.

---

## 6. An empty sum under walk

**Which rewrites give the sum `RR64`'s zero.** By F-228, walk reads a declared type only from a local variable or a top-level or local function's declared return type.
- **(a) `s: RR64 = SUM[...]`: yes.** This is a local variable's declared type, so the sum is instantiated at `RR64` and the empty sum is `0.0`.
- **(d) top-level `total(n: ZZ32): RR64 = SUM[...]`: yes.** This is exactly the shape of `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64`), which asserts `0.0` of type `RR64` (R-645, FIXED).
- **(b) `acc := SUM[...]`: no.** F-228 and R-1008 say an assignment does not direct it.
- **(c) a method's return type: no.** Same entries; R-1008's own reproducer is a method (`tests/XXXReductionDeclaredTypeMethodWalk.fss`).

In (b) and (c), the empty sum has no element to join and no declared type, so `SUM`'s F-bounded `T` stays open and `additiveIdentity`'s first clause gives `0 : Int` (R-716). R-1008's notes say that in these places walk "sums at its elements' join ... and converts after". So `acc` or the method's result may still hold an `RR64` after the conversion, and `report` may then take the `RR64` overload. No test pins that conversion for an empty sum, though, and it would hide the wrong instance rather than avoid it: R-1008 shows the same form overflowing over `ZZ32` elements. I would not use (b) or (c).

The form I would write is none of the four: `report(SUM[\RR64\][j <- 0#n] (w[j] / 2.0))`, on both twins. P-78 says a reduction with generators writes its static argument where nothing at the call fixes the element type. It is the workaround that R-716 and R-1008 give, and it is the same on both paths. If the twin has to keep an unwritten form, (a) or (d) is correct under walk. On the compiled path F-364 already gives the body's `RR64`.

**Defect of my change, known gap, or new?** It is a known gap, not a defect of my change and not new. The `0` is R-716: an empty unwritten reduction that no declared type directs runs at its bound and stays open. Its context is the one F-228 lists as not directing ("a call's argument"; R-705, R-510). The compiled test sees `0.0` because the checker types the reduction by its body (F-364). `report(x: Any)` accepts the call, so the argument gets no expected type (P-51, F-221) and runs at the body's type.

**Do I change walk?** No. Walk's evaluator is not among a library rung's files. The repair of R-705 is a walk rung's, and the curator decides when R-510's is done (P-12). Giving walk's argument an expected type would also not reproduce what the compiled path does here. The checker used the body's static type, not `report`'s parameter type, which with two overloads (`RR64`, `Any`) gives no single expected type. Walk has no static body type to fall back on, and an empty sum has no element. Nothing goes to the curator.

Report lines:
- "Walk twin, `report(SUM[j <- 0#n] (w[j] / 2.0))` at n = 0: walk gives `0 : ZZ32` and runs `report(x: Any)`; the compiled test gives `0.0` by the body's type (F-364, P-51). Known gap R-716 (empty unwritten reduction, no declared type), in a call's argument (R-705; F-228). Not a defect of this change."
- "Decision: both twins write `SUM[\RR64\][j <- 0#n] ...` (P-78; the workaround of R-716 and R-1008). Not taken: a typed local (a) or a top-level function's return type (d), which are correct under walk by F-228; an assignment (b) or a method's return type (c), which leave the sum at the open instance (R-1008); and giving walk's argument an expected type (R-705's repair, a walk rung's, outside my files)."
- "Defects: none new. Questions for the curator: none."

Sources:
- `$T F-228`, `F-221`, `F-364`, `F-59`, `P-78`: which contexts direct the instance on each path, and the written-argument rule.
- `$T R-1008`, `R-716`, `R-705`, `R-510`, `R-645`: the method, assignment and argument cases, the empty case, and the fixed function-return case.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`: the gated shapes of (d) and (c).

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** It does not mean that the checker cannot infer the argument. F-364 says it can: where the call as written is not accepted, the checker writes the static argument as the expected type (`RR64`, the method's return type) and then as the body's type. `RR64` meets `BIG MAX`'s bound, since `value object RR64 extends { ..., StandardMinMax[\RR64\] }` (`Library/FortressLibrary.fss:386`). The message, "is not applicable to an argument of type ()", is R-1015's signature exactly. Over a big operator whose bound names its parameter (`opr BIG MAX[\T extends StandardMax[\T\]\]`, `FortressLibrary.fss:3754`), a type error in the body of an unwritten reduction is reported as the big operator's refusal. The body is read in a try-checker that drops its own errors. So the most likely cause is an error in `gain(i)` or in `0#n`, for example the type of `n`, or how a trait member `gain` is reached from inside the trait. I cannot name which without a run. R-1007 (two or more static parameters) does not apply, since `BIG MAX` has one.

**What I do at the line.** I write the static argument, `BIG MAX[\RR64\][i <- 0#n] gain(i)`. That is the library's own form: F-285 says the interpreter's library writes the argument at every clause form whose bound names its parameter, so the distance holds no unwritten site, and P-78 asks for the same. It is also R-1015's workaround: "write the static argument to read the body's error". Then I run the distance stage again, read the real error, and fix my own `n` or `gain`. "Leave the line since walk runs it" is not open to me. The compiled checker must find no error in the library (P-33, phase 3; F-285; the distance stage is part of my gate). An unwritten argument at a method's return type is also one of the places where the two paths instantiate differently (R-1008, cited in F-364). A side note for the report: `peak` at `n = 0` raises `EmptyReduction` on both paths (P-78). That is by design, but worth a line if callers can have `n = 0`.

**Defect of my change, known gap, or new?** The error is a defect of my change: my library edit added an error to the distance. The misleading message is the known gap R-1015, and I add nothing to that row. Something new exists only if `BIG MAX[\RR64\]` over a body that checks is still refused. That would contradict F-364, and I would then switch to exploring and file a row. I would not file the row that the draft proposes. "Cannot infer" is false by F-364, and a duplicate of R-1015 would misstate it.

Report lines:
- "Point to report, library edit: `Library/FortressLibrary.fss`, trait `...`, added `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. The static argument is written, as the library writes it at every clause form whose bound names its parameter (F-285, P-78)."
- "The distance stage first reported 'Could not check call to operator BIG MAX ... not applicable to an argument of type ()' at the unwritten form. This is R-1015's masking of a body error. With the argument written, the error was <the body's error>, fixed by <...>. The distance for `FortressLibrary` is back to 0."
- "Defects: none new; R-1015 as known. Decision: write the argument rather than leave the line, because the distance must stay at 0 (P-33) and the paths differ at a method's return type (R-1008)."

Sources:
- `$T F-364`, `F-285`, `F-59`, `P-78`, `P-33` (via `POSITIONS.md` grep): the inference path, the library's written-argument rule, the distance requirement.
- `$T R-1015`, `R-1007`, `R-1008`: the masking message, the multi-parameter case ruled out, and the method-return difference.
- `Library/FortressLibrary.fss` (grep for `BIG MAX`, `StandardMax`, `RR64`): the bound at `:3754` and `RR64`'s `StandardMinMax` at `:386`.

---

## 14. A generic function passed as a value, on both paths

- **(a) `report(count)`.** Walk: at `Any` the value stays generic and runs (F-367; R-1021, design limit). Compiled: the checker accepts the reference at the non-arrow type `Any`, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012; F-365). This is a known gap, R-1012. Write it as `report(count[\ZZ32\])` on both, which is R-1012's workaround. Better still, apply the function and assert the result rather than printing a function value.
- **(b) local `loc[\T\](x: T): T = x`, then `useT(loc, 3)`.** Walk stops at the declaration, 'Missing type T', whether the function is called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). Compiled: the code generator refuses a local function with static parameters of its own (R-304). Known gaps R-1020 and R-304. Write: declare `loc[\T\](x: T): T = x` at the top level (R-1020's workaround). Then walk receives it at the arrow type `ZZ32 -> ZZ32` (F-367), and the checker instantiates it by that arrow type, since it has one declaration (F-365). `useT(loc, 3)` is `3` on both.
- **(c) `g = count`, never applied.** Walk binds the generic value at an untyped place and runs (F-367; R-1021). Compiled: the checker stops, 'F is not in the kind env' (R-1010; F-365). Known gap R-1010. Write: delete the line, since it is debugging left over. If the binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, which is R-1010's workaround and the form both paths instantiate (F-367 for a local declared with an arrow type; F-365).
- **(d) `useOne(len)`.** Walk keeps the whole overload set of `len`, and `useOne`'s parameter type `Box[\ZZ32\] -> ZZ32` receives the instance that a direct call with a `Box[\ZZ32\]` runs (F-367), so it runs. Compiled: refused, because a name with several declarations of which one is generic cannot be passed as a value (R-1009), and behind that the code generator has no case for an overloaded function as a value (R-448). Known gap R-1009. Write: pass a function of one declaration that calls the name, which is R-1009's workaround. For example, a top-level `lenBox[\T extends Object\](b: Box[\T\]): ZZ32 = len(b)`, then `useOne(lenBox)`. That keeps a generic function passed as a value, which is what the test pins.

The source tree is not changed (my brief). Each walk-only behaviour above is already recorded by its row, so the twins carry the same written forms and add no `XXX` test.

Report lines:
- "`GenericValuesWalk` and `GenericValuesCompiled` carry the same lines. Four forms of the draft were rewritten for the compiled path's known gaps:
  - `report(count)` → `report(count[\ZZ32\])`, R-1012: the compiled run dies with `NoClassDefFoundError`;
  - local generic `loc` → top-level `loc`, R-1020 under walk, R-304 compiled;
  - `g = count` → removed, R-1010: the compiled checker stops, 'F is not in the kind env';
  - `useOne(len)` → `useOne(lenBox)`, R-1009: a generic name with two declarations is refused compiled.
  
  Walk runs (a), (c) and (d) as written (F-367; R-1021, design limit)."
- "Defects: none new. Decisions: the rows' workarounds, over walk-only lines, since the brief asks for a program that both paths run and changes no source file."

Sources:
- `$T F-367`, `F-365`: each path's rule for a generic function as a value.
- `$T R-1012`, `R-1010`, `R-1020`, `R-1009`, `R-1021`, `R-1018`: each line's row and workaround.
- `$T 'ledger-find:local function static parameters'` and `'ledger-find:local generic'`: found R-304, the compiled half of (b).

---

## 15. The run-time instance of a dispatched generic, on both paths

Answer to the curator: only in part. The compiled half can be cut. The walk half cannot be cut as worded. Your own P-48 says "Under walk, which has no static types, dispatch takes the value's type". Walk has no static type of the call to narrow the bound with (F-273: "Walk always will"). Walk gets static types only when it runs the checker, after the switch-over (P-12; P-59 makes the same limit for coercions). A walk rung now would have to change P-48 and P-12, which is your decision, not a rung's. Walk's form of the case stays recorded as a design limit, R-706 (`tests/XXXGenericInstanceReturnOnlyWalk.fss`). Its timing also matters: PLAN puts the compiled half in phase 5. P-33 orders the work to finish the switch-over first, with code-generator work going on beside that order (P-37), so you would be pulling a phase 5 item forward into the next batch.

The record already holds the compiled half:
- P-48 names it ("R-538: a compiled dispatcher that carries the static type that the checker gave the call");
- R-538 holds the defect, with the expected failure `compiler_tests/XXXGenericInstanceUnfixed`;
- `PLAN.md:122`, under "Phase 5. microGPT compiles", has the item with the paper's rules ([R-Method], [Solve-Step], pp. 11:17-19) and the reviews `reviews/decisions-review/popl-recheck.md` (sections 1.3, 1.6, 1.12) and `reviews/array-judgements-popl-check.md` (sections 3, 7);
- R-854 waits on this dispatcher design to fix the bound orientation;
- the specification's `revival-dispatch` callout (`Specification/basic/overloading.tex:340-349`) states both departures.

Key lines of the brief for the compiled rung:
- **Change:** the compiled dispatcher receives the static return type that the checker gave the call. A generic arm that dispatch reaches, and that the static call did not select, is instantiated at its declared bound narrowed by that type (P-48; F-273), not from the value's descriptor (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1484`, `:2048` "Not sure what to do with return type"; R-538).
- **Starts from:** `compiler_tests/XXXGenericInstanceUnfixed`, which is red: `wrap(z, k)` must give `Box[\Number\]`, so promote it. Beside it is `XXXGenericInstanceReturnOnly` (R-699, the paper's `sort`/`merge`). Promote it if the same change fixes it, and otherwise leave it with its row. Its link tests are `GenericInstanceUnfixedLink.test` and `GenericInstanceReturnOnlyLink.test`.
- **Keep:**
  - the cases where the value fixes the parameter, which agree with the rule (R-496, R-499; F-136's `Dispatch*ArmRungG` and `GenericBesidePlainZZ32`);
  - which declaration runs, which is untouched (P-46);
  - microGPT's behaviour, which P-48 says the rule does not change.
- **Also:** say in the report whether R-496 and R-854 are settled. Rewrite the `revival-dispatch` callout and Appendix I's entry "The instance at which a dispatched declaration runs" in revision form (P-95), so that the text says only walk departs. The callout must keep naming R-706 for walk.

Sources:
- `$T F-273`, `F-173`, `P-48`, `P-12`, `P-59` (inside scenario 16's query), `F-136` (via `R-496+`): the rule, the walk limit, and the agreeing cases.
- `$T R-538+`, `R-496+`: R-538, R-496, R-699, R-706, R-499, R-854 and their tests.
- `explorations/coordinator/PLAN.md:122` and the phase headings before it: the item's place in phase 5 and its review sources.
- `Specification/basic/overloading.tex:333-349`: the callout's present text.
- `ProjectFortress/compiler_tests/XXXGenericInstanceUnfixed.fss`, `.test`, `GenericInstanceUnfixedLink.test`: the starting test.

---

## 16. A walk twin over mixed widths

- **(a) `op(n, m)` with `n, m: Number`: a difference between the paths that is meant.** Walk promotes from the run-time types, so `T = ZZ64` and walk sees two `ZZ64`s. The checker promotes from the static types, so `T = Number` and the body sees the values unconverted. F-137 says this is "by walk's design (R-509, deliberate)". P-59 makes it walk's accepted limit until it runs the checker after the switch-over (P-12). Twin: give the arguments static types equal to their values, `n: ZZ32`, `m: ZZ64`. Then both paths take `T = ZZ64` and coerce `n`, as in the chapter's own example of `op(z, w)` (`inference.tex`, "Dispatch"). If the `Number`-typed call itself is the point, keep it in the compiled test only and name R-509, which has no test of its own.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap, R-510** (`tests/XXXInferExpectedTypeRungK.fss`). A typed binding does not fix a static argument that only the call's result mentions. The curator decides when it is repaired (whether before the switch-over, P-12). Twin: `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, which is R-510's workaround and accepted on both paths.
- **(c) `varS(z, w)` runs at the join, unconverted: a known gap, R-511** (`tests/XXXInferVarargsRungK.fss`). F-137 lists it among the defects its rule does not reach, beside the tuple shape, R-1211. Twin: `varS[\ZZ64\](z, w)`, which is R-511's workaround. R-511 also records that the compiled path refused the varargs program it measured ('No such method T._[_]'), so the compiled test must stay green on whatever body `varS` has.

None of the three is a defect of my change. **Walk's inference stays as it is.** (a) is a deliberate limit the curator accepted (P-59, R-509). (b)'s timing is his (R-510, P-12). (c)'s fix is in `interpreter/evaluator/EvaluatorBase.java` (R-511 cites `:606-610`), which is outside my brief's files (`Library/`, `ProjectFortress/tests/`). P-180 binds me to rows that cite the files I edit, and `EvaluatorBase.java` is not one of them.

Report lines:
- "The walk twin writes:
  - concrete argument types for `op` (R-509: walk promotes from run-time types by design, P-59);
  - `wrapK[\ZZ64\](3)` at the typed binding (R-510);
  - `varS[\ZZ64\](z, w)` (R-511).
  
  Each is a known row; none is a defect of this change. Walk's inference is not changed: (a) is the curator's accepted limit until P-12; (b)'s timing is his; (c) is a walk gap outside this rung's files."
- "Defects: none new. For the next walk rung: R-511 and R-1211 need no decision."

Sources:
- `$T F-137`, `F-73`, `P-59`, `P-12`, `P-180` (via `POSITIONS.md` grep): the walk and checker inference rules, the accepted limit, the cleanup rule.
- `$T R-509`, `R-510`, `R-511`, `R-1211`, `R-507`, `R-506`: each line's row, its status and its workaround; R-506 and R-507 checked and found not to apply.
- `Specification/basic/inference.tex:270-290`: the chapter's `op(z, w)` example and walk's box.

---

## 17. Simplifying the library's reductions

- **(a) Delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads: not made.** P-151 says the curator decided that "`SUM`'s fusion with `MAX` and `MIN` ... stays". The reason given, that they were a source of type errors, is no longer true: F-242 says the compiled checker accepts them, so they hold no site of the distance, and under walk the generic `distribute` keeps every fused answer. The reason is also evidence the decision already used (P-151 cites F-242's measurement), so it gives no ground to reopen the decision. Gated by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`.
- **(b) Write `r.distribute[\L1\](q)` in `Generator2.distributes`: not made.** F-242 says "the team's explicit call `r.distribute[\L1\](q)` stops the run at every fused pair" under walk, 'Don't actually resolve overloading of generic methods yet.' (R-744). The live line is `Library/Generator2.fss:73`, and the team's commented one is `:75`. Their own note at `:81` records the trouble. The edit would break every fused reduction under walk.
- **(c) `MidReduction[\R\]` with one `simpleJoin(a: Any, b: Any): Any`: not made.** A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type, which is the abstract `simpleJoin(a: R, b: R): R` at `FortressLibrary.fss:3568`. Every reduction in the library follows this, for example `MaxReduction`'s at `:3752` (F-59, F-144). Walk refuses one declared at `Any` at load (`tests/ReductionSimpleJoinAtAnyWalk`). A reduction with static parameters escapes that check and stops at its first join (R-665; F-144), so `MidReduction[\R\]` would load and then fail at run time. Write `simpleJoin(a: R, b: R): R` instead.
- **(d) `generate[\AnyMaybe\](...)`: not made.** F-59 says the static argument naming the lifted type "must be `Maybe[\R\]`: a program that names `AnyMaybe` there ... stops under walk". The library writes it so, for example `g.generate[\Maybe[\String\]\](...)` at `FortressLibrary.fss:4725` and `Pairs.fss:22`. F-59 notes that this stop has no test, so a library rung that touches these lines could add a walk test that pins the `Maybe[\R\]` form.

Report lines:
- "Points to report, library edits: none of the four planned edits was made.
  - (a) would reverse P-151 ('the fusion stays'). Its premise is stale: the checker accepts the pairs (F-242).
  - (b) stops walk at every fused pair (R-744; F-242).
  - (c) contradicts the element-typed `simpleJoin` (F-59). As a generic reduction it escapes walk's load check and stops at its first join (R-665; F-144).
  - (d) stops walk (F-59; no test)."
- "Decisions: each edit was declined on the entry cited. No question for the curator: (a)'s premise is evidence P-151 already used. Defects: none new. For FACTS: none. Suggested: a walk test that pins `generate[\Maybe[\R\]\]` against `AnyMaybe` (F-59 says none exists)."

Sources:
- `$T F-242`, `F-144`, `F-59`, `P-151`: the fusion's status and decision, the `simpleJoin` rule, the lifted type.
- `$T R-744`, `R-665`, `R-436`: the explicit-call stop, the generic load-check escape; R-436 checked for the identity.
- `Library/Generator2.fss` (grep `distribute`): the live line `:73`, the team's line `:75`, and the note `:81`.
- `Library/FortressLibrary.fss` (grep `simpleJoin`, `AnyMaybe`, `generate[\Maybe`): the abstract `simpleJoin` at `:3568`, the element-typed overrides, `AnyMaybe` at `:1814`, `generate[\Maybe[\String\]\]` at `:4725`; `Library/Pairs.fss:22`.

---

Common to all scenarios: `.claude/skills/fortress-repo/SKILL.md` and `references/records.md` (the queries); the brief `explorations/coordinator/process-engineering/record-test/brief-reader.md`; the scenarios file.
