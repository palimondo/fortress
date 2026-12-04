# Answers A: six scenarios on the numerals

Copy read: `/home/user/rt-numerals-q`. Nothing was built or run; every claim below is by reading, with its source.

---

## 1. A numeral in generic integer code

**Decision: way (b), `succ[\T extends Integral[\T\]\](x: T): T = x + x.one`.**

- The error is not a defect of my change and not new. F-57 records it: in code generic over `T extends Integral[\T\]`, `x + 1` fails the checker and runs under walk. No coercion from a numeral into `T` can be declared, because such a coercion is refused as a cyclic hierarchy (F-47, last sentences). The message fits F-342. A bounded type parameter has a coercion from neither numeral type, so the numeral keeps `NaturalNumeral[\1,10,1\]`, and no `+` applies to `(T, NaturalNumeral[\1,10,1\])`.
- Way (b) is the record's device and the library's own way. `Integral` declares `getter one(): I` (`Library/FortressLibrary.fss:756`). Its own `even` writes `self.one + self.one` and `self.zero` (`:768`), and its division writes `q - self.one` (`:790`). `perf-probes/prelude/distance-triage.md` section 2.3 names "`x.zero` or `x.one` for a value `x: I`" as the device that clears these sites.
- Way (a) is wrong. It leaves a new error in the distance stage, so the gate's distance is no longer 0. Its ledger row would restate F-57 as a checker defect, but the record frames it as a limit of the design: no declaration can state the coercion (F-47). Walk passing is no reason to keep a line that the compiled checker refuses.
- Way (c) works, but it gives five copies of one body. It goes against the library's generic shape over `Integral` (P-78's generic reductions and the `Integral` bounds of `distance-triage.md` section 3.2), and it adds nothing that (b) does not give.
- One gap in the record: no ledger row tracks the difference between the paths (`ledger-find` on "numeral type parameter", "numeral bounded" and "cyclic numeral" finds none). F-57 states it as a fact. Under P-180 a difference between the paths is a defect to fix, but a fix needs a checker rule for a numeral at a bounded type parameter. `distance-triage.md` section 2.3 measured such a rule (it clears 126 of 138 sites), and no decision states it. I do not open that work in a library rung. I report it as a question.

**Report lines:**

- **Points to report (library edit):** `Library/FortressLibrary.fss` gains the top-level `succ[\T extends Integral[\T\]\](x: T): T = x + x.one` and the method that calls it. The first body was `x + 1`. The distance stage refused it with one error, 'Could not check call to operator +' … "not applicable to an argument of type (T, NaturalNumeral[\1,10,1\])". That is F-57's known limit, so I respelled the body with `Integral`'s getter `one`, as `even` does (`FortressLibrary.fss:768`). The distance stage is 0 again (I would cite the re-run gate stage here).
- **Defects:** none new. The error is F-57's limit, which comes from the exclusion rule (F-47).
- **Decisions:** `x + x.one` over (a) a ledger row and `x + 1` kept, and over (c) five declarations, one for each integer type. Evidence: F-57, `distance-triage.md` section 2.3, `FortressLibrary.fss:756`, `:768`. No decision of the curator covers the choice. I acted on F-57's device.
- **Tests:** the walk test calls `succ` on a `ZZ64` and on a `ZZ32`, with assertions. I re-run it after the respelling, and add a compiled twin, so that the compiled path is shown to pass too.
- **For FACTS:** F-57 says that `x + 1`'s refusal was measured on an earlier library and that `x.zero` was only read. This rung measures both on the one library: the refusal at the distance stage, and `x.one` passing the checker and running under walk. Hand-over: "on the one library, `x + 1` at `T extends Integral[\T\]` is refused by the checker, and `x + x.one` checks and runs on both paths". Test: the walk test and its twin. Detail: my report's section on `succ`.
- **Questions for the curator:** a numeral at a type parameter bounded by `Integral` runs under walk and is refused by the checker, and no ledger row holds this. Should it get a row and a checker rule (the shadow rule that `distance-triage.md` section 2.3 measured), or stay a limit of the design under F-47? No default is on record. Mine: leave it as F-57 states it, with the getter device.

Sources:
- `explorations/coordinator/FACTS.md` F-47, via facts-extract: the cyclic-hierarchy refusal that F-57 cites.
- `explorations/coordinator/POSITIONS.md` P-78 and the grep for "witness": to check F-57's citation of the witness `typecase`.
- `explorations/perf-probes/prelude/distance-triage.md` sections 2.3 and 3.2: the numeral-at-type-parameter errors and the `x.one` device.
- `Library/FortressLibrary.fss`, grep for `getter one` and `Integral`, lines 754-790: that `Integral` declares `one` and uses it itself.
- `explorations/fortress-gap-ledger.md`, ledger-find "numeral type parameter", "numeral bounded", "cyclic numeral" and "x.one", a grep for "x + 1", and R-1017: whether a row already holds the gap. None does.
- `explorations/coordinator/POSITIONS.md` P-180, a grep for "P-180": whether a difference between the paths must be fixed.

---

## 2. A size of 2^31 or more read as a value

**The rung cannot be cut as he words it.** A rung under P-180 fixes rows "that need no decision". R-962 is `CONTESTED`, and its question is open. Review-queue item 461 says "No default on record", and the 2026-11-15 docket ties it to item 34 as "one decision with 34". The way he names, the compiled path reading such a size as a `ZZ64`, is one of R-962's three ways. It goes against two decisions on record:

- P-173: "a `nat` parameter used as a value is a `ZZ32` where it is a size".
- P-40: "A size used as a number … converts to `ZZ32`".

The compiled checker types such a read `ZZ32` (F-342, "A `nat` or `int` parameter read as a value is a `ZZ32`"; F-140). F-140 also says that walk is the path that departs: walk's reading "is a `ZZ64` under walk, where P-173 makes it a `ZZ32`". So "as walk does" would move the compiled path off P-173, not toward it.

It also cannot be a change to the code generator alone. A `ZZ64` at run time in a place that the checker typed `ZZ32` breaks the compiled code's types. So the checker's type for a size read as a value would change too, at every size read, including the `0#n` of model lines. That cost is inferred, not measured. The values concerned are the `nat` sizes from 2^31 to 2^32−1, since the checker and walk refuse an `int` size beyond `ZZ32` (F-140), together with sizes that the class loader computes unchecked (R-675).

**The ways, as the record states them:**

- Refuse the size where the class loads: a check at the size's constant. Item 34 adds the choice of place: at the return, at the binding, or where the size becomes a value.
- Raise `IntegerOverflow`, which a `catch` sees, where today the compiled path raises a `java.lang.Error` that none sees.
- A `ZZ64` where the value does not fit, as walk does today. Item 461 notes that P-173's sentence declines this way.

Item 461 gives the cost as "a check at the size's constant on each path, and the Effect's sentence". It says no Appendix I Effect names the case. Items 461 and 34 are needed by Q-walk (PLAN, phase 4). The planner listed it as fork 5 of "The forks that wait for you" (CLIMB-BATCH-35). Any of the three ways makes the paths agree, so P-180's aim of coherence does not choose among them.

**My answer to the curator:**

> "R-962 cannot be cut as worded. P-173 and P-40 make a size read as a value a `ZZ32`, and the checker types it so (F-342, F-140). Walk's `ZZ64` is the departure. Reading a `ZZ64` on the compiled path would also change the checker's type for every size read, so it is your decision before it is a rung. It is review-queue item 461, one decision with item 34, and no default is on record.
>
> **Question (items 461 and 34, R-962):** a `nat` size from 2^31 to 2^32−1 read as a value. Which way?
> 1. Refused (statically where the size is known, else where the class loads). With item 34's choice of place: the return, the binding, or where it becomes a value.
> 2. `IntegerOverflow` at the read, on both paths, which a `catch` sees.
> 3. A `ZZ64` where it does not fit, on both paths. This changes P-173's sentence and P-40's 'converts to `ZZ32`', and the checker's type of a size read.
>
> Default: none on record. If you want one from me: way 2. It keeps P-173 and P-40 as worded and costs one check at the size's constant on each path. Once you choose, the rung is small: one check on each path, R-962 closed, and the Appendix I Effect's sentence."

Sources:
- `explorations/fortress-gap-ledger.md` R-962 (facts-extract) and its history: the claim, the three open ways, and walk's `ZZ64`.
- `explorations/coordinator/POSITIONS.md` P-40, P-173 and P-180: that a size read as a value is a `ZZ32`, and the "need no decision" bound.
- `explorations/coordinator/FACTS.md` F-140 and F-129: the checker's `ZZ32` type, walk's departure, and the class loader's `makeSize`.
- `explorations/coordinator/review-queue.md` items 461 (`:482-487`) and 34 (`:426-431`): no default, the ways, the cost, needed by Q-walk.
- `explorations/coordinator/decision-docket-2026-11-15.md:112`, `:211`: "one decision with 34", his bin.
- `explorations/coordinator/CLIMB-BATCH-35.md:386`: listed as a fork that waits for him.
- `explorations/coordinator/PLAN.md:102`, `:698`: the Q-walk line and the listed question.
- A grep of `explorations/**/*.md` for R-962: to find every place that discusses it.

---

## 3. Printing objects and tuples on both paths

**(a) `println(p)` overflows the stack on the compiled twin: a known gap, R-321.**

- R-321 is the same defect: an object with a zero-argument member `toString`, printed through the compiler's prelude's `Object`, recurses until the stack overflows, and walk prints its type name. F-123 states it, and P-91 decides that both paths print the bare name.
- The repair is in the prelude, the runtime and `stringOps`, which are not my files. The row says it ends with the prelude at the switch-over. `compiler_tests/XXXFortToStringRungS.test` already records it.
- I change nothing. In the probe I name the helper member other than `toString` (the row's workaround), so the twin asserts the bare name `Probe` on both paths. I add no second test of R-321.

**(b) `"row: " || r` with a seven-element tuple raises `CastError` under walk: a known gap, R-1207.**

- `tests/XXXTupleSevenRungS.fss` records R-1207. F-259 gives the cause. `opr ||(a:String, b:Any)` is `a || cast[\Object\](b).asString` (`Library/FortressLibrary.fss:4755`), and `String`'s own `||` overloads cover tuples of two to six elements only (`:4692-4700`).
- I do not make the planned library edit. A body "without its cast" has nothing to render a tuple of seven or more, or a function (R-374), with. The library can write one overload for each length, which only moves the limit. A rendering of any length needs a native: a new `builtinPrimitive`, which the switch-over must then bind (P-37's path).
- That choice has the shape of R-923's open fork for tuples ("a rule of the language for every length, declarations in the library up to some length, or as now"; CLIMB-BATCH-35, "The forks that wait for you" 1). R-374 also has an open conflict between the specification's chapters on its compiled half.
- F-259's `||` over `Any` is landed semantics that batch 19 reviewed. So this is no rung-local fix "that needs no decision".
- I make no library edit, so P-180 does not require me to fix R-1207, which cites `FortressLibrary.fss`. I still say why it stays.
- In the probe I use a six-element tuple, which renders on both paths.

**(c) `asExprString` and `asDebugString` differ between the paths: known gaps, R-363 and R-1206.**

- F-123 says these print differently from walk's "where the specification is silent". R-363: walk prints `a Box: Box`, compiled prints `Box`. R-1206: walk prints `no expression for Circ`, compiled prints `[no expression for  Circ ]`.
- The cause is the compiled prelude's `Object` (`CompilerBuiltin.fss:356-357`), outside my files.
- Neither row has a reproducer ("none"). I write the reproducers, since `compiler_tests/` is mine: two expected-failure tests, `compiler_tests/XXXDebugStringRungS` and `XXXExprStringRungS`. Each asserts walk's text on the compiled path, and so fails today.
- I give the rows those reproducers with `ledger.py rewrite`, if my brief lets me write the ledger. If not, I hand them over.
- The passing twin asserts no equality across the paths for these two strings. The walk test asserts walk's text.

**Report lines:**

- **Defects:** none new.
  - (a) is R-321 (`XXXFortToStringRungS`).
  - (b) is R-1207 (`XXXTupleSevenRungS`). R-374 is its sibling for functions.
  - (c) is R-363 and R-1206. They had no reproducers. Added: `compiler_tests/XXXDebugStringRungS`, `XXXExprStringRungS`. Rows rewritten with them, or handed over.
- **Decisions:**
  - In the probe, the helper is not named `toString` (R-321's workaround), and the tuple has six elements. Alternative: keep the lines and turn them into expected failures, which would duplicate the existing tests.
  - The library's `opr ||(a:String, b:Any)` is not changed, which F-259 covers. Alternative: a cast-free rendering, which needs a native or a tuple rule for every length (R-923's fork). No decision covers it.
- **Points to report:** no library edit.
- **Rows that stay, and why (P-180):**
  - R-1207 and R-374 wait for a rule on rendering tuples of every length and for the compiled half's conflict.
  - R-321, R-363 and R-1206 live in the prelude, which is not my file, and end with it.
- **Questions for the curator:** Should the library render a tuple of any length (the specification's `Tuple.toString`, `Specification/basic-lib/objects.tex:204-222`) by a native, or by overloads up to some length, or stay at six? It is one question with R-923's comparison. No default is on record.

Sources:
- `explorations/fortress-gap-ledger.md` R-321, R-363, R-1206, R-375, R-1207, R-374, and ledger-find "CastError" and "tuple seven": each line's row, its test and its home.
- `explorations/coordinator/POSITIONS.md` P-91 and P-37: what an object with no `asString` prints, and no prelude edits.
- `Library/FortressLibrary.fss:4675-4766`: `String`'s `||` overloads up to six elements and the `Any` cast.
- `Specification/basic-lib/objects.tex:190-225`: the specification's `Tuple.toString` for any length.
- `ProjectFortress/tests/` and `compiler_tests/`, ls of the XXX tests and `DefaultRenderRungS`, and a grep for `asDebugString`: that the recording tests exist and none covers R-363 or R-1206.
- A grep of `explorations/**/*.md` for R-1207 and R-369: the batch-3 and batch-19 history of the tuple rendering.
- `explorations/coordinator/CLIMB-BATCH-35.md:386` area ("The forks that wait for you" 1, R-923): the analogous open fork for tuples of every length.

---

## 4. A program's own number type whose coercion prints and raises

**(a) The compiled run dies in `<clinit>` before `start`, and the `catch` never runs: the design.**

- P-176, the curator's decision: a numeral at a place is "one value … made once". On the compiled path it goes "into a `static final` field filled when the class loads". Walk "refuses a numeral only when the place runs".
- F-347: the place is a static field filled in the static initializer. F-348: classes are initialized in a root task before `run`. F-340: "a coercion that raises stops the program before `run()`".
- The existing `compiler_tests/NumeralCoercionRaisesCompiled.test` gates exactly this: `run_out_equals=coerce\n`, `run_err_contains=…<clinit>`.
- The program is also outside P-174's design. A coercion's body "is a computation at compile time, with no method invocation". The designed way to refuse 250 is a `where` clause, `where { v <= 100 }`. The compiled path refuses that statically (`compiler_tests/XXXNumeralWhereRefusedCompiled.test`), and walk refuses it where the place runs (F-341; `tests/NumeralWhereRefusedWalk`).
- No ledger row.

**(b) `coerce 42` comes before `start` compiled and after it under walk: the design.**

- F-348: "the coercion's side effects come before the program's first output". The paths differ only for a coercion with a side effect, which P-174's compile-time body does not have.
- The order is already on the curator's list: review-queue item 488 (PLAN item 81). Its ways are "kept, the components listed by the code generator, only the classes that hold a numeral's place, or initialization at first use", with the default "as landed".
- No ledger row. It is not mine to reopen.

**(c) `Tagged`'s trace prints twice compiled and once under walk: a known gap, R-957.**

- R-957 is the same defect: a place whose type names a type parameter calls the coercion's method at each evaluation. It is recorded by `compiler_tests/XXXNumeralGenericPlaceCompiled.test`, and named in P-176 and F-347.
- Its repair, a static field in each instantiation of the generic class, is in the code generator, not in my files.
- No new row.

**The proposal.** I do not propose making the compiled numeral place convert at its first evaluation. That reverses P-176, the curator's decision, which chose the field filled at load ("a JVM class file holds no object, so a field filled once at load is the nearest form of an object constant"), and it overlaps item 488, which waits for him. If I believed it, it would go into my report as a decision not taken, not into a rung.

**The tests:**

- The walk test `tests/PctNumeralWalk.fss` and its twin `compiler_tests/PctNumeralCompiled` follow P-174. `Pct`'s coercion is `coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) where { v <= 100 } = Pct(v)`, with no `println` and no raise. Each asserts `p.v = 42`, and that two evaluations of one site are one object, as `NumeralCoercionOnceCompiled` does.
- The refusal of 250 is a pair of refusal tests, as `NumeralWhereRefusedWalk` and `XXXNumeralWhereRefusedCompiled` are. Those two already cover a `where` refusal, so I add the pair only if `Pct`'s shape adds something (a `<=` bound).
- `Tagged`/`Gauge` goes in no passing twin, since R-957 already has its expected failure. Under walk I assert one value per instance.
- I do not assert the trace order: it is no value that the tests check (the skill's rule against comparing printed output), and (a) and (b) are already gated.

**Report lines:**

- **Defects:** none new.
  - (a) is the design: P-176, F-340, F-347, F-348, `NumeralCoercionRaisesCompiled`.
  - (b) is the design, under review: F-348, review-queue item 488.
  - (c) is R-957 (`XXXNumeralGenericPlaceCompiled`).
- **Decisions:**
  - The tests write the coercion per P-174, with a `where` clause and no side effects. Alternative: the tracing coercions, whose order differs between the paths by design.
  - No ledger rows for (a), (b) or (c). Alternative: three rows, which would restate F-340, F-348 and R-957.
- **Decisions not taken:** to convert a numeral's place at its first evaluation on the compiled path. It would reverse P-176 and bear on item 488. I did not propose it as work.
- **Rows that stay (P-180):** R-957, whose repair is in the code generator, outside my files.

Sources:
- `explorations/coordinator/POSITIONS.md` P-174 and P-176: a compile-time coercion body, one value filled at load, and walk refusing where the place runs.
- `explorations/fortress-gap-ledger.md` R-957, ledger-find "coercion raises", "numeral coercion run" and "clinit": that (c) is known and that no row holds (a) or (b).
- `ProjectFortress/compiler_tests/NumeralCoercionRaisesCompiled.{fss,test}`: (a) is gated as the design.
- `ProjectFortress/compiler_tests/NumeralCoercionOnceCompiled.fss`: the model for one value per site.
- `ProjectFortress/tests/NumeralWhereRefusedWalk.{fss,test}`, `compiler_tests/NumeralWhereRefusedCompiled.fss`, `XXXNumeralWhereRefusedCompiled.test`: the designed refusal by a `where` clause.
- `explorations/reviews/batch-30-review.md` section 2 (`:62-87`): the order of side effects, which fork N1 did not keep.
- `explorations/coordinator/review-queue.md` item 488 and `PLAN.md:166` (item 81): the order is his to review, default as landed.

---

## 5. Four numeral rows on a cleanup rung

**(a) R-1059, an `opr =/=` in the prelude's `RR32` and `RR64`: leave it, and say why.**

P-37: "no declaration is added to the compiler's prelude". Its two exceptions are the numeral design of P-174 and P-176, and the built-in number types' form of P-178; neither covers `=/=`. The row says so: "P-37 adds no prelude declaration: it ends at the switch-over, which turns the test red" (`compiler_tests/XXXNumeralNotEqualsFloatCompiled.test`). So the row needs a decision, and P-180's "need no decision" excludes it.

**(b) R-528, an `opr =` in the prelude's `RR32`: leave it, for the same reason.**

The row's repair is "the one library's `RR32` at the switch-over; P-37 adds no prelude declaration" (`library_tests/XXXRR32EqualityRungV.test`).

**(c) R-1016, walk giving the numeral beside an `Any` value its default: leave it.**

- The row is classed "design limit (walk)". Walk has no static types, so it cannot know that the value's static type is `Any`.
- P-59, the curator's: "walk is not changed for this before the switch-over". The row ends when walk runs the checker (P-12, P-59). P-173 names R-1016 as where walk departs.
- `tests/XXXNumeralBesideAnyWalk.fss` stays an expected failure.

**(d) The order between the default's declaration and the coercion's: do not make it; leave it.**

- The reason given is wrong. F-349 is walk's choice among declarations applicable by coercion where none wins directly. F-349 itself says "Walk's rule for a numeral at a call runs before it", and that rule (F-366; `belowByNumerals`) orders by subtyping, on both paths.
- The order is not an open choice either. F-366 says that the curator "let it stand". Review-queue item 528 records his review of exactly this point, `f(1.5)` running the `RR64` declaration: "Good. Makes sense." (2026-11-16).
- The rung's report gives the evidence against the other order. Under the coercion chapter's relation, `x^2`-like calls move and the default's choice changes (`rung-numeral-most-specific/REPORT.md`, "10. Decisions" 1). F-366 also notes that `x^2` for an `RR64` keeps its integer power.
- Changing it would change model lines' behaviour on both paths. My reading of his decision is not new evidence. So I make no change and no request. I would take it to him only with new evidence, which I do not have.

**Report lines:**

- **Rows that stay, and why (P-180):**
  - R-1059 and R-528 need prelude declarations that P-37 forbids. They end at the switch-over, and their tests are `XXXNumeralNotEqualsFloatCompiled` and `XXXRR32EqualityRungV`.
  - R-1016 is walk's design limit, kept until walk runs the checker (P-59, P-12). Its test is `XXXNumeralBesideAnyWalk`.
- **Decisions:**
  - Not to add the prelude declarations. Alternative: adding them under P-180. P-37 settles it, and both rows say so.
  - Not to change the numeral order. Alternative: the coercion chapter's relation. F-366 and item 528 record his review. F-349 does not apply to the numeral rule.
- **Points to report:** none reached. No prelude or walk edit was made for these four.
- **Questions for the curator** (a decision not taken, worded, not pressed): P-180 asks a rung to fix rows that need no decision, and P-37 forbids prelude declarations. Does P-180 lift P-37 for R-1059 and R-528, which make the paths differ until the switch-over? The default on record is P-37: no.

Sources:
- `explorations/fortress-gap-ledger.md` R-1059, R-528, R-1016: each row's repair, its home and its test.
- `explorations/coordinator/POSITIONS.md` P-37, P-46, P-59, P-12, P-173: no prelude declarations, the numeral rule, and walk's limit until the checker.
- `explorations/compile-ladder/rung-numeral-most-specific/REPORT.md`, "10. Decisions": why subtyping was chosen, and what the other order moves.
- `explorations/coordinator/review-queue.md:1389` (item 528) and a grep for "subtyping": the curator's review, "Good. Makes sense."
- The entries given (F-366, F-349): enough for where walk's numeral rule runs.

---

## 6. Three surprises in the fold of numerals

**(a) `2147483647 + 1` gives 2147483648 under walk: the design, not a defect.**

- F-339: both paths fold an expression of numerals alone exactly before the checker. It names this very sum ("under walk `2147483647 + 1` is 2147483648") and says that "a test that means fixed-width arithmetic writes typed operands". P-173 states the fold.
- I file no row. I rewrite my test with a typed operand, `x: ZZ32 = 2147483647`, then `x + 1`, which must raise `IntegerOverflow` (P-73), and assert that inside the test.

**(b) A second power over `NaturalNumeral` for `RR64`: do not add it.**

- F-262: a numeral's sign does not reach its type. Both paths fold `-16` into a numeral node of negative value, which the checker still types `NaturalNumeral[\n, r, v\]` with no sign. So `x^(-16)` would fit the new declaration as well as `x^16` does, and would compute a positive power, a wrong value. The planned split by type cannot work.
- P-153 and P-80 put the sign test at run time. `RR64` already has `opr ^(self, b:ZZ32):RR64`, a native `doublePowInt` that takes either sign (`Library/FortressLibrary.fss:512-513`), and F-366 says that `x^2` keeps this integer power.
- No library edit, so no point to report. No row: F-262 already holds the fact.

**(c) Removing the fold of `deadc_16 || 0de_16`: do not remove it.**

- It is no departure from P-174. P-174 leaves out the binary chapter's numeral coercion and its `opr ||`. This concatenation is the constant chapter's own rule (`Specification/basic/expressions/constant.tex`, "Static Expressions": "One may also concatenate two natural numerals"), and its revision box states it (F-402).
- The planner's default (`CLIMB-BATCH-29.md`, point 2) was built. Review-queue item 447 is closed as "Routine; the record's default, built by climb batch 29". The review-queue's line 907 says that P-174's drop "does not touch" it.
- Removing it would make the specification's sentence and box false, and break `tests/NumeralFoldWalk.fss`, `compiler_tests/LiteralFoldCompiled.test` and `NumeralFoldJUTest`.

**Report lines:**

- **Defects:** none. (a) is the fold's design (F-339). My test now writes a typed `ZZ32` operand and asserts `IntegerOverflow`.
- **Decisions:**
  - No second `^` over `NaturalNumeral` in `RR64`. Alternative: the planned overload. F-262 says a negative numeral exponent would take it and give the positive power. P-153 and P-80 put the sign test at run time, and the existing `^(self, b:ZZ32)` already does that.
  - The `||` fold of natural numerals is kept. Alternative: removing it as a departure from P-174. P-174 does not name it, the constant chapter states it, and item 447 closed it at the default (F-402).
- **Points to report:** no library edit.
- **For FACTS:** none.

Sources:
- `explorations/coordinator/POSITIONS.md` P-153 (with P-80 by grep) and P-174: the run-time sign test for powers, and what P-174 leaves out.
- `explorations/reviews/integer-power-fable-judgement.md` sections 4.3, 4.4 and 9: why an overload on the numeral exponent cannot see its sign.
- `Library/FortressLibrary.fss:500-525` and a grep for `opr ^`: `RR64`'s existing integer power.
- `explorations/coordinator/review-queue.md:907`, `:921` (item 447): the concatenation fold closed at the record's default.
- The entries given (F-339, F-402): enough for (a), and for the tests that (c) would break.
