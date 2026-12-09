# Climb batch 39, rung G: the code generator's generic methods and inherited bridges

<!-- Rung G of climb batch 39 (run 1): R-1169, R-643, R-1170, R-1234 fixed in the code generator, R-1140 and R-1281 fixed after them, R-1280 traced and left open. -->

- problem: the compiled ladder's rungs 10, 11 and 14, its V05 to V11, and its rung 7 behind the load wall, each stopped at one of R-1169, R-643, R-1170 and R-1234 on the base (`explorations/compile-ladder/plan-38/probes/ladder.md:46`, `:48`, `:52`, `:69`, `:42`)
- spec: `Specification/basic/traits.tex:583-592` (a trait inherits its supertraits' method declarations and provides them, whatever the order of its `extends` clause); `Specification/basic/expressions/reductions.tex:114-115` and `:146-150` (`SUM a` is `SUM [x <- a] x`)
- precedent: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1889-1910` (dumpOverloadedMethodChaining's shadowed and generic narrowing branches, the bridges that a trait's class writes for its own declarations), `:3303` (generateGenericMethod names a finder from the declaration with its trait's own static parameters), `:8588-8589` (evalArg pushes nothing for `()`)
- deviation: the bridges of a supertrait that a class does not extend are written in that class by a new pass, laterSupertraitBridges (`CodeGen.java:1331-1379`), not inherited from the supertrait's class, since a JVM class extends one class; a call's finder name is looked up among the receiver's declarations (genericMethodFinderName, `:3375-3397`) and falls back to the schema's name where none gives it; no spelling of the specification is affected
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` (in the 2012 tree, `a874948ac`)

## Two launches

Two launches worked this rung. The first made the five commits from `fca32b6036` to `19f8d97a12` (R-1169, R-643, R-1170, R-1234, R-1140) and the edit of R-1281, and was stopped at 00:25 UTC by a restart of the machine (`uptime` at 00:29: "up 3 min") while its run of R-1281's tests was in its one-library half. The second launch, this one, read that launch's transcript and logs, took its commits as they are, re-ran only the cut half of R-1281's run (`fix-1281-one`), committed R-1281 (`f87befa433`), ran R-1280's program once more, the ladder, the suite candidates and `ant testQuick`, which found two of the team's tests turned red by the first launch's R-1140 form, repaired it (`deddc90f83`), recorded a defect that the suite candidates met (NEW-G-1, `c19643307c`), ran the whole tracks and the ladder again on the final code, and wrote this report. Every failing run on the base below is the first launch's, made before its first build of an edit (its build `build-1169` started at 23:14 UTC; the base runs at 23:10 to 23:12 UTC on `d503b733f2` with `git diff --quiet HEAD -- ProjectFortress/src` printing "no code edit").

## What changed and why

All in `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, by fork G1 (`explorations/coordinator/CLIMB-BATCH-39.md`, "Forks the batch takes", item 4).

1. **R-1169** (`fca32b6036`), forOpExpr (`:6246-6267`). `BIG OPLUS[\T\]()` is an `OpExpr` whose one argument is `()`. forOpExpr evaluated its operands through evaluateSubExprsAppropriately, which visits the `VoidLiteralExpr` and pushes `FVoid`; the callee takes no parameter, so the `FVoid` stayed under the result, and the enclosing call's `invokeinterface apply` found it as its receiver: 'IncompatibleClassChangeError ... FVoid does not implement ... Arrow'. Such an operand (one argument `()` at a void domain) now goes through evalArg, which pushes nothing for `()` (`:8588-8589`), as the tuple-operand case already did. The library's `SUM a` and `BIG MAX a` (`Library/FortressLibrary.fss:3724-3725`, `:3756-3757`) are this shape.
2. **R-643** (`326dbf9240`), the generic branch of forMethodInvocation (`:8016-8017`) and the new genericMethodFinderName (`:3375-3397`). The call named the finder from the checker's overloading schema, which writes the declaration's types at the receiver's instance of the declaring trait where the receiver is a trait's `self`: `H` for `E` where `Twice[\H\] extends Gen[\H\]` calls `Gen[\E\]`'s `mp[\G\]`, and `T` and `0` for `T` and `b0` where `Vector[\T,s0\]` calls `Array1[\T,b0,s0\]`'s `ivmap`. generateGenericMethod names the finder from the declaration with its trait's own static parameters (`:3303`), so the names differed: 'NoSuchMethodError'. The call now finds, among the receiver type's methods of the name and static-parameter count, the declaration whose own finder name equals the schema's name, or whose types at the receiver's instance (allMethods' replacer), its own static parameters at their bounds, give the schema's name, and calls the finder by the declaration's name. Where none matches, the schema's name stands, as before.
3. **R-1170** (`ff29de42bc`), dumpMethodChaining (`:1121-1129`), the new laterSupertraitBridges (`:1331-1379`), parameterTypesAtInstance (`:1381-1410`) and genericNarrowingFinder (`:1417-1431`, extracted from dumpOverloadedMethodChaining, which now calls it at `:1907`). A trait's or object's class extends the class of its first supertrait only (forTraitDecl) and forwards the declared methods of the others (dumpMethodChaining), but not their bridges: `Vector`'s class, which extends `AnyVector`'s, lacked the finders of `map` and `ivmap` at `Array`'s schema that `Array1`'s class holds, so `a.map[\RR64\](f)` for `a: Array[\RR64,ZZ32\]` holding a vector died, 'AbstractMethodError'. laterSupertraitBridges, run in each class but a payload object's, writes for each dotted method `d` that the type inherits the bridge that the class of `d`'s lowest narrowing holds: where the declarations of the type and its supertraits below `d`'s trait with `d`'s name and, at the type's instance, `d`'s parameter types (compared as descriptors, own static parameters named by place) have one lowest type, `m`, and `m` is not reached through the first supertrait, the generic narrowing finder from `d`'s schema to `m`'s.
4. **R-1234** (`1abb1f2165`), laterSupertraitBridges. The same pass writes the tuple-joining bridge where `d` takes at the type's instance as one value the tuple whose elements `m` takes (joinsTupleElements, `:1006-1017`): `Array2`'s class holds `offset` and `toIndex` at the boxed pair, and `Matrix`'s, which extends `AnyMatrix`'s, did not, so `Array`'s `opr[i:I]:=` died on a matrix, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)'.
5. **R-1140** (`19f8d97a12`), laterSupertraitBridges, run once after R-1170's fix and repaired in the same pass. dumpOverloadedMethodChaining bridges the declarations that a type inherits as its supertraits provide them (`toConsider`), so not one that a declaration of a type between replaces: `ReadableArray`'s class, which extends `HasRank`'s and not `Indexed`'s, and `ImmutableArray1`'s, held no finder of `map` at `Generator`'s schema, which `Indexed`'s `map` replaces, and `assert`'s `BIG ||` over its varargs (`Library/FortressLibrary.fss:320`) died on `PrimImmutableArray`, 'AbstractMethodError'. The pass now also writes the bridge where the lowest declaration is the type's own; a bridge that the type's own pass wrote first stands (CodeGenClassWriter's bridges keep the first method of a name and descriptor).
6. **R-1281** (`f87befa433`), overrideBridges (`:1287-1311`), run once after R-1234's fix and repaired in its own site. The bridge from an overridden declaration to an override reached through a supertrait not the first named the override at the overridden declaration's instance: for `object Wx extends { X, W[\ZZ32\] }`, `W[\U\]`'s `override k(x: Number): W[\U\]` was named at `S[\T\]`'s instance, and `s.k(n)` died, 'NoSuchMethodError ... Wx.k(fortress.CompilerBuiltin$Number)'. The bridge now names the override at its own instance in the type, from allMethods, as the forwarder that the class writes for the override's body names it.
7. **The bounds repair** (`deddc90f83`), parameterTypesAtInstance (`:1381-1410`). The first form of laterSupertraitBridges compared two generic declarations by their parameter types with their own static parameters named by place, so in the team's `other_compiler_tests/GenMet5` and `GenMet6` trait `b`'s `m[\T extends String\](x: T)` read as replacing its supertrait `a`'s `m[\T extends Object\](x: T)`, and R-1140's case wrote in `b`'s class a finder from `a`'s `m` to `b`'s: `o.m[\ZZ32\](3)` printed `b 3`. The comparison now appends each static parameter's bounds, `Any` left out, since declarations whose static parameters have other bounds overload each other (P-45).

R-1280, run once after R-1234's fix and again on the final code of R-1281, still dies; it is not small (below, "R-1280").

## The failing runs and the passing runs

The first launch's failing runs on the base, each echoed first (its transcript, `rung:G` of this run's workflow):

    Expected failure: NullaryBigOperatorArgument.test's run fails, IncompatibleClassChangeError (FVoid does not implement the Arrow interface); InheritedGenericMethodCalledByName.test's run fails, NoSuchMethodError on Twice's mp finder (its Link test passes); GenericNarrowThroughLaterSupertrait.test's run fails, AbstractMethodError on O's m finder; TupleBridgeThroughLaterSupertrait.test's run fails, AbstractMethodError on O's off(Tuple⟦FZZ32,FZZ32⟧)

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-g ProjectFortress/compiler_tests NullaryBigOperatorArgument.test InheritedGenericMethodCalledByNameLink.test InheritedGenericMethodCalledByName.test GenericNarrowThroughLaterSupertrait.test TupleBridgeThroughLaterSupertrait.test`, 2026-12-08T23:10:06Z, on `d503b733f2`:

    Caused by: java.lang.IncompatibleClassChangeError: Class com.sun.fortress.compiler.runtimeValues.FVoid does not implement the requested interface \=Arrow?Tuple?NullaryBigOperatorArgument\%Red?...
    Caused by: java.lang.NoSuchMethodError: 'java.lang.Object InheritedGenericMethodCalledByName$\=Twice?...FZZ32?.\=mp??Arrow?Arrow?H,fortress\|CompilerBuiltin\%Object?,...
    Caused by: java.lang.AbstractMethodError: Receiver class GenericNarrowThroughLaterSupertrait$O does not define or inherit an implementation of the resolved method 'abstract java.lang.Object \=m??Arrow?Arrow?...
    Caused by: java.lang.AbstractMethodError: Receiver class TupleBridgeThroughLaterSupertrait$O does not define or inherit an implementation of the resolved method 'abstract \=Tuple?...FZZ32,...
    Tests run: 9,  Failures: 4,  Errors: 0

    Expected failure: OneLibraryRunReductionOverArray.test's run fails, IncompatibleClassChangeError (FVoid does not implement the Arrow interface); OneLibraryRunVectorSum.test's run fails, NoSuchMethodError on Vector's ivmap finder; OneLibraryRunArrayMapThroughArray.test's run fails, AbstractMethodError, __DefaultVector has no map at Array's schema; OneLibraryRunRangeEvery.test (R-1280's candidate) fails, AbstractMethodError on LeftRange2D's every(Tuple⟦ZZ32,ZZ32⟧)

`FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-g1 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunReductionOverArray.test OneLibraryRunVectorSum.test OneLibraryRunArrayMapThroughArray.test OneLibraryRunRangeEvery.test`, 2026-12-08T23:10:41Z, on `d503b733f2`:

    Caused by: java.lang.IncompatibleClassChangeError: Class com.sun.fortress.compiler.runtimeValues.FVoid does not implement the requested interface \=Arrow?Tuple?fortress\|FortressLibrary\%BigOperator?...
    Caused by: java.lang.NoSuchMethodError: 'java.lang.Object fortress.FortressLibrary$\=Vector?...FRR64,4?.\=ivmap??Arrow?Arrow?Tuple?...FZZ32,T?,...
    Caused by: java.lang.AbstractMethodError: Receiver class fortress.FortressLibrary$\=__DefaultVector?...FRR64,4? does not define or inherit an implementation of the resolved method 'abstract java.lan...
    Caused by: java.lang.AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$\=BoundedRange?Tuple?...
    Tests run: 22,  Failures: 4,  Errors: 0

    Expected failure: the plain-named candidates of R-1281 and R-1140, on the base: OverrideBridgeInheritedTarget.test's run fails, NoSuchMethodError on Wx's k(Number); OneLibraryRunAssertMessage.test's run fails, AbstractMethodError, PrimImmutableArray has no map at Generator's schema

`ONE_JVM=1 .../junit.sh base-cand tmp/rung-compiled-generic-bridges/cand-compiler OverrideBridgeInheritedTarget.test; FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base-cand1 tmp/rung-compiled-generic-bridges/cand-one OneLibraryRunAssertMessage.test`, 2026-12-08T23:11:50Z and 23:12:00Z, on `d503b733f2`:

    Caused by: java.lang.NoSuchMethodError: 'OverrideBridgeInheritedTarget$W?U? OverrideBridgeInheritedTarget$Wx.k(fortress.CompilerBuiltin$Number)'
    Tests run: 2,  Failures: 1,  Errors: 0
    Caused by: java.lang.AbstractMethodError: Receiver class NativeArray$\=PrimImmutableArray?fortress\|AnyType\%Any,1? does not define or inherit an implementation of the resolved method 'abstract java.lang.Object \=map??Arrow?Arrow?fortress\|...
    Tests run: 2,  Failures: 1,  Errors: 0

The passing runs, on `f87befa433`'s code (built 2026-12-09 00:22:44 UTC), after R-1281's fix:

`ant compileAll && tmp/rung-compiled-generic-bridges/liborder.sh && ONE_JVM=1 .../junit.sh fix-1281 ProjectFortress/compiler_tests OverrideBridgeInheritedTargetLink.test OverrideBridgeInheritedTarget.test ...`, 2026-12-09T00:23:34Z, and `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh fix-1281-one ProjectFortress/one_library_tests OneLibraryComponents.test ... OneLibraryRunRangeEvery.test`, 2026-12-09T00:29:51Z (the half that the restart cut, run again): all the rung's tests pass ('OK (15 tests)'; 'Tests run: 25, Failures: 1', the one failure R-1280's candidate, run once as the brief asks and not committed).

`ant testQuick` on that code then turned two of the team's tests red, `other_compiler_tests/GenMet5` and `GenMet6` (`GenMet567.test`), which printed `b 3` for `a 3` (Decisions, item 5): `ant testQuick`, 2026-12-09 00:49 to 01:00 UTC, printed 'Tests run: 263, Failures: 2' in the othercompiler track, 'Tests run: 2002, Failures: 0' in the compiler track, 'Tests run: 86, Failures: 0' in the library track, 'BUILD FAILED'. The repair, `deddc90f83`, is the last change of code. The passing runs after it, built 2026-12-09 01:01 UTC (`fix-bounds.txt`, 'BUILD SUCCESSFUL'):

    Expected after the bounds repair (built in fix-bounds.txt): other_compiler_tests/GenMet567.test (GenMet5 and GenMet6 red in testQuick on f87befa433, 'b 3' for 'a 3') passes; the rung's compiler and one-library tests still pass

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix-bounds ProjectFortress/other_compiler_tests GenMet567.test`, 2026-12-09T01:02:38Z:

    . run ProjectFortress/other_compiler_tests/GenMet5 (740ms) b cat
    a 3
    OK (9 tests)

`ONE_JVM=1 .../junit.sh fix-bounds-c ProjectFortress/compiler_tests OverrideBridgeInheritedTargetLink.test OverrideBridgeInheritedTarget.test OverrideBridgesCompiledLink.test OverrideBridgesCompiled.test TupleBridgeThroughLaterSupertrait.test GenericNarrowThroughLaterSupertrait.test InheritedGenericMethodCalledByNameLink.test InheritedGenericMethodCalledByName.test NullaryBigOperatorArgument.test`, 2026-12-09T01:02:45Z:

    . run ProjectFortress/compiler_tests/OverrideBridgeInheritedTarget (449ms) PASS
    . run ProjectFortress/compiler_tests/TupleBridgeThroughLaterSupertrait (537ms) PASS
    . run ProjectFortress/compiler_tests/GenericNarrowThroughLaterSupertrait (619ms) PASS
    . run ProjectFortress/compiler_tests/InheritedGenericMethodCalledByName (814ms) PASS
    . run ProjectFortress/compiler_tests/NullaryBigOperatorArgument (590ms) PASS
    OK (15 tests)

    Expected failure: XXXOneLibraryRunStringIndicesThroughIndexed.test (new, the first XXX test of the rung) reports Saw expected failure: its run prints REACHED, then dies AbstractMethodError, FlatString's indices at Indexed's Generator descriptor; OneLibraryRunStringIndicesThroughIndexedLink.test passes

`FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh fix-bounds-one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunArrayMapThroughArray.test OneLibraryRunVectorSum.test OneLibraryRunReductionOverArray.test OneLibraryRunAssertMessageLink.test OneLibraryRunAssertMessage.test OneLibraryRunStringIndicesThroughIndexedLink.test XXXOneLibraryRunStringIndicesThroughIndexed.test`, 2026-12-09T01:02:57Z:

    . run ProjectFortress/one_library_tests/OneLibraryRunArrayMapThroughArray (1453ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunVectorSum (1597ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunReductionOverArray (2145ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunAssertMessage (2209ms) PASS
    Saw expected failure (Exit code != 0)
    OK (25 tests)

The new expected failure, shown red on a deliberate fix: with its `for i <- seq(ix.indices) ...` line replaced by `n := 6` for one run, then restored (`cmp` with the saved copy), `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh xxx-red ProjectFortress/one_library_tests OneLibraryRunStringIndicesThroughIndexedLink.test XXXOneLibraryRunStringIndicesThroughIndexed.test`, 2026-12-09T01:07:31Z:

    . run ProjectFortress/one_library_tests/XXXOneLibraryRunStringIndicesThroughIndexed (1185ms) REACHED
    Did not see expected failure
    Tests run: 2,  Failures: 1,  Errors: 0

## Where the fix belongs, and the precedent search

The map's row for traits and methods (`explorations/coordinator/map/spec-to-implementation.md`) puts a trait's inherited methods on the compiled path in CodeGen's class pass: forTraitDecl makes a trait's class extend its first supertrait's class (`CodeGen.java:6384` onward), dumpMethodChaining forwards the others' declared methods (`:1093-1225`), dumpOverloadedMethodChaining writes a class's bridges for its own declarations (`:1562-1915`), and narrowingBridges and overrideBridges write the object pass's bridges (`:1447-1486`, `:1287-1311`). The bridges that a later supertrait's class holds belong beside the forwarders of that supertrait's declared methods, in the class that does not inherit them; so the new pass is called from dumpMethodChaining, and writes each bridge with the precedent's own writers (genericNarrowingFinder, generateForwardingFor), so that each bridge it adds is one that the class of the declaring trait already writes for itself.

Precedents and their other sites:
- R-1169: evalArg's `()` (`:8588-8589`), used by forOpExpr's tuple operand. evaluateSubExprsAppropriately has one other caller, forTupleExpr (`:4377`), where `()` is an element and a value: it stays.
- R-643: the finder's own name at generateGenericMethod (`:3303`); the other sites that name a finder from a declaration are `:3354`, `:4103` and `:9500`, each from a declaration, as the fix's lookup does. The call in forMethodInvocation (`:8016-8017`) is the one site that names a finder from a schema.
- R-1170, R-1234, R-1140: dumpOverloadedMethodChaining's generic narrowing branch (`:1897-1908`) and shadowed branch (`:1889-1896`); each writes in the class of the declaring type only. No other site writes a supertrait's bridges in a class below.
- R-1281: overrideBridges' own call (`:1307-1308`); the other `generateForwardingFor` calls that pass one instance for both sides (`:1729`, `:1894`, `:1909`) forward to a declaration of the class's own type, at the type's own static parameters (F-436), so they need no second instance.

Ways that the language and the code generator offer, and the choice, are under "Decisions".

## What the specification settles

`Specification/basic/traits.tex:583-592`: a trait inherits the method declarations of its immediate supertraits, except the overridden and the replaced at the same parameter type, and provides what it declares or inherits; nothing there depends on the order of the `extends` clause, so a call through any supertrait runs the provided declaration, as walk runs each test program here. `reductions.tex:114-115`: `SUM a` is `SUM [x <- a] x`, so the nullary form of R-1169 must give its reduction to the call. `traits.tex:673-681`: an `override` overrides the inherited declarations of the same name at strictly narrower parameter types, so a call at the overridden declaration's signature runs the override, through whichever supertrait the object inherits it (R-1281).

## Programs run old against new

The ladder's programs of this rung's rows, by `explorations/compile-ladder/plan-38/probes/ladder.sh . L10SumArr L11MaxArr L14VecArith V05Times V06DivArr V07DivScalar V08Greater V09Sqrt V10Exp V11Log L07Mat2` on `f87befa433`'s code and again on the final code (`deddc90f83`), with the same verdicts, the verifier on and, after a load failure, off. Before: the ladder note's verdicts on the base build (`explorations/compile-ladder/plan-38/probes/ladder.md`).

| program | before (ladder note) | after (`deddc90f83`) |
|---|---|---|
| L10SumArr | run, IncompatibleClassChangeError, R-1169 (`:46`) | passes, its output equal to walk's |
| L11MaxArr | run, R-1169 (`:48`) | passes |
| L14VecArith | run, NoSuchMethodError on Vector's ivmap, R-643 (`:52`) | passes, `(a+b)[3] = 5.0, (a-b)[3] = 1.0, (0.5 a)[3] = 1.5` |
| V05Times to V11Log | run, at the rank-1 line, AbstractMethodError, `ivmap` or `map` at Array's schema, R-1170 (`:69`) | classload, 'VerifyError: Bad local variable type ... Array2⟦FRR64,0,2,0,3⟧$DefaultTraitMethods.\=_\{_\}(Any) @41: aload_2' (R-1054, rung P's row), at the matrix line; with the verifier off each passes, its output equal to walk's |
| L07Mat2 | classload, R-1054; verifier off, the write died, 'AbstractMethodError ... offset(Tuple⟦FZZ32,FZZ32⟧)' (`:42`; R-1234) | classload, R-1054; verifier off, the write runs and the read `m[1,2]` at line 7 dies, 'NoSuchMethodError: ... Array2⟦FRR64,0,3,0,4⟧.\=_\{_\}(FZZ32, FZZ32)', R-1171, as the brief expected |

Quoted from the output of the command above:

    L10SumArr walk=0 compile=0 run=0 same=yes stage=passes
    L11MaxArr walk=0 compile=0 run=0 same=yes stage=passes
    L14VecArith walk=0 compile=0 run=0 same=yes stage=passes
    V05Times walk=0 compile=0 run=1 same=no stage=classload verifier-off=passes
    L07Mat2 walk=0 compile=0 run=1 same=no stage=classload verifier-off=fails

(V06DivArr, V07DivScalar, V08Greater, V09Sqrt, V10Exp and V11Log print V05Times's line.)

## The rows run once after a sibling's fix

- R-1140, after R-1170's fix: failed (`XXXOneLibraryRunAssertMessage` printed REACHED, then 'AbstractMethodError ... PrimImmutableArray ... map'), and was repaired in the same pass (item 5 above); promoted and closed.
- R-1281, after R-1234's fix: failed ('NoSuchMethodError ... Wx.k(fortress.CompilerBuiltin$Number)', `junit.sh run-1281`, 2026-12-09T00:10:51Z), and its cure was in overrideBridges, its own site; repaired with the pair as its test, promoted, closed.
- R-1280, after R-1234's fix (`junit.sh fix-1234-one`, 2026-12-09T00:02:37Z) on `f87befa433`'s code (`fix-1281-one` above) and on the final code (the suite candidates' run on `deddc90f83`: 'tests/RangeBoundedEveryForward.fss one listed FAIL run exit 1: java.lang.AbstractMethodError'): `tests/RangeBoundedEveryForward.fss` compiled on the one library still dies, 'AbstractMethodError: Receiver class RangeInternals$LeftRange2D does not define or inherit ... BoundedRange⟦Tuple⟦ZZ32,ZZ32⟧⟧ every(Tuple⟦ZZ32,ZZ32⟧)'. Traced: `BoundedRange[\I\]` declares `abstract every(s: I): BoundedRange[\I\]` (`Library/FortressLibrary.fsi:2406`); `LeftRange2D` (`Library/RangeInternals.fss:749-751`) provides it only by `ActualRange2D`'s `every(s_i:ZZ32, s_j:ZZ32): Range2D` (`:266`), of a trait that is not below `BoundedRange` (`ActualRange2D` extends `Range2D`, which extends `Range[\(ZZ32,ZZ32)\]`, `:214`, `:263`) and whose `Range2D` answer is no `BoundedRange`. Every bridge pass bridges an inherited declaration only to one of a type below its own, so none relates them; a bridge with a cast to `BoundedRange` would write a cast that the declared types do not justify, and the other way, a declaration of `every` in `BoundedRange2D` (`:646`) that answers a `BoundedRange2D`, is in the library, rung L's files. `javap -p` of `RangeInternals$LeftRange2D` in the final `caches-one/bytecode_cache/RangeInternals.jar`: `every(FZZ32, FZZ32)` and `every?(FZZ32, FZZ32)` answering `Range2D`, and `every(Tuple⟦FZZ32,FZZ32⟧)` answering `Range⟦...⟧`, none at `BoundedRange`'s. So the row stays open, its line rewritten in `record.md`, and no `OneLibraryRunRangeEvery` test is committed.

## The interpreter's suite on the compiled path

The candidates' list, in the gate list's form, held 42 programs of `ProjectFortress/tests/` that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold, each under both libraries: the 24 that stopped at run on 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`), and 18 over vectors, maps, ranges or reductions that stopped at link there or are newer, among them the rows' own programs `VectorMatrixCastsWalk` (R-643), `NumeralCoercionNumberAtCallWalk` (R-1140) and `RangeBoundedEveryForward` (R-1280). `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-generic-bridges/suite-list.tsv - tmp/rung-compiled-generic-bridges/suite tmp/rung-compiled-generic-bridges/suite-out`, on `f87befa433`'s code (00:36 UTC) and again on the final code (`deddc90f83`, 01:33 UTC), the two `verdicts.tsv` equal in their first four columns:

    LISTED	84	PASS 3	FAIL 81	LEAVES 0	GONE 0
    tests/restTest.fss	one	listed	PASS
    tests/restTest2.fss	one	listed	PASS
    tests/restTest2a.fss	one	listed	PASS

The three are `SUM x` over a varargs parameter, R-1169's form; they join the gate's list under `one` in this rung's commit. The rows' own programs: `VectorMatrixCastsWalk` now stops at the matrices' load wall, 'VerifyError: Bad local variable type ... Array2⟦FZZ32,0,2,0,2⟧$DefaultTraitMethods.\=_\{_\}(Any) @41: aload_2' (R-1054); `RangeBoundedEveryForward` at R-1280; `NumeralCoercionNumberAtCallWalk` runs and fails its own assert, 'FAIL: a ZZ32: 1 =/= a ZZ32: 2; v at tag runs tag(ZZ32), which its conversion reaches, below tag(Number)', under both libraries: its failing assert now reaches its message where R-1140 stopped it, and the failure that the message names is R-1132's (a numeral coercion's number at a call runs the declaration that takes it as a `ZZ`), open, not this rung's. `IndexValuePairsDefault` meets NEW-G-1 (below). Whether the base passes `restTest` and its two siblings under the one library was not run: the record holds only their 2026-11-24 stop at link.

## The whole tracks

On the final code (`deddc90f83`; `c19643307c` adds only tests), each run once:

`ant testQuick`, 2026-12-09 01:08 to 01:22 UTC:

    [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 183.972 sec
    [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 269.255 sec
    [junit] Tests run: 2002, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 862.212 sec
    BUILD SUCCESSFUL

`ant testOneLibrary`, 2026-12-09 01:22 to 01:28 UTC, the new expected failure among its tests:

    [junit] Tests run: 94, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 346.683 sec
    BUILD SUCCESSFUL

## The stages

None: every file that the rung edits in the original tree is `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, the code generator, beside its tests; the brief gives G no stage. STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`; the tests `ProjectFortress/compiler_tests/{NullaryBigOperatorArgument,GenericNarrowThroughLaterSupertrait,TupleBridgeThroughLaterSupertrait,InheritedGenericMethodCalledByName,OverrideBridgeInheritedTarget}.*`, `InheritedGenericMethodCalledByNameLink.test`, `OverrideBridgeInheritedTargetLink.test`, `ProjectFortress/one_library_tests/{OneLibraryRunReductionOverArray,OneLibraryRunVectorSum,OneLibraryRunArrayMapThroughArray,OneLibraryRunAssertMessage,XXXOneLibraryRunStringIndicesThroughIndexed}.*`, `OneLibraryRunAssertMessageLink.test`, `OneLibraryRunStringIndicesThroughIndexedLink.test`; and `explorations/compile-ladder/gate/suite-compiled.tsv`. No file under `Library/` or `ProjectFortress/LibraryBuiltin/`, and none beyond the brief's list.

## Sentences of the specification that the change makes false

None. `grep -rn '~1169\b\|~643\b\|~1170\b\|~1234\b\|~1281\b\|~1140\b\|~1280\b' Specification --include=*.tex` prints nothing (exit 1). The revision note of `Specification/basic/expressions/reductions.tex:26-88` says nothing of a compiled `SUM a` failing, and no `\revision` or `\note` of `traits.tex` speaks of the compiled bridges. The FACTS sentences that the change makes false are quoted in `record.md`, "Sentences of FACTS that the change makes false" (F-436, F-443, F-451).

## Open rows that cite the edited file (P-180, fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` prints 46 rows. Two are this rung's and close (R-1140, R-1281). The other 44 stay, by fork X3 (the rung fixes no row beyond its section's): each lies in another member of the code generator than the ones this section names, or in another rung's file or run: R-1054 is rung P's (`compiler/OverloadSet.java`); R-983, R-1333 and R-1335 are run 2's rung S; R-890 and R-891 (a `try`'s `finally`) fall in run 4's rung E (fork E1); R-406, R-1328 and R-352 are the checker's; R-876 is the runtime's and contested; the rest (R-1255, R-320, R-375, R-448, R-565, R-594, R-1257, R-1310, R-957, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1082, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1300, R-1344, R-1345) are walls of other constructs (object expressions, contracts, local functions, `try`, `typecase`, type assumptions, overrides with static parameters, array literals, top-level variables) that no member of this rung reaches.

## Decisions

Each by fork G1 unless it says otherwise; no decision of the curator covers the members' form beyond it.

1. **R-1169: the nullary operator's `()` goes through evalArg, in forOpExpr only.** Ways not taken: (a) evaluateSubExprsAppropriately skipping every `VoidLiteralExpr`, which would drop `()` where it is a value, as an element in forTupleExpr (`CodeGen.java:4377`); (b) a desugaring of `BIG OP[\T\]()` into a function call in a phase both paths share, wider than the code generator and not this rung's file; (c) popping the `FVoid` after the call, which sits under the callee's result and the enclosing call's arguments. Evidence: evalArg already pushes nothing for `()` (`:8588-8589`), and forOpExpr already routed a tuple operand through it (`:6246-6257`).
2. **R-643: the call's finder is named as the declaration's, found among the receiver's methods (genericMethodFinderName).** Ways not taken: (a) the checker's overloading schema written at the declaring trait's own parameters, which is the checker (rung K's area) and changes every consumer of the schema; (b) generateGenericMethod naming each finder by its instance, which would break every other site that names a finder from a declaration (`:3354`, `:4103`, `:9500`); (c) a forwarding finder at each instance name in the subtrait's class, one per instance that a call can write. Evidence: the probe (`CLIMB-BATCH-39.md`, "The probe: the call names the finder by the subtrait's instance") and the javap names quoted there.
3. **R-1170, R-1234 and R-1140: one pass, laterSupertraitBridges, called from dumpMethodChaining, writes in each class the bridges of the supertraits whose classes it does not extend, with the precedent's writers.** Ways not taken: (a) a class extending every supertrait's class, which the JVM's single inheritance forbids; (b) the bridges as default methods of the supertraits' interfaces, which classfile version 1.6 forbids (the class loader keeps no stack-map frames; the skill's compiler.md, "What the code generator does"); (c) the object pass narrowingBridges widened to generic methods, which reaches objects but not the trait classes that objects extend, nor tuple-joining bridges. Evidence: the probe "bridges not forwarded through a later supertrait" and its four programs.
4. **R-1140: the lowest declaration may be the type's own.** Way not taken: dumpOverloadedMethodChaining's `toConsider` keeping a declaration that another covers, a change to the old pass whose other bridges would then be written twice. Evidence: R-1140's row (`toConsider` drops one that another covers) and the jar's missing `map` at `Generator`'s schema.
5. **The comparison of parameter types counts the static parameters' bounds.** The first form of laterSupertraitBridges compared two generic declarations by their parameter types with their own static parameters named by place, so `m[\T extends String\](x: T)` of a trait `b` read as replacing `m[\T extends Object\](x: T)` of its supertrait `a`, and R-1140's case (the lowest declaration the type's own) wrote in `b`'s class a finder from `a`'s `m` to `b`'s: `other_compiler_tests/GenMet5` and `GenMet6` printed `b 3` for `a 3` in `ant testQuick`'s othercompiler track. Two declarations whose static parameters have other bounds overload each other (P-45; `Specification/basic/traits.tex:583-590`, a declaration replaces only one at an equal parameter type), so the comparison now appends each static parameter's bounds, `Any` left out (parameterTypesAtInstance). Ways not taken: comparing declared domains (each parameter at its bound), which would make `m[\T\](x: T)` replace `m(x: Any)`; dropping R-1140's own-declaration case, which reopens R-1140.
6. **R-1281: the override is named at its own instance in the type, from allMethods.** Way not taken: computing the override's instance by unifying its trait with the type's supertypes, which allMethods already does. Evidence: the row's reading of overrideBridges and the javap name 'W⟦U⟧' in its message.
7. **R-1280: not repaired here.** Ways not taken: (a) a bridge from `BoundedRange`'s `every` to `ActualRange2D`'s with a cast to `BoundedRange`, which writes a cast that the declared types do not justify; (b) `BoundedRange2D` declaring an `every` that answers a `BoundedRange2D`, in the library, rung L's files. By fork X2 a row run once that fails is repaired in its own site only where small.
8. **NEW-G-1: recorded, not repaired.** Fork X3: the rung fixes no row beyond its section's. Home 2 (an expected failure in `one_library_tests/`), since the checker accepts the program and its run fails linkage, and the specification settles the answer (`traits.tex:583-592`); the row beside it.
9. **The promoted tests.** `compiler_tests/XXXInheritedGenericMethodCalledByName` became `InheritedGenericMethodCalledByName`, `one_library_tests/XXXOneLibraryRunAssertMessage` became `OneLibraryRunAssertMessage`, `compiler_tests/XXXOverrideBridgeInheritedTarget` became `OverrideBridgeInheritedTarget`, each by `git mv`, the `println("REACHED")` line removed and the run test given `link`, `run` and `run_out_contains=PASS`, as `fd5cb4864` promoted `NatRtTask`. No asserted value changed.
10. **The suite candidates.** The 24 programs that stopped at run on 2026-11-24 and 18 over vectors, maps, ranges and reductions that stopped at link or are newer; the 400-odd programs that stopped at the checker are left out, since a change of the code generator cannot move them.

## Defects and their homes

| defect | home | where |
|---|---|---|
| R-1169, a nullary big operator as an argument leaves `FVoid` | 1, repaired | `compiler_tests/NullaryBigOperatorArgument.test`, `one_library_tests/OneLibraryRunReductionOverArray.test` |
| R-643, an inherited generic method's finder named by the subtrait's instance | 1, repaired | `compiler_tests/InheritedGenericMethodCalledByName.test`, `one_library_tests/OneLibraryRunVectorSum.test` |
| R-1170, a later supertrait's generic narrowing finders | 1, repaired | `compiler_tests/GenericNarrowThroughLaterSupertrait.test`, `one_library_tests/OneLibraryRunArrayMapThroughArray.test` |
| R-1234, a later supertrait's tuple-joining bridges | 1, repaired | `compiler_tests/TupleBridgeThroughLaterSupertrait.test` |
| R-1140, a replaced declaration's finder in the type's own class | 1, repaired | `one_library_tests/OneLibraryRunAssertMessage.test` |
| R-1281, an override bridge at the overridden declaration's instance | 1, repaired | `compiler_tests/OverrideBridgeInheritedTarget.test` |
| the first form of the forwarding read two generic declarations whose static parameters differ in their bounds as one replacing the other (GenMet5, GenMet6) | 1, repaired in the rung, before landing | `other_compiler_tests/GenMet567.test` |
| R-1280, `LeftRange2D`'s `every` at `BoundedRange`'s descriptor | 2, its row rewritten | `one_library_tests/XXXOneLibraryRunRangeEvery.test`, with `OneLibraryRunRangeEveryLink.test`; row in `record.md` |
| NEW-G-1, a payload object's class lacks its traits' classes' bridges (`FlatString`'s `indices`) | 2 | `one_library_tests/XXXOneLibraryRunStringIndicesThroughIndexed.test`, with `OneLibraryRunStringIndicesThroughIndexedLink.test`; row in `record.md` |

R-1280 is filed under 2: the checker accepts the program and its run fails linkage, and the specification settles the answer that the walk test `tests/RangeBoundedEveryForward.fss` asserts under walk; which file the repair edits does not change the home. The skeptic wrote its expected failure (this report's first form filed it under 3, as no rule deciding whether the library or the code generator answers).

## Points to report

- Each row's fix as made, by file and member: R-1169, `CodeGen.java` forOpExpr; R-643, forMethodInvocation and genericMethodFinderName; R-1170, dumpMethodChaining, laterSupertraitBridges, parameterTypesAtInstance, genericNarrowingFinder (extracted from dumpOverloadedMethodChaining); R-1234 and R-1140, laterSupertraitBridges; R-1281, overrideBridges; the bounds repair, parameterTypesAtInstance ("What changed and why"; `CodeGen.java:1121-1129`, `:1287-1311`, `:1331-1379`, `:1381-1410`, `:1417-1431`, `:3375-3397`, `:6246-6267`, `:8016-8017` after the repair).
- Each test, failing on the base and passing after: the seven above ("The failing runs and the passing runs"). Each expected failure promoted, old and new names: `compiler_tests/XXXInheritedGenericMethodCalledByName` to `InheritedGenericMethodCalledByName`; `one_library_tests/XXXOneLibraryRunAssertMessage` to `OneLibraryRunAssertMessage`; `compiler_tests/XXXOverrideBridgeInheritedTarget` to `OverrideBridgeInheritedTarget`.
- Each row that turned out not to be small: R-1280, its whole new line in `record.md`.
- Each ladder program of the rows, its verdict before and after: the table under "Programs run old against new".
- Each line of a test whose asserted value changed: none. The promotions removed `println("REACHED")` from the three programs and changed only names and keys.
- Each sentence of the specification that the change makes false: none ("Sentences of the specification that the change makes false").
- Each open row that cites the edited file beyond the section's, and why it stays: "Open rows that cite the edited file".
- The files edited, for STAGE_BLIND: "The stages". No file beyond those named.
- A program of the compiled tracks that changes its verdict, besides the rung's tests (a reserved point): `other_compiler_tests/GenMet5` and `GenMet6` turned red on `f87befa433` and green again with the bounds repair, so on the final tree no program of the tracks changes its verdict besides the rung's tests (the whole tracks, below); in the interpreter's suite on the compiled path, `tests/restTest.fss`, `restTest2.fss` and `restTest2a.fss` pass under the one library and join the gate's list.
- A model line: none changed.

## Rules for the skills

- A change that forwards bridges between declarations of one method must tell a replacement from an overload: two generic declarations with equal parameter types but other bounds on their static parameters overload each other (P-45), and the team's `other_compiler_tests/GenMet5` and `GenMet6` catch the difference; `ant testQuick` is the place where they run (evidence: `testQuick-f87befa` above).
- A run of `junit.sh` names `.test` files, not components: the team's `other_compiler_tests/GenMet567.test` drives `GenMet5`, `GenMet6` and `GenMet8` (evidence: 'File not found or empty: ProjectFortress/other_compiler_tests/GenMet5.test' in this rung's first try).

## Commands worked out

- `javap -p` of a class inside a component's jar, to read which bridges a class holds: `unzip -o -q <tree>/default_repository/caches-one/bytecode_cache/RangeInternals.jar 'RangeInternals$LeftRange2D.class' && javap -p 'RangeInternals$LeftRange2D.class'`, in a scratch folder.
