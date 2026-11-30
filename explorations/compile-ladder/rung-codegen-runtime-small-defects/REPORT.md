# Rung G of climb batch 37: the code generator's and the run time's small defects

- problem: six open rows of the compiled path, each a program that compiles or passes the checker and then fails at the compile, the link or the class load: rows 790, 396, 413, 889, 368 and 366 (`explorations/fortress-gap-ledger.md:1051`, `:135`, `:499`, `:1083`, `:1023`, `:125`), classed small by the triage (`explorations/compile-ladder/plan-37/triage/slice-2.md:36`, `:42` for 366 and 396; `slice-4.md:14` for 413; `slice-6.md:26`, `:34`, `:49` for 368, 790 and 889).
- spec: `Specification/basic/traits.tex` "Trait Declarations" (rows 790, 889); `Specification/basic/variables.tex` "Local Variable Declarations" (396); `Specification/basic/overloading.tex` "Applicability to Named Functional Calls" (413); `Specification/basic/trait-parameters.tex:203-233` "Operator Parameters" (366); none for 368 (the row's spec cell is `silent`; `grep -rn 'import java' Specification/basic --include=*.tex` names no wrapper rule).
- precedent: the six ways of fork G1 (`explorations/coordinator/CLIMB-BATCH-37.md:487-502`): `InstantiatingClassloader.generalizedCastTo` of a boxed tuple name as `CodeGen.bindAndGenerateClauseBody` does (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:2677`); row 413's measured patch (`git show 'ab067d9b6^:explorations/compile-ladder/rung-size-runtime/probes/xxx-red-demo-fix.patch'`); the plain static argument's `AnyType` case (`CodeGen.java:6808-6810`); the `<init>`/`<clinit>` skip (`ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java:259-261`); the non-generic branch's `GETSTATIC` of `RTTI_SINGLETON` (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:147`), the three lines of perf-probes/nat design A (`git show 852859a0da:explorations/perf-probes/nat/runtime/design-a.patch`, lines 40-56).
- deviation: row 396 casts through `generalizedCastTo` only where the variable's type is a `TupleType`; every other type keeps its `CHECKCAST` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java:457-462`).
- deviation: row 889's `Any` case is one helper, `generateAnyTypeReference`, which the plain branch now calls too (`CodeGen.java:6693-6700`, `:6809`).
- deviation: the tests of rows 396, 889 and 366 each hold one case beyond the promoted program (a forked read; an arrow static argument; an object whose opr names its method), each seen failing on the old code through the harness.
- historical: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/VarCodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java`, `Specification/appendices/changes.tex` (each added 2012-07-19, `git log --diff-filter=A`).

One launch worked this rung: the worktree did not exist at the start.

## 1. What changed, and why

Each row has its own commit, test first, in the section's order.

| row | commit | file and member | change |
|---|---|---|---|
| 790 | 2cd6969a38 | `NamingCzar.extendsClauseToInterfaces` (`NamingCzar.java:914-916`) | the array of interface names goes through a `LinkedHashSet`: a repeated name is dropped, the first kept in its place. Both callers (`CodeGen.java:5029`, `:6058`) read only the array and its first element. |
| 396 | b064b44a98 | `LocalMutableVar.pushValue`, `MutableTaskVarCodeGen.pushValue` (`VarCodeGen.java:560`, `:743`), new `castCellValue` (`:455-462`) | a tuple-typed cell value is cast by `generalizedCastTo(mv, jvmBoxedTypeName(type))`, the boxed tuple class, where `CHECKCAST jvmTypeDesc(type, false)` named the element descriptors. The store side needed nothing: the test assigns and reads. |
| 413 | cdf52976b6 | `OverloadSet.generateRTTIfromStaticType`, `isGeneric` (`OverloadSet.java:1912-1922`, `:1941-1942`) | the measured six-line patch, by hand at today's lines: a literal size argument by `MethodInstantiater.sizeReference`; the stem's RTTI factory by `CodeGen.stemFromId` and `Naming.stemClassToRTTIclass` in place of the instance descriptor's; an `IntArg` holding an `IntRef` is generic. |
| 889 | b361ed31c5 | `CodeGen.generateTypeReference` (`CodeGen.java:6755-6756`, `:6784-6785`) and new `generateAnyTypeReference` (`:6693-6699`) | a tuple's or an arrow's `AnyType` element is emitted as the singleton of `Any`'s RTTI class, the plain argument's case, where it was passed back with a null name. |
| 368 | 12b36526f7 | `FortressMethodAdapter.visitMethod` (`FortressMethodAdapter.java:262-264`) | a method whose access has `ACC_PRIVATE` is skipped, as `<init>` and `<clinit>` are. No wrapper can call another class's private method. |
| 366 | c4c80302ad | `MethodInstantiater.rttiReference` (`MethodInstantiater.java:131-136`) | where no static argument is left after the opr ones are moved into the stem's name, the stem's RTTI singleton is read, as the non-generic branch reads it, where `factory()` was called. |
| spec | cc525a4713 | `Specification/appendices/changes.tex:6615-6616` | the clause on row 366 removed; the clause on bool kept. With it the new expected failure `tests/XXXOprParamMethodWalk.fss` (row 1157). |
| list | c6ce27eb19 | `explorations/compile-ladder/gate/suite-compiled.tsv` | five programs moved from the prelude to the one library (section 6). |

The tests, each promoted from its `XXX` test (old name, new name):

- `compiler_tests/XXXDuplicateExtendsEntry` (+ `DuplicateExtendsEntryLink.test`) to `DuplicateExtendsEntry` (`.fss`, `.test` with link, run, `run_out_contains=PASS`; the link file renamed inside).
- `compiler_tests/XXXTupleLocalVarCompiledRungC` (+ `TupleVarCompiledRungCLink.test`) to `TupleLocalVarCompiled` (+ `TupleLocalVarCompiledLink.test`); a read of the variable in a forked argument added, which reaches `MutableTaskVarCodeGen.pushValue` (the compiled `TupleLocalVarCompiled$task0` class calls `castTo` after `MutableFValue.getValue`, by `javap -c -p`).
- `compiler_tests/XXXNatBoundDisp` (a compile test) to `NatBoundDisp` (link, run, PASS).
- `compiler_tests/XXXTypeBoundDisp` (+ `TypeBoundDispLink.test`) to `TypeBoundDisp` (+ `TypeBoundDispLink.test`).
- `compiler_tests/XXXExtendsGenericAtTupleOfAny` to `ExtendsGenericAtTupleOfAny` (compile, link, run, PASS); an object `FnHolder extends Holder[\Any -> ZZ32\]` added, the arrow branch.
- `compiler_tests/XXXOprParamRungS` (+ `OprParamRungSLink.test`) to `OprParamOnlyObjectCompiled` (+ `OprParamOnlyObjectCompiledLink.test`); it asserts `Op[\+\]` and a case `Opv[\opr ODOT\](v)` whose `opr ODOT(self, ...)` runs as `+`.
- New: `compiler_tests/NativeHelperPrivateUnmappedCompiled` with its helper class `ProjectFortress/src/com/sun/fortress/nativeHelpers/privateHelperOps.java` (a public `twice(int)` and a private `isNamed(Class<?>)`).
- New expected failure: `tests/XXXOprParamMethodWalk.fss` (row 1157).

## 2. The failing runs and the passing runs

All seven tests were written first and run together through the harness on the base's code, before any fix was built. The tree held one edit then: the test's helper class `privateHelperOps.java`, built by `ant compileAll` and the library order (`tmp/.../build-helper.txt`: 'BUILD SUCCESSFUL'). The call echoed:

    Expected failure: DuplicateExtendsEntry.test run red, its run dies at class load with java.lang.ClassFormatError 'Duplicate interface name'
    Expected failure: TupleLocalVarCompiled.test run red, java.lang.ClassFormatError: Illegal class name "LTupleLocalVarCompiled$Wide;"
    Expected failure: NatBoundDisp.test link red, the compile stops 'Expecting a TypeArg when checking genericity'
    Expected failure: TypeBoundDisp.test run red, dies at load 'Unable to read serialized data'
    Expected failure: ExtendsGenericAtTupleOfAny.test compile red with NullPointerException 'id_or_op is null'
    Expected failure: NativeHelperPrivateUnmappedCompiled.test link red, 'No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Class;''
    Expected failure: OprParamOnlyObjectCompiled.test run red, NoSuchMethodError on Op?+?$RTTIc.factory()

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests DuplicateExtendsEntryLink.test DuplicateExtendsEntry.test TupleLocalVarCompiledLink.test TupleLocalVarCompiled.test NatBoundDisp.test TypeBoundDispLink.test TypeBoundDisp.test ExtendsGenericAtTupleOfAny.test NativeHelperPrivateUnmappedCompiled.test OprParamOnlyObjectCompiledLink.test OprParamOnlyObjectCompiled.test`, 2026-11-30T00:13:58Z, tree 44f8a2e307:

    com.sun.fortress.exceptions.CompilerError: Expecting a TypeArg when checking genericity
    java.lang.NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null
    F. link ProjectFortress/compiler_tests/NativeHelperPrivateUnmappedCompiled java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Ljava/lang/Class;'
    . run ProjectFortress/compiler_tests/DuplicateExtendsEntry (412ms) java.lang.ClassFormatError: Duplicate interface name "DuplicateExtendsEntry$Tr" in class file DuplicateExtendsEntry$Twice
    F. run ProjectFortress/compiler_tests/TupleLocalVarCompiled (227ms) java.lang.ClassFormatError: Illegal class name "LTupleLocalVarCompiled$Wide;" in class file TupleLocalVarCompiled
    F. run ProjectFortress/compiler_tests/TypeBoundDisp (511ms) java.lang.Error: java.lang.Error: Unable to read serialized data for TypeBoundDisp$Vt??$RTTIc, recommend you delete the Fortress bytecode cache and relink
    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.RTTI OprParamOnlyObjectCompiled$Op?+?$RTTIc.factory()'
    Tests run: 19,  Failures: 11,  Errors: 0

Each failed as expected. The three added cases were then seen failing on the old code through the harness (`explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base37 <tree>/tmp/.../old-caches junit <test files>`):

    Expected failure: on the old code, TupleLocalVarCompiled.test run red with java.lang.ClassFormatError: Illegal class name "LTupleLocalVarCompiled$Wide;"
    Caused by: java.lang.ClassFormatError: Illegal class name "LTupleLocalVarCompiled$Wide;" in class file TupleLocalVarCompiled
    Tests run: 3,  Failures: 1,  Errors: 0

    Expected failure: on the old code, ExtendsGenericAtTupleOfAny.test compile red with NullPointerException 'id_or_op is null'
    java.lang.NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null
    Tests run: 3,  Failures: 3,  Errors: 0

    Expected failure: on the old code, OprParamOnlyObjectCompiled.test run red with NoSuchMethodError on Op?+?$RTTIc.factory()
    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.RTTI OprParamOnlyObjectCompiled$Op?+?$RTTIc.factory()'
    Tests run: 3,  Failures: 1,  Errors: 0

The passing runs. Each row's fix was built (`ant compileAll`, the library order) and its tests run alone through `junit.sh` (`tmp/.../cycle.sh <label> <tests>`), the JVM's verifier on as by default (no flag turns it off in `bin/run` or `bin/fortress`):

    r790: . run ProjectFortress/compiler_tests/DuplicateExtendsEntry (351ms) PASS ... OK (3 tests)
    r396: . run ProjectFortress/compiler_tests/TupleLocalVarCompiled (474ms) PASS ... OK (3 tests)   (junit.sh r396b, with the forked read)
    r413: . run ProjectFortress/compiler_tests/NatBoundDisp (626ms) PASS / . run ProjectFortress/compiler_tests/TypeBoundDisp (969ms) PASS ... OK (5 tests)
    r889: . run ProjectFortress/compiler_tests/ExtendsGenericAtTupleOfAny (605ms) PASS ... OK (3 tests)   (junit.sh r889b, with the arrow)
    r368: . run ProjectFortress/compiler_tests/NativeHelperPrivateUnmappedCompiled (337ms) PASS ... OK (2 tests)
    r366: . run ProjectFortress/compiler_tests/OprParamOnlyObjectCompiled (749ms) PASS ... OK (3 tests)   (junit.sh r366b, with Opv)

The last change of code is c4c80302ad (row 366); every test above ran on its own commit's build, and all seven also ran in `ant testQuick` on the final code (section 5).

The first `XXX` test this rung adds, `tests/XXXOprParamMethodWalk.fss`, through `explorations/compile-ladder/rung-inference-walk/harness-one.sh`: as it is, `java.lang.NullPointerException` / ` OK Saw expected exception` / `OK (1 test)`; with its assertion changed for one run to `assert(3, 3, ...)` and then restored, ` Missing expected failure ` / `FAILURES!!!` / `Tests run: 1,  Failures: 1,  Errors: 0`.

## 3. Where the fix belongs, and the precedent search

Each site is the one its row and fork G1 name; each was read at today's lines before the edit (the briefing printed `OverloadSet.java:1904-1927`, `MethodInstantiater.java:95-143`, `NamingCzar.java:887-914`). The ways open, and the choice:

- 790: drop the repeat in `extendsClauseToInterfaces` (taken); drop it earlier, in the disambiguator or `PreDisambiguationDesugaringVisitor`, which already rewrites `extends { Any, Any }` (not taken: that changes the tree both paths read, and walk runs the program as it is); refuse the program in the checker (not taken: the clause is a set, so the program is valid). The test then passed with no 'Duplicate method': one forwarder per method.
- 396: cast every type through `generalizedCastTo` of the boxed name, as `CodeGen.java:2677` does (not taken: it also changes arrow-typed and union-typed locals, which run today); cast only a tuple so (taken). Of `VarCodeGen.java`'s CHECKCAST sites, these two pushValues are the two that cast a cell's value; the other `jvmBoxedTypeDesc` uses (`:584-610`) already box.
- 413: the measured patch as it is (taken, fork G1); no other way was weighed, since the patch was measured on both forms.
- 889: the `AnyType` case added to the two element branches (taken), through one helper shared with the plain branch; the alternative of three copies of the plain branch's lines was not taken. A nested tuple or an arrow inside a tuple still reaches the null-name call (`CodeGen.java:6758`, `:6787`); no test or row measures it.
- 368: skip `ACC_PRIVATE` in `visitMethod` (taken); skip any method that `toImplFFFF` cannot map (not taken: that hides a public binding's error, the other half of the row); name the method in the message (not taken: the row's other half stays, as G1 says).
- 366: the singleton where no parameter is left (taken, F-39's three lines); give the RTTI class of an all-opr instance a `factory()` (not taken: the class loader writes the class, and a no-argument factory would be a second path to `ONLY`).

Precedent counts: `generalizedCastTo` of a `jvmBoxedTypeName` appears twice in `CodeGen.java` (`:2580`, `:2677`); `GETSTATIC ... RTTI_SINGLETON` for a stem with nothing to pass, once in `rttiReference` (`MethodInstantiater.java:147`) and once in `CodeGen.generateTypeReference` (`CodeGen.java:6726`).

## 4. What the specification settles

- 790: `traits.tex`, "Trait Declarations": the extends clause is a set of trait references, so `{ Tr, Tr }` is `{ Tr }`; walk runs it so.
- 396: `variables.tex`, "Local Variable Declarations": a `var` of any type holds what is assigned.
- 413: `overloading.tex`, "Applicability to Named Functional Calls" and "Overloading Resolution": the arm applies to an argument within its bound.
- 889: `traits.tex`, "Trait Declarations": any type is a static argument of an extended trait; the checker accepts the program.
- 368: silent; the wrapper generator is not in the specification.
- 366: `trait-parameters.tex`, "Operator Parameters" (`:203-233`): operator parameters may be intermixed with others, and a trait or object that uses its `OP` must declare an operator method for it. So `a ODOT b` on two `ZZ32` in `Op`'s body is a static error, and both paths refuse it ('Operator ODOT is not defined.', `tmp/.../probes/OprBodyProbe.fss`); the method form runs compiled and stops walk (row 1157).

## 5. The whole tracks and the compiled tracks, on the final code (cc525a4713)

- `ant testQuick`: 'BUILD SUCCESSFUL' / 'Total time: 14 minutes 32 seconds'; `ProjectFortress/TEST-RESULTS/fast-*/`: compiler 'Tests run: 1858, Failures: 0, Errors: 0', library 'Tests run: 86, Failures: 0, Errors: 0', othercompiler 'Tests run: 263, Failures: 0, Errors: 0'.
- `ant testOneLibrary`: 'BUILD SUCCESSFUL' / 'Total time: 5 minutes 30 seconds'; 'Tests run: 62, Failures: 0, Errors: 0'.

No program of the compiled tracks changed its verdict besides this rung's tests: the tracks are green with the seven renamed tests passing.

## 6. The interpreter's suite on the compiled path

The candidates: the programs of `ProjectFortress/tests/` that `explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv` stops at codegen, link or run and that hold a form these fixes reach (an opr static parameter, a tuple-typed `var`, a static parameter bounded by a generic instance, `Any` inside a tuple or an arrow static argument): `GenericFBoundsMeetWalk`, `OverloadTwoBoundsClosedTraitExclusionWalk` and `simpleBig` under both libraries, and under the one library the five that the list held under the prelude. `explorations/coordinator/tools/suite-compiled/run.sh tmp/.../suite-list.tsv - tmp/.../suite tmp/.../suite-out` on cc525a4713:

    LISTED	11	PASS 5	FAIL 6	LEAVES 0	GONE 0
    tests/ExclusionVectorScalarWalk.fss	one	listed	PASS
    tests/GenericBesidePlainOverlapShapes.fss	one	listed	PASS
    tests/GenericBesideTraitMethodInsideWalk.fss	one	listed	PASS
    tests/XXXCoercionTupleOverloadRungC.fss	one	listed	PASS
    tests/XXXWhereVariableScopeWalk.fss	one	listed	PASS

These five now run under the one library in the gate's list (c6ce27eb19). No change of this rung made them pass there: the skeptic compiled and ran each of the five under the one library on the base's code (`old-fortress.sh` with `FORTRESS_LIBRARY=one`, its one library compiled by `one_library_tests/OneLibraryComponents.test`, 'OK (14 tests)'), and each passed there too; the list's prelude entries predate them, from the stops of 2026-11-24 on older code. The three others fail as before (`GenericFBoundsMeetWalk`: 'Unable to read serialized data for GenericFBoundsMeetWalk?$\=f{...'; `OverloadTwoBoundsClosedTraitExclusionWalk`: 'compiled, not refused as its .test names'; `simpleBig`: prelude 'File simpleBig.fss has 12 errors.', one 'java.lang.ClassCastException'). The stages, the count and the distance, ran neither, as the section says (STAGE_BLIND below).

## 7. Programs run old against new

Each under `timeout -k 5 120`; old by `old-fortress.sh` with a private caches folder, new by the tree's `bin/fortress` with a private copy of its caches.

- `tmp/.../probes/ArrowOfAnyProbe.fss` (`object FnHolder extends Holder[\Any -> ZZ32\]`): old compile 'java.lang.NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null'; new: in the test, PASS.
- `tmp/.../probes/OprMixedProbe.fss` (`OpT[\T, opr ODOT\]`, `Op2[\opr ODOT, opr OTIMES\]`, `Plus extends Combines[\+\]`): old prints `OpT[\ZZ32,+\]` then 'NoSuchMethodError: ... OprMixedProbe$Op2?+,-?$RTTIc.factory()'; new prints `OpT[\ZZ32,+\]`, `Op2[\+,-\]`, `Plus`, `DONE`, as walk does.
- `tmp/.../probes/OprMethodProbe.fss` (`Op[\opr ODOT\](v)` with `opr ODOT(self, ...)`): old 'NoSuchMethodError: ... OprMethodProbe$Op?+?$RTTIc.factory()'; new prints `3`, `DONE`; walk: 'NullPointerException ... finishFunctionalMethods() because "tt" is null' (row 1157).
- `tmp/.../probes/OprBodyProbe.fss` (`a ODOT b` on `ZZ32` in the body): new compile and walk both 'Operator ODOT is not defined.', the static error the specification gives.

## 8. Sentences of the specification

- `Specification/appendices/changes.tex:6615-6617`, before: "Of the static parameters that are not types, \KWD{nat} and \KWD{int} are built; \KWD{bool} is not usable (rows~307 and~761), and a compiled generic object with an \KWD{opr} parameter fails when it runs (row~366)." After (`:6615-6616`): "Of the static parameters that are not types, \KWD{nat} and \KWD{int} are built; \KWD{bool} is not usable (rows~307 and~761)." The clause on bool stays for rung L of run 2.
- `grep -rn '~790\|~396\|~413\|~889\|~368\|~366' Specification --include=*.tex` printed one line on the base, `Specification/appendices/changes.tex:6617`, the clause above, which the change made false and the edit removed; after the edit it prints nothing.
- `Specification/fortress/preamble.tex:105-106`, "\KWD{bool}, \KWD{dim} and \KWD{unit} static parameters; \KWD{opr} static parameters in compiled code", in the list of what is not built: its opr half is no longer true of the forms measured. An object or trait with only opr static parameters, with opr and type parameters, extended at an operator, and one whose opr names its own operator method, each compile and run as the specification gives (section 7). The opr half now fits walk better than the compiled path (row 1157). The gather corrects it; the rung's section did not have it edited.
- The same entry's effect (`changes.tex:6615-6616`) does not name row 1157, walk's departure for an opr that names a method; the gather adds it once the row has its number.
- No Effect of another Appendix I entry names rows 790, 396, 413, 889 or 368.

## 9. Points to report reached

- Each row's fix as made: 790 `NamingCzar.extendsClauseToInterfaces` (`NamingCzar.java:914-916`); 396 `VarCodeGen.LocalMutableVar.pushValue`, `MutableTaskVarCodeGen.pushValue`, `castCellValue` (`VarCodeGen.java:455-462`, `:560`, `:743`); 413 `OverloadSet.generateRTTIfromStaticType`, `isGeneric` (`OverloadSet.java:1912-1922`, `:1941-1942`); 889 `CodeGen.generateTypeReference`, `generateAnyTypeReference` (`CodeGen.java:6693-6700`, `:6755-6756`, `:6784-6785`, `:6809`); 368 `FortressMethodAdapter.visitMethod` (`FortressMethodAdapter.java:262-264`); 366 `MethodInstantiater.rttiReference` (`MethodInstantiater.java:131-136`).
- Each test failing on the base and passing after, the verifier on, and each promotion by its old and new name: section 2 and section 1's list.
- No row turned out not to be small.
- The compiled tracks and the onelibrary track on the final code: section 5, all green.
- The sentence of the specification made false, before and after: section 8.
- Open rows that cite a file edited, beyond the section's, and why each stays (P-180; fork X3). By `ledger.py find --open --cites FILE`: `NamingCzar.java` 675 (triage: medium), 320, 365, 339, 845, 995; `VarCodeGen.java` 641; `OverloadSet.java` 509 (goes), 854 (decision), 448, 495, 496, 499, 538, 699, 724, 851, 1086; `CodeGen.java` 406 (medium), 320, 375, 448, 565, 594, 724, 1054, 1141, 957, 352, 353, 526, 876, 983, 304, 377, 701, 890, 891, 964, 995, 1001, 1055, 1067, 1070, 1082, 1088, 1104, 1106; `MethodInstantiater.java` 408 (goes), 962 (decision), 446. Each stays: the rung fixes no row beyond its section's (fork X3), and none of these is in the triage's small class for this rung; where the triage gives a class it is named.
- The files edited, for STAGE_BLIND: `ProjectFortress/src/com/sun/fortress/compiler/NamingCzar.java`, `compiler/OverloadSet.java`, `compiler/codegen/CodeGen.java`, `compiler/codegen/VarCodeGen.java`, `compiler/nativeInterface/FortressMethodAdapter.java`, `runtimeSystem/MethodInstantiater.java`, `nativeHelpers/privateHelperOps.java`, `Specification/appendices/changes.tex`, the tests of section 1, `explorations/compile-ladder/gate/suite-compiled.tsv`. Beyond those named in the section: `ProjectFortress/tests/XXXOprParamMethodWalk.fss` (a walk test, the home of row 1157) and `suite-compiled.tsv` (step 10 of the brief). `CodeGen.java`, `NamingCzar.java` and `OverloadSet.java` are read by the compiled checker's stages only through the code generator, which the stages do not run.
- Reserved point, a program of the compiled tracks that changes its verdict besides the tests: none. Five programs of the interpreter's suite on the compiled path changed library (section 6).

## 10. Decisions

1. Row 790's repeat dropped in `extendsClauseToInterfaces`, the first kept (fork G1). Not taken: dropping it in a desugarer both paths read; refusing it in the checker. Evidence: `traits.tex` "a set of trait references"; the test passed with no 'Duplicate method'.
2. Row 396's cast changed only for a `TupleType`. Not taken: `generalizedCastTo` for every type, which would change arrow and union locals that run today (`InstantiatingClassloader.java:2440-2465` treats each kind otherwise). Evidence: the two pushValues' `CHECKCAST` at `VarCodeGen.java:550`, `:733` on the base.
3. Row 396's test extended by a read in a forked argument, so that `MutableTaskVarCodeGen.pushValue` runs. Not taken: leaving the task path untested. Evidence: `javap` of `TupleLocalVarCompiled$task0`.
4. Row 413's patch applied as measured (fork G1). Not taken: none weighed.
5. Row 889's `AnyType` case put in one helper, used by all three branches. Not taken: three copies. Not taken either: a case for a nested tuple or arrow element, which no row measures.
6. Row 889's test extended by the arrow form, seen crashing on the old code. Not taken: the tuple form only, which leaves the arrow branch's change untested.
7. Row 368's private methods skipped (fork G1); its other half left to the row, rewritten. Not taken: skipping every unmappable method; naming the method in the message.
8. Row 368's test helper written as a new class of `nativeHelpers/`, with no copyright header (the team wrote none of it). Not taken: adding a private method to an existing helper class, which every library compile reads.
9. Row 366's singleton read (F-39's three lines). Not taken: a factory for an all-opr RTTI class.
10. Row 366's test extended by an object whose opr names its method, which the specification's "Operator Parameters" describes. Not taken: the print only.
11. The walk crash on that form recorded as row 1157 with an expected failure under `tests/` (home 2): the specification settles that the program runs. Not taken: fixing walk, which is no file of this rung.
12. The five programs that passed under the one library moved there in the gate's list, per the list's rule ("The 63 that pass under both run under the one library only"). Not taken: leaving them under the prelude.

## 11. Defects measured, and their homes

- Row 790, the repeated parent: home 1, `compiler_tests/DuplicateExtendsEntry`.
- Row 396, the tuple-typed local: home 1, `compiler_tests/TupleLocalVarCompiled`.
- Row 413, both forms: home 1, `compiler_tests/NatBoundDisp`, `TypeBoundDisp`.
- Row 889, the tuple and the arrow that hold Any: home 1, `compiler_tests/ExtendsGenericAtTupleOfAny`.
- Row 368, the private method: home 1, `compiler_tests/NativeHelperPrivateUnmappedCompiled`. Its other half, a public method with an unmapped type and a message that names no method: home 3, the row rewritten (record.md); no gated test can pass while a public unmapped method stops the import, and the specification is silent.
- Row 366, the all-opr object: home 1, `compiler_tests/OprParamOnlyObjectCompiled`.
- row 1157, walk's crash on an object whose opr names its operator method: home 2, `tests/XXXOprParamMethodWalk.fss`, since `trait-parameters.tex`, "Operator Parameters" settles that it runs; walk crashes, so the harness counts the crash as the expected failure.

## 12. Revival change

### The change

- The team's code generator wrote one JVM interface per `extends` entry (`NamingCzar.java:887-914` on the base), so `object Twice extends { Tr, Tr }` died at class load with 'Duplicate interface name'. It now writes each interface once, at its first place: `compiler_tests/DuplicateExtendsEntry`. Reason: `traits.tex`, "Trait Declarations", reads the clause as a set, and walk runs the program.
- The team's code generator cast a tuple-typed mutable local's value to its element descriptors (`VarCodeGen.java:550`, `:733` on the base): 'ClassFormatError: Illegal class name'. It now casts to the boxed tuple class: `compiler_tests/TupleLocalVarCompiled`.
- The team's dispatcher could not emit an arm bounded by a sized or a type instance (`OverloadSet.java:1904-1941` on the base): the compile stopped or the load died. Both now dispatch: `compiler_tests/NatBoundDisp`, `TypeBoundDisp`.
- The team's code generator crashed on `Any` inside a tuple or an arrow static argument of an `extends` clause (`CodeGen.java:6748`, `:6775` on the base). It now emits `Any`: `compiler_tests/ExtendsGenericAtTupleOfAny`. The skill's `compiler.md` says "With a tuple that holds `Any` there, the code generator crashes" (its "What the compiled path cannot compile yet"); that is no longer so.
- The team's wrapper generator wrapped a helper class's private methods and refused the import for a private method's unmapped type (`FortressMethodAdapter.java:257-272` on the base). It now skips private methods: `compiler_tests/NativeHelperPrivateUnmappedCompiled`. The skill's `compiler.md`, "Natives", says "The wrapper generator wraps every method of a class that it is given, the private methods too ... also a private method"; that holds now for public methods only.
- The team's run time called a factory that an all-opr instance's RTTI class lacks (`MethodInstantiater.java:129-132` on the base): `Op[\+\]()` died with 'NoSuchMethodError'. It now prints `Op[\+\]`, and an opr that names an operator method runs that method: `compiler_tests/OprParamOnlyObjectCompiled`. Reason: `trait-parameters.tex`, "Operator Parameters". Walk still crashes on the method form: `tests/XXXOprParamMethodWalk.fss`.

### Provenance

Rows 790, 396, 413, 889, 368 (its private half) and 366, by fork G1 of climb batch 37's record (`explorations/coordinator/CLIMB-BATCH-37.md:487-502`) and P-180; rung G of climb batch 37.
