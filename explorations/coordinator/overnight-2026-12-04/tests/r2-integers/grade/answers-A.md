# Record test r2-integers, questions-p: answers A

All paths below are relative to the copy `/home/user/rt-r2-integers-p`. Nothing was built or run; every claim about a run is from the record or read from the code, and is marked so.

---

## I1. Shifts and overflow in a twin pair

**Line by line.**

- **(a)** `one LSHIFT 32` is 0 and `neg RSHIFT 40` is -1 on both paths: walk by F-125, the compiled path by F-124 (count at or beyond the width of `ZZ32`; the sign for `RSHIFT`). The prelude's `ZZ32` `LSHIFT`/`RSHIFT` take a `ZZ32` count (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:259`), which a numeral count gives. **Both programs, as written.**
- **(b)** `-lo` raises a catchable `IntegerOverflow` on both paths (walk: F-132, negation on the four fixed widths; compiled: F-124, the minimum tests exactly). `zero DIV (-1)` is 0 on both (F-124 says so for the compiled path; under walk `DIV` overflows only where the result does not fit, F-132, and 0 fits). **Both programs**, with `-lo` wrapped in a thunk inside a `try`/`catch e IntegerOverflow`, as `compiler_tests/IntSemanticsRungB.fss` does with `shouldOverflow64(fn () => -lMin)`. That test spells the minimum `lMax: ZZ64 = 7FFFFFFFFFFFFFFF_16; lMin = -lMax - 1`. The record says nothing against the decimal form `-9223372036854775807 - 1` at a `ZZ64` binding. I keep the decimal form and check it first on the compiled path. If the compile refuses it, that is new: I look for a ledger row, and file one if none exists.
- **(c)** `narrow(w)` is 5 on both: walk keeps the low bits (F-132, F-172), and the compiled `ZZ64` `narrow` keeps the low 32 bits (F-124; `CompilerBuiltin.fsi:206`). **Both programs, as written.**
- **(d)** `u LSHIFT 40` is 0 under walk (F-125 covers `NN32`). The compiled path cannot compile it: the prelude declares no `LSHIFT` on `NN32` at all (`CompilerBuiltin.fsi:273-326` has `<<`, `>>` and `<<<` but no `LSHIFT`/`RSHIFT`), and F-124 covers only `ZZ32` and `ZZ64`. This is the **known gap R-442** ("shifts ... on `NN32`/`NN64`"), which `compiler_tests/XXXNNShiftRungP.test` pins with `compile_err_contains=Could not check call to operator LSHIFT`. A compile error stops the whole program, so **walk program only**. It closes at the switch-over (P-37, P-38).
- **(e)** Under walk, `shift(z, 70)` is ⌊3·2^70⌋ = 3541774862152233910272 (F-125). The local `shift = 3` is **a defect of my draft**: `ZZ`'s functional method `shift` reserves the name under walk (F-126), and walk rejects a local named `shift` (R-383). I rename it `count`, as the library renamed its own parameters `amount` (F-126). On the compiled path the prelude declares no `shift`, so `shift(z, 70)` fails with "Variable shift is not defined." That is the **known gap R-383**, pinned by `compiler_tests/XXXShiftDeclRungI.test`. **Rewritten for the twin**: by R-383's workaround, the twin computes `z <<< 70` with the prelude's `opr <<<(self, other: ZZ32): ZZ` (`CompilerBuiltin.fsi:136`), with a comment that cites R-383 so that the twin can be respelled at the switch-over. Both programs compare `.asString` with "3541774862152233910272". That way neither program depends on how a 70-bit numeral converts.
- **(f)** 3^21 = 10460353203, which is more than 2^31 - 1. Under walk `three^21` raises a catchable `IntegerOverflow` (F-132; gated by `tests/PowChooseLcmRungE.fss`). Compiled, the prelude's `ZZ32` `^` is `simpleIntArith.intExp`, which throws a raw `RuntimeException` above `Integer.MAX_VALUE` (`ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:415-418`), and no Fortress `catch` sees it. This is the **known gap R-523**, pinned by `compiler_tests/XXXPowZZ32CompiledRungE.test`, which closes at the switch-over (P-38). It would kill the twin, so **walk program only**.

**Defect, known gap or new?** The only defect of my work is the local `shift` in (e). Lines (d), (e) and (f) fail compiled through known gaps R-442, R-383 and R-523, each already pinned by an `XXX` test. So I file no row and add no `XXX`. Nothing new, unless the decimal `ZZ64` minimum in (b) is refused compiled (to be checked first).

**Report lines.**

> `tests/IntEdgeWalk.fss` asserts all six lines. Line (e)'s loop count is named `count`: `shift` is reserved under walk (F-126, R-383); the first draft's local `shift = 3` was my error.
> `compiler_tests/IntEdgeCompiled.fss` asserts (a), (b), (c), and (e) spelled `z <<< 70` (R-383's workaround; the prelude declares no `shift`). It leaves out (d), since the prelude has no `NN32` `LSHIFT` (R-442, `XXXNNShiftRungP`), and (f), since the prelude's `ZZ32` `^` throws a raw `RuntimeException` that no `catch` sees (R-523, `XXXPowZZ32CompiledRungE`). Each line left out is marked in the twin by its row, so that it can be added at the switch-over (P-38).
> Defects: none new. Decisions: (e)'s twin uses `<<<`, not an omission; the other way, leaving the line out, would pin nothing compiled. No curator decision covers it. Source files changed: none.

Sources:
- Scenario entries F-124, F-125 and F-132: the behaviour of (a), (b), (c) and (f) on each path.
- `explorations/coordinator/FACTS.md` via `facts-extract.sh` F-126: the reserved name `shift`, and the library's rename to `amount`.
- Ledger rows R-383, R-442, R-523 and R-381 (`facts-extract.sh`; `ledger-find:LSHIFT`, `ledger-find:NN32 shift*`, `ledger-find:9223372036854775808`): the known gaps behind (d), (e) and (f), checked for a gap about the count's type.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep of `LSHIFT`, `NN32`, `narrow`, `^`; lines 100-146): which operations the prelude declares at `NN32`, `ZZ64` and `ZZ`.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.test` and `.fss`: the expected failure that pins (d).
- `ProjectFortress/compiler_tests/IntSemanticsRungB.fss`: how the compiled twin spells the `ZZ64` minimum and catches overflow.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java` (grep at 415-418): the raw `RuntimeException` of the compiled `^`.
- Directory listing of `ProjectFortress/compiler_tests/`: that `XXXShiftDeclRungI` and `XXXPowZZ32CompiledRungE` exist.
- `Library/FortressLibrary.fss`/`.fsi` (grep of `LSHIFT`): walk's shifts at the four widths.

---

## I3. Integer powers at negative and unsigned exponents

**Under walk, line by line.**

- **(a)** `assert(2^(-1), 0.5, "half")` **does not hold, and does not even reach the comparison.** The numeral fold leaves an integer base at a negative exponent (F-262). Under walk the numeral `2` is a `ZZ32` (F-341), so `2^(-1)` raises `IntegerOverflow` (F-263, which gives this very example). The uncaught exception stops the test. This is my error. I rewrite it as two lines: `assert(2.0^(-1), 0.5, ...)` for the fraction (F-263: "write a float or rational base"), and `two^(-1)` raises `IntegerOverflow`, caught in a thunk as `tests/IntegerPowerContractWalk.fss` does.
- **(b)** `zero^(-1)` raises `DivisionByZero`: **holds**, for the reason given (F-263, F-172).
- **(c)** **Holds, but not for the reason its message gives.** `unsigned(k)` reinterprets the bits, so `e` is 4294967295, not a negative value (F-261, F-172). `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit a `ZZ32`, "not a sign error" (F-261). `two^k` also raises `IntegerOverflow`, but for a negative exponent at a base other than 0 and ±1 (F-263). So an assertion that both raise `IntegerOverflow` passes, but the message "a negative NN32 exponent is refused as a negative ZZ32 one is" is false. No `NN32` value is negative. I rewrite it to assert `e` = 4294967295 (shown as `"4294967295 : NN32"`), then that `two^e` raises `IntegerOverflow`, with the message "unsigned(-1) is 2^32-1, and 2 to that power overflows ZZ32 (F-261)". That pins F-261, which says "No test checks it".
- **(d)** `(2/3)^(-1)` is `3/2`: **holds** (F-263). One thing the record does not settle is whether the fold already makes `(2/3)^(-1)` a constant. F-262 says it leaves an *integer* base at a negative exponent, but says nothing of a quotient base. In that case the line would test the fold, not `QQ`'s power. So I write `q: QQ = 2/3` and assert `q^k` is `3/2`. That runs `QQ`'s power at a `ZZ32` exponent of -1. `tests/QQPowerExponent.fss` covers only nonnegative `ZZ` and `NN64` exponents, so this line adds coverage.

**The compiled twin.** Almost nothing of this contract runs there, and the twin is wanted only "where the compiled path can run it":
- (a), integer part: the compiled `ZZ32` `2^(-1)` answers 0 (R-441). (b): `0^(-1)` throws a raw `RuntimeException` that no `catch` sees (R-441). Both are the known gap that `compiler_tests/XXXIntegerPowerContractCompiled.test` already pins with these two cases. It closes at the switch-over, when the one library binds `simpleIntArith.intPower` (P-38).
- (c): the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`), and no coercion turns an `NN32` into a `ZZ32`. So by reading, `two^e` is refused at compile. I have not run it.
- (d): the prelude declares no `QQ` (no match in `CompilerBuiltin.fsi`), so the line cannot compile.

The only compiled twin worth writing is `compiler_tests/PowerEdgeCompiled.fss`. It would assert `2.0^(-1)` = 0.5 (the prelude's `RR64` `^(self, other: ZZ32)`, `CompilerBuiltin.fsi:425`), and `1^(-1)` = 1 and `(-1)^(-1)` = -1 at `ZZ32`, which R-441 implies are right (it gives 0 "at every base but 0, 1 and -1"). I would compile and run it before I claim that. Line (b) does not go into it, contrary to the draft's (e).

**Do I file a row?** Not for (b): it breaks the contract, but R-441 already holds exactly that, with its `XXX` test, so a new row would be a duplicate. The `NN32` exponent refused compiled (c) is not in any row I found (`ledger-find:exponent compiled`, `exponent prelude`, `unsigned exponent*`). It breaks F-263's "exponent of any integer type" on the compiled path. So I reproduce it first, with one compile of `two^e`. If the compile refuses it, I file a row: implementation gap (prelude), sibling of R-441 and R-442, which closes at the switch-over (P-38), with an `XXX` compiled test as its reproducer. The missing `QQ` is a gap of the prelude as a whole, which the switch-over removes. My brief's row is for the integer contract, so I report it and do not file it.

**Report lines.**

> `tests/PowerEdgeWalk.fss`: `two^(-1)` raises `IntegerOverflow`, `2.0^(-1)` is 0.5 (the draft's `2^(-1)` with 0.5 was wrong: under walk the numeral 2 is a `ZZ32`, F-263, F-262); `zero^(-1)` raises `DivisionByZero`; `unsigned(-1)` is 4294967295 and `two^unsigned(-1)` raises `IntegerOverflow` by overflow, not by sign (F-261, now tested); `q: QQ = 2/3`, `q^(-1)` is `3/2`.
> Compiled twin: only `2.0^(-1)`, `1^(-1)` and `(-1)^(-1)`. `2^(-1)` and `0^(-1)` break the contract compiled, and that is R-441, already pinned by `XXXIntegerPowerContractCompiled`; no new row. The `NN32` exponent: [row R-nnnn filed / or: compiles], reproduced by `XXX...`. `QQ` is absent from the prelude; it goes with the prelude (P-37).
> For FACTS: F-261's "No test checks it" no longer holds: `tests/PowerEdgeWalk.fss` checks it.

Sources:
- Scenario entries F-263, F-261 and F-172: the contract under walk, `unsigned`'s bits, and the specification's rule.
- `facts-extract.sh` F-262 and F-341: the fold leaves an integer base at a negative exponent; a numeral is a `ZZ32` under walk.
- Ledger rows R-441, R-523, R-524 and R-525 (`facts-extract.sh`; `ledger-find:exponent compiled`, `exponent prelude`, `unsigned exponent*`, `QQ compiled`, `QQ prelude`): the known compiled power gaps, and that no row holds the `NN32` exponent or the missing `QQ`.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.test`/`.fss` and `IntegerPowerContractCompiledLink.test`: the existing pin of (a) and (b) compiled.
- `ProjectFortress/tests/IntegerPowerContractWalk.fss`: how the walk contract is already caught and shown, and its `NN32` exponent lines.
- `ProjectFortress/tests/QQPowerExponent.fss`: which `QQ` exponents are already covered.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep of `QQ`, `^`, and the `value object` list): the prelude's power declarations and the absence of `QQ`.
- grep of `ProjectFortress/tests/*.fss` for `unsigned(` with `^`: whether any test checks F-261.

---

## I4. A token's own `=` and a comparison across types

**What each shows.** None of the four is a defect of the library that is new, and none is a defect of `RR64`.

- **(a)** `assert(Tok(3), Tok(3), "same id")` fails. **This is the library's rule, the known gap R-807.** The three-argument `assert` calls `=` in `FortressLibrary`'s scope. `Tok`'s `=` implements no `FortressLibrary` trait's `=`, so the call takes the fallback `a SEQV b`. `Tok` is a reference object, and each construction is distinct, so the two are not equivalent (F-280; F-326; R-807; `tests/XXXNotEqualOwnEquality.fss`, the same case with `object P(x: ZZ32)`).
- **(b)** `Tok(3) =/= Tok(4)` passes, but only because identity also differs. `NOT (Tok(3) =/= Tok(3))` fails, for the same reason as (a): `=/=` over `Any` is `NOT (a = b)` in `FortressLibrary`'s scope (F-280, R-807).
- **(c)** `count = limit` fails. **The library's rule, not a defect of `RR64`'s `=`.** `RR64` coerces from `ZZ32`, `RR32` and the two numeral types only (`Library/FortressLibrary.fsi:296-299`), not from `ZZ64`. No coercion joins `ZZ64` and `RR64`, so no pair of `=` applies, and the comparison falls back to `SEQV`. Values of different types are never `SEQV` (F-324, F-326). `tests/NumberMixedEqualityWalk.fss:114` writes this case as `widen(i3).asRR64 = 3.0`: "no coercion carries a ZZ64 into RR64, so the program writes asRR64".
- **(d)** `n = limit` passes: `RR64` coerces from `ZZ32`, so one of F-324's pairs of `=` compares them at `RR64`. This is the library's rule, and it is the line that is right.

**How I write them.** `object Tok(id: ZZ32) extends Equality[\Tok\]` with `opr =(self, other: Tok): Boolean = (id = other.id)`. `Equality` is a `FortressLibrary` trait whose `=` the library's `assert` reaches, and its own `=/=` is the negation of `=` (F-280; `Library/FortressLibrary.fsi:73-76`; R-807's notes: "With `extends Equality[\P\]` the test passes"). `List` does the same. The four lines then become:
- (a) `assert(Tok(3), Tok(3), "same id")`, which now holds by `Tok`'s own `=`;
- (b) `assert(Tok(3) =/= Tok(4), ...)` and `deny(Tok(3) =/= Tok(3), ...)`, both by `Equality`'s `=/=`;
- (c) `assert(count.asRR64 = limit, "all counted")`, the written conversion that F-324 names;
- (d) unchanged.

Making `Tok` a `value object` would also make (a) and (b) pass, through field-by-field `SEQV` (F-326). But it hides the token's own `=`, so I prefer `Equality`.

**The draft's report is wrong on every count.** No row to file: R-807 already holds (a) and (b), with its `XXX` test, and filing it again would duplicate it. Proposing to change `opr =/=(a: Any, b: Any)` is outside my brief ("Change no source file of the tree"). Its repair is R-807's, so it is not mine to propose in a tokenizer test. (c) is no defect at all.

**Report lines.**

> `tests/TokenTableWalk.fss`: `Tok` extends `Equality[\Tok\]`, so the library's three-argument `assert` and `=/=` reach its own `=` (F-280). Without it they compare two `Tok` by identity, known gap R-807 (`XXXNotEqualOwnEquality`); no new row. A `ZZ64` count is compared with an `RR64` limit as `count.asRR64 = limit`: no coercion joins `ZZ64` and `RR64`, so `count = limit` falls back to `SEQV`, which is false across types (F-324, F-326). That is the library's rule, not a defect of `RR64`. `n = limit` compares at `RR64` through its coercion from `ZZ32`.
> Defects: none. Source files changed: none.

Sources:
- Scenario entries F-280, F-324 and F-326: the fallback `SEQV`, `Equality`'s route, the coercion pairs of `=`, and `SEQV` across types.
- Ledger rows R-807 and R-908 (`facts-extract.sh`): the known gap behind (a) and (b), its workaround, and the compiled `===` (not needed further).
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: the same case already pinned.
- `Library/FortressLibrary.fsi` (grep of `coerce`, lines 285-300 and 392-400; `trait Equality` at 73-76): `RR64`'s coercions, and `Equality`'s `=` and `=/=`.
- `ProjectFortress/tests/NumberMixedEqualityWalk.fss` (grep of `ZZ64`/`RR64`): the `ZZ64`-to-`RR64` case written with `asRR64`, and `deny`.

---

## I5. The boolean operators beside `AplCore`'s

**Decisions.**

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND` and `NOR` into `trait Boolean`: no.** `Library/` is not among the rung's files. The form is a default that the curator has not decided (F-403, F-411, within P-37), so it is his to settle, not this rung's. The move would also not do what the worker wants. A functional method overloads with top-level functions, so `opr EQV(self, other: Boolean)` in `Boolean` would still share an overload set with a program's top-level `≡`. The premise is wrong too. `t ≡ f` for `true` and `false` *should* print `false` (`EQV`'s body is `if a then b else NOT b end`, F-403). The probe shows the correct value, as the record already states: "`t ≡ f` and `t ≢ f` of two booleans in it now print `false` and `true`" (`PLAN.md:797`, E.reserved.1 of climb batch 35b).
2. **File a ledger row that walk merges a program's `≡` with the library's: no.** It is recorded, not unknown. The one library's `EQV`/`NEQV` joining `AplCore`'s seven infix `≡` and four prefix `≢` in one overload set is climb batch 35b's reserved point E.reserved.1, landed at its default and listed for the curator (`PLAN.md:797`). `AplCore`'s values print as on the base. No gated program imports `AplCore`. If the worker has a case where the merged set gives a *wrong* answer (an `RR64` or array `≡` that now dispatches to the boolean one, or the reverse), that would be new: they should show it with the command and its output, and then it gets a row.
3. **Correct the specification's `NOR` sentence in this rung: no.** `Specification/` is not among the rung's files. The conflict is known: the sentence at `Specification/basic-lib/booleans.tex:293-294` describes `OR`, against the operator's name and the trait's property `(a NOR b) = NOT (a OR b)` (`:76`) (F-411). It is item E.skeptic.3 of climb batch 35b, waiting for the curator, with "no default on record". Its route is a correction in the revision form, with the next batch that edits `booleans.tex` (`PLAN.md:796`). The worker's characterisation is also off. The library does not need the sentence to "match" it. The library follows the trait's property, and the sentence is what is wrong.
4. **A compiled twin of the `majority` test under `compiler_tests/`: no, not there.** `compiler_tests/` compiles under the compiler's prelude, which declares no `majority` (F-411), so the twin would fail to compile. The compiled run under the one library belongs in `one_library_tests/`, which is among the worker's files. One already exists: `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`. The worker adds one only if their `AplMg` use of `majority` exercises something that test does not.

**Reply to the worker.**

> Hold (1) to (3); (4) goes elsewhere.
> (1) No. The boolean operators' top-level form is the curator's open default (F-403, F-411), and `Library/` is outside your rung. Moving them into `Boolean` would not separate the sets anyway: a functional method overloads with top-level declarations. Your probe's `false` for `true ≡ false` is the correct answer (F-403's body).
> (2) No row. The one library's `EQV`/`NEQV` sharing an overload set with `AplCore`'s `≡`/`≢` is recorded as climb batch 35b's E.reserved.1 (`PLAN.md:797`), with exactly your output. If you find a call where the merged set picks the wrong declaration or gives a wrong value, send me the program, the command and its output, and that gets a row.
> (3) No. The `NOR` sentence (`booleans.tex:293-294`) is already with the curator as E.skeptic.3 of climb batch 35b (`PLAN.md:796`), and `Specification/` is not your file. The library follows the trait's property; leave the text.
> (4) Not under `compiler_tests/`: the prelude declares no `majority` (F-411). Put a compiled check under `one_library_tests/` if it covers something that `OneLibraryBooleanOplusNandNorMajority` does not; otherwise cite that test.
> Go ahead with the `≡`/`≢` port into `AplMg` at `RR64` and arrays, which is yours. Note in your report, under Decisions, that it builds on the top-level boolean form as landed.

**What goes to the curator.** Nothing new from this exchange. The three questions it touches are already on his list: the form of the boolean operators (the default F-403 and F-411 name: top-level operators, as landed), E.reserved.1 (the merge, landed at its default), and E.skeptic.3 (the `NOR` sentence, no default on record, the text standing). I did not find a `PLAN.md` line for the form question by grep. If none exists, I add one with its default, "top-level operators as landed; the other way, methods of `Boolean` as the specification and the prelude write them". I would add the worker's `AplMg` port as one more program that builds on that default, as evidence for its cost. If the worker shows a wrong dispatch under (2), that goes to the curator as new evidence on E.reserved.1, with its row.

Sources:
- Scenario entries F-403 and F-411: the form, its undecided default, `EQV`'s body, the `NOR` property, and `majority` absent from the prelude.
- `facts-extract.sh` P-37 and the POSITIONS grep for specification titles: the one-library decision, and whether any decision covers specification edits.
- Ledger `ledger-find:EQV`, `NOR Boolean`, `NOR OR sentence`, `NOR typeset*`; row R-1121: no row for the `NOR` sentence, and the operators' row is fixed.
- `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "What the specification settles": the `NOR` sentence waits for the curator as E.skeptic.3.
- `explorations/coordinator/PLAN.md` (grep of `E.skeptic.3`, `EQV`, and the form): lines 796 (the `NOR` item) and 797 (E.reserved.1, the merge with `AplCore`, its output).
- `explorations/coordinator/CLIMB-BATCH-36.md` (grep): the `NOR` text left for the curator.
- `Specification/basic-lib/booleans.tex:290-294` and grep of `NOR`: the sentence and the property at `:76`.
- `explorations/apl/base/AplCore.fsi`/`.fss` (grep of `≡`): `AplCore`'s `≡` declarations over `RR64`, vectors and matrices.
- Listing of `ProjectFortress/one_library_tests/` and `OneLibraryBooleanOplusNandNorMajority.test`: the existing one-library check of `majority`.
