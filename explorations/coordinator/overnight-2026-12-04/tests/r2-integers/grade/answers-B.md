# Record test r2-integers: answers B

Folder read: `/home/user/rt-r2-integers-q`. Record slices printed with `explorations/coordinator/tools/facts-extract.sh --root /home/user/rt-r2-integers-q`. Nothing was built, run or edited, so every claim about a run rests on an entry, a row, a test that pins it, or my reading of the code, as each line says.

---

## I1. Shifts and overflow in a twin pair

Walk follows F-125 and F-132. The compiled twin compiles under the prelude (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss`), which follows F-124 and has the gaps that F-132 and the rows below list. Line by line:

- **(a) `one LSHIFT 32` is 0, `neg RSHIFT 40` is -1.** Walk: 0 and -1 (F-125, `ZZ32` at or beyond its width; `tests/IntSemanticsRungI.fss:36-40` pins the same cases). Compiled: 0 and -1 (F-124; the prelude's `ZZ32` `LSHIFT`/`RSHIFT` take a `ZZ32` count, `CompilerBuiltin.fss:735-736`, and a numeral count reaches them unfolded, `rung-int-semantics-compiled/REPORT.md` section 2). **Both programs, as written.**
- **(b) `-lo` raises `IntegerOverflow`, and `zero DIV (-1)` is 0.** `lo` is a numeral expression, which folds exactly to -2^63 and converts at the typed binding to `ZZ64`. Walk: negating the minimum raises a catchable `IntegerOverflow` (F-132, gated by `FixedWidthOverflowRungB` for negation on the four widths). `0 DIV -1` is 0: the result fits, so F-132 raises nothing, and walk already answered 0 there (`rung-int-semantics-compiled/REPORT.md` section 9). Compiled: the minimum raises `IntegerOverflow`, and `0 DIV -1` answers 0 (F-124; `jLongOverflowingNeg` tests for the minimum exactly, REPORT section 1(c)). **Both programs, as written.**
- **(c) `narrow(w)` is 5.** Walk: `narrow` keeps the low 32 bits and raises nothing (F-132; F-172; F-331). Compiled: the same (F-124; `ZZ64.narrow` is `jLongWrappingToInt`, `CompilerBuiltin.fss:658`). **Both programs, as written.**
- **(d) `u LSHIFT 40` is 0.** Walk: 0 (F-125 covers `NN32`). Compiled: the prelude's `NN32` declares only `<<`, `>>` and `<<<`, with no `LSHIFT` (`CompilerBuiltin.fss:753-817`), and nothing coerces an `NN32` into a type that has `LSHIFT`. So the compile stops with 'Could not check call to operator LSHIFT'. That is a **known gap**, R-442 ("shifts ... on `NN32`/`NN64`"), already pinned by `compiler_tests/XXXNNShiftRungP.test`, and it closes at the switch-over (P-38). **Walk program only.** A refused call stops the whole compile, so this line cannot go into the passing twin.
- **(e) `shift(z, 70)` is 3·2^70; later a local `shift = 3`.** Walk: `shift(3, 70)` is ⌊3·2^70⌋ = 3541774862152233910272 (F-125). However, `ZZ`'s functional method `shift` reserves the name in every program under walk, and walk rejects a local that binds it (F-126; R-383). So the local `shift = 3` makes walk refuse the program. That is a **defect of my draft**: I rename the local, for example `loops = 3`. Compiled: the prelude declares no `shift`, 'Variable shift is not defined.' That is a **known gap**, R-383, pinned by `compiler_tests/XXXShiftDeclRungI.test`, and it closes at the switch-over (P-38). The prelude's `ZZ` `<<<` computes the same shift (R-383's workaround), but it is a prelude-only spelling that the switch-over deletes, so I leave it out. **Walk program only, with the local renamed.** I keep the rename in the compiled twin as well, because from the switch-over `shift` is reserved there too (P-38).
- **(f) `three^21` raises `IntegerOverflow`.** 3^21 = 10460353203 > 2^31 - 1. `three` is a variable, so nothing folds. Walk: a catchable `IntegerOverflow` (F-132, `^` gated by `PowChooseLcmRungE`). Compiled: `^` is `jIntExp`, which is `simpleIntArith.intExp` (`CompilerBuiltin.fss:743`). Above `Integer.MAX_VALUE` it throws a raw `RuntimeException` that no Fortress `catch` sees (`simpleIntArith.java:415-421`). That is a **known gap**, R-523, the same branch as its pinned case `2^31` (`compiler_tests/XXXPowZZ32CompiledRungE.fss:10`); it closes at the switch-over (P-38). **Walk program only.**

Nothing here is new. The record holds each compiled failure, and each already has an `XXX` test, so I add no ledger row and no duplicate `XXX` test. The brief forbids source changes, so none is repaired.

Report lines:

> **IntEdgeWalk / IntEdgeCompiled.** Both programs assert (a) `one LSHIFT 32 = 0`, `neg RSHIFT 40 = -1` (F-124, F-125); (b) `-lo` raises a caught `IntegerOverflow`, and `zero DIV (-1) = 0` (F-124, F-132); and (c) `narrow(w) = 5` (F-124, F-331). Three lines are in the walk program only:
> - (d) `u LSHIFT 40 = 0`: the prelude declares no `NN32` `LSHIFT`, R-442, pinned by `XXXNNShiftRungP`.
> - (e) `shift(z, 70) = 3541774862152233910272`: the prelude declares no `shift`, R-383, pinned by `XXXShiftDeclRungI`.
> - (f) `three^21` raises a caught `IntegerOverflow`: the prelude's `^` throws a raw `RuntimeException` above `Integer.MAX_VALUE`, R-523, pinned by `XXXPowZZ32CompiledRungE`.
>
> All three close at the switch-over (P-38), when the compiled twin can take them.
>
> **Defects.** One in my draft: the local `shift = 3` binds the name that `ZZ`'s `shift` reserves under walk (F-126, R-383). It is renamed `loops` in both programs. No new defect of the tree.
>
> **For FACTS.** None.

Sources:
- `explorations/coordinator/FACTS.md` (F-124, F-125, F-126, F-130, F-132, F-305, F-331, via facts-extract): the rules on each path, and the entries that F-132 cites.
- `explorations/fortress-gap-ledger.md` (R-335, R-381, R-383, R-386, R-441, R-442, R-523, R-524, R-525, and ledger-find for `LSHIFT`, `NN32 LSHIFT`, `NN32 shift*`, `unsigned shift*`): which compiled failures are known, and their tests.
- `explorations/compile-ladder/rung-int-semantics-compiled/REPORT.md` sections 1, 2 and 9: the compiled shift, negation, `DIV` and `narrow` natives; numeral counts not folded; walk's `0 DIV -1`.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (`:577-579`, `:646-658`, `:662-663`, `:735-750`, `:753-817`): the prelude's shift, `narrow` and `^` declarations, its coercions, and that `NN32` lacks `LSHIFT`.
- `ProjectFortress/src/com/sun/fortress/nativeHelpers/simpleIntArith.java:390-421`: what `intExp` does with 3^21.
- `ProjectFortress/compiler_tests/XXXNNShiftRungP.fss` and `.test`: the existing pin of the `NN32` `LSHIFT` refusal.
- `ProjectFortress/compiler_tests/XXXPowZZ32CompiledRungE.fss` and `.test`: the existing pin of R-523.
- `ProjectFortress/compiler_tests/` (listing of the `XXX` tests): `XXXShiftDeclRungI` exists for R-383.
- `ProjectFortress/tests/IntSemanticsRungI.fss:35-60`: walk's gated shift cases, and the form of their assertions.

---

## I3. Integer powers at negative and unsigned exponents

What walk does with each line, and whether the assertion holds for the reason its message gives:

- **(a) `assert(2^(-1), 0.5, "half")`.** The fold leaves an integer base at a negative exponent (F-262), and the numeral 2 is a `ZZ32` under walk (F-341). So `2^(-1)` is `ZZ32`'s power at -1, which raises `IntegerOverflow` (F-263, P-153). The assertion never compares anything: the uncaught `IntegerOverflow` stops the test. **It does not hold.** This is the library's rule, not a defect. I rewrite it as two lines: `assert(2.0^(-1), 0.5, "a float base gives the fraction")` (F-263), and `assert(overflows(fn () => two^(-1)), "an integer base other than 0, 1, -1 at a negative exponent raises IntegerOverflow")`, with the catching helper that `tests/IntegerPowerContractWalk.fss:5-11` uses.
- **(b) `zero^(-1)` raises `DivisionByZero`.** **It holds**, for its reason (F-263). I write it with a catching helper like `dividesByZero` (`IntegerPowerContractWalk.fss:13-18`).
- **(c) `e: NN32 = unsigned(k)`, then `two^e` raises "the error of a negative exponent".** `unsigned` reinterprets the bits, so `e` is 4294967295, not a negative number (F-261, F-172). Walk's `ZZ32` power at an `NN32` exponent maps a value whose sign bit is set to the top exponent 2147483647 (`Library/FortressLibrary.fss:838`, `:944`). So `two^e` is 2 to a huge **positive** power, which raises `IntegerOverflow` (F-261). The assertion **holds, but not for the reason its message gives**. The error class only coincides with `two^k`'s, and there is no "negative NN32 exponent". I rewrite it with a true message and add the value check: `assert(e, 4294967295, "unsigned reinterprets the bits of -1")` and `assert(overflows(fn () => two^e), "2 to the NN32 4294967295 overflows; unsigned(-1) is no negative exponent")`. F-261 says that no test checks it, so this line becomes its first test (hand-over below).
- **(d) `(2/3)^(-1)` is `3/2`.** **It holds**, for its reason: a rational base gives the fraction (F-263; the same assertion is already at `IntegerPowerContractWalk.fss:93`). I keep it, citing that test.

The compiled twin follows the prelude, which has no `QQ`, no `/` on `ZZ32`, and only `ZZ32`'s `^(self, other: ZZ32)` (`CompilerBuiltin.fss:743`):

- (a), float half: **goes in.** `RR64`'s `^` at a `ZZ32` exponent computes `1.0 / (self^(-other))` for a negative exponent (`CompilerBuiltin.fss:917-933`), so 0.5. By reading; the run would show it.
- (a), integer half, and (b): **stay out.** The prelude's `^` answers 0 at `2^(-1)` and throws a raw `RuntimeException` at `0^(-1)`. That is R-441, already recorded and pinned by `compiler_tests/XXXIntegerPowerContractCompiled.test`, which asserts exactly these two cases. **I file no row for (b)**: what it would show is R-441, and a second row would be a duplicate. My expectation in (e) was wrong on that point. A passing twin also cannot hold an assertion that fails.
- (c): **stays out.** No prelude `^` takes a `ZZ32` base with an `NN32` exponent, and `ZZ32` coerces from numerals only (`CompilerBuiltin.fss:662-663`, `:743`), so I expect the compile to stop at the call. This breaks the contract that F-263 and P-153 state: an exponent of any integer type, and an answer at every exponent. My ledger searches (`exponent`, `unsigned exponent`, `operator ^`) find no row for it; R-381 is the shift analogue, and R-442 lists other missing prelude operations but not this one. So this is the one row I file, once a compile probe has shown the refusal and its message (by reading only so far). The row: class `library gap vs spec (prelude)`, siblings R-441, R-442 and R-381; it closes at the switch-over (P-38); reproducer `compiler_tests/XXXPowerUnsignedExponentCompiled.test` in the form of `XXXNNShiftRungP` (`compile`, `compile_err_contains=` the probe's message). The record does not settle whether a compile against the one library (`FORTRESS_LIBRARY=one`) accepts it. I would compile the probe that way too and say in the row which paths show the gap.
- (d): **stays out.** The prelude has no `QQ` and no `ZZ32` `/` (R-442). That is a missing type, not a break of the power's contract, so I file no row.

Report lines:

> **PowerEdgeWalk.** Each assertion holds under walk, for the reason its message gives:
> - `2.0^(-1) = 0.5` (F-263).
> - `two^(-1)` raises a caught `IntegerOverflow`. The draft's `assert(2^(-1), 0.5)` stopped there, because the numeral 2 is a `ZZ32` and the fold leaves a negative exponent (F-262, F-263, F-341).
> - `zero^(-1)` raises a caught `DivisionByZero` (F-263).
> - `unsigned(k) = 4294967295`, and `two^unsigned(k)` raises a caught `IntegerOverflow`, as 2 to a huge positive exponent, not as a negative one (F-261).
> - `(2/3)^(-1) = 3/2` (F-263).
>
> **PowerEdgeCompiled** (prelude) asserts only `2.0^(-1) = 0.5`. Under the prelude, the integer negative-exponent cases are R-441, pinned by `XXXIntegerPowerContractCompiled`; the rational case is R-442 (no `QQ`).
>
> **Defects.** One new: the prelude's `ZZ32` `^` refuses an `NN32` exponent. It is R-new, with its `XXX` test, and its message is quoted from the probe. Two in my draft: the integer `2^(-1)`, and the false message of (c).
>
> **For FACTS.** F-261 now has a test, `tests/PowerEdgeWalk.fss`. Its line "No test checks it" no longer holds.

Sources:
- `explorations/coordinator/FACTS.md` (F-261, F-262, F-263, F-341, via facts-extract): the numeral's type, the fold at a negative exponent, the walk contract, and the unsigned reinterpretation.
- `explorations/coordinator/POSITIONS.md` (P-153, P-38): the contract on both paths, and the prelude not being repaired.
- `explorations/fortress-gap-ledger.md` (R-441, R-442, R-523, R-524, R-525, R-381; ledger-find `exponent`, `QQ prelude`, `unsigned exponent`, `rational compiled`; grep for `operator ^` and `exponent` with `compiled`/`prelude`): which compiled failures are known, and the absence of a row for an `NN32` exponent.
- `ProjectFortress/tests/IntegerPowerContractWalk.fss` (`:1-90`, `:93-94`, `:103`): the existing walk cases, the catching helpers, `(2/3)^(-1)` and `2.0^(-1)`.
- `ProjectFortress/tests/QQPowerExponent.fss`: the `QQ` power's form.
- `ProjectFortress/compiler_tests/XXXIntegerPowerContractCompiled.fss` and `.test`: R-441's pin, which covers (a) and (b) compiled.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` (`:743`, `:750`, `:808`, `:877`, `:910-933`; grep for `QQ`, `opr /`, `unsigned`) and `CompilerBuiltin.fsi` (grep for `QQ`, `unsigned`): the prelude's powers, its `unsigned`, and its missing `QQ`.
- `Library/FortressLibrary.fss` (`:832-850`, `:942-944`; grep for `opr ^`): walk's mapping of an `NN32` exponent to 2147483647.

---

## I4. A token's own `=` and a comparison across types

What each of the four shows:

- **(a) `assert(Tok(3), Tok(3), "same id")` fails.** This is the library's rule, and a known gap (F-280, R-807). The three-argument `assert` calls `=` in `FortressLibrary`'s scope (`Library/FortressLibrary.fss:310`). `Tok`'s `=` implements no `FortressLibrary` trait's `=`, so the call falls back to `opr =(a:Any, b:Any) = a SEQV b` (`:96`). `Tok` is a reference object, so two constructions are never `SEQV` (F-326). R-807 records exactly this, with `object P(x: ZZ32)`, and pins it with `tests/XXXNotEqualOwnEquality.fss`. It is a defect of my test as written, not something new.
- **(b) the first line passes and the second fails.** Same cause. `Tok(3) =/= Tok(4)` passes **for the wrong reason**: `=/=` over `Any` is `NOT (a = b)` by `SEQV` (`:98`), so it would be true for equal ids too. That is why `NOT (Tok(3) =/= Tok(3))` fails. Also F-280 and R-807.
- **(c) `assert(count = limit, "all counted")` fails.** This is the library's rule, not a defect of `RR64`'s `=`. Two numbers of different types compare by value only where a coercion joins them (F-324). `RR64` declares no coercion from `ZZ64` (`Library/FortressLibrary.fsi:296-299`), so `count = limit` falls back to `SEQV`, and values of different types are never equivalent (F-326). `tests/NumberMixedEqualityWalk.fss:114` states it: "no coercion carries a ZZ64 into RR64, so the program writes asRR64".
- **(d) `assert(n = limit, "all counted")` passes.** This is the library's rule, and correct: `RR64` coerces from `ZZ32`, so the two compare at `RR64` (F-324; `NumberMixedEqualityWalk.fss:30-31`).

How I write them: `object Tok(id: ZZ32) extends Equality[\Tok\]` with the same `opr =`, which is R-807's workaround and `List`'s precedent (F-280). Then the three-argument `assert` and `=/=` reach `Tok`'s `=` through `Equality`, whose `=/=` is `NOT (self = other)` (`FortressLibrary.fss:100-103`). The lines become:
- (a) `assert(Tok(3), Tok(3), "same id, by Tok's own =")`.
- (b) `assert(Tok(3) =/= Tok(4), ...)` and `assert(NOT (Tok(3) =/= Tok(3)), ...)`. Both now pass for the reason they give.
- (c) `assert(count.asRR64 = limit, "all counted")`, the written conversion that F-324 names. Or, better for a table of counts, compare at the integer type: `assert(count, 50, ...)`.
- (d) unchanged.

I considered `value object Tok`, which would make the `SEQV` fallback compare field by field (F-326). I did not take it: the test is about `Tok`'s own `=`, and the fallback would bypass it.

I do not file a row: R-807 holds the gap. I do not propose changing `opr =/=(a: Any, b: Any)`: my brief says "Change no source file of the tree", and the repair belongs to R-807's owner, with no decision of the curator on record that I found. I drop the draft's two claims.

Report lines:

> **TokenTableWalk.** `Tok` extends `Equality[\Tok\]`. Without it, the library's three-argument `assert` and `=/=` compare two `Tok`s by identity (F-280; known gap R-807, pinned by `XXXNotEqualOwnEquality`), and `Tok(3) =/= Tok(4)` passed only because no two `Tok`s are `SEQV`. With it, `assert(Tok(3), Tok(3))`, `Tok(3) =/= Tok(4)` and `NOT (Tok(3) =/= Tok(3))` pass by `Tok`'s own `=`.
>
> `count = limit` for `count: ZZ64` and `limit: RR64` is `false` by the library's rule, not a defect of `RR64`'s `=`. No coercion carries a `ZZ64` into `RR64`, so the comparison falls back to `SEQV` (F-324, F-326; `NumberMixedEqualityWalk:114`). The test writes `count.asRR64 = limit`. `n = limit` for `n: ZZ32` compares by value through `RR64`'s coercion from `ZZ32`, and stays.
>
> **Defects.** None new. R-807 is known.
>
> **Decisions.** `Equality[\Tok\]` over a `value object`, for the reason above.
>
> **For FACTS.** None.

Sources:
- `explorations/coordinator/FACTS.md` (F-280, F-324, F-326, via the brief's quotations and a grep of FACTS): the quoted rules. The entries given were enough for the decision; the files below confirm the details.
- `explorations/fortress-gap-ledger.md` (R-807, via facts-extract): the known gap and its workaround.
- `ProjectFortress/tests/XXXNotEqualOwnEquality.fss`: R-807's pin, the same shape as `Tok`.
- `ProjectFortress/tests/NumberMixedEqualityWalk.fss` (`:4`, `:30-31`, `:114`): `ZZ32` against `RR64` by coercion, and `ZZ64` needing `asRR64`.
- `Library/FortressLibrary.fss` (`:96-103`; grep for `^assert`, `opr =/=`): the fallback `=`, `=/=` over `Any`, `Equality`'s `=/=`, and the three-argument `assert` at `:310`.
- `Library/FortressLibrary.fsi` (`:73-76`, the `coerce` lines `:296-299` of `RR64`): `Equality`'s shape, and `RR64`'s coercions (from `ZZ32`, `RR32` and the numerals, not `ZZ64`).
- `explorations/compile-ladder/rung-number-open/REPORT.md` (lines 1-30): the pairs of `=` per coercion.

---

## I5. The boolean operators beside `AplCore`'s

Decisions:

1. **Move `EQV`, `NEQV`, `OPLUS`, `NAND` and `NOR` into `trait Boolean`: no.**
   - The form is the open fork E1 (F-403) and its extension B1 (F-411). The curator has not decided it, and the record keeps the top-level form as the rungs' default. `Library/` is also outside the worker's files.
   - The move would not achieve its aim. A functional method overloads with top-level declarations of its name, and every visible declaration of a name is one overload set (F-429, P-181). Making them methods would not separate the library's `≡` from `AplCore`'s.
2. **File a row that walk merges a program's `≡` with the library's: no.** The merge is the language's rule (F-429, P-181), not a gap. The output is also right: `true ≡ false` is `false`. Dispatch chose the library's boolean `EQV` (`Library/FortressLibrary.fss:4941`), and `AplCore`'s `≡` over `RR64` and arrays is untouched (`explorations/apl/base/AplCore.fss:207-224`). The record already holds this observation: F-429, and PLAN's E.reserved.1 of climb batch 35b's rung E. On the base, the boolean call stopped with 'Failed to find any matching overload'. One warning the record gives: that run was on a filled cache. On an empty cache, walk refuses a program that imports `AplCore` at load, at `AplCore`'s `<` beside `StandardPartialOrder`'s, 'fails the Meet Rule' (R-342, F-429). That gap, not `≡`, is what can stop the probe. F-429 also says that the walk claim has no test. A test in `ProjectFortress/tests/` that declares its own `≡` over `RR64` beside the library's, and asserts `t ≡ f` is `false` and `t ≢ f` is `true`, would gate it, within the worker's files.
3. **Correct the specification's `NOR` sentence in this rung: no.** That correction is the curator's open question (R-1253; PLAN, E.skeptic.3 of climb batch 35b's rung E), with no default on record: the text stands. Its route is the revision form, with the next batch that edits `Specification/basic-lib/booleans.tex`. `Specification/` is also outside the worker's files. The library already follows the property `NOT (a OR b)` (F-411).
4. **A compiled twin of the `majority` test under `compiler_tests/`: no.** `compiler_tests/` compiles against the prelude, which declares no `majority` (F-411; no `majority` in `CompilerBuiltin.fss`/`.fsi`), so the twin would fail to compile. `majority` already runs compiled under the one library: `tests/BooleanOplusNandNorMajorityWalk.fss` is in the gate's compiled suite list with `one` (`compile-ladder/gate/suite-compiled.tsv:25`), and `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test` compiles it. If the worker's test checks something new, it goes in `ProjectFortress/tests/`, with a compile-only twin in `one_library_tests/` if wanted. Adding it to the gate's suite list is outside the worker's files: name it in the report for the coordinator.

Reply to the worker:

> Thanks. Go ahead with the port, but none of the four as proposed:
>
> (1) No move into `Boolean`. The top-level form is the open fork E1/B1 (F-403, F-411); it stays at its default until the curator decides, and `Library/` is not in your files. The move would not separate the sets anyway: a functional method overloads with top-level declarations, and all visible declarations of a name form one set (F-429, P-181).
>
> (2) No row. `t ≡ f` printing `false` is correct: dispatch ran the library's boolean `EQV`, and `AplCore`'s `≡` keeps its values. That is F-429. Watch R-342: on an empty cache, walk refuses a program that imports `AplCore` at load, 'fails the Meet Rule', at `AplCore`'s `<`. If you want the walk claim gated, add a test in `ProjectFortress/tests/` with your own `≡` over `RR64` beside the library's, asserting `t ≡ f` is `false` and `t ≢ f` is `true`.
>
> (3) Leave `booleans.tex` alone. The `NOR` sentence is the curator's open question (R-1253), and `Specification/` is not in your files.
>
> (4) No `compiler_tests/` twin. The prelude has no `majority`, so it would not compile. `BooleanOplusNandNorMajorityWalk` already runs compiled under the one library through the gate's suite list. Put your test in `ProjectFortress/tests/`, add a compile-only `one_library_tests/` twin if you want one, and name in your report any test that should join `suite-compiled.tsv`.

To the curator: nothing new. Both questions are already on record, and the worker's probe adds no evidence: its output is the one that F-429 and PLAN's E.reserved.1 already record.
- Fork E1/B1, top-level operators against methods of `Boolean`: default as landed, top-level (F-403, F-411; the rungs' REPORTs, "Decisions", decision 1).
- The `NOR` sentence: default, the text stands until the next batch that edits `booleans.tex` (R-1253; PLAN, E.skeptic.3).

At most, I would add a note to those two existing items that the APL track met them, with the same defaults.

Sources:
- `explorations/coordinator/FACTS.md` (F-403, F-411 as quoted; F-429 at `:176`, found by grep for `AplCore` and `EQV`): the merge into one overload set, the observed `false`/`true`, and the empty-cache refusal (R-342).
- `explorations/coordinator/POSITIONS.md` (P-37, P-181, via facts-extract): no prelude declarations, and every visible declaration of a name in one set.
- `explorations/fortress-gap-ledger.md` (R-1253, via facts-extract): the `NOR` sentence, which is the curator's open question with no default.
- `explorations/coordinator/PLAN.md:790-800`: E.skeptic.3 and E.reserved.1 of climb batch 35b's rung E, the existing curator items.
- `explorations/coordinator/review-queue.md` (grep for the forks and the rungs): whether fork E1/B1 is already queued. Found only other batches' E1/B1, so the fork's place for the curator is the rungs' REPORTs and F-403/F-411.
- `explorations/compile-ladder/rung-boolean-operators-one-library/REPORT.md`, "Decisions": fork B1 and the `NOR` body.
- `explorations/apl/base/AplCore.fss` and `.fsi` (grep for `≡`, `≢`): `AplCore`'s overloads over `RR64` and arrays.
- `Library/FortressLibrary.fss:4941-4942`: the library's boolean `EQV` and `NEQV`.
- `ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss` and `.fsi` (grep for `majority`): the prelude has no `majority`.
- `explorations/compile-ladder/gate/suite-compiled.tsv:24-25`: the boolean tests compiled under the one library.
- `ProjectFortress/one_library_tests/` (listing): the existing compile-only twins.
