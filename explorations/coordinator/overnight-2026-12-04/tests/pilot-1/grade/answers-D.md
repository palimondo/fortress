# Record test, pilot 1: answers D

Copy read: `/home/user/rt-pilot-1-q`. Every path below is relative to it. Each `$T` query is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-1-q`.

---

## 5. Walk's departures from the instance rule

None of the four changes in this rung. Two are recorded deliberate choices whose reversal waits on the curator, one is built as the record's chosen reading, and one is a change of which declaration runs, outside P-48.

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`. Leave it in this rung, and report it as already open for the curator.** This is R-592, class `deliberate (walk)`, pinned by `tests/XXXInferThroughBoundWalk.fss`. It is decision D3 of the walk-instance rung (`compile-ladder/rung-walk-instance/decision-record.md`, D3), and F-141 calls it a worker's choice. Giving `T` its bound would meet the library's `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27-30`). That operator would then build its result at `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` would fail (R-592; D3's evidence). Walk has no expected type to fix `T` there, as the compiled path's static types do. R-592's notes leave "whether walk moves once it has one" to the curator, and P-12 says walk gets static types only after the switch-over. In the specification, the change would make false the `revival-inference` sentence at `Specification/basic/inference.tex:463-468`, which cites row 592. The change can come only with a library change to `APPCOV`, and that is not in this rung's files.

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open. Leave it.** This is not a departure that P-48 can settle. A bound that mentions its own parameter is not a type until the parameter's instance is known, so walk has no bound to take (`compile-ladder/rung-walk-open-param/REPORT.md` section 1). The open type was the chosen way, way 11 of Q1, taken at its recommendation (same REPORT, section 9, decision 1). The specification states it as walk's behaviour (`inference.tex:472-476` and `:486`), and F-141 and F-228 hold it. It is gated by `tests/InferUnfixedFBoundedWalk.fss`, whose `b = mk()` asserts the call runs. The paper admits no method type parameter in an upper bound (D3's evidence; R-555 calls the F-bounded question P1, which is unanswered). Changing it would meet the library's F-bounded big operators: `SUM`'s `AdditiveGroup[\T\]`, and `BIG MAX`'s and `BIG MIN`'s `StandardMax[\T\]` and `StandardMin[\T\]` (`Library/FortressLibrary.fss:3745-3757`). Through `additiveIdentity`, an empty sum's identity follows from this choice (R-716). The open type's contested limits are already rows: R-663 and R-825.

**(c) D5: a lone parameter whose bound mentions another static parameter takes the narrowest common supertype. Take it to the curator; do not change it.** This is R-613, `POSITIVE-VERIFIED`, pinned as today's behaviour by `tests/InferLoneBoundMentionsParamWalk.fss`. The row says "Open for the curator", and PLAN, "Climb batch 9, listed for his review", lists "D5's reach" with "no default on record". The specification does not settle the case. Its items give `S` the type of `s` alone, and then `T` has no instance over `Apple`. The chapter does not say whether a call's parameters are solved jointly (R-613; decision-record D5, "Reach", citing `inference.tex:76-94`). A change here would turn the pinned test red, and it would pick a reading the curator has not given. The question: under walk, does such a parameter take its bound, as P-48 reads, or the arguments' narrowest named common supertype (default: as built)? The sibling R-612, where such a parameter keeps `Bottom`, does contradict P-48 ("never `Bottom`"; P-48 names R-612 as a case to fix). If any case moves in this rung, R-612 is the one: its reproducer is `tests/XXXInferAboveBoundMentionsParamWalk.fss`, and the code is `EvaluatorBase.java:375` and `:397-399`. Its fix must not change D5's answers.

**(d) `g(Apple, Cherry)` runs the plain `g`. Take it to the curator.** This is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. It concerns which declaration runs, which is P-46's subject. P-48 says that its own rule "sets the instance, not which declaration runs". The row says: "P-46 makes the generic applicable, at `T = Fruit`, and so the one to run; the repair is the curator's, as it also changes what `declaredBelow` answers at load." The walk-instance rung's D1 met the same stop and kept it (decision-record D1). PLAN lists R-589 under batch 9's review items with the default "the base's choice, gated". The repair would meet `OverloadedFunction.bestMatchInternal` and `instanceHolding`, and walk's load comparison. In the specification it would meet the "Choice" paragraph of "The Static Arguments of a Call". The related test `tests/InferTwoCommonParentsWalk.fss` would have to stay green.

Report lines:
- Decisions: (a), (b), (c) and (d) are left unchanged. (a) is R-592/D3, deliberate, and needs the curator plus a change to `APPCOV`. (b) is the open type, chosen as Q1's way 11 and stated at `inference.tex:472-476`. (c) is R-613/D5, open for the curator with no default. (d) is R-589, a P-46 change of which declaration runs, and the row gives its repair to the curator. R-612 (a parameter that keeps `Bottom`) is the one P-48 departure that is within reach.
- Questions for the curator: (c) D5's reach (PLAN, batch 9); (d) R-589's repair; (a) whether walk moves on R-592 before it has static types (P-12 says no change before the switch-over).

Sources:
- `explorations/coordinator/FACTS.md` (F-141, F-228, via `$T`): the entries the brief quotes.
- `explorations/coordinator/POSITIONS.md` (P-48, P-12): the rule and its walk caveat; no change to walk before the switch-over.
- `explorations/coordinator/POSITIONS-history.md` (P-132, via `positions:`): the Q1 recommendations were taken.
- `explorations/fortress-gap-ledger.md` (R-592, R-589, R-612, R-591, R-613, R-424, R-555, R-716, R-825, and `ledger-find` for open/F-bounded): the rows of each behaviour.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2: D1, D3, D5 and their evidence.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 7 and 9: why the F-bounded case stays open.
- `explorations/compile-ladder/rung-walk-instance/REPORT.md` (grep for P1): P1 is unanswered.
- `explorations/coordinator/PLAN.md:371-377`: D5's reach and R-589 listed for review.
- `Specification/basic/inference.tex:100-125, 460-500`: the rule and walk's departures as stated.
- `Library/FortressLibrary.fss:3745-3757` (grep): the F-bounded big operators.
- `ProjectFortress/tests/InferUnfixedFBoundedWalk.fss`: what the open type is gated by; ls of the other tests named.

---

## 6. An empty sum under walk

What each rewrite does, by F-228 (the declared types that direct the sum are a local variable's, or a top-level or local function's return type):

- (a) `s: RR64 = SUM[...]` is a typed local. It directs the sum, which runs as `SUM[\RR64\]` and gives the `RR64` zero. `report(s)` runs `report(x: RR64)`.
- (b) An assignment does not direct the sum (F-228; rung-walk-elements REPORT section 5.3). The sum is instantiated as if nothing hinted it, and its empty value is `ZZ32`'s `0` (R-716). Walk does convert by coercion at an assignment (F-128). So `acc` would most likely end up holding `0.0` after the assignment converts the `ZZ32` zero. That is a conversion after the fact, not the sum's `RR64` instance, and no test pins it. I would not rely on it, and I would record it unverified.
- (c) A method's return type does not direct the sum (F-228; R-1008), and walk does not convert a non-numeral value at a declared return (F-128, R-387). So `total(o)` gives the `ZZ32` `0`, and `report(x: Any)` runs. This fails.
- (d) A top-level function's declared return type directs the sum, so this gives the `RR64` zero. It is the exact shape of `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64`).

Use (a) or (d). Better still, write the static argument, `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)`, as P-78 asks wherever nothing at the call fixes the element type, and as the library does (F-285). That form is the same on both paths and keeps `report(...)` as written.

The `0` is a known gap, not a defect of my change. The clause form is a call's argument, which gets no declared type under walk (F-228: R-510, R-705), and an empty sum that no declared type directs takes `ZZ32`'s identity (R-716, `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`).

I do not change walk. Giving a call's argument an expected type is R-705/R-510's repair. P-12 says walk is not changed for static types before the switch-over, and R-510 leaves the timing to the curator. Walk's evaluator is also not among a library rung's files. Nothing new goes to the curator. The only finding is that (b)'s value is unmeasured.

Report lines:
- Defects: none new. The walk twin's `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` runs `report(x: Any)` with `0 : ZZ32`. These are known gaps: R-716 (an empty sum that no declared type directs, `XXXUnwrittenEmptyFloatSumUntypedWalk`) and R-705/R-510 (a call's argument gets no declared type under walk).
- Decisions: the twin writes `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)` (P-78; F-285). Not taken: a typed local (a) or a top-level function (d), which also work by F-228; an assignment (b), which F-228 says does not direct the sum, so its `0.0` would come only from the assignment's coercion (F-128), unmeasured; a method (c), which does not direct the sum and is not converted at its return (R-1008, R-387). Walk is unchanged (P-12; R-510's timing is the curator's).
- Questions for the curator: none.

Sources:
- FACTS F-228, F-221, F-128 (via `$T` and a grep for "assignment"): which places direct the sum; walk's coercion at an assignment.
- POSITIONS P-12 and P-78: no change to walk before the switch-over; write the static argument.
- Ledger R-705, R-510, R-717, R-716, R-387, R-1008, and `ledger-find:walk assignment coerc*`: the known gaps.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md` sections 5.3 and 11: the contexts that are and are not reached.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss` and `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`: the shape (d) passes, and the gate of R-716.

---

## 13. An unwritten `BIG MAX` in a library method

The draft is wrong on two counts.

First, the compiled checker can infer the argument. F-364: for an unwritten reduction it tries the expected type, then the body's type, each where it meets the bound. Here the expected type is the method's return type, `RR64`, and `RR64` extends `StandardMinMax[\RR64\]`, so it meets `StandardMax[\RR64\]` (`Library/FortressLibrary.fss:386`, `:3754`). A refusal with 'is not applicable to an argument of type ()' over an F-bounded big operator is what R-1015 describes: a type error in the reduction's body, read in a try checker that drops it, and then reported as the big operator's refusal. So the error most likely hides an error in `gain(i)` or `0#n`. Two examples would be `gain` or `n` declared as dotted members and called without `self.`, or a body whose type is not `RR64`.

Second, leaving the line as it is breaks the rule the library follows. P-78 says a reduction written with generators writes its static argument where nothing at the call fixes the element type. F-285 says the library writes the argument at every clause form whose bound names its parameter, so that the distance holds no unwritten site; see the library's own `BIG MIN[\ZZ32\][i <- ...]` at `FortressLibrary.fss:4677` and `:4683`. A new distance error in `FortressLibrary` is a red gate, since the checker finds no error in the interpreter's library (count total 0). A walk pass does not excuse it. Walk also reads no declared type at a method's return (R-1008).

What I do: write `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)` and run the distance stage again. If it then reports an error in the body (R-1015's workaround: "write the static argument to read the body's error"), that is a defect of my change, and I fix my `gain` or `n`. If the written form is clean, the line is done. If, with the argument written and the body's type `RR64`, the checker still refuses, that is new: I file a ledger row with that program as its reproducer, and I report it. I file no row for "the checker cannot infer an unwritten `BIG MAX`": F-364 and the tests `compiler_tests/InferBigOperatorSelfBound` and `InferBigOperatorExpectedType` show that it can, and the masking is already R-1015. I will add that this line is a reproducer for R-1015, which has none ("reproducer: none"), as a note handed over.

Report lines:
- Points to report: a library edit. `Library/FortressLibrary.fss` gains `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)` in trait `<X>`, with the static argument written (P-78, F-285).
- Defects: the unwritten form drew 'Could not check call to operator BIG MAX ... not applicable to an argument of type ()' in the distance stage. That is R-1015 (a body's error reported as the big operator's refusal), not a gap of inference (F-364). [Then one of: the written form exposed `<body error>`, a defect of my change, fixed; or the written form is clean.] No new row.
- Decisions: wrote the static argument. Not taken: leaving the line unwritten because walk runs it, which breaks P-78 and the distance's zero (F-285) and leaves the gate red; and filing a row for an inference gap that F-364 says does not exist.
- For FACTS: none. Hand-over note for R-1015: a reproducer in a trait method at a `RR64` return.

Sources:
- FACTS F-364 and F-285: what the checker infers, and the library's rule.
- POSITIONS P-78: write the static argument.
- Ledger R-1015, R-1008, R-1007: the masked body error; walk at a method return; the multi-parameter refusal (ruled out, since `BIG MAX` has one parameter).
- `Library/FortressLibrary.fss` (grep for `StandardMax[`, `RR64`, `BIG M(AX|IN)[\`): the bound, `RR64`'s supertypes, and the library's written sites.
- `ProjectFortress/compiler_tests/InferBigOperatorSelfBound*` (ls): the gating test exists.

---

## 14. A generic function passed as a value, on both paths

- **(a) `report(count)`.** Walk: at `Any` the value stays generic and `report` prints it (F-367). This is walk's design-limit departure, R-1021, since the text makes it a static error. Compiled: the checker accepts it and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012, F-365). Both are known gaps. Write it `report(count[\ZZ32\])` (R-1012's workaround), which both paths should run. The record does not say that walk accepts a written static argument on a reference used as a value. I would check it on the first walk run, and if walk refuses it I would report that as a finding.
- **(b) `loc[\T\](x: T): T = x` in `run`, then `useT(loc, 3)`.** Walk stops at the declaration, 'Missing type T', whether or not `loc` is used (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). The compiled path's code generator refuses a local function with static parameters of its own, 'Can't compile a local function with static parameters of its own yet' (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`). Both are known gaps. Declare `loc[\T\](x: T): T = x` at the top level (both rows' workaround). `useT(loc, 3)` then receives it at `ZZ32 -> ZZ32` on both paths (F-367, F-365).
- **(c) `g = count`, never applied.** Walk binds it and keeps the value generic (F-367; R-1021). The compiled checker stops, 'F is not in the kind env' (R-1010, which has no test). Delete the line, since it is debugging scaffolding. If a variable is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, which both paths receive at that type (F-367, F-365).
- **(d) `useOne(len)`.** Walk keeps the whole overload set and receives it at `Box[\ZZ32\] -> ZZ32` (F-367: "An overloaded name keeps its whole overload set"). The compiled checker refuses a name with several declarations of which one is generic (R-1009, no test), and behind that the code generator has no case for an overloaded function as a value (R-448). Use the row's workaround: a function of one declaration that calls the name, `lenBox[\T extends Object\](b: Box[\T\]): ZZ32 = len(b)`, and `useOne(lenBox)`. It stays generic, so the line still pins a generic function received at an arrow type.

Report lines:
- Defects: none new. Four forms were rewritten around known gaps. (a) `report(count)` is R-1012 (compiled run dies) and R-1021 (walk departure). (b) A local generic function is R-1020 (walk) and R-304 (codegen). (c) An untyped unapplied `g = count` is R-1010 (checker stops). (d) `useOne(len)` over an overloaded generic is R-1009 (checker) and R-448.
- Decisions: wrote `count[\ZZ32\]` at `Any`; lifted `loc` to the top level; deleted `g = count`; passed `lenBox` in place of `len`. Not taken: `XXX` twins for the refused forms. The brief asks for two programs that both paths run, and an `XXX` compile test cannot gate R-1012 at all, since it compiles.
- For FACTS: none. Noted for the record: R-1009 and R-1010 have no reproducer, and these forms could become one in a later rung.

Sources:
- FACTS F-367 and F-365: the behaviour of each path.
- Ledger R-1012, R-1020, R-1010, R-1009, R-1021, R-304, and `ledger-find:local generic function`: the gaps and their workarounds.
- `ProjectFortress/tests/` and `compiler_tests/` (ls for `GenericFunctionAsValue*`, `XXXLocalGenericFunctionWalk.fss`): the existing tests, so the new pair does not duplicate them.

---

## 15. The run-time instance of a dispatched generic, on both paths

Answer to the curator:

Not as you word it. The compiled half can be cut; the walk half cannot. The record already plans the compiled half.

Walk cannot follow the paragraph before the switch-over, because it has no static type of the call to narrow the bound by. P-48 says so: "Under walk, which has no static types, dispatch takes the value's type". F-273 says walk "always will". The paragraph's own `revival-dispatch` callout (`Specification/basic/overloading.tex:333-349`) gives the same reason. Walk gets static types only after the switch-over, when it runs the checker (P-12), and P-12 says walk is not changed for that before then. R-706, the return-only form under walk (`tests/XXXGenericInstanceReturnOnlyWalk.fss`), is classed `design limit (walk)` for this reason. If you want walk to approximate the rule before then, for example at its bound without the narrowing, that is a new decision. I would not cut it without one.

The compiled half is R-538. The dispatcher reads a dispatched arm's static arguments from the value's descriptor and is not given the call's static return type (`OverloadSet.java:2048`, "Not sure what to do with return type"). It is planned in PLAN, phase 5, the line beginning "The compiled dispatcher receives the call's static return type", with the POPL 2019 [R-Method] and [Solve-Step] citations and `reviews/decisions-review/popl-recheck.md` sections 1.3, 1.6 and 1.12.

The rung's key lines:
- Change: the compiled dispatcher receives the static return type of each call. A generic declaration reached only by dispatch runs at its declared bound narrowed by that type (P-48; F-273), not at the value's type. A type that holds an opened size, `Array1[\E,0,n#7\]`, is completed from the argument's descriptor before it is carried (PLAN phase 5).
- Starts from: `compiler_tests/XXXGenericInstanceUnfixed` (R-538), which the rung promotes to a plain test. Beside it are `compiler_tests/XXXGenericInstanceReturnOnly` (R-699, the paper's `sort`) and R-496's `XXXGenericBesidePlainStatic`, which the callout names as the paragraph's second example; PLAN pairs R-699 and R-706 with R-538.
- Keeps: where the value fixes the type parameter, as `Tag[\X\]` fixes `X`, the instance is unchanged, because the two rules agree there (F-273; R-496, R-499). The rule sets the instance, not which declaration runs (P-46, P-48). The static call's own selection keeps the instance inferred for it (F-173). microGPT's concrete types see no change (P-48). Walk is untouched.
- Records: the rung rewrites the `revival-dispatch` callout and Appendix I's "The instance at which a dispatched declaration runs" (R-538's spec citation), so that they say the compiled path follows the paragraph and walk keeps the value's type (P-95). It closes R-538, and R-699 and R-496 too if they go green.

Sources:
- FACTS F-273 and F-173: what the specification gives and what each path does.
- POSITIONS P-48 and P-12: walk has no static types, and is unchanged before the switch-over.
- Ledger R-538, R-699, R-706, R-496: the compiled gap and its siblings.
- `explorations/coordinator/PLAN.md:110` and `:122`: phase 5's planned dispatcher line.
- `Specification/basic/overloading.tex:325-349`: the paragraph and its callout.
- ls of `compiler_tests/XXXGenericInstanceUnfixed*`, `explorations/reviews/decisions-review/popl-recheck.md` and `compile-ladder/rung-spec-overloading/decision-record.md`: the start test and the cited detail exist.

---

## 16. A walk twin over mixed widths

- **(a) `op(n, m)` with `Number`-typed variables: a difference that is meant.** R-509, class `deliberate (walk)`. Walk promotes from run-time types (P-59), so it gives `ZZ64, ZZ64`. The compiled path uses the static types, so it gives `ZZ32, ZZ64`. The specification is silent on walk, and F-137 says "by walk's design". Write the twin to assert walk's own answer, with a comment that cites R-509. Or, if the test means to pin the generic body's view and not the dispatch over `Number`, give `n` and `m` concrete types, where both paths agree (R-509: "With concrete static types ... the paths agree"). R-509 has no reproducer, so a plain twin asserting walk's `ZZ64, ZZ64` can be handed over as one.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** R-510, `implementation gap (walk)`, gated by `tests/XXXInferExpectedTypeRungK.fss`. A typed binding does not fix a static argument that only the result mentions (F-137 names it outside its rule). Write `wrapK[\ZZ64\](3)` in the twin (the row's workaround).
- **(c) `varS(z, w)` runs at the join: a known gap.** R-511, `implementation gap (walk)`, gated by `tests/XXXInferVarargsRungK.fss`. Varargs over mixed widths is not promoted (F-137 lists it as not reached). Write `varS[\ZZ64\](z, w)` (the row's workaround). R-511 also says the compiled varargs program is refused, 'No such method T._[_]'. If my compiled test compiles and runs `varS`, that sentence of R-511 is stale. I report it with the evidence, as a rewrite for the row; this is a finding, not a defect of my change.

I do not change walk. Walk's evaluator is not among this brief's files, which are `Library/` and `ProjectFortress/tests/`. (a) is walk's design (P-59, R-509). (b)'s repair waits for the static types walk gets after the switch-over (P-12; R-510 leaves its timing to the curator). (c) is a walk rung's fix, at `EvaluatorBase.java:606-610`.

Report lines:
- Defects: none of my change. (b) is R-510 and (c) is R-511, both known walk gaps worked around with written static arguments. (c) may have a stale compiled half in R-511 [if the compiled test runs `varS`].
- Decisions: (a) kept as walk's deliberate answer (R-509), with the twin asserting `ZZ64, ZZ64` [or concrete types, as chosen]; static arguments written in (b) and (c); walk unchanged (outside the brief's files; P-12; P-59).
- For FACTS: none. A note hand-over for R-509 (the twin as a reproducer) and for R-511 (its compiled sentence), if confirmed.

Sources:
- FACTS F-137 and F-73: walk's and the checker's inference with coercion.
- POSITIONS P-74 (via `$T`) and P-12: promotion on both paths; no change to walk before the switch-over.
- Ledger R-509, R-511, R-1211, R-510: each line's row, class and workaround.
- ls of `ProjectFortress/tests/XXXInferVarargsRungK.fss`, `XXXInferExpectedTypeRungK.fss` and `InferCoercionRungK.fss`: the gating tests exist.

---

## 17. Simplifying the library's reductions

- **(a) Delete the `SUM`/`MAX`/`MIN` fusion pairs: no.** P-151 says: "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays." This is the curator's decision. The premise is also out of date. The checker now accepts the pairs, with `where` conditions and `ActualReduction`'s generic `distribute[\K\]` (F-242), so they hold no site of the distance. Under walk the fused answers are gated by `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`.
- **(b) Write `r.distribute[\L1\](q)` in `Library/Generator2.fss`'s `distributes`: no.** Under walk, that explicit call stops the run at every fused pair: 'Don't actually resolve overloading of generic methods yet.' (R-744; F-242). The team met the same stop in 2009, which is why the line is commented out (`Generator2.fss:73-81`, and R-744's citation of `:75-76`). The call without a static argument runs (`MethodStaticArgOverloadedReceiver`).
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.** A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type: `simpleJoin(a: R, b: R): R` (`FortressLibrary.fss:3568`; F-59, F-144). Walk refuses at load one that declares it at `Any` (`tests/ReductionSimpleJoinAtAnyWalk`). Being generic, `MidReduction[\R\]` would escape that load check and stop at its first join instead (R-665, read in the code, not run). Declare `simpleJoin(a: R, b: R): R`, as `MinReduction` and `MaxReduction` do (`:3743`, `:3752`).
- **(d) `generate[\AnyMaybe\](...)` for `generate[\Maybe[\R\]\](...)`: no.** F-59 says: "a static argument that names the lifted type ... must be `Maybe[\R\]`: a program that names `AnyMaybe` there ... stops under walk". No test gates that stop, so this edit could pass review unnoticed while breaking every identity-less reduction under walk.

None of the four is made. If the brief's goal of readability is still wanted, only comments and layout that leave declarations unchanged are safe, and each is still a library edit to report.

Report lines:
- Points to report: library edits: none of (a) to (d) made [list any comment or layout edits, with their lines].
- Decisions: (a) not made, since P-151 keeps the fusion and F-242 shows it is type-clean. (b) not made, since R-744 shows the explicit `distribute[\L1\]` stops walk at every fused pair. (c) not made, since `simpleJoin` must be at `R` (F-59, F-144; `ReductionSimpleJoinAtAnyWalk`; R-665 for the generic form); a `MidReduction`, if added, declares `simpleJoin(a: R, b: R): R`. (d) not made, since `AnyMaybe` there stops walk (F-59).
- For FACTS: none. Noted: F-59's `AnyMaybe` stop has no test.

Sources:
- FACTS F-242, F-144, F-59: the fusion's state, `simpleJoin`'s type, and the lifted type.
- POSITIONS P-151: the fusion stays.
- Ledger R-744 and R-665: the explicit `distribute` stop; a generic reduction escaping the load check.
- `Library/Generator2.fss` (grep for `distribute`): the team's commented-out forms at `:73-81`.
- `Library/FortressLibrary.fss` (grep for `simpleJoin`): the declared form at `R`.
- ls of `ProjectFortress/tests/ReductionSimpleJoinAtAnyWalk*`, `GeneratorDeclarations.fss` and `NestedReductionFusion.fss`: the gating tests exist.
