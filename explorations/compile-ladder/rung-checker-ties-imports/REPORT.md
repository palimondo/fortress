# Rung K of climb batch 38: the checker under P-181 (rung-checker-ties-imports)

- problem: the tie-rule review's cases A, C, D and E, measured on 61b50cd34, and their sibling R-1150 (`explorations/reviews/tie-rule-2026-11-24.md:73-93`; `explorations/fortress-gap-ledger.md:642-648`), and R-579 (`explorations/fortress-gap-ledger.md:758`).
- spec: `Specification/advanced/overloading.tex:67-69` ("it should be a static error if there does not exist a statically most applicable declaration"); `Specification/basic/components/source-code.tex:257-259` (the declarations declared or imported must satisfy the overloading rules) and `:306` (every component implicitly imports the core apis); `Specification/advanced/overloading.tex:548-549` (the No Duplicates Rule).
- precedent: the call's refusal of a tie through an api, `signalAmbiguity` (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala:1388-1409` at d8df33331); the check of a name imported by name (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:373-401`); the No Duplicates message (`OverloadingChecker.scala:536-541`); the override test of `providedAndOverridden` (`ProjectFortress/src/com/sun/fortress/scala_src/useful/STypesUtil.scala:1716`); the order of places of a call's candidates (`Functionals.scala:956-959`).
- deviation: the library's declarations are judged by the No Duplicates Rule only, not by the Meet and Return Type Rules (`OverloadingChecker.scala:296-301`); a unit's top-level declaration beside a library functional method at the same parameter types is reported as a duplicate, where inside one unit that pair gets the 'Overload violation' message (`OverloadingChecker.scala:298-301`); a tie that an override decides is a clause beyond the section's "take that clause out" (`Functionals.scala:1037-1092`, `:1279` at d8df33331); a covered tie among coercions names the first by place, P-60's exception (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala:356`, `:388-409`).
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/impls/Functionals.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/CoercionOracle.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/STypeChecker.scala:159`.

One launch worked this rung. The worktree was seeded by `seed-worktree.sh` (exit 0). Base da7e3d7eb; commits f525b98dc (R-1136), 3de78a011 (R-1145), 6bd08e792 (R-1144), 946b16d28 (R-1142), 2036c734d (R-1150), d8df33331 (R-1136, the override), each pushed to `wip/rung-checker-ties-imports`. Five rows fixed; R-579 not small.

## What changed and why

**R-1136, a tie among the unit's own declarations.** The head of a call's resolution kept the first candidate by place for a tie whose candidates were all the unit's own (`top.forall(ofThisUnit)`), leaving the tie to the overloading check, which accepts two generic declarations at excluding bounds. The clause and `ofThisUnit` go (f525b98dc); the clauses for P-60's tie (`tieType`), for a candidate without a declaration and for duplicates stay. Such a tie now reaches 'Ambiguous call', as through an api. `GenericTieInUnitFirstByPlace` became the refusal's test: `compiler_tests/GenericTieInUnitAmbiguous.fss` with two of its pairs and their `g`s, driven by `XXXGenericTieInUnitAmbiguous.test` (`compile_err_contains=Ambiguous call to function f1`), renamed with `git mv`.

The branch had also kept a tie that an override decides. ant testQuick on 2036c734d failed one test of 1902, `compiler_tests/XXXOverrideOverStaticParameterCompiled`: `g(B[\ZZ32\], 17)`, where the generic object `B[\T\]` overrides `A[\T\]`'s `g(self, other: T)` with `override g(self, other: Any)`, was refused 'Ambiguous call to function g ... (A[\T\], T)->String; (B[\T\], Any)->String.' instead of reaching its code-generator wall. The object does not inherit the overridden declaration (traits.tex, "Method Declarations"), so a rule decides the call. d8df33331 adds the clause: of a tie that the other clauses leave, a declaration that another of the tie overrides (the modifier `override`, a declaring type below, `self` at the same position, read from the candidate's index entry, or for a call of a functional method from the trait that its arrow's `self` names, by the declaration's span) gives way, and the one left decides (`Functionals.scala:1037-1092`, `:1279` at d8df33331). It applies only after every other clause, so no call that resolved before resolves otherwise.

**R-1145, the error reported.** `callType`, which judges an attempt's type against the call's context, took the first most specific candidate by place. With `f[\T\](x: T): T` written first, the attempt without the context kept `f[\T\]`'s `Box[\ZZ32\]`, the resolution then took the decided `f[\U\]`, and the binding failed, 'Right-hand side has type ZZ32', so the checker never reached the overloading check. `callType` now takes the decided declaration, by the same `decide` that the resolution reads (`Functionals.scala:1017-1034`, `:1094-1103` at d8df33331; 3de78a011): the attempt with the context keeps `f[\T\]`, and the overloading check reports the Return Type Rule in both orders. The cause was the type check's error, not the overloading check's pair loop, which was not touched.

**R-1144, a tie among coercions.** `checkCoercionTrait` took the head of a linear extension of a hashed set of coercions. It now sorts the coercions by place; of the most specific, a tie whose pairs' overlaps the type's other coercions cover (`OverloadingOracle.coversOverlap`, as the overloading check's coverage rule reads it) names the first by place, and any other tie signals 'Ambiguous coercion in coercion to K: ...', in the form of a call's message (`CoercionOracle.scala:349-409`). The oracle gets the checker's error log for it (`CoercionOracle.scala:40-43`; `STypeChecker.scala:159`; 6bd08e792). The base already refuses the brief's uncovered program, by the overloading check: 'Invalid overloading of coerce_K' (below); the row's claim is the method that the cover names, read by `javap -c`.

**R-1142, two on-demand imports of one signature.** `checkOverloading` checked a name that the unit declares, with its imports, and a name imported by name, never a name that on-demand imports alone bring. It now gathers, for each such name that two or more apis bring (one entry per api, grouped by the name's node, so a prefix and an infix operator stay apart), every on-demand import's declarations of it and checks them as one set by `checkFunctionOverloading` (`OverloadingChecker.scala:403-427`; 946b16d28).

**R-1150, a component's own declaration at a library declaration's types.** `checkOverloading` read only `ast.getImports`. It now judges each of the unit's own declarations of a name it declares against the declarations of that name in the library that the unit imports implicitly: each api of `WellKnownNames.defaultLibrary` that no import of the unit names, that the unit does not export and that is not the unit itself, as the disambiguator reads them (`ProjectFortress/src/com/sun/fortress/compiler/disambiguator/TopLevelEnv.java:946-982`), by the No Duplicates Rule, with its message (`OverloadingChecker.scala:274-302`, `:320`; 2036c734d).

**R-579, not small.** See "Defects and their homes".

## The failing runs and the passing runs

The tests were written first and run through the harness on the base's code, in the worktree before any edit, at 02:28:48 UTC; the first build of an edit started at 02:31:05.

    echo "Expected failure: XXXGenericTieInUnitAmbiguous red, 'Saw wrong failure': the program compiles, its tie kept first by place"
    echo "Expected failure: XXXTieErrorOrderA red, key 'should be a subtype of the' unmet: the checker reports 'Right-hand side has type ZZ32, but declared type is Box[\ZZ32\]'"
    echo "Expected failure: XXXTieErrorOrderB green on the base: it already reports the Return Type Rule's error"
    echo "Expected failure: XXXCoercionTieAmbiguous red, 'Saw wrong failure': the program compiles, one coercion named by hash"
    echo "Expected failure: CoercionTieCovered green on the base, printing 'coercion from V' (the row is the method named)"
    echo "Expected failure: XXXOnDemandImportsDuplicate red, key unmet: 'Likely bug in static analysis, apparently malformed overload set not rejected'"
    echo "Expected failure: XXXOwnOperatorAtLibraryTypes red, key unmet: 'malformed overload set not rejected'"
    echo "Expected failure: XXXGenericTieImportedAmbiguous green, as before"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests XXXGenericTieInUnitAmbiguous.test XXXTieErrorOrderA.test XXXTieErrorOrderB.test XXXCoercionTieAmbiguous.test CoercionTieCovered.test XXXOnDemandImportsDuplicate.test XXXOwnOperatorAtLibraryTypes.test XXXGenericTieImportedAmbiguous.test

Its lines:

    . compile ProjectFortress/compiler_tests/GenericTieInUnitAmbiguous
     Saw failure, but did not satisfy compile_err_contains; expected
    Ambiguous call to function f1
    1) ProjectFortress/compiler_tests/GenericTieInUnitAmbiguous(...)junit.framework.AssertionFailedError: Saw wrong failure. compile

    F. compile ProjectFortress/compiler_tests/TieErrorOrderA ProjectFortress/compiler_tests/TieErrorOrderA.fss:12:20-22:
        Right-hand side has type ZZ32, but declared type is Box[\ZZ32\].
     Saw failure, but did not satisfy compile_err_contains; expected
    should be a subtype of the

    . compile ProjectFortress/compiler_tests/TieErrorOrderB ...
    the return type of [\U\]Box[\U\]->U @ ProjectFortress/compiler_tests/TieErrorOrderB.fss:7:1-28 should be a subtype of the
     Saw expected failure

    . compile ProjectFortress/compiler_tests/CoercionTieAmbiguous ...
        Invalid overloading of coerce_K in component CoercionTieAmbiguous:
         S->K @ ProjectFortress/compiler_tests/CoercionTieAmbiguous.fss:11:3-37
     Saw failure, but did not satisfy compile_err_contains; expected
    Ambiguous coercion

    . compile ProjectFortress/compiler_tests/OnDemandImportsDuplicate # OnDemandImportsDuplicateZ..pick(x:ZZ32):String
    Likely bug in static analysis, apparently malformed overload set not rejected for
    OnDemandImportsDuplicateZ..pick(x:ZZ32):String
     Saw failure, but did not satisfy compile_err_contains; expected
    There are multiple declarations of pick

    . compile ProjectFortress/compiler_tests/OwnOperatorAtLibraryTypes # OwnOperatorAtLibraryTypes..XOR(a:Boolean, b:Boolean):Boolean
    Likely bug in static analysis, apparently malformed overload set not rejected for
    OwnOperatorAtLibraryTypes..XOR(a:Boolean, b:Boolean):Boolean
     Saw failure, but did not satisfy compile_err_contains; expected
    There are multiple declarations of XOR

    . run ProjectFortress/compiler_tests/CoercionTieCovered (614ms) coercion from V
    Tests run: 10,  Failures: 5,  Errors: 0

Each failed as expected but one: `XXXCoercionTieAmbiguous` failed another way, the program refused by the overloading check, 'Invalid overloading of coerce_K', not compiled. The cause, settled before the fix: the overloading check judges an object's coercions as one overload set, `coerce_K`, and an uncovered pair breaks the Meet Rule. Its key stays 'Ambiguous coercion', the refusal that the type check now reports first; the row's claim, the method named, is read by `javap -c` (below).

R-579's promoted test, at 02:30:03, on the base:

    echo "Expected failure: OneLibraryIntegralNumeral red: its compile refused, 'Ambiguous coercion in call to operator |\_/|: ... QQ->ZZ; RR32->ZZ64.'"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 ProjectFortress/one_library_tests OneLibraryIntegralNumeral.test

        Ambiguous coercion in call to operator |/_\|: of the declarations applicable to an argument of type NaturalNumeral[\1,10,7\] only by coercion, none is more specific than every other: QQ->ZZ; RR32->ZZ64.
        - Integral[\I\]->Boolean is not applicable to an argument of type NaturalNumeral[\1,10,7\].
    Tests run: 2,  Failures: 2,  Errors: 0

The row turned out not to be small, so the promotion was undone before any commit: `XXXOneLibraryIntegralNumeral` stays as it is.

The passing runs, each after its own fix, each through `junit.sh` with ONE_JVM=1 and an echoed expectation (logs `junit-r1136`, `junit-r1145`, `junit-r1144`, `junit-r1142b`, `junit-r1150`, `junit-override2`):

    . compile ProjectFortress/compiler_tests/GenericTieInUnitAmbiguous ProjectFortress/compiler_tests/GenericTieInUnitAmbiguous.fss:13:47-50:
        Ambiguous call to function f1: of the declarations applicable to an argument of type X, none is more specific than every other: T->ZZ32; T->String.
     Saw expected failure
    the return type of [\U\]Box[\U\]->U @ ProjectFortress/compiler_tests/TieErrorOrderA.fss:8:1-29 should be a subtype of the      (OK (64 tests))
        Ambiguous coercion in coercion to K: of the declarations applicable to an argument of type M only by coercion, none is more specific than every other: S->K; T->K.      (OK (125 tests))
        There are multiple declarations of pick with the same parameter type: ZZ32      (OK (191 tests))
        There are multiple declarations of XOR with the same parameter type: (Boolean, Boolean)      (OK (1 test))
    . compile ProjectFortress/compiler_tests/XXXOverrideOverStaticParameterCompiled com.sun.fortress.exceptions.CompilerError:
     OK Saw expected exception      (OK (28 tests))

The last run of every test after the last change of code is ant testQuick on d8df33331 (below), whose lines for them:

    [junit]  compile ProjectFortress/compiler_tests/GenericTieInUnitAmbiguous  Saw expected failure
    [junit]  compile ProjectFortress/compiler_tests/TieErrorOrderA  Saw expected failure
    [junit]  compile ProjectFortress/compiler_tests/CoercionTieAmbiguous  Saw expected failure
    [junit]  run ProjectFortress/compiler_tests/CoercionTieCovered (428ms) Passed
    [junit]  compile ProjectFortress/compiler_tests/OnDemandImportsDuplicate  Saw expected failure
    [junit]  compile ProjectFortress/compiler_tests/OwnOperatorAtLibraryTypes  Saw expected failure
    [junit]  compile ProjectFortress/compiler_tests/XXXOverrideOverStaticParameterCompiled  OK Saw expected exception

`XXXGenericTieImportedAmbiguous`, the api form, was 'Saw expected failure' before (the base run above) and after (`junit-r1136` to `junit-override2`, and testQuick: `compile ProjectFortress/compiler_tests/GenericTieImportedAmbiguous  Saw expected failure`).

## Tests that pin an overloading refusal

`grep -l 'Invalid overloading' ProjectFortress/compiler_tests/*.test` lists 36; run on f525b98dc beside the new test (`junit-r1136`, Tests run: 38, Failures: 3), three changed message, each a revival test whose program called the tie that its set leaves:

- `XXXDottedMethodMeetBothBodies.test`, key 'Invalid overloading of m in', after: 'Ambiguous method invocation C.m: of the declarations applicable to an argument of type NaturalNumeral[\1,10,0\], none is more specific than every other: Number->ZZ32; Number->ZZ32.'
- `XXXGenericBoundsNoMeet.test`, key 'Invalid overloading of sort', after: 'Ambiguous call to function sort: ... ListI[\P\]->SortedListI[\P\]; ListI[\P\]->SortedListI[\P\].'
- `XXXGenericPairFreeArgument.test`, key 'Invalid overloading of o in component XXXGenericPairFreeArgument', after: 'Ambiguous call to function o: ... (P[\T\], Box[\T\])->String; (Q[\U\], Box[\T\])->String.'

Each test's comment says it checks the set's refusal, so each keeps its key and loses the tied call: `DottedMethodMeetBothBodies.fss:15` `println(C.m(0))` became `println("ran")`; `GenericBoundsNoMeet.fss:16` `println(sort(ListI[\C\]))` was removed beside its `println("ran")`; `XXXGenericPairFreeArgument.fss:15` `println(o(Mixed, Box[\ZZ32\]))` became `println("ran")`. Run again on f525b98dc with the tests that pin 'multiple declarations', 'should be a subtype of the' or 'Overload violation': OK (27 tests). No team test's message changed.

## Where the fix belongs, and the precedent search

The section names the three sites: call resolution in `Functionals.scala`, coercions in `CoercionOracle.scala`, the overload sets in `OverloadingChecker.checkOverloading`. The map places them in the type check, `STypeChecker.typeCheck`, and the overloading rules that `StaticChecker` runs after it on the component (`explorations/coordinator/map/modules-and-phases.md:357`, B.6); B.7 is the rewrite and dispatch after the checker, which the rung does not touch. The implicit import is read in `checkOverloading` itself, from `WellKnownNames.defaultLibrary` by the rule of `TopLevelEnv.java:946-982`, not by editing the disambiguator. The precedents: the call's own ambiguity error and its place order (f525b98dc and 3de78a011 reuse them); the by-name import loop (`OverloadingChecker.scala:373-401`), of which the on-demand loop is the third sibling, the declared-name loop at `:316-371` already reading on-demand imports; the No Duplicates message of the pair loop (`:536-541`), which the library check reuses; `providedAndOverridden`'s override test (`STypesUtil.scala:1710-1718`), whose condition the tie's override clause follows. Of the precedent `da5f70777` (rung K of climb batch 36, the order of places), the file's other sites that kept a head by place: `sorted.headOption` in the head's one remaining clause (P-60's tie, no declaration, duplicates), and `top.headOption` in `callType`, now reached only by a tie the rules leave: two sites, both kept by the section's fork K1.

## What the specification settles

The static error for a call with no statically most applicable declaration (`advanced/overloading.tex:67-69`), P-60's covered tie as its one exception (`:79-92`); the overload set of a component as its own and imported declarations, on demand included (`basic/components/source-code.tex:257-259`), and the core apis as implicitly imported (`:306`); the No Duplicates Rule (`advanced/overloading.tex:548-549`); an override in a subtype keeps the type from inheriting the overridden declaration (`basic/traits.tex`, "Method Declarations"). It does not settle which coercion method the compiled code names for a covered tie; the run-time dispatch makes the body the same.

## Old against new

`explorations/compile-ladder/climb-batch-36/probes/tie-rule/CoCovA.fss`, copied to the scratch folder, compiled 15 times on each code under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, `1` and `5` (five each), the coercion read from `javap -c -p CoCovA.class`, the method `run`:

    old run 1 hashCode=1: coerce_K:(LCoCovA$T;)      (old: T 8 times, S 7 times)
    old run 4 hashCode=1: coerce_K:(LCoCovA$S;)
          5 new hashCode=0: coerce_K:(LCoCovA$S;)
          5 new hashCode=1: coerce_K:(LCoCovA$S;)
          5 new hashCode=5: coerce_K:(LCoCovA$S;)

Both print 'coercion from V' (`fortress run CoCovA`, rc 0, on each).

## Whole suites, the stages and the checker's time

- ant testQuick on d8df33331: `Tests run: 86, Failures: 0`, `Tests run: 263, Failures: 0`, `Tests run: 1902, Failures: 0`, `BUILD SUCCESSFUL`, `Total time: 12 minutes 17 seconds`. Its run on 2036c734d failed the one test above (`Tests run: 1902, Failures: 1`), which d8df33331 repairs.
- ant testOneLibrary on d8df33331: `Tests run: 69, Failures: 0, Errors: 0`, `BUILD SUCCESSFUL`, `Total time: 6 minutes 51 seconds`.
- The count stage (`explorations/coordinator/tools/checker-count/run.sh`), timed on the base build before the edit and on d8df33331, one run each, 4 CPUs, Intel Xeon @ 2.10GHz, OpenJDK 25.0.4.1, FORTRESS_THREADS=1: base 87.7 s (load 0.05 at start), d8df33331 96.1 s (load 5.70 at start; on 2036c734d, 100.0 s at load 1.58). The tables are equal (`diff` prints nothing), and equal to the last gate's `explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt`: `#total 0`, `#locations 0`, `#crash none`. The `run.txt` files are equal after each tree's path is replaced by `TREE`.
- The second pass: a JFR profile of the count stage's checker on d8df33331 (8,169 samples) shows the rung's sites under 1% of samples (`CoercionOracle.checkCoercionTrait` 30, the overloading check's closures under 15 each, `callType` 1) and the time in the generated `Walker` (`walkCases7` 538 self samples, `walkCases5` 288, `walkCases3` 264, `walkCases4` 263, `List.prependedAll` 262). No gain for the rung's code, so no second pass changed code, and no `pass` run was made; the `change` results above stand for it.
- The distance stage on d8df33331 against `explorations/compile-ladder/climb-batch-37b/gate/distance.txt`: `explorations/coordinator/tools/distance/compare.sh` prints `DISTANCE SAME   0`; the tables differ only in the `#seconds` and `#machine` lines; `dist-post/errors.tsv` holds no row and the per-site list `explorations/compile-ladder/gate/distance-sites.tsv` none, so no site moved.
- The interpreter's suite on the compiled path: no list of candidates was written, since no fix of the rung makes a program pass that the base refuses (R-1136, R-1142, R-1150 and the coercion refusal only refuse; R-1144 changes the method named; R-1145 changes which error a pair that breaks the Return Type Rule reports), and `programs.tsv` gives a program's phase, not its message. As a check against new refusals, the 29 programs of `explorations/compile-ladder/gate/suite-compiled.tsv` that declare two generic declarations of one name were run by `explorations/coordinator/tools/suite-compiled/run.sh <list> -`: on 2036c734d `LISTED 29 PASS 29 FAIL 0 LEAVES 0 GONE 0`; on d8df33331 `LISTED 29 PASS 29 FAIL 0 LEAVES 0 GONE 0`. No line of `suite-compiled.tsv` changes.

## Grep for competing declarations

The new test components, `GenericTieInUnitAmbiguous`, `TieErrorOrderA`, `TieErrorOrderB`, `CoercionTieAmbiguous`, `CoercionTieCovered`, `OnDemandImportsDuplicate` with its apis `OnDemandImportsDuplicateA` and `OnDemandImportsDuplicateZ`, and `OwnOperatorAtLibraryTypes`, are named nowhere else in `ProjectFortress/tests`, `test_library`, the compiled test folders or `ProjectFortress/src/com/sun/fortress/`. The new members `implicitLibrary`, `checkDuplicatesBesideLibrary`, `decideByOverride`, `selfDeclaration`, `distinctOf` occur only at their declarations and uses; `decide`, `inherits`, `overrides` are local to `typedApplicationOfChecked`, `place` to `checkCoercionTrait`.

## A component's own declaration at a library declaration's types

Every top-level declaration of the tests, the demos and microGPT's components (`explorations/run-c4/src/*.fss`, `explorations/apl/mg/*.fss`) was matched by name and parameter types against the declarations of the one library's apis (`Library/FortressLibrary.fsi`, `LibraryBuiltin/FortressBuiltin.fsi`, `AnyType.fsi`) and the prelude's, functional methods with `self` at their trait: 20 matches, none in microGPT. Of them, `compiler_tests/OwnOperatorAtLibraryTypes.fss` is the rung's test; `compiler_tests/Compiled12.coerceInt64.fss`, `Compiled17ee.fss` (`ignore`, `assert`, `deny`), `Compiled18.fss` (`opr :`, `opr AND`), `Compiled190.fss` and `other_compiler_tests/Gen0.fss`, `Throws.fss` (`ignore(_: Any)`) are named by no `.test` file; `compiler_tests/patternMatching1.fss` (`opr MAX(x: ZZ32, y: ZZ32)`) is run only by `disambiguate` (`AfterDisambiguate.test`); the walk demos `BirdCount1m` to `BirdCount1p` (`reverse(sequence: String)`) the checker already refuses, at `Library/File.fsi:84` (R-1172, `fortress typecheck` under the one library, 'For characters, the return type of File.FileReadStream->Generator[\Char\] ... should be a subtype of the'); `demos/trips.fss`'s `even(x: ZZ32)` matches only the prelude's `ZZ32` method, and the checker refuses it already ('Missing parameter type for trips'). No gated test's verdict changes, and microGPT meets no new refusal by this check.

## Sentences of the specification made false

None. `grep -rn '~1136\|~1145\|~1144\|~1142\|~1150\|~579\b' Specification --include=*.tex` prints nothing. `grep -n -i 'first by place\|order of their places\|identity hash' Specification/appendices/changes.tex` prints `:4575`, a past state ('The compiled type checker then kept the first of the two in an order that followed the Java virtual machine's identity hashes'), which stays true. Appendix I's No Duplicates passage (`Specification/appendices/changes.tex:3174-3195`) says what the checker refuses within a set and stays true.

## Points to report

- Each row's fix, at d8df33331: R-1136, `Functionals.scala`, `typedApplicationOfChecked`'s `resolved` head (`:1260-1286`) and `inherits`, `overrides`, `selfDeclaration`, `decideByOverride` (`:1037-1092`); R-1145, `Functionals.scala` `distinctOf`, `decide`, `callType` (`:1017-1034`, `:1094-1103`); R-1144, `CoercionOracle.checkCoercionTrait` (`:349-409`) and the constructor (`:40-43`), with `STypeChecker.scala:159`; R-1142, `OverloadingChecker.checkOverloading` (`:403-427`); R-1150, `OverloadingChecker.implicitLibrary` and `checkDuplicatesBesideLibrary` (`:274-301`) and their call (`:320`).
- Each test failing on the base and passing after: above. Renamed: `compiler_tests/GenericTieInUnitFirstByPlace.fss` and `.test` to `GenericTieInUnitAmbiguous.fss` and `XXXGenericTieInUnitAmbiguous.test`, a run test that pinned the first by place become the refusal's test; its line `assert(f1(Ao) + f12(Ao), 13, "the declarations at A run on an A")` goes with the run, the program no longer compiling. No expected failure was promoted: R-579's was undone.
- A row not small: R-579, its whole new line in `record.md`.
- Lines of tests whose pinned behaviour changed: the three above (`DottedMethodMeetBothBodies.fss:15`, `GenericBoundsNoMeet.fss:16`, `XXXGenericPairFreeArgument.fss:15`) and `GenericTieInUnitFirstByPlace`'s assertion. No line of the library or of a team test is newly refused.
- The stages and the timing: above.
- Sentences of the specification made false: none.
- Open rows that cite an edited file, beyond the section's: `Functionals.scala`: R-470, R-506, R-507, R-705, R-756, R-764, R-805, R-1007, R-1012, R-1015, R-400, R-446, R-1009, R-1143, R-1257, R-1017, R-1008, R-480, R-482, R-1085; `CoercionOracle.scala`: R-1131; `OverloadingChecker.scala`: R-817, R-835, R-1073, R-545, R-570, R-813, R-814, R-894, R-1094, R-1097, R-1107, R-1108, R-1096; `STypeChecker.scala`: R-392. Each stays: fork X3 has a rung fix no row beyond its section's, and the batch gives R-570, R-1097, R-1108 to rung O and R-1143, R-1257 to rung D; R-545 and R-894 are CONTESTED.
- Files beyond those named: `STypeChecker.scala:159`, where the coercion oracle is made, and the three revival tests' programs above.

## Decisions

1. R-1136: the clause `top.forall(ofThisUnit)` taken out, the other three kept (fork K1, P-181's way 1a). Not taken: typing the tie by the intersection (1b) and refusing excluding bounds at the header (1c), which P-181 did not choose.
2. The three tests that pinned the overloading check's refusal of a set beside a tied call keep their keys and lose the call: each test's comment says it checks the set. Not taken: re-keying each to the call's 'Ambiguous call', which would leave the set's refusal unchecked for those shapes; leaving the test red.
3. The override clause (d8df33331), placed after every other clause of the head so that no call that resolved before resolves otherwise. Not taken: reporting R-1136 as not small and keeping the branch, which keeps the order deciding; putting the override into `decide`, which would change the head and the type of a non-generic override tie that P-60's `tieType` now types by the intersection; filtering overridden declarations at applicability, which reaches past the call's resolution.
4. R-1145: `callType` reads the same `decide` as the resolution, then P-60's tie, then the override clause, then the first by place. Not taken: a fix in `checkOverloading`'s pair loop, since DecA's missing error came from the type check's earlier error, which stops the checker.
5. R-1144: the cover read by `OverloadingOracle.coversOverlap` over every coercion into the type, and the refusal signalled through the checker's error log, which the oracle now holds. Not taken: trusting the overloading check for a non-generic tie, as `tieType` does for calls, which leaves a tie at a type with no value unrefused; answering "no coercion", which reports 'not applicable'; naming the covering coercion `coerce(v: V)`, which no `M` argument fits statically. The covered tie names the first by place, P-181's one exception.
6. R-1144's tests: `XXXCoercionTieAmbiguous` kept with the new refusal as its key, though the base refuses the program another way; the row closes with `--test none` and the `javap` note, as the section asks when the base refuses the program.
7. R-1142: only names that two or more apis bring on demand alone are checked, each api once, grouped by the name's node. Not taken: checking every on-demand name, which checks each api's own set again in every importer and reports an api's errors there.
8. R-1150: the library's declarations judged by the No Duplicates Rule only, against the unit's own. Not taken: adding them to the unit's whole set, which applies the Meet and Return Type Rules against the library's operators, R-918's and P-160's case, a row beyond the section, and checks the library's largest sets pairwise in every unit that declares one of their names; the 'Overload violation' rule for a top-level declaration beside a library functional method, which under the prelude, where `XOR` is `Boolean`'s functional method, would not give the section's key.
9. R-1150's implicit apis: `WellKnownNames.defaultLibrary` less the apis that an import names, that the unit exports, and the unit itself, as `TopLevelEnv.java:946-982` reads them. Not taken: editing the disambiguator to hand the checker its set, a shared phase.
10. R-579: reported not small. Not taken: the cure in `checkApplicable`, outside `numeralTie`, whose reach is every numeral at a generic trait's `self`.
11. The base build ran only the timed count stage, which the section asks; the stages' before is the last gate's tables.
12. No second pass changed code: the profile shows no gain in the rung's code.

## Defects and their homes

- R-1136, R-1145, R-1142, R-1150: home 1, repaired, each with its test above.
- R-1144: home 1, repaired; no gated test can observe the method named, so the row closes with `--test none` and the `javap` note; `XXXCoercionTieAmbiguous` and `CoercionTieCovered` gate the refusal and the run.
- R-579: home 2 stays, `one_library_tests/XXXOneLibraryIntegralNumeral.test`, unchanged; the row's whole new line in `record.md`. The cause measured: `checkApplicable` infers a functional method's lifted static parameters from the numeral's own type at `self` (`Functionals.scala:157-160`), before any reading at its default; a probe copy of `Functionals.scala` that, where that inference fails, reads the numerals at their default (`defaultNumeral`) and infers again let `fortress typecheck` of the reproducer's program pass (rc 0, no output), compiled with scalac into a scratch folder ahead of the build, not committed. Its run and the suites with it were not measured.
- The library's declarations beside a unit's own under the Meet and Return Type Rules: R-918, home 3, open; its note in `record.md`.
- Read in the code, no run shows it: `checkCoercionTrait` signals an uncovered tie when a coercion is built with an argument, also while a call's candidate is checked by coercion, so a candidate that the call then does not choose could leave the error; only a tie at a type with no value, or in a set that the overloading check refuses, reaches it (`CoercionOracle.scala:405-408`).

## Commands worked out

- The hash modes of the old and the new code: `JAVA_FLAGS="-Xmx4g -Xss64m -XX:+UnlockExperimentalVMOptions -XX:hashCode=$h"`, then `old-fortress.sh ... compile CoCovA.fss` or `FORTRESS_CACHES=<copy> bin/fortress compile CoCovA.fss`, then `unzip` the jar's `CoCovA.class` and `javap -c -p`.
- The profile: the count stage's java line with `-XX:StartFlightRecording=filename=<f>,settings=profile`, then `jfr print --events jdk.ExecutionSample`.

## For FACTS, and the rules for the skills

The FACTS hand-over and the sentences of F-408 that the change makes false are in `record.md`. For the skills: `compiler.md`, "The checker's gaps", "Imports:", may add that two on-demand imports of one signature and a component's own declaration at a library declaration's parameter types are refused as duplicates.
