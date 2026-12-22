# Skeptic's check of rung I2 (climb batch 42d): the 8- and 16-bit types into RR64, the carried integer and float designs, the four types' vectors

Head judged: 2e96b6f9b0. Base: e95e207f4e. Verdict: **contested**: right with the fixes below, one of them for the judge.

No earlier launch of this role worked the rung. Two launches of the worker did, as its report says.

## 1. What was checked

- **The stage tables**, against the worker's files. The count: `diff tmp/count/base2.txt tmp/count/change.txt` and the diff against climb batch 42c's gate table print nothing, `#total 0`; the change's run began at 23:08 UTC on 2026-12-20, after the last commit of code, d81113740a at 23:07:55. The distance (02:02 UTC on 2026-12-21): `#total 0`, every kind 0, `#crash none`, `errors.tsv` its header alone. No Scala of the checker changed, so no count stage was run here. After the fixes below the tables are still those of the worker's code, d81113740a, not of this head.
- **The test first.** The call of 22:45:06Z (id ending znC7SF) echoes the six expected failures before the harness command, on e95e207f4e with no library source edited; its log gives `Tests run: 7,  Failures: 6,  Errors: 0`, each with the line stated. The first library commit is of 22:52:36. The last harness run (23:30:45Z, e7ffb5d304, code d81113740a) ends `OK (8 tests)`.
- **The diff**, line by line, against the section, P-74, P-165, P-37, fork X36 and the research's section 6. The four coercions, the eight `=`, the nine pairs of `<<<`, the constants and the rows of `array1`, `array2` and the norm are as the section gives them; `=` stands both ways for each of the library's 41 coercions between number types (a script over the two api files: `41 15`, `missing = []`). Two of its parts were wrong: section 2.
- **The report's cited lines**, opened at the commits they name; each says what its sentence claims, but for the sentences corrected (section 3).
- **`ant testQuick` and `ant testSystem`**, which the worker did not run, giving its reason: the skill asks the tests that an edit of a bound native helper class reaches, and the five classes only gain methods that the new `<<<` bindings alone call. The reason holds; the gate runs both suites.

## 2. Defects of the change, fixed

### 2.1 MINNUMMAX and MINMAXNUM at signed zeros (settled), 80eeaba81f

The carried bodies compared with `<=`, so the two zeros kept the arguments' order: `0.0 MINNUMMAX -0.0` answered (0.0, -0.0), where `MINNUM` answers -0.0 and `MAX` 0.0. The pairs' own api comment, and the worker's decision 8 ("which gives the same pair"), say otherwise. Settled by the design's definition, `(a MINNUM b, a MAX b)` and `(a MIN b, a MAXNUM b)` (`explorations/reviews/harvest-items-2026-12-20.md:202-203`), under P-37 (a carried design is made correct), and by the library's own form, `MINMAX` on RR64 and RR32, `(self MIN b, self MAX b)` (`Library/FortressLibrary.fss:461`). Each body is now that form, two lines for four.

    Expected failure: IntegerMaxNumMinNum red, FAIL at 'RR64 0.0 MINNUMMAX -0.0 is MINNUM's -0.0 with MAX's 0.0': …
    explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/…/skeptic/s1 ProjectFortress/tests/IntegerMaxNumMinNum.fss
    FAIL: J32/0:Infinity : RR64 -Infinity : RR64 =/= J32/0:-Infinity : RR64 Infinity : RR64; RR64 0.0 MINNUMMAX -0.0 is MINNUM's -0.0 with MAX's 0.0
    Tests run: 1,  Failures: 1,  Errors: 0          (tree 2e96b6f9b0, 11:36 UTC on 2026-12-22)
    OK (2 tests)                                    (after the edit, 11:37 UTC, with SmallIntegerTypes)

### 2.2 The averages over two integer types, or with a numeral first (contested), 9724318cba

With the two bodies in `Integral` alone, `self` has the trait's type, into which nothing coerces. So a call whose first argument is not of the target type is refused on both paths, or runs at another type; the prelude's own pair answers it:

| call | prelude, compiled | one library at 2e96b6f9b0, walk | the same, compiled checker |
|---|---|---|---|
| `floorAverage(z, w)`, ZZ32 with ZZ64 | ZZ64 7 | refused, as the next row's | refused, '(Integral[\I\], I)->I is not applicable to an argument of type (ZZ32, ZZ64)' |
| `floorAverage(3, w)`, a numeral with ZZ64 | ZZ64 6 | refused, 'Failed to find any matching overload, args = (3: ZZ32,9: ZZ64)' | refused |
| `floorAverage(3, a)`, a numeral with ZZ8 | (no ZZ8) | **ZZ32** 64, another type with no error | refused |
| `floorAverage(w, z)` | not run | ZZ64 7 | accepted |

Twelve of fourteen such calls in one program are refused by the checker (`File SkM.fss has 12 errors.`). It is the defect that R-517 was for `MINNUM` and `MAXNUM`, and the harvest's section 4.5, which reasons that `Integral` "already holds `MINNUM`'s and `odd`'s, not one per type", misses that each type declares its own `MINNUM` beside `Integral`'s for this reason (F-138). Each of the nine types now declares the two at its type, `Integral` keeping its bodies: 18 api lines and 18 bodies. The bodies write the shift as `<<< (-1)`, since `RSHIFT 1` in ZZ64's and NN64's own body is R-1277's ambiguous coercion.

The test's 18 new cases, one pair for each of the nine types as the target, the narrower argument first. The first run failed in another way than stated: a numeral first does not stop walk, it runs `Integral[\ZZ32\]`'s body at the numeral's default; the expected line was restated and seen:

    Expected failure: IntegerMaxNumMinNum red, FAIL at 'floorAverage of a numeral and a ZZ8 answers a ZZ8', 64 : ZZ32 for 64 : ZZ8: the numeral is Integral's self at its default ZZ32, and the ZZ8 coerces into ZZ32
    FAIL: J9/0:64 : ZZ32 =/= J8/0:64 : ZZ8; floorAverage of a numeral and a ZZ8 answers a ZZ8
    Tests run: 1,  Failures: 1,  Errors: 0          (tree 80eeaba81f, 11:39 UTC)
    OK (3 tests)                                    (after the edit, with SmallIntegerTypes and the team's AverageTest)

**For the judge.** The worker's argument (REPORT.md, decision 6): "The averages as one body each in Integral. The harvest's section 4.5 (probe P1) and 4.6. Ways not taken: a body per type, as the prelude; generic top-level functions, P1's form, which would not be Integral's methods and would not reserve the names as the prelude's do"; and the section's own words, "one body in `Integral`, functional as the prelude's are". Mine: the section settles the form, and neither it nor the harvest saw what the form refuses. P-47 gives the rule and its reason for the same family, "With their own declarations, these operators answer at the type that their arguments promote to (P-74), as `b + 1` does", "it is the library's own device"; P-37 asks a carried design made correct; and the rung's own text says "Every integer type declares both, at its own type". `Integral` keeps the one body the section names. The other way, two generic top-level functions `floorAverage[\I extends Integral[\I\]\](x: I, y: I): I`, answers the same ten mixed calls right on both paths in four lines (my program SkD), and leaves the family's form; I did not take it because P-47 names the device. A reversal reverts 9724318cba and, of df9dae16cd, the averages' clause in `basic-integers.tex` and the averages' sentence in `revival-checked-shift`.

## 3. Corrections

- df9dae16cd, the specification. The worker listed for the gather the sentences outside its brief's list that its change or rung I's makes false; those that state the present are corrected here: `literals.tex`'s eight number types and five integer types (with a box, and the entry's affected sections), the norm's and the factory's "eight number types", and the Effects of `revival-shifts`, `revival-int-conversions` and `revival-asfloat`. The last held two counts that the worker's list missed, "fourteen coercions between number types" and "eleven coercions from the two numeral types": 41 and 15. In the rung's own text, "no integer type of 8 or 16 bits, which converts only by a getter" was false, since each coerces. Left: the sentences of older entries' Change parts, which state what that revision changed. `./ant genSource` and `./ant tex`: `BUILD SUCCESSFUL`, 0 undefined or doubled references.
- e38bd60860 and the two fixes: `SmallIntegerTypes.fss` and `IntegerMaxNumMinNum.fss` keep one comment line each, and the second no pointer to a row.
- REPORT.md, record.md and decision-record.md: the sentences on the averages, the pairs and the corrected text; line numbers of record.md at this head; F-138 added to the FACTS sentences; the norm's limit (section 5).

## 4. The programs

Under `tmp/rung-library-small-integers-rr64-ranges/skeptic/`, not committed. New code: the rung's build, compiled against the jars of my `ant testOneLibrary`. Old code: `old-fortress.sh` on the base build; compiled, against a copy of the base's one library that rung N's byte oracle had built. The diff writes no state, so each ran at `FORTRESS_THREADS=1` alone, and the harness runs at 4.

- **Operator matrix.** Each of the four types with each of the nine integer types, QQ, RR32, RR64 and the numerals 3, 1.5 and 1/3, both orders, under `+ / MIN <`, `= =/= DOT ^`, `CMP MINMAX MAXNUM <=`: 1,248 calls. The new checker refuses no call that the old one took (`refused new not old []`, three times); of the eight that it refuses, as before, four are `a CMP q` (section 6) and four `a^q`, a power that no integer declares. Walk and the compiled run print the same values (`MINMAX` apart, whose pair at an `Any` parameter is R-1166). Old against new, only the calls with an RR32, an RR64, 1.5, or 1/3 as an exponent change.
- **Every place that converts**: a parameter, a varargs parameter, a typed binding, an assignment, a field, a subscripted store, a constructor, a generic call, `atan2`, `^`, `SQRT`, `sin`, a vector scaled. Each of the four prints ZZ32's lines on each path, `-s` left out at NN8 and NN16, where it overflows.
- **`<<<` at the nine types** at counts from -3 to 5, at the width, beyond it, at a ZZ64 of ±5·10^9, at an NN64 beyond ZZ64 and at -2^31; the averages; the constants: walk and compiled print the same 42 lines (`diff` of the two outputs).
- **The rung's cases compiled.** Four family files stop in the checker on lines older than the rung, so the gate's step 7 runs none of `<<<`, the averages, the constants, the pairs and the factories compiled. Copies of them without those lines (the `else` arm, R-1293; the numeral shifts, R-1277; `b DOT b`), my new cases included, compile and run on the one library: `PASS` four times.
- **The reserved points**, one program each, old code and new:
  1. *A call that the coercions make ambiguous.* `f(x: ZZ64)` beside `f(x: RR64)` at a ZZ16: old 'ZZ64' under walk and accepted by the checker; new 'Ambiguous coercion' on both paths, as at a ZZ32 before. No call of the library, the one library's track or the matrix became so. One more, in the checker's inference: `pick[\T\](a: T, b: T)` at a ZZ16 and 3000000000, 3·10^19 or 1.5 ran at ZZ64, ZZ and QQ compiled, and now takes the union, the ZZ16 unconverted (`ZZ16 9`), where walk gives ZZ64, ZZ and RR64. That is R-1444, which a ZZ32 meets on the base; the inference chapter's rule for a numeral's tie settles it (`Specification/basic/inference.tex`, "numeral-default"). The coercions are P-74's and right; the row gains the four types.
  2. *A program whose result changes.* `a + 1.5` and `a / 2.0` for a ZZ16: QQ 9/2 and 3/2 before, RR64 4.5 and 1.5 now, on both paths; `a = r` for equal values `false` before, `true` now. Compiled, `a =/= r` stays `true` beside it, since `=/=` at `Any` runs no functional method of another component (R-1307); so it is on the base for NN32 with ZZ64 and RR32 with RR64.
  3. *A vector that changes its type.* `array1[\ZZ8,2\]()`: 'plain array' before, 'vector' now, compiled too; its printed form and its `SUM` unchanged.
  4. *A name now reserved.* `floorAverage = 3` and a local `ZZ32_MAX: ZZ32 = 5` ran before and are refused now, 'Variable floorAverage is already declared.'; a component's own top-level `ZZ32_MAX` still stands (walk). No test, demo or model program declares one (a grep of the tree).

## 5. Seen, and no defect of the rung

- The norm sums the squares in the element type, so `||v||` for a ZZ8 vector of 12 and 12 raises `IntegerOverflow` on both paths. The section asks each row "as each of the eight number types has its own", and ZZ32's raises at its own bound; record.md states the limit.
- Compiled, an integer numeral left of an operator converts into the right operand's type though it does not fit, `floorAverage(300, c)` as `300 MIN c`: R-1566, for every binary operator of the integers.
- A declared return type converts nothing under walk: R-387.

## 6. Defects and their homes

- The two of section 2: home 1, each with its cases.
- `z CMP q` for an integer and a QQ, refused on both paths where `q CMP z` answers, QQ alone declaring no `CMP` of its own: older than the rung, settled by the specification's listing of QQ; home 2, `ProjectFortress/tests/XXXRationalCmpIntegerFirst.fss`, seen as an expected failure ('OK Saw expected exception') and red with the call turned round ('Missing expected failure'); row NEW-I2-2.
- `array1[\ZZ64,2\]().fill(1)`, refused by the checker on the base and here: home 2, `ProjectFortress/one_library_tests/XXXOneLibraryFillNumeral.test`; row NEW-I2-3.
- R-1444 and R-1307, reached from the four types now: their rows, a whole new line and a note in record.md.
- NEW-I2-1, the worker's: its test line, its base line of 2026-11-24 and its template check hold.

## The drift check

Sites that the diff adds or widens:
- **A dispatch arm, or the declaration that a call runs**: RR64's four coercions and the eight `=`; `<<<`'s 19 declarations; the averages' 20; the four rows of `array1`'s and `array2`'s typecases and of the norm. Each is a row of a family where the library declares it. Searched for the other places that list the number types: the identities of `SUM` and `PROD` (`Library/FortressLibrary.fss`, `additiveIdentity` and its twin), the powers' and shifts' count functions and `^` hold the four already; `NativeArray` and `Sparse` name RR64 alone.
- **The code of a `builtinPrimitive` binding**: the nine `<<<` bindings, by the general rewrite that LSHIFT's take (`compiler/BuiltinPrimitiveRewriter.java`), none special-cased; each ran compiled (section 4). `SmallIntegers.shift` reads each type's range from its helper class.
- A representation, a mangled name, a rewrite of the class loader: none.

No coercion into RR32, and none from NN32 into RR64, in either library or a test's expectation; no `<<`, `>>` or `IntegerDomainError` in the one library. A shift's count rule is written twice, `shiftCount32` and `countNN32`, older than the rung: the worker's settled fix, whose move is outside the section. The bounds of ZZ32 and ZZ64 now stand twice in the library, in the constants and in the getters `minimum` and `maximum`, which the harvest keeps; the test asserts that they agree.

## The curator's three criteria

- **Speed.** Library declarations only; no search is added. The checker's count stage: user time 267 s on the base, 296 s on the change; my fix adds 18 api lines to 257 of rung I's and this rung's. A vector operation at the four types runs the `Vector`'s own code. Nothing in the run time of a program that names none of this changes.
- **Smallest.** Each piece is the section's; the pairs are now smaller. The averages' 36 lines are what a call over two types needs in the library's form; the four-line form is named in section 2.2.
- **Correct.** With the fixes, on every program above, but for the older defects named with their rows.

## The suite

`ant testOneLibrary`, which the skill asks after an edit of one of the fourteen components, once after the last change of the library, started 11:44 UTC on 2026-12-22 on e38bd60860 (the commits after it change the specification, two expected failures and the reports):

    [junit] Tests run: 892, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 3,810.559 sec
    BUILD SUCCESSFUL
    Total time: 63 minutes 42 seconds

Its `OneLibraryComponents.test` compiled FortressBuiltin and FortressLibrary with the new declarations. The demos were not run again: no demo names an average or a pair, and the library loads under walk in every harness run above. No Java or Scala changed, so no other suite is owed. `ProjectFortress/one_library_tests/XXXOneLibraryFillNumeral.test`, written after the suite started, ran alone: 'Saw expected failure', `OK (1 test)`.
