<!-- The skeptic's check of the rung on a numeral beside a value and the library's one generic =: the patches as landed, the answers on both paths against the base, the count stage, two answers of the compiled path that the report did not name, the two corrections, and the verdict. -->

# Skeptic: a numeral beside a value, and one generic `=`

Judged head: `bf34ce4e45`. Verdict: **approved**, with two corrections of mine, both settled. No code changed after `79e994323a`, so I built nothing, and the count stage below is that code's.

## 1. What I checked

- **The landed code is the patch on file.** Each commit's diff against its patch, `index` lines left out: `1`, `2`, `3` and `6` print nothing; `4` differs in the line numbers of five hunks of `FortressBuiltin.fss`.
- **The tests came first.** In the worker's transcript, 04:54:31, call `VnRror`: the four library files checked out from the base, both stamps `832149161e…`, the two "Expected failure:" lines, then 'FAIL: f = 0.1 for the RR32 nearest 0.1', 'FAIL: ZZ8 and NN8 of one value meet at ZZ16', 'Tests run: 2,  Failures: 2,  Errors: 0'. The build started at 04:55:01. The pass, 04:57:54, call `q1BZjK`: 'OK (9 tests)'. The prelude's list: 'OK (818 tests)', `EXIT=0`. The one library: 'OK (15 tests)'.
- **One place decides on each path.** `typedApplicationOfChecked` alone calls `besideValues` and `atOneType` in the checker; `bestMatchForNumerals`, called at `OverloadedFunction.java:3132` alone, under walk. The checker's other callers of a resolution go through `typedApplication`.
- **The specification's new words** against my runs (section 2): every example and every clause of the new passage of `basic/conversions-coercions.tex` holds on both paths, but for the departures that the entries name. Two departures were named too narrowly (section 3).
- **The library.** No component of the fourteen compares a value of a type parameter with a numeral: each `= 0`, `= 1` and `= -1` that I found stands at a `ZZ32` or a `ZZ`.
- **The rows.** The seven whole new lines of `record.md` pass `ledger.py check --rows`: '7 rows, 0 fail the template'.

**The count stage**, base build and head, one after the other in one session (`explorations/coordinator/tools/checker-count/run.sh`), load 8.7 to 10.6 and 10.6 to 9.6:

| Tree | Seconds | Total |
|---|---|---|
| base, `a45ec22ded` | real 4m56.633s, user 5m34.817s | 0 |
| head, `bf34ce4e45` | real 3m1.459s, user 3m42.216s | 0 |

My two tables are equal, and equal to the worker's two; my two `run.txt` are equal with each tree's path as one word, and mine of the head equals the worker's. The order of the two times is the worker's: the change is not slower.

## 2. The differential

Programs of mine under `tmp/`, on both paths, old code against new. For the old compiled answers I compiled the base's fourteen components with `old-fortress.sh` into a private caches folder. No program writes shared state.

| Program | What it holds | Head, walk and compiled | Base |
|---|---|---|---|
| SkBeside | powers and shifts at every integer type, `SEQV`, `=` at the ten pairs, two typed values beside a numeral, arithmetic | the same 18 lines | three calls refused compiled, 'Ambiguous coercion'; walk stops at one |
| SkTypes | a program's number types, methods, tuples, `assert` and `deny`, `case` | the same | 'FAIL: RR32: 0.1 =/= RR64: 0.1' |
| SkMore, SkSet | operators at `self` second, joins, folds, bounded generics, neighbours that give no type | the same | `f(n, 7)`'s default choice; `n RSHIFT 1` refused compiled |
| SkDbg | a program's own `debugText`; the messages of `assert` | the same | the same |
| SkOpen, SkInt, SkZero, SkGcd | a number typed by a type parameter, `Object` or `AnyIntegral` | **differ** (section 3) | mostly equal |

The section's points, from SkBeside, both paths:

```
pow ZZ32 ZZ32 ZZ32 ZZ32 ZZ32 ZZ32 ZZ32 ZZ32 ZZ32 RR32 RR64
shl ZZ32 ZZ32 ZZ32 ZZ64 ZZ32 ZZ32 ZZ32 ZZ32 ZZ32
seqv false false true true false true false false
n=x false false true false false false false false false
mid ZZ64; fst ZZ64; lst RR64
```

`pow` is `ty(10^e)` for `e` of `ZZ8`, `ZZ16`, `ZZ32`, `ZZ64`, `NN8`, `NN16`, `NN32`, `NN64`, `ZZ`, `RR32`, `RR64`, and `shl` is `ty(1 LSHIFT e)` for the nine integer types. `seqv` starts with `n SEQV 7` and `7 SEQV n`; `n=x` with `n = x`, `x = n` and `n =/= x`. `mid(n, 7, x)`, `fst(7, n, x)` and `lst(n, x, 7)` stand beside a `ZZ64` `n` and an `RR64` `x`: the value on the left, then the nearest on the right, then the nearest on the left. All as section 14 of the probe's report has it.

**Walk's code changed**, so I ran 78 programs of `compiler_tests/` whose names hold numeral, coerc, equal, tie, promot and their like, under walk on both codes. None prints another value: 76 outputs are equal, and one, which fails on both, differs in a line number of the library. One refusal names its two methods in the other order on a cold cache and in the same order on a warm one.

## 3. What I found: a number whose static type hides it

The report's table names `a: Any` and `m: Number` for the compiled answers that turn from `true` to `false`. Two more kinds of place turn, and the report said none was seen.

**A type parameter.** `FORTRESS_LIBRARY=one`, compiled:

```
base:  seven true true false false      meets true true false     pair true true true true
head:  seven false true false false     meets false true false    pair false false false true
```

`seven[\T\](a: T): Boolean = a = 7` at a `ZZ64`, a `ZZ32`, an `NN32` and an `RR32` of value 7. Walk answers `true` at each. The text gives the head's answer: "An argument whose static type is `Any`, `Object`, `Number` or a type parameter fixes no type" (`Specification/basic/conversions-coercions.tex:138`), and the 7 is a `ZZ32`.

**`AnyIntegral`, and a type parameter below `Integral`.** There a `ZZ32` 7 turns too:

```
base:  (a = 7) at ZZ32 true, ZZ64 true, ZZ true
head:  (a = 7) at ZZ32 false, ZZ64 false, ZZ true
```

This is against the text. The generic `=` takes both at `AnyIntegral`, whose coercion from a numeral returns `z.asZZ32` for 7 (`Library/FortressLibrary.fss:752-757`). Compiled, the 7 is a `ZZ`, on the base too: the coercion's body ends in an `if`, and the checker converts each block of an `if` into the one type that all the others convert into (`findWinningClause`, `impls/Misc.scala:571`, the team's). The text: "The result of the if expression is the result of the expression block which is evaluated" (`Specification/basic/expressions/if.tex:69`). R-1541 holds that defect for a float numeral's block. The old `=` over `Any` gave the numeral its default and did not meet it.

**What it costs.** Euclid's algorithm written once, `euclid[\I extends Integral[\I\]\](a: I, b: I): I = if b = 0 then a else euclid(b, a REM b) end`, compiled at 12 and 18:

```
base:  ZZ 6     ZZ64 6                 ZZ32 6
head:  ZZ 6     ZZ64 DivisionByZero    ZZ32 DivisionByZero
```

Walk gives 6 at each.

**Why the rung still lands.** At a `ZZ64` the answer is what the curator's two decisions give, P-165's `a SEQV b` and P-173's default at a type parameter. At a `ZZ32` the cause is an open row outside this rung, whose section takes no other row and repairs no patch's design. Nothing in the fourteen components, and no listed program that I searched for and ran, holds such a comparison (`TypeAliasExpansion`, `simpleBig`, `testRR32`, `whileTest`, `CoercionRedispatchRungC` and `DispatchConvertedAgain` pass compiled). The change can be taken back by one commit. `8-equals-by-value.patch` of the probe compares two numbers by value in the general `=`, whatever their static types, so by its description it gives 6 at all three; I did not run it.

## 4. The fixes

1. `4c97dba53d`, a correction, settled by the two sentences quoted in section 3.
   - `tests/XXXNumeralBesideAnyWalk.fss` asserts the type parameter. Compiled on the base: 'FAIL: a ZZ64 typed by a type parameter and a numeral'. Compiled on the head: 'PASS'. Under walk, through `harness-one.sh`: 'OK Saw expected exception', as the test is meant to.
   - `one_library_tests/XXXOneLibraryIfBranchConverted.fss` with its two `.test` files, a new expected failure for the `if`, with R-1541's float case, the numeral at `AnyIntegral` and `a = 7` below `Integral`. Under walk it prints 'PASS'. `junit.sh`, both files: 'Saw expected failure (Exit code != 0)', 'OK (2 tests)'. With the four answers set to what the run gives, for one run: 'Did not see expected failure', 'Tests run: 2,  Failures: 1', then restored.
   - `Specification/appendices/changes.tex`: the departures of both new entries, their Change, and the effect of `revival-numerals` name the type parameter; the entry on `=` names the `AnyIntegral` case. `./ant genSource && ./ant tex`: 'BUILD SUCCESSFUL' twice, no undefined reference; the build's files are removed.
   - `REPORT.md`, `record.md`, `decision-record.md`: the two rows of the table, the reserved point, findings 3 and 6, F-599, F-622, R-1016's line and a whole new line of R-1541.
   - R-1449's new line: the two programs give 'rounds to infinity in RR32' and then the same for `RR64`, not the second twice.
2. `36eaeb81d1`, a correction: `record.md` names the generic Euclid.

None is contested: the worker's report argues for none of what they change.

## 5. The curator's three criteria

- **Slower?** No. The count stage above. A call tries each numeral's neighbours in turn, at most one resolution for each value beside it, and only where a numeral stands beside a value; a resolution is kept by its types. Under walk the choice is made on a miss of the dispatch cache alone.
- **The smallest change?** It is the patches as audited. I trimmed nothing: no line that I read has no caller, and the brief leaves the patches' design alone.
- **Correct?** Yes against the text for every typed number that I ran, with one answer on both paths. Not at a value typed `AnyIntegral` or below `Integral`, by the older defect of section 3.

**Loud to quiet.** `300 + c` for an `NN8` raised compiled and is 500, right. `n LSHIFT 3` for a `ZZ64` was refused and is right. `c = 0` at `RR32` on the prelude was refused and now overflows the stack, still loud (R-528). The quiet value that is wrong is section 3's `false`, which was `true`.

## 6. For the gather

- `record.md` now holds seven whole new lines, R-1541's among them. R-1307's falls away if the dispatch rung lands.
- Two more tests run in the one library's track, `OneLibraryIfBranchConvertedLink` and `XXXOneLibraryIfBranchConverted`.
- `ledger.py landing-check` names the three `XXX` tests of the section's trap until R-506, R-1017 and R-1277 are written.
