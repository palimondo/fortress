# Rung F of climb batch 36b: the getter asRR64 in place of asFloat (rung-as-rr64-getter)

- problem: F-324, "but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row)"; the one library declared `asFloat(self): RR64` at the base (`Library/FortressLibrary.fsi:321`, `:415`, `:522`, `:589`, `:661`, `:727` and `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:66`, `:132` at 557de08c7d), and the checker refused `x.asRR64` at each of the eight types ("ZZ32 has no getter called asRR64", the failing run below)
- spec: `Specification/basic-lib/numbers.tex:58-63` (section "Rational Numbers", the explicit conversions), revised here; Appendix I `revival-asfloat`, `Specification/appendices/changes.tex:2881`
- precedent: the integer getters named for their target, `getter asZZ64(): ZZ64 = builtinPrimitive(...)` beside `getter asZZ32(): ZZ32` (`Library/FortressLibrary.fss:963-965`, `.fsi:578-582`), P-161; the team's later prelude's `asRR64(): RR64` on `ZZ32` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:268`)
- deviation: each getter stands in its type's block of getters, not at the line of `asFloat` (fork F1 says "declared where `asFloat` is now"), since walk's parser refuses a getter after a method: 'Field/getter/setter declarations should come before method declarations.' (`Library/FortressLibrary.fsi:415:5-34` and three more, the first run on the edit); `Library/Random.fss:203` writes the exact `RR64` numeral `9007199254740992.0` where it converted the numeral `9007199254740992` by `asFloat`
- historical: Library/FortressLibrary.fsi, Library/FortressLibrary.fss, ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi, ProjectFortress/LibraryBuiltin/FortressBuiltin.fss, Library/QuickCheck.fss, Library/Random.fss, Library/String.fss, Library/Timing.fss; the team's tests ProjectFortress/tests/testRR32.fss, expTest.fss, sequivTest.fss, simpleBig.fss, ArrayListQuick.fss, PureListQuick.fss, CovCollTest.fss, WordCountSmall.fss, ReflectiveQuickCheckTest.fss; the 18 demos ProjectFortress/demos/ArrayListLong.fss, BiCGSTAB.fss, BiCGSTAB2.fss, BirdCount1m.fss, BirdCount1n.fss, BirdCount1o.fss, DemoGenerator22D.fss, HeapShakedown.fss, Integrate2.fss, IntegrationStats.fss, PureListLong.fss, SatEx.fss, aStar.fss, buffons.fss, mg.fss, npbft.fss, wordcount.fss, wordcount2.fss

One launch worked this rung: the worktree did not exist when it started.

## What changed and why

P-165: "`ZZ32`, `ZZ64`, `NN32`, `NN64`, `ZZ`, `QQ`, `RR32` and `RR64` each declare the getter `asRR64`, so the written conversion into `RR64` is `x.asRR64` at every concrete type". F-324 records the departure that this rung closes: "It builds P-160's second step and P-165, but for P-165's name: the types declare `asFloat`, not the getter `asRR64` (no row)."

The declarations, as written (commit 70c02a126a):

- `Library/FortressLibrary.fsi`: `getter asRR64(): RR64` in `RR64` (`:321`), `ZZ32` (`:585`), `ZZ64` (`:657`), `NN64` (`:521`), `ZZ` (`:727`), each under its doc comment "The value as a float, the explicit conversion into %RR64%."; `abstract getter asRR64(): RR64` in `trait QQ` (`:412`).
- `Library/FortressLibrary.fss`: `RR64`'s `getter asRR64(): RR64 = self` (`:422`); `QQ`'s abstract `getter asRR64(): RR64` (`:642`); `Ratio`'s `getter asRR64(): RR64 = num.asRR64 / den.asRR64` (`:727`), below the team's note on large numerators; `ZZ32`'s (`:862`), `ZZ64`'s (`:971`), `NN64`'s (`:1085`) and `ZZ`'s (`:1193`) on their natives `intToDouble`, `longToDouble`, `unsignedLongToDouble` and `toDouble`, unchanged.
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi:65` (`RR32`), `:131` (`NN32`); `.fss:103` and `:280`, on `floatToDouble` and `unsignedIntToDouble`.

`asFloat` goes with no alias (fork F1).

Every use rewritten, by file:

- `Library/FortressLibrary.fss`: `RR64`'s two coercions, `coerce(x: ZZ32) = x.asRR64`, `coerce(x: RR32) = x.asRR64` (`:386-387`, beside rung N's numeral coercions at `:388-389`); `RR64`'s `^` at an `AnyIntegral` exponent, `self^(c.asRR64)` five times (`:514-518`); the vector norm at seven element types, `SQRT squaredNorm(me).asRR64` (`:2893-2899`); `strToFloat`'s quotient, `(...).asRR64` (`:4866`).
- `ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:193`: `RR32`'s `^`, `narrow((self.asRR64)^b)`.
- `Library/QuickCheck.fss:371`: `(genZZ64.generate(c).asRR64) (x / ... + y / ...)`, parenthesised so that the juxtaposition that follows is not read as an argument list of the getter.
- `Library/Random.fss:203`: `|\ 9007199254740992.0 (* 2^53 *) __systemRandom() /|` (the deviation above: 2^53 is an `RR64` exactly, so the value is the same).
- `Library/String.fss:529`: `narrow(ssizeField.asRR64 / numFlatField.asRR64)`.
- `Library/Timing.fss:30-32`: `duration.asRR64` three times.
- 32 test files under `ProjectFortress/tests/` (list below), the 18 demos above and `ProjectFortress/one_library_tests/OneLibraryDot.fss:9` (`a[i] := i.asRR64`). A call `asFloat(e)` became `e.asRR64` where `e` is a name or a call, `(e).asRR64` otherwise; an `asFloat` of a numeral became the numeral itself where an `RR64` place or parameter takes it (`two: RR64 = 2.0`, `sin(3.141592653589793)`, `random(2.5)`), except in three places that keep a computed value (decisions D3 and D4). The messages and comments that named `asFloat` as the conversion name `asRR64`.
- The revival's own number types in four tests declared the functional method `asFloat(self): RR64` that `Number` once required; they now declare `getter asRR64(): RR64`: `NumberTypeExtendRefusedWalk.fss:7`, `NumberEqualityOwnTypeWalk.fss:7`, `:12`, `NumberOwnTypeArrayWalk.fss:8`, `XXXComprisesLibraryTraitUnlistedExtender.fss:7`. The team's `tests/extendNumber.fss:19`, `asFloat(self): RR64 = 1.0 / 0.0` in its own object below `Number`, is kept as the team wrote it: it no longer names a library method, and it loads and passes on both paths (D6).

The test files changed: AnyNativesIntrinsicWalk, ArrayListQuick, CovCollTest, FlatTowerRungF, FloatNextUpSignedZeroWalk, LanguageTypeInstancesWalk, NativeHelperFamilyAsFloatWalk, NativeHelperFamilyFloatBitsWalk, NativeHelperFamilyFloatWalk, NativeHelperFamilyUnsignedWalk, NativeHelperFamilyZZ32Walk, NativeHelperFloatCarriedWalk, NativeHelperFloatMixedWalk, NativeHelperRationalArgumentWalk, NumberEqualityOwnTypeWalk, NumberMixedEqualityWalk, NumberOwnTypeArrayWalk, NumberOwnTypeNoAsFloatWalk (its comment only), NumberTypeExtendRefusedWalk, NumeralFoldedConstantLibraryWalk, NumeralTypesWalk, PureListQuick, RR32MixedRungF, RR32SiblingRungV, ReflectiveQuickCheckTest, StrictEquivalenceRuleWalk, WordCountSmall, XXXComprisesLibraryTraitUnlistedExtender, expTest, sequivTest, simpleBig, testRR32; and the new AsRR64GetterWalk.

The team's tests, each line before and after (each checks the value it checked):

| test:line | before | after |
|---|---|---|
| testRR32:67 | `assert(asFloat(\|\ v /\|), four)` | `assert((\|\ v /\|).asRR64, four)` |
| testRR32:69 | `assert(asFloat(\|/ v \\|), five)` | `assert((\|/ v \\|).asRR64, five)` |
| testRR32:70 | `assert(asFloat(truncate v), four)` | `assert((truncate v).asRR64, four)` |
| testRR32:72 | `assert(asFloat(\|\ w /\|), nfive)` | `assert((\|\ w /\|).asRR64, nfive)` |
| testRR32:74 | `assert(asFloat(\|/ w \\|), nfour)` | `assert((\|/ w \\|).asRR64, nfour)` |
| testRR32:75 | `assert(asFloat(truncate w), nfour)` | `assert((truncate w).asRR64, nfour)` |
| expTest:22, :24 | `assert(xr^rz,asFloat(1/256))`, `assert(xr^rr,asFloat(1/256))` | `assert(xr^rz,(1/256).asRR64)`, `assert(xr^rr,(1/256).asRR64)` |
| expTest:25, :27 | `assert((asFloat(xz))^rr,256)`, `assert((asFloat(xz))^rh,2)` | `assert((xz.asRR64)^rr,256)`, `assert((xz.asRR64)^rh,2)` |
| sequivTest:31 | `c : RR64 = asFloat(5) + 40.0` | `five : ZZ32 = 5` then `c : RR64 = five.asRR64 + 40.0` |
| sequivTest:34 (now :35) | `f : RR64 = b + asFloat(e)` | `f : RR64 = b + e.asRR64` |
| sequivTest:79 (now :80) | `equiv(asFloat(e)+0.0,f)` | `equiv(e.asRR64+0.0,f)` |
| simpleBig:33 | `<\|[\RR64\] asFloat(body(x + y)) \| ...` | `<\|[\RR64\] body(x + y).asRR64 \| ...` |
| ArrayListQuick:171, PureListQuick:164 | `(asFloat(ms)/1000.0)` | `(ms.asRR64/1000.0)` |
| CovCollTest:77 | `(asFloat(\|\1000 tl.secs / tc.secs/\|) / 1000.0)` | `((\|\1000 tl.secs / tc.secs/\|).asRR64 / 1000.0)` |
| WordCountSmall:85 | `(asFloat(f-s)/10.0^6)` | `((f-s).asRR64/10.0^6)` |
| ReflectiveQuickCheckTest:23, :26 | `asFloat(a) + asFloat(b) = asFloat(b) + asFloat(a)` | `a.asRR64 + b.asRR64 = b.asRR64 + a.asRR64` |

The `asFloat` of these lines is the revival's, written in place of the team's 2012 text by earlier rungs (for example `sequivTest:31` was `c : RR64 = 5.0 + 40.0` in 5a68404fdf, made `asFloat(5) + 40.0` by 955cad76df so that the value stays computed); no team test's checked value changed.

## The tests: failing on the base, passing after

1. `ProjectFortress/tests/AsRR64GetterWalk.fss`, under walk: `x.asRR64` at each of the eight types, by `SEQV` against an `RR64` numeral (so type and bits both count), at a value each converts exactly (`ZZ32` 7 and its minimum, `ZZ64` -5, `NN32` 4294967295, `NN64` 2^53, `ZZ` 2^100, `QQ` 1/2, `RR32` 0.5 and 0.1, `RR64` 2.5) and where `RR64` rounds (`ZZ64` 2^53+1, `NN64` 2^64-1, `ZZ` 2^100+1, `QQ` 1/3). `ZZ32`, `NN32`, `RR32` and `RR64` have no value that rounds.

   The first run, at 2026-11-29T18:01:14Z, failed another way: my line `third: RR64 = 1/3` is refused, 'RHS expression type Ratio is not assignable to LHS type RR64', since a folded quotient is a `QQ` and no coercion carries a `QQ` into `RR64` (`revival-changes.md`, "Numbers"); the test is wrong, not walk. Settled before any edit by `third: RR64 = one / three` over two `RR64` variables. The failing run, before any library edit (`git status --short Library ProjectFortress/LibraryBuiltin` printed nothing in the same call):

       Expected failure: AsRR64GetterWalk fails under walk on the base at its first a.asRR64, line 23, with an error that asRR64 is not a member of the ZZ32 7; JUnit's verdict FAILURES!!! with 1 failure
       $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-as-rr64-getter/h1 ProjectFortress/tests/AsRR64GetterWalk.fss
       # harness-one 2026-11-29T18:01:47Z; tree 557de08c7d; ...
       tmp/rung-as-rr64-getter/h1/tests/AsRR64GetterWalk.fss:24:10-16:
       Cannot find definition for method asRR64 given receiver 7: ZZ32
       FAILURES!!!
       Tests run: 1,  Failures: 1,  Errors: 0

   (The line was 24, not 23 as I expected: the failure is the one expected.) The first run on the edit, 18:05, failed to load the library: 'Library/FortressLibrary.fsi:415:5-34: Field/getter/setter declarations should come before method declarations.' and three more, which the getters' placement repaired (D1). Passing, 18:08Z, after the last edit of the library:

       $ explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-as-rr64-getter/h1 ProjectFortress/tests/AsRR64GetterWalk.fss
       . interpret tmp/rung-as-rr64-getter/h1/tests/AsRR64GetterWalk 
        OK (time = 14530ms)
       OK (1 test)

   and in walk's suite on 70c02a126a (below), and compiled under the one library in the compiled suite run (below).

2. `ProjectFortress/one_library_tests/OneLibraryAsRR64Getter.fss` and `.test`, under the one library: eight functions `fromZZ32(x: ZZ32): RR64 = x.asRR64` and its siblings compile, and `run()` asserts one value of each. Its first form was compile-only (`run()` asserted only the `ZZ32` and `RR64` cases); seen failing so on the base, before the library was edited (the library's components compile at the start of the same JVM, so I edited no library source until this run ended):

       Expected failure: under FORTRESS_LIBRARY=one, OneLibraryComponents passes and OneLibraryAsRR64Getter's compile fails on the base with static errors that asRR64 is not a field or method of each number type; JUnit's verdict FAILURES!!! with 1 failure
       $ FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fail ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryAsRR64Getter.test
       . compile ProjectFortress/one_library_tests/OneLibraryAsRR64Getter ProjectFortress/one_library_tests/OneLibraryAsRR64Getter.fss:5:27-33:
           ZZ32 has no getter called asRR64
       File OneLibraryAsRR64Getter.fss has 8 errors.
       Tests run: 15,  Failures: 1,  Errors: 0

   After the edit it became a compile and run test that asserts each of the eight values. Its final form, seen failing on the base's code through old-fortress.sh, at 18:18:37Z:

       Expected failure: on the base's code (old-fortress.sh, FORTRESS_LIBRARY=one), OneLibraryComponents passes and the final OneLibraryAsRR64Getter's compile fails with 'ZZ32 has no getter called asRR64' and its seven siblings, and its run fails after it; FAILURES!!!
       $ FORTRESS_LIBRARY=one $OLD /home/user/fortress-base36b $PWD/tmp/rung-as-rr64-getter/old-caches junit /home/user/fortress-base36b/ProjectFortress/one_library_tests/OneLibraryComponents.test $PWD/tmp/rung-as-rr64-getter/oldrun/OneLibraryAsRR64Getter.test
           ZZ32 has no getter called asRR64
       F. run .../OneLibraryAsRR64Getter (468ms) Could not load OneLibraryAsRR64Getter
       Tests run: 16,  Failures: 2,  Errors: 0

   Passing, on the edit, compile-only form with `OneLibraryDot` (18:13Z, `junit.sh pass ... OneLibraryComponents.test OneLibraryAsRR64Getter.test OneLibraryDot.test`): `. compile ProjectFortress/one_library_tests/OneLibraryAsRR64Getter  OK (time = 206ms)`, `. run ProjectFortress/one_library_tests/OneLibraryDot (2155ms) PASS`, `OK (17 tests)`; the final form (18:18Z, `junit.sh run1 ... OneLibraryAsRR64Getter.test`): `. run ProjectFortress/one_library_tests/OneLibraryAsRR64Getter (2202ms) PASS`, `OK (2 tests)`; and in `ant testOneLibrary` on 229aa86b0f: `[junit] Tests run: 52, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`.

3. The 32 rewritten walk tests, with AsRR64GetterWalk and extendNumber, in one JVM after the rewrite (18:10Z): `explorations/compile-ladder/rung-inference-walk/harness-one.sh $PWD/tmp/rung-as-rr64-getter/h2 <34 files and their 2 .test files>` printed `OK (34 tests)`. After walk's suite, three test edits followed (D3, D4), each run again: `harness-one.sh ... StrictEquivalenceRuleWalk.fss sequivTest.fss`: `OK (2 tests)`; `harness-one.sh ... NativeHelperFamilyFloatWalk.fss`: `OK (1 test)`.

4. `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.fss` and `.test` (a defect measured on the way, row 579; "Every defect"): through the harness, as written and then with `round(narrow(3.5))` for one run:

       Expected failure: XXXOneLibraryRoundNumeral's compile is refused with 'Ambiguous coercion in call to function round', which the harness reports as an expected failure, OK (1 test)
       $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh xxx1 ProjectFortress/one_library_tests XXXOneLibraryRoundNumeral.test
           Ambiguous coercion in call to function round: of the declarations applicable to an argument of type RadixPointNumeral[\2,1,10,35\] only by coercion, none is more specific than every other: QQ->ZZ; RR32->ZZ64.
        Saw expected failure
       OK (1 test)
       Expected failure: with round's argument an RR32 for this one run, the compile succeeds and the XXX test turns red, 'Saw wrong failure' or a missing expected failure, FAILURES!!!
       1) ...XXXOneLibraryRoundNumeral(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
       FAILURES!!!

## Whole suites and the compiled suite

- Walk's suite, `ant testSystem`, on 70c02a126a (the library, every use and the specification; the three later commits change three tests, `suite-compiled.tsv` and add one compiled test): `BUILD SUCCESSFUL`, `Total time: 9 minutes 6 seconds`; shards `Tests run: 234`, `217`, `228`, `230`, each `Failures: 0, Errors: 0`, 909 in all.
- `ant testOneLibrary` on 229aa86b0f: `Tests run: 52, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`, `Total time: 7 minutes 29 seconds`.
- The compiled suite (step 10): `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-as-rr64-getter/suite-list.tsv - tmp/rung-as-rr64-getter/suite tmp/rung-as-rr64-getter/suite-out` on 229aa86b0f, over a list of the 13 listed programs that my rewrite touches or that name a type's own `asFloat` (each under `one`, its listed library) and 13 candidates, each under both libraries. All 13 listed pass: `AnyNativesIntrinsicWalk`, `FloatNextUpSignedZeroWalk`, `NativeHelperFamilyAsFloatWalk`, `NativeHelperFamilyFloatBitsWalk`, `NativeHelperFloatCarriedWalk`, `NativeHelperRationalArgumentWalk`, `NumberEqualityOwnTypeWalk`, `NumberMixedEqualityWalk`, `NumberOwnTypeNoAsFloatWalk`, `RR32MixedRungF`, `expTest`, `testRR32`, `extendNumber`, each `one listed PASS` in `suite-out/verdicts.tsv`. Of the candidates, `tests/AsRR64GetterWalk.fss one ... PASS`, so it joins `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` (commit c1487cc0e0); it fails under the prelude, 'File AsRR64GetterWalk.fss has 2 errors.', which declares no getter `asRR64`. The other twelve fail under both libraries at places my edit does not touch (`RR32SiblingRungV.fss:8` 'Any has no getter called asString', `NativeHelperFamilyUnsignedWalk.fss:7` 'Non-last expression in a block has type NN32', `sequivTest.fss:36` the array `g`, `FlatTowerRungF.fss:6`, `NumeralTypesWalk.fss:74-75` round of a numeral, and run-time failures of `StrictEquivalenceRuleWalk`, `NumeralFoldedConstantLibraryWalk`, `NumberOwnTypeArrayWalk`, `simpleBig`), except `NativeHelperFamilyFloatWalk`, where four of its eight errors were my rewrite's `round(3.5)` and its siblings, 'Ambiguous coercion in call to function round' (row 579): I bound the four values as `RR64` variables (c1487cc0e0, D3); the file still stops at its other four calls of `round`, as on the base (programs.tsv: `tests/NativeHelperFamilyFloatWalk.fss one typecheck no`). No program left the list.
- The demos: not run, as the brief says; the gather runs the 52.

## The two stages

The paths my edit changes include `Library/` and `ProjectFortress/LibraryBuiltin/`, so both stages ran, once each, on 229aa86b0f, after the last edit of the library (the commits after it change tests and the list only, which neither stage reads).

- The count: `explorations/coordinator/tools/checker-count/run.sh tmp/rung-as-rr64-getter/checker-count-postedit.txt tmp/rung-as-rr64-getter/cc-post`, EXIT=0; `diff explorations/compile-ladder/climb-batch-36/gate/checker-count.txt tmp/rung-as-rr64-getter/checker-count-postedit.txt` prints nothing: `#total 0`, `#locations 0`, `#crash none`, the same table.
- The distance: `explorations/coordinator/tools/distance/run.sh tmp/rung-as-rr64-getter/distance-postedit.txt tmp/rung-as-rr64-getter/dist-post`, EXIT=0, 255 s. `explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-36/gate/distance.txt tmp/rung-as-rr64-getter/distance-postedit.txt` prints `DISTANCE SAME   0`; the tables differ only in `#seconds` and `#machine`. `tmp/rung-as-rr64-getter/dist-post/errors.tsv` holds its header line only, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site moved.

The checker's Scala is not edited, so no timing of the checker is due.

## Where the fix belongs, and the precedent

The fix is the library's: `explorations/coordinator/map/spec-to-implementation.md` puts the number types' members in `Library/FortressLibrary.fsi`/`.fss` and `LibraryBuiltin/FortressBuiltin.fsi`/`.fss`; no Java names `asFloat` (`grep -rn asFloat ProjectFortress/src` prints three comments in `nativeHelpers/simpleUnsignedLongArith.java:27`, `simpleArbitraryPrecisionArith.java:30`, `simpleLongArith.java:27`, none a binding). The precedent is P-161's getters: each fixed-width type declares `getter asZZ64(): ZZ64` and its siblings, some on a native (`Library/FortressLibrary.fss:963-967`), in the type's getter block. The ways the language and the library offer for a conversion: a functional method `asFloat(self)` (today's), a dotted method `asRR64()` (the prelude's, `CompilerBuiltin.fsi:268`), a getter `asRR64` (P-165), or a coercion (refused by P-74 for a lossy conversion). P-165 settles the getter. The 8 types' declarations are 8 sites (6 in `FortressLibrary.fsi` counting `QQ`'s, 2 in `FortressBuiltin.fsi`), as fixes-36 section 7 counts them.

## What the specification settles

`Specification/basic-lib/numbers.tex:58-63` gives the explicit conversion into `RR64`; it now reads "written \EXP{x.\VAR{asRR64}} with the getter that each of these types declares; \TYP{Number} itself declares no conversion, and the numeral types declare no \VAR{asRR64}." The specification says nothing on how a `QQ` rounds; the library's `Ratio` divides the floats of its numerator and denominator (`Library/FortressLibrary.fss:723-727`, the team's note that this "will be wrong if num is very large"), and Appendix I's effect now says so.

## The sentences of the specification, before and after

All in the revision form: the callout `revival-asfloat` at the passage and Appendix I's entry `revival-asfloat`, its label kept.

1. `Specification/basic-lib/numbers.tex:61-63`. Before: "is explicit, written \EXP{\VAR{asFloat}(x)} with the method that each of these types declares; \TYP{Number} itself declares no conversion, and the numeral types declare no \VAR{asFloat}." After: "is explicit, written \EXP{x.\VAR{asRR64}} with the getter that each of these types declares; \TYP{Number} itself declares no conversion, and the numeral types declare no \VAR{asRR64}."
2. `numbers.tex:70-71`, the callout `revival-numerals`. Before: "... declare no \VAR{asFloat} and no \EXP{=} with a number type." After: "... declare no conversion into \EXP{\mathbb{R}64} and no \EXP{=} with a number type."
3. `numbers.tex:72-76`, the callout `revival-asfloat`. Before: "Before this revision the passage said that \library\ declare \VAR{asFloat} on \TYP{Number}. Each number type now declares its own, and \TYP{Number} declares none, ..." After: "Before this revision the passage said that \library\ declare \VAR{asFloat} on \TYP{Number}, and then that each number type declares its own method \VAR{asFloat}, called \EXP{\VAR{asFloat}(x)}. Each of the eight number types now declares the getter \VAR{asRR64}, and \TYP{Number} declares none, ..."
4. `Specification/appendices/changes.tex:578` (the numbers entry). Before: "the one into \EXP{\mathbb{R}64} written \EXP{\VAR{asFloat}(x)} with the method that each number type declares". After: "... written \EXP{x.\VAR{asRR64}} with the getter that each number type declares".
5. `changes.tex:2881-2971`, the entry `revival-asfloat`: its title ("The conversion into a float, declared by each number type" becomes "The conversion into a float, the getter \VAR{asRR64} of each number type"); its Change (the getter, where it said the method on `Number` and then each type's `asFloat(x)`); its Rationale (adds the decision of 23 November 2026, the prelude's name `asRR64` on `ZZ32` and `NN32`, `asFloat` the interpreter library's earlier idea, and the getter by the pattern of `asZZ32`, `\secref{revival-int-conversions}`); "\Library\ now declare the getter \VAR{asRR64} on ... and no \VAR{asFloat}"; its reversal (adds the reversal of the name alone); its Effect (before: "\EXP{\VAR{asFloat}(x)} is unchanged at every number type of the library."; after: the getter's conversion, exact for an integer that `RR64` holds, else the nearest, a rational as the quotient of the floats of its parts, `asFloat` no longer declared, the getter at all eight types on walk and on the compiled code checked against the library, and the prelude's `x.asRR64()` on `ZZ32` and `NN32` only until the switch-over); "writes the conversion, \EXP{x.\VAR{asRR64} = y}" (before: "\EXP{\VAR{asFloat}(x) = y}"); its Original text (adds this entry's first form, "written \EXP{\VAR{asFloat}(x)} with the method that each of these types declares").
6. `changes.tex:4951` (native helpers). Before: "the getters \VAR{asString}, \VAR{asExprString} and \VAR{asFloat} of \EXP{\mathbb{Z}32}, ..."; after: "... and \VAR{asRR64} of ...".
7. `changes.tex:5350`. Before: "and says that the numeral types declare no \EXP{=} with a number type and no \VAR{asFloat}, with a box."; after: "... and no \VAR{asRR64}, with a box."
8. `changes.tex:5418`. Before: "a numeral type declares no method, no \VAR{asFloat} and no \EXP{=}"; after: "... no method, no \VAR{asRR64} and no \EXP{=}".

Left as they stand, each true as history: `changes.tex:5356-5358` ("revised where they named ... the numeral types' \VAR{asFloat}", the record of an earlier revision) and `:5762-5763` (a quotation of the entry's earlier rationale). `changes.tex:5277` cites the label only. No sentence of `Specification/fortress/preamble.tex` names the conversion. No row closes, so step 11's grep is for row 579, whose line this rung rewrites: `grep -rn '~579' Specification --include=*.tex` prints nothing. I did not build the specification: the gather builds it once.

Sentences outside the specification that the change makes false, for the gather or the skill writer: the skill's `revival-changes.md`, "Numbers", "`Number` declares nothing (P-165)" ("The one library departs: each declares `asFloat(self): RR64` instead, so write `asFloat(x)` (F-324)", and "write `asFloat(x) = y`"), and "`/` on two integers answers a `QQ`" ("convert each `ZZ64` operand with the one library's `asFloat`, as `asFloat(s) / asFloat(n)`"), "A numeral converts where it stands" ("no `asFloat`"); `library.md`, "The curator's decisions on the library" ("`ZZ64` converts into `RR64` only explicitly, by `asFloat`"); F-324's title and text. The Java comments above and the messages of `ProjectFortress/compiler_tests/NativeHelperFamilyAsFloatCompiled.fss`, a prelude test of the natives, name `asFloat` as the natives' role and are left (D8).

## Programs run old against new

- AsRR64GetterWalk: on the base (failing, above) and on the edit (passing).
- OneLibraryAsRR64Getter: on the base twice (the first form in my worktree before any library edit, the final form through old-fortress.sh) and on the edit.
- No other program ran on both; the stages and the compiled suite compare with the record's tables, as the brief says.

## Points to report

1. The declarations as written, and every use rewritten, by file: above, "What changed and why" (`Library/FortressLibrary.fsi:321`, `:412`, `:521`, `:585`, `:657`, `:727`; `.fss:422`, `:642`, `:727`, `:862`, `:971`, `:1085`, `:1193`; `FortressBuiltin.fsi:65`, `:131`; `.fss:103`, `:280`).
2. The tests, each failing on the base and passing after: AsRR64GetterWalk and OneLibraryAsRR64Getter, above.
3. Walk's suite and the onelibrary track on the final tree: `ant testSystem` 909 tests, 0 failures, on 70c02a126a; `ant testOneLibrary` 52, 0 failures, on 229aa86b0f; each of the 18 demos rewritten (list above), not run (the gather runs them).
4. The two stages' tables on the final tree against the comparand: the count's table equals `climb-batch-36/gate/checker-count.txt`; `DISTANCE SAME 0`, no site moved.
5. Each sentence of the specification that the change makes false, before and after: above, eight sentences.
6. A file edited beyond those named: `explorations/compile-ladder/gate/suite-compiled.tsv:19`, AsRR64GetterWalk under `one`, as step 10 asks; `ProjectFortress/one_library_tests/XXXOneLibraryRoundNumeral.fss` and `.test`, the expected failure of row 579 that step 8 asks for.

None holds the push: every step is reversible and none acts against a decision on record. Reserved points: no model line changed (`grep -rn 'asFloat\|asRR64' explorations/run-c4/src explorations/apl/mg` prints nothing); no team test's checked value changed (the table above); whether each rewritten demo reaches its end is the gather's run.

## Decisions

- D1. The getters' place: in each type's block of getters, after its last getter, with the doc comment beside it. Ways not taken: at `asFloat`'s line, as fork F1 words it, which walk's parser refuses ('Field/getter/setter declarations should come before method declarations.', `Library/FortressLibrary.fsi:415:5-34`, `:522`, `:589`, `:661` in the first run on the edit); moving the methods before them instead, a larger edit.
- D2. `asFloat` goes with no alias (fork F1). Way not taken: a deprecated `asFloat` beside the getter, which P-165 does not ask and which would keep the name reserved in every program.
- D3. An `asFloat` of a numeral becomes the numeral where an `RR64` place or parameter takes it, so that no getter is written on a numeral (revival-changes.md, "Numbers": "a numeral type has no getters"). Where the compiled checker refuses the bare numeral, `round(3.5)` ("Ambiguous coercion in call to function round", row 579), the value is bound as an `RR64` variable first (`NativeHelperFamilyFloatWalk.fss`, `up`, `negHalf`, `nearThree`, `p52`). Ways not taken: `(3.5).asRR64`, which walk and the checker under the one library accept (`FORTRESS_LIBRARY=one fortress compile` of a probe with `(2.5).asRR64` prints no error; its run, which prints the value, stops with a `NoSuchMethodError` that I did not trace), but which writes a getter on a numeral; a typed variable everywhere, a larger edit.
- D4. Where a test needs a value computed at run time, as `sequivTest:31` and `StrictEquivalenceRuleWalk.fss:26` ("a computed RR64 of the same bits"), the numeral becomes a `ZZ32` variable converted by the getter (`five.asRR64`, `i.asRR64`). Way not taken: the bare numeral, which folds (`5 + 40.0` is one constant) and drops what the line tests.
- D5. `Library/Random.fss:203`: the `RR64` numeral `9007199254740992.0`, exactly 2^53, where it converted the `ZZ64` numeral by `asFloat`. Ways not taken: `(9007199254740992).asRR64`, a getter on a numeral (D3); a named `ZZ64` constant.
- D6. The revival's own number types in four tests declare `getter asRR64(): RR64`, the library's form now; the team's `tests/extendNumber.fss:19` keeps its `asFloat(self)`, since the change does not break it (the compiled suite: `tests/extendNumber.fss one listed PASS`; walk's suite). Ways not taken: keeping the revival's four `asFloat` declarations, which now name no library method; rewriting the team's line too.
- D7. The file names that hold `AsFloat` (`tests/NumberOwnTypeNoAsFloatWalk.fss`, `tests/NativeHelperFamilyAsFloatWalk.fss`, `compiler_tests/NativeHelperFamilyAsFloatCompiled.fss`) are kept. Way not taken: renaming them, which would move `suite-compiled.tsv` lines and FACTS citations (F-324) for no change of what they test. It goes to the curator (forCurator).
- D8. The prelude's tests and the Java comments that name `asFloat` stay: the prelude is P-37's, and walk's Java is outside the rung's files.
- D9. OneLibraryAsRR64Getter compiles and runs, asserting a value of each type, where the section asks a compile test. Way not taken: compile only, which does not show the natives answer under the compiled one library.
- D10. Appendix I: the entry `revival-asfloat` is revised in place, its label kept, with this entry's first form added to its original text. Ways not taken: a new entry beside it, which would leave the old entry's Effect, "\EXP{\VAR{asFloat}(x)} is unchanged", false. No decision record: the section asks none.
- D11. `QuickCheck.fss:371` parenthesises `(genZZ64.generate(c).asRR64)` before its juxtaposed factor. Way not taken: `genZZ64.generate(c).asRR64 (x / ...)`, which a reader can take for a call of the getter on the parenthesised argument.
- D12. Row 579 takes the measured numeral case as a rewrite of its whole line, since its notes are at their 700-character limit, and gets the XXX test as its reproducer. Way not taken: a new row, which would split one cause (the apis omit `round`).

## Every defect, with its home

- The one library's eight types declared `asFloat`, not P-165's getter `asRR64` (F-324, no row): home 1, repaired; AsRR64GetterWalk and OneLibraryAsRR64Getter assert it.
- Against the one library, the checker refuses `round` of a radix-point numeral, 'Ambiguous coercion in call to function round: ... QQ->ZZ; RR32->ZZ64.', since `RR64`'s api declares no `round` (`Library/FortressLibrary.fss:548` declares it in the body; `.fsi:444` is `QQ`'s); walk runs it. Home 2: P-46 settles the answer (the numeral at its default `RR64` runs `RR64`'s `round`), so `one_library_tests/XXXOneLibraryRoundNumeral` asserts it; row 579's line rewritten (record.md).
- Walk's parser refuses a getter declared after a method in a trait or object: a rule of the grammar, not a defect; D1 follows it.
