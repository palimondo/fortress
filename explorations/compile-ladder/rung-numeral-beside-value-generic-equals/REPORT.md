<!-- The rung that lands the rule for a numeral beside a value and the library's one generic = by the probe's five patches: each patch as applied, the tests seen failing and passing, the answers on both paths, the specification's passages, the checker's time, the defects left, the decisions. -->

# A numeral beside a value takes the value's type, and one generic `=` replaces the library's 82

- problem: `f = 0.1` is `false` for `f: RR32 = 0.1` on both paths, and `i = u` for a `ZZ32` 1 and an `NN32` 1: `explorations/fortress-gap-ledger.md:1085` (R-1628), `:1087` (R-1661); the measured table, `explorations/perf-probes/generic-equals/REPORT.md:41`
- spec: `Specification/basic/conversions-coercions.tex:123-152`, new text of this rung; before it the section read a numeral at a call alike whether or not a value stood beside it
- precedent: the probe's five patches, `explorations/perf-probes/generic-equals/REPORT.md:251` (section 14); in the library, the generic operators over one type, `opr =[\A,B\](t1:(A,B), t2:(A,B))`, `Library/FortressLibrary.fss:5232`
- deviation: from the patches, none in the code; one comment line of a test (`ProjectFortress/one_library_tests/OneLibraryFixedWidthOverflowRungB.test:1`); from the proposed text, six places (`decision-record.md`, "4. Where the words differ from the proposal")
- historical: `Library/FortressLibrary.fsi`, `Library/FortressLibrary.fss`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi`, `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `.../compiler/runtimeValues/FZZ.java`, `.../interpreter/evaluator/values/OverloadedFunction.java`, `.../runtimeSystem/Naming.java`, `.../scala_src/typechecker/CoercionOracle.scala`, `.../scala_src/typechecker/TypeWellFormedChecker.scala`, `.../scala_src/typechecker/impls/Functionals.scala`, `Specification/appendices/changes.tex`, `Specification/basic/conversions-coercions.tex`, `Specification/basic/expressions/literals.tex`, `Specification/basic/inference.tex`

## 1. The outcome

- The goal holds on both paths: beside a value a numeral has the value's type where the declaration takes both at one type, and two numbers of different types compare at the narrowest type that takes both.
- The five patches land as they are on file. No test on the compiler's prelude that ran turned red.
- **What stays as it was, and is the curator's:** `n SEQV 7` is `false` for `n: ZZ64 = 7`, and `=` between the ten pairs of number types that no type takes both, as a `ZZ64` and an `RR64`, is `false`, on both paths. `5-seqv-not-decided.patch` is not applied.
- One defect that the patches leave shows in the library: `w LSHIFT 3` for `w: NN64` is refused compiled, on the base too (R-1277). It has its own expected failure now.

## 2. What changed, and why

| Commit | Patch | What differs from the probe's file |
|---|---|---|
| `6ebb21afb2` | `1-integer-default`: the default of an integer numeral decided in one place, `Naming.integerDefault` (`Naming.java:1376`) | nothing |
| `88e692a8b8` | `2-numeral-beside-value`: the rule, in the checker and in walk, with its tests | nothing |
| `f6ab9d5cff` | `3-meeting`: a numeral and a value at one type parameter; tuples element by element; the converted arguments choose the declaration again | nothing |
| `5100c73f48` | `4-generic-equals`: the 82 go; `=`, `=/=`, `assert` and `deny` of two values generic | the line numbers of five hunks of `FortressBuiltin.fss`, five lines lower: `08a71b7fdb` removed lines above them after the probe's base |
| `79e994323a` | `6-one-type`: a value counts only where the declaration takes both at one type | nothing |
| `b0b1b43d44` | the expected failure for an `NN64` shifted by a numeral; the comment of `OneLibraryFixedWidthOverflowRungB.test`, which named an `NN64` that its program does not shift | – |
| `43170875aa`, and one clause in this report's commit | the specification | – |

The comparison: each commit's diff against its patch file, the `index` lines left out, by `diff`. The five together: 32 files, 799 lines added, 314 removed (`git diff --shortstat a45ec22ded 79e994323a`), the numbers of the probe's section 14.

**One place decides on each path.** The checker: `typedApplicationOfChecked` (`scala_src/typechecker/impls/Functionals.scala:1161`), with `besideValues` (`:1247`) and `atOneType` (`:1219`). Walk: `OverloadedFunction.bestMatchForNumerals` (`OverloadedFunction.java:3163`), called at `:3132` alone, with `Numerals.besideValues` (`Numerals.java:883`) and `atOneType` (`:3213`). Neither names an operator or a type of the library.

**The library.** `Library/FortressLibrary.fss:96,98` and `311-336`; the api, `Library/FortressLibrary.fsi:69,71,251,252,260,261`. `Library/Format.fss` ends as the team wrote it.

## 3. The tests that failed first

The run used the base's classes, which the worktree was seeded with, and the base's four library files, checked out for it; the build came after. In one Bash call:

- Echoed: "Expected failure: NumeralEqualsNumberWalk stops at its first new case, 'FAIL: f = 0.1 for the RR32 nearest 0.1': today the 0.1 beside an RR32 is read as an RR64, so the = answers false; the harness reports 'Saw FAIL' and one failure."
- Echoed: "Expected failure: NumberMixedEqualityWalk stops at the first of the fifteen pairs with a common type but no = of their own, 'FAIL: ZZ8 and NN8 of one value meet at ZZ16': the = over Any takes the two unconverted and answers false; the harness reports one failure."

`explorations/compile-ladder/rung-inference-walk/harness-one.sh <scratch> ProjectFortress/tests/NumeralEqualsNumberWalk.fss ProjectFortress/tests/NumberMixedEqualityWalk.fss`, 2026-12-23T04:54:31Z:

```
FAIL: f = 0.1 for the RR32 nearest 0.1
FAIL: ZZ8 and NN8 of one value meet at ZZ16
FAILURES!!!
Tests run: 2,  Failures: 2,  Errors: 0
```

Both failed as expected.

## 4. The runs on the change

No code changed after `79e994323a`, so each run below is on the final code.

| What | Command | Verdict |
|---|---|---|
| the walk tests of the patches: the two above, `NumeralMostSpecificWalk`, `RR32SiblingRungV`, `SmallIntegerTypes`, `NumeralMeetingRuleWalk`, `NumberEqualityOwnTypeWalk`, `XXXNumeralBesideAnyWalk`, `formatTest` | `harness-one.sh <scratch> ProjectFortress/tests/{...}.fss` | 'OK (9 tests)' |
| 490 test files on the compiler's prelude, in one JVM, once | `bin/fortress junit <the 490 files>` | 'OK (818 tests)' |
| the one library's fourteen components and the promoted test | `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryFixedWidthOverflowRungB.test` | 'OK (15 tests)' |
| the new expected failure | `FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh xxx1 ProjectFortress/one_library_tests XXXOneLibraryShiftNN64ByNumeral.test` | 'Saw expected failure', 'OK (1 test)' |
| the same, with the count bound as `three: ZZ64 = 3` for one run, then restored | the same command | 'Saw wrong failure. compile', 'Tests run: 1,  Failures: 1' |

**The 490 files** are those of `compiler_tests/`, `library_tests/` and `other_compiler_tests/` whose names hold one of the words of the probe's two lists (numeral, coerc, equal, infer, float, RR32, RR64, ZZ64, NN32, power, literal, fold, tie, overload, join, meet, return, specific, dispatch, generic, ambig, tuple, vararg), or integer, integral, conver or seqv, and 66 more whose programs hold a coercion, a numeral with a radix point or a number type of another width.

**Each test of the prelude whose verdict changed**, all by the patches' own edits:

- `NumeralMostSpecificCompiled`: `x^3` for an `RR64` `x` runs the power at 3.0, so it equals `x^e` and no longer `x (x x)`, which `x^three` for a `ZZ32` still is. On the unchanged test it would fail.
- `XXXInferComboCap`, an expected refusal, compiles: promoted to `InferManyLoneParameters`.
- `XXXNumeralEqualsRR32Compiled`, an expected refusal of `c = 0`, compiles and overflows the stack when it runs: now an expected failure of the run, with the link test `NumeralEqualsRR32CompiledLink`.
- `XXXOverloadReturnEveryInstance` is refused still, for its own reason, after its line 13 names `Round`.

**What I did not run.** `ant testSystem` ran on this form, by the probe ('BUILD SUCCESSFUL', section 14); `ant testOneLibrary`, the whole of `testFast`, step 7, microGPT and the demos are the gate's and the planner's. The distance stage: my section asks for the count alone.

**Step 7's list.** `explorations/coordinator/tools/suite-compiled/run.sh`, on the five programs under each library, one library after the other: under the one library 'LISTED 5 PASS 5'; under the prelude `FixedWidthOverflowRungB` passes and four do not compile. So the list gains `NumeralOwnTypeWalk`, `SumSignAccumulator`, `longPrim` and `simpleSum`, and `FixedWidthOverflowRungB` moves from the prelude to the one library.

## 5. The answers

The probe's programs (`explorations/perf-probes/generic-equals/programs/`: `EqTable`, `PowerBase`, `PowerRefused`, `LeftBig`, `OpenNumeral`, `TieR1444`, `PairsMatrix`, `InGeneric`, `TypedNumber`) and a few small ones of mine, quoted below, under walk and compiled against the one library (`bin/fortress P.fss`; `FORTRESS_LIBRARY=one bin/fortress compile P.fss`, then `run P`). A cell with one answer holds for both paths. "Base" is the probe's measurement.

| Expression | Base | This tree |
|---|---|---|
| `i = u`, `ZZ32` 7 and `NN32` 7; the other 14 pairs with a common type | `false` | `true` |
| `i =/= u` | `true` | `false` |
| `f = 0.1`, `f: RR32 = 0.1` | `false` | `true` |
| `f =/= 0.1` | `false` | `false` |
| `r = 3000000001`, `r: RR64 = 3000000000` | `true` | `false` |
| `e^2.5`, `e: RR32 = 1.5` | `RR64` 2.7556759606310752 | `RR32` 2.755676 |
| `300 + c`, `c: NN8 = 200` | walk 500, compiled `IntegerOverflow` | 500 |
| `5000000000 + u`, `u: NN32 = 200` | compiled `IntegerOverflow` | 5000000200 |
| `n LSHIFT 3`, `n: ZZ64 = 2` | compiled refused, 'Ambiguous coercion' | 16 |
| `firstA(i, 2.5)`, one type parameter, `i: ZZ32 = 2` | walk `RR64`, compiled a union | `RR64` 2.0 |
| `g(5)`, `g[\T\](x: T)` and `g(x: NN32)` | generic | `NN32`'s |
| `f(n, 7)`, over `(ZZ64, ZZ64)` and `(ZZ64, ZZ32)` | `(ZZ64, ZZ32)` | `(ZZ64, ZZ64)` |
| `10^n`, `n: ZZ64 = 2` | `ZZ32` 100 | the same |
| `x / 10^n`, `x: RR64 = 1.5` | 0.015 | the same |
| `10^b`, `b: ZZ8 = 5` | `ZZ32` 100000 | the same |
| `2^m`, `m: ZZ64 = 40` | `IntegerOverflow` | the same |
| `1 LSHIFT b`, `b: ZZ8 = 7` | – | `ZZ32` 128 |
| `1 LSHIFT m`, `m: ZZ64 = 40` | `ZZ32` 0 | `ZZ64` 1099511627776 |
| `a = 7`, `a = i`, `m = 7`, for `a: Any` and `m: Number` holding the `ZZ64` 7 | `true` | walk `true`, compiled `false` |
| `println(<|(1, 2), (3, 4)|>[1])` | (3,4) | walk (3,4), compiled 4 |
| `a = 7` in a generic body, for an `a: T` that is the `ZZ64` 7 | `true` | walk `true`, compiled `false` |
| `a = 7`, for the `ZZ32` 7 typed `AnyIntegral` or by a `T extends Integral[\T\]` | `true` | walk `true`, compiled `false` |

- **No answer differs from the probe's table as section 14 corrects it.** The last two rows are not in that table; the rung's skeptic measured them (`SKEPTIC.md`). The first of them is the text's answer: a type parameter fixes no type. The second is a defect of the compiled `if`, on the base too, which the generic `=` now meets (section 9, R-1541).
- **`n SEQV 7` is `false` on both paths** (`EqTable`: 'n SEQV 7  =>  false').
- **The ten pairs are unchanged.** `PairsMatrix.fss` compares all 132 ordered pairs by `=` and `=/=`, at equal and unequal values, and prints each answer that differs from the value's, or from `false` at the ten: 'done' alone, on both paths. `n = x` for the `ZZ64` 7 and the `RR64` 7 is `false`.
- **Two typed values of different types beside one numeral.** `near(n, i, 7)` for `n: ZZ64`, `i: ZZ32`, over `(ZZ64, ZZ32, ZZ32)` and `(ZZ64, ZZ32, ZZ64)`, runs the first: the nearest decides. `one(n, s, 7)` with a `String` between runs the declaration over `ZZ64`. Both paths.
- **The base of a power beside each type of exponent:** a `ZZ32` for each of the nine integer types, an `RR64` for an `RR64`, an `RR32` for an `RR32`. **The 1 of `1 LSHIFT n`:** a `ZZ64` for a `ZZ64`, a `ZZ32` for each of the other eight. Both paths. The new text says no more than this.

- F-69's case is unchanged: `ee(5)` beside `ee[\nat n\](x: ZZ32)` and `ee(x: Any)` is refused compiled, 'Could not infer static argument nat n without context.'

Two programs of mine, the same lines on both paths. `ofType` is overloaded over the number types and names its argument's:

```
10^n 100 ZZ32, 10^b 100000 ZZ32
1 LSHIFT c 128 ZZ32, 1 LSHIFT m 1099511627776 ZZ64, n LSHIFT 3 16
near(n, i, 7) ZZ64 ZZ32 ZZ32, one(n, s, 7) ZZ64 String ZZ64
10^NN8 ZZ32, NN16 ZZ32, NN32 ZZ32, NN64 ZZ32, RR64 RR64, RR32 RR32
1 LSHIFT ZZ8 ZZ32, ZZ16 ZZ32, ZZ32 ZZ32, ZZ64 ZZ64, ZZ ZZ32
```

An `NN64` shifted by a numeral, `FORTRESS_LIBRARY=one bin/fortress typecheck`, the same on the base (`old-fortress.sh`) and here; walk prints 8:

```
Ambiguous coercion in call to operator LSHIFT: of the declarations applicable to an argument of type (NN64, NaturalNumeral[\1,10,3\]) only by coercion, none is more specific than every other: (NN64, ZZ64)->NN64; (ZZ, ZZ32)->ZZ.
```

## 6. Where the fix belongs, and the precedent

A call's declaration is chosen in one place on each path (`explorations/coordinator/map/spec-to-implementation.md`; section 2). The patches put the rule there, before the choice, and leave the choice as it was. The precedent for a generic operator over one type is the library's own `=` on pairs and triples (`Library/FortressLibrary.fss:5232,5288`); for `=` declared once by a number type, the team's compiler prelude.

**Names added.** `debugText` (`Library/FortressLibrary.fss:320`) is the one new name of the library, not in its api; `grep -rlw` over `Library`, `ProjectFortress/src`, both libraries' folders, the test folders and the demos finds it nowhere else. Nor are the new Java and Scala names, but `integerDefault`, declared once, and two unrelated uses of `inRange`.

## 7. The checker's time and the count

One run each, one after the other, beside the batch's other work: `explorations/coordinator/tools/checker-count/run.sh`, the base from its own build.

| Tree | Seconds | Load at start and end | Total |
|---|---|---|---|
| base, `a45ec22ded` | real 5m24.905s, user 4m55.768s | 10.8, 14.9 | 0 |
| change, `43170875aa` (code of `79e994323a`) | real 4m37.442s, user 3m42.369s | 14.5, 13.6 | 0 |

- The two tables are equal ('diff' prints nothing), and equal to the last landed gate's, `explorations/compile-ladder/climb-batch-42d/gate/checker-count.txt`. The two `run.txt` files are equal once each tree's path is one word.
- The checker is not slower. No second pass: the record gives it to another rung of this batch.
- Machine: 4 CPUs, Intel Xeon Processor at 2.10GHz, family 6, model 207, 2100 MHz; booted 2026-12-23 03:30:06; JDK 25.0.5.1; `FORTRESS_THREADS=1`.

## 8. The specification

- **Two entries of Appendix I**, `revival-numeral-beside` and `revival-generic-equals`, and the passages of the probe's sections 8 and 14: 17 changed places in four files. `decision-record.md` gives each before and after, the reason, where the words differ from the proposal and why, and the way back.
- `Specification/fortress`: `./ant genSource && ./ant tex` on the final text, 'BUILD SUCCESSFUL' twice; the count of undefined references, multiply defined labels and undefined control sequences is 0. The build's files are removed.
- What the text says of an implementation, checked by a run: `f = 0.1`, `10^n`, `1 LSHIFT n`, `f(n, 7)`, `n SEQV 7`, `pick(k, 2.5)` (as `firstA`), `a = i`, `assert(n, i)`, `c = 0` at `RR32` on the prelude (section 5; `NumberMixedEqualityWalk`; `XXXNumeralEqualsRR32Compiled`).

**Sentences made false.** `grep -rn` for each row that closes, R-1017, R-1444, R-1566, R-1628, R-1661 and R-506: one line of the base, `appendices/changes.tex:5934` (row 1017), its sentence gone, quoted now in the new entry. For the rows rewritten: `appendices/changes.tex:5917` (row 528) and `:5925` (row 1016) stay true. None is left for the gather that I found.

## 9. Defects, each with its home

| Defect | Home | Where |
|---|---|---|
| Compiled, `w LSHIFT 3` and `w RSHIFT 1` for `w: NN64` are 'Ambiguous coercion', on the base and here; walk runs them. A program's `k(W, 40)` too | 2 | `one_library_tests/XXXOneLibraryShiftNN64ByNumeral.test`, new; R-1277, rewritten |
| Compiled, `w: RR64 = -1.5 TIMES 10^400` is refused as a `QQ` at an `RR64`, with no word of the infinity | 3 | R-1449, rewritten; the other two of its three programs now name the infinity |
| Under walk a value typed `Any`, `Number` or a type parameter counts by its run-time type | 2 | `tests/XXXNumeralBesideAnyWalk.fss`; R-1016, rewritten |
| Compiled, an `if` converts the value of its block into another block's wider type, so a numeral at `AnyIntegral` is a `ZZ`, and `a = 7` is `false` for a `ZZ32` 7 typed `AnyIntegral` or by a `T extends Integral[\T\]` | 2 | `one_library_tests/XXXOneLibraryIfBranchConverted.test`, new; R-1541, rewritten |
| Compiled, a program's type with its own `=`, not below `Equality`, compares by `SEQV` in a generic body (`InGeneric.fss`, `Plain`: walk `true`, compiled `false`) | 2 | R-1307, whose rung is in this batch |
| Compiled, a pair printed from a list prints its last element | 2 | R-1166, `compiler_tests/XXXPairCallAtAnyCompiled.test` |
| On the prelude, `c = 0` at `RR32` overflows the stack | 2 | R-528, `compiler_tests/XXXNumeralEqualsRR32Compiled.test` |
| Compiled, a list of a string and a number compared by `=` dies, 'ClassCastException' | row | R-773, as before |

The three programs of R-1449 have the key `load_exception_contains=rounds to an infinity at RR64`, walk's words. Two of them now give the checker's 'rounds to infinity in RR64' when compiled. A key that matches both would let them join step 7's list. I did not widen it: it is no part of the patches.

## 10. Points to report

- **Each patch as applied:** section 2.
- **The answers of the probe's table, on both paths:** section 5; none differs from it as corrected.
- **`n SEQV 7` and the ten pairs:** unchanged, section 5.
- **Each test of the prelude whose verdict changed:** section 4, four.
- **Each passage of the specification changed:** `decision-record.md`, section 2.
- **Each line of the team's changed:** `opr =(a:Any, b:Any)`, `opr =/=(a:Any, b:Any)`, `assert(x:Any, y:Any, failMsg: Any...)` and `deny` of the same form, with their bodies, in `Library/FortressLibrary.fss` and `.fsi`. The 82 are the revival's. No test and no demo of the team changes; `tests/generatorTest.fss:39` stays.
- **The count stage's seconds:** section 7.

**Reserved points.** An answer that changes beyond the probe's sections 3 and 14: two, compiled, the last two rows of section 5's table; no test of the suites that ran holds one. A line of the team's beyond the declarations named: none.

## 11. Decisions

1. **The failing run on the base's classes and library in this worktree, before the build**, the four library files checked out from the base for it. Not taken: the old code by `old-fortress.sh`, which does not go through the harness; a second worktree. Evidence: `git diff --stat a45ec22ded -- Library ProjectFortress/LibraryBuiltin` printed nothing, and the two builds' stamps were one.
2. **An expected failure for the `NN64` shift.** The patches promote the one test that held R-1277 in the library, and the row's defect still shows there. Not taken: the row alone, whose reproducer would then be a program that compiles; a test of `k(W, 40)`, a made-up case beside a real one.
3. **The text differs from the proposal in six places**, each for the code's sake (`decision-record.md`, section 4). The largest: the sentence on literals stands after the one on a static error, since a numeral that a neighbour's type cannot hold is no error.
4. **A callout at each passage of Appendix I too**, as the section asks, though no earlier entry has one there. Not taken: the callouts in the chapters alone.
5. **`FixedWidthOverflowRungB` moves to the one library in step 7's list.** The list's rule: "one" where it passes there.
6. **The step-7 runner twice, a library each time**, not once for both: it starts two 4 GB JVMs at a time, and this batch allows one.
7. **The distance stage not run.** The section asks for the count alone.

## 12. Questions

None new. Items 713 (`n SEQV 7`) and 714 (the ten pairs) of the review queue stay the curator's; `7-any-is-one-type.patch` and `8-equals-by-value.patch` of the probe are ready for them.
