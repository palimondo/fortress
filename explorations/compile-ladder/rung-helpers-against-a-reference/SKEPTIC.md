# Rung H of climb batch 45: the skeptic

Judged: `47bb3f6963`, on the base `4b11603bae`. My commits: `7e8147437f`, `a56372afbe` and this file. Verdict: **approved**.

The rung adds a test, so I attacked the test: does it miss a wrong helper, and does its reference say what the specification says? The one change of an answer, `ZZ`'s `CHOOSE` at a negative `n`, I ran on both paths, old code and new.

## 1. Is it right?

**The list of the helpers.** A program of mine printed each binding that the test reads, its declared types beside the helper's Java types. 384 declarations, 306 helpers, and each Java type is the one that carries the declared type, so no call widens an `int` to a `long` by reflection. A search of the two library files for an integer type that binds a helper of another class than `simple...Arith` found none. 384 is also the count of the strings in the text.

**The references.** I wrote my own, by other formulas: the division by absolute values, Euclid's algorithm by subtraction, the coefficient as a quotient of two products, the low bits bit by bit, the bit operators by De Morgan. I called every binding at operands of another shape than the test's: runs of ones and zeros, a product or a sum built to lie beside a limit, a multiple with one more or less, and each 16-bit value for a unary operation:

    383 cases, 23162688 calls, 0 skipped; helpers that differ 0, references that differ 0

So the worker's claim that every other helper agrees stands at 23 million operands that it did not call.

**Can it miss a wrong helper?** I changed the helpers' bytecode, one instruction at a time, in every method that a bound helper reaches: a constant by one, a comparison to its neighbour or its opposite, an operation to another, a result by one. The test's own operands and references judged each change:

    347 cases, 7540676 operands, 1089215 must raise
    killed 2327, lived 513, did not verify 0

I read the 513. 508 change no answer: a bound that no value of the type reaches, a shortcut of `CHOOSE` that the slow path repeats, a guard that `BigInteger` has too. Five give a wrong answer that the test passed:

- `longOverflowingAdd`, `longOverflowingSub`, `longSaturatingAdd` and `longSaturatingSub` with their overflow mask compared with -1 for 0. They fail only where every bit of the mask is set, as at 0x5555555555555555 added to itself.
- `unsignedLongToDouble` with its kept bit joined by an exclusive or. It fails 3 above a halfway point, as at 9223372036854776835, where the two lowest bits are both set.

This is the finding that I mended (section 3, first repair).

**`CHOOSE` on both paths.** `SkChooseGrid`, a program of mine, compares `ZZ`'s `CHOOSE` with the entry's rule for `n` from -6 to 8 and `k` from -6 to 9, directly and through a generic function over `Integral[\I\]`. It checks the eight fixed widths at the same operands, the `NN` types at the natural ones, and then a negative `n` past 200 bits, a numeral beside a variable, and a sum of coefficients. Walk and the compiled run (`FORTRESS_LIBRARY=one`) print the same:

    old:  ZZ differs at 60 pairs, 60 of them at a negative n     var 1 fold 0 mixed 1    wide 1 0 0    sum 16
    new:  ZZ differs at 0 pairs, 0 of them at a negative n       var 0 fold 0 mixed 0    wide 0 0 0    sum 16

On the old code `(-5) CHOOSE 2` was 0 between numerals and 1 between variables. No answer at a natural `n` changed, and no fixed width differs from the rule. `basic-integers.tex:666-668` settles it: "If n<0 or n>m, the result is 0."

## 2. The other questions

- **Did the test come first?** Yes. The class ran red on the base's helpers at 19:49 (`choose at [-5, 0]: 1, not 0`), the walk test at 19:50 and the compiled test at 19:50, each of the two after its line `Expected failure:`. The helper changed after 20:04. All ran green after it, the class once more after its last edit.
- **Does each test say what the specification says?** Yes, for the assertions at a negative `n` and for the table's lines, which I read against `basic-integers.tex`, "Integers", and `opr-overview.tex`, subsections "Addition and Subtraction Operators" and "Multiplication, Division, Modulo, and Remainder Operators". The specification does not name `partitionL` and `cmp`. The report says so.
- **Where it belongs, and complete?** Yes. The other `CHOOSE` helpers and the numeral fold had the rule. `interpreter/glue/prim/IntLiteral.java:300` holds the team's old form, but no binding names it.
- **Smallest, and not slow?** The two tests each parse the library, some 4 s of 42. I left it.
- **A loud failure become quiet?** None. A quiet 1 became a quiet 0.
- **One line of the table for an operation, not for a helper.** The section asks for one for a helper, so that a new one cannot be forgotten. The worker's form keeps that, and also finds a helper bound to the wrong operator. I agree with it and changed nothing.
- **Is the record true?** I opened the cited lines. Two sentences of the report were wrong (section 3, second repair). `record.md` stands.
- **Does the class disturb another test?** No. Each class of `testFast` has a JVM of its own (`build.xml`, `fork="true"`), so the two exception classes that it defines reach no other test. `MethodSizeJUTest`, which reads every class of the build, passes with it.

## 3. What I changed

1. `7e8147437f`, a correction of the test. `edges` and `limits` get the bits 0101...01, with the values beside them, and `halfway` gets the values up to 3 above. Before it, the five changes of section 1 passed. After it, the same run over those five methods and `intOverflowingAdd`:

        347 cases, 8022778 operands, 1133015 must raise
        LIVED simpleUnsignedLongArith.unsignedLongToDouble:30 0L to 1 (1 cases)
        LIVED simpleUnsignedLongArith.unsignedLongToDouble:30 IFLT to IFLE (1 cases)
        killed 88, lived 2, did not verify 0

   The two that live differ only at 0, where both branches give 0.0. On the true helpers, `FORTRESS_THREADS=4 ant testOnly -DtestPattern=IntegerHelpersJUTest`: `Tests run: 2, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`, 41.7 s at a load of 22. After that run I reworded one comment; the class file compiled from it is the same, byte for byte.

2. `a56372afbe`, corrections of the report.
   - Decision 5 said that `bigPower` refuses some powers that `BigInteger` can hold, since `BigInteger.pow` estimates the size from above. In JDK 25 it estimates from below, as the helper's own guard does. `javap -c java.math.BigInteger` shows the sum `bitLength * exponent + shift - exponent` compared with 2^31 - 1. A run shows it too: `pow(2147483647)` of 3 raises at once, and `pow(1500000000)`, past 2^31 bits but with an estimate below them, still ran after 6 s. So no power that `ZZ` can hold is refused. A program that raises 3 to 1073741840, which fits, computed for two minutes under walk and raised nothing, until I stopped it.
   - It called review-queue item 333 the curator's. The file that it cites says "no default on record".
   - The operands and their number are those of the test as it stands.

Nothing is contested.

## 4. Points to report

- **Each helper whose answer differs from the reference:** `simpleArbitraryPrecisionArith.choose`, repaired. `n CHOOSE k` on `ZZ` for `n < 0 <= k` prints 0 where it printed 1, on both paths. No other.
- **A helper whose kind the library's declaration leaves open:** `partitionL` at a value of 0 or less, the size of `cmp`'s answer, and the clock, as the report has them.

The rung changes neither the checker nor the name binding, so I ran no count.
