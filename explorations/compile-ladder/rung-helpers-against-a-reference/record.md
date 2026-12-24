# Rung H of climb batch 45: the lines for the record

## FACTS

**A new entry**, in "Landed semantics":

- **Each integer helper that the one library binds is tested against exact arithmetic over `BigInteger`, by one JUnit class whose list of helpers is the library's own text.** `nativeHelpers/IntegerHelpersJUTest` parses each component of `Library/` and `ProjectFortress/LibraryBuiltin/` whose text names a class `nativeHelpers.simple...Arith`, but the compiler's and the two classes of the floats, and takes the operation and its types from each declaration: 384 declarations of 306 helpers. Its table has one line for an operation, which gives the exact value or `IntegerOverflow`, the low bits, the type's nearest value, a truth value or a text at every type. So a helper newly bound to a known operation is tested with no edit of the test, a helper bound to the wrong operator fails, and a declaration of an operation that the table lacks fails until a line is written. It calls every pair of the 8-bit types, and of the others the limits, the powers of two, the pairs whose exact result lies at a limit, and random ones from a fixed seed. Limits: it calls the Java method, so neither the compiled path's transfers nor walk's boxing are in it; it builds no `ZZ` between 1,200 and 2^31 bits; `partitionL` at a value of 0 or less, and the size of `cmp`'s answer, are asserted as they stand, since no source gives them. The helpers that only the prelude binds are not in it (R-441, R-523, R-524, R-525). Detail: `compile-ladder/rung-helpers-against-a-reference/REPORT.md`, "1. What was wrong, and what changed" and "4. Points to report".

  The choice that a later worker would get wrong without it: to write a Fortress program for a new integer helper's edges, or to give the unboxing's templates (P-191) a reference of their own, where the table and its operands serve both.

**F-316, its whole new line:**

- F-316 **`GCD` and `LCM` are nonnegative and `CHOOSE` answers 0 outside its range on each of the nine integer types.** `0 LCM 0` is 0. `n CHOOSE k` answers 0 for `k < 0` and for `k > n`, so also at every negative `n`, where the numeral fold gives 0 too; `tests/ChooseZZOutOfRangeWalk.fss` and `one_library_tests/ChooseZZOutOfRangeCompiled` gate `ZZ`'s case on the two paths. The specification's property `(m CHOOSE n) + (m CHOOSE (n+1)) = ((m+1) CHOOSE (n+1))` is false at `m = n = -1` under this rule. A `GCD`, `LCM` or `CHOOSE` result that its type cannot hold, such as a fixed width's `MIN GCD 0`, raises `IntegerOverflow` (F-132). `LCM` carries no sign, so code that takes a direction from it must compute the sign itself. The team's `tests/RangePrototype.fss` does so with `(a DIV (a GCD b)) DOT b`, `DOT` being multiplication. The library's ranges do not depend on that sign. Gated for the helpers of all nine types by `nativeHelpers/IntegerHelpersJUTest`, and under walk by `tests/IntSemanticsRungI.fss` for `GCD` and `LCM` and by `tests/PowChooseLcmRungE.fss` for `CHOOSE`. Detail: `compile-ladder/rung-int-semantics-walk/REPORT.md` sections 4.2 and 7, and `compile-ladder/rung-helpers-against-a-reference/REPORT.md`, section 5, decision 2.

## The gap ledger

One new row, in section 6, "Integer arithmetic", found and repaired here. Its fix is `6d123016e6`, on this rung's branch:

| NEW-H-1 | `ZZ`'s `CHOOSE` answers `1` at a negative `n` with `k >= 0`, where the zero rule gives `0`: `(-5) CHOOSE 3` is `1` for `ZZ` variables on both paths, and `0` on the fixed widths and folded from numerals | FIXED | implementation gap (runtime) | `Specification/basic-lib/basic-integers.tex`, "Integers" | `ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss` | climb batch 45 rung H | siblings: 337, 887. fixed 6d123016e6; compiled: `ProjectFortress/one_library_tests/ChooseZZOutOfRangeCompiled.test`; every operand: `IntegerHelpersJUTest` |

No row closes and none is rewritten. R-887's row stays true: its claim is for a natural `n`.

## The specification

No sentence is made false.

## PLAN

The line for this rung, if PLAN lists the architecture review's T8: done for the integers. Left of T8: the floats' helpers against `BigDecimal`, which need a rule of rounding for each operation.

## Revival change

**The change.** The team's walk answered 1 for `ZZ`'s `n CHOOSE k` at a negative `n` (`interpreter/glue/prim/BigNum.java:286-304`, `choose`, at `a874948ac`, copied into `simpleArbitraryPrecisionArith.choose`). It now answers 0 there, on both paths, as `tests/ChooseZZOutOfRangeWalk.fss` and `one_library_tests/ChooseZZOutOfRangeCompiled` show. Reason: `basic-lib/basic-integers.tex`, "Integers", opr CHOOSE: "If n<0 or n>m, the result is 0"; the team's own `CHOOSE` on `ZZ` in the compiler's prelude (`CompilerBuiltin.fss:532-546` at `a874948ac`) and its helpers of the fixed widths give 0 too. The values at `k < 0` and at `k > n` for a natural `n` had changed before, for the same reason.

**Provenance.** Climb batch 45, rung H; the earlier half is climb batch 37b's rung U, R-887.
