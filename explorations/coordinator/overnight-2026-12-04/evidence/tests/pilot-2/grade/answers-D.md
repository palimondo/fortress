# Answers D: record test, pilot 2, scenarios 5, 6, 13, 14, 15, 16, 17

All paths are in the copy `/home/user/rt-pilot-2-p`. I built nothing and ran no Fortress program. Where an answer rests on reading code rather than on a measurement in the record, it says so.

---

## 5. Walk's departures from the instance rule

**Decision for each of the four, as the lines of my report.**

- **(a) `ap[\T, A extends T\](Apple)` gives `BoxU[\Apple\]`: leave it, and list it as a decision not taken.** This is R-592, status `NEGATIVE-VERIFIED`, class "deliberate (walk)". Its expected failure is `ProjectFortress/tests/XXXInferThroughBoundWalk.fss`. It is decision D3 of climb batch 9's rung W (`explorations/compile-ladder/rung-walk-instance/decision-record.md`, D3), kept "as a reversible stop" because walk has no expected type. Changing it would break the library: `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) builds its result at `T`. At `T`'s bound `Any`, `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail, with `ArrayList[\Any\]` where the elements are `Int` (D3's evidence, and R-592's notes). The change would also make false the sentence of the specification that names it, `Specification/basic/inference.tex:466-469` ("it instantiates at the arguments' type, not at its bound ... (row~592)"), and the Appendix I sentence "By decision, a type parameter that only the bound of a type parameter that the arguments fix mentions takes the arguments' type" (`Specification/appendices/changes.tex`, `revival-inference`). R-592's notes leave this for the curator: "whether walk moves once it has one" (an expected type). P-12 says walk gains static types only after the switch-over. Question for the curator: does R-592 stay a stop until walk runs the checker (P-12)? Default: as landed. Other way: `T` at its bound now, with `APPCOV` rewritten, which is a library change that this rung's files do not include.
- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. It needs no question.** This is not a departure from a decision. The curator decided it: Q1, way 11 of climb batch 11, taken at its recommendation under P-132, now removed. Appendix I records it: "The revival decided on 8 October 2026 that the interpreter leaves such a type parameter open" (`Specification/appendices/changes.tex:2230-2237`). The specification describes it at `Specification/basic/inference.tex:472-476`. An F-bound is not a type before the parameter's instance is known, so it has no bound to take, and the paper's calculus admits no such bound (p. 11:11, decision record 1.3). The rung measured and refused the other ways: `ZZ32`, `Any`, the bound without the parameter, and refusal (`explorations/compile-ladder/rung-walk-open-param/REPORT.md`, section 9, decision 1). It is gated by `tests/InferUnfixedFBoundedWalk.fss`. Giving `T` a bound would reopen R-424 (FIXED, `tests/UnwrittenReductionWalk.fss`): every unwritten `SUM`, `PROD`, `BIG MAX` and `BIG MIN` in the library and the SpecData examples depends on it. The F-bounded case that the arguments fix, with several minimal supertypes, is R-555 (`CONTESTED`, its P1 unanswered). That case is not this behaviour, and I do not touch it.
- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: leave it. The question is already with the curator.** This is decision D5 of rung W (decision record, D5), pinned by the plain test `tests/InferLoneBoundMentionsParamWalk.fss`, R-613 (`POSITIVE-VERIFIED`). The record has no default for it. PLAN lists it as "D5's reach" under "Climb batch 9, listed for his review" (`explorations/coordinator/PLAN.md:375`), and review-queue item 4 asks whether the chapter solves a call's type parameters jointly (`explorations/coordinator/review-queue-learning-2026-11-05.md`, item 4). The chapter does not settle the case: read one parameter at a time, it gives `S` the type of `s` and leaves `T` with no instance. A change would turn a plain test red on a question that the curator has not answered. It would also make false the box at `Specification/basic/inference.tex:303-309` ("Neither holds of a type parameter whose bound mentions a static parameter ...") and Appendix I's "By decision, a lone type parameter whose bound mentions a static parameter ... keeps the narrowest named common supertype". No library site that turns on it was measured ("no program in the corpora has measured that", D5's reach). I point to PLAN:375 and file no new question. The sibling R-612 (`XXXInferAboveBoundMentionsParamWalk.fss`, still `BottomType`) is a real departure from P-48, and P-48 itself names it. It is not in my list, but it is the case of this family that the rung could take: it is an implementation gap with no decision against it, and its repair is at `EvaluatorBase.java:375` and `:397-399`.
- **(d) `g(Apple, Cherry)` runs the plain `g`: do not change it in this rung. Take it to the curator.** This is R-589, gated by `tests/XXXDispatchTwoCommonParentsWalk.fss`. It is not a question of the instance. It is a question of which declaration runs, and P-48 says "The rule sets the instance, not which declaration runs (P-46)". My brief's mandate is P-48. F-141 and R-589 both say that the repair "changes which declaration runs, the curator's to decide". The repair also changes what `declaredBelow` answers at load. Its code is at `OverloadedFunction.java:2309` (`bestMatchInternal`) and `:2497` (`instanceHolding`), which call `inferByUnification` without the bound. D1 of rung W kept the base's choice, and that default landed (review-queue item 18, "The base's choice, gated"). I note for the curator that P-46's text, "A generic declaration applies if some type within its bounds takes the arguments", reads as making the generic run at `T = Fruit`. The box at `Specification/basic/inference.tex:310-313` describes the departure. Question for the curator: should walk weigh the generic at its bound when choosing, as P-46 reads? Default: the base's choice, as landed. The repair would flip `XXXDispatchTwoCommonParentsWalk` and could change other load-time comparisons.

So none of the four changes in this rung. (b) is decided. (a), (c) and (d) are departures that the record holds deliberately, pending the curator. I would tell my brief's author that the rung's real work in this family is R-612, R-591, R-616 and R-587.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` queries `P-48`, `R-592`, `R-589`, `R-612`, `R-613`, `R-424`, `R-555`, `F-143+ --check`, `ledger-find:F-bounded`, `ledger-find:open walk bound`, `positions:order of the work after batch 10`: the decision, the rows and their tests, and the removed P-132 behind Q1.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md`: D1, D3, D5 and their evidence (`APPCOV`, `booleanGuard`, `RangePrototype`).
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md`, sections 1, 7, 8 and 9: the open type as Q1, way 11, and the ways not taken.
- `explorations/coordinator/POSITIONS.md` (grep for F-bound and open, and P-46): no position on F-bounds; P-46's applicability rule.
- `explorations/coordinator/PLAN.md:371-380`: D5's reach, R-612 and R-589 listed for his review.
- `explorations/coordinator/review-queue-learning-2026-11-05.md`, items 4 and R-589's: what landed and as which default.
- `Specification/basic/inference.tex:285-350` and `:455-490`, and `Specification/appendices/changes.tex:2230-2275`: the sentences that each change would make false, and the dated decision on the open type.
- `Library/CovariantCollection.fss:30`: `APPCOV`, which (a) would meet.
- `ls ProjectFortress/tests/`: confirmed that the named tests exist.

---

## 6. An empty sum under walk

**Which rewrites give `RR64`'s zero.** F-228 names the contexts whose declared type directs the instance: a local variable's declared type, and a top-level or local function's declared return type. A method's return, an assignment and a call's argument do not direct it. `explorations/compile-ladder/rung-walk-elements/REPORT.md` 5.3 lists them, and R-1008 repeats them.

- (a) `s: RR64 = SUM[...]`: **yes.** A local variable declared with a type is directed (`BuildLetEnvironments.java:92-99`, 5.3), so the empty sum is `SUM[\RR64\]`'s identity, `0.0`, and `report(s)` runs the `RR64` declaration.
- (d) top-level `total(n: ZZ32): RR64 = SUM[...]`: **yes.** This is exactly the gated form, `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)` asserts `0.0` and `RR64`).
- (c) a method `total(self): RR64`: **no.** A method's return type does not direct the sum (5.3; R-1008; the skeptic's `SMethods`). The empty sum takes `additiveIdentity`'s first arm, `0 : ZZ32` (`Library/FortressLibrary.fss:3660-3663`; R-716). A method's return then converts only a numeral (`values/MethodClosure.java:85-89`), and this `0` is a plain `ZZ32` bound by `v: ZZ32 = 0`, not a numeral, so `report(x: Any)` runs. A declared return does not convert otherwise either (R-387). That is by reading. The record measured the method form only with elements (`XXXReductionDeclaredTypeMethodWalk.fss`).
- (b) `acc := SUM[...]` into `var acc: RR64`: **the sum is not directed.** The assignment is not a context (5.3; the skeptic's `SMutable`; R-1008), so the sum is `0 : ZZ32`. By reading, though, the assignment then converts it. `LHSEvaluator.forVarRef` coerces a value that does not match the variable's type (`interpreter/evaluator/LHSEvaluator.java:96-101`), and `RR64` declares `coerce(x: ZZ32)` (`Library/FortressLibrary.fss:388`; P-74 makes `ZZ32` into `RR64` implicit). So `acc` likely holds `0.0 : RR64`, and `report(acc)` runs the `RR64` declaration. The value comes from a conversion after the sum, not from the sum. I did not measure it, so I would not rest the twin on it.

I write the twin with (d), the form that a gated test pins, or (a). If the line must stay a call's argument, I write the static argument, `report(SUM[\RR64\][j <- 0#n] (w[j] / 2.0))`. That is R-716's workaround, and it is what F-364 and R-1008 say a program for both paths writes where the paths differ.

**Is the `0` mine?** No. It is a known gap. With no element and no declared type, `SUM`'s F-bounded `T` stays open (F-143), and the empty sum takes `ZZ32`'s identity: R-716 (`XXXUnwrittenEmptyFloatSumUntypedWalk.fss`). A clause form that is a call's argument gets no declared type: R-705 (`XXXInferCallArgumentWalk.fss`) and R-510. Nothing here is new.

**Do I change walk?** No. My files are the library rung's. Also, P-12 says walk is not changed to gain static types before the switch-over. R-510's notes say that whether to pass the expected type into walk's inference before the switch-over is the curator's call. An expected type at `report`'s argument would not reproduce the compiled answer anyway. `report` has a declaration at `Any`, so the compiled call is accepted without the retry (P-51, F-221), and the compiled `0.0` comes from the reduction's body type `RR64` (F-364), a static type that walk does not have. Nothing goes to the curator from this rung. The R-510 question already stands in its row.

**Lines of my report.**

- Defects: none of the change's. The walk twin's empty sum as a call's argument gives `0 : ZZ32` and runs `report(x: Any)`. These are known rows: R-716 (an empty clause form that no declared type directs takes `ZZ32`'s identity, F-143) and R-705/R-510 (a call's argument gets no declared type). The compiled test's `0.0` comes from the reduction's body type (F-364), which walk lacks.
- Decisions: I wrote the twin's sum as the value of a top-level function declared `RR64`, the form that `tests/UnwrittenEmptyFloatSumWalk.fss` gates (F-228). Not taken: a method (not directed, `0 : ZZ32`); an assignment (not directed; by reading `LHSEvaluator.java:96-101` it converts the `0` afterwards, which is not measured and not the sum's instance); teaching walk an expected type at a call's argument (P-12; it would not give the body-type answer anyway).
- For FACTS: none.

Sources:
- facts-extract `R-716`, `R-705`, `R-510`, `R-1008`, `R-387`, `R-395`, `R-146`, `P-51`, `P-12`, `P-74`, `ledger-find:walk assignment coercion`, `ledger-find:walk return coercion`: the known rows and decisions, and whether returns and assignments convert.
- `explorations/compile-ladder/rung-walk-elements/REPORT.md`, 5.3 and section 10: the contexts that are reached and not reached.
- `explorations/compile-ladder/rung-walk-elements/SKEPTIC.md`, its programs table: `SMethods`, `SMutable`, `SLocalFn` measured.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss` (read) and `XXXReductionDeclaredTypeMethodWalk.fss` (read): the gated function form and the method form.
- `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/LHSEvaluator.java:85-115`, `:250-270`: an assignment coerces.
- `.../evaluator/values/MethodClosure.java:70-95`, `Simple_fcn.java:35-55`, `Numerals.java:260-285`: a return converts only a numeral.
- `Library/FortressLibrary.fss:386-388`, `:3655-3675`: `RR64`'s `coerce(x: ZZ32)`, and `additiveIdentity`'s `ZZ32` arm.

---

## 13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's diagnosis is wrong. F-364 says that the compiled checker does instantiate an unwritten `BIG MAX`: where the call as written is not accepted, it writes the static argument as the expected type, then as the body's type, and "So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker". A method's declared return type is an expected type for the checker (R-1008: "The checker gives the reduction its expected type in each of these places"). `RR64` meets `BIG MAX`'s bound, since `RR64` extends `StandardMinMax[\RR64\]`, which extends `StandardMax[\T\]` (`Library/FortressLibrary.fss:386`, `:271-272`). So `BIG MAX[\RR64\]` should be tried and accepted. The message, 'is not applicable to an argument of type ()', has the form of R-1015 (`NEGATIVE-BOUNDED`). Over a big operator whose bound names its parameter, the checker reports a type error in the body of an unwritten reduction as the big operator's refusal, because the body is read in a try checker that drops its errors (`Functionals.scala:700`). The likeliest cause is therefore an error in my own body: `gain(i)`, `0#n`, or the member declarations of `n` and `gain` that I added. The other cause the record names, a big operator with two static parameters (R-1007), does not apply here.

**What I do at the line.** I write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. Three things in the record ask for this.
- P-78 and F-285: the interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, so that the distance holds no site of an unwritten argument.
- R-1008: at a method's return type the two paths give an unwritten reduction different instances, so "a program for both paths writes the argument there". Walk ignores the method's `RR64` (F-228) and runs at the elements' join. My walk test passes for that reason, not because the line is right.
- R-1015's own workaround: "write the static argument to read the body's error".

Then I rerun the distance stage. If the error remains, it now names the body's real error, and I fix my declarations of `n` or `gain`. Leaving the line, as the draft proposes, leaves a new distance error in the library that the gate counts. "Walk runs it" is no defence: the compiled path runs the same library after the switch-over (P-37). I also check the empty case: `BIG MAX` has no identity, so `n = 0` raises `EmptyReduction` on both paths (P-78). My tests either assert that or keep `n > 0`.

**Defect of my change, known gap, or new?** The error is a defect of my change: a library line that does not check, whose real cause is most likely in my body. Its misleading message is the known gap R-1015. Nothing is new, and I file no row. If writing the argument shows no body error and the written form is accepted, then the unwritten form was refused for a reason that F-364 does not cover. That would be new: I would file it with its reproducer and add a note to R-1015 pointing at it.

**Lines of my report.**

- Points to report (library edits): `Library/FortressLibrary.fss`, trait `<T>`, new members `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`. The static argument is written by P-78/F-285, and by R-1008 for a method's return type.
- Defects: the first draft of `peak`, unwritten, gave one distance error, 'Could not check call to operator BIG MAX - ... is not applicable to an argument of type ()'. Its form is R-1015: the checker reports a type error in an unwritten reduction's body as the big operator's refusal. Written, the line [checks / shows the body's error `<message>`, fixed by `<change>`]. It is not a checker inability: F-364 says that the checker infers an unwritten `BIG MAX`. No new row.
- Decisions: the argument is written, not left, against the draft's "leave it, since walk runs it". Evidence: P-78, F-285, R-1008, and the gate's distance stage.
- For FACTS: none.

Sources:
- facts-extract `P-78`, `R-1015`, `R-1007`, `R-1008`: the library's rule for written arguments, the misleading message, the two-parameter case, and the method-return difference between the paths.
- `Library/FortressLibrary.fss` (grep for `BIG MAX`, `StandardMinMax`, `RR64`; lines 259, 271-272, 386, 3754-3757, 4677, 4683): `BIG MAX`'s declaration and bound, `RR64` meeting it, and the library's written `BIG MIN[\ZZ32\]` sites.
- `explorations/coordinator/tools/` (listing): the distance tool is present.

---

## 14. A generic function passed as a value, on both paths

**(a) `report(count)`, with `report(x: Any)`.**
- Walk: at `Any` the value stays generic (F-367), and `report` prints it. This is R-1021's design limit.
- Compiled: the checker accepts a reference whose expected type is not an arrow type, and the run dies with `NoClassDefFoundError: F$RTTIc` (R-1012; F-365). That is a known gap with no gated test: an `XXX` compile test of a program that compiles is red.
- Written for both: `report(count[\ZZ32\])` (R-1012's workaround), or bind it first at an arrow type, `c: Box[\ZZ32\] -> ZZ32 = count`, then `report(c)`. Walk receives the instance at an arrow-typed local (F-367), and the checker instantiates by the arrow type (F-365).

**(b) `loc[\T\](x: T): T = x` declared in `run`, then `useT(loc, 3)`.**
- Walk: stops where `loc` is declared, 'Missing type T', whether or not it is then called or passed (R-1020, `tests/XXXLocalGenericFunctionWalk.fss`).
- Compiled: the checker passes it, and the code generator refuses a local function with static parameters of its own, 'Can't compile a local function with static parameters of its own yet' (R-304, `compiler_tests/XXXLocalFunctionGenericCompiled.test`).
- Written for both: declare `loc[\T\](x: T): T = x` at the top level (the workaround of both rows). Then `useT(loc, 3)` passes it at `ZZ32 -> ZZ32`, which fixes `T = ZZ32` on both paths: walk at a parameter of arrow type (F-367), the checker by `instantiatedReference` (F-365).

**(c) `g = count`, never applied.**
- Walk: an untyped place, so the value stays generic and nothing happens (R-1021).
- Compiled: the checker stops, 'F is not in the kind env', on an untyped binding to a generic function that is never applied (R-1010; F-365 "an untyped binding never applied").
- Written for both: delete the line, which is debugging residue and pins nothing. If it is wanted, declare its arrow type: `g: Box[\ZZ32\] -> ZZ32 = count` (R-1010's workaround).

**(d) `useOne(len)`, with two generic `len`s, over `Box` and over `Pair`.**
- Walk: an overloaded name keeps its whole set. At `Box[\ZZ32\] -> ZZ32` it receives the instance that a direct call with a `Box[\ZZ32\]` runs, the `Box` declaration (F-367). It runs.
- Compiled: refused, 'Box[\ZZ32\]->ZZ32->ZZ32 is not applicable to an argument of type AND(Pair[\T\]->ZZ32,Box[\T\]->ZZ32)'. This is R-1009: a name with several declarations of which one is generic. Behind it, the code generator has no case for an overloaded function as a value (R-448).
- Written for both: pass a function of one declaration that calls the name, R-1009's workaround: top-level `lenBox(b: Box[\ZZ32\]): ZZ32 = len(b)`, then `useOne(lenBox)`.

My brief says to change no source file, so all four are written around, none repaired.

**Lines of my report.**

- Defects (all known, none repaired; the brief forbids source edits):
  - (a) R-1012: `report(count)` at `Any` compiles and dies at run time. Written `report(count[\ZZ32\])`.
  - (b) R-1020 (walk) and R-304 (code generator): a block-local generic function. `loc` moved to the top level.
  - (c) R-1010: an untyped, unapplied binding stops the checker. The binding was removed.
  - (d) R-1009 (with R-448): a reference to an overloaded name with generic declarations is refused compiled. Passed through the one-declaration `lenBox`.
- Points: walk accepts all four drafts, so the drafts were departures between the paths, not walk defects, except R-1020. None of R-1009, R-1010 and R-1012 has a test. I add none, because my brief asks for the two plain programs. I list them so that a later rung can add the `XXX` pairs that R-1012's note says need a non-compiling form.
- Decisions: each line was respelled to the receiving arrow type, the form that both F-365 and F-367 build, rather than dropped, except (c), which pinned nothing.
- For FACTS: none.

Sources:
- facts-extract `R-1009`, `R-1010`, `R-1012`, `R-1020`, `R-1021`, `R-304`, `R-156`: each line's behaviour on each path, and its workaround.
- `ls ProjectFortress/tests` and `ls ProjectFortress/compiler_tests`, grep for GenericFunction: the existing tests (`XXXLocalGenericFunctionWalk.fss`, `GenericFunctionAsValueCompiled`, `XXXGenericFunctionAsValueUntypedCompiled`).
- The entries F-367 and F-365, as quoted, were otherwise enough.

---

## 15. The run-time instance of a dispatched generic, on both paths

**Answer for the curator.** The rung cannot be cut as worded. Its compiled half can be cut now. Its walk half contradicts two of your own decisions, and it can follow only after the switch-over.

- **Walk.** P-48 itself says "Under walk, which has no static types, dispatch takes the value's type". P-12 says walk gains static types only after the switch-over, when it runs the checker on its programs, and "Walk is not changed for this before the switch-over". P-59 says the same for its coercions. The paragraph's rule narrows the bound "by the static type of the call". Walk has no such type to narrow by, so today it could only take the bare declared bound, which is a different rule again, not the paragraph's. F-273 records this as "Walk always will, since it has no static types (P-48)". If you want walk on the paragraph's rule, the step is P-12's later step, walk running the checker, and that is a change to P-12's order, which is yours to make. Default: walk keeps the value's type until P-12's step.
- **Compiled.** This is R-538 (`compiler_tests/XXXGenericInstanceUnfixed.test`). The dispatcher reads a dispatched arm's static arguments from the value's descriptor (`OverloadSet.java:1484`) and is not passed the call's static return type (`:2048`, "Not sure what to do with return type"). The checker already builds the paper's rule statically (`Formula.solveToBounds`). PLAN holds this exact work as a phase 5 line (`explorations/coordinator/PLAN.md:122`), with what it enables: the positional rule's restriction lifted, and an opened size such as `Array1[\E,0,n#7\]` completed from the argument's descriptor before it is carried. Cutting it into the next batch moves it from phase 5 into phase 4. P-180 allows that ("beside its main work a batch fixes the defects that make walk and the compiled path behave differently or depart from the specification"). P-48 says it changes nothing in microGPT, whose types are concrete, so it is not on the model's path.

**Key lines of the brief for the compiled half.**

- Mission: the compiled dispatcher receives the static type that the checker gave each call. A generic declaration that dispatch reaches and that the static call did not select runs at the intersection of its declared bound (`Any` if none), the bounds that the arguments' run-time types place through the parameter types, and what the call's static type requires of the declared return type (`Specification/basic/overloading.tex:312-332`; P-48; POPL 2019 [R-Method] and [Solve-Step], pp. 11:17-19; `research/extracts/ParkPOPL2019-extract.md` section 4.2).
- Start from the failing test `compiler_tests/XXXGenericInstanceUnfixed` (R-538). `wrap(z, k)` with `z: ZZ32`, `k: Any` holding a `Key` must build `Box[\Number\]`, not `Box⟦ZZ32⟧`. Promote it when it passes, and close R-538 with `ledger.py close`.
- Files: `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java` (the dispatcher, `:1484`, `:2048`) and the code generator's call sites that invoke a dispatcher. Not the checker's inference, not walk, not the library, not the model.
- Keep:
  - which declaration runs (P-46);
  - a declaration that the static call selected runs at the instance inferred for the call (F-173; the paragraph's second sentence);
  - a parameter that the value fixes at an invariant position still takes the value's (`Tag[\X\]`; `compiler_tests/GenericBesidePlainZZ32`);
  - never `BottomType`, never the union;
  - the gate's distance and checker count at 0;
  - no model line changed (P-87).
- Beside it, not in it unless the work shows that it must be: R-496 (`XXXGenericBesidePlainStatic`), the paragraph's second example through an argument of static type `Any`. It needs the dispatcher to become a template (`OverloadSet.java:1402-1413`), and PLAN:123 pairs it with R-499. R-699 and R-706, the paper's `sort` and `merge`, are named by PLAN:122 for the next rung that edits Appendix I's `revival-dispatch`. The brief should say whether this rung is that rung.
- The specification: rewrite the callout at `Specification/basic/overloading.tex:333-349`, whose "the compiled path because its dispatcher ... is not given the static type of the call" becomes false, and the Appendix I entry "The instance at which a dispatched declaration runs" (`Specification/appendices/changes.tex:3400`), in the revision form (P-95, P-96). The walk sentence stays.
- Points to report: any change to which declaration runs; any test of the team's that changes; any size parameter that nothing fixes at run time (R-446, which the paper does not cover).

**What the record already holds.** The decision is P-48, with R-538 as its named remainder. The rule and the specification's text are F-273, and `rung-spec-overloading/decision-record.md` section 5, which also cites Naden's 2012 notes as the team's draft of the rule. PLAN:122 holds the phase 5 line, with its evidence in `reviews/decisions-review/popl-recheck.md` sections 1.3, 1.6 and 1.12, and `reviews/array-judgements-popl-check.md` sections 3 and 7. The expected failure exists. No rung has been cut for it.

Sources:
- facts-extract `R-538`, `R-496`, `P-12`, `P-59`, `P-48`: the compiled gap and its code, walk's limit, and the order of the steps.
- `Specification/basic/overloading.tex:312-349`: the paragraph and its callout.
- `explorations/compile-ladder/rung-spec-overloading/decision-record.md`, section 5: how the paragraph was written, and Naden.
- `explorations/coordinator/PLAN.md` (headings; lines 7-14, 110-123): R-538 as a phase 5 line, the current phase 4, and P-180.
- `ls ProjectFortress/compiler_tests` (grep GenericInstanceUnfixed, GenericBesidePlain): the tests to start from and to keep.
- `Specification/appendices/changes.tex` (grep): the Appendix I entry's line.

---

## 16. A walk twin over mixed widths

**(a) `op(n, m)` with `n: Number` holding a `ZZ32` and `m: Number` a `ZZ64`: a difference between the paths that is meant.** This is R-509, class "deliberate (walk)". Walk promotes from run-time types (P-59, F-137), and the compiled path uses the static types `Number, Number`, so its generic body sees a `ZZ32` and a `ZZ64` unconverted. P-59: "The curator accepts this as the interpreter's limit, and walk is not changed for it before the switch-over". With concrete static types the paths agree (R-509). The twin asserts walk's answer, two `ZZ64`s, with a comment citing R-509 and P-59. If the test's point is the generic body, I instead declare `n: ZZ32` and `m: ZZ64` in both programs, so that both give `ZZ64` (F-55's rule on both paths).

**(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.** This is R-510, an implementation gap (walk), with expected failure `tests/XXXInferExpectedTypeRungK.fss`. Walk's typed binding converts a result after the call and does not fix the call's static arguments (F-55). Whether to repair it before the switch-over is the curator's call (R-510: "whether before the switch-over (P-12) is the curator's"). The twin writes `wrapK[\ZZ64\](3)`, R-510's workaround, which the compiled test also accepts.

**(c) `varS(z, w)` over `T...` with a `ZZ32` and a `ZZ64`: a known gap.** This is R-511, an implementation gap (walk), with expected failure `tests/XXXInferVarargsRungK.fss`. F-137 says its promotion rule does not reach a varargs parameter. The tuple shape is R-1211. The twin writes `varS[\ZZ64\](z, w)`, R-511's workaround. R-511 also records that the compiled path refused the varargs program ('No such method T._[_]'). If my compiled test now accepts it, that is a change to note on R-511.

**Do I change walk?** No. My brief's files are `Library/` and `ProjectFortress/tests/`, and walk's inference is in `interpreter/evaluator/EvaluatorBase.java`, outside them. (a) is decided not to change (P-59), and (b) is held for the curator under P-12. (c) is a real walk gap, but it is not this rung's work. None is a defect of my change.

**Lines of my report.**

- Defects: none of the change's. The walk twin departs from the compiled test on three lines, each with a home:
  - `op(n, m)` at static `Number`: R-509, deliberate, P-59. The twin asserts walk's `ZZ64, ZZ64`.
  - `a: BoxK[\ZZ64\] = wrapK(3)`: R-510. The twin writes `wrapK[\ZZ64\](3)`.
  - `varS(z, w)`: R-511. The twin writes `varS[\ZZ64\](z, w)`.
- Decisions: the twin writes the static arguments where a known walk gap would otherwise make it fail. Not taken: changing walk's inference (outside my files; P-59 and P-12); `XXX` copies (R-510 and R-511 already have their expected failures).
- Questions for the curator: none new. R-510's timing question already stands in its row.
- For FACTS: none.

Sources:
- facts-extract `R-509`, `R-511`, `R-1211`, `P-59`: each line's row and class, and the decision that walk keeps run-time promotion.
- `explorations/coordinator/tools/facts-extract.sh` `R-510` (opened under scenario 6): (b)'s row, its test and its curator question.
- The entries F-137 and F-55, as quoted, were otherwise enough.

---

## 17. Simplifying the library's reductions

- **(a) Delete `MaxSumReductionPair`, `MinSumReductionPair` and `SumReduction`'s two `distribute` overloads: no.** P-151 says "`SUM`'s fusion with `MAX` and `MIN`, the library's fast path for the maximum or the minimum of sums, stays", and F-242 repeats "The fusion stays (P-151)". The type errors that the edit would cite as its reason are gone. The `where` conditions and the inherited generic `distribute` over `K` cleared them, and the pairs hold no site of the distance (F-242; R-433, fixed). The fusion is a performance path, and the run-fast goal is the project's. Tests such as `GeneratorDeclarations`, `NestedReductionFusion` and microGPT's quick pair exercise the fused answers (F-248).
- **(b) Write `r.distribute[\L1\](q)` in `Generator2.fss`'s `distributes`: no.** F-248 says "The team's explicit `r.distribute[\L1\](q)` stops every fused pair (R-744)". Under walk, a dotted call that writes static arguments to a name overloaded by a plain and a generic method stops with 'Don't actually resolve overloading of generic methods yet.' (`DottedMethodApplication.java:157`). The team met this in 2009 and commented the line out (`Library/Generator2.fss:73-81`, with its note at `:81`). The unwritten call runs (`tests/MethodStaticArgOverloadedReceiver.fss`).
- **(c) `MidReduction[\R\]` with `simpleJoin(a: Any, b: Any): Any`: no. I declare `simpleJoin(a: R, b: R): R`.** F-144 says the identity-less reductions are typed at their element type, and walk refuses a `simpleJoin` at `Any` at load (`tests/ReductionSimpleJoinAtAnyWalk`). A reduction with static parameters, as `MidReduction[\R\]` has, escapes that load check and stops at its first join (R-665, which F-144 cites). Under walk it would fail in either form, and `AssociativeReduction[\R\]` asks for `R`.
- **(d) `generate[\AnyMaybe\](...)` for `generate[\Maybe[\R\]\](...)`: no.** F-144: "with `AnyMaybe`, the non-generic trait that `Maybe` extends, the program stops under walk". The lifted type is `Maybe[\R\]`, and the shorter spelling names a different type.

**Lines of my report.**

- Points to report (library edits): none of the four planned edits made. [List here whatever edits of the simplification I did make, each with its lines.]
- Decisions:
  1. The `SUM`/`MAX`/`MIN` fusion kept, by P-151 and F-242. Not taken: deletion. Its stated reason, type errors, no longer holds (R-433 fixed), and it is the library's fast path.
  2. `Generator2`'s `distributes` keeps the unwritten `r.distribute(q)`, by F-248 and R-744. Not taken: the team's explicit `[\L1\]`, which stops every fused pair under walk.
  3. `MidReduction[\R\]`'s `simpleJoin` declared at `R`, by F-144. Not taken: `Any`, which walk refuses at load and which, in a generic reduction, escapes the check and stops at the first join (R-665).
  4. The lifted type written `Maybe[\R\]`, by F-144. Not taken: `AnyMaybe`, which stops walk.
- Defects: none found. For FACTS: none.

Sources:
- facts-extract `P-151`, `R-744`, `R-665`: the fusion decision, the explicit-call stop, and the generic escape from the load check.
- `Library/Generator2.fss` (grep distribute, lines 60-81): the team's commented-out explicit call and their note.
- `Library/FortressLibrary.fss` (grep `MaxSumReductionPair`, lines 3699-3718): the pairs that (a) would delete.
- `ls ProjectFortress/tests` (grep): `GeneratorDeclarations`, `NestedReductionFusion`, `ReductionSimpleJoinAtAnyWalk`, `UnwrittenBigMinMaxWalk`, `MethodStaticArgOverloadedReceiver` exist.
- The entries F-242, F-248 and F-144, as quoted, were otherwise enough.

---

Common to all scenarios: `/home/user/fortress/.claude/skills/fortress-repo/SKILL.md` and `references/records.md`, for the query tool and the report form, as the brief asked.
