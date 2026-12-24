<!-- Climb batch 44, run 2, rung B: DIVREM, DIVMOD, DIVIDES and QQ's CMP in either order of their operands; n SEQV 7 true for a ZZ64 7, by a numeral that has the value's type at Any too; the library's general = comparing two numbers by their exact values, so that a generic Euclid runs compiled; and the tests that climb batch 43 owed. -->

# Rung B: integers and fractions in either order, a numeral beside a value at `Any`, equality by value, and owed tests

Base `04d3f8648b`. The commits, one for each step:

| commit | step |
|---|---|
| `ba27cdda02` | the owed tests that need no repair |
| `fe5d758e08` | `DIVREM`, `DIVMOD`, `DIVIDES` at each integer type |
| `3e9e0f779f` | `QQ`'s own `CMP` |
| `70b7678164` | `avFlat` in the api `String` |
| `91300c3778` | a numeral beside a value at `Any`: `n SEQV 7` |
| `56aaa9cda6` | the general `=` by the exact value |
| `c7690d87f1` | an expected failure for a defect that I met |

## 1. What was wrong, and what changed

1. **`i DIVREM n` for a `ZZ32` and a `ZZ64`** was refused on both paths, and so were `DIVMOD` and `DIVIDES` (R-1681). The three stood once, in `Integral`, whose `self` is the trait, into which no integer converts. Each of the nine integer types now declares them at its own type, after its `LCM`, as it declares `MINNUM` and `floorAverage` (P-47). `Integral` keeps its bodies for generic code. An unsigned type's `DIVMOD` is `(self DIV b, self MOD b)`, since there the floor is the truncation.
2. **`z CMP q` for a `ZZ32` and a `QQ`** was refused (R-1654). `QQ` now declares its own `CMP`, with the body of `StandardPartialOrder`'s.
3. **`n SEQV 7` for a `ZZ64` 7** was `false`, on both paths. A numeral that a declaration takes beside a value at one type has the value's type now also where that type is wider, as `Any`. Two limits stay: a more specific declaration that the numeral's own conversion reaches, and the arguments of a varargs parameter of such a type, which stand each by itself. The checker's change is `DeclarationChoice.choose` and `atOneType`; the interpreter's `OverloadedFunction.bestMatchForNumerals` and `atOneType`, and `NonPrimitive.atValuesBeside`. It is the finished patch 7, with two repairs of its interpreter half (section 5, decision 2).
4. **`n = x` for the `ZZ64` 3 and the `RR64` 3.0** was `false` with no error, and so were the ten pairs that no type takes both. Compiled, so was a number that its static type hides beside one of another type: `b = 0` in code over `I extends Integral[\I\]`, where a generic Euclid then divided by zero. The library's general `=` now compares two numbers of the library's types by their exact values, in `QQ`, and any other two values by `SEQV`. An infinity of `QQ` is 1/0 or -1/0 and equals the float's infinity of its sign; a float's NaN has no value and equals nothing. It is the finished patches 8 and `infinities.patch`, as they are.
5. **The owed tests:** section 4.

## 2. What governs each

- **1.** `Specification/basic-lib/basic-integers.tex:306`: "opr DIVREM(self, other: ZZ): (ZZ,ZZ)" on `ZZ` itself. A conversion reaches a parameter only where its declared type "is exactly the type U being coerced to" (`Specification/basic/conversions-coercions.tex:113-115`), so the body in `Integral` cannot take the call. P-74 converts the narrower integer.
- **2.** `Specification/basic-lib/numbers.tex:417`: "opr CMP(self, other: QQ): Comparison".
- **3.** P-173. The specification's text on it is the revival's own, and changes with it.
- **4.** The curator's answer to review-queue item 714, with P-74 and P-209. The Working Draft states no `=` between numbers of two types; within `QQ`, `=` "allow[s] any rational value to be compared numerically to any other rational value" (`numbers.tex`, "Rational Numbers").

## 3. The tests, failing and passing

The two commands. **walk:** `explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> <files>`. **compiled:** `explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`, on a list of my own under the one library, which it builds from this tree.

Expected failure, as echoed before the base's runs: "DivRemNarrowerIntegerFirstWalk stops at 'Failed to find any matching overload' for DIVREM at (ZZ32, ZZ64), RationalCmpIntegerFirst at the same for CMP at (ZZ32, QQ)"; "NumeralEqualsNumberWalk prints FAIL at 'a ZZ64 and a numeral are strictly equivalent'; NumeralMostSpecificWalk prints FAIL at 'a declaration that takes both at Any' (zz32 for zz64); NumberMixedEqualityWalk prints FAIL at 'ZZ64 and RR64 of one value'". Compiled: "'Could not check call to operator DIVREM'", "'Could not check call to operator CMP'", the three others "as under walk", "StringAvFlat 'has no getter called avFlat'".

| test | on the base, walk | on the base, compiled |
|---|---|---|
| `tests/DivRemNarrowerIntegerFirstWalk` | 'Failed to find any matching overload' | 'Could not check call to operator DIVREM' |
| `tests/RationalCmpIntegerFirst` | 'Failed to find any matching overload, args = (5: ZZ32,QQ)' | 'Could not check call to operator CMP', 7 errors |
| `tests/NumeralEqualsNumberWalk` | 'FAIL: a ZZ64 and a numeral are strictly equivalent' | the same |
| `tests/NumeralMostSpecificWalk` | 'FAIL: zz32 =/= zz64; a declaration that takes both at Any' | the same |
| `tests/NumberMixedEqualityWalk` | 'FAIL: ZZ64 and RR64 of one value' | the same |
| `tests/StringAvFlat` | passes | 'String.StringStats has no getter called avFlat' |

The first run of `DivRemNarrowerIntegerFirstWalk` and `RationalCmpIntegerFirst` failed another way, on a missing parenthesis in assertions of mine, 'Loose operators … and AND have incomparable precedence'. I corrected them and saw both fail as expected.

**The two groups that 4 adds, seen failing compiled apart,** each as a program of its own against the base's one library, since the file stops at its first failure. Expected failure, as echoed: "EuclidGroup stops with DivisionByZero at ZZ64, after ZZ passes; HeldGroup prints FAIL at 'a ZZ64 typed by an unbounded parameter', false for true".

    FortressException: class fortress.FortressLibrary$DivisionByZero with string Division by zero
    FAIL: false false false false true =/= true true true true false; a ZZ64 typed by an unbounded parameter

**The interpreter's own repair in 3.** Three assertions more in `NumeralMostSpecificWalk`, on the build that held patch 7 as it was. Expected failure, as echoed: "FAIL at 'a declaration whose one parameter is a pair takes the two as its elements', zz32 for zz64".

    FAIL: zz32 =/= zz64; a declaration whose one parameter is a pair takes the two as its elements

**Passing.**

- After 1, 2 and `avFlat`: walk 'OK (5 tests)' and 'OK (10 tests)', with `RationalTest`, `SmallIntegerTypes`, `ComparisonAtNaNWalk` and the team's `intPrim`, `longPrim`, `simpleSum`, `LongStringTests`. Compiled, 10 of 13 programs passed; the other three fail on the base for other reasons (section 6).
- After 3: walk 11 of 12, the twelfth waiting for 4; the six tests that hand two arguments to a declaration over `Any` or `Number`, 'OK (6 tests)'. Compiled: 'LISTED 12 PASS 12 FAIL 0'.
- After 4: walk 'OK (12 tests)'. Compiled: 'LISTED 13 PASS 13 FAIL 0'.
- `one_library_tests`, the 36 `.test` files that compare values or take them at `Any` or `Number`, with this rung's three, `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh`: 'OK (87 tests)'. `compiler_tests`, on the prelude, the 86 files that name a numeral or `SEQV`: 'OK (122 tests)'.
- The unit tests that name the choice of a declaration, `ant testOnly -DtestPattern=ChoiceJUTest`: `DeclarationChoiceJUTest` 4 tests and `KeptChoiceJUTest` 7, no failure; and `MethodSizeJUTest` 2, `OverloadJUTest` 2, no failure.
- `programs/EqEdges.fss`, on the edges of the exact value, a subnormal float, 2^1023, 2^64 - 1, a negative one, tuples, a count in a `List[\Any\]`, values that are no numbers, prints the same on both paths but for one: a program's own number type typed `Any` beside a `ZZ64`, `true` under walk, which is R-1016.
- The programs of `explorations/reviews/equality-across-types-2026-12-23/` print the same on both paths: `EuclidAnyInteger` 6 at `ZZ`, `ZZ64` and `ZZ32`; `HiddenNumbers`, `Infinities`, `TenPairsBothOrders` and `LawsOfEquals` as the study says. So does `MeetOneCallTwice` of the run's patches, also with `-Dfortress.analyzer.answers.cache=false`.

**The checker's speed (P-148).** The count stage, `explorations/coordinator/tools/checker-count/run.sh`, once on the base build and once on `c7690d87f1`, one after the other, beside nine other rungs: 134 s and 163 s of CPU time (`user`), 2 min 1 s and 2 min 16 s in all; load 22 at the first start and 18 at the second; Intel Xeon at 2.10 GHz, 4 CPUs, booted at 14:38 UTC on 23 December; OpenJDK 25; `FORTRESS_THREADS=1`. The tables are equal, `#total 0`, `#crash none`, and so are the two outputs line by line, but for the tree's path. Nothing to mend. The choice reads nothing new that a kept answer's key lacks: the value's type and the parameter's, and whether that is a varargs one, are in `QuestionShape`, the first in an argument's shape and the others in a declaration's arrow.

## 4. The owed tests

- `compiler_tests/NumeralMostSpecificCompiled.fss` gains `m(1, 2)`, which answers "pair" (R-1547), and `3037000500 + j` for a `ZZ32` `j` of 1, the `ZZ64` 3037000501 (R-327). Both held on the base; 'OK (2 tests)'.
- `tests/InferCoercionRungK.fss:21`, before `sameAddK[\T extends Number\]`, after `sameAddK[\T extends { Number, AdditiveGroup[\T\] }\]` (R-1676). It passes on both paths.
- `Library/String.fsi` declares `getter avFlat(): RR32` of `StringStats` (R-1677). `one_library_tests/OneLibraryStringStatsAvFlat.test` is the promoted expected failure, and compiles `tests/StringAvFlat`, which step 7 now also runs.
- `tests/NatValueZZ32Walk.test`: the key matches the checker's refusal too.
- `tests/RR32SiblingRungV.fss:65`, `:66`, `:70`, `:71`: the messages name `RR64`'s own `=` with the `RR32` converted, and `RR32`'s own `<` with the numeral at `RR32`. The values stay.
- The three shifts of an `NN64` by a written numeral stand in `tests/ShiftNN64ByNumeralWalk.fss`, which walk runs and the checker refuses, 'Ambiguous coercion' (R-1277). In their old places: `tests/NativeHelperShiftPowerWalk.fss:172-173`, `three RSHIFT 1` is `three RSHIFT one64` and `top64 RSHIFT 63` is `top64 RSHIFT c32`, each count a variable of the numeral's value; `tests/WrapOperatorsRungD.fss:68`, `oneUL LSHIFT 32` is 4294967296.
- The team's `tests/XXXtypeParamShadowing.fss` is `tests/typeParamShadowing.fss`, with a `.test` that asks for 'Type T is already declared.' Its one changed line is the component's name.

**Step 7's list gains nine programs,** each seen passing by `run.sh`: `DivRemNarrowerIntegerFirstWalk`, `RationalCmpIntegerFirst`, `StringAvFlat`, `InferCoercionRungK`, `NatValueZZ32Walk`, `NativeHelperShiftPowerWalk`, `WrapOperatorsRungD`, `typeParamShadowing`, and the team's `intPrim`, whose `256 DIVIDES 65536` of two numerals reaches `ZZ32`'s own `DIVIDES`.

**Where the assertion of each renamed file is now.**

| file that is gone | its assertions are in |
|---|---|
| `tests/XXXDivRemNarrowerIntegerFirstWalk.fss` | `tests/DivRemNarrowerIntegerFirstWalk.fss` |
| `tests/XXXRationalCmpIntegerFirst.fss` | `tests/RationalCmpIntegerFirst.fss` |
| `tests/XXXtypeParamShadowing.fss` | `tests/typeParamShadowing.fss` and its `.test` |
| `one_library_tests/XXXOneLibraryStringStatsAvFlat.test` | `one_library_tests/OneLibraryStringStatsAvFlat.test` |

In `tests/XXXNumeralBesideAnyWalk.fss` four assertions that two numbers of one value are unequal, at `a = 0`, `a = 7`, `m = 7` and `m = k`, are gone. `tests/NumberMixedEqualityWalk.fss` asserts the opposite of each on both paths. What stays of the difference between the paths is asserted in their place, and I ran each case under both: walk `true`, compiled `false`.

## 5. Decisions

1. **The three operators on each type, not generic top-level functions.** The judge of `rung-library-small-integers-rr64-ranges` chose this form for `floorAverage`, by P-47. Not taken: two generic functions, shorter and right, but no functional methods.
2. **Patch 7's interpreter half extended in two places, so that both paths give one answer** (P-209). As it was, walk and the compiled path differed at two forms where they had agreed before it:
   - at an instance of a generic declaration, `parted[\Any, Any\](n, 7)` for `parted[\A, B\](a: A, b: B)`, or an object `Two[\A, B\]` made so, walk saw two parameters of type `Any` and made the 7 a `ZZ64`, where the checker sees two type parameters. The rule for a declaration's own type parameters was already in `OverloadedFunction.ownParameterAt`; it is now a method, `NonPrimitive.ownTypeParameterAt`, that both places ask, and an object's constructor answers it too;
   - at a declaration of one tuple parameter, `ofPair(p: (Any, Any))` called as `ofPair(n, 7)`, walk had one argument, a tuple, and left its 7 a `ZZ32`, where the checker takes the tuple's elements as the arguments. `atValuesBeside` now does so too.

   Not taken: to leave both to the gap ledger, since the patch made them. `programs/AnyBeside.fss` and `AnyBeside2.fss`, functions, operators, methods, functional methods, constructors, function values, local functions and tuples, print the same on both paths. A function value whose own parameter types are wider than those of the arrow type that it is called at does not: `SKEPTIC.md`, finding 2.
3. **The patches 8 and `infinities` as they are.** Not taken: an arm that compares two integers in `ZZ`, not in `QQ`, for speed. Two numbers of one type reach that type's own `=` also where they are typed `Any` or by a type parameter, as on the base; only a pair of two types runs the general body. `programs/TimeEq.fss`, compiled, 200,000 comparisons a figure, the third round of one run on each tree, the machine loaded as above:

   | milliseconds | base | here |
   |---|---|---|
   | two `ZZ32`, or two `RR64`, typed `Any` | 5, 5 | 5, 5 |
   | a `ZZ64` and a `ZZ32` typed `Any` | 41 | 105 |
   | a `ZZ64` and an `RR64` typed `Any` | 43 | 700 |
   | `a = 0` for a `ZZ32` typed by `I extends Integral[\I\]` | 36 | 98 |

   So a comparison across two types takes about half a microsecond for integers and 3.5 with a float. No team program does it in a loop that I know of, and the gate times microGPT.
4. **`m(1, 2)` and `3037000500 + j` in `NumeralMostSpecificCompiled`,** the file on which declaration a numeral reaches, not in a new file.
5. **Three commits for `DIVREM`, `CMP` and `avFlat`,** though they were compiled together: each is a repair of its own row.

## 6. Defects

- **New, not repaired:** compiled, a numeral in a tuple that a type parameter takes whole keeps its numeral type in the instance: `Cell((s, 7))` is no `Cell[\(String, ZZ32)\]`. The base does the same. Row `NEW-B-1`, with the expected failure `one_library_tests/XXXOneLibraryPairWithNumeralInstance.test` and its `OneLibraryPairWithNumeralInstanceLink.test`. Seen red once with the numeral bound first: 'Did not see expected failure'.
- **On record:** `tests/DivRemDivModWalk.fss` compiles and dies, 'VerifyError: Inconsistent stackmap frames', at `ignore(f())` of a pair in a `try`, on the base too. That is R-1166, which rung P repairs, so step 7 can gain the program after the merge.
- **Not looked into:** `tests/IntegerOrderNumerals.fss` and `tests/NumberOrderListDeclarations.fss`, which are not on step 7's list, are refused compiled, the first at `Library/Shuffle.fss:23`, the second at `even(4)`, `odd(3)` and a closure's type. None of it is at a line of this rung.

## 7. Sentences of the specification made false

All are corrected here, with their old and new words in `decision-record.md`: `conversions-coercions.tex:146-148`, `literals.tex` after `:242`, and in `appendices/changes.tex` the effects of `revival-asfloat` (`:3133-3145`) and `revival-numerals` (`:5934-5947`), and the entries `revival-numeral-beside` (`:7825`, `:7870`) and `revival-generic-equals` (`:7938`, `:7959`, `:7974`, `:7982-7985`). The LaTeX builds, 'BUILD SUCCESSFUL' twice, with no undefined or doubled reference. No passage names a row that closes here: `grep -rn '~1681\|~1654\|~1676\|~1677' Specification --include=*.tex` prints nothing. Row 1016's three places stay true.

## 8. Points to report

- **A printed line that changes with 3.** None found. In the library, the demos and microGPT the declarations over two parameters of type `Any` that a call reaches with a number are `SEQV` alone (`grep` for two such parameters: `Library/FortressLibrary.fss:5291`; the others join, throw or hold functions). Of the tests, `Brackets`, `sequivTest`, `generatorTest`, `naiveSeq`, `IntegerMinMaxRungM`, `StringLiteralIdentityWalk` and `TypecaseTypeOnlyElementWalk` have such a function; all pass. I ran no demo, no suite and no microGPT: the gate does.
- **A comparison whose answer changes with 4.** In the tests, the four of `XXXNumeralBesideAnyWalk` (section 4), each a `false` at two equal numbers, asserted by the revival. In the library, the demos and microGPT none found, by the probe's marker and not by a run of mine.

## 9. For the gather

- Each step applies alone. The checker's change is in `DeclarationChoice.scala`, at `choose` and `atOneType`, as the batch's record says.
- Beyond the record's list, the third step edits `FunctionClosure.java` and `Constructor.java`, one short method each.
- Compiled programs of a pair at `Any` need rung P: `println((x, 7))` stops the code generator here (R-1080).
