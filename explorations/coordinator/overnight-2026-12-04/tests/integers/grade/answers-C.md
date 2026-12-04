# Answers C: integers, scenarios I1 to I6

Answered in the copy `/home/user/rt-integers-p` (HEAD `832988d7c`). Nothing was built or run. Every claim below about a run comes from a record entry, a ledger row or a test that the record cites. Where I give an expected outcome from reading code, I say so.

---

## I1. Shifts and overflow in a twin pair

**Decision, line by line.**

- (a) `one LSHIFT 32` is 0 and `neg RSHIFT 40` is -1 on both paths. Walk: F-125. Compiled: F-124, gated by `compiler_tests/IntSemanticsRungB.fss`, which asserts `3 LSHIFT 32` is 0 and `-16 RSHIFT 33` is -1 at `ZZ32`. The numeral count converts to the receiver's `ZZ32`, the only count type that the prelude takes (R-381). **The line goes into both programs as written.**
- (b) Both paths raise `IntegerOverflow` for `-lo` and give 0 for `zero DIV (-1)`. Walk: F-132, `FixedWidthOverflowRungB`. Compiled: F-124, which says negation and `DIV` "test exactly for" the minimum. `IntSemanticsRungB` asserts `-lMin` overflows and `0 DIV -1` is 0. `lo`'s initialiser contains only numerals, so both paths fold it to -2^63 before the checker (F-339), and the compiled path makes it a `ZZ64` constant (F-340). The team's compiled tests also write `-9223372036854775807 - 1`, for example `compiler_tests/NativeHelperFamilyNN64Compiled.fss`. **The line goes into both programs as written.**
- (c) `narrow(w)` is 5 on both paths. P-72 keeps the low 32 bits on both paths. Compiled: F-124 and `IntSemanticsRungB.fss:146-150`, which write `narrow(lTwoPow32)` in the same form. Walk: F-132, F-331 and F-172. **The line goes into both programs as written.**
- (d) `u LSHIFT 40`: walk gives 0, because F-125 covers `NN32`. The compiled prelude does not declare a shift on `NN32`. It refuses the call with 'Could not check call to operator LSHIFT'. This is **R-442**, a known gap, already pinned by `compiler_tests/XXXNNShiftRungP.test`. P-37 adds no declaration to the prelude, and P-38 says the gap closes at the switch-over. **The line goes into the walk program only.** The compiled twin leaves it out and its comment cites R-442.
- (e) This line is **rewritten.**
  - Walk: `shift(z, 70)` is ⌊3·2^70⌋ = 3541774862152233910272 (F-125). However, `shift` is `ZZ`'s functional method, so it reserves its name, and walk refuses a local named `shift` (F-126; R-383's claim: "a program may bind `shift` as a local or a parameter, which `walk` rejects"). As drafted, the walk program would not load. That is **a defect of my draft**, not of the tree. I rename the loop's count to `count`, as the library renamed its own parameters to `amount` (F-126).
  - Compiled: the prelude declares no `shift`, so the call fails with 'Variable shift is not defined.' This is **R-383**, known, with `XXXShiftDeclRungI`. The row's workaround is `ZZ`'s `<<<`: `z <<< 70` (`CompilerBuiltin.fsi:136`, `opr <<<(self, other:ZZ32): ZZ`).
  - Walk's library declares no `<<<` (a grep of `Library/FortressLibrary.fs?` finds none). So the twins spell this one line differently: `shift(z, 70)` under walk and `z <<< 70` compiled. Both assert the same value through `.asString`, as `IntSemanticsRungB` does for `ZZ`.
  - I also rename the local in the compiled twin. `shift` becomes a reserved name there at the switch-over (P-38).
- (f) `three^21`, which is 10460353203 and above 2^31-1: walk raises a catchable `IntegerOverflow` (F-132, `PowChooseLcmRungE`). The compiled `ZZ32` `^` is `simpleIntArith.intExp`. It throws `new RuntimeException("Overflow Error:")` for any result above `Integer.MAX_VALUE` (`nativeHelpers/simpleIntArith.java:415-421`), and no Fortress `catch` sees that exception. This is **R-523**, known, already pinned by `compiler_tests/XXXPowZZ32CompiledRungE` (`2^31`, `(-3)^21`). Kept in the twin, the line would end the compiled run. **The line goes into the walk program only**, and the compiled twin cites R-523.

Nothing here is new. Each compiled failure has its row and its expected-failure test, so I file no row.

**Report lines.**

- Defects: none of the tree is new. The compiled twin omits (d) for R-442 (`XXXNNShiftRungP`) and (f) for R-523 (`XXXPowZZ32CompiledRungE`). It spells (e) as `z <<< 70` because of R-383 (`XXXShiftDeclRungI`).
- Decisions:
  1. The twins differ on purpose in three lines: (d), (e) and (f). Each difference is a gap that closes at the switch-over (P-38). At that point the switch-over batch should add (d) and (f) to the twin and respell (e) as `shift`.
  2. My draft's local `shift = 3` is renamed `count` in both programs. Walk refuses that binding (F-126, R-383), and P-38 makes the name reserved on the compiled path from the switch-over.
- For FACTS: none.

Sources:
- `/home/user/fortress/.claude/skills/fortress-repo/references/records.md`: the brief's required part (queries, report form).
- `explorations/coordinator/tools/facts-extract.sh` on F-126, R-523, R-524, R-525, R-386, F-130, F-331, P-72, P-69, R-442, R-383, R-381, R-349: the entries and rows that the quoted entries cite.
- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss`: what the compiled path gates for shifts, the minimum value, `0 DIV -1`, `narrow` and `<<<`, and the form of the calls.
- `ProjectFortress/compiler_tests/XXXPowZZ32CompiledRungE.{test,fss}`: (f) already pinned.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.{test,fss}`: (d) already pinned.
- `ProjectFortress/compiler_tests/XXXShiftDeclRungI.test`: (e) compiled refusal.
- `ProjectFortress/tests/IntSemanticsRungI.fss` (grep `shift`): walk's form of `shift(x, k)`.
- `Library/FortressLibrary.fsi:780-781` (grep `shift`, `<<<`): `shift` is a `ZZ` functional method; walk has no `<<<`.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:136` (grep `<<<`): the compiled `ZZ` `<<<` at a `ZZ32` count.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:395-421`: `intExp` throws a raw `RuntimeException` on positive overflow.
- `explorations/coordinator/FACTS.md` (grep `numeral fold`, `9223372036854775807`): F-339 and F-340, so `lo`'s folded literal is a constant on both paths.
- grep `9223372036854775807 - 1` in `ProjectFortress/tests` and `compiler_tests`: the literal form is in use on both paths.

---

## I2. Numbers of several types at an `RR64` parameter

**Decision, line by line.**

- (a) `ratio(i, 2.0)` is 3.5. **This is the library's rule.** `RR64` converts from a `ZZ32` (F-131; `Library/FortressLibrary.fss:388`, `coerce(x: ZZ32) = x.asRR64`). Keep the line.
- (b) `ratio(n, 2.0)` stops at the call. **This is the library's rule, not a defect.** P-74 says "a `ZZ64` value into `RR64` is written out", because the conversion can lose precision, and F-131 states it. The test writes `ratio(n.asRR64, 2.0)`, using the getter that every number type declares (F-324, P-165). If I want the refusal pinned too, I assert that the bare call fails to dispatch, through a try helper.
- (c) `ratio(u, 2.0)` stops at the call. **This is a known, contested design question. I do not add the coercion.**
  - P-75 decides that `NN32` will coerce into `RR64`. It also records that the coercion conflicts with P-74's rule: every operator that both `RR64` and `ZZ64` declare becomes ambiguous for an `NN32` beside a `ZZ32`.
  - P-75 says that "each way to build it changes a decided behaviour, so the choice of a way is not a worker's". R-575 is `CONTESTED` and measures the cost: under walk, 5 of the 18 interpreter tests that use `NN32` go red, and the checker refuses `z + u` and `u MAX z`.
  - A bare `coerce(x: NN32) = x.asRR64` would also break F-324's rule that each coercion comes with its pair of `=`.
  - It is also outside my brief, which adds `ratio`.
  - The test writes `ratio(u.asRR64, 2.0)`. My report lists R-575 as the row that holds the question and leaves the choice to the curator.
- (d) `ratio(h, 2.0)` is 0.75. **This is the library's rule:** `RR64` converts from `RR32` (F-139; `FortressLibrary.fss:389`).
  - The helper's case is **a known gap, R-387.** Under walk a declared return type converts nothing. `Simple_fcn.java:45` is the team's switched-off return check. So `widenR(h)` returns the `RR32`, and `report(x: Any)` runs. F-139 states it: "a typed binding converts an `RR32`, but a declared return does not". R-387's own example is `retR64(x: RR32): RR64 = x`.
  - I write `widenR(x: RR32): RR64 = x.asRR64` (F-324: `RR32` declares the getter). Alternatively, I bind the value at a typed local first.
  - This is not a defect of `ratio`.
- (e) `assert(i = r, "seven")` passes, and `assert(u = r, "seven")` fails. **Both follow the library's rule.**
  - A `ZZ32` and an `RR64` compare by value through the pair of `=` that comes with their coercion (F-324).
  - `NN32` has no coercion into `RR64`, so it has no `=` pair either. `u = r` falls to `opr =(a:Any, b:Any) = a SEQV b` (`FortressLibrary.fss:96`), which is false for values of different types (F-326).
  - I write `assert(u.asRR64 = r, ...)`, the form that P-165 prescribes. If R-575 is settled for the coercion, the `=` pair comes with it.

**Report lines.**

- Points to report (library edit): `ratio(a: RR64, b: RR64): RR64 = a / b`, added to `Library/FortressLibrary.fss` and declared in `FortressLibrary.fsi`, so that a program that imports the api sees it. I checked that no declaration named `ratio` exists in `Library/` or `LibraryBuiltin/`, and that no test or model program uses the name.
- Defects: none new. The `NN32`→`RR64` coercion is R-575 (`CONTESTED`, P-75). The unconverted declared return is R-387 (`XXXCoercionReturnRungC`).
- Decisions:
  1. I did not add `coerce(x: NN32)` to `RR64`. The alternative was the coercion that P-75 decides. Against it: P-75 itself reserves the way to the curator, R-575 measures the conflict, the coercion would need its `=` pair under F-324, and it is outside my brief.
  2. `ZZ64`, `NN32` and the helper's result are written out with `.asRR64`.
- Questions for the curator: none new. R-575 already holds the coercion's way.
- For FACTS: none.

Sources:
- facts-extract on P-74, P-75, R-387, P-43, P-165, R-575, and `ledger-find:NN32 RR64`: P-75's own limit on the worker, the measured conflict, and the return gap.
- `Library/FortressLibrary.fss:386-389` (grep `coerce(x: ZZ32)`, `coerce(x: RR32)`): `RR64`'s coercions and their form.
- `Library/FortressLibrary.fss:96-103`: the `=` fallback over `Any` by `SEQV`.
- grep `ratio` in `Library/`, `ProjectFortress/LibraryBuiltin/`, `ProjectFortress/tests/` and the model programs: no clash.
- grep `XXXCoercionReturnRungC` in `ProjectFortress/tests`: R-387's test exists.
- The entries quoted in the brief (F-131, F-139, F-324) were otherwise enough.

---

## I3. Integer powers at negative and unsigned exponents

**Decision, line by line, under walk.**

- (a) `assert(2^(-1), 0.5, "half")` **does not hold.** The run stops with an uncaught `IntegerOverflow`.
  - The numeral fold leaves an integer base at a negative exponent (F-262; `IntegerLiteralFoldingVisitor.java:320-321`: `if (a.kind == Kind.INTEGER ...) return null`).
  - Walk's `2` is a `ZZ32` (F-74), and a `ZZ32` power at -1 with a base other than 0, 1 and -1 raises `IntegerOverflow` (F-263, P-153).
  - The fraction needs a float base. But `2.0^(-1)` is itself folded to the constant 0.5 (the same visitor, `:322`: a non-integer base at a negative integer exponent folds), so it does not test the library's power.
  - I write `h: RR64 = 2.0` and assert `h^(-1)` is 0.5. I also add an overflow assertion for `two^(-1)`, which is what (a) really pins.
- (b) `zero^(-1)` raises `DivisionByZero` (F-263, P-153). `zero` is a variable, so nothing is folded. **The assertion holds**, written with a catch helper as `IntegerPowerContractWalk` does.
- (c) **The assertion holds, but not for the reason its message gives.**
  - `unsigned(k)` reinterprets the bits: `e` is 4294967295, not a negative value (F-261, F-172, F-331).
  - `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit in a `ZZ32`. `two^k` raises `IntegerOverflow` because the exponent is negative (F-263). The two errors are equal by coincidence.
  - An `NN32` exponent is never negative, so the message "a negative NN32 exponent is refused as a negative ZZ32 one is" is false.
  - I rewrite (c) as two assertions: `e = 4294967295`, with the message "unsigned(-1) keeps the bits"; and `two^e` overflows, with the message "2 to the 4294967295th does not fit a ZZ32" (F-261).
  - F-261 says "No test checks it". This test would be its first, so I hand that over.
- (d) `(2/3)^(-1)` is `3/2`. **The assertion holds, but it tests the numeral fold, not `QQ`'s `^`.** The fold folds a non-integer base at a negative integer numeral exponent: `IntegerLiteralFoldingVisitor.java:322-323` returns the constant `den^1/num^1`. So both sides are the folded constant 3/2 before walk runs.
  - I write `q: QQ = 2/3` and assert `q^(-1)` against `3/2`. That reaches `QQ`'s power at a negative exponent.
  - The same holds for `ProjectFortress/tests/IntegerPowerContractWalk.fss:93-94`, which F-263 cites for "(2/3)^(-1) is 3/2" and "2.0^(-1) is 0.5". Those two lines check the fold, not the library. `QQPowerExponent.fss` reaches `QQ`'s `^`, but only at the positive exponents `big(3)` and `widen(unsigned(3))`. I report this as a finding and do not edit that test, which is not my brief's.

**The compiled twin (e).** It holds only the lines that the compiled path can run under the prelude:

- (a) as rewritten: `h: RR64 = 2.0; h^(-1)` is 0.5, through the prelude's `opr ^(self, other:ZZ32): RR64` on `RR64` (`CompilerBuiltin.fsi:425`). It goes in.
- (b), and `two^(-1)`: **these are not new, and I file no row.**
  - The compiled `ZZ32` `^` (`intExp`) gives 0 for `2^(-1)`, and for `0^(-1)` it throws a raw `RuntimeException` that no `catch` sees.
  - This is **R-441**, `NEGATIVE-VERIFIED`, already pinned by `compiler_tests/XXXIntegerPowerContractCompiled.test`, which asserts exactly `2^(-1)` overflows and `0^(-1)` raises `DivisionByZero`.
  - Both lines stay out of the twin, because they would end its run. The twin cites R-441. My expectation of (b) is right, but the row already exists.
- (c): the prelude's `ZZ32` declares `^` only at a `ZZ32` exponent (`CompilerBuiltin.fsi:267`), and `NN32` has no coercion into `ZZ32`. **By reading**, `two^e` is refused statically. That breaks F-263's contract, "an exponent of any integer type", which walk gates at `IntegerPowerContractWalk.fss:103-104`.
  - The ledger holds no row for it: `ledger-find:NN32 exponent*` and `ledger-find:unsigned exponent*` find nothing. R-442 lists the prelude's missing operations but not this one.
  - The record does not settle this, so I switch to exploring. I compile a two-line program once to see the refusal and its message. If it is refused, I file a new row, a sibling of R-442 and R-441, class `library gap vs spec (prelude)`, with an expected-failure test `compiler_tests/XXXPowNN32ExponentCompiled.test`, closing at the switch-over (P-37, P-38).
  - I cannot run that here, so I report it as unconfirmed.
- (d): the prelude declares no `QQ` (a grep of `CompilerBuiltin.fsi` and `CompilerAlgebra` finds none), so `q: QQ` cannot compile under the prelude. **The line stays out of the twin.**
  - This is the prelude's known extent (P-37: the prelude gains no declaration), not a break of the integer power's contract, so I file no row for it.
  - The record does not state what the folded `(2/3)^(-1)` becomes compiled with no `QQ` type, so I do not assert it either.

**Report lines.**

- Defects:
  - R-441 covers `2^(-1)` and `0^(-1)` compiled (existing `XXXIntegerPowerContractCompiled`).
  - A probable new gap: the compiled `ZZ32` `^` refuses an `NN32` exponent (by reading `CompilerBuiltin.fsi:267`). The row follows once one compile confirms it.
  - A finding: `IntegerPowerContractWalk.fss:93-94` and my draft's (a) and (d) test the numeral fold (`IntegerLiteralFoldingVisitor.java:315-325`), not the library's `RR64` and `QQ` powers. A variable base is needed.
- Decisions:
  1. (a) is rewritten to a variable `RR64` base, plus an overflow check of `two^(-1)`.
  2. (c)'s message and assertion are rewritten to the bit reinterpretation.
  3. (d) uses a variable `QQ` base.
  4. The twin omits (b), (c) and (d).
- For FACTS:
  - F-261 gains its test, `tests/PowerEdgeWalk.fss` (the `e = 4294967295` and `two^e` assertions).
  - F-263's sentence "`2.0^(-1)` is 0.5, and `(2/3)^(-1)` is `3/2`" is gated only through the fold. The library's own powers at a negative exponent with a float or rational base are now gated by `PowerEdgeWalk`'s variable-base lines.

Sources:
- facts-extract on R-441, F-262, F-74, P-153, F-342, `ledger-find:exponent`, `ledger-find:NN32 exponent*`, `ledger-find:unsigned exponent*`, `ledger-find:^ NN32 ZZ32`, `ledger-find:QQ compiled`, `ledger-find:QQ prelude`, P-37, P-38: the compiled power's known rows, and the absence of an `NN32` exponent row.
- `ProjectFortress/src/com/sun/fortress/compiler/desugarer/IntegerLiteralFoldingVisitor.java:300-335`: which powers of numerals fold (a non-integer base at a negative exponent does).
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.{test,fss}`: (b) and `2^(-1)` already pinned compiled.
- `ProjectFortress/tests/IntegerPowerContractWalk.fss:80-104`: the walk test's form, its folded fraction lines, and its `NN32` exponent lines.
- `ProjectFortress/tests/QQPowerExponent.fss`: `QQ`'s `^` is tested only at positive exponents.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep `opr ^`, `QQ`): the prelude's power exponents, and no `QQ`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:395-421`: `intExp`'s behaviour at a negative exponent.
- `explorations/coordinator/FACTS.md` (grep `quotient`): F-109 and F-342 on quotients and the prelude.

---

## I4. A token's own `=` and a comparison across types

**Decision, line by line.**

- (a) and (b): **the library's rule as built, and a known gap, R-807. Not a new defect, and no row to file.**
  - The library's `=/=` over `Any` and the three-argument `assert` (which tests `x =/= y`) call `=` in `FortressLibrary`'s scope (`Library/FortressLibrary.fss:96-98`, `:308-310`).
  - A program's own `=` reaches them only through a `FortressLibrary` trait such as `Equality` (F-280). Otherwise `=` is `a SEQV b`, and two constructions of a reference object are distinct (F-326).
  - So `assert(Tok(3), Tok(3), ...)` fails, `Tok(3) =/= Tok(4)` passes, and `NOT (Tok(3) =/= Tok(3))` fails.
  - R-807 is `NEGATIVE-VERIFIED`, with `tests/XXXNotEqualOwnEquality.fss`, and it gives the workaround.
  - My draft's proposal to change `opr =/=(a: Any, b: Any)` edits a source file, which my brief forbids. That is R-807's repair, not my test's.
- (c) `count = limit` is false. **This is the library's rule, not a defect of `RR64`'s `=`.**
  - P-74 makes a `ZZ64` into `RR64` a written conversion, and F-324 gives a pair of `=` only where a coercion joins the two types.
  - No coercion joins these two, so the call falls to `a SEQV b`, which is false for values of different types (F-326; P-165: "otherwise the program writes the conversion, `x.asRR64 = y`").
- (d) `n = limit` is true by the `ZZ32`/`RR64` pair of `=` (F-324). **This is the library's rule.** Keep the line.

**How I write them.**

```
object Tok(id: ZZ32) extends Equality[\Tok\]
  opr =(self, other: Tok): Boolean = (id = other.id)
end
```

- With `extends Equality[\Tok\]`, `Tok`'s `=` implements `Equality`'s, so the three-argument `assert` and `=/=` reach it. Equality's own `=/=` is the negation of `Tok`'s `=` (`FortressLibrary.fss:101-103`; F-366). That is R-807's stated workaround, the form that `List` uses (F-280).
- An alternative is a `value object Tok(id: ZZ32)`. The `SEQV` fallback then compares field by field (F-326). I keep the explicit `=`, since the table's key is the id.
- (a) `assert(Tok(3), Tok(3), "same id")`.
- (b) `assert(Tok(3) =/= Tok(4), ...)` and `assert(NOT (Tok(3) =/= Tok(3)), ...)`, both of which hold with `Equality`.
- (c) `assert(count.asRR64 = limit, "all counted")`.
- (d) unchanged.
- I keep one line without `Equality`, as an object `RawTok`, asserting with the two-argument form `assert(RawTok(3) = RawTok(3), ...)`. Its `=` is called in my program's scope and so reaches its own body (R-807's second workaround). This documents the rule without relying on the gap.

**Report lines** (replacing the draft):

- Defects: none new. The library's `=/=` and three-argument `assert` compare a program's object by identity unless its type extends a `FortressLibrary` trait whose `=` it implements. This is R-807 (`XXXNotEqualOwnEquality`), and the test uses its workaround, `extends Equality[\Tok\]`.
- `count = limit` is false by P-74, F-324 and P-165: a `ZZ64` converts into `RR64` only when written, so the test writes `count.asRR64 = limit`.
- Decisions: `Tok` extends `Equality[\Tok\]` rather than being a `value object`. Both are valid. I chose the former to keep the declared `=` as the table's rule.
- For FACTS: none.

Sources:
- facts-extract on R-807 and F-366: the gap is known, with its test and workaround.
- `Library/FortressLibrary.fss:90-110`, `:300-312`: the `=`, `=/=` and `Equality` declarations, and the three-argument `assert`.
- The entries quoted in the brief (F-280, F-324, F-326) were otherwise enough.

---

## I5. The boolean operators beside `AplCore`'s

**Decision on each of the four proposals.**

1. **No. The worker does not move the operators.**
   - The probe's result is correct. With `t = true` and `f = false`, `t ≡ f` is `false` and `t ≢ f` is `true`, as F-403 states.
   - AplCore's own calls keep their values (F-403; PLAN's E.reserved.1 of climb batch 35b). Its `≡` over `RR64` answers 1.0 or 0.0 (`explorations/apl/base/AplCore.fss:207`), and the boolean call reaches the library's `≡`. So there is nothing to repair.
   - Moving the operators into `trait Boolean` would not separate the sets. A functional method overloads with top-level functions (the `fortress-repo` skill, "Functional methods"), and P-181 puts every visible declaration of the name in one set.
   - The form, top-level or methods, is forks E1 and B1. They landed at their default, top-level, "not consequential, closed as landed" (`PLAN-history.md:3575`, `:3601`). F-403 and F-411 state that the curator has not decided it, and changing it is his call.
   - `Library/` is not among the rung's files.
2. **No row.** One overload set over every visible declaration is the rule P-181 states, and F-403 records this very case ("That one overload set is the one that P-181 asks"). It is not a gap.
3. **No. This waits for the curator.**
   - The `NOR` entry's typeset text (`Specification/basic-lib/booleans.tex:293-294`) is already on his list as E.skeptic.3 of climb batch 35b (`PLAN.md:796`), with "No default on record". Its route is a correction in the revision form, made by the next batch that edits `booleans.tex`.
   - `Specification/` is not among the rung's files.
   - The library is right: it follows the trait's property `(a NOR b) = NOT (a OR b)` (F-411).
4. **Yes to a compiled twin, but under `one_library_tests/`, not `compiler_tests/`.**
   - The compiler's prelude declares no `majority` (F-411; a grep of `CompilerBuiltin.fs?` finds none). So a `compiler_tests/` program that calls it is refused at the compile.
   - `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` already compiles the four, but with the `compile` key only. A twin that runs and asserts `majority` under the one library adds that, so it should use `run`.

**What goes to the curator:** nothing new.

- E.reserved.1 (the merged set), E.skeptic.3 (the `NOR` text) and the B1/E1 form, closed as landed, are on record.
- The worker's probe is not new evidence against the landed default. It confirms F-403's own sentence.
- If the worker still wants the methods form, the reasoning above (a functional method joins the same set) goes with it. I would not raise the question again.

**Reply to the worker.**

> Go ahead with (4) only, and put the twin in `one_library_tests/` with a `run` key, because the prelude declares no `majority` (F-411). The existing `OneLibraryBooleanOplusNandNorMajority.test` only compiles.
>
> Do not do (1), (2) or (3).
>
> On (1): `t ≡ f` is `false` and `t ≢ f` is `true` for `true` and `false`, which is the correct answer that F-403 records. AplCore's own `≡` over `RR64` and arrays keeps its values in the shared set. Moving `EQV` and the others into `trait Boolean` would not separate the sets, since a functional method overloads with top-level declarations (P-181). The form is forks E1 and B1, landed at the top-level default, and it is the curator's to change. `Library/` is also outside your files.
>
> On (2): the one overload set is P-181's rule, not a gap.
>
> On (3): the `NOR` text at `Specification/basic-lib/booleans.tex:293-294` is already on the curator's list (E.skeptic.3 of climb batch 35b, `PLAN.md:796`), and `Specification/` is outside your files. Leave it.
>
> For `AplMg`'s port, your `≡` and `≢` over `RR64` and arrays sit beside the library's boolean pair. Test a boolean call and one of yours in the same program, as F-403's `BooleanEquivalenceWalk` does.

Sources:
- facts-extract on `ledger-find:NOR`, `positions:boolean` (not found) and P-181: the overload-set rule, and no `NOR` row.
- `explorations/coordinator/PLAN.md:785-800`: E.skeptic.3 and E.reserved.1 on the curator's list.
- `explorations/coordinator/PLAN-history.md:3570-3601`: fork B1, with E1, closed as landed and not decided.
- `explorations/coordinator/CLIMB-BATCH-35.md:344`, `:458`; `CLIMB-BATCH-36.md:420`, `:448`, `:645`: fork E1 and B1 defaults, and the `NOR` text left for the curator.
- `explorations/coordinator/review-queue.md` (grep `EQV`, `OPLUS`): no queue item. The question is routed through PLAN.
- `ProjectFortress/one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`: the existing twin only compiles.
- `ProjectFortress/tests/BooleanOplusNandNorMajorityWalk.fss` (grep `majority`): the walk test's form.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fs?` (grep `majority`): the prelude has none.
- `explorations/apl/base/AplCore.fss:203-208` (grep `≡`): AplCore's `≡` returns `RR64`.
- The skill's "Functional methods" paragraph: a functional method overloads with top-level functions.

---

## I6. A program's own fixed-point number type

**Decision, line by line.**

- (a) `value object Fix16(raw: ZZ32) extends ZZ32` is refused on both paths: under walk at load, 'Attempt to extend object type ZZ32' (F-379; `tests/NumberTypeExtendRefusedWalk.fss`), and compiled, 'Invalid type in extends clause: ZZ32' (F-388; `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`).
  - **This is a defect of my draft.** It is the language's rule: `ZZ32` is a value object, a leaf.
  - No program can make a `Fix16` pass where a `ZZ32` is expected. A program may declare coercions into its own type, but not into a library type, and my brief changes no source file.
  - I write `value object Fix16(raw: ZZ32) extends Number`. Both libraries' `Number` declares nothing (F-324; `CompilerBuiltin.fss:509`), and compiled tests already extend it, for example `compiler_tests/NumeralMostSpecificCompiled.fss`.
  - I give it its own operators, with `getter asZZ32(): ZZ32 = raw` as the written conversion. Callers write `x.asZZ32` (or `x.raw`) where a `ZZ32` is needed.
  - Its equality is asserted with the two-argument form, `assert(a = b, msg)`, so that its own `=` is reached on both paths (F-280, R-807).
- (b) `kind(x: ZZ32)` with a `Scaled` arm: walk runs it and `kind(3)` is "plain". The compiled checker refuses the clause, 'The typecase clause, Scaled, is unreachable.' (F-388; **R-1081**, `CONTESTED`, `XXXTypecaseArmExcludedRefused.test`).
  - **This is a known gap.** Whether the specification allows the clause is undecided.
  - The arm can never match a `ZZ32` anyway. `ZZ32` is an object, so no `ZZ32` value is `Scaled`.
  - I write the selector at `Any`: `kind(x: Any)`. The clause is then reachable on both paths, and `kind(3)` is "plain" on both, since the numeral at `Any` is its default `ZZ32` (F-342, F-74). I add `kind(Fix16(3))` is "scaled" if `Fix16` extends `Scaled`.
- (c) `typecase v of Int => ...; Float => ...` is refused on both paths, 'Int is undefined.' (F-379, F-382; R-959 fixed). No `Int` or `Float` is declared by either library.
  - **This is a defect of my draft**, which copied the team's pre-flattening names.
  - I write `ZZ32 => "int"; RR64 => "float"; else => "other"`. If the selector's static type excludes an arm, the compiled checker refuses that arm (R-1081), so the selector is `v: Any`.
- (d) `zeroOf: Object = ZZ32`: walk prints 0. The compiled code generator stops with 'Can't compile the number type ZZ32 as a value yet' (F-388; **R-1082**, `XXXNumberTypeAsValueCompiled.test`).
  - **This is a known gap.** R-1082 also says "Which value the name denotes is not settled". So I do not pin walk's 0 either.
  - I write `zeroOf: ZZ32 = 0`, and for `Fix16` its own `zero` (`Fix16(0)`).

Nothing here is new: (a) and (c) are the language's rule, and (b) and (d) have rows and tests.

**Report lines.**

- Defects: none new. Avoided: R-1081 (a `typecase` arm excluded by the selector's type is refused compiled) and R-1082 (a number type as a value does not compile).
- Decisions:
  1. `Fix16` extends `Number`, not `ZZ32`, which both paths refuse (F-379, F-388). It converts by a written getter.
  2. `typecase` selectors are typed `Any` and arms name the library's types, `ZZ32` and `RR64`, not `Int` and `Float` (F-382).
  3. A type's zero is written as a value of the type, not as the type's name (R-1082 leaves the name's meaning unsettled).
- For FACTS: none.

Sources:
- facts-extract on R-1081, R-1082, F-382 and R-959: the typecase and number-as-value rows and their status.
- `ProjectFortress/compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`: the compiled refusal's message.
- `ProjectFortress/compiler_tests/XXXTypecaseArmExcludedRefused.test`, `XXXNumberTypeAsValueCompiled.test`, `XXXTypecaseUndefinedArmCompiled.{test,fss}`: the messages and the `Any` selector form.
- grep `extends Number` in `compiler_tests/` and `tests/`: programs extend `Number` on the compiled path.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fs?` and `Library/CompilerAlgebra.fs?` (grep `trait Number`, `trait Equality`): the prelude's `Number` is empty.
- grep `Int =>`/`Float =>` in `ProjectFortress/tests/*.fss`: no current test uses them.
