# Rung S of climb batch 39b: the pair subscript and a whole-array assignment, a size made at run time, a closure's capture, a generic cover and an arm's cast

- problem: the compiled ladder on run 1's landing, whose first walls are R-1171 for 19 programs and R-1173 for 10 (`explorations/compile-ladder/plan-39/probes/ladder-after-run-1.md:144`), and the rows R-1363, R-1335 with R-983, R-1333 and R-1364 that the batch record gives this rung (`explorations/coordinator/CLIMB-BATCH-39.md:949`).
- spec: `Specification/basic/trait-parameters.tex:124-133` (a value of a `comprises … where [\nat n\]` trait instantiates the parameter at its own size, for R-1173); `basic/expressions/method-invocation.tex`, "Dotted Method Invocations" (R-1171, R-1363); `basic/expressions/function.tex`, "Function Expressions" (R-1335, R-983); `basic/components/source-code.tex`, "Export Statements" (R-1333); `basic/overloading.tex`, "Overloading Resolution" (R-1364).
- precedent: a dispatch method's generic arm instantiated at run time through `RTHelpers.loadClosureClass` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1799-1863`); the class loader's method at a tuple's elements (`ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java:109-165`); rung G's bridges of a later supertrait (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1335`); the magic method `CONST.Nat` for a size read as a value (`ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:236`); the export check's instance of a generic cover (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/ExportChecker.scala:647`).
- deviation: the elements method is also declared in the trait's interface, where the class loader writes none, since a call through the interface names it (`CodeGen.java:6644`).
- deviation: a static argument that names the enclosing generic's static parameters reaches the run-time instantiation through a new magic method `CONST.RTTI`, beside the team's `hash`, `String` and `Nat` (`MethodInstantiater.java:64`, `:248`).
- deviation: a type naming an opened size is written at its lowest supertypes naming none, of those the one with most static arguments; the fork names "its nearest supertype" without a rule among several (`CodeGen.java:9489`).
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1130`; `ProjectFortress/src/com/sun/fortress/compiler/codegen/FreeVariables.java:106`; `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2103`; `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:248`; `Specification/appendices/changes.tex:1738`.

One launch worked this rung. The worktree was seeded with `seed-worktree.sh` (exit 0, no warning that the copied build is the base's); the branch `wip/rung-compiled-pair-read-run-size` was cut from `c065187c33`, whose code equals the base build's `ed7fe1a9a3` (`git diff --name-only ed7fe1a9a3 c065187c33 -- Library ProjectFortress/LibraryBuiltin ProjectFortress/src ProjectFortress/astgen build.xml ProjectFortress/tests ProjectFortress/compiler_tests ProjectFortress/one_library_tests` printed nothing). The seeded `caches-one` held no jars; the one library was compiled into it with `OneLibraryComponents.test` before any test ran.

## Commits

| commit | row | files |
|---|---|---|
| `42541944bb` | R-1171 | `CodeGen.java`; `one_library_tests/OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix` |
| `82a40f4db1` | R-1363 | `CodeGen.java`; `one_library_tests/OneLibraryRunWholeVectorAssign` |
| `9577089e4f` | R-1335, R-983 | `FreeVariables.java`; `one_library_tests/OneLibraryRunClosureSizedCapture` |
| `3e09011435` | R-1333 | `CodeGen.java`; `compiler_tests/GenericCoverCall`, `GenericCoverCallLink`, `GenericCoverCallApi.fsi`, `.fss` |
| `88330a09f3` | R-1364 | `OverloadSet.java`; `one_library_tests/OneLibraryRunSeqOverStrings` |
| `2ac58ab65c` | R-1364's probe | `compiler_tests/XXXOprArmDispatch` (NEW-S-1), `tests/XXXGenericArmBoolOprWalk.fss` (NEW-S-2) |
| `43093e1cdd` | R-1173 | `CodeGen.java`, `MethodInstantiater.java`; `compiler_tests/NatOpenRun` and `NatOpenRunLink` (promoted from `XXXNatOpenRun`); `one_library_tests/OneLibraryRunArrayRunTimeSize`, `OneLibraryRunListGrow` |
| `4fc625221f` | R-1173's sentence | `Specification/appendices/changes.tex` |
| `ac5c0f3140` | R-1173, any number of parameters | `CodeGen.java`; `OneLibraryRunArrayRunTimeSize` gains a call of seven parameters |

## What changed and why

**R-1171, the read at the pair's elements.** The read `m[i,j]` names `_{_}(FZZ32, FZZ32)` on the receiver's class, the compiled convention for a parameter of a declared tuple type (F-378). `Array2` fixes `ReadableArray`'s index at `(ZZ32,ZZ32)` by its `extends` clause, so `ReadableArray`'s `opr[i:I]` is the boxed `_{_}(Tuple⟦FZZ32,FZZ32⟧)` there, and the class loader writes the method at the elements only in a class that it instantiates at a tuple, never in an interface (`Instantiater.visitMethod`, `runtimeSystem/Instantiater.java:119-165`). The base's interface `Array2⟦T,b0,s0,b1,s1⟧` holds no `_{_}(FZZ32, FZZ32)` (javap of the base's `fortress.FortressLibrary.jar`), and its dispatch method `_{_}(Any)` calls one in its pair arm. `tupleElementsMethods` (`CodeGen.java:1421`) gives, for each dotted method without static parameters of its own, of one parameter whose declared type is no tuple type and whose instance in the trait or object is a tuple, where no declaration of the name that the type has takes the tuple's elements (so `Array2`'s own `offset(t1:(ZZ32,ZZ32))` keeps its own method), a method at the elements that makes the tuple (`makeTupleOfSpecifiedType`) and calls the boxed method on `self`: abstract in the trait's interface (`forTraitDecl`, `:6644`), with a body in each class that does not reach the declaration through its first supertrait (`dumpMethodChaining`, `:1130`), so `Matrix`'s class, which extends `AnyMatrix`'s, writes it, and `__DefaultMatrix` and a program's `PView` inherit it. Every method is a bridge of `CodeGenClassWriter` (a class's own method of the name and descriptor wins).

**R-1363, the plain narrowing bridge.** `ReadableArray1` extends `{ Indexed1, Rank1, ReadableArray }`, so `Array1`'s class extends `Indexed1`'s and reaches neither `ReadableArray`'s class, which holds `Indexed _{_}(TrivialOpenRange)`, nor `Array`'s, which holds `ReadableArray _{_}(TrivialOpenRange)`; `Array`'s `opr[r:Range[\I\]]:=` reads `a[#]` through `Indexed` (`Library/FortressLibrary.fss:2466-2470`). `laterSupertraitBridges` (`CodeGen.java:1335`) now writes a third kind beside the generic narrowing finder and the tuple-joining bridge: where the lowest declaration below `d` at `d`'s parameter types is not reached through the first supertrait and narrows `d`'s return type, a trait type of another name strictly below `d`'s (`narrowsReturnType`, `:1394`), the forwarder from `d`'s descriptor to it. With it, the test's run passed the bridge and stopped at R-1173 (below); it passes after R-1173's fix.

**R-1335 and R-983, the capture.** `FreeVariables` collected every `Id` of a closure's body, those inside types too: the static parameters `n`, `r` and `v` of each numeral's coercion in a called function's arrow type, and the sizes of every expression's type. `getFreeVars` then captured each local in scope of such a name, read or not, and gave the closure's constructor that local's type, whose size the class, named by the body's `FreeVarTypes`, did not have: 'NoSuchMethodError: … fn@8\!7-16⟦3⟧.<init>(…Vector⟦FRR64,3⟧, …Vector⟦FRR64,…'. A static parameter, a type variable and a size or boolean reference now give no name (`FreeVariables.java:106-127`). The closure of the test's first loop takes `e` alone, `fn@8\!7-16⟦a⟧(Vector⟦FRR64,a⟧)`, and that of its second, which reads `u: Vector[\RR64,b\]`, is `fn@17\!7-16⟦a,b⟧(Vector⟦FRR64,a⟧, Vector⟦FRR64,b⟧)` (javap of the test's jar): a read local's sizes already name the class through the reference's type, so the fork's second half needed no edit of `getFreeVars` (decision 3).

**R-1333, a generic cover.** `apiDeclarationAbove` answers null where the uncovered declaration above is generic (`plainForCover`), and the call named the dropped `f(FZZ32)`, which the component lacks. Where it is generic, without a varargs parameter, and the dropped one is plain, `coveredApiGenericCallTarget` (`CodeGen.java:2152`) solves the static arguments at which the generic takes the dropped declaration's parameter types, as the export check solves the cover's return clause (`TypeSchemaAnalyzer.subEDsolution`, `ExportChecker.scala:647-665`), and the call (`callStaticSingleOrOverloaded`, `:2111`) names the generic's template at them, as a call that wrote them would (`forFunctionalRef`), casting the answer back where the ranges differ. `apiDeclarationAbove` is unchanged: a dispatch method's arm (`OverloadSet`'s `CallTargets.above`) and `forwardToMember` still read plain declarations only, a limit that no run shows.

**R-1364, the arm's cast.** `armResultIsCastToRange` read only the arm's own static parameters (`namesStaticParameter(f_return, f.getF().staticParameters())`), and `MappedGenerator[\E,F\]`'s `seq(self): SimpleMappedSeqGenerator[\E,F\]` (`Library/FortressLibrary.fss:4060`) names its trait's; the dispatcher cast its answer to the return type at the dispatcher's `E`. It now reads a functional method's trait's static parameters beside its own (`armStaticParameters`, `OverloadSet.java:2117`).

**R-1173, a size made at run time.** The checker opens a value of `NatParam` to a fresh size `n#k` (F-270), which the code generator wrote into the callee's class name, so the class loader looked for `n#89$RTTIc`. `openedSizeCall` (`CodeGen.java:9279`), called from `emitFnApp` (`:9548`) where a call's static arguments hold an opened size (`Formula.isOpenedSize`): evaluates the arguments at their types with a type that names an opened size written at its nearest supertype naming none (`supertypeNamingNoOpenedSize`, `:9489`; probe A's first stop, a cast to `N[\n#94\]`); stores them; loads the callee's template, named as `forFunctionalRef` names it at empty static arguments, through `RTHelpers.loadClosureClass` with each static argument's descriptor; applies it through the arrow of Object parameters; and casts the answer to its range so written. The descriptors: an opened size's from the argument whose parameter type is a trait at it (`getRTTI`, then the trait's static-parameter getter at its place); a static argument that names the enclosing generic's static parameters, a type variable or a size, from `CONST.RTTI⟦…⟧`, a new magic method that the class loader replaces, in the instantiated template, by the instance's descriptor through its own `rttiReference` (`MethodInstantiater.java:64`, `:248-251`; probe A's second stop, `E$RTTIc`); a literal size from `RTTIsize.of`; a closed trait type from its descriptor class or factory (`rttiOfStaticArg`, `:9432`). More than six descriptors go in an array, as `OverloadSet` passes them (`ac5c0f3140`, after the ladder's `V20Heads`, whose `headsN` takes seven parameters, still died at `n#1$RTTIc`). A call it does not take keeps the old naming: an opened size inside a type argument, a `bool` or `opr` static argument, a size expression, a varargs parameter.

## The tests: failing on the base, passing after

Each failing run is through the harness on the base's code, in a run that ended before the first build of an edit (`junit.sh`, `climb-batch-N/merged-tests/`), the line printed by the Bash call first:

    Expected failure: OneLibraryRunMatrixRead's run red, NoSuchMethodError on Matrix⟦FRR64,3,4⟧ (or Array2⟦...⟧).\=_\{_\}(FZZ32, FZZ32)
    ... (one line for each of the seven one-library tests)
    FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh base ProjectFortress/one_library_tests OneLibraryRunMatrixRead.test OneLibraryRunViewBelowMatrix.test OneLibraryRunWholeVectorAssign.test OneLibraryRunClosureSizedCapture.test OneLibraryRunSeqOverStrings.test OneLibraryRunArrayRunTimeSize.test OneLibraryRunListGrow.test   (08:11:47Z)
    Caused by: java.lang.NoSuchMethodError: '…FRR64 fortress.FortressLibrary$\=Matrix?…FRR64,3,4?.\=_\{_\}(…FZZ32, com.sun…
    Caused by: java.lang.NoSuchMethodError: '…FRR64 OneLibraryRunViewBelowMatrix$PView?12,2,3?.\=_\{_\}(…FZZ32, …FZZ32)'
    Caused by: java.lang.AbstractMethodError: Receiver class fortress.FortressLibrary$\=__DefaultVector?…FRR64,3? does not define or inherit an implementation of the resolved method 'abstract fortress…
    Caused by: java.lang.NoSuchMethodError: 'void OneLibraryRunClosureSizedCapture$\=fn@8\!7-16?3?.<init>(fortress.FortressLibrary$\=Vector?…FRR64,3?, …
    Caused by: java.lang.ClassCastException: class fortress.FortressLibrary$\=SimpleMappedSeqGenerator?…FZZ32,fortress\|FortressLibrary\%String? cannot be cast to …
    Caused by: java.lang.NoClassDefFoundError: n#89$RTTIc          (OneLibraryRunArrayRunTimeSize)
    Caused by: java.lang.NoClassDefFoundError: n#97$RTTIc          (OneLibraryRunListGrow)
    Tests run: 14,  Failures: 7,  Errors: 0

    Expected failure: GenericCoverCallLink green (links); GenericCoverCall's run red, NoSuchMethodError on GenericCoverCallApi's f(FZZ32)
    Expected failure: NatOpenRunLink green (links); NatOpenRun's run red, VerifyError: NatParamT not assignable to Nt⟦n#3⟧ (the checker's opened size in a class name)
    ONE_JVM=1 junit.sh base ProjectFortress/compiler_tests GenericCoverCallLink.test GenericCoverCall.test NatOpenRunLink.test NatOpenRun.test   (08:12:21Z)
    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 GenericCoverCallApi.f(com.sun.fortress.compiler.runtimeValues.FZZ32)'
    Type 'NatOpenRun$NatParamT' (current frame, stack[1]) is not assignable to 'NatOpenRun$Nt?n#3?'
    Tests run: 6,  Failures: 2,  Errors: 0

`NatOpenRun` was promoted before the edit: `git mv XXXNatOpenRun.fss NatOpenRun.fss`, `XXXNatOpenRun.test` to `NatOpenRun.test` (`link`, `run`, `run_out_contains=PASS`), `NatOpenRunLink.test` to `tests=NatOpenRun`; the component renamed and its `println("REACHED")` dropped. The case of seven parameters added to `OneLibraryRunArrayRunTimeSize` with `ac5c0f3140` was run on the base's code through `old-fortress.sh … junit` with the one library compiled into a private caches folder:

    Expected failure: on the base's code, OneLibraryRunArrayRunTimeSize's run red, NoClassDefFoundError: n#k$RTTIc at its first case
    FORTRESS_LIBRARY=one old-fortress.sh /home/user/fortress-base39b <tree>/tmp/old-caches-one junit …/OneLibraryComponents.test …/OneLibraryRunArrayRunTimeSize.test
    Caused by: java.lang.NoClassDefFoundError: n#89$RTTIc
    Tests run: 16,  Failures: 1,  Errors: 0

Each row's own run after its edit, and the last run after the last change of code (`ac5c0f3140`), are in "The whole tracks" below.

| row | after its edit (junit.sh, label) | verdict |
|---|---|---|
| R-1171 | `r1171`, OneLibraryComponents, MatrixRead, ViewBelowMatrix | 'OK (18 tests)' |
| R-1363 | `r1363`: WholeVectorAssign past the bridge, at R-1173: 'NoClassDefFoundError: n#102$RTTIc' in `Array1⟦FRR64,0,3⟧$DefaultTraitMethods.\=_\{_\}` (`FortressLibrary.fss:2716`) | 'Tests run: 22, Failures: 1' |
| R-1335 | `r1335`, ClosureSizedCapture, MatrixRead, VectorSum; `r1335p` LocalBindingForkedNumeralCompiled | 'OK (20 tests)', 'OK (2 tests)' |
| R-1333 | `r1333`, GenericCoverCall pair, CoverWiderApi, CoverWiderCall, CoverWiderArm, CrossComponentDispatchGeneric | 'OK (13 tests)' |
| R-1364 | `r1364`, SeqOverStrings, CovariantAppend; `r1364p` GenericBesidePlainStatic, DispatchMethodArmRungG, OverloadReturnObjectDomain | SeqOverStrings and CovariantAppend 'Passed'; 'OK (7 tests)' (`OneLibraryRunVarargs.test` failed 'Could not load OneLibraryVarargsCount': named without its compile test `OneLibraryVarargsCount.test`) |
| R-1173 | `r1173`, ArrayRunTimeSize, ListGrow, WholeVectorAssign, MatrixRead; `r1173p` NatOpenRun pair | 'OK (22 tests)', 'OK (3 tests)' |
| R-1173, `ac5c0f3140` | `r1173b`, all seven one-library tests; ladder.sh V20Heads | 'OK (28 tests)'; 'V20Heads … stage=passes' |

The XXX tests of R-1364's probe, `compiler_tests/XXXOprArmDispatch` (the first XXX test of this rung, run twice) and `tests/XXXGenericArmBoolOprWalk`:

    Expected failure: XXXOprArmDispatch's compile throws ClassCastException (NamedOp cannot be cast to Id); the harness reports the expected exception, green
    junit.sh xxx1 …/compiler_tests XXXOprArmDispatch.test:  OK Saw expected exception / OK (1 test)
    Expected failure: with the opr static parameter made a type parameter for one run, the compile passes and the harness reports the XXX test red
    junit.sh xxx1c …:  AssertionFailedError: Saw wrong failure. compile / Tests run: 1,  Failures: 1   (file restored, cmp equal)
    Expected failure: under walk XXXGenericArmBoolOprWalk prints FAIL at its first assertion (the plain pickB runs); the harness reports the XXX test green
    harness-one.sh …/tests/XXXGenericArmBoolOprWalk.fss:  FAIL: a ZZ32: 1 =/= a ZZ32: 2; … / OK Saw expected exception / OK (1 test)

(A first attempt at the red run removed only the generic `pick`: the compile still crashed, at `OpBox`'s `tag()`, which showed NEW-S-1's second form.)

## R-1364's probe at a `bool` and an `opr` static parameter

Scratch programs, each given below by its declarations, run under walk and compiled and run with the prelude on the rung's tree after R-1364's fix, each under `timeout -k 5 120`; the two that the tests keep are `compiler_tests/XXXOprArmDispatch.fss` and `tests/XXXGenericArmBoolOprWalk.fss`:

    BoolArm  (pick(x: Shape): Shape = x beside pick[\bool b\](x: BoolBox[\b\]): BoolBox[\b\] = x)
      walk: REACHED / PASS
      compile: BoolArm.fss:8:7-11: Static argument inference for the bool static parameter b is not supported by the type checker.
    OprArm   (the same at [\opr ODOT\], OpBox[\+\])
      walk: REACHED / PASS
      compile: Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id
               at com.sun.fortress.scala_src.useful.SNodeUtil$.$anonfun$alphaRenameTypeSchema$1(SNodeUtil.scala:197)
               at com.sun.fortress.scala_src.types.TypeSchemaAnalyzer.subtypeEDInner(TypeSchemaAnalyzer.scala:167)
               at com.sun.fortress.scala_src.overloading.OverloadingOracle.lteq(OverloadingOracle.scala:71)
    XXXOprArmDispatch / BoolArmTag / TypeArmTag  (the generic arm returns its argument, the plain one a Plain(); tag() tells them apart)
      opr:  walk 'FAIL: a ZZ32: 1 =/= a ZZ32: 2'; compile: the same ClassCastException
      bool: walk 'FAIL: a ZZ32: 1 =/= a ZZ32: 2'; compile: the bool refusal
      type parameter: walk PASS; compile, run: PASS
    OprMin1  (object OpBox[\opr ODOT\]() extends Shape with tag(), no overloading): walk 'PASS 3'; compile: the same ClassCastException
    OprMin2  (pick(x: Shape): ZZ32 = 1 beside pick[\opr ODOT\](x: OpBox[\ODOT\]): ZZ32 = 3): walk 'PASS 1'; compile: the same ClassCastException

So the dispatcher fails before the cast on both forms: the bool arm at R-307's refusal, the opr one at a crash that no row held, NEW-S-1, which also stops an object with an `opr` static parameter that implements a trait's method; and walk runs the plain declaration where the generic one in a `bool` or `opr` parameter is more specific, NEW-S-2. `namesStaticParameter` is unchanged: no run reaches an arm whose cast would read a `BoolRef` or `OpArg`. The tests left: `compiler_tests/XXXOprArmDispatch` (NEW-S-1) and `tests/XXXGenericArmBoolOprWalk` (NEW-S-2); the bool refusal is R-307's, whose whole new line `record.md` gives.

## The ladder

`explorations/compile-ladder/plan-38/probes/ladder.sh . <the 29 programs>` on the rung's final code, `ac5c0f3140`, after the tracks, with the one library's fourteen jars in the tree's `caches-one`: each program under walk, then linked under `FORTRESS_LIBRARY=one` and run with the verifier on. Every line reads `walk=0 compile=0 run=0 same=yes stage=passes`, as

    L07Mat2 walk=0 compile=0 run=0 same=yes stage=passes
    W04Forward walk=0 compile=0 run=0 same=yes stage=passes
    V20Heads walk=0 compile=0 run=0 same=yes stage=passes

and the log's last line, `EXIT=1`, is the script's status of its last check, as the note on run 1's ladder explains (`ladder-after-run-1.md`, section 1). An earlier run of the same 29 on `43093e1cdd` (before `ac5c0f3140`) passed 28; `V20Heads` died at 'NoClassDefFoundError: n#1$RTTIc' (`V20Heads.fss:36`), its `headsN` of seven parameters past the first commit's limit of six, which `ac5c0f3140` lifts. No program of these 29 still fails, so none has a first wall to report. The ladder's other 46 programs were not run.

| rung | program | before (`ladder-after-run-1.md`, section 2) | after, at `ac5c0f3140` |
|---|---|---|---|
| 7 | `L07Mat2` | run, R-1171 | runs, its output walk's |
| 16 | `L16MatMul` | run, R-1171 | runs, its output walk's |
| 17 | `L17MatT` | run, R-1171 | runs, its output walk's |
| 30 | `V13Transpose` | run, R-1171 | runs, its output walk's |
| 32 | `V15TransposeOp` | run, R-1171 | runs, its output walk's |
| 35 | `V18Row` | run, R-1171 | runs, its output walk's |
| 41 | `V24PlusPlanes` | run, R-1171 | runs, its output walk's |
| 53 | `W04Forward` | run, R-1171 | runs, its output walk's |
| 21b | `V04bMatSized` | run, R-1171 | runs, its output walk's |
| 29b | `V12bDiagSized` | run, R-1171 | runs, its output walk's |
| 32b | `V15bTransposeOpApi` | run, R-1171 | runs, its output walk's |
| 34b | `V17bViewSized` | run, R-1171 | runs, its output walk's |
| 38b | `V21bUnheadsSized` | run, R-1171 | runs, its output walk's |
| 40b | `V23bBatchedSized` | run, R-1171 | runs, its output walk's |
| 42b | `V25bRowsSized` | run, R-1171 | runs, its output walk's |
| 43b | `V26bRows2Sized` | run, R-1171 | runs, its output walk's |
| 46b | `V29bGatherSized` | run, R-1171 | runs, its output walk's |
| 47b | `V30bOnehotSized` | run, R-1171 | runs, its output walk's |
| 48b | `V31bPickSized` | run, R-1171 | runs, its output walk's |
| 18 | `V01Vec` | load, R-1173 | runs, its output walk's |
| 19 | `V02Zeros` | load, R-1173 | runs, its output walk's |
| 20 | `V03Keys` | load, R-1173 | runs, its output walk's |
| 21 | `V04Mat` | load, R-1173 | runs, its output walk's |
| 34 | `V17View` | load, R-1173 | runs, its output walk's |
| 37 | `V20Heads` | load, R-1173 | runs, its output walk's |
| 38 | `V21Unheads` | load, R-1173 | runs, its output walk's |
| 46 | `V29Gather` | load, R-1173 | runs, its output walk's |
| 47 | `V30Onehot` | load, R-1173 | runs, its output walk's |
| 48 | `V31Pick` | load, R-1173 | runs, its output walk's |

## The whole tracks

Run once on the final code, `ac5c0f3140` (no change of code followed), detached, one after the other; the build at their start kept both caches folders ('Caches … default_repository/caches kept', '… caches-one kept'). Machine: 4 CPUs, Intel Xeon Processor @ 2.30 GHz, OpenJDK 25, `FORTRESS_THREADS=4` in the tracks, another rung's agent running beside them.

    ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 143.28 sec      (library)
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 214.01 sec     (othercompiler)
        [junit] Tests run: 2025, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 710.323 sec   (compiler)
    BUILD SUCCESSFUL
    Total time: 11 minutes 57 seconds
    ant testOneLibrary
        [junit] Tests run: 131, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 267.552 sec
    BUILD SUCCESSFUL
    Total time: 4 minutes 30 seconds

The rung's tests are in them, the last runs after the last change of code: `compiler_tests/GenericCoverCall` and `NatOpenRun` 'Passed' with their links 'OK', `XXXOprArmDispatch` 'OK Saw expected exception'; `OneLibraryRunMatrixRead`, `OneLibraryRunViewBelowMatrix`, `OneLibraryRunWholeVectorAssign`, `OneLibraryRunClosureSizedCapture`, `OneLibraryRunSeqOverStrings`, `OneLibraryRunArrayRunTimeSize` and `OneLibraryRunListGrow` 'Passed'. `tests/XXXGenericArmBoolOprWalk` ran through `harness-one.sh` after its commit, with no change of walk's code ('OK Saw expected exception'). The rung changes no Java or Scala of the checker, of walk or of a shared phase, so `ant testSystem` is the gate's; the four-thread atomic runs are not asked: the edits touch no transaction, top-level mutable state or first load.

## The interpreter's suite on the compiled path

The rung's change is on the compiled path, so after the last edit the programs of `ProjectFortress/tests/` that the gate's list does not hold and that its change can make pass were tried, each under both libraries: every one whose run stopped at the link or the run in the count of 2026-11-24 (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`, phase `link` or `run`), and three newer programs that read matrices (`Array2ShiftedSlice`, `SizedScalarExtensionWalk`, `XXXMatrixScalarOwnNumberType`): 115 programs, 230 lines.

    explorations/coordinator/tools/suite-compiled/run.sh <that list> - <work> <out>
    (verdicts.tsv: 16 PASS, 214 FAIL; EXIT=1, since every line of a list passed as its first argument counts as listed)

Fifteen programs pass, `NatOpenWalk` under both libraries and the rest under the one library alone; each is added to `explorations/compile-ladder/gate/suite-compiled.tsv` under `one`: `Array2SliceAtNonzeroBase`, `ArrayFactoryAbstractNumber`, `ArrayInferredElementVectorWalk`, `BigMinMax`, `GeneratorNullPointer`, `GeneratorSize`, `NatOpenWalk`, `NumberOwnTypeArrayWalk`, `RangeSubscriptPositions`, `anyLenArray`, `atomicArrayOps`, `conditionalGenerator`, `generatedExpr`, `multiGenFor`, `objectExprMystery`. Each is judged by its own verdict (P-103); the rung did not run them on the base's code, so which of them its change made pass, and which an earlier landing, is not measured. The list then holds 345 programs; no listed program was run here.

## Where the fix belongs, and the precedent search

The map (`explorations/coordinator/map/modules-and-phases.md`, B.11 the runtime) and the batch record put each fix in the code generator, its dispatch methods and the class loader, which the brief's file list gives. Precedents followed: for R-1171, F-378's two bridges, the code generator's `tupleElementsBridge` and the class loader's elements method in `Instantiater.visitMethod`, whose rule (a method whose template's one parameter the instance makes a tuple) `tupleElementsMethods` applies to a type that fixes the tuple by its `extends` clause; rung G's forwarding of a later supertrait's bridges, whose first-supertrait test (`viaFirst`) it reuses. For R-1363, the generic narrowing finder and the tuple-joining bridge in `laterSupertraitBridges`, two sites, beside which the plain kind is the third. For R-1173, `OverloadSet`'s generic arm (`:1799-1863`), the only other site that instantiates a template at run time, followed in its table, its template name, its descriptor arguments (six as arguments, more in an array), its Object arrow and its apply; probe A's patch `explorations/compile-ladder/plan-40/probes/rehearsal/hack-R-1173.patch` for the carrier's getter and the supertype without the opened size; `CONST.Nat` (`MethodInstantiater.java:236-247`), the one magic method that the code generator writes for a static parameter of the enclosing code, beside which `CONST.RTTI` is the second. For R-1333, the existing cover call two lines above it and the export check's own solution of the cover's instance. For R-1364, `OverloadSet.staticParametersOf`, which concatenates a functional method's trait's and own static parameters for the dispatcher's signature.

## What the specification settles

Each of the six rows has its answer in the text: the read and the whole-array assignment are dotted method calls (`method-invocation.tex`), a function expression captures the variables its body reads (`function.tex`), the export rule's cover (P-182, F-444) holds at the call's instance (fork K2's reading), the most specific declaration runs (`overloading.tex`), and a `NatParam` value instantiates `n` at its own size (`trait-parameters.tex:124-133`). No row was CONTESTED.

## Sentences of the specification made false

- `Specification/appendices/changes.tex:1738-1740`, before: "The code generator compiles such a trait, but does not yet read a size off an argument at a call: a compiled call that opens a value of the trait to its size fails the JVM's verification (row~307)." After (`4fc625221f`, the rung's own lines): "The code generator compiles such a trait, and a compiled call that opens a value of the trait to its size instantiates the called function when the call runs, at the size read off that value; before 9~December 2026 the call named the opened size in the classes that it loads, and failed at load (row~1173)." Shown by `compiler_tests/NatOpenRun`.
- `Specification/appendices/changes.tex:4944-4949` (the export rule's entry, not this rung's lines; for the gather): "A compiled call that names an exported declaration that the component meets only by a wider declaration names instead the exported declaration above it that no other covers, …; a call where either declaration is generic, has a varargs parameter or a tuple parameter, or is a functional method does not yet, though no run shows one." False now for a direct call where the declaration above is generic, and its "no run shows one" was false before (R-1333's run). Proposed: "…; a direct call where the declaration above is generic names it at the instance that the covered declaration's parameter types give it (row~1333); a dispatch method's arm there, and a call where either declaration has a varargs parameter or a tuple parameter or is a functional method, does not yet, though no run shows one."
- `grep -rn '~1171\b\|~1363\b\|~1173\b\|~1335\b\|~983\b\|~1333\b\|~1364\b\|row~307\b' Specification --include=*.tex` printed three lines: `changes.tex:1740` (rewritten above), and `changes.tex:6708` and `basic/inference.tex:515`, which cite R-307 for its `bool` case: they stand, and the probe above confirms the refusal.

## Points to report reached

- Each row's fix as made, by file and member: R-1171, `CodeGen.tupleElementsMethods` (new), its calls in `dumpMethodChaining` and `forTraitDecl`, and `makeTupleOfSpecifiedType(MethodVisitor, Type)` (new overload); R-1363, `CodeGen.laterSupertraitBridges` and `narrowsReturnType` (new); R-1335 and R-983, `FreeVariables.forStaticParam`, `forVarType`, `forIntRef`, `forBoolRef` (new); R-1333, `CodeGen.callStaticSingleOrOverloaded`, `GenericCover` and `coveredApiGenericCallTarget` (new); R-1364, `OverloadSet.armResultIsCastToRange` and `armStaticParameters` (new); R-1173, `CodeGen.emitFnApp`, `openedSizeCall`, `sizesAndTypesOnly`, `namesOpenedSize`, `rttiOfStaticArg`, `namesStaticParameterOfContext`, `supertypeNamingNoOpenedSize` and `below` (new), and `MethodInstantiater.RTTI_METHOD` with its branch in `visitMethodInsn`.
- Each test failing on the base and passing after: the table above. The expected failure promoted: `compiler_tests/XXXNatOpenRun` to `NatOpenRun` (with `NatOpenRunLink`).
- Rows not small: none; each of the six landed. R-1173's limits are listed under "What changed and why".
- The ladder: section "The ladder".
- R-1364's probe: section "R-1364's probe"; the tests and rows it left: `XXXOprArmDispatch` (NEW-S-1), `XXXGenericArmBoolOprWalk` (NEW-S-2), R-307's new line.
- Lines of a test whose asserted value changed: none. `NatOpenRun.fss` lost `println("REACHED")` (the XXX form's mark) and its component's prefix; its `assert(Opener.opened(), 3, …)` stands.
- Sentences of the specification made false: section above.
- Open rows that cite a file edited, beyond the section's: listed under "Open rows of the files edited".
- Files edited (STAGE_BLIND): `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/FreeVariables.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java`, `Specification/appendices/changes.tex`; and tests. All five are in the section's file list; no file beyond it. No stage runs (the section: none; every edited path is the code generator, its dispatch methods, the run time or the specification).
- A program of the compiled tracks that changed its verdict besides the rung's tests: none. Both tracks report no failure on the final code, so no plain test failed and no `XXX` test of theirs lost its expected failure.

## Open rows of the files edited (P-180, fork X3)

`ledger.py find --open --all --cites FILE` on the rung's tree. Beyond the rows the rung closes:

- `CodeGen.java`, 45 open rows: the planner's reading holds for each (`explorations/coordinator/CLIMB-BATCH-39.md:1368-1381`): R-375, R-353, R-1245, R-304, R-1203, R-1204, R-701, R-1255 (constructs without a case); R-1088, R-1217, R-1218, R-1219, R-1251 (the type assumption's forms); R-964, R-1067, R-1070, R-526, R-890, R-891 (`typecase` and `try`); R-1055 (the tuple convention at a constructor of one value); R-1257, R-1310, R-1300 (dispatch across components or at written static arguments); R-1106, R-1230, R-565, R-594 (generic overrides and functional methods); R-957, R-876 (settled, not small, runs 3 and 4); R-406, R-1328, R-352, R-377, R-320, R-1082 (not the code generator's); R-448, R-1001 (sites of their own); R-995 (no program shows it); R-1344, R-1345 (top-level initialisers); R-1349 (run 4's rung E); R-1357 (climb batch 40); R-1280 (a declaration of a trait not below the inherited one, which F-455 gives as a limit of rung G's bridges; not this rung's).
- `FreeVariables.java`: R-983 only, closed here.
- `OverloadSet.java`: R-509 (deliberate), R-854 and R-851 (CONTESTED), R-538, R-499 (phase 5's dispatcher), R-724, R-448, R-1086, R-1228 as the planner reads them; R-1353 (a generic arm at a pair, climb batch 40).
- `MethodInstantiater.java`: R-962 (run 3's rung D), R-408 and R-446 (run 3's rung O).

## Decisions

1. **The elements method in the type that fixes the tuple, not at the call.** Ways not taken: probe A's change at the call (`callTakesTupleBoxed`), which leaves a dispatch method's pair arm, that names the method at the elements, dying; a library declaration `opr[x:ZZ32,y:ZZ32]: T` in `Array2`, which edits the library for a code generator's defect and leaves a program's own type that fixes a tuple below a generic trait. Fork S2 names this way. The rule covers every one-parameter method, as the class loader's does, not only the subscript; in the library it writes six methods, the subscript at the elements in `Array2`'s, `Array3`'s and `Matrix`'s interfaces and classes, since their other one-parameter methods at the index have their own declarations at the elements. A comparison of the methods of the one library's `fortress.FortressLibrary.jar` compiled by the base's code (the private caches folder of the old run above) and by the rung's (`ac5c0f3140`), by a constant-pool reader of each class file: 11,715 methods before, 11,842 after, 127 added and none removed; besides the six, 121 plain narrowing bridges (R-1363's kind) in 19 classes, `Vector`, `Matrix`, `Array3` and `Array2` holding 16, 16, 15 and 15 of them.
2. **The plain narrowing bridge only between trait types of different names.** Where both return types name one trait, or a type variable, two instances could make the two descriptors equal, a `ClassFormatError` (the comment of `narrowingBridges`, `CodeGen.java`, which leaves out such pairs for the same reason). Way not taken: any strict narrowing.
3. **No edit of `getFreeVars` for a read local's sizes.** Fork S2 asks that a captured, read local's sizes name the closure's class "as its call site does"; the reference's own type already gives them through `FreeVarTypes` (the second closure of the test is `⟦a,b⟧`). Way not taken: adding each captured local's type's variables in `getFreeVars`, redundant where every capture is now a read.
4. **R-1333 at a direct call only.** The dispatch method's arm and `forwardToMember` keep `apiDeclarationAbove`'s plain answer; a generic declaration there would need the arm's run-time instantiation. No run shows that case; it is not in the row's claim.
5. **R-1173's descriptors of the enclosing generic's static parameters through a new magic method `CONST.RTTI`.** Ways not taken: reading `E` off the argument `__thrower[\E\]`'s arrow descriptor, as probe A suggested, which holds only where some argument's type names each such parameter; building the class name as a string at run time, which repeats `loadClosureClass`'s naming.
6. **The supertype that names no opened size: of the lowest found breadth-first, the one with most static arguments.** For `Array1[\E,0,n#1\]` the lowest are `Rank1` and `Array[\E,ZZ32\]`; the second keeps the element type and the index, which the factories' callers read. Ways not taken: the first found (`Rank1`, a type with no methods); probe A's choice of `Array` or `ImmutableArray` by name. The JVM's verifier reads every interface type as `Object`, so the choice matters only to a later call on the value; the six factories' answers are returned at once.
7. **No table kept between calls for the run-time instance.** A new `BAlongTree` each call, as probe A did; a static field per call site needs a class initialiser in every class that holds such a call, templates among them. Cost not measured.
8. **R-1364's probe left as two XXX tests and R-307's line, not a fix.** The bool form is R-307's refusal; the opr form is the checker's crash (NEW-S-1), the checker not this rung's; walk's choice (NEW-S-2) is walk's. `namesStaticParameter` is not widened: no run reaches such a cast.

## Every defect, with its home

- R-1171, R-1363, R-1335, R-983, R-1333, R-1364, R-1173: home 1, each an assertion of the rung's plain gated tests.
- NEW-S-1, the checker's crash on an `opr` static parameter: home 2, `compiler_tests/XXXOprArmDispatch`, with its row (the rule: `overloading.tex`, the overloading is valid and walk loads it).
- NEW-S-2, walk's choice at a `bool` or `opr` generic arm: home 2, `tests/XXXGenericArmBoolOprWalk`, with its row (the rule: the most specific declaration runs).
- R-307's dispatch form (the checker's refusal of a `bool` arm): home 2, R-307's own `XXXNatBoolChecker` and its new line.
- R-1173's limits (an opened size inside a type argument, beside a `bool` or `opr` argument or a size expression, at a varargs parameter): read in the code, no run shows them; no row.
- R-1333's limit at an arm or forwarder: read in the code, no run shows it; no row.

## Programs run old against new

- The base's failing runs of every test (above), and the rung's passing runs.
- The 29 ladder programs: before, `ladder-after-run-1.md` section 2 (each at its first wall, R-1171 or R-1173); after, section "The ladder".

## Commands worked out

- javap of one class of a jar whose entries' names are too long for the file system: extract the entry with Python's `zipfile` to a short name, then `javap -J-Dstdout.encoding=UTF-8 -p` (UTF-8 names, `⟦⟧` printed).

## Left open

No fork or ask for the curator: each row's answer is in the text and the record (section "What the specification settles"), and each choice among ways is a decision above that a later commit can take back.

- Settled fix, work for a later batch: NEW-S-1, the compiled checker's crash on a declaration whose type has an `opr` static parameter (`SNodeUtil.scala:197`), settled by the overloading rules, which accept the program, as walk loads it; its home is `compiler_tests/XXXOprArmDispatch`.
- Settled fix, work for a later batch: NEW-S-2, walk's choice of the plain declaration over a more specific one generic in a `bool` or `opr` static parameter (`tests/XXXGenericArmBoolOprWalk.fss`), settled by "Overloading Resolution": the most specific applicable declaration runs.
- Settled fix, work for a later batch: a table for the run-time instance of each call that opens a size (`CodeGen.openedSizeCall`, `CodeGen.java:9279`), as a dispatch method's generic arm keeps a static table (`OverloadSet.java:1823-1859`); today each such call asks the class loader again. Not measured; microGPT's corpus calls `array` a few times, and a list's growth calls `primitiveImmutableArray` once per doubling.
- For the gather, not this rung's lines: `Specification/appendices/changes.tex:4944-4949`, made false by R-1333's fix (section "Sentences of the specification made false", with the words proposed).
- Read in the code, no run shows them, no row: R-1173's forms not taken (an opened size inside a type argument, beside a `bool` or `opr` static argument or a size expression, at a varargs parameter); R-1333's dispatch arm or forwarder at a generic cover.
