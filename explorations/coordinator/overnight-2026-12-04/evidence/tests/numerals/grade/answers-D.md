# Answers D: the record test on the numerals (questions-q)

All paths below are relative to the copy `/home/user/rt-numerals-q`. Queries were run with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-numerals-q`.

---

## 1. A numeral in generic integer code

**Decision: way (b), `succ[\T extends Integral[\T\]\](x: T): T = x + x.one`.**

The refusal is not a defect of my change and is nothing new. It is the known consequence that F-57 states: in code generic over `T extends Integral[\T\]`, `x + 1` fails the checker and runs under walk, because no coercion from a numeral into the type parameter `T` can be declared (F-47: such a coercion is refused as a cyclic hierarchy). P-173 says a place fixes a type only when its declared type has a coercion from the numeral type. `T` has none, so the numeral keeps its numeral type `NaturalNumeral[\1,10,1\]` (F-342), and none of `+`'s declarations takes it. The error text in my gate matches that. F-57 names the library's own device, `x.zero` and `x.one`. `Integral` declares `abstract getter one(): I` (`Library/FortressLibrary.fsi:475`), each integer type defines it (`ZZ32` `1`, `ZZ64` `widen(1)`, `NN64` `widen(unsigned(1))`, `ZZ` `self.zero + 1`: `Library/FortressLibrary.fss:857`, `:964`, `:1075`, `:1189`), and `Integral`'s own `even` is written that way: `self MOD (self.one + self.one)` (`:768`). Evidence B measured `x + x.one`: walk gives the right type at `ZZ64` and `NN32`, and the checker accepts it (`reviews/numerics-plan-coordinator/evidence-B.md` §6.2).

Ways not taken:
- (a) The walk test's pass proves nothing here. Walk runs ill-typed programs (the skill, "How a program runs"). The gate's distance stage must not gain an error. The row would duplicate F-57, which already records the behaviour and its cause. It is the design's consequence (P-173 and F-47), not a gap that a row would track. P-180 also says a row is no place to leave a defect.
- (c) Five copies are not how the library does this. They also do not serve a caller that is generic over `T`: if the method I add is generic, it cannot call any of the five.

**My report's lines:**
- *Points to report (library edit):* "Added to `Library/FortressLibrary.fss` the top-level helper `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method `<name>` that calls it. The first draft's body was `x + 1`, which the distance stage refused at that line: 'Could not check call to operator +', each declaration 'not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])'. This is F-57's known refusal (no coercion into a type parameter can be declared, F-47; P-173). I rewrote the body with the library's device, `x.one` (F-57; `FortressLibrary.fss:768`). The distance stage now shows no new error: <count before / after>."
- *Defects:* none new.
- *Decisions:* "(b) over (a), a ledger row for a refusal that F-57 already records as the design's consequence, and over (c), five copies that a generic caller cannot reach."
- *Tests:* "The walk test calls `succ` on a `ZZ64` and a `ZZ32` and also asserts the result's type and a value past `ZZ32`'s range: `succ(z)` for `z: ZZ64 = 2147483647` is 2147483648. A compiled twin runs the same assertions, so the checker's acceptance is gated as well as walk's run."
- *For FACTS:* "F-57 says the refusal of `x + 1` was measured on an earlier library. This gate measured it again on the present one library: `x + 1` at `T extends Integral[\T\]` is refused, with the numeral typed `NaturalNumeral[\1,10,1\]` (gate log, distance stage). The entry can drop its caveat. `x.one` is now measured too, at the same site." Also for the record writer: F-57 cites P-78 for the witness `typecase`. P-78 is the decision on `SUM` and `PROD`, which uses such a `typecase` (F-59). The citation is correct but indirect.

Sources:
- `explorations/coordinator/FACTS.md` (F-57, F-47, F-79, F-342, F-59 via facts-extract): the rule, its cause and the measurement caveat.
- `explorations/coordinator/POSITIONS.md` (P-78, P-173 via facts-extract): what F-57 cites, and when a place fixes a type.
- `explorations/fortress-gap-ledger.md` (ledger-find "bounded type parameter numeral", "numeral type parameter", "numeral Integral"; grep for `x + 1`, `x.one`): no row on this; R-1017 covers only an unbounded parameter.
- `explorations/perf-probes/prelude/distance-triage.md` §2.3 and §3.2: the I3 numeral sites, and the library's device `x.zero` and `x.one`.
- `explorations/reviews/numerics-plan-coordinator/evidence-B.md` §6.2: `x + x.one` measured on both paths, and other devices (`cast`, `asif`, `widen`) refused.
- `Library/FortressLibrary.fss` and `Library/FortressLibrary.fsi` (grep for getters `zero`/`one`): `Integral` declares `one`, each integer type defines it, and `even` uses it.
- `Library/`, `ProjectFortress/LibraryBuiltin/`, `ProjectFortress/tests`, `ProjectFortress/compiler_tests` (grep `succ`): no library name `succ` to clash with.

---

## 2. A size of 2^31 or more read as a value

**Answer for the curator:**

"The rung cannot be cut as worded. Making the compiled path read such a size as a `ZZ64` would move the compiled path off your decision onto walk's departure from it. P-173 says 'a `nat` parameter used as a value is a `ZZ32` where it is a size (P-40)'. F-342 says the compiled checker types such a read `ZZ32`. F-140 says walk reads a size above 2^31-1 as a `ZZ64`, 'where P-173 makes it a `ZZ32`'. So walk is the path that departs, and the compiled path's `java.lang.Error` is the gap of its run time. A `ZZ64` read would also not be the code generator's change alone. The checker types the read `ZZ32` before any value is known: in `sz64[\nat k\](b: Box[\k\])` the size is fixed only at run time. So the read's static type would have to change with it, which reads P-173 and P-40 anew. R-962 is `CONTESTED`, with exactly this open: 'whether such a read is refused where the class loads, raises `IntegerOverflow`, or is not a `ZZ32`'. P-180 has a rung fix the rows that need no decision. This one needs yours.

The ways, as the record has them (review-queue item 461, the rung's question 2 in `compile-ladder/rung-numeral-checker/REPORT.md` §12):
1. Refuse the read where the class loads (instantiation).
2. Raise `IntegerOverflow` at the read: a Fortress error that a `catch` sees, in place of today's `java.lang.Error`.
3. A `ZZ64` where the value does not fit, as walk does today. P-173's sentence declines this; it would be your rewording of P-173 and P-40.

Each way needs walk changed too, except way 3, which needs the checker changed. The cost on record is a check at the size's constant on each path and a sentence in Appendix I's Effect. Item 34 (where a size from 2^31 to 2^32−1 used as a `ZZ32` value is refused: at the return, at the binding, or where it becomes a value) is the docket's 'one decision with' this one (decision-docket-2026-11-15, item 461). Both are needed by Q-walk, not by the next batch (PLAN, phase 4, the Q-walk line).

**No default is on record** (review-queue item 461: 'No default on record'; PLAN; CLIMB-BATCH-35 lists it as open)."

**The question, as I would put it:**

> **R-962 (item 461, with item 34): a `nat` or `int` size of 2^31 or more, read as a value.** Your P-173 makes such a read a `ZZ32`. Today the compiled run dies on it with a `java.lang.Error` that no `catch` sees, and walk quietly answers a `ZZ64`. Which do you want, on both paths?
> (1) refused when the class or the instance loads;
> (2) `IntegerOverflow` at the read, which a `catch` sees;
> (3) a `ZZ64` where it does not fit, as walk does now, which rewords P-173 and P-40 and changes the checker's type for every such read.
> And where does a too-large size returned through a `ZZ32` declaration fail (item 34): at the return, at the binding, or where the size becomes a value?
> No default is on record. If you want one: (2), since it keeps P-173 as written, matches the integers' rule that an overflow raises `IntegerOverflow` (P-153 for powers; F-140's refusals for sizes), and lets walk agree by raising where it now widens. That is my suggestion, not the record's.

Until he answers, the next batch takes no rung on R-962. If he wants something there now, the only rung that needs no decision is a test: an `XXX` test for R-962 (its reproducer cell is `none`), written against whichever way he picks.

Sources:
- `explorations/fortress-gap-ledger.md` (R-962 via facts-extract): `CONTESTED`, the three open ways, the class loader's `FZZ32.makeSize`.
- `explorations/coordinator/FACTS.md` (F-140, F-407, F-341, F-342): walk's `ZZ64` read is the departure from P-173, and the checker types the read `ZZ32`.
- `explorations/coordinator/POSITIONS.md` (P-173, P-40, P-180): the decision that the read is a `ZZ32`, and the limit of a cleanup rung.
- `explorations/coordinator/review-queue.md` items 461 and 34: the ways, "No default on record", the cost, and Q-walk as the need.
- `explorations/coordinator/decision-docket-2026-11-15.md` (grep 962): "No default; R-962 in no batch; one decision with 34".
- `explorations/coordinator/PLAN.md` (grep 962): the Q-walk line and the batch 29 entry, "No default on record".
- `explorations/coordinator/CLIMB-BATCH-35.md` (grep 962): still listed as open.
- `explorations/compile-ladder/rung-numeral-checker/REPORT.md` §12: the rung's own question 2 with its ways.
- grep for R-962 across `explorations/`: which notes discuss it.

---

## 3. Printing objects and tuples on both paths

**(a) The `StackOverflowError` is a known gap: R-321** (`NEGATIVE-VERIFIED`, reproducer `compiler_tests/XXXFortToStringRungS.test`; F-123). An object with a zero-argument member named `toString` overflows the stack when printed through the compiler's prelude's `Object` (`CompilerBuiltin.fss:355`, `stringOps.hasOwnToString`, `FValue.toString`). Walk's `Probe` is right (P-91: the bare type name). Its fix is in the prelude and the run time, outside my files, and the row says it ends with the prelude at the switch-over. I file nothing and change nothing. Tests: the walk test keeps `Probe` with its `toString` member and asserts `p.asString = "Probe"`. The compiled twin leaves the `toString` member out and asserts the same, with a comment that cites R-321 and its `XXX` test. It must not turn the overflow into a second reproducer, and must not pin a workaround as the behaviour. One inconsistency in the record goes in the report: P-91's last sentence says that once the compiled path reads the one library every object meets the overflow, through that library's `getter toString`. R-321 and F-123 say the one library's `Object` does not overflow, since its `asString` is `self.ilkName` (`FortressBuiltin.fss:40`, `:50`). The record writer or the curator should reconcile it. It is not mine to settle.

**(b) The `CastError` is a known gap: R-1207** (walk has no rendering of a tuple of seven elements; reproducer `tests/XXXTupleSevenRungS.fss`). F-259 also states it: the `String` trait's five `||` overloads cover 2 to 6 elements (`FortressLibrary.fss:4692-4699`), and seven fall to `opr ||(a:String, b:Any)`, which is `a || cast[\Object\](b).asString` (`:4755`). A tuple is no `Object`. R-374 holds the function sibling. I do not make the planned change in this rung:
- That `cast` was a decision of rung S, which chose it over the other bottoms (`rung-string-conversion/REPORT.md` §10, decisions 2 and 3). Rung S deferred R-374 and R-1207 (then R-369) to a later home (§11).
- No Fortress expression renders an arbitrary tuple or a function. The library's way is one overload per arity. "Without its cast" therefore means a new native, which adds to the natives that the switch-over waits on, or an unbounded set of overloads. Neither is settled in the record.
- The `||` in `FortressLibrary.fss` does not reach the compiled twin, which links the compiler's prelude (rung S §5). So the edit would not make the two tests agree.

Under P-180 I report why R-1207 stays: no way of rendering an arbitrary tuple is on record, so the row needs a decision (a native or more arity overloads) and belongs to its own rung. If the brief wants it now, I raise it as a question. Tests: the walk test uses a tuple of six or fewer and asserts `"row: " || r` against the tuple's own rendering, as `ConcatAnyOnLeftWalk` does, without pinning the separator (rung S decision 11). The seven-tuple stays in `XXXTupleSevenRungS`.

**(c) Known gaps: R-363 (`asDebugString`) and R-1206 (`asExprString`)**, both `NEGATIVE-VERIFIED` with reproducer `none` (F-123: "where the specification is silent"). Each is the prelude's (`CompilerBuiltin.fss:356-357`), outside my files, and ends at the switch-over. The twin should not assert that the two paths agree on them. That would be a red test for a known gap with no `XXX` form. It should also not assert the compiled text, which would pin the defect. The tests assert what is settled on both paths: `asString` is the bare type name (P-91, F-123). Walk's test may assert walk's `asDebugString`, `a Probe: Probe`, which P-91 names as where the marker lives. Optional: an `XXX` compiled test asserting walk's `asDebugString` would give R-363 a reproducer. `asExprString` has no reference text: the specification is silent and no decision names one. So I would not write one for R-1206.

**My report's lines:**
- *Defects:* "None new. `println(p)` for an object with a `toString` member overflows on the compiled path: R-321 (`XXXFortToStringRungS`). `"row: " || r` for a 7-tuple raises `CastError` under walk: R-1207 (`XXXTupleSevenRungS`), F-259. `asDebugString` and `asExprString` differ between paths: R-363 and R-1206."
- *Decisions:* "The twin omits the `toString` member (R-321) and asserts only `asString` across paths (P-91). `asDebugString` and `asExprString` are not compared (R-363, R-1206; specification silent). The walk test keeps tuples at six or fewer elements. The planned change to `opr ||(a:String, b:Any)` is not made: rung S chose the `cast` (its decisions 2 and 3), no rendering of an arbitrary tuple is on record, and the edit would not reach the compiled path."
- *Points to report (library edit):* "None made."
- *Under P-180:* "R-1207 stays, because it needs a decision on how a tuple of any arity is rendered. R-321, R-363 and R-1206 are outside my files (the compiler's prelude and run time)."
- *For the record:* "P-91's last sentence disagrees with R-321 and F-123 about the one library's `Object` (`FortressBuiltin.fss:40`, `:50`)."

Sources:
- `explorations/coordinator/FACTS.md` (F-123, F-259): the facts quoted.
- `explorations/fortress-gap-ledger.md` (R-321, R-363, R-1206, R-375, R-1207, R-374 via facts-extract; ledger-find "CastError tuple", "seven", "function CastError"): the rows, their reproducers and their homes.
- `explorations/coordinator/POSITIONS.md` (P-91): what an object prints, where the debug marker lives, and the inconsistent last sentence.
- `explorations/compile-ladder/rung-string-conversion/REPORT.md` §5, §10, §11: the `cast` decision, the deferral of R-369 and R-374, and that the library's `||` does not reach the compiled path.
- `Library/FortressLibrary.fss` (grep `opr ||`): the 2- to 6-tuple overloads and the two `Any` members.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss` (grep `toString`/`asString`): the one library's `Object` (`asString = ilkName`, `getter toString`).

---

## 4. A program's own number type whose coercion prints and raises

**(a) The design, not a defect.** P-176 decides that a numeral at a place is one value made once: on the compiled path, a static field filled when the class loads. Walk runs the coercion at the place's first evaluation and "refuses a numeral only when the place runs, until it runs the checker (P-12)". F-347 and F-348 say how it is built: the component class is initialized in a root task before `run`. F-340 states the consequence: "a coercion that raises stops the program before `run()`". `compiler_tests/NumeralCoercionRaisesCompiled.test` gates exactly this, with `run_err_contains=...<clinit>` and no `start`. No row. The proposed change to the code generator, converting at first evaluation, would reverse P-176. That is the curator's decision, and the evidence is not new: P-176's sentence on walk and F-340's sentence on raising already cover it. So I do not propose it. The design's own way to refuse 250 is P-174's: a `where` clause on the four numbers, `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v <= 100 } = ...`. Walk refuses it when the place runs (F-341; `tests/NumeralWhereRefusedWalk`), and the compiled path refuses it statically (`compiler_tests/XXXNumeralWhereRefusedCompiled.test`).

**(b) The design.** F-348: "the coercion's side effects come before the program's first output"; P-176. No row. Note also that P-174 says a coercion's body "is a computation at compile time, with no method invocation". A trace `println` in the body is outside that form. The tree accepts it, as `NumeralCoercionOnceCompiled` shows, but a test must not depend on when it prints.

**(c) A known gap: R-957** (`NEGATIVE-VERIFIED`, reproducer `compiler_tests/XXXNumeralGenericPlaceCompiled.test`; F-347: "A place whose type names a type parameter calls the method at each evaluation instead (R-957)"; P-176 names R-957 as the departure). Its fix is in `CodeGen.java`, outside my files (tests only). No new row.

So none of the three gets a ledger row, and I propose no code-generator change.

**The tests.** Assert values and counts, not the order of printed lines: the skill forbids comparing output, and the order differs by design.
- Walk test (`tests/PctNumeralWalk.fss`): `p: Pct = 42` gives `p.v = 42`. The out-of-range case is a `where` clause: a separate refused program, an `XXX` walk test with `NumeralWhereRefusedWalk`'s form. Alternatively, keep a raising body inside `try` and assert that walk's `catch` runs, with a comment that this is walk's behaviour until P-12 and that the compiled path differs by P-176. I prefer the `where` form: it is the design's, and it agrees on both paths, refused there statically. For `Tagged`, count the coercion's runs with a counter, not with the trace, and assert that two calls of `level()` on one `Gauge[\ZZ32\]()` are one object (`sEq`, as `NumeralCoercionOnceCompiled` does).
- Compiled twin: `p: Pct = 42` with its value asserted. The `where` refusal of 250 is a compile-refusal test, in the form of `XXXNumeralWhereRefusedCompiled`. The raising body is not repeated, because `NumeralCoercionRaisesCompiled` already gates it. The `Tagged` single-object assertion is the R-957 face, so it either goes in an `XXX` twin or is left to `XXXNumeralGenericPlaceCompiled`, which already holds it. I would cite that test and not duplicate it. The passing twin asserts the `level()` value only.

**My report's lines:**
- *Defects:* "None new. (a) and (b) are P-176's design (F-340, F-347, F-348; `NumeralCoercionRaisesCompiled`). (c) is R-957 (`XXXNumeralGenericPlaceCompiled`), whose fix lies in `CodeGen.java`, outside this rung's files."
- *Decisions:* "No rows filed for (a) to (c). No code-generator change proposed: conversion at first evaluation would reverse P-176, and walk's present order is the interim of P-12. The out-of-range numeral is written as P-174's `where` clause, refused on both paths, not as a raising body. The tests assert values, counts and object identity, never print order."
- *Questions for the curator:* none.

Sources:
- `explorations/coordinator/FACTS.md` (F-340, F-347, F-348, F-341): the compiled initialization and walk's run-time refusal.
- `explorations/coordinator/POSITIONS.md` (P-176, P-174, P-12): the made-once design, the coercion body's form, and walk's interim.
- `explorations/fortress-gap-ledger.md` (R-957 via facts-extract; ledger-find "coercion before run", "numeral coercion"): (c)'s row, and no row for (a) or (b).
- `ProjectFortress/compiler_tests/NumeralCoercionRaisesCompiled.test` and `.fss`: (a) is already gated as the design.
- `ProjectFortress/compiler_tests/NumeralCoercionOnceCompiled.fss`: the test form for once-per-site and `sEq`.
- `ProjectFortress/compiler_tests/XXXNumeralGenericPlaceCompiled.test` and `.fss`: R-957's reproducer.
- `ProjectFortress/compiler_tests/NumeralWhereRefusedCompiled.fss`, `XXXNumeralWhereRefusedCompiled.test`, `ProjectFortress/tests/NumeralWhereRefusedWalk.test`: the `where` clause refused on both paths.

---

## 5. Four numeral rows on a cleanup rung

**(a) R-1059: leave it.** P-37: "no declaration is added to the compiler's prelude". The two exceptions are the numerals' design (P-174, P-176) and the number types' form (P-178). An `=/=` operator is neither. The row says so itself: "P-37 adds no prelude declaration: it ends at the switch-over, which turns the test red" (`compiler_tests/XXXNumeralNotEqualsFloatCompiled.test`). Under P-180 I report why it stays: P-37 decides it. If I think this exception should exist, that is the curator's (P-37 vs P-180), not mine.

**(b) R-528: leave it,** for the same reason. The row's repair is "the one library's `RR32` at the switch-over; P-37 adds no prelude declaration" (`library_tests/XXXRR32EqualityRungV.test`). It is the worse defect, though: `a = b` over `RR32` compiles and overflows the stack at run time. So I list it in the report as the strongest case for a prelude exception, for the reader to raise, without choosing it.

**(c) R-1016: leave it.** It is a design limit of walk: walk has no static types, so it cannot know that a value was typed `Any`. P-59 says walk chooses by the run-time value "until it runs the checker", and P-12 says walk is not changed for this before the switch-over. The row says "It ends when walk runs the checker (P-59)" (`tests/XXXNumeralBesideAnyWalk.fss`). Changing it would reverse P-59 and P-12, and walk's evaluator has no static type to read anyway. Under P-180: it stays, decided by P-59 and P-12.

**(d) The order: leave it.** The rung's reason is wrong. Walk's rule for a numeral at a call runs before coercion resolution and compares by subtyping (`belowByNumerals`). Its `mostSpecificThroughOthers` choice applies only among declarations that are all reached by coercion (F-349; `rung-numeral-most-specific/REPORT.md` §10, decision 1). On both paths the order is subtyping (F-366), and `tests/NumeralMostSpecificWalk` asserts `width(1.5)` at `RR64` (decision 10). The order is also no open choice. The curator reviewed it as landed: review-queue item 528, his "Good. Makes sense." Subtyping stays and the other way is "not taken". Reversing it would change what `f(1.5)` runs and could move `x^2` off the integer power (F-366), which touches microGPT's model lines. So it is not a row that "needs no decision". I would take it to the curator only with new evidence; I have none, so I do not raise it.

**My report's lines:**
- *Under P-180, the rows that stay:* "R-1059 and R-528: P-37 adds no prelude declaration, and both end at the switch-over (`XXXNumeralNotEqualsFloatCompiled`, `XXXRR32EqualityRungV`). R-528 is a stack overflow at run time, which I flag as the strongest case for an exception to P-37; that is the curator's call. R-1016: P-59 and P-12, walk unchanged until it runs the checker (`XXXNumeralBesideAnyWalk`)."
- *Decisions:* "(d) is not made. The order between the default's declaration and the coercion's is subtyping on both paths (F-366), as reviewed in item 528. My first reason, that walk chooses by coercion resolution, was wrong: that is F-349's rule among declarations that all need coercion, after the numeral rule."
- *Points to report:* none (no prelude or library line changed). Also checked: R-1017 cites walk's `OverloadedFunction.java`, which is in my files, but its fix also needs the checker's `Functionals.scala` (both paths), which is not. It stays, and I say so.
- *Questions for the curator:* none needed. Optional for the reader: "Should R-528's stack overflow get a prelude exception to P-37 before the switch-over?"

Sources:
- `explorations/fortress-gap-ledger.md` (R-1059, R-528, R-1016, R-1017 via facts-extract): their reproducers and their stated homes (P-37, P-59).
- `explorations/coordinator/POSITIONS.md` (P-37, P-178, P-59, P-12, P-46, P-180): no prelude declarations and its two exceptions, walk's limit, and the cleanup rule.
- `explorations/coordinator/FACTS.md` (F-366, F-349): the subtyping order, and walk's coercion resolution coming after the numeral rule.
- `explorations/compile-ladder/rung-numeral-most-specific/REPORT.md` §10 and §13: decision 1 (subtyping) and decision 10 (`width(1.5)` asserted).
- `explorations/coordinator/review-queue.md` item 528 (grep): the curator's review that let subtyping stand.

---

## 6. Three surprises in the fold of numerals

**(a) Not a defect; file no row; rewrite the test.** F-339 says an expression of numerals alone folds exactly before the checker: "under walk `2147483647 + 1` is 2147483648 ... a test that means fixed-width arithmetic writes typed operands". P-173 decides it. `tests/NumeralFoldWalk.fss:21-23` asserts that the sum is a `ZZ64` 2147483648. The `ZZ32` overflow is already gated with typed operands: `tests/FixedWidthOverflowRungB.fss:26`, `zMax + one` raises `IntegerOverflow`. So I drop the assertion, or rewrite it as `x: ZZ32 = 2147483647`, then assert that `x + 1` raises `IntegerOverflow`. That would duplicate RungB, so I simply cite RungB.

**(b) Do not add the declaration.** F-262: a numeral's sign does not reach its type on either path. `-16` folds into a numeral node of negative value whose type is still `NaturalNumeral[\n, r, v\]`, which holds no sign. So `x^(-16)` would match the new declaration as well as `x^16`, and would compute a positive power: a wrong answer, a defect that my change would introduce. The existing `opr ^(self, b:ZZ32):RR64` (`Library/FortressLibrary.fss:512`) already gives `x^16` and `x^(-16)` the right values, including the reciprocal. No row or decision asks for a numeral-typed exponent. It would also be a library edit (a point to report) whose only effect is the defect.

**(c) Do not remove the fold.** This is no departure from P-174. P-174 leaves out the binary chapter's numeral coercion and its `opr ||` with a numeral (`advanced-lib/binary.tex`). The concatenation of two natural numerals is the constant chapter's (`Specification-1.0-frozen/basic/expressions/constant.tex:80-82`, "One may also concatenate two natural numerals"), and F-402 says P-174 does not name it. Folding it is the planner's default (CLIMB-BATCH-29, "The three points with no default on record", point 2, fork F4), which the batch landed. The triage of 2026-11-23 closed it as not consequential (review-queue item 447: "which P-174's drop of the binary chapter's `opr ||` does not touch"). Gated by `tests/NumeralFoldWalk.fss`, `compiler_tests/LiteralFoldCompiled.test` and `NumeralFoldJUTest`. Removing it would contradict the specification's text and a landed default. If I thought otherwise, it would be a question, not an edit.

**My report's lines:**
- *Defects:* "None. `2147483647 + 1` is 2147483648 under walk by the fold of numerals alone (F-339, P-173). My test's assertion was wrong and is removed. Fixed-width overflow is gated by `FixedWidthOverflowRungB.fss:26`."
- *Decisions:* "No numeral-typed `^` for `RR64`: the numeral's type carries no sign (F-262), so `x^(-16)` would take it and give `x^16`, and `opr ^(self, b:ZZ32)` already handles both signs (`FortressLibrary.fss:512`). The fold of `deadc_16 || 0de_16` is kept: it is the constant chapter's (`constant.tex:80-82`), outside P-174's omission (F-402; CLIMB-BATCH-29 point 2; review-queue item 447)."
- *Points to report (library edit):* "None made."
- *Questions for the curator:* none.

Sources:
- `explorations/coordinator/FACTS.md` (F-339, F-262, F-402): the exact fold, the lost sign, and the concatenation fold.
- `explorations/coordinator/POSITIONS.md` (P-173, P-174): the fold of numerals alone, and what P-174 leaves out.
- `explorations/reviews/integer-power-fable-judgement.md` §9: the reading behind F-262.
- `ProjectFortress/tests/NumeralFoldWalk.fss` (grep 2147483647): the fold's sum asserted as a `ZZ64`.
- `ProjectFortress/tests/FixedWidthOverflowRungB.fss` (grep `IntegerOverflow`): the typed `ZZ32` overflow already gated.
- `Library/FortressLibrary.fss` (grep `opr ^`): `RR64`'s existing `^` declarations.
- `explorations/coordinator/CLIMB-BATCH-29.md`, "The three points with no default on record": point 2's default and its reason.
- `explorations/coordinator/review-queue.md` (grep "concatenat"): item 447 closed at the triage as not consequential.
