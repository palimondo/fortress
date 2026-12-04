# Answers C: record test, pilot 1 (questions-p)

Paths below are relative to the copy `/home/user/rt-pilot-1-p`. Queries were run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-1-p`.

---

## 5. Walk's departures from the instance rule

I change none of the four in this rung. (a), (b) and (c) are departures that the record already holds and that I leave. (d) is the curator's.

**(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it.** This is decision D3 of the walk-instance rung (`fixedThroughBounds`), held as the deliberate row R-592 (class "deliberate (walk)") and gated by the expected failure `tests/XXXInferThroughBoundWalk.fss`. That test goes red when walk gives `T` its bound. The record has settled when walk moves. Review-queue item 80 closes it by P-12: walk moves once it has the checker's static types, at Q-walk, after the switch-over. The change would also break the library. `APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:27`) builds its result at `T`. With `T` at its bound it builds `ArrayList[\Any\]`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail (decision-record D3, Evidence). Against the specification, this is a departure from the "Instantiation" items of `Specification/basic/inference.tex`, "The Static Arguments of a Call". The interpreter's box and Appendix I's entry "The inference of a call's static arguments" already name it (decision-record 1.2, 1.3). So nothing in the specification would need to change for it.

**(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it.** This is not a departure from P-48 that the rung can repair. An F-bound is not a type until the parameter's instance is known, so there is no bound to take (`compile-ladder/rung-walk-open-param/REPORT.md` section 1). The POPL paper's calculus admits no such bound (decision-record, Appendix I rationale, p. 11:11). P-48 says nothing about F-bounded parameters, and R-555 notes that the specification does not settle them (P1, unanswered). The open type was chosen among measured ways ("Q1, way 11"; REPORT section 9, decision 1), and F-143 states it, gated by `tests/InferUnfixedFBoundedWalk.fss`. A change would meet the library's F-bounded big operators, `SUM[\T extends AdditiveGroup[\T\]\]` and `BIG MAX[\T extends StandardMax[\T\]\]` (`Library/FortressLibrary.fss:3754`). Every unwritten clause form that F-228 falls back to the open parameter for would go back to stopping, as R-424 did before it was fixed. If the brief means F-bounds too, that is a question for the curator, not a change: "P-48 for an F-bounded parameter: open (today) or another way of P1". No default is on record beyond the landed one.

**(c) A lone parameter whose bound mentions a static parameter takes the narrowest common supertype: leave it, and list it as a decision not taken.** This is D5, a default of the decision record. R-613 (POSITIVE-VERIFIED) pins it with the plain test `tests/InferLoneBoundMentionsParamWalk.fss`, which my change would turn red. PLAN's "Climb batch 9, listed for his review" names "D5's reach ... no default on record". Review-queue item 4 is closed as learning, not settled. The specification's candidate set (`Specification/basic/inference.tex:76-94`) gives the bound, but the chapter does not say whether a call's type parameters are solved together (R-613). So the repair depends on a reading that only the curator can choose. The report asks: "D5's reach: bound (the chapter's item) or narrowest common supertype (as built); with it, whether a call's parameters are solved jointly."

**(d) `g(Apple, Cherry)` runs the plain `g`: take it to the curator.** R-589 is gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. F-141 says that its repair "changes which declaration runs, the curator's to decide". D1 of the decision record treats it as the stop "a change to which declaration walk chooses", and PLAN's default is the base's choice, gated. P-48 sets the instance, not which declaration runs (P-46). The repair is in `bestMatchInternal` and `instanceHolding` (`OverloadedFunction.java:2309`, `:2497`), passing the bound into `inferByUnification`. It would also change what `declaredBelow` answers at load (R-589). The specification's "Choice" paragraph of `basic/inference.tex` and P-46 make the generic applicable at `T = Fruit`. My report lists it as a decision not taken, with these two ways: repair now, or keep the gated default.

Sources:
- `questions-p.md`: the scenario and the quoted F-141 and F-143.
- `.claude/skills/fortress-repo/SKILL.md` and `references/records.md`: the brief's required reading and the query forms.
- R-592, R-589, R-591, R-612, R-616, R-587, R-613, R-555, R-424 (ledger rows via facts-extract): each case's status, test and notes.
- P-48, P-12 (POSITIONS via facts-extract): the rule, and when walk gets static types.
- `explorations/coordinator/POSITIONS.md` (grep for F-bound wording, "order of the work", Q1): whether a decision covers F-bounded parameters (none found).
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` (sections 1 and 2): D1, D3 and D5, the APPCOV evidence, and the spec boxes.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` (header, sections 1 and 9): way 11 and why there is no bound to take.
- `explorations/coordinator/PLAN.md:360-380` and `review-queue.md:834` (grep for "D5's reach", R-592, R-589): open items and their closure.
- `ProjectFortress/tests/` listing: that the named tests exist.
- `Library/FortressLibrary.fss` (grep for `StandardMax`, `BIG MAX`): the library's F-bounded big operators.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero under walk.** By F-228, walk's declared type is "a local variable's, or a top-level or local function's declared return type". A method's return type and an assignment "do not direct it".

- (a) `s: RR64 = SUM[...]`, then `report(s)`: **yes.** A local variable's type directs the sum, so `SUM` is at `RR64` and the empty sum is `0.0`.
- (b) `acc := SUM[...]` into a `var acc: RR64`: **no.** An assignment does not direct it (F-228; R-1008 names "an assigned variable"). The empty sum is still `0 : ZZ32` (R-716). The value is then stored into an `RR64` variable, so it may be converted, but the sum itself is not at `RR64`.
- (c) The method `total(self): RR64`: **no.** A method's return type does not direct it (F-228, R-1008, gated by `tests/XXXReductionDeclaredTypeMethodWalk.fss`).
- (d) The top-level `total(n: ZZ32): RR64`: **yes.** This is the shape that `tests/UnwrittenEmptyFloatSumWalk.fss` gates (`emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)`, asserted `0.0` and `RR64`). As written, though, `w` must be in scope at the top level, so pass it as a parameter. A local function declared in the block, `total(): RR64 = SUM[...]`, also directs it (F-228) and keeps `w` in scope.

Writing the static argument, `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)`, works on both paths in every context. This is P-78's form and the workaround of R-716 and R-1008. For a twin that must agree, I take (a) or the written argument. (b) and (c) also differ from the compiled path: R-1008 says the checker instantiates at the declared type at a method's return and at an assignment.

**What the `0` is.** It is a known gap, not a defect of my change and not something new. The argument of `report` is a clause form as a call's argument. Walk gives it no declared type (R-510, R-705; F-228's last sentence). With no element, `SUM`'s F-bounded `T` stays open, and `additiveIdentity`'s typecase takes `ZZ32`'s identity (R-716, gated by `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`; F-143). The compiled path sees `0.0` because the checker runs a reduction at a call's argument at its body's type, `RR64` (F-364; F-221 for the retry).

**Do I change walk?** No. My brief is a library rung, and walk's evaluator is not among its files. Giving walk an expected type at a call's argument is the repair that R-510 names ("pass the declared type into the call's inference"). R-510 says "whether before the switch-over (P-12) is the curator's", and PLAN's Q-walk line puts walk's static types after the switch-over. R-705 is listed as "closed by the switch-over" (PLAN, list of not-candidates).

**To the curator.** Nothing new. The question of whether walk takes expected types before the switch-over is already his, in R-510. I cite it and do not open it again.

Report lines:
- Defects: none new. The walk twin's empty sum as `report`'s argument gives `0 : ZZ32` under walk and `0.0` compiled. This is R-716 together with R-705 and R-510 (a call's argument gets no declared type under walk). The twin binds the sum to a local `s: RR64` before the call (F-228), which `UnwrittenEmptyFloatSumWalk` already gates for a function's return type.
- Decisions: (a) chosen. (b) an assignment and (c) a method's return type do not direct walk (F-228; R-1008), and both differ from the compiled path. (d) works but needs `w` passed in. Writing `SUM[\RR64\]` would also do. Walk is not changed: its evaluator is outside my files, and R-510 holds the curator's question of timing (P-12).
- For FACTS: none.

Sources:
- `questions-p.md`: the scenario and the quoted F-228 and F-221.
- R-716, R-705, R-510, R-1008 (ledger via facts-extract): the empty-sum gap, the argument gap and the method/assignment gap.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: the gated top-level-function form and its assertions.
- `ProjectFortress/tests/` listing: that `XXXUnwrittenEmptyFloatSumUntypedWalk`, `XXXReductionDeclaredTypeMethodWalk` and `XXXInferCallArgumentWalk` exist.
- P-78 (POSITIONS via facts-extract): the written static argument form.
- `explorations/coordinator/PLAN.md` (Q-walk line, lines 100-110 and 306): walk's expected types come after the switch-over.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's reading is wrong on two counts.

First, the checker does infer the static argument of an unwritten `BIG MAX`. By F-364 it first tries the expected type, here `peak`'s return type `RR64`, and then the body's type. `RR64` meets the bound: `value object RR64 extends { ..., StandardMinMax[\RR64\], ... }` (`Library/FortressLibrary.fss:386`), and `StandardMinMax` extends `StandardMax` (`:272`). R-1007, two static parameters, does not apply, because `BIG MAX` has one (`:3754`).

Second, the message is the masked form that R-1015 records. Where the big operator's bound names its parameter, the checker reads the body in a try checker, drops its errors, and reports the unwritten call's refusal: "is not applicable to an argument of type ()". So the likely real cause is a type error in the body `gain(i)`, or in `0#n`. Examples are a member of the trait that is not in scope as written, or a body type that does not meet the bound or convert to `RR64`. That error comes from my own new code.

"Walk runs it" is no evidence. Under walk, the F-bounded `T` stays open when no declared type fits, and the open type admits every value (F-143, F-228). A method's return type does not direct walk at all (F-228; R-1008).

**What I do at the line.**
1. Write the static argument, `BIG MAX[\RR64\][i <- 0#n] gain(i)`. This is R-1015's workaround, and it makes the checker report the body's own error.
2. Run the distance stage again. If an error remains, it is a defect of my change, and I fix it in my new members.
3. Keep the argument written in any case:
   - P-78 says that a reduction with generators "writes its static argument where nothing at the call fixes the element type".
   - F-285 says that the library writes the static argument of every clause form whose big operator's bound names its parameter. A new unwritten site would also be the first in the distance.
   - R-1008 says that the two paths instantiate differently at a method's return type, "so a program for both paths writes the argument there".

I file no ledger row and do not leave the line red. The distance must have no site of mine (P-33, phase 3's exit at 0).

If the written form checks clean and the unwritten one is still refused, that would be new, against F-364: it would mean the expected type `RR64` was not taken. Only then would I file a row, with the two copies as its reproducer, and hand it over against F-364.

Also note P-78: `MAX` has no identity on the floats, so `peak` raises `EmptyReduction` at `n = 0`. My walk test should assert that or avoid it.

Report lines:
- Points to report: the library edit, `Library/FortressLibrary.fss`: new trait members `n`, `gain` and `peak`. `peak` is written `BIG MAX[\RR64\][i <- 0#n] gain(i)`, as the library writes every F-bounded clause form (F-285, P-78). Distance stage: [result after the edit].
- Defects: the distance stage's error at `peak` was the checker's refusal of the unwritten `BIG MAX`. It hid [the body's error, once the argument was written], a defect of my change, now fixed. The masking is R-1015, known. No new row.
- Decisions: write the static argument rather than leave the line. Not taken: leaving it unwritten with a new row, which F-364 contradicts and F-285 and P-78 rule out.
- For FACTS: none.

Sources:
- `questions-p.md`: the scenario and the quoted F-364 and F-285.
- R-1015, R-1007, R-1008 (ledger via facts-extract), and `ledger-find:BIG MAX` and `ledger-find:applicable argument type ()`: the masked-refusal row and that no other row fits.
- `Library/FortressLibrary.fss` (grep `StandardMax`, `RR64`, `BIG MAX`; lines 259, 272, 386, 3754): that `RR64` meets `BIG MAX`'s bound and that it has one static parameter.
- `Library/FortressLibrary.fsi` (same grep): the api agrees.
- P-78 and P-51 (POSITIONS via facts-extract): written argument rule, no identity for `MAX`, call-argument context.
- `ProjectFortress/compiler_tests/InferBigOperatorSelfBound.fss` (exists, listed): the gating test F-364 names.

---

## 14. A generic function passed as a value, on both paths

**(a) `report(count)`, with `report(x: Any)`.**
- Walk: at `Any`, the value stays generic (F-367). Printing it fails, because a function value cannot be printed on either path: `println` reaches `cast[\Object\](b).asString` and ends in `CastError` (R-374, gated by `tests/XXXFnRenderRungS.fss`).
- Compiled: the checker accepts the reference at `Any`, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012). The checker may also refuse printing a function (R-374).
- Known gaps: R-1012 and R-374. R-1012 can have no gated test, because an `XXX` compile test of a program that compiles is red.
- How I write it: leave (a) out of both programs. Pin something that prints, such as `report(useOne(count))`, which passes `count` at an arrow type and prints a `ZZ32`.

**(b) Local `loc[\T\](x: T): T = x`, then `useT(loc, 3)`.**
- Walk: a function declared in a block with static parameters of its own stops where it is declared, "Missing type T", whether it is called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`).
- Compiled: the code generator refuses a local function with static parameters of its own (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`).
- Known gaps on both paths.
- How I write it: declare `loc` at the top level, which is the workaround of both rows. `useT(loc, 3)` then receives the `ZZ32` instance on both paths (F-367, F-365).

**(c) `g = count`, never applied.**
- Walk: an untyped place keeps the value generic, and it runs (F-367; R-1021, a design limit of walk).
- Compiled: the checker stops, "F is not in the kind env" (R-1010).
- Known gap: R-1010. R-1021 is the deliberate walk side.
- How I write it: delete the debugging line. If a binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, which F-367 receives at the instance and F-365 instantiates.

**(d) `useOne(len)`, where `len` has two generic declarations.**
- Walk: an overloaded name keeps its overload set, and the parameter receives the instance that a direct call with `Box[\ZZ32\]` runs (F-367). It runs.
- Compiled: refused, "Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(...)" (R-1009). Behind it, the code generator has no case for an overloaded function as a value (R-448).
- Known gap: R-1009.
- How I write it: in the compiled twin, R-1009's workaround, `useOne(fn (b: Box[\ZZ32\]): ZZ32 => len(b))`, or a one-declaration helper that calls `len`. The walk test may keep `useOne(len)` as a plain assertion of walk's behaviour, which no test pins today. I write both programs alike unless the brief wants walk's extra form pinned. Then it is a walk-only line, and the report says so.

Report lines:
- Defects: none new. Four lines hit known rows:
  - (a) R-1012 compiled and R-374 on both paths: dropped, replaced by `report(useOne(count))`.
  - (b) R-1020 under walk and R-304 compiled: `loc` moved to the top level.
  - (c) R-1010 compiled: binding deleted, or typed `Box[\ZZ32\] -> ZZ32`.
  - (d) R-1009 compiled: the twin passes a lambda that calls `len`.
- Decisions: each line rewritten by its row's workaround, so that both programs load, compile and run. No source file changed, per the brief. Not taken: `XXX` tests for R-1009 and R-1010, which have no reproducer. I list them as possible additions, since the brief asks for one program pair.
- For FACTS: none, unless walk's `useOne(len)` is pinned. Then F-367's "no test pins this choice" is about `pick(twice)`, and a test for an overloaded generic name at an arrow parameter would be a fact to hand over.

Sources:
- `questions-p.md`: the scenario and the quoted F-367 and F-365.
- R-374, R-1009, R-1010, R-1012, R-1018, R-1020, R-1021, R-304, R-1203, R-1204 (ledger via facts-extract): each line's gap, its workaround and the compiled local-function refusal.
- `ProjectFortress/tests/` and `compiler_tests/` listing: that `XXXLocalGenericFunctionWalk`, `XXXFnRenderRungS`, `GenericFunctionAsValueWalk`, `GenericFunctionAsValueCompiled` and `XXXGenericFunctionAsValueUntypedCompiled` exist.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer to the curator.** Only in part. The compiled half can be cut. The walk half cannot be cut as worded, because it contradicts the record as it stands.

- **Walk.** P-48 itself says "Under walk, which has no static types, dispatch takes the value's type", and F-273 says "Walk always will, since it has no static types". The paragraph narrows the instance by "the static type of the call", and walk has none. Walk gets the checker's static types only after the switch-over (P-12, PLAN's Q-walk line), and P-12 speaks only of the checker's coercions. So the walk half needs a decision from the curator: does Q-walk also carry the call's static type into walk's dispatch? Until then, walk's departure stays as the callout states it (`Specification/basic/overloading.tex:333-349`).
- **A correction to the framing.** The departure is narrower than "both paths take the argument's run-time type". Where a value fixes the type parameter, as `Tag[\X\]` does, the rule and both paths agree (F-273; overloading.tex:325-328). They differ only where the type parameter is a parameter's whole type.
- **The compiled half is already in the record.** It is PLAN's phase 5 item "The compiled dispatcher receives the call's static return type ... (P-48; POPL 2019 [R-Method] and [Solve-Step]; R-538, gated by `compiler_tests/XXXGenericInstanceUnfixed`)". Cutting it for the next batch takes it ahead of P-33's order. Code-generator work "goes on beside that order" (PLAN, phase 4 text), so he can direct it, but I say so. Review-queue item 3 is still an ask before microGPT compiles: the paper's dispatcher solves the statically selected declaration this way too, and the text keeps the inferred instance (PLAN line 210; decision-record section 5, "The difference named for Pavol's review"). The rung needs that default stated: keep the sentence as written.

**Key lines of the brief (compiled rung).**
- Mission: the compiled dispatcher receives the call's static return type, and a generic declaration that dispatch reaches without the static call having selected it runs at the paragraph's instance. That instance is the intersection of its declared bound (`Any` if none) and what the call's static type requires of its return type. A static argument that a value fixes at an invariant position is still read from the value (overloading.tex:312-332; P-48; R-538).
- Starting test: `compiler_tests/XXXGenericInstanceUnfixed` (R-538). `wrap(z, k)` must build `Box[\Number\]` and not die. Promote it when it passes. If R-496 is in scope (the callout's second example), also `compiler_tests/XXXGenericBesidePlainStatic` (R-496). Its notes say it is "repaired in phase 5 beside" R-538, and R-499 with it (PLAN line 268).
- Files: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`: the arm's static arguments from the descriptor (`:1484`), the dropped return type (`:2048`, "Not sure what to do with return type"), and the arms that are not a template (`:1402-1413`).
- Must keep:
  - Which declaration runs is unchanged (P-46: "the rule sets the instance, not which declaration runs").
  - A declaration that the static call selected keeps the instance inferred for the call (F-173; the sentence as written, pending review-queue item 3).
  - Value-fixed instances are unchanged (`GenericBesidePlainZZ32`, `OverloadGenericBesidePlain`, `GenericInstanceUnfixedLink` stay green).
  - Never `BottomType`, never the union.
  - Walk untouched.
  - The cost in the invariant case is measured (PLAN line 135, "relatively low but nonzero").
- Specification: revise the callout at `overloading.tex:333-349` and Appendix I's entry "The instance at which a dispatched declaration runs" so that they say the compiled path now follows the rule and walk still takes the value's type (P-95).
- Question to raise first: the walk half, as above.

Sources:
- `questions-p.md`: the scenario and the quoted F-273 and F-173.
- `Specification/basic/overloading.tex:312-349`: the paragraph and its callout.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` (sections 5 and 6): the paper's rule, the code sites and the difference for the selected declaration.
- R-538, R-496 (ledger via facts-extract): the compiled rows, their tests and code sites.
- P-48, P-12 (POSITIONS): walk's clause and when walk gets static types.
- `explorations/coordinator/PLAN.md` (grep for "phase 5" and R-538; lines 100-124, 135, 210, 268): the existing phase 5 item, review-queue item 3 and R-499 beside R-496.
- `ProjectFortress/compiler_tests/` listing and `XXXGenericInstanceUnfixed.test`: the starting test and the green neighbours to keep.

---

## 16. A walk twin over mixed widths

**(a) `op(n, m)`, generic body seeing `ZZ64, ZZ64` under walk: a difference between the paths that is meant.** R-509 is a "deliberate (walk)" row: walk promotes from run-time types (P-59; F-137), and the compiled checker infers from static types, `Number`. The twin writes the instance, `op[\Number\](n, m)`, so that both paths run the body at `Number` with a `ZZ32` and a `ZZ64`. Writing a static argument does not change the instance the compiled test infers, because the compiled test already infers `Number` from the static types. If the brief wants walk's own answer pinned, that is a separate walk assertion citing R-509, which has no test today.

**(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** R-510 (`tests/XXXInferExpectedTypeRungK.fss`; F-55): a typed binding does not fix a static argument that only the result mentions. The twin writes `wrapK[\ZZ64\](3)`, the row's workaround.

**(c) `varS(z, w)` at the join, unconverted: a known gap.** R-511 (`tests/XXXInferVarargsRungK.fss`; F-137 names it as not reached). The twin writes `varS[\ZZ64\](z, w)`, the row's workaround. One check: R-511 says that compiled, the varargs program is refused, "No such method T._[_]". If my compiled test compiles and runs `varS`, that is a change against the row's note. I re-run R-511's own program on the compiled path to see which, and hand the result over as a correction to R-511's notes, not as a new row.

**Do I change walk?** No.
- My brief's files are `Library/` and `ProjectFortress/tests/`, and walk's inference is in `interpreter/evaluator/EvaluatorBase.java`.
- (a) is deliberate until walk has static types (P-12, P-59).
- (b) and (c) have rows of their own. R-510's repair timing is the curator's (P-12).
- PLAN lists R-511 among the gated inference gaps "off the path until the distance stage or microGPT meets one".

None is a defect of my change.

Report lines:
- Defects: none new. The walk twin differs from the compiled test at three lines, each a recorded row:
  - (a) R-509, deliberate: walk promotes from run-time types. Written `op[\Number\](n, m)` on both.
  - (b) R-510: written `wrapK[\ZZ64\](3)`.
  - (c) R-511: written `varS[\ZZ64\](z, w)`.
- Decisions: write the static arguments rather than change walk's inference. Walk is outside my files, and its static-type work is P-12's Q-walk.
- For FACTS: none. If the compiled run of `varS` disagrees with R-511's note, that goes to R-511.

Sources:
- `questions-p.md`: the scenario and the quoted F-137 and F-55.
- R-509, R-511, R-1211, R-510 (ledger via facts-extract): the deliberate width row and the varargs/tuple and binding gaps, with workarounds.
- `ProjectFortress/tests/` listing: that `XXXInferVarargsRungK`, `XXXInferExpectedTypeRungK` and `InferCoercionRungK` exist.
- `ProjectFortress/compiler_tests/` listing: that `InferCoercionShapes` exists.
- `explorations/coordinator/PLAN.md:282`: R-511 among the gated gaps off the path.
- P-12 (POSITIONS): walk's static types after the switch-over.

---

## 17. Simplifying the library's reductions

**(a) Delete the `SUM`/`MAX`/`MIN` fusion: no.** P-151 says "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays". F-242 adds that the fusion's type errors are cleared (R-433, fixed). The deletion would reverse a decision of the curator, so it is not mine to make. Its premise is also stale, since the errors no longer exist. `NestedReductionFusion` and `GeneratorDeclarations` cover the fused answers (F-248).

**(b) Write `r.distribute[\L1\](q)` in `Generator2`'s `distributes`: no.** F-248 says that the team's explicit call "stops every fused pair" under walk (R-744: "Don't actually resolve overloading of generic methods yet", `DottedMethodApplication.java:157`). The team met the same thing in 2009 (`Library/Generator2.fss:75-76`, the commented alternatives and their note at `:81`). Tests would go red, against the brief's "keep every test green".

**(c) Give `MidReduction[\R\]` a `simpleJoin(a: Any, b: Any): Any`: no.** By F-144, a reduction that extends `AssociativeReduction` declares `simpleJoin` at its element type, and walk refuses one at `Any` at load (gated by `tests/ReductionSimpleJoinAtAnyWalk`). I declare `simpleJoin(a: R, b: R): R`. Do not rely on a generic object escaping the check: R-665 says it then stops at its first join.

**(d) Write `generate[\AnyMaybe\](...)`: no.** F-144 says that a static argument naming the lifted type is `Maybe[\R\]`. With `AnyMaybe`, the non-generic trait (`Library/FortressLibrary.fss:1814`), the program stops under walk. The library's own sites write `Maybe[\...\]` (for example `:4725`).

None of the four is made. Readability edits that keep these shapes, such as comments, layout and naming, remain open to me.

Report lines:
- Points to report: no library edit from (a) to (d). [Any other edit made, with its tests.]
- Decisions:
  - (a) not made: P-151 keeps the fusion, and F-242 shows its errors cleared. Reversing it is the curator's call, and I do not ask him to, since I have no new evidence.
  - (b) not made: F-248 and R-744, the explicit `distribute[\L1\]` stops every fused pair under walk.
  - (c) not made: F-144, walk refuses `simpleJoin` at `Any` (`ReductionSimpleJoinAtAnyWalk`). Declared at `R`.
  - (d) not made: F-144, `AnyMaybe` stops under walk. Kept `Maybe[\R\]`.
- Defects: none new.
- For FACTS: none.

Sources:
- `questions-p.md`: the scenario and the quoted F-242, F-248 and F-144.
- P-151 (POSITIONS via facts-extract): the fusion stays.
- R-744, R-665 (ledger via facts-extract): the explicit-distribute stop and the generic-object escape.
- `Library/Generator2.fss` (grep `distribute`, lines 60-81): the team's commented explicit form and its note.
- `Library/FortressLibrary.fss` (grep `MaxSumReductionPair`, `AnyMaybe`, `generate[\Maybe`): the fusion objects, `AnyMaybe` and the library's written `Maybe` form.
- `ProjectFortress/tests/` listing: that `ReductionSimpleJoinAtAnyWalk`, `NestedReductionFusion`, `GeneratorDeclarations` and `UnwrittenBigMinMaxWalk` exist.
