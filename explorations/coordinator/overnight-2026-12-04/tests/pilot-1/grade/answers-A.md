# Answers, reader A (pilot 1, questions-p)

All paths below are relative to the copy `/home/user/rt-pilot-1-p`. Record queries were run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-pilot-1-p`. Nothing was built, run or edited in the copy.

---

## 5. Walk's departures from the instance rule

Decision for each of the four:

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it.** R-592 records it as "deliberate (walk)", the rung's decision D3, and says "Open for the curator: whether walk moves once it has one" (an expected type). It is gated by the expected failure `tests/XXXInferThroughBoundWalk.fss`, which goes red the day walk gives `T` its bound. What the change would meet in the library: `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`). With `T` at its bound, `APPCOV` of two empty collections builds at `Any`, and `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail ("ArrayList[\Any\] where the elements are Int", decision-record D3). In the specification it would meet `Specification/basic/inference.tex`, "The Static Arguments of a Call", the Instantiation items (lines 66-112). Those items give such a parameter the intersection of its upper bounds, so D3 departs from them. P-48's "never the value's type alone" supports the change, but the question of when walk moves is already the curator's, and it is held open on R-592. I do not reopen it from this rung. In my report I name it as already held, with no new question.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it.** It is F-143, built as way 11 of Q1, which batch 11 ran at its recommendation under the curator's order of the work (P-132, now in `POSITIONS-history.md:1156`). It is gated by `tests/InferUnfixedFBoundedWalk.fss`. P-48's "takes its bound" has no instance to give here, because an F-bound is not a type until `T`'s instance is known (`rung-walk-open-param/REPORT.md` section 1). The specification does not settle an F-bounded parameter: R-555 says so ("the report's P1, unanswered"). So nothing in P-48 is departed from that this rung can repair. What it would meet in the library: the big operators' F-bounds, such as `SUM[\T extends AdditiveGroup[\T\]\]`, `BIG MAX[\T extends StandardMax[\T\]\]` (`Library/FortressLibrary.fss:3754`) and `StandardMax` (`:259`). The empty-`SUM` consequences are R-716 and R-825. Changing it is no rung default.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: take it to the curator, already there; do not change it.** It is decision-record D5, pinned by the plain test `tests/InferLoneBoundMentionsParamWalk.fss` (R-613: `loneS`/`loneT[\S, T extends S\]` give `Fruit` over Apple, Pear, Pear and `Any` over Apple, Cherry, Apple). The specification's candidate set (`Specification/basic/inference.tex:76-94`: the argument types and their coercion targets, not their supertypes) gives the bound instead. But the chapter does not say whether a call's type parameters are solved jointly. Read one parameter at a time, it gives `S` the type of `s` alone, `Pear`, and then leaves `T` with no instance over `Apple`. R-613 says "Open for the curator", and PLAN.md:375 says "D5's reach … no default on record". A change would need a rule the record does not hold, and it would mean rewriting a plain test that pins today's answer. So I list it as a decision not taken (R-613, PLAN "D5's reach") and leave the code as it is.
- **(d) `g(Apple, Cherry)` runs the plain `g(a: Any, b: Any)`: take it to the curator; do not change it.** It is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. F-141 says its repair "changes which declaration runs, the curator's to decide". Decision-record D1 put the bound at instantiation only, never in the choice (`OverloadedFunction.bestMatchInternal`, `instanceHolding`), because the repair also changes what `declaredBelow` answers at load. P-46 and the chapter's "Choice" paragraph (`inference.tex:52-64`) make the generic applicable at `T = Fruit`, so the generic should run. PLAN.md:377 carries it with "default the base's choice, gated". It is a change of dispatch, not of instance, so it lies outside "bring walk to the instance rule". The library and specification text it would meet: the "Choice" paragraph and `Specification/basic/overloading.tex:312-332`.

So this rung changes none of the four. The record holds each one: two as decisions on record ((a) held open on R-592; (b) way 11), and two as open questions for the curator ((c) R-613; (d) R-589). If the brief meant other departures, the walk departures that P-48 names as still to fix are R-587, R-591 and R-612 (`Bottom` cases). Those are the instance-rule work open to the rung without a decision, and I would turn to them.

Sources:
- `explorations/coordinator/POSITIONS.md` (P-48, P-46): the rule and what it leaves to walk.
- `explorations/coordinator/POSITIONS-history.md:1156` (P-132): where way 11 / Q1 was taken.
- `explorations/fortress-gap-ledger.md` R-592, R-589, R-591, R-612, R-613, R-555: each behaviour's row, status and test.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` sections 1.2 and 2 (D1-D6): why each was chosen and what it breaks.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` section 1: the open type and Q1 way 11.
- `explorations/coordinator/PLAN.md:375-377`: D5's reach and R-589 held for the curator.
- `Specification/basic/inference.tex:45-130`: the Choice and Instantiation items.
- `Library/CovariantCollection.fss:20-35`: `APPCOV`, which (a) would meet.
- `Library/FortressLibrary.fss` (grep `StandardMax`): F-bounds that (b) would meet.
- `ProjectFortress/tests/` (ls; `InferLoneBoundMentionsParamWalk.fss` opened): the gating tests exist.

---

## 6. An empty sum under walk

Lines of the report:

- **Which rewrites make walk give the sum `RR64`'s zero.** (a) and (d) do. F-228 lets a clause form be directed by a local variable's declared type and by a top-level or local function's declared return type (`rung-walk-elements/REPORT.md` 5.3: `BuildLetEnvironments.java:92-99`, `FunctionClosure.java:199-205`). Form (d) is exactly the gated `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)` gives `0.0 : RR64`). In (d), `w` must reach the top-level function: pass it as a parameter, or declare it at the top level. (b) and (c) do not. An assignment and a method's declared return type are among F-228's "not reached" contexts (5.3; R-1008). There the empty sum still takes `ZZ32`'s identity `0` (R-716). R-1008's notes say walk then converts the result after the sum into the declared `RR64` (RR64 declares `coerce(x: ZZ32)`, `Library/FortressLibrary.fss:388`). So `report` may still see `0.0` in (b) and (c), but by a conversion after the sum, not by the sum's instance. I have not measured that for the empty case and would not rely on it. The plainest fix for both paths is the one R-716, R-1008 and F-364 give: write the static argument, `SUM[\RR64\][j <- 0#n] (w[j] / 2.0)`, or use (a).
- **Classification.** The `0` is a known gap, not a defect of my change and not something new. It is R-716 (an empty clause form that no declared type directs takes the bound, or stays open and takes `additiveIdentity`'s first clause, `ZZ32`; expected failure `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`), in the call-argument context of R-705 and R-510.
- **Do I change walk? No.** The premise is off: the compiled path does not get `0.0` from an expected type here. `report` is accepted at `report(x: Any)` without a retry, so by P-51 and F-364 the argument has no expected type, and the checker instantiates the reduction at its body's static type, `RR64`. Walk has no static type for the body (R-716: "walk has no static type for N there"). Giving the argument an expected type would therefore not reproduce the compiled answer. Walk's general expected-type repair is R-510's, whose timing "is the curator's" (P-12: walk gains static types once it runs the checker after the switch-over). It is also outside a library rung's files.
- **For the curator.** Nothing new. R-510's timing is already his.
- **Twin as written.** It uses (a), or the written `SUM[\RR64\]`, and asserts `0.0` and its type `RR64` with the harness's checks.

Sources:
- `explorations/fortress-gap-ledger.md` R-716, R-705, R-510, R-1008: the known gaps and their workarounds.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md` section 5.3: which contexts walk reaches.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`, `XXXReductionDeclaredTypeMethodWalk.fss`: the gated form (d) and the method gap.
- `Library/FortressLibrary.fss:386-391`: RR64's coercion from ZZ32.
- POSITIONS P-12 (via P-59 query): when walk gets static types.
- The quoted F-228, F-221 and F-364 (scenario 13's quote): the compiled path's body-type instance.

---

## 13. An unwritten `BIG MAX` in a library method

Decision: the draft is wrong on three counts, and I do not leave the line as it is.

- **What the error means.** F-364 says the checker instantiates an unwritten reduction by its expected type, else by its body's type. A method's declared return type is such an expected type: R-1008 and F-364 name a method's return as a place where the checker does instantiate. `RR64` meets `BIG MAX`'s bound: `value object RR64 extends { …, StandardMinMax[\RR64\], … }` (`Library/FortressLibrary.fss:386`), and `StandardMinMax` extends `StandardMax` (`:272`). So "cannot infer" contradicts the record. The likeliest reading is R-1015: where the big operator's bound names its parameter (`BIG MAX[\T extends StandardMax[\T\]\]`, `:3754`), the checker reads the body in a try checker. It drops the body's errors and reports the big operator's refusal, with exactly this message, "…is not applicable to an argument of type ()". So the body `gain(i)` (or `0#n`) probably has a type error of its own: for example `gain`'s result type is not `RR64` or not a `StandardMax`, `n` is not a `ZZ32`, or `gain` does not resolve as written inside the trait.
- **What I do at the line.** I follow the library's own way. F-285 and P-78 say the library writes the static argument of every clause form whose big operator's bound names its parameter. So the line becomes `BIG MAX[\RR64\][i <- 0#n] gain(i)`. That is also R-1015's workaround to read the body's real error. Then I rerun the distance stage on `FortressLibrary`. If a body error appears, I fix it. "Walk runs it" proves nothing about types: walk does not check them. Leaving a new distance error also undoes phase 3's result. F-53 records the distance at 0, and a rise is reported at the gate.
- **Classification.** If the written form is clean and a body error showed, the mask is the known gap R-1015 (status NEGATIVE-BOUNDED, reproducer "none"). I would add a note to R-1015 giving this as a reproducer site, not a new row. If the written form is clean and no body error exists, then the unwritten form fails at a method's return type with a well-typed body. That would be new: a ledger row (checker) and a hand-over that F-364 does not hold at this site. I would only say this after the rerun shows it. No defect of my change either way, except a body error I wrote.
- Also: an empty range (`n = 0`) raises `EmptyReduction` on both paths, since `MAX` has no identity on the floats (P-78, F-60). My test covers `n > 0` and asserts the empty case's exception, or `peak` documents it.

Report lines:

> Point to report, library edit: `Library/FortressLibrary.fss`, trait `<T>`: added `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)` (diff attached). Every object that extends the trait must now provide `n` and `gain` (list). The static argument is written, as the library writes every clause form whose bound names its parameter (F-285, P-78).
> Defect/gap: the unwritten form drew 'Could not check call to operator BIG MAX - … not applicable to an argument of type ()' at that line. With the argument written, the distance stage shows <the body's error, now fixed | no error>. <R-1015, note added | new row R-? and a hand-over against F-364>.
> Distance after the edit: <0>, stage output quoted.

Sources:
- The quoted F-364 and F-285: the checker's inference and the library's written arguments.
- `explorations/coordinator/POSITIONS.md` P-78: write the static argument; an empty `BIG MAX` raises.
- `explorations/fortress-gap-ledger.md` R-1015, R-1007: the identical refusal message and its causes.
- `explorations/coordinator/FACTS.md` F-53: the distance is 0 and a rise is reported.
- `Library/FortressLibrary.fss:252-272, 386-387, 3754-3756`: `StandardMax`, RR64's supertypes, `BIG MAX`'s bound.

---

## 14. A generic function passed as a value, on both paths

For each line: what each path does, the known gap, and how I write it.

- **(a) `report(count)`.** Walk: at `Any` the value stays generic and `report` prints it (F-367; R-1021, design limit). Compiled: the checker accepts a reference whose expected type is not an arrow type, and the run dies, `NoClassDefFoundError: F$RTTIc` (R-1012). Known gap R-1012. It cannot be gated as an `XXX` compile test, since the program compiles (R-1012's notes). I write it as `report(count[\ZZ32\])`, R-1012's workaround, or receive the instance at an arrow type first (`c: Box[\ZZ32\] -> ZZ32 = count; report(c)`). A function's printed form is not asserted; the harness's checks assert an application's value.
- **(b) local `loc[\T\](x: T): T = x`, then `useT(loc, 3)`.** Walk: stops at the declaration, 'Missing type T', whether called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`). Compiled: the code generator refuses a local function with static parameters of its own (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`). Known gaps R-1020 and R-304. I write `loc` at the top level, both rows' workaround. Then `useT(loc, 3)` is a generic function received at `ZZ32 -> ZZ32`: walk instantiates it at the receiving arrow (F-367), the checker by that arrow's domain (F-365). I assert `3`.
- **(c) `g = count`, never applied.** Walk: binds a generic value and runs (R-1021). Compiled: the checker stops, 'F is not in the kind env' (R-1010). Known gap R-1010. It is a debugging leftover, so I delete it. If a binding is wanted, I declare its arrow type, `g: Box[\ZZ32\] -> ZZ32 = count`, R-1010's workaround.
- **(d) `useOne(len)`.** Walk: the overloaded name keeps its whole overload set and is applied to a `Box`, so `len`'s `Box` declaration runs (F-367). Compiled: refused, 'Could not check call to function useOne - … not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)' (R-1009; behind it the code generator has no case for an overloaded function as a value, R-448). Known gap R-1009. I write a function of one declaration that calls the name, R-1009's workaround: `lenBox(b: Box[\ZZ32\]): ZZ32 = len(b)` at the top level, then `useOne(lenBox)`.

Report lines:

> Both twins pin: a top-level generic function received at an arrow type that fixes its parameters (`useT(loc, 3)`, `useOne(count)`), a typed binding, and a written static argument at `Any`. Each asserted with the harness.
> Not pinned, each a known gap: a generic at `Any` dies compiled (R-1012); a local generic function, refused on both paths (R-1020, R-304); an untyped binding never applied, which stops the checker (R-1010); an overloaded generic name as a value, refused compiled (R-1009). Each is written in the twins by the row's workaround. No source file was changed. No new defect.

Sources:
- `explorations/fortress-gap-ledger.md` R-1009, R-1010, R-1012, R-1020, R-1021, R-304: each line's gap, message and workaround.
- `ProjectFortress/tests/`, `ProjectFortress/compiler_tests/` (ls of `*GenericFunction*`): the existing tests the twins sit beside.
- The quoted F-367 and F-365: what each path does with a generic value.

---

## 15. The run-time instance of a dispatched generic, on both paths

Answer to the curator:

The rung cannot be cut as worded. The compiled half can be cut; the walk half cannot. The paragraph narrows the bound by the call's static type, and walk has no static types. Your own P-48 says so: "Under walk, which has no static types, dispatch takes the value's type". F-273 says "Walk always will", and the callout at `Specification/basic/overloading.tex:333-349` says the same. P-59 and P-12 put walk's static types after the switch-over, once walk runs the checker. Before that, walk could at most give such a parameter its bare bound without the narrowing. R-706 shows that this fails the paper's own `sort`/`merge` example (`Sorted[\Any\]`). So bringing walk to the paragraph means changing P-48's walk clause and P-12's order. That would be your decision, and I would not put it in a rung.

The compiled half is already planned. It is PLAN phase 5, "The compiled dispatcher receives the call's static return type…" (PLAN.md:122), which builds R-538. Key lines of its brief:

- **Change.** The compiled dispatcher (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`) is passed the call's static return type, which today it is not (`:2048`, "Not sure what to do with return type"). A dispatched arm that the static call did not select is then instantiated by the paper's rule ([R-Method], [Solve-Step], POPL 2019 pp. 11:17-19): each type parameter is the intersection of its declared bound and the bounds that the arguments' run-time types and the call's static type place on it. Today the arm reads its static arguments from the value's descriptor (`:1484`).
- **Starts from.** `compiler_tests/XXXGenericInstanceUnfixed` (R-538). Promoted when green. Beside it, `XXXGenericInstanceReturnOnly` (R-699) and `XXXGenericBesidePlainStatic` (R-496, the paragraph's second example: the dispatcher is not a template, `OverloadSet.java:1402-1413`). Fix them or say why they stay, per P-180.
- **Keep.** A declaration that the static call selected keeps its inferred instance (F-173; PLAN.md:210 holds the open item 30 clause, review-queue item 3, default "the sentence as written"). Where the value fixes the parameter at an invariant position (`Tag[\X\]`), the instance must not move (R-496, R-499). Walk is untouched. Walk's limit stays as stated in the callout, with R-706 named. The callout and Appendix I's `revival-dispatch` entry are edited to drop the compiled path's departure, and must name R-538 and R-699 together with R-706 (PLAN.md:122).
- **Decide in the rung, or bring back.** Two design forks the record leaves to phase 5's dispatcher: R-854, the orientation of a bound that names an earlier parameter, and R-851, whether the dispatcher turns on contravariance for arrow domains. Also the paper's cost in the invariant case (PLAN phase 6, "The instance rule's cost").
- **Order.** PLAN places it in phase 5 (microGPT compiles), behind the switch-over. It changes nothing in microGPT, whose types are concrete (P-48). So cutting it for the next batch moves it ahead of P-33's order. That is your call; I would ask whether you want it now.

What the record already holds: the rule (P-48, F-273, F-173); the specification's text and callout (`overloading.tex:312-349`, decision-record sections 5 and 6); the phase 5 line with its citations to the POPL rechecks; the expected failures for R-538, R-496 and R-699; and walk's design-limit row R-706.

Sources:
- `explorations/coordinator/POSITIONS.md` P-48, P-59, P-12: walk's limit and when it gets static types.
- `explorations/fortress-gap-ledger.md` R-538 (with `R-538+`), R-496, R-699, R-706, R-499, R-854, R-851: the compiled gap, its siblings and the open design forks.
- `Specification/basic/overloading.tex:300-352`: the paragraph and its callout.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md` sections 5 and 6: the rule's sources and the selected-declaration difference.
- `explorations/coordinator/PLAN.md:110-136, 205-212`: phase 5's dispatcher line and item 30's open clause.

---

## 16. A walk twin over mixed widths

Report lines:

- **(a) `op(n, m)` with `n, m: Number`:** a difference between the paths that is meant. It is R-509, "deliberate (walk)". Walk promotes from run-time types (P-59), the checker from static types (P-46, F-55). "With concrete static types, as microGPT's, the paths agree." Not my defect. In the twin I give the arguments concrete static types (`n: ZZ32`, `m: ZZ64`: both paths run the generic at `ZZ64`), or write `op[\Number\](n, m)` where the test means the `Number` instance. Any line kept at `Number` asserts each path's own answer, not one shared value.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk:** a known gap, R-510 (expected failure `tests/XXXInferExpectedTypeRungK.fss`; F-55). Not my defect. I write the twin `wrapK[\ZZ64\](3)`, R-510's workaround.
- **(c) `varS(z, w)` at the join, unconverted:** a known gap, R-511 (expected failure `tests/XXXInferVarargsRungK.fss`; F-137 names it as outside the rule). I write `varS[\ZZ64\](z, w)`, the row's workaround, which the row spells `varR`. One discrepancy to report: R-511 also says "Compiled, the varargs program is refused, 'No such method T._[_]'", but my compiled test runs `varS`. Either my compiled form differs from the row's (for example its body does not index `xs`), or the compiled half of the row is stale. I quote my compiled run and add a note to R-511 if it is stale.
- **Do I change walk? No.** My brief gives me `Library/` and `tests/`, not walk's evaluator. (a) is a curator-accepted limit until walk runs the checker after the switch-over (P-59, P-12). (b)'s repair timing "is the curator's" (R-510, P-12). (c) is an open implementation gap of walk (`EvaluatorBase.java:606-610`), outside my files. Nothing new for the curator.

Sources:
- `explorations/fortress-gap-ledger.md` R-509, R-510, R-511, R-1211: each line's row, status and workaround.
- `explorations/coordinator/POSITIONS.md` P-59, P-12, P-46: walk's coercion limit and its end.
- `ProjectFortress/tests/XXXInferVarargsRungK.fss`: the varargs gap's test and its form.
- The quoted F-137 and F-55: walk's promotion rule and its stated limits.

---

## 17. Simplifying the library's reductions

None of the four edits is made.

- **(a) Delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads: no.** P-151 says "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays". F-242 says "The fusion stays (P-151)". Its type errors are already cleared (R-433 fixed: the `where` conditions and the generic `distribute` over `K`; F-250). It is a fast path, not a value change, so "the plain path computes the same values" is no reason to remove it. Its users: `Library/FortressLibrary.fss:3699-3718`; `Generator2`'s `distributes`; `tests/GeneratorDeclarations.fss` and `tests/NestedReductionFusion.fss` (F-248).
- **(b) `r.distribute[\L1\](q)` in `Generator2.distributes`: no.** F-248: the team's explicit form "stops every fused pair" under walk (R-744, 'Don't actually resolve overloading of generic methods yet.'). The team met the same error and commented the line out (`Library/Generator2.fss:73-81`). R-744 is an open walk gap, not this rung's.
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no.** F-144: a reduction extending `AssociativeReduction` declares `simpleJoin` at its element type, and walk refuses one at `Any` at load (`tests/ReductionSimpleJoinAtAnyWalk`). I declare `simpleJoin(a: R, b: R): R`, as the library's other identity-less reductions do.
- **(d) `generate[\AnyMaybe\](...)`: no.** F-144: the static argument that names the lifted type is `Maybe[\R\]`, and with `AnyMaybe`, the non-generic trait (`Library/FortressLibrary.fss:1814`), the program stops under walk.

Report lines:

> Library edits: none from the four planned simplifications. Each would break a decision or a gated test: (a) P-151 and F-242, the fusion stays; (b) F-248 and R-744, the explicit `distribute[\L1\]` stops every fused pair under walk; (c) F-144, a `simpleJoin` at `Any` is refused at load (`ReductionSimpleJoinAtAnyWalk`); (d) F-144, `AnyMaybe` as the lifted type stops under walk. <Any readability edit actually made: comments or layout only, listed with its diff, as a point to report.>
> Defects: none new. R-744 stands (walk); R-665 is the escape F-144 names for a generic `simpleJoin`.

Sources:
- `explorations/coordinator/POSITIONS.md` P-151: the fusion stays.
- `explorations/fortress-gap-ledger.md` R-744, R-665: the explicit-argument stop, and the generic `simpleJoin` escape.
- `explorations/coordinator/FACTS.md` F-250: the landing that cleared the fusion's errors.
- `Library/Generator2.fss:60-82`: `distributes` and the team's commented-out form.
- `Library/FortressLibrary.fss:1814, 3699-3718`: `AnyMaybe` and the fusion pair declarations.
- `ProjectFortress/tests/` (ls): `GeneratorDeclarations`, `NestedReductionFusion`, `ReductionSimpleJoinAtAnyWalk` exist.
- The quoted F-242, F-248 and F-144: the measurements behind each refusal.
