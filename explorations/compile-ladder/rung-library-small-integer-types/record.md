# Rung I's record lines (climb batch 42c)

## Findings

1. **The 8- and 16-bit integer types are built on both paths.** `ZZ8`, `ZZ16`, `NN8` and `NN16` are value objects of
   FortressBuiltin extending `AnyIntegral` and `Integral[\T\]` (ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:197,
   :262, :330, :398), each value an int within its type's range, sign-extended for ZZ8 and ZZ16 and zero-extended for
   NN8 and NN16, in walk's `FSmallInteger` classes and the compiled payload classes `runtimeValues/FZZ8.java` …; every
   operation a `builtinPrimitive` binding of a helper of `nativeHelpers/simpleByteArith`, `simpleShortArith`,
   `simpleUnsignedByteArith` or `simpleUnsignedShortArith` (over `SmallIntegers`), or of ZZ32's `simpleIntArith` for
   `=`, `<`, `BITAND`, `BITOR` and `BITXOR`. Holds under walk and compiled with `FORTRESS_LIBRARY=one`; not under the
   compiler's prelude, which declares none. Evidence: `tests/SmallIntegerTypes.fss` (walk, and compiled: compile
   rc 0, run prints PASS), the families IntegerConversionsWalk, SaturatingOperatorsWalk, WrapOperatorsRungD,
   DoubleStruckNumberAliases, NumeralDispatchCacheWalk, NumberTypeAsValueSmallRefusedWalk and
   NumeralOutOfRangeSmallIntegers. Means: R-1526 closes; the representation table's byte and short kinds (rung C1,
   P-196) replace the int form later.
2. **The four types convert into each wider integer type, ZZ and QQ implicitly, and into RR32 and RR64 only by
   `asRR64`.** 23 coercions: ZZ16 from ZZ8 and NN8; NN16 from NN8; ZZ32 and ZZ64 from all four; NN32 and NN64 from NN8
   and NN16; ZZ and QQ from all four (Library/FortressLibrary.fsi:405, :606, :695, :785; FortressBuiltin.fsi). A call
   over two of them runs at the narrowest type into which both coerce, unique for every pair (ZZ8 + NN8 at ZZ16, ZZ16
   + NN16 at ZZ32; SmallIntegerTypes). The eight float edges are not built (fork X26): the draft row NEW-I-1.
3. **Walk's dispatch cache tells apart integer numerals by their fit to ZZ8, NN8, ZZ16 and NN16.** Under walk a
   numeral's choice is cached by its default type and its fit to the unsigned type of its width; a declaration at an
   8- or 16-bit type takes one numeral of a default and refuses another (200 and 300 at NN8). The key now holds the four
   fits (interpreter/evaluator/values/Numerals.java:1220, `smallRangeKey`). Evidence: `tests/NumeralDispatchCacheWalk.fss`,
   which on a build without the key element fails, 'Type mismatch returning 300:ZZ (type ZZ) at the declared return
   type NN8'. Means: a later number type with a range narrower than its numerals' default needs its fit in the key.
4. **ReflectiveQuickCheck's `genType` draws a type that `AnyIntegral` comprises, so each integer type needs a row in
   `genFromType`'s table.** With `AnyIntegral` comprising the four and no row, the team's
   `tests/ReflectiveQuickCheckTest.fss` failed in the walk suite, 'can't find a generator for' the type; the rows
   (Library/ReflectiveQuickCheck.fss:161-164) take `genZZ`, as NN32's and NN64's do, which gives a ZZ value for the
   type, a flaw that the table had before (read in the code; no run shows it).
5. **`IntegerConversionsWalk` and `WrapOperatorsRungD`, which hold the four types' getter and wrapping cases, do not
   compile under the one library for rows of their own**, R-1293 (their `shown`'s `else` arm reads `asString` on
   `Any`) and R-1277 (WrapOperatorsRungD's `ZZ64` and `NN64` shifts by a numeral, the same four errors on the base's
   code). A probe copy of each with those lines written around passes compiled. R-1293's notes have 35 characters
   left, so the fact goes to no row; the gate's step 7 takes the two once R-1293 and R-1277 are fixed.
6. **No helper that a binding of the four types names answered wrongly at a bound**: none was fixed (P-38's case did
   not arise).

7. **(The skeptic's.) Compiled against the one library, an integer numeral left of an integer operator is converted
   into the right operand's type, which cannot hold it** (NEW-I-2, a defect of the base): `5000000000 + u` for `u: NN32`
   prints the `NN32` 705032904 at 47ec9dd496, where walk prints the `ZZ64` 5000000200; with the four types the
   numeral's value passes into the type's helper, which raises, `300 + c` for `c: NN8` raising `IntegerOverflow` where
   walk gives the `ZZ32` 500. The numeral on the right runs the wider type's operator on both paths.

## For FACTS

**The 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` are FortressBuiltin's value objects, declared as
`NN32` is, on walk and on the compiled path under the one library.** Each value is an int within its type's range;
each operation is a `builtinPrimitive` helper binding that raises `IntegerOverflow` past the range, with the wrapping
and saturating forms; the checked getters run among the nine integer types, with `bitsAs…` at each width; each wider
integer type, `ZZ` and `QQ` coerces from each narrower new type, and no coercion carries them into `RR32` or `RR64`
(NEW-I-1, awaiting the answer of review-queue items 21 and 281). Limits: no `narrow`, `widen`, `signed`, `unsigned`, `big`
or `partitionL` on them (item 677); `array1`, `array2` and the vector norm give no `Vector` at them; the compiler's
prelude declares none. Test: `tests/SmallIntegerTypes.fss`. Detail:
`explorations/compile-ladder/rung-library-small-integer-types/REPORT.md`, section 1.

## Rows

- **R-1526 closes** with `SmallIntegerTypes` (the gather's `ledger.py close 1526 --commit db7276ebfc --test SmallIntegerTypes`).
- **NEW-I-1**, in the section of R-575 ("2. Types: generics, static parameters, inference and coercion"), checked by
  `ledger.py check --rows` but for its number:

| NEW-I-1 | the 8- and 16-bit integer types `ZZ8`, `ZZ16`, `NN8` and `NN16` declare no implicit coercion into `RR32` or `RR64`, though every value of each is exact in both, as the curator's rule makes an exact conversion implicit | CONTESTED | design limit (library) | `basic/conversions-coercions.tex`, "Principles of Coercion" | ProjectFortress/tests/SmallIntegerTypes.fss | climb batch 42 rung I | siblings: 575. With the eight edges a `ZZ8` or `ZZ16` with an `NN16` reaches `ZZ32` and `RR32`, neither coercing into the other: each operator both declare is 'Ambiguous coercion', and a generic call takes its bound, against the same rule's promotion to the narrowest common type. The team's sources do not settle it (`explorations/reviews/small-types-float-coercions-2026-12-19.md`); the overloading rules of a component's declarations (`basic/components/source-code.tex`, "Import Statements") do not, since the edges refuse calls, not declarations. Waits with R-575 on review-queue items 21 and 281; `dMax.asRR64` in the test writes the conversion. |

- **NEW-I-2** (the skeptic's), in the section of R-1449 ("7. Numerals, floats and comparisons"), a defect of the
  base that the four types reach, checked by `ledger.py check --rows` but for its number:

| NEW-I-2 | compiled against the one library, an integer numeral left of an integer operator is converted into the right operand's type, which cannot hold it: `5000000000 + u`, `u: NN32`, gives the `NN32` 705032904 and `300 + c`, `c: NN8`, raises `IntegerOverflow`; walk: the `ZZ64` 5000000200, the `ZZ32` 500 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/literals.tex`, "Literals" | none | climb batch 42 rung I's skeptic | siblings: 1449. On the right of the operator the numeral runs the wider type's operator on both paths: `u + 5000000000` gives the `ZZ64` 5000000200. At 47ec9dd496, `FORTRESS_LIBRARY=one`, compiled `100000000000000000000 + w` for `w: NN64` 1000 prints the `NN64` 7766279631452242920, walk the `ZZ` 100000000000000001000. With rung I's types the numeral's value passes the type's range into its helper, which raises: `100000 - d` for `d: NN16` 1000 raises where walk gives the `ZZ32` 99000. A numeral converts exactly or is refused, and the numeral on the right shows the reading both paths share. Not traced. |

No other row changes.

## Sentences of FACTS and of the skill that count the integer types without the four

Each quoted, then the words that make it true; none edited here.

- SKILL.md:135, "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` are siblings under `Number`." → add
  "`ZZ8`, `ZZ16`, `NN8`, `NN16`".
- references/revival-changes.md:83, "Seven are value objects (P-178): `ZZ32`, `ZZ64`, `ZZ`, `NN32`, `NN64`, `RR32`
  and `RR64`." → "Eleven …, and `ZZ8`, `ZZ16`, `NN8` and `NN16`".
- references/revival-changes.md:103, "The getters `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`" → "The getters
  `asZZ8`, `asZZ16`, `asNN8`, `asNN16`, `asZZ32`, `asZZ64`, `asNN32`, `asNN64` and `asZZ`"; and the low-bits list
  gains "none of them is declared on `ZZ8`, `ZZ16`, `NN8` or `NN16`".
- references/interpreter.md:142, "`ZZ32`, `NN32` and `Char` in `int`" → "`ZZ32`, `NN32`, `Char`, `ZZ8`, `ZZ16`, `NN8`
  and `NN16` in `int`".
- references/compiler.md:133, "only for six transfer helpers with fixed names … the type `NN32`, `NN64` or `Char`" →
  "fourteen transfer helpers … the type `NN32`, `NN64`, `Char`, `ZZ8`, `ZZ16`, `NN8` or `NN16`" (the four types' pairs
  in their helper classes, read at NamingCzar.java:507-510 and BuiltinPrimitiveRewriter.java:201-204).
- FACTS F-131, "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR64`, `RR32` and the numerals' trait `Numeral` are
  siblings under `Number` … each of the eight converts from `NaturalNumeral`" → with the four, "each of the twelve".
- F-312, "`DIV`, `REM` and `MOD` on `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` throw `DivisionByZero` at a zero divisor"
  → and on the four (SmallIntegers.div, rem and mod; read in the code, no run shows it).
- F-314 and F-316, "on the five integer types" → "on the nine" for `GCD`, `LCM` and `CHOOSE` (SmallIntegers.gcd, lcm,
  choose over simpleIntArith.intOverflowingChoose; read in the code).
- F-327, "`ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` keep `LSHIFT`, `RSHIFT` and `^` over `AnyIntegral`" → and the four,
  through `countNN32` and `exponentNN32` (SmallIntegerTypes: `aOne LSHIFT cTwo`, `zTwo^cTwo`).
- F-331, "On `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ`, the getters … Of the 25, 5 are identities, 7 equal the
  coercions" → nine types and nine getters: "Of the 81, 9 are identities, 26 equal the coercions and 46 can raise".
- F-308, "A `builtinPrimitive` binding over `NN32`, `NN64` or `Char` whose helper takes or answers a Java `int` or
  `long` compiles on the compiled path through the six transfer helpers." → "over `NN32`, `NN64`, `Char`, `ZZ8`,
  `ZZ16`, `NN8` or `NN16` … through the fourteen transfer helpers" (BuiltinPrimitiveRewriter.java:176-206; added by
  the skeptic).
- F-340, "On the compiled path a folded constant at a typed place of `ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `RR64` or
  `RR32` is that type's constant." → with `ZZ8`, `ZZ16`, `NN8` and `NN16` (CoercionDesugarer.scala:39-46; added by
  the skeptic).
- F-472, "Walk binds the seven number types' names" → "the eleven" (BuildEnvironments.java:594;
  `tests/NumberTypeAsValueSmallRefusedWalk.fss`).
- F-168, "The eight number types are siblings under `Number`", of the specification's chapters: true of the chapters,
  which the specification's sentences of REPORT.md section 11 leave at eight; it becomes true of the library again
  once those are corrected.

## Handover

Rung I landed ZZ8, ZZ16, NN8 and NN16 on walk and the one library's compiled path (R-1526 closes); their eight float
edges wait on review-queue items 21 and 281 as NEW-I-1, and their rows in `array1`, `array2` and the vector norm are
the batch after's.

## Revival change

**The change.** The specification names `ZZ8`, `ZZ16`, `NN8` and `NN16` among its integers
(`Specification/basic/types-vals-vars.tex:600-604`), as the team's 2012 restart does
(`Documentation/Specification/Prose/Language/types.tick:988-992`), but no library of the team declared them: the
interpreter's library, the compiler's prelude and the run time name none (`git grep -w ZZ8 a874948ac -- Library
ProjectFortress/LibraryBuiltin` prints nothing), and the compiler's unboxing sketch, which gives `ZZ8` and `ZZ16` the
JVM kinds `B` and `S`, is called by no code (`compiler/optimization/Unbox.java:23`, `:46-64`). The tree now declares
the four in `FortressBuiltin` as `NN32` is (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:197`, `:262`, `:330`,
`:398`), each value an int within its range on both paths, with the checked getters among the nine integer types,
`bitsAs…`, the wrapping and saturating forms, numerals refused out of range, and implicit coercions into each wider
integer type, `ZZ` and `QQ` and none into a float (`tests/SmallIntegerTypes.fss`, `IntegerConversionsWalk.fss`,
`NumeralOutOfRangeSmallIntegers.fss`). The reason: the specification's own list of its integer types, and the
representation work, which is designed against every specified type.

**Provenance.** Ledger R-1526; the curator's decision to build the four now (P-196) and to spell each number type
with a double-struck alias (P-197); the int form until the representation table's byte and short kinds (fork X25);
no float edges while review-queue items 21 and 281 stand unanswered, by the coordinator's ruling of 2026-12-19 on the
sources check of the specified-types inventory's question Q-B (fork X26); no low-bits functions until item 677 is
answered. Climb batch 42, run 3 (42c), rung I.
