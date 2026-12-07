# Climb batch 38, rung G: the compiled one library's walls

- problem: the walls a compiled run meets against the one library, each a program the checker accepts and the JVM refuses: R-1137, R-1138, R-1140 and R-1149 (`explorations/fortress-gap-ledger.md:1226-1229`), and R-643 (`explorations/fortress-gap-ledger.md:1120`); F-396 lists them (`explorations/coordinator/FACTS.md:167`).
- spec: `Specification/basic/traits.tex:424` ("Method Declarations": a declaration narrows an inherited one's return type), `Specification/basic/expressions/function.tex:12` ("Function Expressions"), `Specification/basic/expressions/ranges.tex:12` ("Ranges"); `grep -rn '~1137\|~1138\|~1149\|~1140\|~643\b' Specification --include=*.tex` prints nothing.
- precedent: `overrideBridges`, a bridge pass of its own for a type's class (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1228` at da7e3d7eb); `addSelf`, which types `self` at `STypesUtil.declToTraitType` (`CodeGen.java:737` at da7e3d7eb); `joinsTupleElements`, which reads the shadowing declaration's parameter type without the parent's instance (`CodeGen.java:958` at da7e3d7eb).
- deviation: `narrowingBridges` leaves out generic methods, functional methods, payload number objects and pairs whose types name a static parameter (`CodeGen.java:1261-1314` at 3df9704c1); the target's own instance is passed only at the narrowing bridge, not at the override bridge or the tuple-joining shadowed bridge (`CodeGen.java:1557`, `:1722` at 3df9704c1).
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java` (in the 2012 tree at a874948ac).

Two launches: no. This launch seeded the worktree (`seed-worktree.sh` exit 0, "seeded from /home/user/fortress-base38 (da7e3d7eb) in 4 s") and found no earlier work.

## What changed and why

The rows, one at a time, each with its test first and its own commit:

1. **R-1138, a narrowing bridge's target (4bf04e027).** `generateForwardingFor` computed both the source's and the target's descriptor through `inst`, the instance of the inherited declaration's trait. For the narrowing bridge the target is the type's own declaration, whose types name the type's own static parameters; where the parent names a static parameter as the type names one of its own, `inst` replaced the type's own: `Vc[\T\] extends Ar[\T\]`, `Ar[\T\] extends Par[\Ar[\T\], T\]`, so `Par`'s `T ↦ Ar[\T\]` turned `Vc`'s `tab(f: ZZ32 -> T): Vc[\T\]` into `tab(Arrow⟦ZZ32,Ar⟦ZZ32⟧⟧): Vc⟦Ar⟦ZZ32⟧⟧`. `generateForwardingFor` now takes the target's instance as a parameter of its own (`CodeGen.java:815-829`, `:873-881`); the seven-argument form passes `inst` for both, as before, and the narrowing bridge passes `null` (`:1756`).
2. **R-1137, a closure's `self` through a trait (02f54d94a).** A generic method compiles to a generic function whose first parameter, `self`, has the static parameter `☝`, the type of `self` at the call; its class's `apply` casts that argument to the declaring trait's or object's class and the body's method takes it so (`generateGenericFunctionClass`, `forceCastParam0InApply`). The body's variable for `self` kept the type `☝`, so a closure that captured `self` took `☝` as a static parameter and a field at `☝`: called through `p: Gen[\ZZ32\]`, the field held a `Gen⟦ZZ32⟧`, and the closure's `invokevirtual Holder.g` failed verification. `GenericMethodBodyMakerFnDecl` now takes the declaring type and gives it to `self`'s parameter in the body (`CodeGen.java:2918-2955`), from `generateGenericMethod` with `STypesUtil.declToTraitType(currentTraitObjectDecl)` (`:3053`), the type `addSelf` gives `self` in a method without static parameters. The closure then holds `self` at the object's class, the method body's own type for it (javap of the probe `GenSelfDirect`: `the_function(GenSelfDirect$Holder, ...)` after `apply`'s `checkcast GenSelfDirect$Holder`).
3. **R-1149, a getter's narrower answer (3df9704c1).** `dumpOverloadedMethodChaining` classifies each declaration of `toConsider` against the type's own and writes a narrowing bridge where the own narrows it. `toConsider` (`STypesUtil.properlyInheritedMethodsNotIdenticallyCovered`) drops a declaration that another inherited one covers at the same parameter types, and the pass sees only the type's own declarations. `LeftScalarRange` (`Library/RangeInternals.fss:679-682`) declares `left(): Just[\ZZ32\]`, and `Range`'s `left(): Maybe[\I\]` (`Library/FortressLibrary.fsi:2337`) is covered by `RangeWithLeft`'s `left(): Just[\I\]` (`:2412`); its `right(): Nothing[\I\]` comes from `LeftRange` (`:2417`), its third supertrait, whose class of default methods is not its superclass. javap at 02f54d94a: the class held `left()` at `Just` and its renamed twin only. A first edit that also classified the covered declarations in `dumpOverloadedMethodChaining` gave the class `left()` at `Maybe` and the run then died at `right()` (quick loop, 'AbstractMethodError: ... right()'); it was reverted. `narrowingBridges` (`CodeGen.java:1261-1314`), called after `dumpMethodChaining` for each object whose class is no payload class (`:5447`), gathers `STypesUtil.allMethods` of the object, and for each dotted method or getter without static parameters of its own writes, between `startBridges` and `endBridges`, a bridge at its descriptor to the narrowest declaration of the same name and parameter types whose return type is strictly below it, each declaration at its own instance. javap at 3df9704c1: `LeftScalarRange` holds `left()`, `right()` and `extent()` at `Maybe` beside `Just` and `Nothing`.
4. **R-643, run once after R-1138's fix:** unchanged, left as it is (fork X2). The pair at the code of 4bf04e027: 'Saw expected failure (Exit code != 0)', 'NoSuchMethodError: ... XXXInheritedGenericMethodCalledByName$\=Twice⟦FZZ32⟧.\=mp⟦⟧Arrow⟦Arrow⟦H,fortress\|CompilerBuiltin\%Object⟧,...': the calling trait's parameter `H` stays in the name the call uses.
5. **R-1140, its test (9262c7c41).** `one_library_tests/XXXOneLibraryRunAssertMessage.test` with `OneLibraryRunAssertMessageLink.test`: the program prints REACHED, then binds `caught` to a `try` whose block runs `assert(x, y, "message")` for `x: ZZ32 = 3`, `y: ZZ32 = 4` and whose `catch` takes `FailCalled`, asserts `caught` and prints PASS. The fixes above do not let it pass; traced to its first wrong class: `NativeArray$PrimImmutableArray⟦Any,1⟧`, which with its superclass `ImmutableArray1⟦T,b0,s0⟧$DefaultTraitMethods` holds `map`'s closure finders at `ImmutableArray1`'s and `ImmutableArray`'s schemas only, where `BIG ||`'s call through `Generator⟦Any⟧` names `map⟦⟧Arrow⟦Arrow⟦Object,Object⟧,Generator⟦Object⟧⟧`. The generic branch of the narrowing bridge (`CodeGen.java:1732-1754`) is written for a declaration of `toConsider` only, which drops a declaration that another inherited one covers at the same parameter types (read in the code; whether that drops `Generator`'s `map` is not traced); `narrowingBridges` leaves generic methods out. R-1140 gets its whole new line (record.md).
6. **The programs of step 7** (finding 7 of record.md): `ArrayListQuick` NEW-G-1, NEW-G-2; `FlatTowerRungF` NEW-G-3, NEW-G-4, NEW-G-5 (`:6` is rung W's); `NumberOwnTypeArrayWalk` R-1173; `simpleBig` NEW-G-6. None is one of the rung's rows' causes; none fixed, no file of theirs edited.

## The runs

The failing runs, on the base's code, before the first build of an edit (the worktree's build was the base build's, seeded, until the first `ant compileAll` of the R-1138 edit, started after the deliberate run below ended at 02:29:25):

    echo "Expected failure: on the base's code, the two link tests and both links pass, and both run cases are red: NarrowingBridgeTargetParameterName's run dies after REACHED with NoSuchMethodError on Vc's tab at Ar's descriptor, GenericMethodClosureSelfThroughTrait's with VerifyError 'Bad type on operand stack'; FAILURES!!! with 2 failures"
    ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-compiler ProjectFortress/compiler_tests NarrowingBridgeTargetParameterNameLink.test NarrowingBridgeTargetParameterName.test GenericMethodClosureSelfThroughTraitLink.test GenericMethodClosureSelfThroughTrait.test

    # junit.sh base-compiler 2026-12-07T02:25:04Z; ... tree da7e3d7eb with the next rung applied, not yet committed
    . run ProjectFortress/compiler_tests/NarrowingBridgeTargetParameterName (836ms) REACHED
    Caused by: java.lang.NoSuchMethodError: 'NarrowingBridgeTargetParameterName$\=Vc?NarrowingBridgeTargetParameterName\%Ar?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?? NarrowingBridgeTargetParameterName$\=Vc?...
    Caused by: java.lang.VerifyError: Bad type on operand stack
    Tests run: 6,  Failures: 2,  Errors: 0

    echo "Expected failure: on the base's code, the fourteen components, the two compile tests and the link pass; OneLibraryRunConditionalReduction is red, its run dying after REACHED with VerifyError 'Bad type on operand stack' in the closure of SimpleIndexValuePairs.generate; OneLibraryRunOpenRangeSubscript is red, its run dying after REACHED with AbstractMethodError on LeftScalarRange's left(); XXXOneLibraryRunAssertMessage is green, Saw expected failure, its run dying after REACHED with AbstractMethodError on PrimImmutableArray's map; FAILURES!!! with 2 failures"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base-one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryConditionalReduction.test OneLibraryRunConditionalReduction.test OneLibraryOpenRangeSubscript.test OneLibraryRunOpenRangeSubscript.test OneLibraryRunAssertMessageLink.test XXXOneLibraryRunAssertMessage.test

    # junit.sh base-one 2026-12-07T02:25:25Z; ... tree da7e3d7eb with the next rung applied, not yet committed
    . run ProjectFortress/one_library_tests/OneLibraryConditionalReduction (2278ms) REACHED
    Caused by: java.lang.VerifyError: Bad type on operand stack
    Caused by: java.lang.AbstractMethodError: Receiver class RangeInternals$LeftScalarRange does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$\=Maybe?...
    Saw expected failure (Exit code != 0)
    Tests run: 20,  Failures: 2,  Errors: 0

The first XXX test the rung adds, red on a deliberate fix (the failing `assert` replaced for one run by `fail[\()\]("message")`, then restored):

    echo "Expected failure (deliberate fix for one run): with the failing assert replaced by a direct fail, the run passes, so XXXOneLibraryRunAssertMessage is red, 'Missing expected failure'; FAILURES!!! with 1 failure"
    FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh deliberate ProjectFortress/one_library_tests OneLibraryRunAssertMessageLink.test XXXOneLibraryRunAssertMessage.test

    . run ProjectFortress/one_library_tests/XXXOneLibraryRunAssertMessage (1030ms) REACHED
    PASS
    Did not see expected failure
    Tests run: 2,  Failures: 1,  Errors: 0

The harness's own words were 'Did not see expected failure', not the line the echo named; the verdict, red, is the one expected.

The passing runs, each after its fix's build:

    ONE_JVM=1 .../junit.sh fix-1138 ProjectFortress/compiler_tests NarrowingBridgeTargetParameterNameLink.test NarrowingBridgeTargetParameterName.test InheritedGenericMethodCalledByNameLink.test XXXInheritedGenericMethodCalledByName.test
    # 2026-12-07T02:31:57Z; tree da7e3d7eb with the next rung applied
    OK (5 tests)

    ONE_JVM=1 .../junit.sh fix-1137 ProjectFortress/compiler_tests GenericMethodClosureSelfThroughTraitLink.test GenericMethodClosureSelfThroughTrait.test NarrowingBridgeTargetParameterNameLink.test NarrowingBridgeTargetParameterName.test
    # 2026-12-07T02:36:33Z; tree 4bf04e027 with the next rung applied
    OK (6 tests)

    FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh fix-1149-one ProjectFortress/one_library_tests OneLibraryComponents.test ... XXXOneLibraryRunAssertMessage.test
    # 2026-12-07T02:47:56Z; tree 02f54d94a with the next rung applied (the code of 3df9704c1, the last change of code)
    OK (20 tests)

The last run of the two compiler tests after the last change of code is `ant testQuick` at 3df9704c1's code: 'run .../compiler_tests/GenericMethodClosureSelfThroughTrait (839ms) Passed', 'run .../compiler_tests/NarrowingBridgeTargetParameterName (997ms) Passed' (`ProjectFortress/TEST-RESULTS/fast-compiler/`).

The whole tracks, once, on the final code (started on the tree at 9262c7c41, whose code is 3df9704c1's; 8c4271f52, committed during the run, changes only step 7's list), the verifier on as `bin/fortress run` leaves it:

    ant testQuick       Tests run: 86, Failures: 0 (library); Tests run: 263, Failures: 0 (othercompiler); Tests run: 1898, Failures: 0 (compiler); BUILD SUCCESSFUL, Total time: 14 minutes 24 seconds
    ant testOneLibrary  Tests run: 71, Failures: 0, Errors: 0 (onelibrary); BUILD SUCCESSFUL, Total time: 5 minutes 11 seconds

In the onelibrary track: 'run .../one_library_tests/OneLibraryConditionalReduction (2604ms) Passed', 'run .../one_library_tests/OneLibraryOpenRangeSubscript (2122ms) Passed', and `XXXOneLibraryRunAssertMessage` an expected failure after REACHED (`ProjectFortress/TEST-RESULTS/fast-onelibrary/`).

## Where the fix belongs, and the precedent search

`explorations/coordinator/map/spec-to-implementation.md` gives the code generator's site of function expressions as `CodeGen.forFnExpr` and of method declarations as `CodeGen.forMethodInvocation`; the bridges are `CodeGen`'s `dumpOverloadedMethodChaining`, `dumpMethodChaining`, `overrideBridges` and `generateForwardingFor`. The closure's class is right as `forFnExpr` makes it: the wrong type is the captured variable's, made where the generic method's body binds its parameters, so the fix is there and `forFnExpr` is unchanged.

- R-1138: the same defect, an inherited declaration's instance applied to the type's own declaration, has two other sites in `CodeGen.java`: the override bridge (`:1557`) and the shadowed bridge that joins a tuple's elements (`:1722`). Both still pass `super_inst` for their target; `joinsTupleElements` itself reads the target without it (`:958` at da7e3d7eb), the precedent followed. Not changed: no test shows a defect there (fork X3).
- R-1137: `addSelf` (`:737` at da7e3d7eb) types `self` at `STypesUtil.declToTraitType(currentTraitObjectDecl)` for every method without static parameters; the generic method's body now does the same.
- R-1149: the narrowing bridges are written in two places of `dumpOverloadedMethodChaining`, generic and not (`:1732-1756`), both only against `toConsider`; `overrideBridges` (`:1243`) is the precedent of a pass of its own over a type's whole set of methods, between `startBridges` and `endBridges`, so a bridge at a descriptor that the class already has is dropped (`CodeGenClassWriter`).

## Decisions

1. R-1138: a separate instance for the bridge's target, `null` for the type's own declaration, at the narrowing bridge only. Ways not taken: renaming the parent's parameters in `super_inst` (the replacer's names are the trait table's, read elsewhere too); `local_inst`, the type's own parameters mapped to themselves with their bounds, for the target (the same descriptors, one more replacer to build); renaming `Vector`'s parameter in the library (the library is rung L's, and P-180 asks the defect fixed); the same change at the override and shadowed bridges (no test shows a defect there; fork X3). Evidence: `NarrowingBridgeTargetParameterName` red on the base, green after.
2. R-1137: `self` in the generic method's body at its declaring type, fork G1's first way, which the code generator already writes for the body itself (`the_function` takes `self` at the object's class after `apply`'s cast; javap of the probe). Ways not taken: a cast of a captured `self` in the closure, or `castReceiver` at a call on `self` (fork G1's second way: a cast at each use, where the variable's type is wrong once at its binding); the declaring type in `convertGenericMethodToClosureDecl`'s parameter (it would change the closure's arrow interface, `Arrow⟦Tuple⟦☝,...⟧⟧`, that call sites cast to with the receiver's static type).
3. R-1149: a pass of its own for each object, `narrowingBridges`, over `allMethods`. Ways not taken: the covered declarations added to `dumpOverloadedMethodChaining`'s candidates (tried: it fixed `left()` and not `right()`, inherited from a supertrait other than the first; reverted); bridges in the trait's class of default methods (an object whose first supertrait is another does not inherit them); declaring `left` at `Maybe` in `LeftScalarRange` (a library edit, rung L's file, and the defect stays in the code generator). Left out of the pass, to keep it to the row: generic methods (the finder's bridge has its own shape; R-1140), functional methods, payload number objects (their classes take their traits' bodies by forwarders of their own) and pairs whose types name a static parameter (one instance could give both one descriptor).
4. R-643 run once and left as it is (fork X2); R-1140 traced, not fixed (the section's step 4).
5. The step 10 list: the programs whose last step 7 verdict died with one of the rows' errors (`explorations/compile-ladder/climb-batch-37b/gate/suite-compiled/verdicts.tsv`: `StrToFloatWalk`, `StrictEquivalenceRuleWalk`, `VectorMatrixCastsWalk`, `NumeralCoercionNumberAtCallWalk`) and three range programs that the count of 2026-11-24 stopped at run under `one` (`RangeBoundedEveryForward`, `RangeTupleShiftWalk`, `StridedRange3DShiftWalk`), each under both libraries; the four programs to trace under `one`, in the same run, on the final code.
6. The traced programs and the two new failures: a new row where no open row holds the cause (`ledger.py find --open` on its words), the existing row where one does (R-1173), and no widening of R-1149, R-538 or R-699 (NEW-G-6 names them as siblings; R-538's death is the same cast).
7. The commit footer is `committing.md`'s, which names no model.

## What the specification settles

The specification lets a declaration narrow an inherited one's return type (`basic/traits.tex`, "Method Declarations"), and a call through the type above runs the narrower declaration; a method's `self` is bound to the object on which the method is invoked (`basic/traits.tex`, "Method Declarations"), and a function expression in the method's body lies in its reach (`basic/declarations.tex`, "Reach and Scope of Declarations"); `s[2:]` is the implicit range `2:` to the string's end (`basic/expressions/ranges.tex`, "Ranges"). Walk runs every program of the rung's tests. So each JVM refusal is a defect of the code generator, home 1 of `tests-writing.md`. Sentences of the specification that the change makes false: none; Appendix I has no entry on the bridges or closures, and the grep above prints nothing.

## Old against new

Each test ran through the harness on the base's code in the worktree before its first build, and on the new code after (above). The probes, each under `timeout -k 5 120`, ran on the new code only: `GenSelfDirect` (a generic method reading `self.g` without a closure, called through the trait: REACHED, PASS, its body class's javap); `EmptyListsCopy` (one library, at 3df9704c1: `emptyList[\ZZ32\]() = emptyList[\ZZ32\]()` and `vector[\ZZ32,3\](7).copy()`: REACHED, PASS; F-396 gives both dying on the base); `TupleListSize` (a list of two pairs and its size: PASS); `ShiftNumeral`, `ShiftOwn`, `ShiftTop` and `AnyIntegralNumeral` (`fortress typecheck` under the one library; the checker is the base's, the rung changes none of it: NEW-G-5).

## Step 7 on the rung's list

    explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-compiled-one-library-walls/step10-list.tsv - tmp/rung-compiled-one-library-walls/suite tmp/rung-compiled-one-library-walls/suite-out
    LISTED	18	PASS 3	FAIL 15	LEAVES 0	GONE 0
    FAIL	one	tests/StrictEquivalenceRuleWalk.fss	run exit 1: java.lang.ClassCastException
    FAIL	one	tests/VectorMatrixCastsWalk.fss	run exit 1: java.lang.NoSuchMethodError
    FAIL	one	tests/simpleBig.fss	run exit 1: java.lang.ClassCastException
    EXIT=1

On the tree at 9262c7c41 (code of 3df9704c1). `verdicts.tsv`: `tests/StrToFloatWalk.fss`, `tests/RangeTupleShiftWalk.fss`, `tests/StridedRange3DShiftWalk.fss` PASS under `one`; added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one` (8c4271f52). Each of the seven fails under the prelude (compile errors of the prelude's gaps; `NumeralCoercionNumberAtCallWalk` its assert, R-1132). The rest under `one`: R-643, R-1140, NEW-G-1 to NEW-G-8, R-1173 (record.md, finding 7). The exit 1 is the listed failures of the rung's own list, no program of the gate's list.

## The stages

None (the section: "The stages. None."). STAGE_BLIND, the files the rung edits: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`; `ProjectFortress/compiler_tests/NarrowingBridgeTargetParameterName.fss`, `.test`, `NarrowingBridgeTargetParameterNameLink.test` (renamed from `XXXNarrowingBridgeTargetParameterName`); `ProjectFortress/compiler_tests/GenericMethodClosureSelfThroughTrait.fss`, `.test`, `GenericMethodClosureSelfThroughTraitLink.test` (renamed from `XXXGenericMethodClosureSelfThroughTrait`); `ProjectFortress/one_library_tests/OneLibraryRunConditionalReduction.test`, `OneLibraryRunOpenRangeSubscript.test` (renamed from their `XXX` names); `ProjectFortress/one_library_tests/XXXOneLibraryRunAssertMessage.fss`, `.test`, `OneLibraryRunAssertMessageLink.test` (new); `explorations/compile-ladder/gate/suite-compiled.tsv`; this folder. No file under `Library/` or `ProjectFortress/LibraryBuiltin/`. `CodeGen.java` is the code generator's: the checker, which both stages run, does not read it.

## Open rows that cite `CodeGen.java` (P-180; fork X3)

`ledger.py find --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java --all` prints 41 rows. Each stays: fork X3 has the rung fix no row beyond its section's. Of them, R-724, R-1104, R-1158 and R-1258 are rung M's, and R-1098 and R-1141 rung D's, in the batch's later runs; R-448, R-594, R-1106 and R-1230 are in the record's "What the batch leaves out" (`explorations/coordinator/CLIMB-BATCH-38.md:600-614`); the rest, R-304, R-320, R-352, R-353, R-375, R-377, R-406, R-526, R-565, R-701, R-876, R-890, R-891, R-957, R-964, R-983, R-995, R-1001, R-1054, R-1055, R-1067, R-1070, R-1082, R-1088, R-1203, R-1204, R-1217, R-1218, R-1219, R-1245 and R-1251, are constructs and walls the rung's three changes do not reach.

## Points to report

- Each row's fix as made: R-1138, `CodeGen.java` `generateForwardingFor` (`:815-881`) and `dumpOverloadedMethodChaining`'s narrowing call (`:1756`), 4bf04e027; R-1137, `GenericMethodBodyMakerFnDecl` (`:2918-2955`) and `generateGenericMethod` (`:3053`), 02f54d94a; R-1149, `narrowingBridges` (`:1261-1314`) and `forObjectDeclPrePass` (`:5447`), 3df9704c1.
- Each test, failing on the base and passing after, the verifier on: `NarrowingBridgeTargetParameterName`, `GenericMethodClosureSelfThroughTrait`, `OneLibraryRunConditionalReduction`, `OneLibraryRunOpenRangeSubscript` (runs above). Promotions: `compiler_tests/XXXNarrowingBridgeTargetParameterName` to `NarrowingBridgeTargetParameterName`; `compiler_tests/XXXGenericMethodClosureSelfThroughTrait` to `GenericMethodClosureSelfThroughTrait`; `one_library_tests/XXXOneLibraryRunConditionalReduction.test` to `OneLibraryRunConditionalReduction.test`; `one_library_tests/XXXOneLibraryRunOpenRangeSubscript.test` to `OneLibraryRunOpenRangeSubscript.test`. New: `one_library_tests/XXXOneLibraryRunAssertMessage` with its link test, an expected failure.
- No row turned out not to be small. R-1149's fix reaches past `generateForwardingFor` into a pass of its own beside `overrideBridges`, inside the bridges that the section names.
- Each program of step 7 traced, its cause and its row: record.md, finding 7.
- The compiled tracks and the onelibrary track on the final code: above. Step 7's list gains three programs under `one`.
- Sentences of the specification made false: none.
- Open rows that cite `CodeGen.java`: above; each stays.
- STAGE_BLIND: above; no file beyond those named.

## Defects and their homes

- R-1138, R-1137, R-1149: home 1, fixed, each with its plain test.
- R-1140: home 2, `one_library_tests/XXXOneLibraryRunAssertMessage.test`, its row's whole new line (record.md).
- R-643: home 2, its XXX pair, unchanged.
- NEW-G-1 to NEW-G-8, and the step 7 programs at R-1173 and R-643: rows only (record.md), as the section asks of the traced programs. Their homes: NEW-G-1, NEW-G-5 to NEW-G-8 are home 2 by the rule (the checker accepts or ought to accept, and walk runs them; an XXX test is the change's that works there); NEW-G-2, NEW-G-3 and NEW-G-4 are test programs that the static rules refuse, home 3, their fix a respelling of the test, no XXX test owed.
- The override bridge and the tuple-joining shadowed bridge passed the parent's instance for their target, the type's own declaration (`CodeGen.java:1557`, `:1722` at 3df9704c1): the skeptic's programs show it, 'NoSuchMethodError', and the skeptic's fix 9734b39b9 repairs it, home 1, `compiler_tests/OwnDeclarationBridgeParameterName.test` (SKEPTIC.md).
- NEW-G-9, an override inherited through a supertrait other than the first bridged at the overridden declaration's instance (`CodeGen.java:1243-1258`): the skeptic's measure, home 2, `compiler_tests/XXXOverrideBridgeInheritedTarget.test` with its link test (record.md, finding 8).

## For FACTS

record.md, "FACTS": one entry, and the sentences of F-396 and F-34 that the change makes false.

## Commands

- The one library's jars in a tree's `caches-one`, with the build's empty: `FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh <label> ProjectFortress/one_library_tests OneLibraryComponents.test <tests>`, about 4 minutes.
- A library component recompiled with a changed code generator in the quick loop: remove its jar and its `analyzed_cache/<Name>-*.tfs` entry from the copied caches; with the jar alone removed, `fortress compile` writes nothing and exits 0.

## Rules for the skills

- javap names a class file by path only where the path has no characters it reads as a class name's: copy a `⟦⟧` template's class file to a plain name first (Python's `shutil.copy` reaches the file; the shell's glob of `#U27e6` names does not).

## Questions for the curator

None.
