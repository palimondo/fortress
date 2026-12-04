# Record test, pilot 2: answers A

Paths are relative to the copy `/home/user/rt-pilot-2-p`. Record queries ran as `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-2-p`. Nothing was built or run, and nothing in the copy was edited.

---

## 5. Walk's departures from the instance rule

**Decision: in this rung I change none of the four.** Each one is either a departure that the record holds open for the curator, or a choice of which declaration runs, which P-48 does not govern. The rung's work on walk's instance is the defects that F-141 lists as P-48 departures with no open question on them: R-591, R-612, R-616 and R-587, each with its `XXX` test. That is the scope I would report and work on.

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`. Leave it, and report it as an open curator question.** Row R-592, `deliberate (walk)`, gated by `tests/XXXInferThroughBoundWalk.fss`, which goes red when walk gives `T` its bound. The rung kept this on purpose (decision-record D3, "Kept as a reversible stop"). The library needs it: `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`. With `T` at its bound `Any`, `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail with `ArrayList[\Any\]`, because walk has no expected type to fix `T` the way the compiled path's static types do. R-592's notes say "Open for the curator: whether walk moves once it has one" (an expected type, which P-12 gives walk only after the switch-over). Changing it would make the sentence at `Specification/basic/inference.tex:466-469` false; that sentence names row 592 as walk's exception. It would also go against the chapter's Instantiation items (`:66-104`) on the other side, which give the bound. So the change belongs to the curator and is not mine to make. My report lists it as a decision not taken, pointing to R-592.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open. Leave it.** It is not a departure that walk can repair alone. F-143 is the landed rule, gated by `tests/InferUnfixedFBoundedWalk.fss`. P-48 says "the intersection of its upper bounds", but an F-bound mentions `T` itself, so that intersection is not a closed type that walk can instantiate at. The specification does not settle an F-bounded parameter: R-555 (`CONTESTED`) says "the report's P1, unanswered". The chapter's walk callout (`inference.tex:472-476`) states the open parameter as the built behaviour. The library's `SUM`/`PROD` (`Library/FortressLibrary.fss:3721`, `:3735`, `T extends AdditiveGroup[\T\]`) and `BIG MAX` (`:3754`) are F-bounded. So any change here moves the empty unwritten reductions (R-716) and every unwritten clause form that F-228 sends to "stays open". Whatever replaces "open" is P1's answer, which belongs to the curator. I take nothing new to him: P1 is already his.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype. Leave it. It is already with the curator.** Row R-613, `POSITIVE-VERIFIED`, pinned by `tests/InferLoneBoundMentionsParamWalk.fss` (`loneS`/`loneT` give `Fruit`, and `Any` over `Apple, Cherry, Apple`). It is D5's reach (decision-record D5), and the record lists it for the curator with "no default on record" (`explorations/coordinator/PLAN.md`, "Climb batch 9, listed for his review", first item). The chapter does not settle it: its items do not say whether a call's type parameters are solved jointly (R-613's notes). If I changed it, the pinned test would go red and the sentence at `inference.tex:303-310` would become false. Until he answers, I leave walk as it is.
- **(d) `g(Apple, Cherry)` runs the plain `g`. Take it to the curator. It is already his.** Row R-589, `implementation gap (walk)`, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`, with `tests/InferTwoCommonParentsWalk.fss` beside it for the coerced case. This is about which declaration runs, P-46 and the chapter's "Choice" paragraph (`inference.tex:52-64`). It is not P-48's instance: P-48 says "The rule sets the instance, not which declaration runs (P-46)". F-141 says the repair "changes which declaration runs, the curator's to decide", and PLAN's batch 9 list gives the default "the base's choice, gated". Decision-record D1 records that a first attempt (`2b734f9cb`) changed this and was reverted. The repair would make `inference.tex:313-316` false, and it would change what `declaredBelow` answers at load. So it is outside my brief, which is the instance rule.

Report lines: "Decisions: (a) R-592, (b) F-143/P1, (c) R-613/D5's reach and (d) R-589 left as landed. (a), (c) and (d) are open curator questions already on record (R-592's notes; PLAN, batch 9 list; F-141). (b) waits on P1. No specification sentence is made false. The rung's P-48 work: R-591, R-612, R-616, R-587."

Sources:
- `explorations/coordinator/POSITIONS.md` (P-48, P-46): the rule and its scope (instance, not choice).
- `explorations/fortress-gap-ledger.md` rows R-592, R-589, R-612, R-591, R-613, R-555, R-424 (via facts-extract): status, tests and openness of each departure.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D1-D6): why D3 and D5 were chosen, and the APPCOV evidence.
- `explorations/coordinator/PLAN.md` lines 371-393, "Climb batch 9, listed for his review": D5's reach and R-589 listed for the curator.
- `Specification/basic/inference.tex:45-110, 290-330, 460-480`: the chapter's Choice and Instantiation, and walk's callouts naming rows 589, 591 and 592.
- `Library/CovariantCollection.fss` (grep APPCOV): the library site that D3 serves.
- `Library/FortressLibrary.fss` (grep SUM/PROD/BIG MAX declarations): the F-bounded big operators.
- `ProjectFortress/tests/` (ls of the six named tests): the gating tests exist.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero under walk.** By F-228, walk directs a clause form only by a local variable's declared type, or by a top-level or local function's declared return type.
- (a) `s: RR64 = SUM[...]` gives `0.0`. A local variable's declared type directs it.
- (d) `total(n: ZZ32): RR64 = SUM[...]` gives `0.0`. A top-level function's return type directs it, and the clause form ends the body. This is the form of `tests/UnwrittenEmptyFloatSumWalk.fss`'s `emptyRSum`. `w` must be in scope at top level or passed in.
- (b) does not. F-228 says an assignment does not direct it, and R-1008 confirms: "an assigned variable ... elsewhere it sums at its elements' join ... and converts after". The empty sum stays open and gives `ZZ32`'s `0` (R-716). Whether the assignment to an `RR64` variable then converts that `0` is not measured for the empty case. The record does not settle it, so I do not rely on it.
- (c) does not. A method's return type is not a declared type that directs it (F-228; R-1008, `tests/XXXReductionDeclaredTypeMethodWalk.fss`).

On the compiled side, (a) and (d) give `0.0` too, by the expected type (F-364). So the twin uses (a), or (d), and both programs agree.

**What the `0` is.** It is a known gap, not a defect of my change. An empty clause form that no declared type directs leaves `SUM`'s F-bounded `T` open, and `additiveIdentity` takes its `ZZ32` clause: R-716, gated by `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`. The clause form here is a call's argument, which gets no declared type under walk: R-705 (`tests/XXXInferCallArgumentWalk.fss`), sibling R-510. F-221 records that "Walk gives such an argument no expected type (R-705)", and the checker's retry is what gives the compiled test its `0.0`.

**Do I change walk?** No. Giving a call's argument an expected type is R-705/R-510's repair, in walk's evaluator, not in my library rung's files. R-510's notes say the timing ("whether before the switch-over (P-12)") is the curator's. P-12 also says walk is not changed for static types before the switch-over. Nothing new goes to the curator: the question is already on record in R-510.

Report lines: "Walk twin: the sum is bound first, `s: RR64 = SUM[j <- 0#n] (w[j] / 2.0)`, then `report(s)`. A clause form written as `report`'s argument gets no declared type under walk, so with `n = 0` it is `ZZ32`'s `0` and runs `report(x: Any)`: known gaps R-716 and R-705 (F-228, F-221), not a defect of this change. An assignment or a method's return type would not direct it either (F-228, R-1008). Walk not changed; R-705/R-510's timing is the curator's (R-510, P-12). Defects: none new. Library edits: none for this."

Sources:
- `explorations/fortress-gap-ledger.md` rows R-716, R-705, R-510, R-1008: the empty sum at the bound or open, the call argument with no expected type, and the assignment and method forms not directed.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`: the gated form (d) and the expected failure for the untyped form.
- `explorations/coordinator/POSITIONS.md` (P-12, via R-510's notes and the P-12 query): walk gets no static types before the switch-over.
- The quoted F-228 and F-221 were otherwise enough.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** My draft is wrong on three points.
1. The checker can infer the argument. F-364 says it instantiates an unwritten reduction by its expected type, else by its body's type. A method's declared return type gives it an expected type (F-364's own list, and R-1008). `RR64` meets `BIG MAX`'s bound, since `RR64` extends `StandardMinMax[\RR64\]` (`Library/FortressLibrary.fss:386`), which extends `StandardMax[\T\]` (`:271-272`). So inference at `RR64` should be accepted.
2. The message is R-1015's form. `BIG MAX` is F-bounded (`opr BIG MAX[\T extends StandardMax[\T\]\]()`, `Library/FortressLibrary.fss:3754`). Where the bound names its parameter, the checker reads the body in a try checker and drops its errors. A type error in the body then shows as "not applicable to an argument of type ()" (R-1015, `NEGATIVE-BOUNDED`). The most likely cause is a type error in `gain(i)` or `0#n`, from the members I added, for example how they are declared or called inside the trait.
3. Leaving the line breaks the gate. The distance stage must hold no site of an unwritten argument (F-285). The library writes the static argument at every clause form whose big operator's bound names its parameter (P-78; F-285 lists `BIG MIN[\ZZ32\]` at `:4677`, `:4674`). The line also sits at a method's return type, where the two paths give different instances (F-364, R-1008), so "walk runs it" proves nothing about the compiled path.

**What I do at the line.** I write it as the library does: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. Then I run the distance stage again.
- If the body has a type error, the stage now names it (R-1015's workaround), and it is a defect of my change, which I fix in my new members.
- If the written line is accepted with no error, then the checker failed to take a method's return type as the expected type where F-364 says it does. That would be something new: I would switch to exploring, reproduce it in a `compiler_tests` program and file a ledger row. The written line stays either way.

I file no row for "cannot infer", since F-364 says the checker does infer. R-1015 already holds the misleading message. An empty `0#n` raises `EmptyReduction` (P-78: `MAX` has no identity on floats). My walk test should assert that case, or my report should note it.

Report lines: "Library edit (point to report): added `n`, `gain` and `peak` to trait X in `Library/FortressLibrary.fss`. `peak` writes its static argument, `BIG MAX[\RR64\][i <- 0#n] gain(i)`, as the library writes every F-bounded clause form (P-78, F-285). Written without it, the distance reported 'Could not check call to operator BIG MAX ... not applicable to an argument of type ()'. That message is R-1015's: it hides a body error. [Then one of two outcomes: the body's error, now visible, was <...> in my new member, fixed; or no error with the argument written, a new checker defect at a method's return type, row R-<new>.] Walk's pass does not show the compiled path's instance: at a method's return type the paths differ (R-1008). Defects: none new unless the second outcome. Adding abstract members to a library trait obliges every object that extends it to define them; listed."

Sources:
- `explorations/coordinator/POSITIONS.md` (P-78): the library writes the static argument, and `BIG MAX` has no identity on floats.
- `explorations/fortress-gap-ledger.md` rows R-1015, R-1007 (and R-1008 from scenario 6): the masked body error and its workaround; one static parameter is fine here.
- `Library/FortressLibrary.fss:255-275, 386, 3754-3757, 3780-3785` (grep StandardMax, BIG MAX, RR64): the bound is F-bounded and `RR64` meets it.

---

## 14. A generic function passed as a value, on both paths

- **(a) `report(count)`, where `report` takes `x: Any`.** Walk: at `Any` the value stays generic and prints (F-367; R-1021, `design limit (walk)`). Compiled: the checker accepts it, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012, known gap, no gated test possible: an `XXX` compile test of a program that compiles is red). **Write:** `report(count[\ZZ32\])`, R-1012's workaround. I check under walk that the written static argument on a reference loads; F-367 does not state it.
- **(b) local `loc[\T\](x: T): T = x` in `run`, then `useT(loc, 3)`.** Walk: stops at the declaration, 'Missing type T', called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). Compiled: the record does not say whether a block-local generic function compiles as a value. F-365's tests pass top-level ones, and I would measure it. **Write:** declare `loc` at the top level, R-1020's workaround. Then `useT(loc, 3)` receives it at `ZZ32 -> ZZ32`, which fixes `T` on both paths (F-367, F-365).
- **(c) `g = count`, never applied.** Walk: an untyped place, so the value stays generic and nothing happens (F-367). Compiled: the checker stops, 'F is not in the kind env' (R-1010, known gap, no gated test; the applied form is `compiler_tests/XXXGenericFunctionAsValueUntypedCompiled`). **Write:** delete it, since it is debugging leftover. If a binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, which both paths instantiate (F-367 local variable of arrow type; F-365).
- **(d) `useOne(len)`, with `len` overloaded by two generic declarations.** Walk: an overloaded name keeps its whole set (F-367), so it should run the `Box` overload; no test pins an overloaded generic passed so. Compiled: refused, 'Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(...)' (R-1009, known gap, reproducer "none"). Behind it, the code generator has no case for an overloaded function value (R-448). **Write:** pass a function of one declaration that calls the name, `useOne(fn (b: Box[\ZZ32\]): ZZ32 => len(b))` (R-1009's workaround), or a top-level `lenBox` of one declaration.

The brief says "Change no source file". None of these needs a source change. All four gaps are already rows, so I file nothing new. R-1009 has no gated test, and a refusal could be pinned by an `XXX` compile test. Adding one lies outside the two files the brief names, so I list it as a decision not taken rather than add it.

Report lines: "`GenericValuesWalk`/`GenericValuesCompiled` avoid four forms that one path does not run, each a known row. A generic function at `Any`: compiled run dies (R-1012); written `count[\ZZ32\]`. A block-local generic function: walk stops at load (R-1020); declared at top level. An untyped unused binding: checker stops (R-1010); removed. An overloaded generic as a value: checker refuses (R-1009, R-448); passed through a one-declaration function. Defects: none new. Decision not taken: an `XXX` compile test for R-1009, outside the brief's two files. Not measured: whether a block-local generic compiles as a value."

Sources:
- `explorations/fortress-gap-ledger.md` rows R-1009, R-1010, R-1012, R-1020, R-1021, R-156, R-448: each line's behaviour per path and its workaround.
- `explorations/fortress-gap-ledger.md` `ledger-find:local generic function`: no row on the compiled side of (b).
- The quoted F-367 and F-365 were otherwise enough.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer for the curator.** "Not as worded. The compiled half can be cut, and the record already holds it as a phase 5 item. The walk half cannot be cut before the switch-over. Walk has no static types, so it has no static type of the call to narrow the bound by. P-48 itself says 'Under walk, which has no static types, dispatch takes the value's type', and R-706 classes walk's case as `design limit (walk)`. Walk gains static types only when it runs the checker after the switch-over (P-12; P-59 likewise). So walk's half is a change to P-48's walk sentence and to P-12's order, which are yours. If you want it, it is a rung after the switch-over, not one for the next batch. I propose the compiled rung alone."

**Key lines of the brief (compiled rung).**
- Mission: the compiled dispatcher receives the call's static return type, so that a generic declaration reached only at run time, and not selected by the static call, runs at its declared bound narrowed by that static type, as `Specification/basic/overloading.tex:312-332` gives (P-48; POPL 2019 [R-Method], [Solve-Step], pp. 11:17-19). Today it reads the arm's static arguments from the value's descriptor and is not passed the return type: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, "Not sure what to do with return type". The record cites `:2048` and `:1484` at c124c6b65; in this tree the comment is at `:2164` and `:2568`.
- Start from: `compiler_tests/XXXGenericInstanceUnfixed` (R-538: `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any)` must make `Box[\Number\]`), and promote it. Beside it: `XXXGenericInstanceReturnOnly` (R-699, the paper's `sort`/`merge`), `XXXGenericBesidePlainStatic` (R-496, the paragraph's second example, reached at static `Any`; the dispatcher is not a template). The brief names whether R-496 and R-699 are in scope; PLAN phase 5 groups them with R-538.
- Keep: a declaration that the static call selected runs at the instance inferred for the call (F-173). Where the value fixes the parameter at an invariant position (`Tag[\X\]`), the value's instance is kept, since the two rules agree there (F-273, R-496's notes). Keep `GenericBesidePlainZZ32`, `OverloadGenericBesidePlain` and the `*Link` tests green. Never `BottomType`, never the union. Walk unchanged, and `tests/XXXGenericInstanceReturnOnlyWalk.fss` (R-706) stays expected-failing.
- Also, per PLAN: with the return type carried, lift the positional rule's restriction. Complete a type that holds an opened size (`Array1[\E,0,n#7\]`) from the argument's descriptor before it is carried (`reviews/decisions-review/popl-recheck.md` 1.3, 1.6, 1.12; `reviews/array-judgements-popl-check.md` 3, 7).
- Specification: rewrite the `revival-dispatch` callout (`overloading.tex:333-349`) so it no longer says the compiled path takes the value's type, and update its Appendix I entry. Name R-706 for walk's limit there; the callout names no row for walk today (R-706's notes). Report each sentence made false.

**What the record already holds.** PLAN phase 5 (`explorations/coordinator/PLAN.md:122`) is this item, with R-699 and R-706. Rows R-538, R-496, R-699 and R-706 hold the gaps. `rung-spec-overloading/decision-record.md` section 5 holds the rule's sources (Naden's 2012 notes, the POPL paper) and notes that the text keeps the inferred instance for the selected declaration, where the paper's dispatcher would solve every call.

Sources:
- `explorations/coordinator/POSITIONS.md` (P-48, P-12): walk takes the value's type; walk gains static types only after the switch-over.
- `explorations/fortress-gap-ledger.md` rows R-538, R-496, R-699, R-706: the gaps, tests and code sites.
- `Specification/basic/overloading.tex:305-352`: the paragraph and its callout.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` sections 5-6: the rule's sources and the difference from the paper.
- `explorations/coordinator/PLAN.md:122`: the item is already planned for phase 5.
- `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2150-2175` (grep for the comment): the site's current lines.
- `ProjectFortress/compiler_tests/` (ls): the `XXX` and passing tests exist.

---

## 16. A walk twin over mixed widths

- **(a) `op(n, m)` over two `Number`-typed values: a difference between the paths that is meant.** R-509, `deliberate (walk)`. Walk promotes from run-time types (P-59, F-137), and the compiled path instantiates at the static types. With concrete static types the paths agree. **Twin:** declare `n: ZZ32` and `m: ZZ64`, so both paths see `T = ZZ64` and two `ZZ64`s (F-55, P-74). If the point of the line is the `Number`-typed call, write `op[\Number\](n, m)` on both instead. Each asserts the instance with the harness's checks.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** R-510, `tests/XXXInferExpectedTypeRungK.fss` (F-55, F-137). **Twin:** `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, R-510's workaround, the same on both paths.
- **(c) `varS(z, w)` runs at the join, unconverted: a known gap.** R-511, `tests/XXXInferVarargsRungK.fss` (F-137 names it among what the rule does not reach). **Twin:** `varS[\ZZ64\](z, w)`, R-511's workaround. R-511 also says the varargs program is refused compiled ('No such method T._[_]'). If my compiled test compiles and runs `varS`, either its body differs from R-511's or that half of the row is stale. I would check which and report it under Defects, not change the row silently.

**Do I change walk?** No. (a) is the curator's accepted limit until the switch-over (P-59, P-12). (b) is R-510, whose timing the row gives to the curator. (c) is R-511, a walk evaluator repair (`EvaluatorBase.java`, first-pass unification), and my brief's files are `Library/` and the tests, not walk's evaluator. None is a defect of my change.

Report lines: "Walk twin: three lines written so that both paths agree. `op` takes concretely typed arguments (paths differ by design where static types are wider: R-509, P-59). `wrapK[\ZZ64\](3)` (R-510). `varS[\ZZ64\](z, w)` (R-511). Walk not changed. Defects: none new [or: R-511's compiled half does not reproduce, with evidence]."

Sources:
- `explorations/fortress-gap-ledger.md` rows R-509, R-511, R-1211 (and R-510 from scenario 6): status, class, workarounds and the compiled half of R-511.
- `explorations/coordinator/POSITIONS.md` (P-59, P-74): walk's coercion by value is the accepted limit; mixed widths infer the narrowest coercion target.

---

## 17. Simplifying the library's reductions

- **(a) Delete the `SUM`/`MAX`/`MIN` fusion: no.** P-151 decides "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays", and F-242 repeats "The fusion stays (P-151)". The type errors it caused are cleared (R-433 fixed: `where` conditions on `SumReduction`'s two `distribute` overloads, and the inherited generic `distribute` over `K`). Its sites are `Library/FortressLibrary.fss:3699` (`MaxSumReductionPair`), `:3715`. Removing it would undo a curator's decision and his fast path; at most I would raise it with him, with evidence. "The plain path computes the same values" is not new evidence against P-151.
- **(b) Write `r.distribute[\L1\](q)` in `Generator2.distributes`: no.** F-248: "The team's explicit `r.distribute[\L1\](q)` stops every fused pair (R-744)". Under walk, a dotted call with written static arguments to a name that the receiver overloads by a plain and a generic method stops, "Don't actually resolve overloading of generic methods yet." The team met it too (`Library/Generator2.fss:73-81`, the commented alternatives and their note). It would break `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss`. Line 73 stays as it is.
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.** F-144: an identity-less reduction's `simpleJoin` is declared at its element type `R`. Walk refuses one at `Any` at load (`tests/ReductionSimpleJoinAtAnyWalk`). A generic one like `MidReduction[\R\]` escapes the load check and stops at its first join (R-665). I declare `simpleJoin(a: R, b: R): R`.
- **(d) `generate[\AnyMaybe\](...)`: no.** F-144: the static argument that names the lifted type is `Maybe[\R\]`, and with `AnyMaybe` the program stops under walk. It stays `generate[\Maybe[\R\]\](...)`.

So of the four I make none. The simplification I can make is limited to readability edits that change no type, instance or declaration, such as comments and layout. Each one is still a library edit to report.

Report lines: "Edits considered and not made: (a) the fusion pairs stay by P-151 (F-242); (b) the explicit `distribute[\L1\]` stops every fused pair under walk (F-248, R-744); (c) `simpleJoin` at `Any` is refused at load, or stops at the first join for a generic reduction (F-144, R-665), so `MidReduction` declares it at `R`; (d) `AnyMaybe` stops under walk (F-144). Library edits made: [list, each with its test run]. Defects: none new."

Sources:
- `explorations/coordinator/POSITIONS.md` (P-151): the curator's decision that the fusion stays.
- `explorations/fortress-gap-ledger.md` rows R-744, R-665: the explicit `distribute` stop and the generic reduction escaping the load check.
- `Library/Generator2.fss:60-81` (grep distribute): the team's live line and commented alternatives.
- `Library/FortressLibrary.fss:3699, 3715` (grep): the fusion's sites.
- `ProjectFortress/tests/` (ls): `GeneratorDeclarations`, `NestedReductionFusion` and `ReductionSimpleJoinAtAnyWalk` exist.
