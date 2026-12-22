# Rung N (`rung-numerals-ranges-one-table`): the numerals' three range tables made one, in `runtimeSystem/Naming`

Climb batch 42d (run 4 of `CLIMB-BATCH-42.md`), branch `wip/rung-numerals-ranges-one-table`, base `e95e207f4e`.

- problem: an integer type's values written three times, walk's constants, the checker's `integerRanges` and the desugarer's `ranges`, which run 3's review names one decision written in several places, its section 7, site 3 (`explorations/reviews/batch-42c-review.md:196`); at the base, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/values/Numerals.java:244-255`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:676-685`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala:39-46`.
- spec: a numeral out of its place's type's range is a static error, `Specification/basic/expressions/literals.tex:226`; a `nat` or `int` size's values are `NN32`'s or `ZZ32`'s, `Specification/basic/trait-parameters.tex`, "Nat and Int Parameters" (cited at `runtimeSystem/Naming.java:1370-1379`); no rule changes.
- precedent: Z2's one fit of a size to its kind, `Naming.sizeOutOfKind`, a function of the run time's `Naming` that the checker (`scala_src/typechecker/TypeWellFormedChecker.scala:186`), walk (`interpreter/evaluator/EvalType.java:281`) and the class loader (`runtimeSystem/MethodInstantiater.java:227`) call (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1333-1341` at the base).
- deviation: the table holds a ninth row, `ZZ`'s, with no least and no greatest value, where each copy held eight rows and the desugarer tested the name `ZZ` apart (`CoercionDesugarer.scala:57` at the base); the reader answers a value class with its test (`Naming.IntegerRange.holds`), where Z2's function answers a refusal's words; walk's two tests that an `int` holds a quotient's denominator read the bit length, not the table's `ZZ32` row (`Numerals.java:333`, `:834`).
- historical: `ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala`, `ProjectFortress/src/com/sun/fortress/compiler/desugarer/CoercionDesugarer.scala` (each in `a874948ac`; `Numerals.java` is the revival's).

## 1. What changed and why

The goal: an integer numeral's range at each of the nine integer types is read from one table, in `runtimeSystem/Naming` beside `sizeOutOfKind`, by walk, the compiled checker and the desugarer, and no copy of the ranges is left among them (P-204, "Consolidate before complicating"; fork X32). No program's result changes.

**The table as made** (commit `6217afe73e`, step 1):

- `Naming.IntegerRange` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Naming.java:1323-1339`), a final class of two public final fields, `least` and `greatest` (`java.math.BigInteger`, each null where the type has none), and `public boolean holds(java.math.BigInteger v)`, whether `v` lies between them.
- `private static final Map<String, IntegerRange> INTEGER_RANGES` (`:1349-1360`), nine rows by name, each bound written as its decimal numeral: `ZZ8` -128 to 127, `ZZ16` -32768 to 32767, `ZZ32` -2147483648 to 2147483647, `ZZ64` -9223372036854775808 to 9223372036854775807, `NN8` 0 to 255, `NN16` 0 to 65535, `NN32` 0 to 4294967295, `NN64` 0 to 18446744073709551615, and `ZZ` with neither bound.
- The reader, `public static IntegerRange integerRange(String type)` (`:1366-1368`): the row of one of the nine names, null for any other name.
- `sizeOutOfKind` (`:1380-1388`) reads the `NN32` and `ZZ32` rows for its two fits, `fitsNat` and `fitsInt`, and for the bounds that its words print; its answers and its words are as before (its two fits were `v.signum() >= 0 && v.bitLength() <= 32` and `v.bitLength() <= 31`, which are exactly those rows).

**The readers, before and after** (commit `d18ae413c8`, step 2):

| reader | before (at the base) | after |
|---|---|---|
| walk, `Numerals.integer` (a numeral's default) | `INT_MIN`/`INT_MAX`, `LONG_MIN`/`LONG_MAX` (`Numerals.java:283`, `:286`) | `Naming.integerRange("ZZ32").holds(v)`, `("ZZ64")` (`:271`, `:274`) |
| walk, `Numerals.inRange` (a numeral at a place) | eight `if` arms choosing `lo` and `hi` (`:628-641`) | one `Naming.integerRange(n)`, `range.holds(...)` (`:616-620`) |
| walk, `Numerals.rangeKey` (dispatch key) | `NN32_MAX`, `NN64_MAX` (`:1202-1203`) | `integerRange("NN32").holds(d)`, `("NN64")` (`:1181-1182`) |
| walk, `Numerals.smallRangeKey` and `within` | `ZZ8_MIN` ... `NN16_MAX` (`:1225-1234`) | `within(x, "ZZ8")` ... `within(x, "NN16")`, `integerRange(type).holds(x)` (`:1204-1213`) |
| walk, `Numerals.quotient`, `quotientAt` (an `int` holds the denominator) | `den.compareTo(INT_MAX) > 0` (`:345`, `:855`) | `den.bitLength() > 31`, `den.abs().bitLength() > 31` (`:333`, `:834`) |
| checker, `NumeralConversion.numeralOutOfRange` | `integerRanges.get(name)` (`CoercionOracle.scala:732-735`) | `Option(Naming.integerRange(name))`, `!r.holds(v)`, `r.least`, `r.greatest` (`:722-724`) |
| checker, `NumeralConversion.numberRefusals` | `integerRanges.get(target)` (`:816-818`) | `Option(Naming.integerRange(target))` (`:806-808`) |
| desugarer, `CoercionDesugarer.foldsTo` | `name == "ZZ" \|\| ... \|\| ranges.get(name).exists(...)` (`CoercionDesugarer.scala:56-58`) | `name == "RR64" \|\| name == "RR32" \|\| Option(Naming.integerRange(name)).exists(_.holds(i.getIntVal))` (`:49`) |

**Each copy deleted:** walk's twelve constants `INT_MIN` to `NN16_MAX` (`Numerals.java:244-255` at the base); the checker's `integerRanges` and its helper `big`, which nothing else called (`CoercionOracle.scala:676-685`); the desugarer's `ranges` (`CoercionDesugarer.scala:39-46`) and its test of the name `ZZ`. A grep of `ProjectFortress/src`, `Library`, `ProjectFortress/LibraryBuiltin`, `ProjectFortress/tests` and `ProjectFortress/*_tests` for `integerRanges`, `NN16_MAX`, `ZZ8_MIN` finds nothing left.

**Lines:** `git diff --numstat e95e207f4e d18ae413c8`: `Naming.java` 52 added, 4 removed; `Numerals.java` 16, 37; `CoercionOracle.scala` 7, 17; `CoercionDesugarer.scala` 2, 11: 77 added, 69 removed. Of the added lines, 47 are the table, its class and its reader with their comments in `Naming`.

## 2. What shows the goal met

No Fortress program can observe the goal: a consolidation changes no program's result, so no test comes first (the curator's rulings of 2026-12-16, `CLIMB-BATCH-42.md`, "The rulings on tests written first"; P-102). What shows it met:

- **The table's rows are the copies' rows.** Each of the eight bounded rows equals the row that each copy held, by reading: walk's constants (`Integer.MIN_VALUE`, `Long.MAX_VALUE`, `2^32 - 1`, `2^64 - 1`, -128, 127, -32768, 32767, 255, 65535), the checker's and the desugarer's (the same numbers). `ZZ`'s row, which holds every integer, answers as the desugarer's `name == "ZZ"` did, as walk's `inRange`'s `else return true` did for `ZZ` (its `holds` reads no bound, so a null value is never read), and as the checker's `None` arm did (`roundsToInfinity` answers `None` at `ZZ`).
- **The checker's results on the library are the same:** the count stage's table and its `run.txt` at `d18ae413c8` equal the base's (section 6).
- **The suites,** whose tests hold numerals at each bound of each integer type on both paths (`tests/NumeralOutOfRangeSmallIntegers`, `NumeralOutOfRangeNN32Walk`, `NumeralOutOfRangeWalk`, `NumeralAtReturnOutOfRangeWalk`, `SmallIntegerTypes`, `NumeralCoercionBodyWalk`, `NumeralFoldWalk`, `IntegerConversionsWalk` and their families; `compiler_tests/XXXNumeralBeyondZZ32Range`, `XXXNumeralBeyondRangeInTuple`, `XXXNumeralJoinBeyondRange`, `XXXNumeralCoercionNumberRangeCompiled`, `XXXNatRangeChecker`, `XXXNatArithRangeChecker`, `XXXSizeAsValueTooLargeRefused`, eleven `.test` files pinning the refusals' words 'is out of range for'), all pass (section 5). One bound is not among them: no gated test refuses a numeral one beyond `ZZ64`'s least or greatest value (`NN64`'s is `compiler_tests/XXXNumeralJoinBeyondRange`); the skeptic's programs hold both, on the base's code and on this rung's, with one answer (`SKEPTIC.md`, "Programs").
- **The byte oracle:** jars differing 0 of 339, the negative control 52 of 52 (section 7).

## 3. Where the fix belongs, and the precedent

The place is the brief's (fork X32): `runtimeSystem/Naming`, beside `sizeOutOfKind`, the run time's place where Z2 put a size's one fit (fork X27), which walk and the checker already import (`EvalType.java:281`, `TypeWellFormedChecker.scala:28`) and which depends on no class of the checker. The precedent is Z2's `sizeOutOfKind`, one function of `Naming` that three layers call. Two other sites read a size's kind range, both through `sizeOutOfKind` already (`MethodInstantiater.java:227`, `compiler/runtimeValues/FZZ32.java:39`), so `sizeOutOfKind` reading the table brings them in too.

The ways the language's implementation offers: (a) a table of a value class with its test, read by name (taken); (b) a table of pairs, `BigInteger[]`, each reader comparing its own bounds, which leaves the fit, `lo <= v <= hi`, written at each reader; (c) two readers, `integerMin` and `integerMax`, the same; (d) one predicate `fits(type, v)` and a second reader for the bounds that the checker's words print, two functions for one table. (a) decides the fit once and gives the words their bounds.

## 4. What the specification settles

Nothing changes: the ranges are the types' (`Specification/basic-lib/basic-integers.tex`, the widths), and the rule that refuses a numeral outside them stands (`basic/expressions/literals.tex:226`). No rows close (a consolidation), so no sentence of the specification names a closed row. A grep of `Specification` for `integerRanges`, `CoercionDesugarer`, `Numerals.java`, `NumeralConversion`, `sizeOutOfKind` and `Naming.java` prints nothing. **Sentences of the specification made false: none.**

## 5. The suites

The change edits Java and Scala of walk, the checker and the desugarer (a phase that the compiled path runs) and the run time's `Naming`, which walk, the checker and the loader read, so the three commands ran once each on `d18ae413c8`, after the last edit of code (`tests-running.md`, "When to run a whole suite"):

- `ant testQuick` (the compiler, othercompiler and library tracks), 18 minutes 26 seconds:

      [junit] Tests run: 105, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 300.751 sec
      [junit] Tests run: 69, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 318.785 sec
      [junit] Tests run: 1697, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,093.381 sec
      BUILD SUCCESSFUL

- `ant testOneLibrary` (the onelibrary track), 46 minutes 38 seconds under a load of 7 to 11:

      [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 2,787.287 sec
      BUILD SUCCESSFUL

- `ant testSystem` (walk's suite, four shards), 15 minutes 22 seconds:

      [junit] Tests run: 270, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 872.989 sec
      [junit] Tests run: 280, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 890.87 sec
      [junit] Tests run: 271, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 912.551 sec
      [junit] Tests run: 284, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 916.129 sec
      BUILD SUCCESSFUL

- The demos, since walk changed (`tests-running.md`, "Outside the gate"): `bash tmp/run-demos.sh tmp/demos`, the driver of `rung-team-demos/REPORT.md`, "Commands worked out", printed `demos: 52 run, 52 reached their end`.

The four-thread atomic runs are not asked: the change is not near transactions, top-level mutable state or the class loader's first load (`compiler.md`, "Testing an edit here").

## 6. The stages and the checker's time

Both stages ran once on `d18ae413c8`, the final code; no change of code followed their start.

**Count** (`explorations/coordinator/tools/checker-count/run.sh tmp/rung-numerals-ranges-one-table/checker-count-postedit.txt tmp/rung-numerals-ranges-one-table/cc-post`):

    #total	0
    #locations	0
    #crash	none

`diff explorations/compile-ladder/climb-batch-42c/gate/checker-count.txt` against it prints nothing: the table is the last landed gate's.

**Distance** (`explorations/coordinator/tools/distance/run.sh tmp/rung-numerals-ranges-one-table/distance-postedit.txt tmp/rung-numerals-ranges-one-table/dist-post`), with `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-42c/gate/distance.txt tmp/rung-numerals-ranges-one-table/distance-postedit.txt`:

    DISTANCE SAME   0

The table differs from the gate's only in its `#seconds` and `#machine` rows. The per-site list `explorations/compile-ladder/gate/distance-sites.tsv` and `dist-post/errors.tsv` each hold only the header row, equal after sorting: no site moved.

**The checker's time** (`compiler.md`, "The checker's time", steps 1 to 6). Step 1: the change is `d18ae413c8`. Step 2, one run of each, in one session, on the same machine: `nproc` 4; `model name : Intel(R) Xeon(R) Processor @ 2.10GHz`, `cpu family : 6`, `model : 207`, `cpu MHz : 2100.000`; booted 2026-12-21 01:30:40 (`uptime -s`); openjdk 25.0.5.1; `FORTRESS_THREADS=1`; other agents' stages and suites ran beside both runs, and the rung's own distance stage, started in the same second, beside the change's (load average 4.84 at the base's start, 3.40 at the change's).

| run | tree | command | real |
|---|---|---|---|
| base | this worktree at `e95e207f4e`, before the first edit, its build the base build's seeded copy | `time explorations/coordinator/tools/checker-count/run.sh tmp/rung-numerals-ranges-one-table/count/base.txt tmp/rung-numerals-ranges-one-table/count/base` | 4m44.486s |
| change | this worktree at `d18ae413c8`, built | `time explorations/coordinator/tools/checker-count/run.sh tmp/rung-numerals-ranges-one-table/checker-count-postedit.txt tmp/rung-numerals-ranges-one-table/cc-post` | 4m56.723s |

The base ran in this worktree before its first edit rather than in `/home/user/fortress-base42d`, which the brief keeps for the old code's runs through `old-fortress.sh`; the seeded build is a copy of the base build's classes. Within the noise: no slowdown of several times. `diff` of the base's and the change's tables prints nothing, and their `run.txt` files, each tree's path replaced by `TREE`, are equal (`cmp` silent; 34 lines each).

Step 3, the second pass: a JFR profile of the count stage on the change (`JAVA_TOOL_OPTIONS='-XX:StartFlightRecording=filename=.../rec-%p.jfr,settings=profile'` before the same command; the checker's recording 19,589 execution samples). Its top frames, `jfr view hot-methods`:

    com.sun.fortress.scala_src.nodes.Walker.walkCases7$(Walker, Object)        1,593   8.13%
    com.sun.fortress.scala_src.useful.ASTGenHelper$.scalaify(Object)            1,084   5.53%
    com.sun.fortress.scala_src.nodes.Walker.walkCases2(Object)                  1,009   5.15%
    com.sun.fortress.scala_src.nodes.Walker.walkCases4(Object)                    931   4.75%
    com.sun.fortress.scala_src.nodes.Walker.walkCases0(Object)                    924   4.72%

A count over every sample's whole stack (`jfr print --events jdk.ExecutionSample --stack-depth 200`): `Naming.integerRange` stands in 0 samples, `Naming.sizeOutOfKind` in 0, `NumeralConversion$.numeralOutOfRange` in 5 and `NumeralConversion$.numberRefusals` in 4, none of them in the reader. The new code is one hash lookup where the old was one; the profile shows no gain to take, so the pass changed nothing. Step 4: no code changed, so no `pass` run: `change`'s results stand for it. Step 5: the change reuses no answer. Step 6: above.

## 7. The byte oracle

`explorations/coordinator/tools/byte-oracle/oracle.sh /home/user/fortress-base42d /home/user/fortress-numerals-ranges-one-table /home/user/fortress-numerals-ranges-one-table/tmp/rung-numerals-ranges-one-table/oracle`, on `d18ae413c8`'s code, exit 0:

    TOTAL jars 339, entries 34740, classes 27257, jars differing 0
    FLIPS 52, caught 52
    EXIT=0

No class that the code generator writes or the class loader stamps for the oracle's set (the prelude, the one library's fourteen components, the two `CC64Mandelbrot` programs, microGPT's three quick checks and the gate's atomic programs) differs, and the negative control caught every flip. It covers nothing of walk and no refusal of the checker; the suites and the count stage cover those.

## 8. The drift check's places

The sites that the diff adds or widens: one, the table and its reader (`Naming.java:1323-1368`), a naming-table entry's kind by fork X32. A search of `ProjectFortress/src` for what it decides, each type's least and greatest value, by the decimal bounds (`4294967295`, `18446744073709551615`, `65535`, `32767`, `32768`, `255`, `-128`, `127`), by `Int.MinValue`, `Int.MaxValue`, `Long.MinValue`, `Long.MaxValue`, `Integer.MIN_VALUE`, `MAX_VALUE`, `shiftLeft(32)`, `shiftLeft(64)`, and by bit-length tests (`bitLength() <= 31` and its kin, `bitLength < 32`, `l <= 31`), prints, besides the table:

- **Kept by the brief:** the native helpers' own `MIN` and `MAX` (`nativeHelpers/simpleShortArith.java:12`, `simpleUnsignedShortArith.java:12` and their byte siblings), which the arithmetic reads, rung C1's table's (I.skeptic.5), and the arithmetic's overflow tests in `nativeHelpers/SmallIntegers.java:94` and `simpleArbitraryPrecisionArith.java:149`, `:155` (the checked getters `asZZ64` and `asNN64` of a `ZZ`), and walk's `interpreter/glue/prim/ZZ32.java:61`, `:75` (a shift count clamped to a `long`). No finding.
- **Not a range:** walk's two tests that an `int` holds a quotient's denominator (`Numerals.java:333`, `:834`), the JVM's limit of walk's `Site`, which holds the denominator in an `int` (R-1451); `IntegerLiteralFoldingVisitor.java:272` (the fold's `CHOOSE` limit), `Misc.scala:1030` (an array literal's size held in an `int`), `CodeGen.java:5821`, `Opcodes.java:58-63`, `unicode/Element.java:36`, and the value caches of `FInt`, `FLong`, `FNN32`, `FNN64`, `FChar` (`FInt.java:63` and their kin).
- **Findings, each a move that would edit a declaration outside this section, reported for the batch after (the drift check's rule):**
  1. *An integer numeral's default type* (`ZZ32`, else `ZZ64`, else `ZZ`, by its value) is decided at five sites, each reading `ZZ32`'s and `ZZ64`'s ranges on its own: walk's `Numerals.integer` (`Numerals.java:271-274`, which now reads the table's rows), the checker's `NumeralConversion.integerDefaultName` (`CoercionOracle.scala:578-581`, `bitLength < 32`, `< 64`) and `Functionals.numeralReading` (`scala_src/typechecker/impls/Functionals.scala:666-667`), and the code generator's `CodeGen.forIntLiteralExpr` (`compiler/codegen/CodeGen.java:5885-5895`, `l <= 31`, `l <= 63`) and `NumeralCoercionFold.integer` (`compiler/codegen/NumeralCoercionFold.java:393-394`). A second decision, which the table's rows can answer: one function in `Naming` of the default's name by value, which the five call. Three of the five are outside this section's files (`Functionals.scala`, C6's and Z4's; `CodeGen.java`, K3's and C6's; `NumeralCoercionFold.java`), so the rung is not widened to it. Settled fix (P-204), for the batch after.
  2. *A numeral coercion's number at run time, compiled:* `compiler/runtimeValues/FZZ.java:51-66`, `numberAsZZ32`, `numberAsZZ64`, `numberAsNN32`, `numberAsNN64`, decide by bit length whether the number fits the four older types, the compiled run time's copy of those four rows (the four small types call their helpers, `:67-70`). Its move reads `Naming.integerRange(...).holds(val)` there. Settled fix, for the batch after.
  3. *Walk's class `IntLiteral`, dead whole:* `interpreter/glue/prim/IntLiteral.java`, whose `ToZZ32`, `ToZZ64`, `ToNN32` and `ToNN64` (`:266-292`) test the four older types' ranges by bit length. No `builtinPrimitive` string of either library, no object declaration and no Java or Scala code names the class (`git grep 'prim\.IntLiteral\|object IntLiteral'` outside `explorations/` finds only the syntax tree's `IntLiteralExpr` in `Library/FortressAst`). Its removal, with `FloatLiteral.java`'s, is on record already: fork N11 of climb batch 29, held for the names batch's clean-up (`coordinator/PLAN.md:72`). Nothing new to route.
  4. *Walk's `FIntLiteral.make`:* `interpreter/evaluator/values/FIntLiteral.java:21-27` holds `ZZ32`'s and `ZZ64`'s least and greatest values as four constants, and `make` (`:40-56`) chooses an `FInt`, an `FLong` or an `FBigNum` by them, the choice that `Numerals.integer` makes for a numeral. Its one live caller is `BaseEnv.putNat` (`interpreter/evaluator/BaseEnv.java:641`), the value of a `nat` parameter read in a body; the rest are the dead class of finding 3. So walk gives a `ZZ64` for a size of 2^31 or more, which R-387 holds as a defect: the rule is a `ZZ32` that raises `IntegerOverflow` (F-140). Settled fix, with R-387's repair, on walk's line: `putNat` makes the `ZZ32` by the table's row, and `make` and its four constants then have no caller but the dead class.
  5. *The checker's words for a size read as a value:* `scala_src/typechecker/TypeWellFormedChecker.scala:233-234` writes `ZZ32`'s bounds as text, 'is out of range for ZZ32, -2147483648 to 2147483647.', beside a fit that it already takes from `Naming.sizeOutOfKind` (`:229-230`). Settled fix, for the batch after: the two bounds from `Naming.integerRange("ZZ32")`; the file is outside this section.

## 9. Open rows that cite the edited files

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each of the four files:

- `Naming.java`: none.
- `Numerals.java`: R-1451 (walk's quotient of integer numerals with a denominator beyond an `int` is not converted at a float type) stays: its cause, the `int` that holds the denominator, is the test that this rung keeps as a bit length; its notes ("keep the plain `QQ` where the denominator exceeds 2147483647") stay true. R-1414 (walk's untyped array literal built at a join) stays: another part of the file, untouched.
- `CoercionOracle.scala`: R-1131 (the checker does not refuse a numeral whose coercion is another component's and converts a number out of range) stays: `numberRefusals` reads the component it checks only, which this rung does not change; it now reads the bounds from the table.
- `CoercionDesugarer.scala`: R-1083, R-1084 (an arrow type's coercion, walk and the code generator) stay: they cite the file's arrow coercions, untouched.

No row closes (P-180; fork X3).

## 10. Step 10, the interpreter's suite on the compiled path

The change is on the compiled path (the checker, the desugarer, the run time), but a consolidation changes no program's result, so no program off `explorations/compile-ladder/gate/suite-compiled.tsv` can pass because of it: the list of such programs is empty, and nothing ran. No plain test was added.

## 11. Names added, and their competitors

`IntegerRange`, `integerRange` and `INTEGER_RANGES`: a grep of `ProjectFortress/src/com/sun/fortress`, `ProjectFortress/tests`, `ProjectFortress/*_tests`, `Library` and `ProjectFortress/LibraryBuiltin` finds no other declaration or use, beside the four edited files.

## 12. Programs run old against new

None: the rung adds no program. The count stage ran on the base's code and on the change's, the timing's pair (section 6).

## 13. Points to report

1. **The table as made:** `Naming.IntegerRange` (`Naming.java:1323-1339`), `INTEGER_RANGES` (`:1349-1360`) and `public static IntegerRange integerRange(String type)` (`:1366-1368`); the readers before and after and each copy deleted, section 1's table; 77 lines added and 69 removed.
2. **The suites:** `ant testQuick` 105, 69 and 1697 tests, `ant testOneLibrary` 892, `ant testSystem` 270, 280, 271 and 284, each with no failure and `BUILD SUCCESSFUL`; the demos 52 of 52 (section 5).
3. **The stages and the checker's time:** count `#total 0`, the gate's table; distance `DISTANCE SAME 0`, no site moved; base 4m44.486s, change 4m56.723s, tables and `run.txt` equal; the second pass changed nothing, by the profile (section 6).
4. **The drift check's places:** section 8, five findings, four for a later batch and one (3) that PLAN holds already.
5. **The open rows that cite the edited files:** R-1451, R-1414, R-1131, R-1083, R-1084, each staying (section 9).

## 14. Decisions

1. **The ninth row, `ZZ`'s, with no bounds.** Taken: `ZZ` in the table with neither a least nor a greatest value, so that the desugarer's fold reads `ZZ`'s range from the table in place of its own test of the name `ZZ` (`CoercionDesugarer.scala:57` at the base) and the table holds the nine integer types that the brief names. Not taken: eight rows, each copy's, which leaves `ZZ`'s range (every integer) decided in the desugarer's code apart from the table. Evidence: the brief, "one table of the nine integer types' least and greatest values"; the readers' answers at `ZZ` are the same (section 2).
2. **The reader's form: a value class with its test.** Taken: `IntegerRange` with `holds`, so the fit `least <= v <= greatest` is written once. Not taken: a pair of `BigInteger`s, or `integerMin` and `integerMax`, each reader comparing on its own (the fit at each of five readers); a predicate and a second reader for the checker's words. Evidence: P-204; section 3.
3. **Walk's denominator test by the bit length, not by the table's `ZZ32` row.** `Numerals.quotient` and `quotientAt` ask whether an `int` holds a quotient's denominator, since `Site` holds it in an `int` and `simpleDoubleArith.numeralToDouble` takes an `int` (R-1451's notes): the JVM's `int`, not a numeral's range at `ZZ32`. Taken: `den.bitLength() > 31` (and `den.abs().bitLength() > 31`), equal to `den.compareTo(INT_MAX) > 0` for the positive denominator that each meets (the second through `abs()`). Not taken: `INT_MAX` kept as a private constant, a copy that the drift check would find; the table's `ZZ32` row, which ties the representation's limit to a type's range and would outlive R-1451's repair, which removes the test.
4. **Walk's numeral default reads the table's `ZZ32` and `ZZ64` rows.** Its constants were the table's copy, so `Numerals.integer` reads the rows that replace them. Not taken: the bit length, as the code generator decides the same default, which would leave walk's default reading no table; the default's one function, finding 1 of section 8, for the batch after.
5. **The checker's `integerDefaultName` left as it is.** It decides the numeral's default, the second decision of finding 1, not a numeral's range at a place; changed alone it would make the checker's two readings of that decision differ in form. Not taken: reading the table there alone, two of five sites moved.
6. **The base's count timing run in this worktree before its first edit,** not in `/home/user/fortress-base42d`, which the brief reserves for `old-fortress.sh`; the seeded build is the base build's copy. Not taken: a run from the base build's root, which the skill's section allows (the stage writes only its scratch) but the brief's "Nobody builds, compiles or runs anything else in it" does not.
7. **The byte oracle run,** though the brief names N's proof as the gated tests and the suites, since the skill asks it of a consolidation of the checker (`compiler.md`, "Testing an edit here"), and the desugarer's fold, which a program's value cannot tell from a coercion's call, is a class file's difference. Not taken: the brief's proof alone.

## 15. Defects and their homes

No defect measured. The drift check's findings (section 8) are places where a decision stands apart from its one place, not wrong outcomes: none shows a program's result that a path gets wrong, but finding 4, whose wrong result R-387 holds already, so none takes a new ledger row (`tests-writing.md`, "How a defect is recorded"); each goes to the record as a settled fix for the batch after.

## 16. For FACTS

F-140's sentence on the three tables is false since `d18ae413c8`; `record.md` gives the words that make it true, the entry the rung earns, and the citations of F-140, F-547 and F-562 whose lines moved.

## 17. Revival change

None: the rung changes no rule, and no program's result (`record.md`).
