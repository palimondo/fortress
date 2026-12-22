# Rung N (`rung-numerals-ranges-one-table`): the skeptic's check

Climb batch 42d. Head judged: `bf90b1428f`, whose last code commit is `d18ae413c8`; base `e95e207f4e`. One launch of this role. **Verdict: approved,** with one commit of corrections to the report and the record (`55379ae75b`), no fix of the code, no trim, nothing contested. The tables of the report are those of the worker's head, and they stand, since no code changed after it.

## What I checked

1. **The diff, line by line.** Nine rows, each equal to the row of the three deleted copies; `ZZ`'s row holds every integer. Each reader answers as before:
   - walk's `inRange`: a `ZZ` target answered `true` by the `else` arm, and answers `true` now by a row that reads no bound; the eight others as before (`Numerals.java:616-620`);
   - `rangeKey`: `holds` also asks `d >= 0`, which the base did not; `digitValue` is a magnitude at each of `Site`'s constructors (`Numerals.java:121`, `:137`, `:151`; `NumeralNumbers.java:57`, `:77`, `.abs()`), so the answer is the same;
   - `quotient`: `den.bitLength() > 31` equals `den > INT_MAX` for a denominator that is not negative, which the method makes sure of first (`:327-330`); `quotientAt` reads `den.abs()` (`:834`);
   - the checker's two refusals print the same bounds, and at `ZZ`, `Some(_)` gives no refusal where `None` gave none through `roundsToInfinity`;
   - the desugarer's `foldsTo`: the test of the name `ZZ` is the row's;
   - `sizeOutOfKind`: the same two fits and the same words.
   The table is filled in the class's static initializer and only read after it, so the rung writes no state while a program runs, and my programs ran at `FORTRESS_THREADS=1` alone.
2. **The goal.** No program can observe it, so no test is owed. What the report gives does show it: the suites, the count and distance, and the byte oracle, each read in its log. The transcript has the count and the distance started at 08:39:24 UTC on `d18ae413c8`, after the last edit of code (built at 08:38:32, committed at 08:38:51); `testQuick`, `testOneLibrary`, the oracle, the demos and `testSystem` started at 08:44:39, 09:03:18, 09:15:11 and 09:50:06; no code changed after them.
3. **The count stage, run myself,** the base build and then the worker's head, in one session, `FORTRESS_THREADS=1`, other agents' runs beside both (load average 7.7 at the first start, 13.1 at the second):

   | run | real | user |
   |---|---|---|
   | base (`/home/user/fortress-base42d`) | 4m48.445s | 4m19.091s |
   | the head | 5m45.568s | 4m16.972s |

   `diff` of my two tables prints nothing, nor of mine and the worker's; the four `run.txt` files, mine and the worker's of base and head, are equal with each tree's path replaced (`cmp`, 34 lines each). `#total 0`, `#crash none`. The order of the times is the worker's (4m44s, 4m57s), the difference the machine's load, by the user times. No second-pass code exists to compare.
4. **The report's citations,** each line of its sections 1, 3 and 8 opened on the base or the head: right. The five provenance lines are right. F-140's sentence stands in FACTS word for word as the record quotes it.
5. **The ledger:** the open rows that cite the four files are the five that the report gives, each staying. No row is filed, and none is CONTESTED.
6. **Names added** (`IntegerRange`, `integerRange`, `INTEGER_RANGES`): no other declaration or use outside the four files in the whole tree (`git grep`, `explorations/` left out).
7. **A loud failure turned quiet:** none. `integerRange` answers null for a name that is no integer type, and the callers that can meet one (`inRange`, the checker's two, `foldsTo`) test for it.

## Programs

Old code from the base build through `old-fortress.sh`, new code from the rung's build, each with private caches; the compiled runs used copies of the caches that the byte oracle had filled on each side, so nothing of either library was compiled. Each output was compared whole after the trees' paths were replaced.

- **The reserved point, a numeral at a bound that one path reads otherwise: not reached.** One program gives every one of the nine types its least and greatest value, as a numeral and as a folded constant (`2^64 - 1`, `0 - 2^63`), the default at each edge of `ZZ32` and `ZZ64`, and for each type a call of `f(x: T)` beside `f(x: QQ)` at each bound and one beyond. Old and new are the same under walk and compiled under the one library, and the two paths print the same 22 lines, among them:

      9223372036854775807 : ZZ64 / 9223372036854775808 : ZZ / -9223372036854775808 : ZZ64 / -9223372036854775809 : ZZ
      ZZ64 QQ ZZ64 QQ
      NN64 QQ NN64 QQ QQ

  Its jar's class file, and those of the next two programs, 48 entries in all, are byte for byte the same on both codes: the desugarer folds the same constants. A second program gives the bounds of `ZZ32`, `ZZ64`, `NN32`, `NN64` and `ZZ` under the compiler's prelude: the same values and the same class file, old and new.
- **Numbers of a program's own numeral coercions** at the greatest value of each type, and quotients with denominators 2147483647 and 2147483648 at their default and at `RR64` and `RR32`: the same, old and new. Walk refuses `x: RR64 = 1/2147483648` on both, R-1451.
- **Refusals, compiled:** 40 places one beyond a bound (each of the eight bounded types, both bounds, written, folded and at a return), 8 numbers of coercions and 5 sizes: the same errors at the same places with the same words, old and new, under the one library; under the prelude, which declares none of the four small types, the 20 of the other four types, the same too. `ZZ64`'s, which no gated test pins:

      The numeral -9223372036854775809 is out of range for ZZ64, whose values are -9223372036854775808 to 9223372036854775807.
      The numeral 9223372036854775808 is out of range for ZZ64, whose values are -9223372036854775808 to 9223372036854775807.

- **Refusals, walk:** sixteen programs, one numeral one beyond one bound of one type at a binding, and five with a `nat` or `int` size at or beyond its kind's range: each the same, old and new.
- **`compiler_tests/` under walk,** old against new, the fifteen programs whose names name a numeral's range, choice or default or a size as a value (`NumeralBeyondZZ32Range`, `NumeralJoinBeyondRange`, `NumeralMostSpecificCompiled`, `SizeAsValueOverflowCompiled` and their siblings): each the same.

## The drift check

**The site that the diff adds:** one, `Naming.integerRange` with its table (`runtimeSystem/Naming.java:1323-1368`), a naming-table entry by its place, named by fork X32. The diff widens no other.

**The search** of `ProjectFortress/src` for what it decides, by the decimal bounds, `MIN_VALUE` and `MAX_VALUE` in Java and Scala, bit lengths, shifts, hexadecimal bounds and the words 'whose values are' and 'out of range', found the report's places and two that it did not name:

- **walk's `FIntLiteral`** (`interpreter/evaluator/values/FIntLiteral.java:21-27`, `:40-56`): `ZZ32`'s and `ZZ64`'s bounds as four constants, by which `make` types a `nat` parameter read as a value (`BaseEnv.java:641`). It is the code behind walk's `ZZ64` for a size of 2^31 or more, R-387's;
- **the checker's `TypeWellFormedChecker`** (`:233-234`): `ZZ32`'s bounds written as text in the refusal of a size read as a value.

Both stand in declarations outside the section, and rung Z4 edits the second file, so by the drift check's rule they are reported and not moved. The report's finding on walk's `IntLiteral` conversions was narrower than the tree and than the record: the whole class is dead, and PLAN holds its removal (`coordinator/PLAN.md:72`, fork N11 of climb batch 29).

I agree with leaving `NumeralConversion.integerDefaultName` (`CoercionOracle.scala:578-581`), though the section's sentence for the skeptic reaches it: it is the default's decision, made also in `Functionals.scala:666-667`, `CodeGen.java:5885-5895` and `NumeralCoercionFold.java:393-394`, declarations outside the section, and one function for all of them is the repair (P-204), not one site respelled.

## Fixes

One commit, corrections only, `55379ae75b`, paths `REPORT.md` and `record.md`:

1. The two places above added to the report's section 8 and to the record's findings, FACTS entry and state line; settled by the drift check's rule (`coordinator/CLIMB-BATCH-42.md:1597`).
2. The dead class: the report's and the record's settled fix replaced by the record's own line of PLAN.
3. The report's section 2 and the FACTS entry said that the listed tests hold each bound, or fail if a row is wrong. No gated test refuses a numeral one beyond `ZZ64`'s bounds, and `NN64`'s is `XXXNumeralJoinBeyondRange`'s, which the entry did not name. The texts now say so. I added no test: the rung is a consolidation, and the programs above checked the row on both paths (the rulings on tests written first, `coordinator/CLIMB-BATCH-42.md:1588`).
4. The change's timing ran beside the rung's own distance stage, started in the same second; the report said only that other agents' runs were beside it.
5. F-547's and F-562's line citations moved with F-140's; the record gives the new lines.

## The curator's three criteria

- **Slower?** No. One lookup in a table of nine rows where the checker and the desugarer had one, and where walk compared a name with up to eight others; walk's dispatch key of a numeral makes four lookups where it read constants. The checker's user time is the base's.
- **The smallest change?** Yes. One class with one test, one table, one reader; the three copies and the helper `big` are gone. The class's `least` and `greatest` serve the refusals' words. I found nothing to trim that is worth a build and the suites.
- **Correct?** Yes, by the programs, the suites, the stages and the oracle above.

## Left open

Settled fixes for later batches, none a fork or an ask: the default type of an integer numeral, at five sites; `FZZ.numberAsZZ32` to `numberAsNN64` (`compiler/runtimeValues/FZZ.java:51-66`); `TypeWellFormedChecker.scala:233-234`; and, with R-387's repair, `FIntLiteral.make`.
