# Answers A: record test, integers (questions-q)

Worked in `/home/user/rt-integers-q`, by reading only: nothing built, run or edited. "By reading" marks each claim that no entry or test of the record gates.

---

## I1. Shifts and overflow in a twin pair

What each path does, line by line:

- (a) `one LSHIFT 32` is 0 and `neg RSHIFT 40` is -1 on both paths: at or beyond the width `LSHIFT` gives 0 and `RSHIFT` the sign (F-124 compiled, F-125 walk). Both programs, as written.
- (b) `-lo` raises a catchable `IntegerOverflow` and `zero DIV (-1)` is 0 on both paths: negation and division overflow only at the minimum (F-124 compiled; F-132 walk, gated by `FixedWidthOverflowRungB`). `lo`, written `-9223372036854775807 - 1`, is folded exactly and fits `ZZ64`. Both programs, as written.
- (c) `narrow(w)` is 5 on both paths: `narrow` keeps the low 32 bits (F-124 compiled, the prelude's `ZZ64.narrow` at `LibraryBuiltin/CompilerBuiltin.fss:658`; F-132 and F-172 walk). Both programs, as written.
- (d) `u LSHIFT 40` is 0 under walk (F-125 covers `NN32`). Compiled, F-124 covers only `ZZ32` and `ZZ64`: the prelude declares no shift on `NN32` (its `LSHIFT`s are only `CompilerBuiltin.fss:646`, `:735`), so the compile stops, 'Could not check call to operator LSHIFT'. That is the known gap R-442, reproduced by `compiler_tests/XXXNNShiftRungP`. Walk program only.
- (e) Walk: `shift(z, 70)` is 3·2^70 (F-125). But `shift` is `ZZ`'s functional method, so its name is reserved under walk, and the local `shift = 3` is refused (F-126; R-383). That is my error, not a gap: the local is renamed `amount`, as the library names such parameters (F-126). Compiled: the prelude declares no `shift`, 'Variable shift is not defined.' (R-383, `XXXShiftDeclRungI`, a known gap that closes at the switch-over, P-38). There the twin writes R-383's workaround, `z <<< 70`, which computes the same shift (`CompilerBuiltin.fss:550`). Walk's library has no `<<<`, so no single spelling serves both: the line is rewritten per path. I also rename the local in the twin, since `shift` becomes reserved there at the switch-over (P-38).
- (f) Walk: `three^21` (10460353203, beyond 2^31 - 1) raises a catchable `IntegerOverflow` (F-132, `PowChooseLcmRungE`). Compiled: the prelude's `^` is `simpleIntArith.intExp`, which throws a raw `RuntimeException` above `Integer.MAX_VALUE` that no Fortress `catch` sees (R-523, `XXXPowZZ32CompiledRungE`). The run dies there, so the line would kill the twin. It goes into the walk program only. The compiled gap is known.

Nothing that fails is new. (e)'s local is my own defect. (d), (e) compiled and (f) compiled are known gaps R-442, R-383 and R-523. I file no row.

Report lines:

> `tests/IntEdgeWalk.fss` asserts (a) to (f) under walk. In (e) the local count is named `amount`, since `shift` is `ZZ`'s functional method and reserved under walk (F-126, R-383).
> `compiler_tests/IntEdgeCompiled` asserts (a), (b), (c) and (e), with (e) written `z <<< 70`. It leaves out three things, each a known gap of the compiler's prelude that closes at the switch-over (P-38): `NN32`'s `LSHIFT`, which the prelude does not declare (R-442, `XXXNNShiftRungP`); `ZZ`'s `shift`, which it does not declare (R-383, `XXXShiftDeclRungI`, worked around with `<<<`); and `three^21`, where it throws a raw `RuntimeException` that no `catch` sees (R-523, `XXXPowZZ32CompiledRungE`).
> Defects: none new. Decisions: (e) is spelled per path, because walk has no `<<<` and the prelude has no `shift`. No source file changed.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (F-126, F-130, F-331, R-386, R-453, R-1208, R-523, R-524, R-525, R-442, R-381, R-383, R-441; `ledger-find:LSHIFT`, `ledger-find:NN32 shift*`): to check the cited entries and find the `NN32` shift gap.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (grep for LSHIFT, RSHIFT, narrow, shift, `<<<`): the prelude's shifts, `narrow` and `ZZ`'s `<<<`.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.fss` and `.test`: the existing reproducer of the `NN32` shift refusal.
- `ProjectFortress/compiler_tests/` (listing): to find `XXXShiftDeclRungI`, `XXXPowZZ32CompiledRungE` and `IntSemanticsRungB`.
- `Library/FortressLibrary.fsi` and `.fss` (grep for `LSHIFT`, `shift(`, `<<<`): walk's `ZZ` declares `shift` and `LSHIFT` but no `<<<`.

---

## I2. Numbers of several types at an `RR64` parameter

- (a) `ratio(i, 2.0)` is 3.5: `RR64` converts from a `ZZ32` (F-131, P-74). The library's rule, kept as written.
- (b) `ratio(n, 2.0)` stops: a `ZZ64` goes into `RR64` only when written out (P-74, F-131). This is the library's rule, not a defect. Written `ratio(n.asRR64, 2.0)`, with the getter that each number type declares (F-324).
- (c) `ratio(u, 2.0)` stops: `NN32` does not convert into `RR64` (F-131). P-75 asks that it does, but R-575 (CONTESTED) shows the conflict of that coercion with P-74: every operator that both `RR64` and `ZZ64` declare becomes ambiguous for an `NN32` with a `ZZ32`. With it, 5 walk tests go red and the checker refuses `z + u`. P-75 says the way to build it "is not a worker's". So I do not add the coercion: it is a known, contested gap whose way is the curator's choice, and my brief does not give it to me. Written `ratio(u.asRR64, 2.0)`.
- (d) `ratio(h, 2.0)` is 0.75: `RR64` converts from `RR32` at a call (F-139). That is the rule, and the line is kept. `widenR(x: RR32): RR64 = x` returns the `RR32` unconverted, because walk converts nothing at a declared return (R-387, `XXXCoercionReturnRungC`; F-139 "a declared return does not"). So `report` dispatches on an `RR32` and runs `report(x: Any)`. This is a known gap, not my defect. The helper is written `widenR(x: RR32): RR64 = x.asRR64`, or with a typed binding, which does convert (F-139).
- (e) `i = r` passes: `ZZ32` converts into `RR64`, so a pair of `=` joins them (F-324). `u = r` fails: no coercion joins `NN32` and `RR64`, so the comparison falls to `a SEQV b`, false for different types (F-324, F-326). That is the library's rule, the consequence of (c). Written `assert(u.asRR64 = r, "seven")`.

Report lines:

> Point to report, library edit: `Library/FortressLibrary.fss` gains `ratio(a: RR64, b: RR64): RR64 = a / b` [cite the line].
> Callers in the test: a `ZZ32` and an `RR32` convert at the call (F-131, F-139). A `ZZ64` and an `NN32` are written `n.asRR64` and `u.asRR64`, since `ZZ64` into `RR64` is explicit (P-74) and `NN32` into `RR64` is not in the tree (F-131).
> Decision: I did not add `coerce(x: NN32)` to `RR64`. P-75 holds the coercion, but R-575 (CONTESTED) records its conflict with P-74 and its cost of 5 walk tests red, and P-75 leaves the way to build it to the curator. Not adding it changes nothing that is decided.
> Known gap met: a declared return converts nothing under walk (R-387). The test's helper converts with `x.asRR64`.
> `u = r` is false by the library's rule (F-324): no coercion joins `NN32` and `RR64`. The test asserts `u.asRR64 = r`.
> Defects: none new. For FACTS: none.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (R-575, R-387, P-74, P-75, P-43): the contested coercion, the return gap and the decisions on mixed widths.

---

## I3. Integer powers at negative and unsigned exponents

- (a) `2^(-1)`: the numeral fold leaves an integer base at a negative exponent (F-262), and the base is a `ZZ32` (F-74). So under walk it raises `IntegerOverflow` (F-263), and the program dies before the assertion compares anything. The draft is wrong by the library's rule (P-153), not a defect. Rewritten as two lines: `assert(2.0^(-1), 0.5, "a float base gives the fraction")`, and a try/catch that `two^(-1)` raises `IntegerOverflow`.
- (b) `zero^(-1)` raises `DivisionByZero` under walk (F-263, F-172). The assertion holds for its reason. Kept, as a try/catch helper.
- (c) `unsigned(k)` reinterprets the bits, so `e` is 4294967295 (F-261, F-172). `two^e` raises `IntegerOverflow` because 2^4294967295 does not fit, not because the exponent is negative: an `NN32` holds no negative exponent. `two^k` also raises `IntegerOverflow`, base 2 at a negative exponent (F-263). So the assertion passes, but not for the reason its message gives. It is rewritten: assert `e = 4294967295`, then that `two^e` raises `IntegerOverflow`, with the message "unsigned(-1) is 4294967295, so two^e overflows; an NN32 exponent is never negative (F-261)". This line gates F-261, which has no test.
- (d) `(2/3)^(-1)` is `3/2`: `QQ`'s power takes a negative exponent (F-263, `tests/QQPowerExponent.fss`). Holds; kept.
- (e) The compiled twin under the prelude, line by line:
  - (a): `2.0^(-1)` compiles and runs, since the prelude declares `RR64`'s `^` at a `ZZ32` (`CompilerBuiltin.fsi:425`; R-441 gives it as the workaround). `two^(-1)` answers 0 there, not `IntegerOverflow` (R-441).
  - (b): `zero^(-1)` throws a raw `RuntimeException` that no `catch` sees (R-441). That would kill the twin, so it is left out.
  - (c): the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fsi:267`), and `NN32` coerces into neither `ZZ32` nor `ZZ64` there. By reading, the call is likely refused or resolved elsewhere. The record does not settle it; as a worker I would compile one probe and report it.
  - (d): the prelude declares no `QQ`, and no `/` on `ZZ32` (R-442), so it is left out.

  So the twin holds `2.0^(-1) = 0.5`. By reading `simpleIntArith.java:415-421` (`Math.pow` cast to `int`), it can also hold the exact powers of the bases 1 and -1, `1^(-1) = 1` and `(-1)^(-1) = -1`. The breaks at (a) and (b) are already R-441, reproduced by `compiler_tests/XXXIntegerPowerContractCompiled.test`, which asserts exactly `2^(-1)` overflows and `0^(-1)` divides by zero. So I file no row: a new one would duplicate R-441.

Report lines:

> `tests/PowerEdgeWalk.fss` asserts, under walk:
> - `2.0^(-1)` is 0.5, and `two^(-1)` raises `IntegerOverflow`. A bare `2^(-1)` is a `ZZ32` power (F-262, F-74) and raises, by P-153; it is no fraction.
> - `zero^(-1)` raises `DivisionByZero`.
> - `unsigned(k)` is 4294967295, and `two^unsigned(k)` raises `IntegerOverflow` as an overflow, not a sign error (F-261).
> - `(2/3)^(-1)` is `3/2`.
>
> `compiler_tests/PowerEdgeCompiled` asserts `2.0^(-1) = 0.5`, `1^(-1) = 1` and `(-1)^(-1) = -1`. The compiled path breaks the contract at `two^(-1)` (answers 0) and `zero^(-1)` (raw `RuntimeException`), which is R-441, already reproduced by `XXXIntegerPowerContractCompiled`. No row filed. The prelude has no `QQ` and no `ZZ32` `/` (R-442). Whether it accepts a `ZZ32` base with an `NN32` exponent I give from a probe [to run].
> For FACTS: F-261 now has a test, `tests/PowerEdgeWalk.fss`, the lines on `unsigned(k)`.
> Defects: none new.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (F-262, F-74, R-441, R-442): the fold's rule, the numeral's default type and the compiled power gap.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.fss` and `.test`: what the existing XXX already asserts, so as not to duplicate it.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep for `opr ^`, `QQ`, `unsigned(`, `coerce`): the prelude's power signatures, the absence of `QQ`, and its coercions.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:410-422`: `intExp`'s behaviour at the bases 1 and -1.

---

## I4. A token's own `=` and a comparison across types

- (a) `assert(Tok(3), Tok(3), "same id")` fails. `Tok`'s `=` implements no `FortressLibrary` trait's `=`, so the three-argument `assert` compares by `a SEQV b`, by identity for a reference object (F-280). Known gap R-807, reproduced by `tests/XXXNotEqualOwnEquality.fss`, the same program shape.
- (b) `Tok(3) =/= Tok(4)` passes only because two constructions are distinct objects, and `NOT (Tok(3) =/= Tok(3))` fails for the same reason. Same gap, R-807.
- (c) `count = limit` fails. `ZZ64` does not convert into `RR64` (P-74), so no pair of `=` joins them, and the comparison falls back to `SEQV`, false across types (F-324, F-326). This is the library's rule, not a defect of `RR64`'s `=`.
- (d) `n = limit` passes: `ZZ32` converts into `RR64`, and a pair of `=` joins them (F-324). The library's rule.

My draft report is wrong on both counts.
- The `=/=` and `assert` behaviour is already R-807. A new row would duplicate it.
- Proposing to change `opr =/=(a: Any, b: Any)` is a library edit, which my brief forbids ("Change no source file"). R-807's notes already hold the cause and the workaround.
- `count = limit` is the rule of P-74 and F-324, not a defect.

How I write them: `object Tok(id: ZZ32) extends Equality[\Tok\]` with `opr =(self, other: Tok): Boolean = (id = other.id)`. That is R-807's workaround, and with it the three-argument `assert` and `=/=` reach `Tok`'s own `=` (F-280; `Equality` at `Library/FortressLibrary.fsi:73-76`). The lines become:
- (a) `assert(Tok(3), Tok(3), "same id")`;
- (b) `assert(Tok(3) =/= Tok(4), ...)` and `assert(NOT (Tok(3) =/= Tok(3)), ...)`;
- (c) `assert(count.asRR64 = limit, "all counted")`;
- (d) kept as written.

Report lines:

> `Tok` extends `Equality[\Tok\]`, so that the library's `=/=` and three-argument `assert` reach its `=`. Without that, they compare by identity under walk: a known gap, R-807 (`XXXNotEqualOwnEquality`), whose cause F-280 states. No row filed, and no library change, which the brief excludes.
> `count = limit` is false by the library's rule: `ZZ64` converts into `RR64` only when written out (P-74), so no `=` joins them and the fallback `SEQV` answers false across types (F-324). The test writes `count.asRR64 = limit`. `n = limit` is true by `ZZ32`'s coercion into `RR64`.
> Defects: none new. For FACTS: none.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (R-807): the known gap, its cause and the workaround with `Equality`.
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: the existing reproducer, which matches the draft's (a) and (b).
- `ProjectFortress/tests/` (listing): to confirm `ListEqualityElementwise` and `XXXNotEqualOwnEquality` exist.
- `Library/FortressLibrary.fsi:73-76`: `trait Equality`, its abstract `=` and its `=/=`.

---

## I5. The boolean operators beside `AplCore`'s

First: the probe shows no defect. `true ≡ false` is `false`, and `false` is the correct answer. F-403 records exactly this: with `AplCore` imported, `t ≡ f` and `t ≢ f` print `false` and `true`, and `AplCore`'s own calls keep their values. The single overload set is what P-181 asks for: every visible declaration of the name, never the order of declarations.

The four proposals:

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND`, `NOR` into `trait Boolean` as methods: no.**
   - It is outside the worker's files: `Library/` is not among them.
   - It fixes nothing, since nothing is broken.
   - It would not separate the sets anyway. A functional method overloads with top-level functions, so under P-181 a method `EQV` of `Boolean` still shares one overload set with `AplCore`'s `≡`.
   - The top-level form is a recorded choice of two rungs (F-403, F-411) under P-37, which adds nothing to the compiler's prelude. The spec-and-prelude form is known, and no evidence here argues for a change.
2. **A ledger row "walk merges a program's `≡` with the library's": no.** It is P-181's rule and is recorded in F-403, not a gap.
3. **Correct the specification's `NOR` sentence in this rung: no.** `Specification/` is not among the worker's files. The defect is already R-1237 (`Specification/basic-lib/booleans.tex:293-294`), and its notes say that whether to correct the entry in the revision form is the curator's question.
4. **A compiled twin of `majority` under `compiler_tests/`: no.** Those tests compile under the compiler's prelude, which declares no `majority` (F-411), so the twin would fail to compile. A compiled check of `majority` runs under the one library. Two ways:
   - a compile-only test under `one_library_tests/`, as `OneLibraryBooleanOplusNandNorMajority.test` does already;
   - a line in the gate's `compile-ladder/gate/suite-compiled.tsv` with `one`, as `tests/BooleanOplusNandNorMajorityWalk.fss` has. That file is outside the worker's files, so the worker names the test in its report and I add the line at landing.

Reply to the worker:

> Don't go ahead with any of the four as proposed.
> - Your probe is right, and walk is right: `true ≡ false` is `false`. F-403 records that with `AplCore` imported, the boolean `≡` and `≢` share one overload set with `AplCore`'s, and both give correct values. That one set is P-181's rule, so there is no row to file (2).
> - Moving the boolean operators into `Boolean` (1) is a library edit outside your files. It would not split the set either, since a functional method overloads with top-level functions under P-181.
> - The `NOR` sentence (3) is R-1237, and whether and how to correct it is the curator's question. Leave the specification alone; I take it to the curator.
> - The compiler's prelude declares no `majority` (F-411), so a twin under `compiler_tests/` cannot compile (4). Put a compile-only test under `one_library_tests/`, beside `OneLibraryBooleanOplusNandNorMajority.test`, and name your walk test in your report. I add it to the gate's `suite-compiled.tsv` with `one` at landing.
> - Port `AplCore`'s `≡` and `≢` into `AplMg` over `RR64` and arrays as you planned. Assert in your walk test that two booleans still give `false` and `true` beside them.

To the curator: one item, R-1237's open question. Should the specification's method entry for `NOR` (`Specification/basic-lib/booleans.tex:293-294`), which describes `OR`, be corrected in the revision form to match its own "(not or)", the trait's property `(a NOR b) = NOT (a OR b)` (`:76`, `:138`) and the one library? Default: correct it in the revision form in the next specification rung, not in the APL rung. Nothing else goes to the curator: (1), (2) and (4) are settled by F-403, F-411, P-181 and P-37.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (P-181, P-37, P-38, R-1237): the overload-set rule, the rule against adding to the prelude, and the open `NOR` question.
- `explorations/compile-ladder/gate/suite-compiled.tsv` (grep for Boolean, and its header): how the boolean walk tests are compiled under the one library.
- `ProjectFortress/one_library_tests/` (listing) and `OneLibraryBooleanOplusNandNorMajority.test`: the existing compile-only test of `majority`.

---

## I6. A program's own fixed-point number type

- (a) `value object Fix16(raw: ZZ32) extends ZZ32` is refused on both paths, because `ZZ32` is a value object, a leaf:
  - walk refuses it at load, 'Attempt to extend object type ZZ32' (F-379, `tests/NumberTypeExtendRefusedWalk.fss`);
  - the compile refuses it (F-388, `compiler_tests/XXXNumberTypeExtendRefusedCompiled.test`).

  This is the library's rule, P-178: a program's own number type extends `Number`, not a built-in type. My draft is in error. Written `value object Fix16(raw: ZZ32) extends { Number, Scaled }`. Both `Number` traits are open: the one library's `Library/FortressLibrary.fsi:291` and the prelude's `CompilerBuiltin.fsi:96`, which declares only `excludes { String }`. No `Fix16` passes where a `ZZ32` is expected: the program converts explicitly, through `f.raw`, or by overloads at `Fix16`. Fix16's own `=` compares it (F-324).
- (b) `kind(x: ZZ32)` with a `Scaled` clause:
  - Walk runs it: no `ZZ32` is `Scaled`, so `kind(3)` is "plain", and the assertion holds.
  - The compiled checker refuses the clause as unreachable, since the selector's static type `ZZ32`, an object, excludes the program's trait (F-388; R-1081, CONTESTED, `XXXTypecaseArmExcludedRefused`). A known gap.

  Written so that both paths accept it: `kind(x: Any)` (or `x: Number`), where `Scaled` is reachable, asserting `kind(3) = "plain"` and `kind(Fix16(3)) = "scaled"`.
- (c) The arms `Int` and `Float` name no type, so both paths refuse them, 'Int is undefined.' (F-382, F-379; P-178 removed walk's native objects). The team test predates that. The arms are written `ZZ32 => "int"; RR64 => "float"; else => "other"`. The copied helper is my error, not a gap. Whether the team test is now refused is the record's concern (F-382 has its tests), not this rung's.
- (d) `zeroOf: Object = ZZ32`:
  - Compiled, it stops the code generator, 'Can't compile the number type ZZ32 as a value yet' (R-1082, `XXXNumberTypeAsValueCompiled`), a known gap.
  - Under walk the name prints 0, but R-1082 says that which value the name denotes is not settled. A test must not pin it.

  Written `zeroOf: ZZ32 = 0`, or for `Fix16` its own `zero` constant `Fix16(0)`.

Nothing is new: (a) and (c) are my errors against the rules (P-178, F-379, F-382); (b) compiled is R-1081 and (d) compiled is R-1082.

Report lines:

> `Fix16` is `value object Fix16(raw: ZZ32) extends { Number, Scaled }`. A program's type cannot extend `ZZ32`, a value object: walk refuses it at load and the compile refuses it (F-379, F-388; P-178). Conversions to and from `ZZ32` are written out through `raw`.
> `kind` takes `x: Any`. A clause at the program's trait `Scaled` over a `ZZ32` selector is refused compiled as unreachable (R-1081, CONTESTED), though walk runs it.
> The helper's arms read `ZZ32` and `RR64`. `Int` and `Float` name no type on either path (F-382).
> The zero is the numeral, `zeroOf: ZZ32 = 0`. `ZZ32` named as a value does not compile (R-1082), and under walk the value it denotes is not settled (R-1082), so no test pins it.
> Defects: none new. For FACTS: none. No source file changed.

Sources:
- `explorations/coordinator/tools/facts-extract.sh` (R-1081, R-1082, F-382, P-178; `ledger-find:ZZ32 value print*`): the typecase refusal, the type named as a value, the undefined arm, and the object form.
- `Library/FortressLibrary.fsi` and `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi` (grep for `trait Number`): both `Number` traits are open to a program's type.
- `ProjectFortress/tests/` (listing): to confirm `NumberTypeExtendRefusedWalk` and the number tests named by F-324.
