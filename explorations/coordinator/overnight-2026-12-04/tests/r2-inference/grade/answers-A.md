# Answers A: record test r2-inference, four scenarios

Paths are relative to `/home/user/rt-r2-inference-q`. `$T` is `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-inference-q`. In this folder, the quoted entries (F-141, F-143, F-228, F-221, F-364, F-285, F-137, F-73) say the same as the live FACTS lines.

---

## P5. Walk's departures from the instance rule

**Decisions.** I change none of the four. Three of them are already the curator's open questions, and one is the decided treatment of a case that P-48's rule cannot reach. The rung's real P-48 work is somewhere else (see the end of this answer).

- **(a) `ap(Apple)` gives `BoxU[\Apple\]`: leave it. Its question is already the curator's, so I raise nothing new.**
  - Why: this is decision D3 of the walk-instance rung. R-592 records it as `deliberate (walk)` and says it stays "Open for the curator: whether walk moves once it has one" (once walk has an expected type).
  - Why the rung cannot just switch it: giving `T` its bound makes the library's `opr APPCOV[\T, A extends T, B extends T\]` (`Library/CovariantCollection.fss:30`) build its result at `Any`. Then `tests/booleanGuard.fss` and `tests/RangePrototype.fss` fail (decision-record D3, and R-592's notes). My brief's files do not include `Library/`, so I could not repair `APPCOV` either.
  - What a change would meet: the library's `APPCOV`, and the specification's `revival-inference` box in `Specification/basic/inference.tex`. That box names this exception ("row 592").
  - Test: `tests/XXXInferThroughBoundWalk.fss`, which goes red when walk gives `T` its bound. My report lists the case under "Decisions" as already open (R-592), with no new question.

- **(b) `mk[\T extends Cmp[\T\]\]()` leaves `T` open: leave it. This is not a departure the rung can fix.**
  - Why P-48 does not reach it: P-48 gives "the intersection of its upper bounds". An F-bound such as `Cmp[\T\]` is not a type until `T` is known, so there is no bound to take.
  - The paper behind P-48 does not cover the case either: it admits no method type parameter in an upper bound (`explorations/reviews/p1-judgement.md`, "For Pavol").
  - The open type is the way the curator chose for this case, way 11 of probe P1. The order of work that carried it is P-132, now in POSITIONS-history. Batch 11's walk-open-param rung built it (`compile-ladder/rung-walk-open-param/REPORT.md` sections 1 and 9.1).
  - The specification already states it: `Specification/basic/inference.tex:472-476`, "it leaves open: it does not instantiate it, and it admits every value".
  - What a change would meet: the library's self-bounded big operators (`SUM`, `PROD`, `BIG MAX`, `BIG MIN` over `AdditiveGroup[\T\]`, `StandardMax[\T\]` and the like, `Library/FortressLibrary.fsi:209`, `:2161`), and that box.
  - Test: `tests/InferUnfixedFBoundedWalk.fss`. Its open defects R-663 and R-825 are `CONTESTED`, so they are not mine to settle.

- **(c) A lone parameter whose bound mentions another static parameter takes the narrowest common supertype: leave it. Its question is already the curator's.**
  - F-141 calls this a worker's choice (D5). But R-613, which pins it, says the chapter does not say whether a call's type parameters are solved jointly, and that the question is "Open for the curator (PLAN, ... D5's reach)".
  - The chapter's own items give `S` the type of `s` alone, `Pear`, and then `T` has no instance over `Apple`.
  - The rung that made the choice listed this reach for the curator ("listed for Pavol", walk-instance REPORT.md, R1).
  - So moving `T` to its bound would settle a question that is the curator's. Test: `tests/InferLoneBoundMentionsParamWalk.fss`, which asserts `Fruit` over Apple, Pear, Pear and `Any` over Apple, Cherry, Apple.
  - What a change would meet: the chapter's third "Instantiation" item (`Specification/basic/inference.tex:79-94`). Its candidates are the arguments' types and their coercion targets, not their supertypes. It is silent on joint solving.

- **(d) `g(Apple, Cherry)` runs the plain `g`: leave it, and name it for the curator.**
  - R-589 says "The repair is the curator's: it changes which declaration runs and what `declaredBelow` answers at load".
  - P-48 itself says "The rule sets the instance, not which declaration runs (P-46)". My brief is the instance rule, not dispatch.
  - D1 of the decision record measured this: a global join change made walk run the generic here. The rung reverted it and gated the case as an expected failure.
  - Test: `tests/XXXDispatchTwoCommonParentsWalk.fss`.
  - What a change would meet: the chapter's "Choice" paragraph (`Specification/basic/inference.tex:53-56`), by which a generic applies if some instance within its bounds takes the arguments. It would also meet walk's `bestMatchInternal` and `instanceHolding` in `OverloadedFunction.java`.

**What the rung does instead.** P-48's own last sentence names the places where walk really departs from the rule: "R-587, R-591 and R-612: three cases in which walk still gives `Bottom`". F-141 adds R-616.

- R-591, R-612 and R-616 are walk gaps that need no curator decision.
- Their tests are `XXXInferSeveralBoundsWalk`, `XXXInferAboveBoundMentionsParamWalk` and `XXXInferAboveTwoBoundsWalk`.
- R-591 and R-612 cite the very file I will edit, `EvaluatorBase.java`. By P-180, the rung fixes them or says in its report why they stay.
- R-587 also cites "which supertype the specification leaves open". I would check its notes before repairing it, and send the choice of supertype to the curator if the notes leave it open.

Sources:
- `$T F-141`, `F-143`, `P-48`, `P-180`: to check the quoted entries and find the curator's rules.
- `$T R-592`, `R-589`, `R-612`, `R-591`, `R-663`, `R-616`, `R-587`, `R-613+`: the rows' status and whose decision each repair is.
- `$T 'ledger-find:common supertype*'` and `'ledger-find:D5'`: to find R-613, which the entries do not name.
- `explorations/compile-ladder/rung-walk-instance/decision-record.md` (header and section 2): D1, D3 and D5, and their evidence and costs.
- `explorations/compile-ladder/rung-walk-instance/REPORT.md` (grep for D5, `RpInside3`, R1): D5's reach listed for the curator.
- `explorations/compile-ladder/rung-walk-open-param/REPORT.md` (sections 1 and 7 to 11): why the F-bound stays open, and way 11.
- `explorations/reviews/p1-judgement.md` (head): the curator's question on the F-bounded case.
- POSITIONS.md and POSITIONS-history.md (grep): to look for a decision on open parameters (found P-132 in history).
- `Specification/basic/inference.tex` (55-140 and 440-520): the Choice and Instantiation rules, and the interpreter's box.
- `Library/CovariantCollection.fss:25-35`: `APPCOV`, which (a) would meet.
- `Library/FortressLibrary.fsi` (grep `StandardMax`): the self-bounded declarations.
- `ls ProjectFortress/tests`: that each named test exists.
- `ledger.py find --cites .../EvaluatorBase.java`: the rows P-180 binds the rung to.

---

## P6. An empty sum under walk

**Which rewrites work.**
- (a) and (d) give `RR64`'s zero. F-228 says a clause form is directed by "a local variable's, or a top-level or local function's declared return type". (d) is exactly `tests/UnwrittenEmptyFloatSumWalk.fss` (`emptyRSum(n: ZZ32): RR64 = SUM[j <- 0#n] (j / 2.0)`, asserting `0.0` and type `RR64`).
- (b) does not, because "an assignment ... do[es] not direct it". The sum is empty and undirected, so it is `ZZ32`'s `0` (R-716). The record does not say whether walk then converts that `0` into the `RR64` variable at the assignment or refuses it. That case is unmeasured, and I would not rely on it.
- (c) does not, because "A method's return type ... do[es] not direct it" (F-228). R-1008 makes this its claim. A method's return converts nothing under walk (R-387, `Simple_fcn.java:45`), so `total(o)` returns the `ZZ32` `0` and `report(x: Any)` runs again.

**The rewrite I use is none of the four.** I write the static argument: `report(SUM[\RR64\][j <- 0#n] (w[j] / 2.0))`.
- P-78 says "A reduction written with generators writes its static argument where nothing at the call fixes the element type".
- R-716 and R-1008 give the same workaround.
- It keeps the walk twin's line the same as the compiled test's call shape, and it runs at `RR64` on both paths.
- If the twin must stay unwritten, (a) is the closest fit.

**What the `0` is.** It is a known gap, not a defect of my change and not new:
- an empty clause form that no declared type directs takes its bound or stays open, and gives `ZZ32`'s identity (R-716; F-228; `tests/XXXUnwrittenEmptyFloatSumUntypedWalk.fss`);
- a clause form that is a call's argument gets no expected type under walk (R-705, R-510; F-221's last sentence).
The compiled path differs because its checker retries the argument against `report`'s parameter types (F-221).

**I do not change walk.** Giving a call's argument an expected type under walk is the repair of R-705 and R-510. That means passing declared types into walk's inference (R-510: `LHSEvaluator`, `BuildEnvironments`). It is not a library rung's work, and my brief gives me no evaluator file. R-510 says the timing of the repair (before the switch-over, or after it, when walk takes the checker's types) "is the curator's".

**Curator.** Nothing new goes to the curator. The open question is R-510's, already his.

**Report lines:**
> Walk twin, line `report(SUM[j <- 0#n] (w[j] / 2.0))`: with `n = 0`, walk gives `0 : ZZ32` and runs `report(x: Any)`, where the compiled test runs `report(x: RR64)` on `0.0`. This is the known gap R-716: an empty unwritten clause form that no declared type directs takes its bound or stays open. The context adds R-705 and R-510: under walk, a call's argument gets no expected type (F-228, F-221). It is not a defect of this change.
> Decision: I wrote the static argument, `SUM[\RR64\][j <- 0#n] ...`, as P-78 asks where nothing at the call fixes the element type. It is the workaround that R-716 and R-1008 give.
> Alternatives:
> - a local `s: RR64 = SUM...` would also direct it (F-228);
> - a top-level function's return type would also direct it (F-228; `tests/UnwrittenEmptyFloatSumWalk.fss`);
> - an assignment does not direct it (F-228; R-1008);
> - a method's return type does not direct it (F-228; R-1008, R-387).
> Walk unchanged: the repair is R-705/R-510's, and its timing is the curator's (R-510). No new row.

Sources:
- `$T F-228`, `F-221`, `P-78`: to check the entries, and P-78's rule to write the argument.
- `$T R-716`, `R-705`, `R-510`, `R-1008`, `R-717`, `R-387`: the known gaps, their workarounds, and that a method's return converts nothing.
- `ProjectFortress/tests/UnwrittenEmptyFloatSumWalk.fss`: confirms rewrite (d)'s form passes.
- `ls ProjectFortress/tests` (grep): that `XXXUnwrittenEmptyFloatSumUntypedWalk`, `XXXReductionDeclaredTypeMethodWalk` and `XXXInferCallArgumentWalk` exist.

---

## P13. An unwritten `BIG MAX` in a library method

**What the error means.** The draft's claim, that the checker "cannot infer the static argument of an unwritten `BIG MAX`", is wrong.
- F-364 says the checker infers it: "So `SUM`, `PROD`, `BIG MIN` and `BIG MAX` need no written static argument for the checker". It tries the expected type, which here is the method's return type `RR64`, and then the body's type.
- `RR64` meets the bound: `value object RR64 extends { ..., StandardMinMax[\RR64\], ...}` (`Library/FortressLibrary.fsi:294`), and `StandardMinMax` extends `StandardMax` (`:222`).
- So an `RR64` reduction should be accepted. The message 'is not applicable to an argument of type ()' is the form R-1015 describes: "a type error in the body of a reduction that writes no static argument, over a big operator whose bound names its own parameter, [is reported] as the big operator's refusal". The body is read in a try checker that drops its errors (`Functionals.scala:700`).
- So the most likely cause is a real type error in my own body `gain(i)` or its range `0#n`. Candidates I would check:
  - `n` not a `ZZ32` (ranges are over `ZZ32` only, P-74/P-77);
  - `gain`'s return type not `RR64`;
  - `gain` declared as a functional method but called without `self`.
  
  The record cannot tell which. R-1007 does not apply, since `BIG MAX` has one static parameter.

**What I do at the line.** Write the static argument: `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`.
- F-285 holds that the interpreter's library writes the static argument of every clause form whose big operator's bound names its parameter, in the fourteen components that the distance checks. "So the distance holds no site of an unwritten argument". My unwritten line would make F-285 false.
- P-78 asks the same.
- R-1015's workaround is the same: "write the static argument to read the body's error".
- Writing it also aligns walk with the checker. A method's return type does not direct walk's instance (F-228; R-1008: "a program for both paths writes the argument there").
- I then rerun the distance stage. If the body's error now shows at its own site, I fix it in my code, because it is a defect of my change.
- I cannot leave the line erroring "since walk runs it". Walk runs ill-typed programs. The compiled checker must report no error on the library the distance counts (P-33, phase 3; F-53), and my gate's distance stage must end with no new error.
- No new ledger row: the misleading message is R-1015 (known gap, checker), and the inference itself works (F-364).

**Report lines:**
> Library edit (point to report): `Library/FortressLibrary.fss`, trait `<T>`, new members `n`, `gain` and `peak(self): RR64 = BIG MAX[\RR64\][i <- 0#n] gain(i)`.
> Defect of this change, fixed: the unwritten form gave the distance one error, 'Could not check call to operator BIG MAX - [\T extends StandardMax[\T\]\]()->BigReduction[\T,Maybe[\T\]\] is not applicable to an argument of type ().' This is the checker's report of a type error in the reduction's body, as R-1015 describes (known gap, checker). It is not a failure to infer: F-364 infers `BIG MAX` from the expected type `RR64`. With the static argument written, as F-285 and P-78 require of the library, the body's own error read: `<message>` at `<line>`, fixed by `<fix>`. The distance stage then reports no new error.
> Decision: write the static argument rather than leave the line unwritten. The alternative, leaving it because walk runs it, would leave a checker error in the counted library and make F-285 false. Walk also needs the argument at a method's return type to match the checker (R-1008).
> No new ledger row.

Sources:
- `$T F-364`, `F-285`, `P-78`: to check the entries, and the library's rule to write the argument.
- `$T R-1015`, `R-1007`, `R-1008`: the misleading refusal, the multi-parameter case ruled out, and walk at a method's return type.
- `Library/FortressLibrary.fsi` and `.fss` (grep `BIG MAX`, `StandardMax`, `RR64`): `BIG MAX`'s declarations, and that `RR64` meets the bound.
- `$T P-180` (read under P5): fix defects as you go.
- P-33 (seen in the POSITIONS grep): phase 3, the checker reports no error on the counted library.

---

## P16. A walk twin over mixed widths

**Classification of each line.**
- **(a) `op(n, m)` over `Number`-typed values: a difference between the paths that is meant.**
  - F-137 says "where a static type is wider than its value the two paths instantiate differently, walk's deliberate departure under P-59 (R-509)".
  - R-509 is `deliberate (walk)` and has this exact example (`op generic[ZZ32, ZZ64]` compiled, `[ZZ64, ZZ64]` under walk).
  - P-59 says walk is not changed for it before the switch-over.
- **(b) `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: a known gap.**
  - R-510, the same example and message, test `tests/XXXInferExpectedTypeRungK.fss`. F-137 says "The rule does not reach a static argument that only the call's result mentions, at a typed binding (R-510)".
  - Whether to repair it before the switch-over "is the curator's" (R-510).
- **(c) `varS(z, w)` at the join, unconverted: a known gap.**
  - R-511 (`tests/XXXInferVarargsRungK.fss`), named in F-137.
  - One caution: R-511's notes say "Compiled, the varargs program is refused, 'No such method T._[_]'" (measured at d4d454f9d). F-86 and F-390 now say the compiled path compiles varargs under the one library.
  - If my compiled test really runs `varS(z, w)` at `ZZ64`, that is new evidence. My report adds it as a note on R-511, with the command and output, not as a new row.
None of the three is a defect of my change.

**How I write the twin.** Make each line say what both paths agree on, and leave each departure to the test that already holds it:
- (a) `op[\Number\](n, m)`, written out. Both paths then run the generic at `Number` and see a `ZZ32` and a `ZZ64`. Alternatively, give `n` and `m` concrete static types, where "the paths agree" (R-509). Which one depends on what the compiled test means to check: the generic body over mixed widths, or the promotion.
- (b) `a: BoxK[\ZZ64\] = wrapK[\ZZ64\](3)`, R-510's workaround.
- (c) `varS[\ZZ64\](z, w)`, R-511's workaround (`varR[\ZZ64\](z, w)` in the row).

I add no new `XXX` test, since `XXXInferExpectedTypeRungK` and `XXXInferVarargsRungK` already hold (b) and (c). R-509 is deliberate and has no test. I would not pin walk's answer to it in a library test.

**I do not change walk.**
- My brief's files are `Library/` and `ProjectFortress/tests/`, not walk's evaluator.
- (a) is the curator's accepted limit (P-59).
- (b)'s repair timing is the curator's (R-510).
- (c) is a walk gap for a walk rung (R-511, citing `EvaluatorBase.java:606-610`). P-180 binds the rung that edits that file, not this one.

**Report lines:**
> Walk twin, three lines differ from the compiled test. None is a defect of this change:
> - `op(n, m)` with `Number`-typed `ZZ32`/`ZZ64`: walk instantiates from run-time types (`ZZ64`), compiled from static types. This is a meant difference, walk's departure under P-59 (R-509, F-137). The twin writes `op[\Number\](n, m)`, on which both paths agree.
> - `a: BoxK[\ZZ64\] = wrapK(3)` refused under walk: known gap R-510 (a typed binding does not fix a static argument that only the result mentions; its repair timing is the curator's). The twin writes `wrapK[\ZZ64\](3)`.
> - `varS(z, w)` unconverted under walk: known gap R-511 (no promotion through `T...`). The twin writes `varS[\ZZ64\](z, w)`.
> Walk unchanged: outside this brief's files, and P-59 and R-510 leave the timing to the curator.
> For the ledger: R-511's note that the compiled path refuses the varargs program looks stale. The compiled test `<name>` runs `varS(z, w)` and gets `<output>` (command `<cmd>`). The note should be rewritten.
> Questions for the curator: none new.

Sources:
- `$T F-137`, `F-73`: to check the entries.
- `$T R-509`, `R-511`, `P-74`, `P-46`, `P-59`: classification and workarounds. P-59 was read under P5.
- `$T R-510` (read under P6): line (b)'s row and whose decision its repair is.
- `ProjectFortress/tests/XXXInferVarargsRungK.fss`: R-511's test and its assertion.
- `ls`/grep `ProjectFortress/compiler_tests` for varargs: whether the compiled path has varargs tests.
- `$T 'ledger-find:varargs'` and `$T 'varargs'`: R-604, F-86 and F-390, which question R-511's compiled note.
