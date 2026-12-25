# Rung H of climb batch 45: the integer helpers against exact arithmetic

Base `4b11603bae`. Commits: `6d123016e6` (the repair and its two Fortress tests), `03bf0325be` and `cc2f48cdb6` (the test class), `7e8147437f` (more of its operands).

## 1. What was wrong, and what changed

No Java test called an integer helper of `nativeHelpers/`. Each was tested through Fortress programs, at the values that somebody thought of.

`ProjectFortress/src/com/sun/fortress/nativeHelpers/IntegerHelpersJUTest.java` now runs every integer helper that the one library binds against `java.math.BigInteger`. It has two tests:

- `testEachHelperAgainstExactArithmetic` calls each helper and compares its answer, or the Fortress name of the exception that it raises, with the reference.
- `testEachDeclarationHasItsReference` compares the operations that the library binds with the table's: neither may hold one that the other lacks.

How it works:

- **The list of the helpers is the library.** The test finds each `.fss` file of `Library/` and `ProjectFortress/LibraryBuiltin/` whose text names a class of integer helpers, but the compiler's own (`Compiler*`). It parses the file with the tree's parser (`Parser.parseFileConvertExn`) and takes from each declaration the operation, self's type, the operands' types and the result's type. It checks that it read as many declarations as the file's text names helpers. A class of integer helpers is `simple...Arith`, but the two of the floats.
- **The table has one line for an operation**, as `exact(2, BigInteger::add, "+")`, `lowBits(2, BigInteger::add, "DOTPLUS")` and `nearest(2, BigInteger::add, "BOXPLUS")`. The line holds at every type, because the type comes from the declaration.
- **The operands.** An 8-bit type: every value, and every pair. Any other: the limits, zero, one, minus one, the powers of two and the bits 0101...01, each with the values beside it; the pairs whose exact sum, difference or product lies at a limit or beside it; and random ones from the seed 45, 2,000 values for a unary operation and up to 4,000 pairs for a binary one, half of them with a common divisor. A shift and a power get each count from -70 to 70 at the edges and at 100 random values, and each edge of the count's type at the limits. A power also gets, for each exponent up to 72, the greatest base whose power fits, its negative, and the bases beside them. `CHOOSE` gets each `n` and `k` from -5 to 72, and for each `k` up to 72 the greatest `n` whose coefficient fits, with its neighbours. `asRR64` gets the integers halfway between two doubles and those up to 3 above, at each scale to the end of the double range.

On the base's library that is 384 declarations of 306 helpers, `nanoTime` among them. Without the repeats (`DOT`, `TIMES` and juxtaposition bind one helper) it calls 347 pairs of a helper and its types, at 8.0 million operands, of which 1.1 million must raise.

**It found one wrong answer.** `simpleArbitraryPrecisionArith.choose`, `ZZ`'s `CHOOSE`, answered 1 at a negative `n` with `k >= 0`, where the specification gives 0. The guard left the negative `n` out on purpose, as a question that was open in climb batch 37b (section 5, decision 2). It is repaired: `if (k.signum() < 0 || k.compareTo(n) > 0) return BigInteger.ZERO` (`simpleArbitraryPrecisionArith.java:177`), the rule as `simpleIntArith.java:218` and `simpleLongArith.java:196` write it.

Every other helper answers as the reference does, at all these operands.

## 2. The specification

What each operation answers, by the line of the table:

- `CHOOSE`: "The CHOOSE operator is defined only for natural number types; it computes the binomial coefficient m CHOOSE n = m!/(n! (m-n)!). If n<0 or n>m, the result is 0." (`Specification/basic-lib/basic-integers.tex:666-668`, its mathematics written out). `ZZ` declares the operator by this entry. At a negative `m`, each `n >= 0` is above `m`, so the last sentence gives 0.
- `narrow`, `signed`, `unsigned` and the `bitsAs` getters keep the low bits, `widen` and `big` the value, and the `as` getters the value or `IntegerOverflow`; `LSHIFT` and `RSHIFT` at any count; `^` at a negative exponent; `GCD` and `LCM`; `REM` and `MOD`, which the test computes from the chapter's two properties: the same chapter, section "Integers", each in its method's entry.
- `+`, `-`, `DOT` and their dotted and boxed forms: `Specification/basic/operators/opr-overview.tex`, subsections "Addition and Subtraction Operators" and "Multiplication, Division, Modulo, and Remainder Operators".

The change makes no sentence of the specification false. One sentence was false before it and stays so: the property `(m CHOOSE n) + (m CHOOSE (n+1)) = ((m+1) CHOOSE (n+1))` (`basic-integers.tex:670-673`) fails at `m = n = -1` under the entry's own rule for 0, on every integer type now alike. Review-queue item 333, which has no default and no word of the curator's on record, left the text as it stands (`explorations/coordinator/review-queue-learning-2026-11-05.md:333-335`).

## 3. The runs

**The test class, on the base's helpers** (the class compiled beside the base's build; `junit.textui.TestRunner com.sun.fortress.nativeHelpers.IntegerHelpersJUTest`):

    Expected failure: the ZZ CHOOSE at a negative n answers 1 where the reference gives 0; every other helper as the reference, or a finding
    1) testEachHelperAgainstExactArithmetic ... the helpers' answers that differ from exact arithmetic expected:<> but was:<
    FortressLibrary.fss:1463: CHOOSE[ZZ, ZZ, ZZ] = simpleArbitraryPrecisionArith.choose at [-5, 0]: 1, not 0
    FortressLibrary.fss:1463: CHOOSE[ZZ, ZZ, ZZ] = simpleArbitraryPrecisionArith.choose at [-5, 1]: 1, not 0
      and at 2711 more operands>
    Tests run: 2,  Failures: 1,  Errors: 0

The first runs of the class failed for other causes, which were the test's own: `getMethods` also found `Object.toString` beside `simpleArbitraryPrecisionArith.toString`, and the table had the prefix operators and `|self|` under other names than the parser gives.

**The two Fortress tests, red on the base's build:**

    Expected failure: walk prints FAIL: 1 =/= 0; ZZ -5 CHOOSE 3 is 0, and the harness reports FAILURES!!! with one failure
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> ProjectFortress/tests/ChooseZZOutOfRangeWalk.fss
    FAIL: J1/0:1 =/= J1/0:0; ZZ -5 CHOOSE 3 is 0
    Tests run: 1,  Failures: 1,  Errors: 0

    Expected failure: the run prints FAIL: 1 =/= 0; ZZ -5 CHOOSE 3 is 0 and no PASS, so the run case is red; the link case is green
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh red ProjectFortress/one_library_tests ChooseZZOutOfRangeCompiled.test
    FAIL: J1/0:1 =/= J1/0:0; ZZ -5 CHOOSE 3 is 0
    Failed to satisfy run_out_contains; expected
    PASS
    Tests run: 2,  Failures: 1,  Errors: 0

**Green, after `ant compileAll` and `library-build.sh`:**

    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh one ProjectFortress/one_library_tests ChooseZZOutOfRangeCompiled.test      OK (2 tests)
    ONE_JVM=1 .../junit.sh prelude ProjectFortress/compiler_tests NativeHelperFamilyDivisorsCompiled.test                   OK (2 tests)
    .../harness-one.sh <scratch> ProjectFortress/tests/{ChooseZZOutOfRangeWalk,NativeHelperFamilyDivisorsWalk,PowChooseLcmRungE,SmallIntegerTypes}.fss      OK (4 tests)
    FORTRESS_THREADS=4 ant testOnly -DtestPattern=IntegerHelpersJUTest      Tests run: 2, Failures: 0, Errors: 0, on `cc2f48cdb6` and on the skeptic's `7e8147437f`

`tests/ChooseZZOutOfRangeWalk.fss` is also in the list of the gate's last step, compiled against the one library. With `FORTRESS_LIBRARY=one`, `fortress link` and `fortress run` of it exit 0.

**The programs that hold the construct.** The helper is named at three places: `Library/FortressLibrary.fss:1464`, `compiler_tests/NativeHelperFamilyDivisorsCompiled.fss` and `one_library_tests/ChooseZZOutOfRangeCompiled.fss`. Of the programs that write `CHOOSE`, `tests/NativeHelperFamilyDivisorsWalk.fss` and the two of this rung apply it to `ZZ` values. All ran. The `BirdCount` demos apply it to positive numbers and were not run.

**That it can fail.** Each line is one change in a copy of the helpers or of the library, put first on the class path (or as `-DROOTDIR=`), and the test's verdict. The first eight bring back a closed row's defect.

| The change | What the test says first |
|---|---|
| none | OK (2 tests) |
| `a == -a` as the guard of `intOverflowingNeg` (R-333, R-378) | prefix `-` on `ZZ32` at 0: IntegerOverflow, not 0 |
| `longOverflowingMul` refuses the least value as a product (R-378) | `DOT` on `ZZ64` at (-2^63, 1), and 285 more |
| `unsignedLongToString` prints signed (R-326) | `asString` on `NN64` at 2^63 |
| `intBitLeftShift` without its guard at 32 (R-335) | `LSHIFT` on `ZZ32` at (-2^31, 32) |
| `shiftLeft` a bare `BigInteger.shiftLeft` (R-386) | `java.lang.ArithmeticException`, not IntegerOverflow, for `LSHIFT`, `RSHIFT` and `shift` on `ZZ` |
| `intOverflowingChoose` without its guard past the table (R-521) | `java.lang.ArrayIndexOutOfBoundsException` at (34, 17), on `ZZ32` and on the four small types |
| `unsignedLongWrappingNeg` answers its operand (R-860) | prefix `DOTMINUS` on `NN64` at 1: 1, not 2^64-1 |
| `choose` as before this rung | `CHOOSE` on `ZZ` at (-5, 0) |
| one entry of `simpleLongArith`'s table of safe `n` one too great, 11725 for 11724 | `CHOOSE` on `ZZ64` at (11725, 5) and (11725, 11720), nowhere else |
| `longOverflowingDiv` without its guard | `DIV` on `ZZ64` at (-2^63, -1), nowhere else |
| `unsignedIntSaturatingAdd` stops at the signed limit | `BOXPLUS` on `NN32` at (1, 2^32-1) |
| `unsignedLongToDouble` without the bit that it keeps | `asRR64` on `NN64` at 9223372036854776833 |
| `SmallIntegers.leftShift` with `b > bits` for `b >= bits` | OK: the same function, since the shift by the width leaves no bit either |
| the library binds `ZZ32`'s `DOTPLUS` to `intOverflowingAdd` | `DOTPLUS` on `ZZ32` at (-2^31, -2^31): IntegerOverflow, not 0 |
| the library binds a new `opr UPTACK` to `intAdd` | the second test: the table lacks the operation |
| the library binds a new `DIV` of a `ZZ64` by a `ZZ32` to a shift | `DIV[ZZ64, ZZ32, ZZ64]` at (-2^63, -2^31): tested with no line of its own |

**Time.** 44 s in the first test and the second together, with the machine's load at 13 (4 CPUs, Intel Xeon 2.10 GHz, family 6, model 207, boot 2026-12-23 14:38:23, JDK 25.0.5.1, `FORTRESS_THREADS=4`), 33 s of processor time. The machine was never idle, so no time without the other rungs is known. It runs in `testFast`'s misc track.

## 4. Points to report

- **Each helper whose answer differs from the reference:** one, `simpleArbitraryPrecisionArith.choose` at a negative `n`, repaired (section 1). `n CHOOSE k` on `ZZ` for `n < 0 <= k` now prints 0, on both paths, where it printed 1.
- **A helper whose kind the library's declaration leaves open:** two operations and the clock.
  - `partitionL(self)`, on `ZZ32`, `ZZ64`, `NN32` and `NN64`. The specification does not name it, and the api has no comment. The comment on `partition` (`Library/FortressLibrary.fss`, "we choose a to be the largest power of 2 < n") gives it for a positive number. The library also calls it on a sum that wrapped, `partitionL((lo BITXOR hi) DOTPLUS 1)` (`Library/RangeInternals.fss:1408`, `Library/IntMap.fss:705`). The helpers fit one reading at every value, which the table writes: a value of 0 or less stands for the one 2^bits above it, and 1 gives 0. `tests/NativeHelperFamilyDivisorsWalk.fss` pins the same values.
  - `cmp(b: ZZ): ZZ32`. The specification does not name it. The library reads only the sign of its answer (`FortressLibrary.fss:1392-1396`). The table asserts today's -1, 0 and 1.
  - `nanoTime(): ZZ64`, bound to `simpleLongArith.longNanoTime`, is a clock. The table names it, with no reference.

## 5. Decisions

1. **One line of the table for an operation, not for a helper.** The section asks for the kind, read off the Fortress declaration, on one line for each helper, so that a new helper cannot be forgotten. The test reads the declaration itself, so 306 lines would say again what the library says, and nine lines would say that `+` is exact. With a line for an operation, a new helper of a known operation is tested at once, not only missed, and a helper bound to the wrong operator fails, which a table by helper would not see. A binding of an operation that the table lacks fails, as asked.
2. **`ZZ`'s `CHOOSE` at a negative `n` is repaired here, not returned as a question.** Climb batch 37b left it to review-queue item 333. That item asked what to do about the property of section 2, and was closed without a change: "Both paths follow the zero rule; ... so the text stands". That was not so for `ZZ`. Four things give 0: the entry's rule; the fixed widths; the numeral fold, which makes `(-5) CHOOSE 2` 0 before the run (`IntegerLiteralFoldingVisitor.java:270`), so that a variable in place of the numeral changed the answer; and the team's own `CHOOSE` on `ZZ` in the compiler's prelude, `elif ((other = 0) OR (other = self)) AND (self >= 0) then (1).asZZ else (0).asZZ` (`CompilerBuiltin.fss:544-545` at `a874948ac`). Not taken: the extension of the binomial coefficient to a negative upper number, which no source of the team names, and which 1 is not either.
3. **The declarations are read with the tree's parser, not by patterns over the text.** The text serves only to choose the files and to count. A layout that a pattern misses would lose a helper.
4. **The test defines the two exception classes, `IntegerOverflow` and `DivisionByZero`, in its own JVM.** In the unit tests' JVM no compiled library is on the class path, so each raise searched it for the class, failed, and made the test take 124 s. The definition stands aside where a library has the class. Not taken: fewer operands whose answer is a raise, since a missing raise can show at one pair alone, as (-2^63, -1).
5. **A result on `ZZ` near 2^31 bits is not built.** 256 MB is the size of one value. The test calls `ZZ`'s shifts and power with results below 1,200 bits and with ones past 2^31 bits, never between. No answer there is known to be wrong: `bigPower`'s guard and `BigInteger.pow` (JDK 25) both estimate the size from below, as `(bitLength - 1) * b`, so neither refuses a power that `BigInteger` can hold. A power whose estimate lies below 2^31 bits and whose value lies past them is computed first and can raise only then: `BigInteger.valueOf(3).pow(1500000000)`, of 2.4 * 10^9 bits, still ran after 6 s, where `pow(2147483647)` raised at once.

## 6. What the class does not test

- The helpers that only the prelude binds (R-441, R-523, R-524, R-525), the two classes of the floats, and the integers that other helper classes answer, as `simpleChar.charCodePoint...` or `stringOps.compareTo`: outside the section.
- A new class of integer helpers whose name is not `simple...Arith`.
- The transfer of an `NN32`, `NN64` or small integer on the compiled path, and walk's boxing: the test calls the Java method. The Fortress tests hold those.
- Where the helper is itself one call of `BigInteger`, as `ZZ`'s `add`, the test shows that it is the right call, with its operands in order.

## 7. For the next piece (P-191)

The unboxing's templates can use the table as it is: `REFERENCES` answers for an operation and its types, and `operands(Binding)` gives the operands. What `call` does through the helper's method, that piece does through the code that it generates.
