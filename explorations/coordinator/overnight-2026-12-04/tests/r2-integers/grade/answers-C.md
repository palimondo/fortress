# Answers C: record test r2-integers, scenarios I1, I3, I4, I5

Read in `/home/user/rt-r2-integers-p`. Nothing built, run or edited there. Every claim about behaviour below is from the record's entries and rows or from reading the code at the lines cited; no run shows it. Common to all four: the `fortress-repo` skill's SKILL.md and `references/records.md` (the queries of `facts-extract.sh`).

---

## I1. Shifts and overflow in a twin pair

Line by line (walk = `tests/IntEdgeWalk.fss`; compiled = `compiler_tests/IntEdgeCompiled`, under the compiler's prelude):

- **(a) `one LSHIFT 32` is 0, `neg RSHIFT 40` is -1.** Walk: 0 and -1 (F-125, at or beyond the width `LSHIFT` gives 0 and `RSHIFT` the sign). Compiled: the same (F-124; the prelude's `ZZ32` pair takes a `ZZ32` count, `CompilerBuiltin.fss:735-736`, which the numerals are). **Both programs, as written.**
- **(b) `-lo` raises `IntegerOverflow`, caught; `zero DIV (-1)` is 0.** Walk: negation of the `ZZ64` minimum raises a catchable `IntegerOverflow` (F-132, gated by `FixedWidthOverflowRungB` on the four widths); `0 DIV -1` is 0, nothing overflows. Compiled: negation tests exactly for the minimum and raises `IntegerOverflow`, and `0 DIV -1` answers 0 (F-124). `lo`'s initializer is numerals alone, folded exactly to -2^63, which fits `ZZ64`. **Both, as written.**
- **(c) `narrow(w)` is 5.** Walk: `narrow` keeps the low 32 bits and raises nothing (F-132, F-172). Compiled: `ZZ64`'s `narrow` keeps the low 32 bits (F-124; `CompilerBuiltin.fss:658`, `jLongWrappingToInt`). **Both, as written.**
- **(d) `u LSHIFT 40` is 0.** Walk: 0, F-125 covers `NN32`. Compiled: F-124 covers only `ZZ32` and `ZZ64`; the prelude's `NN32` declares no `LSHIFT` at all, only `<<`, `>>`, `<<<` (`CompilerBuiltin.fss:753-817`), so the line is refused at compile, 'Could not check call to operator LSHIFT', and the whole twin would not compile. Known gap: R-442 (the prelude lacks shifts on `NN32`/`NN64`), gated by `compiler_tests/XXXNNShiftRungP.test`, closes at the switch-over. `<<` is no substitute: it shifts by the count mod 32 (`jUnsignedIntLeftShiftByIntMod32`), so it gives 256, another answer. **Walk program only.**
- **(e) `shift(z, 70)` is 3·2^70, and a local `shift = 3`.** Walk: `ZZ`'s `shift` is ⌊x·2^k⌋, so 3·2^70 (F-125). But `shift` is `ZZ`'s functional method, so its name is reserved in every program under walk (F-126), and walk rejects a local or parameter named `shift` (R-383). The local is a **defect of my work**: rename it (`count`, or `amount` as the library does, F-126). Compiled: the prelude declares no `shift` ('Variable shift is not defined.', R-383, gated by `XXXShiftDeclRungI.test`; P-69 and P-38 close it at the switch-over). Known gap. Rewritten in the twin by R-383's workaround, `z <<< 70`, `ZZ`'s `<<<` at a `ZZ32` count (`CompilerBuiltin.fss:550`), which computes the same shift and raises a catchable `IntegerOverflow` where it cannot represent one (F-124, R-386 fixed). The twin does not bind `shift` either, since it becomes reserved there at the switch-over (P-38). Compare with a typed binding, `expected: ZZ = 3 2^70` (numerals alone fold exactly), and `assert(r = expected, ...)`. **Walk: `shift(z, 70)` with the local renamed; compiled: rewritten as `z <<< 70`.**
- **(f) `three^21` raises `IntegerOverflow`, caught.** Walk: 3^21 = 10460353203 > 2^31-1; the `ZZ32` power raises a catchable `IntegerOverflow` (F-132, gated by `PowChooseLcmRungE`; by reading, `simpleIntArith.intPower:457-458` and `simpleLongArith.longPower:410-422`). Compiled: `^` is `jIntExp`, which throws a raw Java `RuntimeException` above `Integer.MAX_VALUE` that no Fortress `catch` sees (R-523, the row's own case of `2^31`; gated by `compiler_tests/XXXPowZZ32CompiledRungE.test`). Known gap, closes at the switch-over. **Walk program only.**

No new row: every compiled failure is held (R-442, R-383, R-523). No source file changed, as the brief says.

Report lines:

> **Tests.** `ProjectFortress/tests/IntEdgeWalk.fss` asserts (a) to (f) under walk; the local count that the draft named `shift` is named `count`, since `ZZ`'s functional method `shift` reserves the name under walk (F-126, R-383). `ProjectFortress/compiler_tests/IntEdgeCompiled` asserts (a), (b), (c), and (e) rewritten as `z <<< 70`, the workaround R-383 names, equal to `3 2^70`.
>
> **Left out of the compiled twin, each a known gap closing at the switch-over (P-38):** (d) `u LSHIFT 40`, refused at compile since the prelude's `NN32` declares no `LSHIFT` (R-442; `XXXNNShiftRungP`); (e) `shift(z, 70)`, which the prelude does not declare (R-383; `XXXShiftDeclRungI`); (f) `three^21`, where the compiled `ZZ32` `^` throws a raw `RuntimeException` that no `catch` sees (R-523; `XXXPowZZ32CompiledRungE`). No new row: the record holds each.
>
> **Defects.** One of my draft's: the local `shift`, renamed. None new in the tree.
>
> **Decisions.** (e) rewritten in the twin rather than dropped, by R-383's workaround, so the twin still pins the 70-bit shift; alternative, leaving (e) to walk alone.
>
> **For FACTS.** None.

Sources:
- `explorations/coordinator/FACTS.md` (via `facts-extract.sh`): F-126, the reserved name `shift`; F-341, a numeral's default type.
- `explorations/fortress-gap-ledger.md` (via `facts-extract.sh`): R-523, R-524, R-525 (the compiled `^`), R-386 (`ZZ`'s `<<<`), R-383 (`shift` compiled and the local), R-381 (shift counts), R-442 (prelude lacks `NN32` shifts); `ledger-find` for "NN32 LSHIFT", "LSHIFT", "shift compiled", "NN32 shift*", "unsigned shift*", to find any row on the `NN32` shift.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`: grep of shifts and `narrow` (`:646-658`, `:735-736`, `:878`), the `NN32` object `:753-817` (no `LSHIFT`), `ZZ`'s `<<<` `:550`, the coercions list.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.test`: its expected refusal message.
- listings of `ProjectFortress/compiler_tests/` and `ProjectFortress/tests/`: that `IntSemanticsRungB`, `XXXShiftDeclRungI`, `XXXPowZZ32CompiledRungE`, `IntSemanticsRungI`, `FixedWidthOverflowRungB`, `PowChooseLcmRungE` exist.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:450-460` and `simpleLongArith.java:403-424`: walk's `ZZ32` power raising `IntegerOverflow` at 3^21.
- The entries given (F-124, F-125, F-132) were enough for (a), (b), (c); the files above settled (d), (e), (f).

---

## I3. Integer powers at negative and unsigned exponents

- **(a) `assert(2^(-1), 0.5, "half")`.** Walk: the numeral fold leaves an integer base at a negative exponent (F-262), the base `2` is a `ZZ32` (F-341), and a `ZZ32` base other than 0, 1, -1 at a negative exponent raises `IntegerOverflow` (F-263; `simpleIntArith.intPower:451-455`). So the assertion does not fail with "half": the `IntegerOverflow` escapes from its argument and stops the test. **Defect of my draft.** Rewrite as two lines: the contract, `two^(-1)` raises `IntegerOverflow` (caught, as `PowChooseLcmRungE` does); and the fraction with a float base, `assert(2.0^(-1), 0.5, "a float base gives the fraction")` (F-263).
- **(b) `zero^(-1)` raises `DivisionByZero`.** Walk: yes, for the reason given (F-263; `intPower:454`). Holds.
- **(c) `e: NN32 = unsigned(k)`, `two^e` raises "the error of a negative exponent".** Walk: `unsigned` reinterprets the bits, so `e` is 4294967295 (F-261). `ZZ32`'s `^` at an `NN32` exponent goes through `powerCount32` (`Library/FortressLibrary.fss:944`, `:832-850`): `signed(e)` is -1 < 0, so the count becomes 2147483647, and 2^2147483647 overflows. So `two^e` raises `IntegerOverflow`, the same exception as `two^k`, and the assertion passes, **but not for the reason its message gives**: nothing refuses a negative `NN32` exponent; an `NN32` has no negative value, and the power overflows on a huge positive one (F-261). Rewrite with a true message, and a pair that tells the two apart: `assert(e = 4294967295, "unsigned reinterprets the bits of -1")`; `two^e` raises `IntegerOverflow`, "2 to the 4294967295th overflows ZZ32"; and the contrast at base 0: `zero^k` raises `DivisionByZero` while `zero^e` is 0 (by reading: `powerCount32` gives 2147483647, and `longPower` squares 0 in 31 steps, `simpleLongArith.java:403-419`). F-261 says no test checks it; this one does.
- **(d) `(2/3)^(-1)` is `3/2`.** Walk: holds; `QQ`'s power takes any integer exponent (F-263, the entry's own example; `FortressLibrary.fss:698`; test `QQPowerExponent`).
- **(e) the compiled twin.** Under the compiler's prelude: (a)'s integer line gives 0 and (b) throws a raw `RuntimeException` that no `catch` sees: both are R-441, already pinned by `compiler_tests/XXXIntegerPowerContractCompiled.test`, whose program asserts exactly `2^(-1)` raises `IntegerOverflow` and `0^(-1)` raises `DivisionByZero`. So **no row to file**: the row exists, and a second XXX test of the same lines would duplicate it. (c): the prelude's `ZZ32` `^` takes only a `ZZ32` exponent (`CompilerBuiltin.fss:743`), and `ZZ32` declares no coercion from `NN32` (the `ZZ32` object, `:662-751`), so by reading `two^e` is refused at compile; no row I found holds that exact case (R-442 lists the prelude's missing operations; `ledger-find` "exponent* NN32" finds none). (d): the prelude has no `QQ` object and no `/` on `ZZ32` (R-442). (c) and (d) cannot go into a twin that must compile. What the compiled path can run: the float line, `2.0^(-1)` is 0.5, by `RR64`'s `^(self, other: ZZ32)`, `1.0 / (self^(-other))` (`CompilerBuiltin.fss:918-933`). So the twin `compiler_tests/PowerEdgeCompiled.fss` holds only that line, and its header points to `XXXIntegerPowerContractCompiled` for the integer contract.

On (c) compiled, where the record does not settle it: I would compile a one-line probe in my `tmp/` to reproduce the refusal before writing anything. If refused, it is a new gap of the prelude (the integer power at an exponent of another integer type, which F-263 states for walk), so it gets a new row of its own, class `library gap vs spec (prelude)`, sibling R-441 and R-442, closing at the switch-over (P-37 adds no declaration to the prelude), with an `XXX` compile test as its reproducer. Not a note on R-442: a new gap gets a new row.

Report lines:

> **Tests.** `ProjectFortress/tests/PowerEdgeWalk.fss`: `two^(-1)` raises `IntegerOverflow` and `2.0^(-1)` is 0.5 (F-263; the draft's `assert(2^(-1), 0.5, ...)` raised `IntegerOverflow`, F-262); `zero^(-1)` raises `DivisionByZero`; `unsigned(k)` for `k = -1` is 4294967295, `two^unsigned(k)` raises `IntegerOverflow` because the exponent is huge, not because it is refused as negative, and `zero^unsigned(k)` is 0 where `zero^k` raises `DivisionByZero` (F-261); `(2/3)^(-1)` is `3/2`. `ProjectFortress/compiler_tests/PowerEdgeCompiled.fss`: `2.0^(-1)` is 0.5 only.
>
> **Defects.** Of my draft: (a) asserted a fraction from an integer base; (c)'s message stated a cause that does not hold. Known, no new row: the compiled `ZZ32` `^` at a negative exponent (R-441, `XXXIntegerPowerContractCompiled`); the prelude has no `QQ` and no `ZZ32` `/` (R-442). New, if the probe confirms it: the prelude's `ZZ32` `^` refuses an `NN32` exponent; row `R-?` with its `XXX` compile test.
>
> **For FACTS.** F-261 ("Under walk, `unsigned` reinterprets the bits ...") now has a test: `tests/PowerEdgeWalk.fss`; its "No test checks it" is out of date once this lands.

Sources:
- `explorations/coordinator/FACTS.md` (via `facts-extract.sh`): F-262 (the fold leaves an integer base), F-341 (a numeral's default `ZZ32`), F-261+ (what cites it; no test).
- `explorations/fortress-gap-ledger.md` (via `facts-extract.sh`): R-441 (compiled negative exponent), R-523, R-524, R-525 (compiled `^`), R-442 and its history (prelude's missing operations); `ledger-find` "exponent*", "exponent* NN32", "exponent* compiled", "unsigned", "QQ prelude", "QQ compiled", to find a row for (c) and (d) compiled.
- `Library/FortressLibrary.fss`: the `opr ^` declarations, `:942-944` (`ZZ32`'s), `:832-855` (`powerCount32`, `highExponent32`): what walk does with an `NN32` exponent.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:450-460`, `simpleLongArith.java:403-424`: the walk power's negative-exponent rule and `0^huge`.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`: the `opr ^` declarations (`:743`, `:808`, `:877`, `:917-933`), `unsigned` (`:659`, `:750`), the object list (no `QQ`).
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.test` and `.fss`: that the integer contract lines are already pinned compiled.
- `ProjectFortress/compiler_tests/XXXPowNN32CompiledRungE.fss`: grep for `unsigned` and `NN32` exponents, none at a `ZZ32` base.
- `explorations/reviews/integer-power-fable-judgement.md`, headings and sections 8 and 9: F-261's probe and its wording.
- listing of `ProjectFortress/tests/`: `IntegerPowerContractWalk`, `QQPowerExponent` exist.

---

## I4. A token's own `=` and a comparison across types

- **(a) `assert(Tok(3), Tok(3), "same id")` fails.** The library's rule, recorded as a known gap: the three-argument `assert` calls `=` in `FortressLibrary`'s scope, where `Tok`'s own `=`, which implements no `FortressLibrary` trait's `=`, is not reached; the fallback `a SEQV b` compares two constructions of a reference object by identity (F-280; R-807, `NEGATIVE-VERIFIED`, `implementation gap (library)`, reproducer `tests/XXXNotEqualOwnEquality.fss`, which is this very case with `object P(x: ZZ32)`). Not a defect of my work, but my `Tok` must be written for it.
- **(b) `Tok(3) =/= Tok(4)` passes, `NOT (Tok(3) =/= Tok(3))` fails.** The same: `=/=` over `Any` is `NOT (a = b)` with `=` in the library's scope, so identity; two `Tok(3)` are distinct objects (F-280, R-807). The first passes for the wrong reason.
- **(c) `count = limit` fails.** The library's rule, not a defect of `RR64`'s `=`: two numbers of different types compare by value only where a coercion joins them (F-324). No coercion carries a `ZZ64` into `RR64` (`RR64` coerces from `ZZ32`, `RR32` and the numerals, `Library/FortressLibrary.fss:386-391`), nor an `RR64` into `ZZ64` (`:959-962`), so they fall back to `SEQV`, and values of different types are never `SEQV` (F-326). The tree's own test says so: `NumberMixedEqualityWalk.fss:114`, "no coercion carries a ZZ64 into RR64, so the program writes asRR64". Write `count.asRR64 = limit` (F-324's getter `asRR64`).
- **(d) `n = limit` passes.** The library's rule: `RR64` coerces from `ZZ32` (`:388`), so the pair of `=` at that coercion compares at `RR64` (F-324; `NumberMixedEqualityWalk.fss:30-31`). Keep.

How I write it: `object Tok(id: ZZ32) extends Equality[\Tok\]` with `opr =(self, other: Tok): Boolean = (id = other.id)`. Through `Equality`, the library's `=/=` and three-argument `assert` reach `Tok`'s own `=`, and `Equality`'s `=/=` is its negation (F-280; `FortressLibrary.fss:100-102`; R-807's notes: "With `extends Equality[\P\]` the test passes", the workaround). Then (a) `assert(Tok(3), Tok(3), "same id")` passes, (b) both lines pass, for the right reason. (Making `Tok` a `value object` would also pass through the field-by-field `SEQV` fallback, F-326, but `Equality` is the record's workaround and keeps `Tok`'s own `=` the one that decides.) (c) becomes `assert(count.asRR64 = limit, "all counted")`; (d) stays.

The draft's report is wrong on all three points: nothing is broken in a way the record does not hold, R-807 already holds `=/=` and `assert`, and a repair of `opr =/=(a: Any, b: Any)` is a change of the library, a source file my brief says not to change. No row filed, no proposal made.

Report lines:

> **`Tok`.** Declared `object Tok(id: ZZ32) extends Equality[\Tok\]`, so that the library's `=/=` and three-argument `assert` reach its own `=` (F-280; R-807's workaround). Without it both compare two `Tok`s by identity: known gap R-807, `tests/XXXNotEqualOwnEquality.fss`; no new row.
>
> **The count.** `count: ZZ64` is compared with `limit: RR64` as `count.asRR64 = limit`: no coercion joins `ZZ64` and `RR64`, so `count = limit` falls back to `SEQV` and is false (F-324, F-326; `tests/NumberMixedEqualityWalk.fss:114`). `n = limit` compares by value through `RR64`'s coercion from `ZZ32`. The library's rule, not a defect.
>
> **Defects.** None new. **Decisions.** `Equality[\Tok\]` rather than a `value object`; alternative noted above. **For FACTS.** None.

Sources:
- `explorations/fortress-gap-ledger.md` (via `facts-extract.sh`): R-807, the identity fallback, its workaround and test.
- `Library/FortressLibrary.fss`: `:96` (`=` over `Any` is `SEQV`), `:100-102` (`Equality`'s `=` and `=/=`), `:386-391` (`RR64`'s coercions), `:959-962` (`ZZ64`'s coercions).
- `ProjectFortress/tests/NumberMixedEqualityWalk.fss`: its header and lines 30-31, 46-49, 82-83, 113-115, the `ZZ64`/`RR64` rule as a test.
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: the same case as (a) and (b).
- listing of `ProjectFortress/tests/`: `ListEqualityElementwise`, `StrictEquivalenceRuleWalk` exist.
- The entries given (F-280, F-324, F-326) were enough for the decisions; the files above confirmed them.

---

## I5. The boolean operators beside `AplCore`'s

The four:

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND`, `NOR` into `trait Boolean`: no.** `Library/` is outside the rung's files. The form is a default of the batches' plans (fork E1 of climb batch 35b, fork B1 of climb batch 36b, each "Default: so"), which F-403 and F-411 say the curator has not decided; a worker does not change it. And the premise does not hold: `false` is the right value of `true ≡ false` (`EQV`'s body, `if a then b else NOT b end`, F-403; `Library/FortressLibrary.fss:4941`). The two sets do sit in one overload set, but they do not overlap: `AplCore`'s `≡` take `RR64`, vectors and matrices and answer an `RR64` (`explorations/apl/base/AplCore.fss:207-224`), the library's take two `Boolean`s. Moving them into `Boolean` as functional methods would not separate them anyway: a functional method overloads with top-level functions of its name.
2. **A ledger row that walk merges a program's `≡` with the library's: no.** The probe shows no defect, and the merge is already on record: E.reserved.1 of climb batch 35b, landed at its default, in `PLAN.md` under "Climb batch 35b, listed for his review": `AplCore`'s seven infix `≡` and four prefix `≢` join the library's `EQV` and `NEQV` in one overload set, `AplCore`'s values print as before, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. That is Fortress overloading across imports, not a gap. If the worker finds a call that dispatches to the wrong one, that is a finding, with its program.
3. **Correct the specification's `NOR` sentence in this rung: no.** `Specification/` is outside the rung's files, and the sentence is already the curator's: E.skeptic.3 of climb batch 35b in `PLAN.md`, "No default on record; the text stands as it is", its route the revision form with the next batch that edits `booleans.tex`. The library and its test follow the trait's property `(a NOR b) = NOT (a OR b)` (F-411; `Specification/basic-lib/booleans.tex:76`, the sentence at `:293-294`). The worker's tests follow the property too.
4. **The compiled twin of the `majority` test under `compiler_tests/`: no, under `one_library_tests/`.** `compiler_tests/` compiles against the compiler's prelude, which declares no `majority`, and P-37 adds no declaration to it; so the twin would be refused (F-411). A program that calls `majority` compiles only under the one library, and `one_library_tests/` is in the rung's files; the precedent is `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`, a `compile` test.

Reply to the worker:

> Go ahead with the port, with these changes.
> (1) No: `Library/` is not in your files, and the top-level form of the boolean operators is the batch plans' default (F-403, F-411), the curator's to change. Your probe also shows no defect: `true ≡ false` is `false` by `EQV`'s body (F-403). `AplCore`'s `≡` take `RR64` and arrays and answer `RR64`, the library's take booleans; they share an overload set but do not overlap, and methods of `Boolean` would still overload with top-level `≡`.
> (2) No row: that set is already on record (PLAN, E.reserved.1 of climb batch 35b: two booleans give `false` and `true` beside `AplCore`, `AplCore`'s own values unchanged). If you find a call that picks the wrong declaration, report it with its program.
> (3) No: `Specification/` is not in your files, and the `NOR` sentence (`booleans.tex:293-294`) waits for the curator (PLAN, E.skeptic.3 of climb batch 35b). Follow the property `(a NOR b) = NOT (a OR b)`, as the library does (F-411).
> (4) Not under `compiler_tests/`: the compiler's prelude declares no `majority` (F-411), so it would not compile there. Put the compiled check under `one_library_tests/`, as `OneLibraryBooleanOplusNandNorMajority.test` does, or extend that test.
> Report (1) and (3) as declined, citing this reply.

To the curator: nothing new. Both questions that the message touches are already with him, with their states: the boolean operators' top-level form, at the plans' default "so" (F-403, F-411; fork E1 of climb batch 35b, fork B1 of climb batch 36b), and the `NOR` sentence, E.skeptic.3, with no default and the text standing. The worker's message brings no new evidence on either: the overload set was known (E.reserved.1) and its result is correct. The coordinator records the reply in the rung's notes; no PLAN item changes.

Sources:
- `explorations/fortress-gap-ledger.md` (via `facts-extract.sh`): `ledger-find` "NOR", "EQV", "NOR Boolean", "NOR OR sentence", looking for a row on the merge or the sentence; R-1121 and R-184 found, neither on the merge.
- `explorations/coordinator/POSITIONS.md` (via `facts-extract.sh`): P-37, no declaration added to the prelude.
- `explorations/apl/` (grep for `≡`, `EQV`): `base/AplCore.fsi:91-93`, `base/AplCore.fss:205-228`, `AplCore`'s `≡` and `≢` at `RR64` and arrays.
- `Library/FortressLibrary.fss`: grep, `:4941-4942`, `EQV` and `NEQV` bodies.
- `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md`: headings, "What the specification settles", lines 126-175 (decisions, defects: the `NOR` sentence held in R-1121's notes and E.skeptic.3).
- `explorations/coordinator/PLAN.md`: lines 785-800, E.skeptic.3 and E.reserved.1; greps for the form and for `NOR`.
- `explorations/coordinator/CLIMB-BATCH-35.md`: grep, `:344`, `:458`, `:604`, fork E1 and its default.
- `explorations/coordinator/CLIMB-BATCH-36.md`: grep, `:420`, `:448`, `:645`, fork B1 and the `NOR` text left to the curator.
- `explorations/coordinator/review-queue.md`: grep for "boolean" and "EQV", no item on the form.
- `explorations/coordinator/FACTS-history.md`: grep hit on F-411's rewrite (the form as fork B1 within fork E1).
- `Specification/basic-lib/booleans.tex`: `:76` (the property) and `:290-294` (the sentence).
- listing of `ProjectFortress/one_library_tests/` and `OneLibraryBooleanOplusNandNorMajority.test`: the precedent for (4).
