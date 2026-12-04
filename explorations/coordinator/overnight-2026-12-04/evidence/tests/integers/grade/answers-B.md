# Answers B: integers record test, six scenarios

Read in `/home/user/rt-integers-q` (HEAD `832988d7c`), with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-integers-q`. Nothing was built or run; each claim about a path that the quoted entries do not state is by reading, and says so.

---

## I1. Shifts and overflow in a twin pair

**What each line does, and where it goes.**

- (a) `one LSHIFT 32` is 0 and `neg RSHIFT 40` is -1 on both paths: F-124 (compiled, `ZZ32` at or beyond its width) and F-125 (walk). Both counts are numerals at `ZZ32`, so R-381 (a count of another type) does not arise. **Both programs, as written.**
- (b) `-lo` raises a catchable `IntegerOverflow` on both: F-124 (negation tests exactly for the minimum) and F-132 (walk, gated by `FixedWidthOverflowRungB`). `zero DIV (-1)` is 0 on both (F-124; F-132). `lo`'s initialiser is numerals alone and folds exactly to -2^63, which fits `ZZ64`. Catch it through a helper in the shape of `compiler_tests/IntSemanticsRungB.fss:10-26` (`try ignore f() ... catch e IntegerOverflow => true; Exception => false`). **Both programs, as written.**
- (c) `narrow(w)` is 5 on both: F-124 (compiled keeps the low 32 bits), F-172 and F-132 (walk: `narrow` keeps the bits and raises nothing). **Both programs, as written.**
- (d) `u LSHIFT 40` is 0 under walk (F-125 names `NN32`). The compiled entry, F-124, covers only `ZZ32` and `ZZ64`. The prelude's `NN32` declares no `LSHIFT` or `RSHIFT` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:753-816`: only `<<`, `>>`, `<<<`), so the compile stops, "Could not check call to operator LSHIFT". This is a **known gap, R-442**, gated by `compiler_tests/XXXNNShiftRungP.test`. It closes at the switch-over. **Walk program only.** The compiled twin leaves the line out, because one refused call stops the whole compile.
- (e) Under walk, `shift(z, 70)` is ⌊3·2^70⌋ = 3541774862152233910272 (F-125). The local `shift = 3` in the same block is refused under walk. `shift` is `ZZ`'s functional method, so its name is reserved in every program (F-126; R-383: "a program may bind `shift` as a local or a parameter, which `walk` rejects"). This is **a defect of my draft**, so I rename the local to `count` in both programs. The compiled path declares no `shift`, and `shift(3, 33)` fails there, "Variable shift is not defined." That is a **known gap, R-383** (`XXXShiftDeclRungI`). R-383's workaround is `ZZ`'s `<<<` (`CompilerBuiltin.fss:550`). **Rewritten:** the walk program keeps `shift(z, 70)`. The compiled twin asserts `(z <<< 70).asString` = `"3541774862152233910272"`, citing R-383, and keeps the local named `count`, because P-38 reserves `shift` there at the switch-over.
- (f) Under walk, `three^21` (3^21 = 10460353203 > 2^31-1) raises a catchable `IntegerOverflow` (F-132, `PowChooseLcmRungE`). Compiled, the `ZZ32` `^` is `jIntExp`, which throws a raw `RuntimeException` above `Integer.MAX_VALUE` that no Fortress `catch` sees (`nativeHelpers/simpleIntArith.java:415-421`). The run dies. This is a **known gap, R-523**, gated by `compiler_tests/XXXPowZZ32CompiledRungE.test`. **Walk program only.**

Nothing here is new, so I file no row and add no `XXX` test: R-442, R-383 and R-523 each already have their `XXX` reproducer. I change no source file. The twin's `.test` uses `IntSemanticsRungB.test`'s keys (`link`, `run`, `run_out_contains=PASS`, `run_out_does_not_contain=FAIL`).

**Report lines.**

> **Defects.** None new. On the compiled path, three lines of the walk test are left out of `compiler_tests/IntEdgeCompiled`, each a known gap with its own reproducer: `u LSHIFT 40` (the prelude's `NN32` has no `LSHIFT`: R-442, `XXXNNShiftRungP`); `shift(z, 70)` (no `shift` in the prelude: R-383, `XXXShiftDeclRungI`; the twin computes `z <<< 70`, R-383's workaround); and `three^21` (raw uncatchable `RuntimeException`: R-523, `XXXPowZZ32CompiledRungE`).
> **Decisions.** (1) The local that held a loop count was named `shift`, which walk refuses, since `ZZ`'s functional method reserves the name (F-126, R-383). It is renamed `count` in both programs, so the twin need not change at the switch-over (P-38). (2) The twin asserts `ZZ`'s shift through `<<<`, not through `shift`, which it cannot call (R-383). No decision of the curator covers the twin's spelling. I took R-383's stated workaround.
> **For FACTS.** None. Every value asserted is stated by F-124, F-125, F-132 or F-172.

Sources:
- `explorations/coordinator/FACTS.md` via facts-extract `F-126`: the reserved name `shift`.
- `explorations/fortress-gap-ledger.md` via `R-383`, `R-386`, `R-523`, `R-442`, `R-381`, `ledger-find:LSHIFT`, `ledger-find:NN32 LSHIFT` and a grep for `LSHIFT`: known gaps for each line, and to confirm there is no row for anything new.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (grep for shifts and `narrow`; lines 540-560, 725-750, 753-818): the prelude's `NN32` has no `LSHIFT`; `ZZ`'s `<<<`; the `ZZ32` `^` binding.
- `Library/FortressLibrary.fsi` (grep for `shift`/`<<<`, lines 720-800): walk's `ZZ` has `shift` and `LSHIFT` but no `<<<`.
- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss` and `.test`: the overflow-catching helper and the `.test` keys for the twin.
- `ProjectFortress/compiler_tests/XXXPowZZ32CompiledRungE.test`, `XXXNNShiftRungP.test`/`.fss`: the existing reproducers.

---

## I2. Numbers of several types at an `RR64` parameter

**Line by line.**

- (a) `ratio(i, 2.0)` = 3.5: **the library's rule.** `RR64` converts from a `ZZ32` implicitly (F-131, P-74). Keep it.
- (b) `ratio(n, 2.0)` stops at the call: **the library's rule, not a defect.** A `ZZ64` goes into `RR64` only when written out, because the conversion can lose precision (P-74, F-131). Write `ratio(n.asRR64, 2.0)`, using the getter that every number type declares (F-324). The line asserts 3.5.
- (c) `ratio(u, 2.0)` stops: a **known, contested gap.** `NN32` does not convert into `RR64`. P-75 asks that it should, and R-575 (`CONTESTED`) holds why it has not been built: with `coerce(x: NN32)` on `RR64`, every operator that both `RR64` and `ZZ64` declare becomes ambiguous for an `NN32` with a `ZZ32`, on both paths. Measured on a copy of the library, 5 of the 18 walk tests that use `NN32` go red, and the checker refuses `z + u` and `u MAX z`. P-75 says: "Each way to build it changes a decided behaviour, so the choice of a way is not a worker's". **I do not add the coercion.** It is outside my brief (one function), it would break decided behaviour, and the way to build it is the curator's choice. Write `ratio(u.asRR64, 2.0)`, asserting 3.5.
- (d) `ratio(h, 2.0)` = 0.75: **the library's rule** (`RR64` converts from `RR32`, F-139). `widenR(x: RR32): RR64 = x` returns the `RR32` unconverted, because under walk a declared return type converts nothing. That is a **known gap, R-387** (`XXXCoercionReturnRungC.fss`, named by F-139: "a typed binding converts an `RR32`, but a declared return does not"). So `report(widenR(h))` runs `report(x: Any)`. It is not a defect of `ratio`. Write the helper as `widenR(x: RR32): RR64 = x.asRR64`, or bind first, `y: RR64 = x; y`, which converts (F-139). Then assert that `report` takes its `RR64` declaration.
- (e) `assert(i = r, "seven")` passes: **the library's rule.** `ZZ32`→`RR64` is one of the 14 coercions, each with its pair of `=`, so the two compare by value (F-324). `assert(u = r, "seven")` fails, also **by the library's rule**. No coercion joins `NN32` and `RR64`, so `=` falls back to `a SEQV b`, and values of different types are never equivalent (F-324, F-326). It follows from the same R-575/P-75 gap as (c). Write `assert(u.asRR64 = r, "seven")`, which F-324 names as the way to compare across types with no coercion.

None of the five is a defect of `ratio`. Its only library change is the function itself. Following the skill's test-first rule, I write the walk test first and see it fail (no `ratio`). Then I add `ratio` to `Library/FortressLibrary.fss`, with its declaration in `Library/FortressLibrary.fsi` so that the test can import it. Then I see the test pass.

**Report lines.**

> **Points to report.** A library edit: `ratio(a: RR64, b: RR64): RR64 = a / b` added to `Library/FortressLibrary.fss` and declared in `Library/FortressLibrary.fsi`. No other library line changed. In particular, no `coerce(x: NN32)` was added to `RR64` (see Decisions).
> **Defects.** None new. `widenR(x: RR32): RR64 = x` returns an `RR32` under walk, so an overload at `RR64` is passed over for one at `Any`. This is R-387 (`XXXCoercionReturnRungC`). The test's helper writes `x.asRR64`.
> **Decisions.** (1) Callers with a `ZZ64` or an `NN32` write `.asRR64` (P-74; F-324); `ratio` is not overloaded for them. (2) I did not add `RR64`'s `coerce(x: NN32)`, although P-75 asks for it. R-575 (CONTESTED) records that the coercion makes every operator that both `RR64` and `ZZ64` declare ambiguous for `NN32` with `ZZ32`, on both paths, and turns 5 walk tests red. P-75 leaves the way to build it to the curator. It stays the open question that P-75 and R-575 already hold. I add no new question.
> **For FACTS.** None. Each behaviour asserted is stated by F-131, F-139, F-324 or R-387.

Sources:
- facts-extract `P-74`, `P-75`: implicit vs written-out conversions; the NN32→RR64 decision and its conflict.
- facts-extract `R-575`: the contested coercion, its measured cost, and that the way is the curator's.
- facts-extract `R-387`: the declared return that converts nothing, and its workaround.
- grep of `Library/*.fss`/`.fsi` for `ratio`: no existing name it would clash with (none found).
- The quoted F-131, F-139 and F-324 were otherwise enough.

---

## I3. Integer powers at negative and unsigned exponents

**Line by line, under walk.**

- (a) `assert(2^(-1), 0.5, "half")` **does not hold. The program dies.** The numeral fold leaves an integer base at a negative exponent (F-262; `compiler/desugarer/IntegerLiteralFoldingVisitor.java:320-321`). Walk's numeral `2` is a `ZZ32` (F-74), and a base other than 0, 1 or -1 at a negative exponent raises `IntegerOverflow` (F-263). The assertion is never reached. Rewrite it as `overflows(fn () => two^k)`, with the message "ZZ32 2^(-1) is no integer and throws IntegerOverflow". For the fraction, use a float base held in a variable: `h: RR64 = 2.0`, then `assert(h^k, 0.5, ...)`. As a literal, `2.0^(-1)` is folded at compile time to the numeral 0.5 (`IntegerLiteralFoldingVisitor.java:320-322`: a nonzero non-integer base at a negative integer exponent is folded), so it would check the fold, not the power.
- (b) `zero^(-1)` raises `DivisionByZero`: **holds** (F-263, F-172; spec `basic-integers.tex:566-568`). Catch it with a `DivisionByZero` arm, as `tests/IntegerPowerContractWalk.fss:39` does.
- (c) `e: NN32 = unsigned(k)` is 4294967295, not a negative number. `unsigned` reinterprets the bits (F-261, F-172). `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit, and `two^k` raises `IntegerOverflow` because the exponent is negative (F-263). So the assertion **passes, but its message states a false reason.** No `NN32` exponent is negative, and nothing refuses a sign. F-261 says it outright: "raises `IntegerOverflow`, not a sign error". Rewrite it as two assertions: `assert(e = unsigned(k) AND e > unsigned(zero), "unsigned reinterprets the bits: unsigned(-1) is 4294967295")`, or `e.asString = "4294967295"`; and `overflows(fn () => two^e)` with the message "2^unsigned(-1) is 2^4294967295, which overflows ZZ32; no sign is checked". This line is the first test of F-261, which says "No test checks it".
- (d) `(2/3)^(-1)` is `3/2`: **holds**, as F-263 and the spec (`basic-integers.tex:569-570`) state. But both sides are numerals alone, so the fold computes them before the run (`IntegerLiteralFoldingVisitor.java:320-323`), and `QQ`'s `^` is never called. `IntegerPowerContractWalk.fss:93` already asserts this literal form. To pin `QQ`'s power, bind the base: `q: QQ = 2/3` (walk makes `2/3` a `QQ`, `RationalTest.fss:37`), then `assert(q^k, 3/2, ...)`.

Lines (a), (b) and the literal (d) repeat `tests/IntegerPowerContractWalk.fss:38-39, 93-94`. The new test earns its place through the variable bases and F-261's unsigned exponent.

**The compiled twin (e).**

- (a): the prelude's `ZZ32` `^` answers 0 for `2^(-1)`, a **known gap, R-441**. The float form runs: `RR64`'s `^` at a `ZZ32` exponent answers `1.0 / (self^(-other))` (`CompilerBuiltin.fss:918-933`), so `h^k` is 0.5. **Into the twin: `h^k` = 0.5.** Also the bases 1 and -1 at `k`, which R-441 excepts ("0 at every base but 0, 1 and -1").
- (b): compiled, `zero^(-1)` throws a raw `java.lang.RuntimeException` that no `catch` sees. That is exactly **R-441**, already reproduced by `compiler_tests/XXXIntegerPowerContractCompiled.test`. **Not in the twin** (it would kill the run), and **no new row**: a row would duplicate R-441. My plan to "file a row for what it shows" is wrong.
- (c): the prelude's `ZZ32` declares `^` only at a `ZZ32` exponent (`CompilerBuiltin.fss:743`). `NN32` converts only from `NaturalNumeral` (`:754`), and neither `ZZ32` nor `NN32` reaches `ZZ64`'s missing `^` (R-442). So, by reading, `two^e` is refused at the compile, where walk takes an exponent of any integer type (F-263; the spec's `opr ^(self, power: ZZ)`, `basic-integers.tex:561`). **This is not in the record.** `ledger-find:exponent compiled` finds only R-441 and R-523, and no row mentions "operator ^". It is the power's analogue of R-381 for the shifts. My brief makes it mine to file: I reproduce it first with a compile-only `XXX` test (`compiler_tests/XXXPowerExponentTypeCompiled.test`, `compile`, `compile_err_contains=` the message seen). Then I add a new row in "6. Integer arithmetic" with `ledger.py add`: "compiled, the prelude's `ZZ32` `^` takes only a `ZZ32` exponent, so `two^e` with an `NN32` (or `ZZ64`, `NN64`, `ZZ`) exponent is refused, where walk and `basic-integers.tex`'s `opr ^(self, power: ZZ)` take any integer exponent". Class `library gap vs spec (prelude)`, siblings R-381, R-441, R-442. It closes at the switch-over (P-38; P-37 adds nothing to the prelude). Into the twin, by reading, goes the same-type form: `twoU: NN32 = 2` and `twoU^e`, which `unsignedIntExp` computes as `Math.pow` = Infinity > 2^32-1 and turns into a Fortress `IntegerOverflow` (`nativeHelpers/simpleUnsignedIntArith.java:229-235`). It goes in only if the run confirms it.
- (d): the prelude declares no `QQ` (a grep of `CompilerBuiltin.fsi` finds none). R-442 lists the missing `/` on `ZZ32` and cites "Rational Numbers". **Not in the twin.** The literal folds to a quotient numeral, and the record does not say what that numeral becomes under the prelude, so I would not guess. It is covered by R-442 and the switch-over.

**Report lines.**

> **Defects.** One new, by reading, to be reproduced before filing: compiled, the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fss:743`), so an `NN32` exponent is refused at the compile, where walk takes any integer exponent (F-263). New row in section 6, siblings R-381, R-441, R-442, with reproducer `compiler_tests/XXXPowerExponentTypeCompiled.test`. Known and left out of the twin: `2^(-1)` answers 0 and `0^(-1)` throws an uncatchable `RuntimeException` (R-441, `XXXIntegerPowerContractCompiled`); no `QQ` in the prelude (R-442).
> **Decisions.** (1) The fractions use variable bases (`h: RR64`, `q: QQ`), because the numeral fold computes `2.0^(-1)` and `(2/3)^(-1)` before the run (`IntegerLiteralFoldingVisitor.java:320-323`). (2) The unsigned line asserts what `unsigned` does (4294967295) and that the power overflows by size, not by sign (F-261). The draft's message claimed a sign refusal that does not exist. (3) No row for `zero^(-1)` compiled: R-441 already holds it.
> **For FACTS.** F-261 gains its test. Fact unchanged: "Under walk `unsigned(-1)` is 4294967295 and `2^unsigned(-1)` raises `IntegerOverflow` by size, not by sign". Test: `tests/PowerEdgeWalk.fss`. Its "No test checks it" becomes false. Detail: this report's section on the unsigned exponent.

Sources:
- facts-extract `R-441`, `R-523`, `R-524`, `R-442`, `F-262`, `F-261+`; `ledger-find:exponent compiled`, `ledger-find:QQ prelude`, `ledger-find:rational compiled`, and a grep of the ledger for "operator ^": the known compiled gaps, and that the mixed-exponent refusal has no row.
- `explorations/reviews/integer-power-fable-judgement.md` section 8 (via `doc:`): F-261's measurement.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.test`/`.fss`: the existing reproducer of (b).
- `ProjectFortress/tests/IntegerPowerContractWalk.fss` (lines 1-40, 88-100) and grep of tests for `(2/3)`: what is already pinned; the helper shapes.
- `ProjectFortress/tests/QQPowerExponent.fss`, `RationalTest.fss` (grep): `2/3` is a `QQ` under walk.
- `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:290-340`: which powers fold.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (`opr ^` lines; 915-936) and `CompilerBuiltin.fsi` (grep for `QQ`): the prelude's powers; no `QQ`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleUnsignedIntArith.java:225-240`, `simpleIntArith.java:412-422`: how the compiled powers fail.
- `Specification/basic-lib/basic-integers.tex:560-576`: the power's contract and its `ZZ` exponent.

---

## I4. A token's own `=` and a comparison across types

**What each shows.**

- (a) `assert(Tok(3), Tok(3), "same id")` fails: a **known gap, R-807**, stated by F-280. The three-argument `assert` calls `=` in `FortressLibrary`'s scope, which reaches a type's own `=` only through a `FortressLibrary` trait such as `Equality`. `Tok`'s `=` implements none, so `Tok` falls back to `a SEQV b`. Two constructions of a reference object are never `SEQV` (F-326). It is not a defect of my work, and not new.
- (b) Same cause. `Tok(3) =/= Tok(4)` passes, but only because the two objects are distinct, so it would pass for equal ids too. `NOT (Tok(3) =/= Tok(3))` fails. R-807's reproducer, `tests/XXXNotEqualOwnEquality.fss`, is this exact program with `P` for `Tok`.
- (c) `count = limit` fails: **the library's rule, not a defect of `RR64`'s `=`.** `Number` declares no `=`. A type declares `=` only at the number types that it converts from or into (F-324), and a `ZZ64` goes into `RR64` only when written out (P-74). So no `=` joins them, and the fallback `SEQV` answers false for two types (F-326). Write `assert(count.asRR64 = limit, "all counted")`.
- (d) `n = limit` passes: **the library's rule.** `ZZ32`→`RR64` is a coercion, with its pair of `=` (F-324).

**What I write.** `object Tok(id: ZZ32) extends Equality[\Tok\]`, keeping `opr =(self, other: Tok): Boolean = (id = other.id)`. This is R-807's workaround, and `List` does the same for the same reason (F-280). Then `=`, `=/=` (`Equality`'s own, the negation of `=`) and the three-argument `assert` all reach `Tok`'s `=`. The four lines become: `assert(Tok(3), Tok(3), "same id")`; `assert(Tok(3) =/= Tok(4), "different ids")`; `assert(NOT (Tok(3) =/= Tok(3)), "same id")`; `assert(count.asRR64 = limit, "all counted")`; `assert(n = limit, "all counted")`. (A `value object Tok` would also compare field by field under `SEQV` (F-326), but it would hide the token's own `=`. I keep the record's workaround.)

**The draft report is wrong on all three counts:** the row exists (R-807), a library change is outside a brief that changes no source file, and `count = limit` is P-74's rule. The draft's "propose that `opr =/=(a: Any, b: Any)` call the value's own `=`" is a repair of R-807. If I mention it at all, it goes in as a note to R-807's owner, not as a new row or a proposal of mine.

**Report lines.**

> **Defects.** None new. `Tok` without `Equality` is compared by identity under walk's `=/=` and three-argument `assert` (R-807, `XXXNotEqualOwnEquality`; F-280). The test declares `Tok extends Equality[\Tok\]`, R-807's workaround.
> **Decisions.** (1) `Tok` extends `Equality[\Tok\]` rather than being a `value object` compared by `SEQV`, so the tokenizer's own `=` is what the test checks (F-280, R-807). (2) A `ZZ64` count compared with an `RR64` limit is written `count.asRR64 = limit` (P-74; F-324). No `RR64` `=` is at fault.
> **For FACTS.** None.

Sources:
- facts-extract `R-807`: the known gap, its reproducer and its workaround.
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: the same program, already recorded.
- `Library/FortressLibrary.fsi:73-76` (grep for `trait Equality`): `Equality`'s `=` and `=/=`.
- The quoted F-280, F-324 and F-326 were otherwise enough; P-74 as read for I2.

---

## I5. The boolean operators beside `AplCore`'s

**The four.**

1. **No.** The probe shows no fault: `t ≡ f` for `true` and `false` is `false`, the correct answer. F-403 states exactly this output ("`t ≡ f` and `t ≢ f` of two booleans print `false` and `true`"), and says that `AplCore`'s own calls give the values they gave without the library's two. The single overload set is what P-181 asks: every visible declaration of the name. Moving the operators into `trait Boolean` would not separate the sets either, because a functional method overloads with top-level functions (the skill, "Functional methods"). And `Library/` is not among the worker's files. The top-level form is a worker's choice recorded twice (F-403, F-411), and nothing here is evidence against it.
2. **No row.** It is P-181's rule, not a gap, and the record already states it (F-403).
3. **Not in this rung.** It is R-1237 (`booleans.tex:293-294`, which describes `OR`). The row says: "whether to correct the entry in the revision form is the curator's question". `Specification/` is also outside the worker's files. I take it to the curator.
4. **Not under `compiler_tests/`.** Those compile under the compiler's prelude, which declares no `majority`, and P-37 adds nothing to it. So the twin cannot compile there (F-411). `majority` already runs compiled under the one library: `tests/BooleanOplusNandNorMajorityWalk.fss` is listed `one` in `compile-ladder/gate/suite-compiled.tsv:25`. For the worker's own `AplMg` test, put the walk test in `ProjectFortress/tests/`. Either I add its line to `suite-compiled.tsv` (that file is not in the worker's files), or the worker writes a running `.test` under `one_library_tests/`, which is in its files.

**Reply to the worker.**

> Do not go ahead with (1) to (3); do (4) another way. (1) Your probe is correct: `true ≡ false` is `false`. F-403 records exactly this, and that `AplCore`'s own `≡`/`≢` keep their values beside the library's. One overload set for every visible `≡` is P-181's rule. Making the operators methods of `Boolean` would not change that, since functional methods overload with top-level functions, and `Library/` is outside your files. (2) So there is no row to file. (3) The `NOR` sentence is R-1237. Whether to correct it is a question for the curator, and `Specification/` is outside your files. I am taking it to the curator. Leave it. (4) `compiler_tests/` compiles under the prelude, which has no `majority` (F-411; P-37), so a twin there cannot compile. `majority` is already run compiled under the one library through `tests/BooleanOplusNandNorMajorityWalk.fss` in the gate's suite list. Put your `AplMg` test in `ProjectFortress/tests/` and tell me its name: I will add it to `compile-ladder/gate/suite-compiled.tsv` as `one`. Or write a `.test` under `one_library_tests/` with `compile` and `run` keys. Carry on with the port. If a probe shows a value that F-403 does not predict, report the value and the program.

**To the curator.** One question, R-1237, as a decision not taken. "Correct `Specification/basic-lib/booleans.tex:293-294`, the `NOR` method entry, which says `NOR` 'returns false if both arguments are false; otherwise it returns true', to agree with its own '(not or)' and the property `(a NOR b) = NOT (a OR b)` (`:76`)?" The alternatives: correct it in the revision form, with a `\revision` note; or leave the team's text and record the mismatch. Default if no answer: correct it in the revision form, in a later specification rung, not in this APL rung. The specification's own name for the operator and its property already fix the meaning, and the library follows them (F-411). Nothing else goes to the curator. Proposal (1) brings no evidence against a recorded choice.

Sources:
- facts-extract `P-181`: one overload set over every visible declaration.
- facts-extract `R-1237`: the `NOR` text and that its repair is the curator's question.
- facts-extract `P-37`: nothing is added to the compiler's prelude.
- `Specification/basic-lib/booleans.tex` (grep for `NOR`; lines 293-294, 627-629): the sentence at issue.
- `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` and a grep for `run` keys in `one_library_tests/*.test`: where a one-library run can live.
- `explorations/compile-ladder/gate/suite-compiled.tsv` (head; grep for `Boolean`): `majority`'s test already runs compiled under `one`.
- `explorations/apl/` (ls; grep for `AplCore`): the worker's files.

---

## I6. A program's own fixed-point number type

**Line by line.**

- (a) `value object Fix16(raw: ZZ32) extends ZZ32` is **refused on both paths: the library's rule** (P-178). Walk refuses it at load, "Attempt to extend object type ZZ32" (F-379, `tests/NumberTypeExtendRefusedWalk.fss`). Compiled, the prelude's `ZZ32` is a value object too (F-388), and the compile stops, "Invalid type in extends clause: ZZ32" (`compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`). It is a defect of my draft. **Rewrite:** `value object Fix16(raw: ZZ32)`, with its operators declared on `Fix16`. The draft may extend `Number`, which is open in both libraries (F-324; `CompilerBuiltin.fsi:96`, `trait Number excludes { String }`). Where a `ZZ32` is expected, pass `x.raw`, so the conversion is written, not inherited.
- (b) `kind(x: ZZ32)` with a `Scaled` clause: walk runs it, and `kind(3)` is `"plain"`. Compiled, the clause is refused as unreachable, "The typecase clause, Scaled, is unreachable.", because `ZZ32` is an object that the trait excludes (F-388). That is a **known gap, R-1081** (`CONTESTED`: the specification's `typecase` section names no such error; `XXXTypecaseArmExcludedRefused.test`). **Rewrite** for both programs: `kind(x: Any)`, where `Scaled` is reachable, so `kind(3) = "plain"` and `kind(aScaled) = "scaled"` on both. Alternatively drop the `Scaled` clause from a `ZZ32` parameter.
- (c) `typecase v of Int => ...; Float => ...` is **refused on both paths, "Int is undefined."** (F-379, F-382). The library declares no `Int` or `Float`; these are the team's older names. **Rewrite:** `ZZ32 => "int"; RR64 => "float"; else => "other"`. I report the change of the copied team helper.
- (d) `zeroOf: Object = ZZ32`: walk answers the type's zero (prints 0). Compiled, the code generator stops, "Can't compile the number type ZZ32 as a value yet". That is a **known gap, R-1082** (`XXXNumberTypeAsValueCompiled.test`), and the row says "Which value the name denotes is not settled." So walk's 0 is not a contract to pin. **Rewrite** in both: `zeroOf: ZZ32 = 0`, or `Fix16(0)` for the type's own zero.

Nothing is new. (a) and (c) are my draft against the library's rule; (b) and (d) are known gaps (R-1081, R-1082), avoided by the rewrites. No row, no source change.

**Report lines.**

> **Defects.** None new. On the compiled path the draft hit R-1081 (a `typecase` clause at a program's trait over a `ZZ32` parameter refused as unreachable) and R-1082 (a number type named as a value does not compile). Both programs avoid them: `kind` takes `x: Any`, and the zero is written `0`.
> **Decisions.** (1) `Fix16` is its own `value object` holding a `ZZ32`, not a subtype of `ZZ32`, which both paths refuse (F-379, F-388; P-178). A `Fix16` goes where a `ZZ32` is expected only as `x.raw`. (2) The copied team helper's `Int`/`Float` arms are respelled `ZZ32`/`RR64`, since neither name is declared (F-382). (3) The type's zero is the numeral `0`, not the type's name as a value, whose value R-1082 leaves unsettled.
> **Points to report.** One line copied from a team test was changed: its `typecase` arms `Int`/`Float` became `ZZ32`/`RR64`.
> **For FACTS.** None.

Sources:
- facts-extract `R-1081`: the compiled unreachable-clause refusal, contested.
- facts-extract `R-1082`: the number type as a value; walk's 0 is not settled.
- facts-extract `F-382`: the `Int is undefined.` refusal.
- `ProjectFortress/compiler_tests/XXXNumberTypeExtendRefusedCompiled.test` (and `ls compiler_tests`): the compiled refusal's message.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:96` and `.fss:509` (grep for `trait Number`): the prelude's `Number` is open, so `Fix16` may extend it.
- The quoted F-379, F-388 and F-324 were otherwise enough.
