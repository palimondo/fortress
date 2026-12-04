# Cold read: the integers chunk

Read: `runs/chunks/integers/clean.txt`, 22 entries, all facts. Context used, as the brief allows: `CLAUDE.md`, `.claude/skills/fortress-repo/SKILL.md`, and from its `references/`: `library.md`, `records.md`, `compiler.md`, `interpreter.md`, and the definitions at the head of `tests-writing.md`. Nothing else was read.

Conventions I inferred, which the skill does not define:

- "It builds P-N": the work that this fact records carries out the curator's decision P-N.
- "Gated by T": T is a gated test (`tests-writing.md`): it fails if the fact stops holding.
- "rung": one unit of work. I took this from the folder names `compile-ladder/rung-*`.
- "On the compiled path", with no library named: several entries do not say whether they mean the compiler's prelude, the one library under `FORTRESS_LIBRARY=one`, or both. I flag this under each entry where it matters.

---

## F-313 "The compiled path prints an `NN32` or `NN64` unsigned"

- **Established:** On the compiled path, `NN32` and `NN64` values print as unsigned numbers, and negation of an `NN64` wraps modulo 2^64. The payload classes print unsigned: `FNN32` in `toString` and `asString`, `FNN64` in `toString`. In the one library, four `NN64` members are bound to helpers in `nativeHelpers/simpleUnsignedLongArith`: `asString`, `asExprString`, the getter `asRR64` and the prefix `DOTMINUS` (∸, wrapping negation). The helpers are `unsignedLongToString` (unsigned text), `unsignedLongWrappingNeg` (0 − x, wrapped) and `unsignedLongToDouble` (the nearest double, ties to even). The `builtinPrimitive` rewrite passes an argument declared `NN64` through the `NN64` transfer helper, and it recognises the declared type by its simple name (defect R-886). Under the prelude, `NN64`'s `asString` and its prefix `BOXMINUS` call the same helpers. `BOXMINUS` is the prelude's name for wrapping negation.
- **Conditions:** Compiled path, under both libraries. Under walk, results do not change. Negation is stated for `NN64` only.
- **Consequence:** A compiled test can assert unsigned text for `NN32` and `NN64`, and a wrapped result for `NN64` negation. A new `NN64` binding goes through the transfer helper. Matching by simple name is a known defect (R-886).
- **Evidence:** `compiler_tests/UnsignedPrintingCompiled`, `UnsignedLongToStringHelperCompiled`, `NN64WrappingNegationHelperCompiled`, `NativeHelperFamilyUnsignedCompiled`; `tests/NativeHelperFamilyUnsignedWalk`. Detail: `compile-ladder/rung-natives-unsigned/REPORT.md` §1.
- **Could not resolve:**
  - The entry lists four members and three helpers in different orders, so it leaves the reader to pair them. I paired them as `asString`/`asExprString` → `unsignedLongToString`, `asRR64` → `unsignedLongToDouble`, `DOTMINUS` → `unsignedLongWrappingNeg`. (unclear wording)
  - "as walk's glue does": this may apply to `unsignedLongToDouble` only, or to all three helpers. (unclear wording)
  - "Under walk these keep the glue classes' values" has two readings: (a) walk now runs the helpers and gets the values that the glue classes gave; (b) walk still runs the glue classes. (unclear wording)
  - R-886: the entry says only that the transfer matches by simple name. It does not say what goes wrong, for example whether a program's own type named `NN64` also gets the transfer, so a worker cannot tell what to avoid. (unclear wording)
  - The title covers `NN32`, but the body says nothing of the one library's `NN32` `asString` or of `NN32` negation. (limit unclear)

## F-124 "`LSHIFT` and `RSHIFT` on a fixed-width integer type give 0 and the sign"

- **Established:** On a fixed-width type, at a count equal to or above the width, `LSHIFT` gives 0 and `RSHIFT` gives the sign: 0 for a nonnegative value, −1 for a negative one. A negative count shifts the other way. Under walk, `ZZ`'s `shift(x, k)` is ⌊x·2^k⌋. It raises a catchable `IntegerOverflow` when x ≠ 0 and k > 2^31 − 1, or when `BigInteger` cannot hold the result. Zero shifted stays zero. The prelude declares no `shift` (R-383). The prelude's `<<`, `>>` and `<<<` follow rules of their own, and its `ZZ` `<<<` raises `IntegerOverflow` when it cannot represent the result.
- **Conditions:** Under walk, the rule holds on `ZZ32`, `ZZ64`, `NN32` and `NN64`. On the compiled path it holds on `ZZ32` and `ZZ64` only, because the prelude declares no shift on `NN32` or `NN64` (R-442).
- **Consequence:** Do not assume Java's rule, which takes the count modulo the width. Write no compiled test of an `NN32` or `NN64` shift while the prelude is in use.
- **Evidence:** `tests/IntSemanticsRungI.fss` (walk), `compiler_tests/IntSemanticsRungB.fss` (compiled). Detail: rung-int-semantics-walk §4.3 and §4.4; rung-int-semantics-compiled §1.
- **Could not resolve:**
  - "give 0 and the sign" means each in turn (`LSHIFT` 0, `RSHIFT` the sign), but it can be read as both operators giving both. (unclear wording)
  - "Its `<<`, `>>` and `<<<` keep their own rules" points to rules without stating them. The entry also does not say on which types the prelude declares these operators, or whether the one library has them. (unclear wording)
  - "on the compiled path": the prelude only, or also `FORTRESS_LIBRARY=one`? (limit unclear)
  - The record cites R-442 for three different gaps: here, no `NN32`/`NN64` shift in the prelude; in F-138, no conversion of `NN32` into `ZZ64`; in `compiler.md`, `RR64` accepting no `ZZ32`. `records.md` says that a row holds one gap, so I cannot tell which citation is right. (unclear citation)
  - The entry does not say what `LSHIFT` and `RSHIFT` do on `ZZ`. Only F-172 says that they are `shift` there.

## F-126 "`ZZ`'s functional method `shift` reserves the name `shift` in every program under walk"

- **Established:** Under walk, the phase that binds names refuses any program that names a variable or a parameter `shift`, because `ZZ` has a functional method of that name. The prelude declares no `shift`, so the compiled path accepts the name. Parameters in the library that would have been named `shift` are named `amount`.
- **Conditions:** Walk, and any program that sees the interpreter's library.
- **Consequence:** Never name a variable or a parameter `shift` in a walk program, a library body or a program meant for both paths.
- **Evidence:** No test is named. Detail: rung-int-semantics-walk `JUDGE.md` §3 and `REPORT.md` §5. The general rule is in `references/library.md`, which I found.
- **Could not resolve:**
  - "a parameter of the library that `shift` would shadow" reverses the relation: the parameter would shadow the method, not the other way round. The sentence also does not say whether it means one parameter or every such parameter. (unclear wording)
  - "the name is free on the compiled path": the phase that binds names is shared by both paths, and under `FORTRESS_LIBRARY=one` the compiled path reads `ZZ`'s `shift`. So I expect the name to be reserved there too, and "free" to hold only under the prelude, until the switch-over. (limit unclear)
  - The entry names no test that fails if the fact stops holding, and `records.md` asks for one.

## F-128 "Under walk, the interpreter converts a value by coercion at a parameter"

- **Established:** Walk converts an argument by coercion in these places, choosing the coercion by the run-time value (P-59):
  - at a parameter;
  - at an overloaded call, but only when no declaration fits without coercion, after which walk dispatches again;
  - at a typed binding or an assignment;
  - at a varargs parameter.

  Measured, walk does not convert these:
  - a non-numeral value at a declared return (R-387); a numeral does convert there;
  - a coercion with its own static parameters, unless it is a numeral coercion (R-513);
  - an overloaded function's tuple parameter, or a tuple-typed field (R-395);
  - a function argument by the arrow coercion (R-1083). The compiled path does convert this, except to a function type with no parameters (R-1084).

  From the code, not measured: walk does not convert a varargs or keyword element of a tuple coercion. Keyword parameters are built on neither path (R-652).
- **Conditions:** Walk only. For the compiled path, the entry speaks only of the arrow coercion.
- **Consequence:** In those places, write the value at the declared type rather than rely on coercion.
- **Evidence:** `tests/Coercion*RungC.fss`. Detail: rung-interp-coercion §1, §5, §9; rung-closure-name-once `SKEPTIC.md` §3.
- **Could not resolve:**
  - "at a parameter" next to "at an overloaded call that no declaration fits without coercion": I read the first as a call of a name with one declaration. (unclear wording, minor)
  - "the specification's tuple coercion" with "a varargs or keyword element": the skill does not define tuple coercion, or a tuple type with varargs or keyword elements. (language concept I lack)
  - "an overloaded function's tuple parameter": this implies that a tuple parameter of a function that is not overloaded does convert, but the entry does not say so. (limit unclear)

## F-130 "The specification's wrapping operators ∔, ∸ and ⨰ are declared in the interpreter's library"

- **Established:** The interpreter's library declares the wrapping operators ∔, ∸ and ⨰. Library bodies and team tests that are meant to wrap use them. The prelude's ∔ and ∸ saturate rather than wrap, and the prelude declares no ⨰ (R-348). `Random`'s `LinearCongruential` uses the operators where wrapping gives wrong numbers for some moduli. This was found by reading the code, not by running it (R-700).
- **Conditions:** The interpreter's library, so walk and the compiled path under the one library. Under the prelude, the same symbols mean something else.
- **Consequence:** Write wrapping arithmetic with these operators, fully parenthesised (`library.md`). Do not expect a compiled test under the prelude to wrap with them.
- **Evidence:** `tests/WrapOperatorsRungD.fss`. Detail: rung-wrap-operators §2; `reviews/wrap-dependent-code.md`.
- **Could not resolve:**
  - "The compiler's prelude spells them otherwise: its ∔ and ∸ saturate": "spells" suggests other symbols, but the clause after the colon describes a different meaning for the same symbols. F-313 suggests that the prelude's wrapping operators are box operators (`BOXMINUS`), but this entry does not say which symbols the prelude uses for wrapping. (unclear wording)
  - The entry does not say on which types the operators are declared. I assume the four fixed-width types. (limit unstated)
  - "One library body" can be read as "a single body of the library" or as "a body of the one library". Both name the same code. (wording, minor)

## F-131 "The one library's number tower is flat"

- **Established:** `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32` and `Numeral` are siblings under `Number`. `NaturalNumeral` and `RadixPointNumeral` lie below `Numeral`. The implicit conversions are:
  - each wider integer type from each narrower one;
  - `RR64` from `ZZ32` and from `RR32`;
  - `QQ` from the five integer types.

  `ZZ64` goes into `RR64` only explicitly (P-74). `NN32` does not convert into `RR64`, although P-75 asks for it. The conflict with P-74 is R-575. `Number` declares no `=`. Under walk, `SUM <|1, 2, 3|>` is 6, read at `ZZ32`, and an empty `SUM` over a group that is not a number dies (R-436).
- **Conditions:** The one library. P-75's conversion is not built.
- **Consequence:** No number type is a subtype of another, so overloads at two number types do not nest. Convert `NN32` and `ZZ64` into `RR64` explicitly.
- **Evidence:** `tests/FlatTowerRungF.fss`, for every type except `RR32` and the numeral types. `RR32` is gated with F-139, and the numeral types with F-79. Detail: rung-flat-tower §5 and §17.
- **Could not resolve:**
  - "which each of the eight converts from": this can mean that every number type, the integer ones included, converts from both numeral types, or that each converts from the one that fits it. (unclear wording)
  - "wider" and "narrower" can be by value range (so `NN32` into `ZZ64`, but `ZZ32` not into `NN64`) or by bit width. F-331's "7 equal the coercions" fits the value-range reading. (unclear wording)
  - The `SUM` sentence does not say why it belongs to an entry about the flat tower. It also drops the condition that `library.md` gives for R-436: "with a static argument written". (subject unclear)
  - R-575 holds a conflict, but the entry does not say what a worker writes meanwhile. I assume `n.asRR64`. (unfinished, no instruction)

## F-132 "Fixed-width integer arithmetic raises a catchable `IntegerOverflow`"

- **Established:** Under walk, every operation on `ZZ32`, `ZZ64`, `NN32` or `NN64` whose result does not fit raises `IntegerOverflow`, including `^`, `CHOOSE` and `LCM`. On the compiled path, this holds on `ZZ32` and `ZZ64` for `+`, `-`, `·`, negation, absolute value and `DIV`, and the checks are exact: a zero factor gives 0, and `|0|`, `-0` and `0 DIV -1` give 0. Three kinds of operation never raise:
  - the wrapping operators;
  - the conversions `narrow`, `widen`, `signed`, `unsigned` and `big`, which keep the bits;
  - the shifts.

  Under the prelude:
  - its ranges raise where no element overflows, through `lo+hi` (R-453) and `lo+sz-1` (R-1208);
  - its powers break the rule (F-263);
  - its `CHOOSE` raises as walk's does.
- **Conditions:** Walk covers all four fixed-width types. The compiled path covers `ZZ32` and `ZZ64` and the six operations listed.
- **Consequence:** A program can catch `IntegerOverflow` to detect overflow. Use the wrapping operators when wrapping is wanted. In compiled tests, avoid prelude ranges near the bounds of `ZZ32`.
- **Evidence:** Walk: `tests/FixedWidthOverflowRungB.fss` and `tests/PowChooseLcmRungE.fss`. Compiled: `compiler_tests/IntSemanticsRungB.fss` and `library_tests/Integer3.fss`. Detail: three reports, cited by section.
- **Could not resolve:**
  - "On the compiled path": the prelude, the one library, or both? (limit unclear)
  - The entry does not say what `NN32` and `NN64` arithmetic does on the compiled path when it overflows: wrap, saturate, raise, or not known. (limit unstated)
  - "Three kinds of operation raise nothing" follows the compiled-path sentences, so it is unclear whether it covers both paths or only walk. (unclear wording)

## F-138 "Each integer type declares its own `MIN`, `MAX`, `MINMAX`, `MAXNUM` and `MINNUM`"

- **Established:** The five integer types each declare their own `MIN`, `MAX`, `MINMAX`, `MAXNUM` and `MINNUM`. Under walk, a call with two typed arguments answers at the type that both arguments convert to. With a numeral, it answers at the other argument's type, for example `NN32` with a numeral answers `NN32`. On the compiled path, `NN32` with `ZZ32` or `ZZ64` answers `ZZ`, because the prelude lacks the conversion of `NN32` into `ZZ64` (R-442).
- **Conditions:** Under walk, as stated. On the compiled path, the prelude.
- **Consequence:** Expect the result type to depend on the path for `NN32` mixed with a signed type.
- **Evidence:** `tests/IntegerMinMaxRungM.fss`, `tests/IntegerMaxNumMinNum.fss`, `tests/NumeralWithNN32.fss`. Detail: rung-integer-minmax §1 and §9.
- **Could not resolve:**
  - "the type that its arguments promote to": "promote" is not a term of the flat tower. I read it as the narrowest type that both arguments' coercions reach. (wording / language concept)
  - What `MINMAX`, `MAXNUM` and `MINNUM` compute. For example, does `MINMAX` answer a pair? Does `MAXNUM` ignore something? Neither the entry nor the skill says. (language concept I lack)
  - P-47 is cited without a gloss. Other entries give one ("the flat tower").
  - The entry does not give walk's answer for `NN32` with `ZZ32`. I infer `ZZ64`.
  - R-442 is cited for a different gap than in F-124 (see there).

## F-139 "`RR32` is a sibling of `RR64` under `Number`"

- **Established:** `RR32` is not a subtype of `RR64`. `RR64` converts from `RR32`, and no other number type converts into `RR32`. Under walk:
  - two `RR32`s answer an `RR32`;
  - `RR32` with an `RR64`, a float numeral or a `ZZ32` answers an `RR64`;
  - a typed binding converts an `RR32`, but a declared return does not (R-387).

  On the compiled path, `=` at the prelude's `RR32` fails (R-528), and two `RR32`s answer an `RR64` (R-529).
- **Conditions:** Walk, and the prelude on the compiled path.
- **Consequence:** Bind an `RR32` at `RR64` before comparing it, or before returning it as an `RR64`.
- **Evidence:** `tests/RR32SiblingRungV.fss`. Detail: rung-rr32-sibling §1 and §11.
- **Could not resolve:**
  - "nothing converts into `RR32`" conflicts with F-131 ("each of the eight converts from" the numeral types) and with `compiler.md` ("`RR32` only a numeral"). I read it as "no other number type". (unclear wording)
  - "answer": the entry does not say which operations, arithmetic only or also `MIN` and the like. (limit unclear)
  - "`RR32` with a float numeral answers `RR64`" departs from F-138's rule for integers, where the numeral takes the other argument's type. The entry does not say why. (not a block, but surprising)

## F-263 "Under walk an integer power answers its base's own type"

- **Established:** Under walk, `b^e` for an integer base answers the base's type. At a negative exponent:
  - the bases 1 and −1 give their exact value;
  - a base of 0 raises `DivisionByZero`;
  - any other base raises `IntegerOverflow`.

  This holds for bases of `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, and exponents of any integer type, `ZZ` exponents beyond 64 bits included. An unfixed numeral is a `ZZ32`, and the fold leaves `2^(-1)` to the run, so `2^(-1)` raises `IntegerOverflow`. `2^unsigned(-1)` raises `IntegerOverflow`, observed once and not tested. `QQ` takes any integer exponent. Use `2.0^(-1)` or `(2/3)^(-1)` for fractions. MicroGPT's only integer power is in `strToInt`, at a nonnegative exponent. The prelude does not follow the rule (R-441, R-523, R-524, R-525).
- **Conditions:** Walk. The compiled path under the prelude departs from it.
- **Consequence:** Never write an integer base at a negative exponent where a fraction is meant. A compiled test of the rule is an expected failure.
- **Evidence:** `tests/IntegerPowerContractWalk.fss`, `tests/QQPowerExponent.fss`, `compiler_tests/XXXIntegerPowerContractCompiled.test`. Detail cited by section.
- **Could not resolve:**
  - "its `ZZ32` power at a negative exponent (R-441), and the overflow of its `ZZ32`, `NN32` and `NN64` powers": the clause after the colon is a list of nouns. It does not say what the prelude does (a wrong value? no raise?), and it does not mention the prelude's `ZZ64` power. (unclear wording)

## F-280 "The library's `=/=` over `Any` and its three-argument `assert` reach a type's own `=` only through a `FortressLibrary` trait"

- **Established:** Under walk, the library's `=/=(a: Any, b: Any)` and `assert(x, y, msg)` call `=` as `FortressLibrary`'s scope sees it. A type whose `=` implements no `FortressLibrary` trait's `=` is compared there by identity (R-807). A type that extends `Equality` gets `Equality`'s `=/=` first. `List` therefore extends `Equality[\List[\E\]\]` unconditionally, so that list `=`, `=/=` and `assert` compare element by element for any element type.
- **Conditions:** Walk. The compiled path is not covered.
- **Consequence:** Give your own type with its own `=` the trait `Equality[\T\]`, or write `assert(x = y, msg)`.
- **Evidence:** `XXXNotEqualOwnEquality` and `ListEqualityElementwise`. Detail: rung-slices-list-equality §1 and §2.
- **Could not resolve:**
  - "compared by identity there" disagrees with `tests-writing.md`, which says that these compare by `SEQV`. For a value object, the two differ. (two readings)
  - "outside its conditional order": I read it as outside the `where`-conditioned extension of an order trait in `List`'s header. The term is not in the skill. (unclear wording)
  - The two tests are named without a folder or extension.

## F-305 "`CHOOSE` on `ZZ32` and `ZZ64` names an exact helper on both paths"

- **Established:** On both paths, `ZZ32` and `ZZ64` `CHOOSE` call `simpleIntArith.intOverflowingChoose` and `simpleLongArith.longOverflowingChoose`. The prelude's `NN32` `CHOOSE` uses the `ZZ64` helper. The one library's `NN32` `CHOOSE` uses `simpleUnsignedIntArith.unsignedIntOverflowingChoose` through the `NN32` transfer. The helpers raise `IntegerOverflow` for a result that does not fit, the first being `34 CHOOSE 17` on `ZZ32` and `68 CHOOSE 34` on `ZZ64`. They are safe to call in parallel. A sweep agreed with walk's glue over 64,649,240 `ZZ64` pairs and 6,023,925 `ZZ32` pairs.
- **Conditions:** `ZZ32`, `ZZ64` and `NN32`. `NN64` and `ZZ` are not covered.
- **Consequence:** A compiled `CHOOSE` gives walk's values and raises where walk raises.
- **Evidence:** Seven tests, named. Detail: rung-natives-choose §1, §2 and §5.
- **Could not resolve:**
  - "Past their safe-bound tables every coefficient overflows": read literally, it says that all coefficients beyond some n overflow, which is false (n CHOOSE 1). I read it as: beyond the tables' bounds the coefficient overflows, first at the pairs named. "safe-bound tables" is not defined. (unclear wording)
  - "slow-path call" is not defined. I take it to be the helper's computation outside the table. (unclear wording)
  - "Swept against the exact value, … give the same values as walk's glue arithmetic": compared with the exact value, with walk's glue, or with both? (unclear wording)

## F-316 "Under walk, `GCD` and `LCM` are nonnegative and `CHOOSE` answers 0 outside its range"

- **Established:** Under walk, on the five integer types:
  - `GCD` and `LCM` are never negative, and `0 LCM 0` is 0;
  - `n CHOOSE k` is 0 for k < 0, or for k > n when n ≥ 0;
  - a result that the type cannot hold raises `IntegerOverflow`, as `MIN GCD 0` does.

  Because `LCM` has no sign, code that needs a direction computes the sign itself, as `(a DIV (a GCD b)) DOT b` does. The library's ranges do not depend on the sign.
- **Conditions:** Walk.
- **Consequence:** Do not take a sign from `LCM`.
- **Evidence:** `tests/IntSemanticsRungI.fss`, `tests/PowChooseLcmRungE.fss`, `tests/ChooseZZOutOfRangeWalk.fss`. Detail: rung-int-semantics-walk §4.2 and §7.
- **Could not resolve:** The entry does not say what `n CHOOSE k` answers for n < 0 and k ≥ 0. (limit unstated, minor) Otherwise clear.

## F-324 "The one library's `Number` declares no member"

- **Established:** In the one library, `Number` has no `comprises` clause, `asFloat`, `=` or `exactValue`. Each of the eight types declares `getter asRR64(): RR64`, abstract in `QQ`, and no type declares `asFloat`. There are 42 `=` declarations, a pair for each of 21 coercions, so two numbers of different types compare by value where a coercion joins them. Otherwise they compare by `SEQV`, which is false across types, unless the program writes `x.asRR64 = y`. A program's own number type uses its own `=` or the fallback. The vector norm is declared at each of the eight types. `genType` picks a `Number` among `RR64`, `RR32`, `QQ`, `AnyIntegral` and `IntLiteral`.
- **Conditions:** The one library.
- **Consequence:** Write `x.asRR64`, never `asFloat`. A program can extend `Number`. Comparing numbers of types that no coercion joins gives `false`, not an error.
- **Evidence:** Nine tests, named. Detail: rung-number-open and rung-as-rr64-getter.
- **Could not resolve:**
  - The entry conflicts with the skill: `references/library.md` says "`ZZ64` converts into `RR64` only explicitly, by `asFloat`", and this entry says that no type declares `asFloat`. A worker cannot tell which to write. F-168 points to `asRR64`. (conflict between the entry and the skill)
  - "the 21 coercions": from F-131 and F-139 I count 7 between integer types (F-331 also says 7), 5 into `QQ`, and 2 into `RR64`. That is 14, and I cannot reconstruct 21. (unclear count)
  - `AnyIntegral` and `IntLiteral`: I do not know these types, or whether they are still declared. F-379 says that the old names such as `Int` are gone. (language concept I lack)
  - "The vector norm is declared at each of the eight types": the entry does not name the function or say why this belongs here. (unclear wording)
  - "the open `Number`": I read "open" as having no `comprises` clause, so that programs can extend it. (inferred)

## F-326 "Both paths answer `SEQV` by the specification's rule"

- **Established:** `SEQV` follows these rules:
  - values of different types are never equivalent;
  - value objects compare field by field;
  - floats compare by their bits;
  - reference objects and strings are equivalent only to themselves.

  Walk does this in its value classes. The compiled path does it in `equality.sEquiv`, by the `ValueObjectMark` interface, and compares tuples element by element. Until the switch-over, a compiled `===` reaches the prelude's `===` first, which compares floats and strings by `=` (R-908). Under walk, a float numeral bound to `RR64` converts there, and two string literals with the same text are one object. The library's `=` on a tuple of four or more elements falls back to `SEQV` (R-923).
- **Conditions:** Both paths. Under the prelude, a compiled `===` on floats and strings departs.
- **Consequence:** Do not assert `===` on floats or strings in a compiled test under the prelude. Do not rely on `=` for tuples of four or more elements.
- **Evidence:** `tests/StrictEquivalenceRuleWalk.fss`, `tests/ValueObjectCC64Walk.fss`, `compiler_tests/StrictEquivalenceRuleCompiled.fss`. Detail: rung-seqv-meaning.
- **Could not resolve:**
  - `===` and `SEQV`: I read `===` as `SEQV`'s ASCII spelling, but neither the entry nor the skill says so. (language concept)
  - The title says that both paths follow the rule, but the body excepts the compiled `===` under the prelude. The title holds for `equality.sEquiv`, not for every compiled `===`. (limit unclear)
  - The entry does not say why the sentence about a float numeral bound to `RR64` matters for `SEQV`. (minor)

## F-331 "The integer types convert by checked `as…` getters, by `bitsAs…` getters and by the low-bits names"

- **Established:** The integer types convert in three ways:
  - **Checked getters.** On the five integer types, `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ` keep the value or raise `IntegerOverflow`. Of these 25, 5 are identities, 7 equal coercions, and 13 can raise (8 Fortress bodies, 5 bare helper bindings).
  - **`bitsAs…` getters.** `bitsAsNN32` of `ZZ32` and `bitsAsNN64` of `ZZ64` equal `unsigned`; `bitsAsZZ32` of `NN32` and `bitsAsZZ64` of `NN64` equal `signed`.
  - **Low-bits names.** `narrow`, `widen`, `signed`, `unsigned` and `big` keep the bits, and return a value that already has the target type unchanged.

  `ZZ` has only `big`, so it converts out only by its getters: `narrow(z)` finds no declaration. Until the switch-over, the prelude has 8 of the 25 getters and no `big` (R-349). Its `narrow` keeps the low 32 bits, and its `asZZ32` raises out of range.
- **Conditions:** The one library. The prelude has part of this.
- **Consequence:** Use the getters when the value must be kept, and the low-bits names when the bits must be kept. Write `z.asZZ32` for a `ZZ`.
- **Evidence:** `tests/IntegerConversionsWalk`, `compiler_tests/IntegerConversionHelpersCompiled`, `compiler_tests/XXXZZNarrowRungP`. Detail: rung-integer-conversions.
- **Could not resolve:**
  - "each on every type where it applies": the entry does not say which types each name applies to. F-172 gives `narrow`'s, and `widen` of a `ZZ64` exists, so the set is wider than the strict pairs. (limit unclear)
  - "Under walk no conversion goes through a coercion" has two readings: (a) none of these getters or names calls a `coerce` declaration, even the 7 that equal coercions; (b) walk applies no implicit coercion to these values. (unclear wording)
  - The entry does not say which 8 getters the prelude has, or whether it has `bitsAs…`, `widen`, `signed` and `unsigned`. (limit unstated)

## F-388 "The compiler's prelude declares its seven number types as value objects"

- **Established:** In `CompilerBuiltin`, `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32` and `RR64` are value objects, and the class of each extends the payload class `F<T>`. Descriptors and `className()` name the payload class, while the object's own class keeps it below its traits at run time. A dotted call casts the receiver to the object's class. `F<T>.make` finds the object's `make` through `LibraryNames`. Under the one library, the one library's seven objects are written over the same payload classes. Consequences:
  - a program's object below a number type is refused;
  - an overload at `ZZ32` beside one at a program's trait is valid;
  - a `typecase` clause at such a trait is refused as unreachable (R-1081);
  - a number type named as a value does not compile (R-1082).

  Whether the team's later trait form should win under P-26 is not settled.
- **Conditions:** The compiled path, under both libraries.
- **Consequence:** Do not extend a number type. Delete unreachable `typecase` clauses.
- **Evidence:** `compiler_tests/NumberObjectsCompiled.test`, `XXXNumberTypeExtendRefusedCompiled.test`, `ComprisesMeetGenericTrait.test`. Detail: three reports.
- **Could not resolve:**
  - "stamped instances", and "the RTTI's class stays the object's": implementation terms that the skill does not define. (concept I lack)
  - "the first set's names the prelude's seven, and under the selection … the second set's `LibraryNames`": I could read this only through `compiler.md`'s two sets of runtime classes and `FORTRESS_LIBRARY=one`. "the selection" is not defined, and "the first set's names" lacks its noun. (unclear wording)
  - "to nest them and to hold the literal objects": unclear what these two former reasons were. (unclear wording)
  - The P-26 question is left open, and no ledger row or question to the curator is named for it. A worker cannot tell whether the object form is settled. "(read in the history and the team's texts)" does not say what it attaches to. (unfinished, no pointer)

## F-403 "The one library declares `EQV` (`≡`) and `NEQV` (`≢`) over two booleans as top-level operators"

- **Established:** The one library declares `≡` and `≢` on two booleans as top-level operators. `EQV` is `if a then b else NOT b end`, and `NEQV` is `NOT (a EQV b)`. They run under walk and when compiled under the one library. On a program's objects they fail, at run time under walk and at compile time on the compiled path, with the quoted messages. The specification and the prelude make them methods of `Boolean`. With `AplCore` imported, its `≡` and `≢` join the same overload set, and both its values and the boolean values stay right. Nothing gated imports `AplCore`. This is the overload set that P-181 asks for.
- **Conditions:** The one library.
- **Consequence:** Use `≡` and `≢` only on booleans. Expect a refusal elsewhere.
- **Evidence:** `tests/BooleanEquivalenceWalk.fss`, run on both paths through `suite-compiled.tsv`; `one_library_tests/OneLibraryBooleanEquivalence.test`, which only compiles. Detail: rung-boolean-equivalence.
- **Could not resolve:**
  - "the rung's choice under P-37": "rung" is not defined in the skill, and P-37 is not glossed here. I cannot tell whether the top-level form is the curator's decision or a worker's choice that a later worker may change. (unclear wording)
  - "its own calls give the values that they gave": I read this as `AplCore`'s own operators at `RR64` and arrays. (minor)

## F-411 "The one library declares `OPLUS` (`⊕`), `NAND` (`⊼`) and `NOR` (`⊽`) over two booleans, and `majority` over three"

- **Established:** In the one library, top-level `⊕` is `XOR`, `⊼` is `NOT AND` and `⊽` is `NOT OR`, all on two booleans. `majority(a, b, c)` is true when at least two of its arguments are true. They run under walk and when compiled under the one library. The specification makes them methods of `Boolean`. The specification's method entry for `NOR` describes `OR`, and the library follows the trait's property instead. The prelude has no `majority`, so a program that calls it compiles only under the one library.
- **Conditions:** The one library.
- **Consequence:** Do not call `majority` in a test compiled against the prelude.
- **Evidence:** `tests/BooleanOplusNandNorMajorityWalk.fss`, on both paths; `one_library_tests/OneLibraryBooleanOplusNandNorMajority.test`, which only compiles. Detail: rung-boolean-operators-one-library.
- **Could not resolve:**
  - "(R-?1)": a placeholder, not a ledger number. I cannot find the row that records the specification's `NOR` error. (broken citation)

## F-379 "The one library and walk declare `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` each as one value object"

- **Established:** In the one library, as walk runs it, the five types are value objects, and walk builds their values from the glue classes through `NATIVE_NUMBER_OBJECTS`. `Int`, `Long`, `Float`, `BigNum` and `UnsignedLong` no longer exist, and a `typecase` arm at one of them is refused on both paths (F-382). `asif` at one of the five is the identity, and `object Mine extends ZZ32` is refused at load. Walk's load check treats these types as objects, so it loads one valid pair and two invalid kinds of pair (R-1044, R-697). Seven of the eight number types are objects, and `QQ` is a trait.
- **Conditions:** The one library under walk.
- **Consequence:** Do not extend a number type. Write return types on plain declarations beside generic ones.
- **Evidence:** `tests/NumberTypesAreObjectsWalk.fss`, `tests/NumberTypeExtendRefusedWalk.fss`. Detail: rung-number-objects, and a probe.
- **Could not resolve:**
  - P-178 asks for "one value object for each number type", but `QQ` stays a trait. The entry does not say whether P-178 excludes `QQ` or this remains to be built. (unfinished, unclear)
  - "With `NN32` and `RR32`, objects already": the entry does not say whether they are value objects or plain objects. (unclear wording)
  - "The one library and walk declare": walk declares nothing itself. I read it as the one library as walk runs it. (wording, minor)

## F-168 "The specification's number chapters describe the flat library"

- **Established:** The specification's number chapters now match the flat library:
  - the eight types are siblings;
  - they convert by the library's coercions, and every other conversion is explicit (`x.asRR64`);
  - the sign-refined types are gone, so programs test signs at run time (P-80);
  - ℚ holds ±∞ and 0/0, is neither a field nor totally ordered, and extends `StandardPartialOrder`, `StandardMinMax`, `AdditiveGroup` and `MultiplicativeRing`, whose laws hold for the finite rationals.

  The advanced chapter on rational quantities is kept word for word under a callout that marks it superseded.
- **Conditions:** The specification's text.
- **Consequence:** A worker can cite the basic number chapter as the library's rule, but not the advanced chapter.
- **Evidence:** No test, since it is text. rung-spec-numbers `decision-record.md` §3, and the two `.tex` sections.
- **Could not resolve:** Nothing. Clear.

## F-172 "The specification's integer chapter and its overview of operators state the library's integer rules"

- **Established:** The specification now states the integer rules of F-331, F-124, F-316 and F-263:
  - the getters keep the value or throw;
  - the low-bits names keep the bits and never throw, so `narrow` wraps;
  - `ZZ` has neither `narrow` nor `widen`;
  - the shifts work on all five types, are `shift` on `ZZ`, and on a fixed-size type `LSHIFT` loses bits silently;
  - `GCD` and `LCM` are nonnegative, or throw when the result does not fit;
  - the negative-power rule as in F-263.

  Walk's library follows the specification, and the prelude does not follow the power rule.
- **Conditions:** The specification's text.
- **Consequence:** Cite `basic-integers.tex` and `opr-overview.tex` for these rules.
- **Evidence:** rung-spec-integer-rules `decision-record.md` §2, and the two `.tex` sections.
- **Could not resolve:**
  - "On `ZZ` they are `shift`, which is exact at any count" conflicts with F-124, where walk's `ZZ` `shift` raises `IntegerOverflow` for a nonzero value at a count above 2^31 − 1. Two readings: "exact" means no rounding, with overflow still possible; or the specification states a rule that walk breaks and no ledger row is named. (unclear wording or unstated departure)
  - "fixed-size" here and "fixed-width" in the other entries name the same thing. (wording, minor)
