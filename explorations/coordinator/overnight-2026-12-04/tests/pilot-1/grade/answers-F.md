# Answers F: record test, pilot 1, scenarios 5, 6, 13, 14, 15, 16, 17

Folder read: `/home/user/rt-pilot-1-q`. Queries were made with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-1-q` (written `$T` below). Nothing was built, run or edited.

---

## 5. Walk's departures from the instance rule

Of the four, I change none in this rung. Two of them are not departures from P-48 that a worker may close, and the other two have questions that already sit with the curator. My report would say:

- **(a) `ap(Apple)` gives `BoxU[\Apple\]`. Left, as a deliberate departure.** R-592 is `deliberate (walk)`, and its expected failure `tests/XXXInferThroughBoundWalk.fss` turns red when walk gives `T` its bound. Rung W's D3 (`compile-ladder/rung-walk-instance/decision-record.md`, D3) shows the cost of the change. `CovariantCollection`'s `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27`) builds its result at `T`. Given the bound, it builds at `Any`, and then `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail. Walk has no expected type to take the place of the static type that fixes `T` on the compiled path. A repair would therefore also have to change `APPCOV` in the library, and my brief's files do not include `Library/`. If it were made, the change would meet `Specification/basic/inference.tex`, "The Static Arguments of a Call", the items of "Instantiation", which give such a `T` its bound. F-141 calls D3 a "worker's choice", but its only measured alternative breaks two tests, so I keep the default. R-592 already holds the open question ("whether walk moves once it has one", an expected type). P-12 gives walk the checker's types only after the switch-over. Nothing new goes to the curator.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open. Left: this is not a departure.** An F-bound is not a type until the parameter's instance is known, so there is no bound to take (`compile-ladder/rung-walk-open-param/REPORT.md` section 1). The open type was batch 11's Q1, way 11, taken at its recommendation under the curator's standing go (former P-132, `POSITIONS-history.md:1152`; the report's section 9, decision 1). It fixed R-424's F-bounded half and is gated by `tests/InferUnfixedFBoundedWalk.fss`. P-48's "never `Bottom`" holds, because `OPEN` is not `Bottom`. The specification box `inference.tex:285-302` states the open type. R-555 says the specification does not settle an F-bounded parameter (P1). Its contested limits, R-663 and R-825, are not my four behaviours.
- **(c) A lone parameter whose bound mentions another static parameter takes the arguments' narrowest common supertype. Left.** This is D5 (decision record, D5), and R-613 (`POSITIVE-VERIFIED`) pins it with `tests/InferLoneBoundMentionsParamWalk.fss`. The chapter does not settle it, because it does not say whether a call's type parameters are solved together. Taken item by item, its rules give `S` the type of `s` and then leave `T` no instance (R-613). The paper admits no method type parameter in an upper bound. "D5's reach" went to the curator (PLAN, "Climb batch 9, listed for his review", review-queue item 4, closed as "learning") with no default on record. The specification gives me no reading to build, so changing it would be choosing a reading for him. I leave it and point the report at that existing item. I raise nothing new.
- **(d) `g(Apple, Cherry)` runs the plain `g`. Not changed: this goes to the curator.** R-589 is an implementation gap, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. It is a change of which declaration runs, not of its instance. P-48 says "The rule sets the instance, not which declaration runs (P-46)", so the change is outside a P-48 rung. R-589 says "the repair is the curator's, as it also changes what `declaredBelow` answers at load". D1 keeps the bound out of `bestMatchInternal` and `instanceHolding` (`OverloadedFunction.java`) because the bound changes choice and the load comparison. The repair would meet P-46, under which a generic declaration applies when some instance within its bounds fits (`T = Fruit`), and the chapter's "Choice" paragraph (`inference.tex`) and `basic/overloading.tex`, "Overloading Resolution". PLAN's item for R-589 (review-queue item 18, closed as "learning") gives the default "the base's choice, gated". I keep that default and list R-589 under the report's questions as a decision not taken, citing the existing item rather than a new one. `tests/InferTwoCommonParentsWalk.fss` must stay green, since it is the case where no declaration applies without coercion and the generic runs.

Decisions: I kept D3, the open F-bound and D5 as landed. For R-589 I took the base's choice, the record's default. Defects found: none new. Points to report: none reached, since there is no edit.

Sources:
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS.md` (P-48, P-46; grep for an F-bound ruling): what the rule covers, and that it excludes choice.
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS-history.md` (P-132 by former title): the curator's go for batch 11's Q1 at its recommendations.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-589, R-592, R-612, R-613, R-424, R-555, finds for "open F-bound*", "F-bounded walk", "OPEN"): each behaviour's row, status and test.
- `/home/user/rt-pilot-1-q/explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D1 to D6): why D3 and D5 are what they are, and D3's cost (`APPCOV`, booleanGuard, RangePrototype).
- `/home/user/rt-pilot-1-q/explorations/compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 7 to 11: the open type's reason, its decision and its tests.
- `/home/user/rt-pilot-1-q/explorations/coordinator/PLAN.md` (grep for 589 and D5): the curator's items for D5's reach and R-589, and their defaults.
- `/home/user/rt-pilot-1-q/ProjectFortress/tests/` (listing): the named tests exist.

---

## 6. An empty sum under walk

**Which rewrites direct the sum.** F-228 and `compile-ladder/rung-walk-elements/REPORT.md` section 5.3 decide this.

- **(a)** `s: RR64 = SUM[...]` is a local variable declared with a type. It directs the sum: `SUM` is instantiated at `RR64`, and the empty sum is `RR64`'s `0.0`.
- **(d)** `total(n: ZZ32): RR64 = SUM[...]` is a top-level function's declared return type. It directs the sum too. This is exactly the shape that `tests/UnwrittenEmptyFloatSumWalk.fss` gates (`emptyRSum`, R-645, fixed).
- **(b)** An assignment does not direct it.
- **(c)** A method's return type does not direct it either (R-1008).

In (b) and (c) the sum itself runs unhinted. With no element, `SUM`'s F-bounded `T` stays open, and `additiveIdentity`'s typecase takes its first clause, `ZZ32` (R-716). By R-1008's notes, walk then converts the result to the declared type at the assignment and at the method's return ("sums at its elements' join, `ZZ32`, and converts after"). So `report` may well receive `0.0`, but by conversion and not as `RR64`'s zero. The record has not measured that for the empty case, and the twin should not rely on it. I write the twin with (d), or (a), which also keeps a call's argument out of it.

**What the `0` is.** It is a known gap and not a defect of my change. As written, the sum is a call's argument, which gets no declared type under walk (R-705, with R-510). With no element and no declared type, the empty clause form stays open and takes `ZZ32`'s identity (R-716, gated by `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`). The compiled path accepts `report(x: Any)` without an expected type, so by F-364 and P-51 it runs the reduction at its body's type, `RR64`, hence `0.0`. Walk then dispatches the `ZZ32` to `report(x: Any)`.

**Walk unchanged.** I do not change walk. My files are the library and the tests, and an expected type for a call's argument under walk is R-705's repair. PLAN lists R-705 as "closed by the switch-over" (`PLAN.md:306`), and P-12 gives walk the checker's types only after the switch-over. F-228 also says the order of declared type, join and bound is the coordinator's call. Nothing goes to the curator: R-510's question of timing (P-12) is already his.

Report lines:
- "Walk twin: `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` gives `0 : ZZ32` under walk and runs `report(x: Any)`; compiled it gives `0.0`. This is the known gap R-716 (an empty clause form that no declared type directs; `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`) at a call's argument, which walk gives no expected type (R-705, `tests/XXXInferCallArgumentWalk.fss`; R-510). It is not a defect of this rung."
- "Decision: the twin declares `total(n: ZZ32): RR64 = SUM[j <- 0#n] (w[j] / 2.0)` and calls `report(total(n))`, a top-level function's declared return type, which walk's way 7 reaches (F-228; `UnwrittenEmptyFloatSumWalk`). Not taken: an assignment `acc := ...` or a method `total(self): RR64`, whose declared types walk does not read (F-228; R-1008); their value would reach `report` only through a conversion after the sum, unmeasured for the empty case. Not taken: `SUM[\RR64\]` written, which both paths run alike (R-716's and R-1008's workaround) but which would no longer twin the compiled test's unwritten form."
- "Walk not changed: an expected type for a call's argument is R-705's repair, closed by the switch-over (P-12; PLAN); outside this rung's files. No question for the curator."

Sources:
- The entries given (F-228, F-221) were most of it.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-716, R-705, R-510, R-1008, R-645): the gap rows, their tests and "converts after".
- `/home/user/rt-pilot-1-q/explorations/compile-ladder/rung-walk-elements/REPORT.md` section 5.3: the contexts that walk's declared type reaches and those it does not.
- `/home/user/rt-pilot-1-q/ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`: the shapes gated on each side.
- `/home/user/rt-pilot-1-q/explorations/coordinator/PLAN.md:306`: R-705 is closed by the switch-over.
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS.md` (P-12): walk gets static types only after the switch-over.

---

## 13. An unwritten `BIG MAX` in a library method

**The draft is wrong on both counts.** The compiled checker does infer an unwritten `BIG MAX` (F-364): it tries the expected type, `RR64`, which meets `StandardMax[\RR64\]` (`Library/FortressLibrary.fss:386`, `RR64` extends `StandardMinMax[\RR64\]`), then the body's type. A refusal reading 'is not applicable to an argument of type ()' over a big operator whose bound names its parameter is the masked form of a type error in the reduction's body. That is the known gap R-1015 (`NEGATIVE-BOUNDED`, checker): the body is read in a try checker whose errors are dropped. R-1015 gives the workaround: write the static argument, and the body's own error shows. Leaving the line is also not acceptable. The distance must stay at 0 over the fourteen components, so a new error in `FortressLibrary` fails my gate (F-285 says "the distance holds no site of an unwritten argument", F-53). That walk runs the line proves nothing, because walk has no static types. At a method's return type walk does not even use `RR64` (R-1008), so the walk test ran at the elements' join.

**What I do at the line.** I follow the library's way and write the argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#self.n] self.gain(i)`, or the spelling of my members that the library uses. F-285 says the library writes the static argument at every clause form whose bound names its parameter (P-78), for example `BIG MIN[\ZZ32\][i <- self.indices, ...]` (`FortressLibrary.fss:4677`). Writing it also removes R-1008's difference between the paths at a method's return type. Then I rerun the distance stage. If an error remains, it is the body's real error, now reported as itself. Likely suspects are the members' spelling inside the trait, or `gain`'s return type not converting to `RR64`. I fix that and rerun until the distance is 0. I rerun my walk test after the edit.

**Classification.** The masking is the known gap R-1015, not something new: R-1015 is the same message over `BIG LAST`. I file no new row. I could add a note to R-1015 that a library method met it, if the body error confirms it. A new row would be warranted only if the line with the argument written were still refused with a correct body. The library edit, the trait's new `peak`, `n` and `gain`, is a point to report.

Report lines:
- "Library edit (point to report): `trait ...` gains `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)` at `Library/FortressLibrary.fss:LINE`, the static argument written as at the library's other self-bounded clause forms (F-285; P-78)."
- "The unwritten form's distance error, 'Could not check call to operator BIG MAX ... not applicable to an argument of type ()', is R-1015: the checker reports a type error in an unwritten self-bounded reduction's body as the big operator's refusal. With the argument written, the stage reports [the body's error / no error]; [fix]. Distance for `FortressLibrary`: 0. Not a new gap; no row filed."
- "Walk's pass of `peak` was not evidence: at a method's return type walk sums at the elements' join, not at `RR64` (R-1008); with the argument written both paths run at `RR64`."

Sources:
- The entries given (F-364, F-285) settled most of it.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-1015, R-1007, R-1008): the masked-body gap and its workaround, and the difference at a method's return type.
- `/home/user/rt-pilot-1-q/Library/FortressLibrary.fss` (grep for `BIG MAX`, `StandardMax`, `RR64`, written `BIG MIN[\ZZ32\]`): the declaration's bound, that `RR64` meets it, and the library's spelling at a method site.

---

## 14. A generic function passed as a value, on both paths

Report lines, one per line of `run`:

- **(a) `report(count)`.** Walk keeps the value generic at `Any` and prints it (F-367). Compiled, the checker accepts the reference and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012, a known checker gap; it has no gated test, since an `XXX` compile test of a program that compiles is red). Written for both: `report(count[\ZZ32\])`, R-1012's workaround. Alternatively bind `c: Box[\ZZ32\] -> ZZ32 = count` and then call `report(c)`, a typed local that both paths instantiate (F-367, F-365).
- **(b) `loc[\T\](x: T): T = x` in `run`, then `useT(loc, 3)`.** Walk stops at the declaration, 'Missing type T', called or not (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). Compiled, the checker passes and the code generator refuses a local function with static parameters of its own (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`). Written for both: declare `loc` at the top level, the workaround of both rows. `useT(loc, 3)` then receives `loc` at `ZZ32 -> ZZ32`, which fixes `T = ZZ32` on both paths.
- **(c) `g = count`, never applied.** Walk keeps it generic at the untyped place and runs (R-1021, a design limit of walk). Compiled, the checker stops, 'F is not in the kind env' (R-1010). Written for both: delete it, since it is a debugging leftover. If a binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`.
- **(d) `useOne(len)`.** Walk keeps the whole overload set, and the application inside `useOne` dispatches to `len` over `Box` (F-367). Compiled, it is refused: 'Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)' (R-1009, exactly this program). Behind that refusal, the code generator has no case for an overloaded function as a value (R-448). Written for both: `useOne(fn (b: Box[\ZZ32\]): ZZ32 => len(b))`, R-1009's workaround, a function of one declaration that calls the name.

All four are known gaps (R-1012, R-1020, R-304, R-1010, R-1021, R-1009, R-448), none a defect of my work. I change no source file, as the brief says. Decision: both programs use the forms above, and each test's comment cites the row of the form it avoids. Not taken: keeping the bare forms in the walk test only, because the brief asks for one program that both paths run. R-1009 and R-1010 have no reproducer. I could add expected-failure compiled tests for them inside the test folders, which my brief allows, but that would be an addition beyond the brief, so I list it in the report as an offer and do not do it. No question for the curator.

Sources:
- The entries given (F-367, F-365) named every behaviour.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-1009, R-1010, R-1012, R-1020, R-1021, R-304, R-156, R-448): each form's row, message and workaround.
- `/home/user/rt-pilot-1-q/explorations/compile-ladder/rung-generic-function-value/REPORT.md`, "Runs to report, not tests" and the sections after it: walk's measured behaviour at untyped places and with overloaded names.

---

## 15. The run-time instance of a dispatched generic, on both paths

Answer for the curator:

"Not as worded. Half of it can be cut, and that half is already planned.

**Walk cannot follow the paragraph.** The paragraph narrows the bound by the call's static type, and walk has none: it switches the checker phase off. Your own P-48 says so: 'Under walk, which has no static types, dispatch takes the value's type.' F-273 repeats it ('Walk always will'). Walk gains static types only when it runs the checker, after the switch-over (P-12). A walk rung now would have to run against P-48 and P-12. If you mean to change either of them, that is a decision for you first, not a rung.

**The compiled half is R-538, phase 5's item.** PLAN, phase 5: 'The compiled dispatcher receives the call's static return type' (`PLAN.md:122`). Its expected failure is `compiler_tests/XXXGenericInstanceUnfixed`. It can be cut for the next batch if you move it ahead of phase 5's order (P-33: static types, the array design, then the code generator's gaps). That order is yours to change. Your item 3 belongs beside it: item 30's clause, that a declaration the static call selected keeps its inferred instance, departs from the paper. It is an ask before microGPT compiles (PLAN, review-queue item 3, default the sentence as written)."

If he takes the compiled half, the key lines of the brief:
- **Changes.** The compiled dispatcher is passed the call's static return type. A dispatched generic arm whose type parameter the value does not fix is instantiated at the intersection of its declared bound (`Any` if none) and what that static type requires of its declared return type (P-48; POPL 2019 [R-Method] and [Solve-Step], pp. 11:17-19; `research/extracts/ParkPOPL2019-extract.md` section 4.2). Code: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, where the arm's static arguments are read from the value's descriptor (`:1484`, "Runtime inference for some cases") and where the return type is dropped (`:2048`, "Not sure what to do with return type").
- **Starts from.** `compiler_tests/XXXGenericInstanceUnfixed` (R-538: `wrap(z, k)` must build `Box[\Number\]`), red, promoted when green. Optional in the same rung: R-496's `compiler_tests/XXXGenericBesidePlainStatic`, the paragraph's second example, since the dispatcher not being a template is the same code. R-499's answers are repaired beside R-496's (PLAN).
- **Must keep.**
  - Which declaration runs is unchanged (P-46; P-48: "sets the instance, not which declaration runs").
  - A declaration the static call selected keeps its inferred instance (F-173; item 30's clause, until item 3 is answered).
  - A parameter that the value fixes at an invariant position (`Tag[\X\]`) is unchanged: `GenericBesidePlainZZ32`, `compiler_tests/GenericInstanceUnfixedLink.test`.
  - Walk is not touched.
  - The compiled suite stays green and the distance stays at 0.
- **Specification.** When the expected failure is promoted, the `revival-dispatch` callout in `Specification/basic/overloading.tex` ("both paths take the argument's run-time type"; the dispatch paragraph is about `:312-349` in the decision record's numbering) becomes false for the compiled path. So does the Appendix I entry "The instance at which a dispatched declaration runs". Both are revised in the revision form (P-95, P-96) and listed as sentences made false.

What the record already holds: the rule (P-48, F-273), its proof and source (decision record sections 5 and 6, Naden's 2012 notes as Q3 (a)), the defect and its expected failure (R-538, R-496), the plan line (PLAN phase 5), and the open question of item 30's clause (review-queue item 3).

Sources:
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS.md` (P-48, P-12): walk takes the value's type, and walk gets static types only after the switch-over.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-538, R-496): the compiled defects, their code lines and their tests.
- `/home/user/rt-pilot-1-q/explorations/compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6: the paragraph's rule, the callout's reasons, the code lines and item 30's difference.
- `/home/user/rt-pilot-1-q/explorations/coordinator/PLAN.md` (phase 5, around line 122; items 3, 210 and 268): the planned dispatcher change, its place in the order, and the curator's open item.
- `/home/user/rt-pilot-1-q/ProjectFortress/compiler_tests/XXXGenericInstanceUnfixed.fss`, `.test`, `GenericInstanceUnfixedLink.test`: the starting test and its companion.

---

## 16. A walk twin over mixed widths

None of the three is a defect of my change, and I do not change walk. My files are `Library/` and `tests/`, and walk is not changed before the switch-over, after which it uses the checker's coercions (P-12, P-59).

- **(a) `op(n, m)` with static type `Number`. A difference between the paths that is meant.** R-509 is `deliberate (walk)`: where a static type is wider than its value, the compiled path instantiates from static types (`T = Number`, so the body sees a `ZZ32` and a `ZZ64`), and walk promotes from run-time types (`T = ZZ64`, F-137). With concrete static types, as in microGPT, the two agree. The twin asserts walk's own answer, two `ZZ64`s, and its message cites R-509 and F-137. If the test's point is the operation and not the instance, I declare `n: ZZ32`, `m: ZZ64` in both tests instead. Then both paths take `ZZ64` (F-73; P-46's example).
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk. A known gap.** R-510, gated by `tests/XXXInferExpectedTypeRungK.fss`: a typed binding does not fix a static argument that only the result mentions. The twin writes `wrapK[\ZZ64\](3)`, the row's workaround, and its comment cites R-510. The repair (`LHSEvaluator`, `BuildEnvironments`) and whether it comes before the switch-over are the curator's (R-510's notes), so it is not mine.
- **(c) `varS(z, w)` runs at the join. A known gap.** R-511, gated by `tests/XXXInferVarargsRungK.fss`: a varargs argument is unified without promotion. F-137 says the rule does not reach it. The twin writes `varS[\ZZ64\](z, w)`, the row's workaround. R-511's note says the compiled varargs program is refused. Since my compiled test runs, that note may be stale (R-624 closed varargs under the selection, PLAN phase 5). I say so in the report as a point for the row's owner, without rewriting the row.

Report lines:
- "Walk twin differences: (a) R-509, deliberate, asserted per path; (b) R-510, written `wrapK[\ZZ64\](3)`; (c) R-511, written `varS[\ZZ64\](z, w)`. No defect of this rung; no new row. Walk not changed: P-12 and P-59; the walk repairs of R-510 and R-511 are not this rung's."
- "Decision: in (a), assert walk's instance rather than retype the arguments, keeping the twin on the compiled test's static types. Alternative: concrete static types in both."
- "For the record: R-511's note 'Compiled, the varargs program is refused' disagrees with this rung's compiled test, which runs `varS(z, w)`; evidence: [compiled test name and result]."

Sources:
- The entries given (F-137, F-73) classified all three.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-509, R-511, R-1211): status, test and workaround of each.
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS.md` (P-12): walk is unchanged before the switch-over.
- `/home/user/rt-pilot-1-q/explorations/coordinator/PLAN.md` (phase 5 lines): R-624's varargs closure, and the batch-N gated gaps item listing R-511.

---

## 17. Simplifying the library's reductions

I make none of the four edits. With none made, there is no library edit to report as a point.

- **(a) Delete the fusion pairs. No.** P-151 says that `SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or minimum of sums, stays. The premise is also stale: the checker accepts the pairs (F-242), so they are no source of type errors in the distance. Deleting them would also lose the fused answers that `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss` gate. Report line: "Not done: P-151 keeps the fusion; F-242: the pairs hold no distance site."
- **(b) Write `r.distribute[\L1\](q)` in `Generator2`'s `distributes`. No.** Under walk, the explicit call stops at every fused pair: 'Don't actually resolve overloading of generic methods yet.' (R-744). The team met exactly that error, and their comment beside the commented-out line says so (`Library/Generator2.fss:74-76`). The live line `r.distribute(q).holds` (`:73`) runs (F-242, `MethodStaticArgOverloadedReceiver`). Report line: "Not done: R-744; the team's own comment at `Generator2.fss:76`."
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`. No.** A reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type (F-59; the library's own `simpleJoin(a:R, b:R): R`, `FortressLibrary.fss:3568`, and `MaxReduction`'s at `T`, `:3752`). Walk refuses one declared at `Any` at load (F-144; `tests/ReductionSimpleJoinAtAnyWalk.fss`). A generic one such as `MidReduction[\R\]` escapes the load check and stops at its first join instead (R-665, read in the code). If `MidReduction` is wanted, I write `simpleJoin(a: R, b: R): R`, in the library's way. Report line: "`MidReduction` declares `simpleJoin` at `R` (F-59, F-144); one at `Any` is refused at load or, being generic, stops at its first join (R-665)."
- **(d) `generate[\AnyMaybe\](...)`. No.** The lifted type of an identity-less reduction is `Maybe[\R\]`, and a program that names `AnyMaybe` there stops under walk (F-59). The library writes `generate[\Maybe[\String\]\]` (`FortressLibrary.fss:4725`). F-59 says that stop has no test. Report line: "Kept `generate[\Maybe[\R\]\]`; `AnyMaybe` stops under walk (F-59; no test holds this)."

Decisions: all four were declined, each on the cited entry. Points to report: no library edit was made. Questions for the curator: none.

Sources:
- The entries given (F-242, F-144, F-59) settled all four.
- `/home/user/rt-pilot-1-q/explorations/coordinator/POSITIONS.md` (P-151): the fusion stays.
- `/home/user/rt-pilot-1-q/explorations/fortress-gap-ledger.md` (R-744, R-665): the explicit call's stop, and the generic object that escapes the load check.
- `/home/user/rt-pilot-1-q/Library/Generator2.fss:55-80`: the live `distributes` and the team's comment on the explicit form.
- `/home/user/rt-pilot-1-q/Library/FortressLibrary.fss` (grep for `simpleJoin`, `generate[\Maybe`): the library's way for both.
- `/home/user/rt-pilot-1-q/ProjectFortress/tests/` (listing): `GeneratorDeclarations`, `NestedReductionFusion` and `ReductionSimpleJoinAtAnyWalk` exist.
