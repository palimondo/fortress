<!-- What rung B of climb batch 44's run 2 hands to the project's record: four FACTS entries to rewrite, the ledger's rows, the changes to POSITIONS, the skill's sentences, and the revival changes. -->

# Rung B: the lines for the record

## FACTS

No new entry. Four stand on what this rung changed. The drafts:

**F-622, rewritten** (its title and body are false now):

- **On both paths `=` compares two numbers of the library's types by their exact values, whatever their types and however they are held.** Where both convert into one type, that type's own `=` runs, and every implicit conversion is exact (P-74). Where no type takes both, as the ten pairs of an `RR64` or `RR32` beside an `NN32`, `ZZ64`, `NN64`, `ZZ` or `QQ`, and compiled where a static type hides a number, as `Any`, `Number` or a type parameter, the library's general `=` compares them in `QQ`: the `ZZ64` 3 equals the `RR64` 3.0, and the `ZZ64` 2^53 + 1 does not equal the `RR64` 2^53, though `n.asRR64 = x` does, since the written conversion rounds. An infinity of `QQ` equals the float's infinity of its sign; a float's NaN equals nothing. So a generic Euclid's `if b = 0` ends at `ZZ`, `ZZ64` and `ZZ32` compiled. Any other two values compare by `SEQV`, among them a program's own number type beside a number, unless it declares an `=`. `n + x` and `n < x` stay refused where no type takes both. The choice a later worker would get wrong: to take `=` across two types as cheap in a loop. Compiled, about 0.5 microseconds for two integers and 3.5 with a float, measured once under load, where two numbers of one type take some 25 nanoseconds. Differences between the paths that stay: R-1016; and, compiled, two pairs or triples typed `Any` whose elements at one place have two number types, as `(n, x)` and `(x, n)`, are unequal, where walk compares them element by element and typed pairs compare so on both paths (R-1437). Tests: `tests/NumberMixedEqualityWalk`, on both paths. Detail: `compile-ladder/rung-library-integers-order-of-operands/REPORT.md`, "1. What was wrong, and what changed" and "5. Decisions".

**F-421, rewritten** (its title is false now):

- **Each integer type of the one library declares its own `DIVIDES`, `DIVREM` and `DIVMOD`, so that the operands convert whichever stands first.** `i DIVREM n` for a `ZZ32` `i` and a `ZZ64` `n` runs at `ZZ64`, as `n DIVREM i` does, and two numerals reach `ZZ32`'s own, as in `256 DIVIDES 65536`. `Integral` keeps a body of each for generic code. An operation of two arguments whose only body stands in a trait takes no conversion of its first argument, since the trait is not the type converted to; `QQ`'s `CMP` had the same fault. `DIVREM` and `DIVMOD` answer as the specification gives. A signed type's `DIVMOD` computes the floor quotient as the truncating quotient stepped down by one where `MOD` and `REM` differ, so it raises `IntegerOverflow` only where the pair does not fit, as at `ZZ32`'s least value `DIVMOD -1`. Both pairs throw `DivisionByZero` at a zero divisor. The compiler's prelude declares neither pair. Tests: `tests/DivRemNarrowerIntegerFirstWalk`, each of the nine types, and `RationalCmpIntegerFirst`, on both paths; `tests/DivRemDivModWalk`, under walk, compiled until R-1166's repair a `VerifyError`. Detail: `compile-ladder/rung-library-integers-order-of-operands/REPORT.md`, "1. What was wrong, and what changed"; for `DIVMOD`'s body, `compile-ladder/rung-library-numbers-comparisons/SKEPTIC.md`, "Findings and fixes".

**F-599, two sentences.** "So a value taken at a wider type gives the numeral nothing: `10^n` …" becomes "A value taken at another type than the numeral gives it nothing: `10^n` …"; and its last clause, "and `n SEQV 7` is `false`, its one declaration being over `Any`", becomes: "Where the one type of both is wider than the value's, as `Any`, the numeral has the value's type too, so `n SEQV 7` is `true` for a `ZZ64` 7 and a function of two parameters of type `Any` gets a 7.0 beside an `RR64`; but a more specific declaration that the numeral's own conversion reaches runs, `h(a: ZZ64, b: ZZ32)` for `h(n, 7)` beside `h(a: Any, b: Any)`, and the arguments of a varargs parameter of such a type stand each by itself, as `format`'s." Its places gain `NonPrimitive.atValuesBeside`, which converts the numeral under walk where the chosen declaration takes both at the wider type, and `NonPrimitive.ownTypeParameterAt`. Two limits: at a call of a function value, walk reads the numeral by the parameter types of the function that the value holds, not by those of the arrow type that it is called at (row NEW-B-2); and the checker converts no whole quotient of numerals, `14/2`, at an integer type (row NEW-B-3). A numeral at `AnyIntegral`, or beside a value typed so, is its default on both paths.

**F-324, one sentence.** "The ten pairs with no common type compare by the generic `=`, whose answer is `a SEQV b`, `false`, or by a written `x.asRR64 = y`, …" becomes "The ten pairs with no common type compare by the generic `=`, by their exact values (F-622), or by a written `x.asRR64 = y`, which rounds first; …". It calls `exactValue` struck: that was `Number`'s method, and the private function of that name in `FortressLibrary.fss` is another.

The three facts of `reviews/equality-across-types-2026-12-23.md`, section 12, stand as that note gives them; the third's 23 places are unchanged here.

## The ledger

**Closed by this branch:**

- R-1681, by `fe5d758e08`, test `ProjectFortress/tests/DivRemNarrowerIntegerFirstWalk.fss`.
- R-1654, by `3e9e0f779f`, test `ProjectFortress/tests/RationalCmpIntegerFirst.fss`.
- R-1677, by `70b7678164`, test `ProjectFortress/tests/StringAvFlat.fss`, which step 7 runs compiled; `one_library_tests/OneLibraryStringStatsAvFlat.test` compiles it.
- R-1676, by `ba27cdda02`, test `ProjectFortress/tests/InferCoercionRungK.fss`.

**New:**

| NEW-B-1 | compiled against the one library, a numeral in a tuple that a type parameter takes whole keeps its own type in the instance: `Cell((s, 7))` for `object Cell[\T\](x: T)` and a `String` `s` is no `Cell[\(String, ZZ32)\]`, which walk makes, and `Cell((1, 7))` no `Cell[\(ZZ32, ZZ32)\]` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/literals.tex`, "Literals" | `ProjectFortress/one_library_tests/XXXOneLibraryPairWithNumeralInstance.test` | climb batch 44 rung B | siblings: R-1546, R-1669, R-1670. The text converts a numeral into its default at a type parameter without a bound, as in `Cell(3)`, a `Cell[\ZZ32\]`, which compiled is right. For the tuple the inferred argument holds the numeral's type: a call of `idT[\T\](x: T): T` at `(x, 7)` names its instance `Tuple⟦FRR64,NaturalNumeral⟦1,10,7⟧⟧`. So a `typecase` or an overload over the instance goes another way than under walk, with no error. The base 04d3f8648b does the same, by `fortress run`. Where the checker infers it is not traced. Workaround: bind the numeral first, `one: ZZ32 = 7`. |
| NEW-B-2 | under walk a numeral at a call of a function value is converted by the parameter types of the function that the value holds, not by those of its arrow type: for `f: (ZZ64, ZZ32) -> String` that holds `second(a: Any, b: Any)`, `f(n, 7)` for `n: ZZ64` hands on a `ZZ64` 7, where compiled it is a `ZZ32` | NEGATIVE-VERIFIED | implementation gap (walk) | `basic/conversions-coercions.tex`, "Principles of Coercion" | `ProjectFortress/tests/XXXNumeralAtFunctionValueWalk.fss` | climb batch 44 rung B's skeptic | siblings: R-1016, R-1083. A function value carries no arrow type under walk (`Fcn.received` instantiates a generic function alone), so `NonPrimitive.atValuesBeside` reads the function's own parameters. At `(ZZ64, Any) -> String` the 7 is a `ZZ64` too; at `(Any, Any) -> String` a value that is `parted[\Any, Any\]`, for `parted[\A, B\](a: A, b: B)`, gets a `ZZ32`, where the arrow type gives a `ZZ64`. Before climb batch 44 the first two were right and `(Any, Any)` over `second` was wrong. The reproducer passes compiled. Workaround: bind the numeral first, `k: ZZ32 = 7`. |
| NEW-B-3 | against the one library the compiled checker converts no whole quotient of integer numerals at an integer type: `n: ZZ64 = 14/2` is refused, and `n SEQV 14/2` is `false` for a `ZZ64` 7, the quotient staying a `QQ`; walk binds 7 and answers `true` | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/constant.tex`, "Static Expressions" | `ProjectFortress/one_library_tests/XXXOneLibraryWholeQuotientAtInteger.test` | climb batch 44 rung B's skeptic | siblings: R-1316, R-1374, R-1452. The text: where a place fixes a number type of the libraries, a constant is converted into it from its exact value. `foldedQuotientAt` and `roundedQuotientAt` (`scala_src/typechecker/STypeChecker.scala`) take a float type alone, and `readsNumerals` there, which the key of a kept choice rests on, says the same of the values, so a repair changes both. A parameter refuses too: '(ZZ64, ZZ64)->String is not applicable to an argument of type (ZZ64, QQ).' The base 04d3f8648b refuses the same; there `n SEQV 14/2` was `false` on both paths. `n = 14/2` is `true`. Workaround: write `7`, or `14 DIV 2`. |

**Written again, each its whole line:**

R-1016, whose claim and notes named `a = 0`:

| 1016 | under walk a numeral or a number beside a value typed `Any`, `Number`, `AnyIntegral` or by a type parameter is converted by the value's run-time type, where the text converts nothing: `a SEQV 0` is `true` for an `a: Any` holding a zero `NN32`, and `same(a, 0)` runs `same(a: NN32, b: NN32)` | NEGATIVE-VERIFIED | design limit (walk) | `basic/conversions-coercions.tex`, "Principles of Coercion" | `ProjectFortress/tests/XXXNumeralBesideAnyWalk.fss` | climb batch 32 rung N | siblings: R-19, R-973. Walk has no static types, so it reads the arguments' values (`Numerals.besideValues`, `OverloadedFunction.bestMatchForNumerals`). `=` on two of the library's numbers hides it: both paths compare them by value. What differs: the choice among a program's overloads; `a SEQV 7`; a numeral that rounds, `b = 0.1` for the `RR32` nearest 0.1 typed `Any`; and a program's own number type, `m = Wide(big(7))`, whose coercion walk applies. Each is `true` under walk, `false` compiled. The reproducer asserts the text's answers and passes compiled. The row ends once walk runs the checker; the curator accepts it until then. Workaround: give each operand its number type. |

R-1541, whose last clause is false now, since the coercion of `AnyIntegral` writes the type of its blocks:

| 1541 | compiled on the one library, an `if` whose blocks have two number types converts the value of the block evaluated into the wider: for `k: ZZ32` 7, `if b then k else w end` with `w: ZZ64` is a `ZZ64` at `Any`, and `if b then k else 2.5 end` an `RR64`; walk gives the `ZZ32` 7 | NEGATIVE-VERIFIED | implementation gap (checker) | `basic/expressions/if.tex`, "If Expressions" | `ProjectFortress/one_library_tests/XXXOneLibraryIfBranchConverted.test` | climb batch 42 rung F's skeptic | siblings: 1444, 1317. The text: an `if`'s type is the union of its blocks' types, and its result the result of the block evaluated. The checker coerces every block into the one type that all the others convert into (`findWinningClause`, `impls/Misc.scala`, the team's). The coercion of `AnyIntegral` from a numeral ended in such an `if`, and gave a `ZZ` for 7; it writes the type of its blocks now, `z.asZZ32 typed AnyIntegral` (`Library/FortressLibrary.fss`), so that a numeral there is its default (`tests/NumeralEqualsNumberWalk.fss`). Workaround: write the wider type at each block, `k typed Any`. |

R-1547, a closed row that had no gated test:

| 1547 | on the compiled path a pair of numerals runs a generic declaration of one type parameter beside a declaration of two `ZZ32` parameters, the numerals' … | FIXED | implementation gap (codegen) | `basic/overloading.tex`, "Overloading Resolution" | `ProjectFortress/compiler_tests/NumeralMostSpecificCompiled.fss` | climb batch 42 rung D's skeptic | fixed `82a6177fb`; full text: history, R-1547 |

**Notes:** R-440, "`QQ`'s own `CMP` has the trait's body." R-1437, "So `(n, x) = (x, n)` typed `Any`, `ZZ64` and `RR64` 7, is `false` compiled."

## POSITIONS

- **P-165.** Its general `=` compares two numbers by their exact values and any other two values by `SEQV`. Its sentence "Where no type takes both, as an `RR64` and a `ZZ64`, the program writes the conversion …" becomes "Where no type takes both, as an `RR64` and a `ZZ64`, they compare by their exact values; the written conversion, `x.asRR64 = y`, rounds first, and the unwritten `=` does not." "The tree departs: it declares 82 `=` between two number types …" is no longer true. A number held at `Any` or `Number` is still not converted; its value is compared.
- **P-173.** "Where the only declaration is over `Any`, as at `n SEQV 7`, the numeral's type is the curator's to decide" becomes: the numeral has the value's type, so `n SEQV 7` is `true`; the arguments of a varargs parameter of such a type stand each by itself. "Both paths depart beside a typed value (R-1628) and at a type parameter without a bound (R-1017)" has been false since climb batch 43.
- **P-209.** Its exception is what R-1016 now holds, and `=` between two of the library's numbers is no part of it.
- **P-168** stands: `n SEQV x` is `false` for a `ZZ64` and an `RR64`.

## PLAN

Done here, of the test edits' line: R-1676, `NatValueZZ32Walk`'s key, the three shifts of an `NN64`, review-routed.1 and review-routed.2 of climb batch 43; and the addition of `tests/WrapOperatorsRungD.fss` to step 7's list. `tests/IntegerConversionsWalk.fss` of the same line was not looked at.

## The skill

`fortress-repo`, `references/revival-changes.md`:

- "Numbers", the exceptions to rule 1: the bullet "That wider declaration is the only one, as at `n SEQV 7`. No rule gives the numeral's type …" becomes that the numeral takes the value's type there, so it is `true` for `n: ZZ64 = 7`, and that the arguments of a varargs parameter of a wider type, such as `format`'s, each take their default. The bullet before it keeps its example `h`.
- "Numbers", "Each number type declares its own `=`": "Where no type takes both, write the conversion …" becomes that they compare by their exact values, and that the written conversion rounds first. The silent defect R-1661 there, and R-1628 above it, are fixed.
- "Traits and objects", "Where a type declares no `=`, `=` is strict equivalence": true but for two numbers of the library's types, which compare by value.

## Revival change

### The change

1. **`=` between two numbers that no type takes both.** The team's interpreter library compared an integer or a rational with a float by floats, by `Number`'s `=` on `asFloat` (`a874948ac:Library/FortressLibrary.fss`), so that the `ZZ64` 2^53 + 1 equalled the `RR64` 2^53. The revival's library compares any two numbers of its types by their exact values: 3 equals 3.0, and 2^53 + 1 does not equal the float 2^53 (`tests/NumberMixedEqualityWalk.fss`). The written `x.asRR64 = y` rounds. The reason: every implicit conversion between number types is exact, so `=` means the same value at every pair of types.
2. **A numeral beside a value where the declaration takes both at `Any`.** The Working Draft gives a numeral a type of its own and does not say how one beside a value is read (`Specification-1.0-frozen/basic/expressions/literals.tex:132-141`). In revived Fortress it has the value's type, there too: `n SEQV 7` is `true` for a `ZZ64` 7, and a function `show(a: Any, b: Any)` called with an `RR64` and 7 gets 7.0. The arguments of a varargs parameter, as `print(xs: Any...)`, stand each by itself (`tests/NumeralEqualsNumberWalk.fss`, `NumeralMostSpecificWalk.fss`). The reason: beside a value a numeral takes the value's type, in every call.

### Provenance

The first: review-queue item 714, the curator's answer of 24 December 2026; `reviews/equality-across-types-2026-12-23.md`. The second: P-173, his words of 22 December 2026, and item 713; `perf-probes/generic-equals/REPORT.md`, section 15.1. Both built by climb batch 44, run 2, rung B.
