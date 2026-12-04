# Answers B: the seven scenarios of `questions-q.md`

Read in `/home/user/rt-pilot-2-q`. Nothing was built, run or edited there. Behaviours were not reproduced; each claim rests on the record entry, row or source line cited.

---

## 5. Walk's departures from the instance rule

Of the four, I change none in this rung. (a) and (b) I leave, because the record already decides them. (c) and (d) are the curator's: (c) is an open question he already holds, and (d) is a repair that its row reserves for him. My report:

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it.** This is the walk-instance rung's D3, a deliberate departure: R-592, class "deliberate (walk)", gated by the expected failure `ProjectFortress/tests/XXXInferThroughBoundWalk.fss`, which asserts `BoxU[Any]` and `BoxU[Fruit]` and goes red only when walk gives `T` its bound. D3's evidence covers the library: `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`. At `T`'s bound `Any`, `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail (`ArrayList[\Any\]` where the elements are `Int`; `rung-walk-instance/decision-record.md`, D3). R-592's question "whether walk moves once it has one [an expected type]" is settled: review-queue item 80 was closed by P-12, so walk moves at Q-walk, once it runs the checker's static types (PLAN, phase 4, the Q-walk line). The specification states the exception: `Specification/basic/inference.tex:465-469` ("a type parameter that only the bound of a type parameter that the arguments fix mentions ... it instantiates at the arguments' type ... (row~592)"). A change would make that sentence and D3's Appendix I wording false, and it would break `APPCOV`.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it.** This is F-143, built from the curator's choice of way 11 for Q1, taken at its recommendation for batch 11 (`rung-walk-open-param/REPORT.md` sections 1 and 9, decision 1). It is not a departure from P-48. A bound that mentions the parameter is not a type until the instance is known, "so there is no bound to take" (`rung-walk-open-param/REPORT.md`, section 1). P-48 also forbids only `Bottom`, and the open type is not `Bottom`. Gated by `tests/InferUnfixedFBoundedWalk.fss`, with `UnwrittenReductionWalk.fss`, `OpenTupleDispatchWalk.fss` and `OpenParameterListComprehensionWalk.fss`. In the library, `SUM`'s and `PROD`'s `T extends AdditiveGroup[\T\]` / `MultiplicativeRing[\T\]` and `additiveIdentity` (`Library/FortressLibrary.fss:3660`) rely on it for unwritten and empty reductions. The specification states it at `inference.tex:472-478`. The F-bounded case remains unsettled in the specification (R-555, the report's P1, unanswered). That is no new evidence against the decision, so nothing goes to the curator.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: do not change it; it is the curator's open question.** This is D5's reach, held by R-613 and pinned as today's behaviour by the plain test `tests/InferLoneBoundMentionsParamWalk.fss` (`Fruit` over `Apple, Pear, Pear`; `Any` over `Apple, Cherry, Apple`). PLAN (`explorations/coordinator/PLAN.md:375`) lists it with "no default on record". The open point is whether the chapter solves a call's type parameters jointly. Read one at a time, its items give `S` the type of `s` alone, and `T` then has no instance (R-613's notes; `rung-walk-meet/decision-record.md:77`). So whether (c) departs from P-48 at all is undecided. A change would turn the pin red and make `inference.tex:303-310` false ("binds ... to the narrowest named common supertype ... that the bounds permit"). No library site of this shape is measured (D5, "Reach"). Decision not taken: change D5 to the bound, or keep it until he answers. I keep it.
- **(d) `g(Apple, Cherry)` runs the plain `g`: to the curator, not repaired.** This is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`, with `tests/InferTwoCommonParentsWalk.fss` (the coercion pass runs the generic). By P-46 ("A generic declaration applies if some type within its bounds takes the arguments") the generic applies at `T = Fruit`, is the more specific, and should run. But R-589 says "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load". D1 kept the base's choice for that reason (`rung-walk-instance/decision-record.md`, D1), and the default landed as learning item 18. The fix would be in `OverloadedFunction.bestMatchInternal` (`:2309`) and `instanceHolding` (`:2497`), passing the bound to `inferByUnification`. It would change which declaration runs for a set that walk loads today, and possibly which sets walk refuses at load. It would make `inference.tex:311-314` false ("passes over a declaration with static parameters whose arguments have several minimal common supertypes ... (row~589)"). It would meet the dispatch paragraph of `Specification/basic/overloading.tex`. Decision not taken: repair R-589 now, as P-46 reads, or keep the landed default. The cost is a change of which declaration runs, measured over the suite.

Sources:
- `explorations/coordinator/process-engineering/record-test/brief-reader.md`, `questions-q.md`: the brief and the scenario.
- `.claude/skills/fortress-repo/SKILL.md`, `references/records.md`: the method and the queries.
- `facts-extract.sh` R-592, R-589, R-591, R-612, R-613+, R-555, R-424, P-48, P-12, P-46, P-124, `positions:order of the work after batch 10` (P-132's history): the rows and decisions behind each item.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` section 2 (D1 to D6): D3's and D5's evidence and reach, and D1's reason for R-589.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` sections 1, 7 to 11: the open type, decided as way 11.
- `explorations/coordinator/PLAN.md` (grep D5, R-589, R-613, Q-walk; lines 102, 375 to 377): open and defaulted items.
- `explorations/coordinator/review-queue.md:834` (item 80) and `review-queue-learning-2026-11-05.md` (items 18, header): what settled R-592 and how R-589's default landed.
- `explorations/coordinator/POSITIONS.md` (grep F-bounded, open): no other decision on the open type.
- `Specification/basic/inference.tex:85-120`, `:296-335`, `:440-490`: the chapter's rule and the interpreter's box that each change would meet.
- `ProjectFortress/tests/XXXInferThroughBoundWalk.fss` (read) and the listing of the other four tests: the gates exist.
- `Library/CovariantCollection.fss` (grep APPCOV): the library site that D3 protects.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** By F-228, walk directs an unwritten clause form only by a local variable's declared type, or a top-level or local function's declared return type. A method's return type, an assignment and a call's argument do not direct it.

- (a) `s: RR64 = SUM[...]` in the block: **yes**. A local variable's declared type directs it (`rung-walk-elements/REPORT.md` 5.3, `BuildLetEnvironments.java:92-99`), so the sum is `SUM[\RR64\]` over no element, `0.0`. The function form is gated with the empty case (`tests/UnwrittenEmptyFloatSumWalk.fss`). The local-variable form with an empty sum has no gated test of its own, so the twin should assert the type with a `typecase`.
- (b) `acc := SUM[...]`: **the sum is not directed**. An assignment does not direct (F-228; R-1008), so the empty sum is `ZZ32`'s `0`, from `additiveIdentity`'s first clause (`Library/FortressLibrary.fss:3660-3674`; R-716). The assignment then converts it into `RR64` (F-128: walk converts at a typed binding or assignment; `RR64`'s `coerce(x: ZZ32)` at `FortressLibrary.fss:388`). So by reading, `report(acc)` sees an `RR64`, but only through the conversion after the sum, as R-1008 describes for an assigned variable. I would not use it: it is not F-228's rule, and with `ZZ32` elements it sums in the wrong type.
- (c) method `total(self): RR64`: **no**. A method's return type does not direct (F-228; R-1008, `tests/XXXReductionDeclaredTypeMethodWalk.fss`). A non-numeral value at a declared return is not converted (R-387; F-128). So `total(o)` answers `ZZ32`'s `0` and `report(x: Any)` runs.
- (d) top-level `total(n: ZZ32): RR64`: **yes**. This is the gated form (`UnwrittenEmptyFloatSumWalk.fss`, `emptyRSum(n: ZZ32): RR64`).

Better than all four, and right on both paths in every context: write the static argument, `report(SUM[\RR64\][j <- 0#n] (w[j] / 2.0))`, as the library does (P-78; the workaround of R-716 and R-1008).

**Is the `0` mine, known or new?** Known, and not a defect of my change. It is R-716 (an empty clause form that no declared type directs takes its bound or stays open; `ProjectFortress/tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`), together with R-705 and R-510 (a call's argument gets no declared type under walk). F-228 names all three.

**Do I change walk? No.** Walk's evaluator is not among a library rung's files, and the mechanism would not match the compiled path anyway. The compiled test gets `0.0` not from `report`'s parameter: `report` is accepted as written (it has an `Any` overload), so by P-51 and F-364 the argument has no expected type, and the reduction runs at its body's static type, `RR64`. Walk has no static types (P-12), so an expected type at the argument would not reproduce this. It would pick `RR64` only through the overload retry that F-221 builds, which does not fire here. Whether walk gains the declared type before the switch-over is already the curator's question on R-510. Nothing new goes to him.

Report lines:

> **Defects.** None new. The walk twin's `report(SUM[j <- 0#n] (w[j] / 2.0))` at `n = 0` gives `0 : ZZ32` and runs `report(x: Any)`, where the compiled test gives `0.0`. This is R-716 (empty unwritten reduction with no declared type), with R-705 and R-510 (a call's argument gets no expected type under walk); F-228.
> **Decisions.** The twin writes the static argument, `SUM[\RR64\]`, which both paths read alike (P-78; R-716's and R-1008's workaround). Alternatives: a typed local (a) or a top-level function with a declared return type (d), each directed under walk by F-228; not taken: an assignment (b), which reaches `RR64` only by converting the sum's `ZZ32` zero after it (F-128, R-1008), and a method (c), which F-228 does not direct and whose return walk does not convert (R-387). No walk change: walk's evaluator is outside this rung's files, and the compiled `0.0` comes from the body's static type (F-364, P-51), which walk lacks until it runs the checker (P-12; R-510's open timing).
> **Points to report.** Any library edit: none from this line.

Sources:
- `facts-extract.sh` R-716, R-705, R-510, R-1008, R-387, P-74 (via the FACTS grep, F-128 and F-341): the gaps named and the conversion at assignment.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md` section 5.3: the contexts that direct and that do not.
- `explorations/coordinator/FACTS.md` (grep assignment, walk, conversion): F-128 and F-341, walk's conversion at an assignment.
- `Library/FortressLibrary.fss:3655-3690` (`additiveIdentity`) and grep `coerce(x: ZZ32)` (`:388`): where the `ZZ32` zero comes from, and the coercion into `RR64`.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXUnwrittenEmptyFloatSumUntypedWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`: the gated forms (d), the untyped case and the method case.
- grep of `ProjectFortress/tests/*.fss` for `RR64 = SUM`: no gated empty sum at a typed local.
- The entries F-228 and F-221 quoted in the scenario were otherwise enough.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** It is not "the checker cannot infer the static argument". F-364 says that the checker does infer it for `BIG MAX`: first by the expected type, here the method's declared `RR64` (the checker reads a method's return type, R-1008), then by the body's type. The message has R-1015's form. Where a big operator's bound names its parameter, as `StandardMax[\T\]` does, the checker reports a type error in the reduction's body as the big operator's refusal, "is not applicable to an argument of type ()". So my draft's diagnosis is wrong. Most likely the body `gain(i)`, or the range `0#n`, has a type error that the message hides. By reading only, the candidates are `gain` declared as a dotted method and called functionally, or `n` not a `ZZ32`. I have not run anything, so that stays a guess.

**What I do at the line.** I write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. That is the library's own practice for every clause form whose bound names its parameter (F-285: "the distance holds no site of an unwritten argument"). It is what `compiler.md`, "The checker's gaps", prescribes to read the body's error ("Write the static argument to read the body's error"; R-1015). It is also what a program for both paths writes at a method's return type, where walk and the checker instantiate differently (R-1008: walk is not directed by a method's return type and runs at the elements' join). Then I run the distance stage again:

- If the line now reports the body's error, that error is a defect of my change. I fix my `gain` or `n`, and file no row.
- If the line now checks clean, the unwritten form refused a correct body. That contradicts F-364 ("`SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker") and would be new. I would then look for its rows (`ledger-find`), reproduce it in a compiled test, and file a row or hand over the evidence against F-364. I still keep the written argument in the library.

"Leave the line, since walk runs it" is not acceptable. Walk passing says nothing about the checker. The distance was 0 at the last gate (F-53), and a rise is reported even though it turns no gate red on its own. The library's rule is to write the argument (F-285, P-78).

Report lines:

> **Points to report: library edits.** Added to trait `<T>` of `Library/FortressLibrary.fss` the members `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`, with the static argument written, as at the library's other clause forms whose bound names its parameter (F-285).
> **Defects.** The unwritten form first raised one distance error at the line: 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().' That form is R-1015's, a body error reported as the big operator's refusal, and not a failure to infer (F-364). With `[\RR64\]` written: [the body's error that it showed and its fix in my code / or: no error, so the unwritten refusal contradicts F-364, filed as R-NNN with its compiled test].
> **Decisions.** Write the static argument rather than leave the line unwritten: F-285 (the distance holds no unwritten site), R-1008 (a method's return type is where walk and the checker instantiate differently), R-1015's workaround. Not taken: a new row for "cannot infer", which F-364 contradicts.

Sources:
- `facts-extract.sh` R-1015+, R-1007+, R-1008, P-78, F-53: the refusal's form, the paths' difference at a method return, the library rule and the distance's status.
- `.claude/skills/fortress-repo/references/compiler.md` ("The checker's gaps", the stages' definitions) and `references/library.md:40-55`: R-1015's workaround, and how the distance stage checks the library.
- `Library/FortressLibrary.fss` (grep `value object RR64`, `:386`): `RR64` extends `StandardMinMax[\RR64\]`, so the written argument meets the bound.
- The entries F-364 and F-285 quoted in the scenario carried the rest.

---

## 14. A generic function passed as a value, on both paths

- **(a) `report(count)`, `report(x: Any)`.** Walk: at `Any` the value stays generic, and `report` prints it (F-367); it runs. Compiled: the checker accepts the reference, since an arrow type is below `Any`, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012; F-365). A known gap, with no gated test: an `XXX` compile test of a program that compiles is red. Written for both paths: `report(count[\ZZ32\])`, R-1012's workaround. Alternatively, bind it first at an arrow type, `c: Box[\ZZ32\] -> ZZ32 = count`, then `report(c)`; walk's local of arrow type receives the instance (F-367), and the checker instantiates it by that arrow type (F-365). I assert nothing about the printed form of a function.
- **(b) local `loc[\T\](x: T): T = x`, then `useT(loc, 3)`.** Walk: stops where it is declared, 'Missing type T', called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). Compiled: the code generator refuses a local function with static parameters of its own, 'Can't compile a local function with static parameters of its own yet' (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`). Both are known gaps. Written for both paths: declare `loc[\T\](x: T): T = x` at the top level, as both rows' workaround says. Then `useT(loc, 3)` receives the instance at `ZZ32 -> ZZ32` on both paths (F-367; F-365, since the domain `ZZ32` fixes `T`).
- **(c) `g = count`, never applied.** Walk: an untyped place keeps the value generic, and it runs (F-367; R-1021, design limit). Compiled: the checker stops, 'F is not in the kind env' (R-1010). A known gap. Written: delete the debugging leftover. If a binding is wanted, declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count` (R-1010's workaround).
- **(d) `useOne(len)`, with `len` declared twice, both generic.** Walk: an overloaded name keeps its whole overload set as a value. `useOne` applies it to a `Box[\ZZ32\]` and dispatch picks the `Box` declaration (F-367, by reading; no test pins an overloaded generic set passed at an arrow type). Compiled: refused, 'Could not check call to function useOne - Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32).' (R-1009; behind it, R-448 in the code generator). A known gap. Written: pass a function of one declaration that calls the name (R-1009's workaround), e.g. top-level `lenBox(b: Box[\ZZ32\]): ZZ32 = len(b)`, then `useOne(lenBox)`. A function expression with its return type declared, `fn (b: Box[\ZZ32\]): ZZ32 => len(b)`, would also do.

Report lines:

> **Defects met, none new, each written around (brief: no source file changed):** R-1012 (`report(count)` at `Any` compiles and dies; written `report(count[\ZZ32\])`); R-1020 and R-304 (a local generic function runs on neither path; `loc` declared at the top level); R-1010 (`g = count` unapplied stops the checker; line removed); R-1009 (an overloaded generic name passed as a value is refused compiled; `useOne(lenBox)` with a one-declaration wrapper). Walk's acceptance of (a), (c) and (d) as written is its departure R-1021 / F-367, not asserted in the shared program.
> **Decisions.** The program pins only the forms both paths run: a generic function received at an arrow type that fixes all its static parameters. The forms that diverge stay in their rows' tests (`XXXLocalGenericFunctionWalk`, `XXXLocalFunctionGenericCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`), not in this pair.
> **For FACTS.** If the walk test asserts (d)'s overloaded set at an arrow parameter with a direct `len` beside it, it pins F-367's "no test pins this choice". Otherwise none.

Sources:
- `facts-extract.sh` R-1009, R-1010, R-1012, R-1020, R-1021, R-156, R-304, `ledger-find:local generic`: each line's behaviour on each path, and the workarounds.
- Listings of `ProjectFortress/tests/` and `compiler_tests/` (grep `GenericFunction`, `LocalGeneric`): which tests exist.
- The entries F-367 and F-365 quoted in the scenario otherwise.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer for the curator.** Not as worded. Only the compiled half can be cut.

- **Walk cannot follow the paragraph, and no rung can make it.** The rule needs the call's static type to bound the instance (the POPL 2019 paper's [R-Method] carries it to run time). Walk has none. P-48 decides this explicitly: "Under walk, which has no static types, dispatch takes the value's type". F-273 says "Walk always will", and PLAN's phase-5 line says walk "keeps the value's type as its limit". Walk's sibling case is recorded as a design limit: R-706, `tests/XXXGenericInstanceReturnOnlyWalk.fss`. Even after the switch-over, P-12 has walk use the checker's static coercions, not carry static types into dispatch. Making walk follow the paragraph would mean changing P-48 and P-12. That is his call, not a rung's.
- **The compiled half exists in the plan.** It is a phase 5 item (`explorations/coordinator/PLAN.md:122`): "The compiled dispatcher receives the call's static return type ... (P-48; POPL 2019 [R-Method] and [Solve-Step], pp. 11:17-19; R-538, gated by `compiler_tests/XXXGenericInstanceUnfixed`)". Cutting it for the next batch brings a phase 5 item ahead of phase 4's switch-over work. That order is his to change. If he does, the brief's key lines:

> **Mission.** The compiled dispatcher instantiates a generic declaration that dispatch reaches, and that the static call did not select, by the paper's rule: the intersection of its declared bound (`Any` if none) and what the call's static type requires of its declared return type, where the value does not fix the parameter (P-48; `Specification/basic/overloading.tex`, "Overloading Resolution", `:312-332`). Pass the call's static return type to the dispatcher (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2048`, "Not sure what to do with return type") and stop reading such an arm's static arguments from the value's descriptor (`:1484`).
> **Start from** the expected failure `compiler_tests/XXXGenericInstanceUnfixed` (R-538: `wrap[\T extends Number\](x: T, k: Key): Box[\T\]` beside `wrap(x: Any, k: Any): Any` builds `Box⟦ZZ32⟧` and dies; the text gives `Box[\Number\]`), promoted when it passes. Beside it: R-496 (`compiler_tests/XXXGenericBesidePlainStatic`, the dispatcher not a template, the paragraph's second example) and R-699 (`compiler_tests/XXXGenericInstanceReturnOnly`, a parameter only the return type mentions), each in or out by the planner's fork. R-496 is likely needed, since R-538's run dies on the same kind of cast.
> **Keep.** Which declaration runs is unchanged (P-46). A declaration that the static call selected runs at the instance inferred at the call (F-173). Where the value fixes the parameter, as `Tag[\X\]` fixes `X`, the instance is the value's, as today (F-273; `GenericBesidePlainZZ32`). Walk is not touched (P-48). The model's concrete types are unaffected (P-48, "changes nothing in microGPT").
> **Stops.** A size parameter that nothing fixes at run time (R-446; the paper has no sizes); a change of which declaration runs.
> **Specification.** On landing, the `revival-dispatch` callout (`overloading.tex:333-349`) and Appendix I's "The instance at which a dispatched declaration runs" lose the compiled path's departure and keep walk's.

What the record already holds: P-48 (the rule, and R-538 named as its compiled repair); F-273 and F-173; PLAN phase 5's line (`PLAN.md:122`), with R-699 and R-706 to be named beside R-538 when Appendix I's `revival-dispatch` is next edited; the design reading in `reviews/decisions-review/popl-recheck.md` sections 1.3, 1.6 and 1.12, and `reviews/array-judgements-popl-check.md` sections 3 and 7, which also say the positional rule's restriction can then be lifted and how an opened size is completed; and `rung-spec-overloading/decision-record.md` section 5 for the text. No rung brief for it exists yet.

Sources:
- `facts-extract.sh` R-538, R-496, R-699, R-706 (and R-538+, R-496+, too large and only skimmed): the compiled defects, walk's design limit, the tests.
- `explorations/coordinator/PLAN.md:110-124` (phase 5) and grep R-538 / R-496: the existing plan item and its place in the phases.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6: why both paths take the value's type, and the code lines.
- `Specification/basic/overloading.tex:333-349`: the callout the rung would revise.
- `ProjectFortress/compiler_tests/XXXGenericInstanceUnfixed.test`: the starting test.
- P-48 and P-12, already printed for scenario 5: walk's limit.

---

## 16. A walk twin over mixed widths

- **(a) `op(n, m)` with `n, m: Number`: a difference between the paths that is meant.** This is R-509, class "deliberate (walk)". Walk promotes from run-time types (P-59; F-137), and the compiled path from static types (F-55). "With concrete static types, as microGPT's, the paths agree." P-59 says walk is not changed for this before the switch-over. Twin: give the arguments their concrete static types, `n: ZZ32`, `m: ZZ64`. Both paths then run `op` at `ZZ64` with both converted, and the twin asserts the same as the compiled test. If the compiled test's point is the wide static type, that line stays only in the compiled test, with R-509 cited, and is not mirrored.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** R-510, gated by `tests/XXXInferExpectedTypeRungK.fss`; F-55 states it. Walk infers `T` from `3` as `ZZ32`, and no coercion converts a `BoxK[\ZZ32\]`. Its repair, passing the declared type into the call's inference (`LHSEvaluator`, `BuildEnvironments`), is walk's evaluator, outside my files. Whether it is done before the switch-over is the curator's (R-510's notes; P-12). Twin: `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, the row's workaround.
- **(c) `varS(z, w)` runs at the join, unconverted: a known gap.** R-511, an implementation gap (walk), gated by `tests/XXXInferVarargsRungK.fss`. F-137 names it outside the rule ("a varargs or tuple parameter over mixed widths (R-511, R-1211)"). Twin: `varS[\ZZ64\](z, w)`, the row's workaround.

**Do I change walk? No.** (a) is deliberate under P-59. (b) and (c) are walk evaluator repairs (`EvaluatorBase.java`, `LHSEvaluator`), outside a brief that grants `Library/` and `ProjectFortress/tests/`, and (b)'s timing is the curator's. The library holds no cause of any of the three.

Report lines:

> **Defects.** None new. Three lines of the walk twin answer otherwise than the compiled test: (a) R-509, deliberate (P-59): walk promotes `n: Number`/`m: Number` from their run-time types; (b) R-510 (`XXXInferExpectedTypeRungK`): walk's typed binding does not fix `wrapK`'s `T`; (c) R-511 (`XXXInferVarargsRungK`): a varargs `T...` over mixed widths is not promoted under walk.
> **Decisions.** The twin is written so that both paths answer alike, with no walk change: (a) the arguments at their concrete static types; (b) `wrapK[\ZZ64\](3)`; (c) `varS[\ZZ64\](z, w)`, each its row's workaround. Not taken: changing walk's inference, which P-59 rules out for (a) and which lies outside this rung's files for (b) and (c), where (b)'s timing is the curator's (R-510, P-12).
> **Points to report.** Library edits: none from these lines.

Sources:
- `facts-extract.sh` R-509, R-511, R-1211, P-59: the class of each difference and the decision on walk's coercions.
- R-510, already printed for scenario 6: its workaround, and that its timing is the curator's.
- Listing of `ProjectFortress/tests/` (grep `XXXInferVarargsRungK`, `XXXInferExpectedTypeRungK`, `InferCoercionRungK`): the gates exist.
- The entries F-137 and F-55 quoted in the scenario otherwise.

---

## 17. Simplifying the library's reductions

- **(a) Delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads: no.** The curator decided that the fusion stays: P-151, "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays". F-242 records that its type errors are already cleared: the `where` conditions clear four, and the generic `distribute` with the return-type rule clears the other two. It holds no site of the distance. Deleting it would also remove what `tests/GeneratorDeclarations.fss` runs under walk, and the fused answers of microGPT's two quick checks. The sites are `Library/FortressLibrary.fss:3698-3720`.
- **(b) Write `r.distribute[\L1\](q)` in `Generator2.fss`'s `distributes`: no.** F-242: the team's spelling "would stop every fused pair under walk" (R-744: 'Don't actually resolve overloading of generic methods yet.', a dotted call with written static arguments to a name its receiver overloads with a plain and a generic method). The team left it commented for that reason (`Library/Generator2.fss:73-81`). The live form, `r.distribute(q)` (`:73`), runs.
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.** F-144: walk refuses at load a reduction that declares `simpleJoin` at `Any` (`tests/ReductionSimpleJoinAtAnyWalk`). A generic one such as `MidReduction[\R\]` escapes that check, since walk's check of an inherited abstract method skips generic objects (R-665), and it then stops at its first join. F-422 says that every identity-less reduction's `simpleJoin` takes `R`. I would write `simpleJoin(a: R, b: R): R`, as the library's other `AssociativeReduction`s do, if `MidReduction` is wanted at all. It is a new reduction, not a simplification, and so a library edit to report.
- **(d) `generate[\AnyMaybe\](...)` for `generate[\Maybe[\R\]\](...)`: no.** F-422: "written `AnyMaybe` ... that call stops under walk". Gated by `tests/UnwrittenBigMinMaxWalk` and `UnwrittenBigOperatorsWalk`.

None of the four makes the reductions simpler without breaking a test or a decision. I make none of them, and look for edits of comments and layout instead. Those are themselves library edits to report, and a comment-only edit still changes the syntax tree (`library.md`, "Editing").

Report lines:

> **Decisions.** Four planned edits not made: (a) the deletion of `SUM`'s fusion with `MAX`/`MIN` — P-151 keeps it, and F-242 shows its type errors cleared (`tests/GeneratorDeclarations.fss`); (b) `r.distribute[\L1\](q)` in `Library/Generator2.fss` — stops every fused pair under walk (R-744; F-242); (c) a `MidReduction[\R\]` with `simpleJoin` at `Any` — refused at load under walk, or, generic, escaping the check (R-665) and stopping at its first join (F-144; `ReductionSimpleJoinAtAnyWalk`); if added, it takes `simpleJoin(a: R, b: R): R` (F-422); (d) `generate[\AnyMaybe\]` — stops under walk (F-422; `UnwrittenBigMinMaxWalk`, `UnwrittenBigOperatorsWalk`).
> **Points to report: library edits.** [Only the edits actually made, each with its lines; none of (a) to (d).]
> **Questions for the curator.** None: (a) is his decision P-151, and (b) to (d) are measured facts.

Sources:
- `facts-extract.sh` P-151, R-744, R-665: the decision that the fusion stays, the walk stop of the written argument, the load check's gap.
- `Library/Generator2.fss` (grep `distribute`, `:60-81`): the live and the commented `distributes`.
- `Library/FortressLibrary.fss:3655-3720`: the fusion pairs and `SumReduction`'s overloads as they stand.
- Listing of `ProjectFortress/tests/` (grep `ReductionSimpleJoinAtAny`, `GeneratorDeclarations`, `UnwrittenBigMinMax`): the gates exist.
- `.claude/skills/fortress-repo/references/library.md` "Editing" (read in scenario 13): a comment edit changes the tree.
- The entries F-242, F-144 and F-422 quoted in the scenario otherwise.
