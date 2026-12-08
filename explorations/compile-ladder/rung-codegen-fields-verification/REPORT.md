# Climb batch 38b, rung M: the code generator's object methods, fields and frames

- problem: six rows of the batch record's section for rung M (`explorations/coordinator/CLIMB-BATCH-38.md:913-941`): R-724, R-1104, R-1158, R-1166, R-1250 and R-1258, each a program the checker accepts that the compile, the class load, the verifier or the run refuses, or a message that names the wrong thing (`explorations/fortress-gap-ledger.md:612`, `:1235`, `:1247`, `:1249`, `:1265`, `:1088`).
- spec: `Specification/basic/objects.tex:258-365` ("Field Declarations": a field declaration means what a variable declaration means), `Specification/basic/traits.tex`, "Trait Declarations" (R-1158), `Specification/basic/expressions/typecase.tex`, "Typecase Expressions" (R-1258: a clause matches by its types; the section is silent on a name inside a clause's pattern, which the batch record's fork M1 settles, `explorations/coordinator/CLIMB-BATCH-38.md:692`); none for R-1250, `grep -n 'native\|foreign' Specification/basic/*.tex` gives no passage on the wrapper generator.
- precedent: `CodeGen.forLocalVarDecl` (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:4979`, at the base `:4966-4990`) for R-1104; the `Any` element of a tuple or arrow static argument, `generateAnyTypeReference` (F-268; `CodeGen.java:6784-6788`, its arms at `:6845-6846` and `:6874-6875`, at the base) for R-1158; the top-level names of `bindElementsAndGenerateClauseBody` (`CodeGen.java:2766-2788` at the base) for R-1258.
- deviation: R-1104 evaluates the right side once onto the operand stack and duplicates it for each field, as `forLocalVarDecl` does, where the section says "into a local" (`CodeGen.java:349-379`); R-1104's edit drops the team's `sayWhat(vd, "incorrect initialization for declared fields tuple")`, whose error was never thrown, a tuple expression of another element count now taking the whole-value path (`CodeGen.java:5437-5486`); R-1158's factories are emitted on the method visitor passed in (`mv2`) where the team's inline code used the field `mv`, the one caller passing `mv` (`CodeGen.java:6983-7017`); R-1258 also binds the nested names under an element named `_` (`CodeGen.java:2788-2803`).
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`; `Specification/appendices/changes.tex:3150-3153`; `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java` (edited by 235f21f48, restored by 9529a3f89, net unchanged).

## What changed and why

Three of the six rows are fixed, each with its test first and its own commit; three are reported not small (fork X3) and stay open, each with its whole new line in `record.md`.

- **R-1104** (af4710c9e). `forObjectDeclPrePass` put each field of a tuple binding into the object's instance fields with the whole right side as its initializer, unless the right side was a tuple expression of as many elements. A call there was run once per field, and the whole tuple stored into a field of an element type failed verification. A binding whose right side is no such tuple expression is now one entry, `TupleBindingFields`, a `VarCodeGen` whose `assignValue` takes the tuple on the stack, gives each field its element through the tuple's typed getters, then pops it (`CodeGen.java:349-379`); `forObjectDeclPrePass` makes it after its loop over the binding's names (`:5437-5486`). The constructor's code, `instanceInitForObject`, is unchanged: the entry's type is the right side's tuple type, so `forExprsSerial` and `genParallelExprs` evaluate it once and call its `assignValue`, as for any field. A `var` field goes through its cell's `firstWrite`, as before.
- **R-1158** (5ebe827b8). `generateTypeReference` built a tuple or arrow static argument from its elements, but an element that was neither a trait type, a type variable nor `Any` went back to `generateTypeReference` with a null name. The two cases are now `generateTupleTypeReference` and `generateArrowTypeReference`, and each element goes through `generateElementTypeReference`, which handles a trait type, a type variable, `Any`, a tuple and an arrow, and refuses any other with the method's own `CompilerError` ("Only handling some static args of generic types in extends clause") (`CodeGen.java:6899-6904`, `:6983-7034`).
- **R-1258** (fc4c20d5c). `bindElementsAndGenerateClauseBody` bound each top-level name of a clause's tuple pattern to its element and skipped the nested pattern of an element, so a name inside it was compiled as a reference to a top-level variable, a class that does not exist. `bindElements` binds the nested pattern's names to the elements of the element, recursively, keeping the element itself for the element's own name; `namesTupleElements` (with `namesNestedElements`) counts a nested name, so a clause whose element is named `_` binds its nested names too (`CodeGen.java:2788-2844`).
- **R-724** (not small; `Specification/appendices/changes.tex:3150-3153`, 50dc03071). See "R-724" below.
- **R-1166** (not small; 88fdfb832 adds `XXXPairCallAtAnyCompiled`). See "R-1166" below.
- **R-1250** (not small; 235f21f48 reverted by 9529a3f89). See "R-1250" below.

### R-724

The section's fix: in `ForTraitOrObject.getFunctionToCall` (`ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:2782-2793`), convert a `FunctionalMethod` member as its own kind. Done alone, with a new `FunctionalMethod(FnDecl, FunctionalMethod)` constructor and the member read as `HasSelfType` in `functionName`, `generateClosureTableName` and `generateClosureTableOwner`, the compile passes and the class load fails (a quick-loop compile of `OverloadSet.java` and `FunctionalMethod.java` into a scratch class folder, then `bin/fortress run GenericFunctionalMethodBesidePlain`):

    Caused by: java.lang.VerifyError: Operand stack underflow
      Location:
        GenericFunctionalMethodBesidePlain$Joiner.g?0(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FZZ32; @63: invokeinterface

`generateCall` (`OverloadSet.java:1490`, `:1528`, `:1538`, `:1846`) skips the argument at the set's `selfIndex` for every arm. For the converted arm, whose declaration takes self first, that skips self: the closure's `apply` is called with one argument too few, and the static parameter that self's type gives is not inferred. A probe that also gave `generateCall` a per-arm self index (no self skipped for a converted functional arm, each argument read at its own local) and read `makeTypeStructure`'s self case as `HasSelfType` (`OverloadSet.java:1359`, a cast to `DeclaredMethod` that the next run met) compiled and ran the row's test with a trait form added, `PASS`, and `tests/GenericFunctionalMethodsExcludingWalk.fss`, which exits 0; `tests/GenericTraitFunctionalMethodsNestedWalk.fss` then stopped at another site:

    Exception in thread "main" java.lang.RuntimeException: java.util.zip.ZipException: duplicate entry: GenericTraitFunctionalMethodsNestedWalk?$which???$\=?Arrow?Tuple?GenericTraitFunctionalMethodsNestedWalk\%Holds?S?,T?,fortress\|CompilerBuiltin\%String?.class
    	at com.sun.fortress.compiler.codegen.CodeGen.functionalMethodWrapper(CodeGen.java:3873)

The fix reaches past `getFunctionToCall` into `generateCall` and `makeTypeStructure`, so the row is not small (fork X3): the probe was not landed, the tree's `OverloadSet.java` and `FunctionalMethod.java` are the base's, and `compiler_tests/XXXGenericFunctionalMethodBesidePlain` stays. The trait form fails as the object's on the base (`bin/fortress compile` of a trait `Joins` with `h[\T extends Ping\](self, x: T)` beside `h(self, x: Pong)` and `object Joined extends Joins`): 'ClassCastException: ... FunctionalMethod cannot be cast to ... Method', at `CodeGen.forTraitDecl(CodeGen.java:6210)`. As the section asks of an open R-724, its clause is added to Appendix I's entry "Overloading with static parameters", in the code generator's part of its effect, beside row 537's.

### R-1166

The section's fix: make the frames agree at the `catch`'s join in `forTry` (`CodeGen.java:2555-`), "if the cure is not in forTry's frames, report the row as not small". `javap -c -p` of the failing class (`OneLibraryTryIgnorePair.jar` in `default_repository/caches-one/bytecode_cache`, after the failing run below):

        16: invokeinterface #55,  1           // InterfaceMethod "\\=Tuple?...FZZ32?".e2:()Lcom/sun/fortress/compiler/runtimeValues/FZZ32;
        21: checkcast     #52                 // class com/sun/fortress/compiler/runtimeValues/FZZ32
        24: invokestatic  #61                 // Method fortress/FortressLibrary.ignore:(Lfortress/AnyType$Any;)Lcom/sun/fortress/compiler/runtimeValues/FVoid;
        27: pop
        32: goto          60

The call pushes both elements of the pair (`dup`, `e1`, `swap`, `e2`) and `ignore` takes one: the first element stays on the stack, and at the join the normal path holds it beside the `FBoolean` where the `catch` path holds only the `FBoolean`. The frames are not wrong; the call's argument is. Outside a `try` the same compile gives a wrong answer with no error (`bin/fortress compile` and `run` of a probe under the prelude, then walk):

    a ZZ32          (compiled: show(p()) for show(x: Any), p(): (ZZ32, ZZ32))
    a pair          (walk)

So the row is not small: its cure is in the call's argument evaluation, not in `forTry`. It stays open, its claim rewritten to the cause, with `compiler_tests/XXXPairCallAtAnyCompiled` (88fdfb832) as its reproducer, an `XXX` run pair under the prelude (home 2: a call passes its argument's value), and `one_library_tests/XXXOneLibraryTryIgnorePair` kept. The section's promotion of that test was undone before any commit. A probe of the workaround, binding the call at `Any` first, `p: Any = pairOf(k)`, then `show(p)` and `ignore(p)` inside a `try`, printed 'a pair' and 'try ran'.

### R-1250

The section's test: a helper class of its own under `nativeHelpers/` with a public method of a `Class<?>` parameter, its `XXX` compile test keyed on the method's name. Built so (the helper's build, no fix), the compile failed another way: the import refuses the class before the wrapper generator runs (`junit.sh base1250 ProjectFortress/compiler_tests XXXNativeHelperPublicUnmappedMessage.test`, 2026-12-07T19:14:57Z):

    java.lang:0:0:
        Attempt to import an API not in the repository: java.lang
    java.lang:0:0:
        Class is undefined.
     Saw failure, but did not satisfy compile_err_contains; expected

Probes with a scratch helper class on the class path (`java -cp <scratch classes>:<class path> com.sun.fortress.Shell compile`) showed which forms reach `toImplFFFF`: a package-private method over `Class<?>`, and a public method over a class of the helper's own package, the helper class itself among them, give 'No Fortress type (yet) for foreign Java type descriptor ...'; a public method over `Thread` fails at the import as `Class<?>` does. So the helper became `publicUnmappedHelperOps` with a public `isOps(publicUnmappedHelperOps)`, and the test failed as the row says (`junit.sh base1250b ...`, 19:18:22Z):

    . compile ProjectFortress/compiler_tests/NativeHelperPublicUnmappedMessage java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/publicUnmappedHelperOps;'
     Saw failure, but did not satisfy compile_err_contains; expected
    publicUnmappedHelperOps.isOps
    1) ...NativeHelperPublicUnmappedMessage(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile

The fix named the method (235f21f48), and the test passed alone ('Saw expected failure', the message ending 'a parameter of the method com.sun.fortress.nativeHelpers.publicUnmappedHelperOps.isOps'), red on a deliberate fix (the binding moved to `privateHelperOps.twice`: 'Saw wrong failure. compile'). But `ant testQuick` at 235f21f48 failed: `CompilerJUTest` 'Tests run: 1926, Failures: 217', every failure after the first of the two new tests to run, each link reporting that test's refusal. One JVM reproduces it (`fortress junit XXXNativeHelperJavaLangUnmappedImport.test FunctionalMethodComprisedObjectLink.test`): the second test's link prints the first's 'Class is undefined.' and fails. A refused Java import stays in its JVM (R-1299), so no gated test of the refusal can pass beside others, and the row's test cannot be written as the section gives it: R-1250 is not small. 9529a3f89 reverts the fix, the two helper classes and the two tests; `testQuick` on it is green (below).

R-1299 on the final code, with a scratch helper class `probeOpsD` (a public `thrice(int)` and a public `isOps(probeOpsD)`) first on the class path, an `XXX` compile test of a program that binds its `thrice`, then `PlainAfter.test` (compile, link and run of a component whose `run()` prints `PASS`), in one JVM (`java ... -cp "<scratch classes>:$CP" com.sun.fortress.Shell junit XXXProbeD.test PlainAfter.test`, at 9529a3f89):

    . compile .../ProbeD java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/probeOpsD;'
     Saw expected failure
    . compile .../PlainAfter  OK (time = 783ms)
    . link .../PlainAfter java.lang.Error: No Fortress type (yet) for foreign Java type descriptor 'Lcom/sun/fortress/nativeHelpers/probeOpsD;'
     FAIL

`PlainAfter.test` alone, in a fresh JVM with fresh caches: 'OK (3 tests)'.

## The failing runs and the passing runs

Each failing run went through the harness on code without the row's fix: the tree at the base with only the test files (and, for the native helpers, their classes) added, or the base build through `explorations/coordinator/tools/old-fortress.sh`.

Rows 724, 1104, 1158 and 1258, before any edit of code (the tree was the base's, the tests renamed or written):

    Expected failure: GenericFunctionalMethodBesidePlain.test red, its compile stops with 'ClassCastException: ... FunctionalMethod cannot be cast to ... Method' (R-724)
    Expected failure: FieldTupleBindingCompiledLink.test green; FieldTupleBindingCompiled.test red, its run dies with 'VerifyError: Bad type on operand stack' in Pair.<init> (R-1104)
    Expected failure: ExtendsGenericAtNestedTuple.test red, its compile stops with a NullPointerException, 'id_or_op is null' (R-1158)
    Expected failure: TypecaseNestedPatternNameCompiled.test red, its link passes and its run dies with 'NoClassDefFoundError: TypecaseNestedPatternNameCompiled$s' (R-1258)

`ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base ProjectFortress/compiler_tests GenericFunctionalMethodBesidePlain.test FieldTupleBindingCompiledLink.test FieldTupleBindingCompiled.test ExtendsGenericAtNestedTuple.test TypecaseNestedPatternNameCompiled.test`, 2026-12-07T19:12:04Z:

    java.lang.ClassCastException: class com.sun.fortress.compiler.index.FunctionalMethod cannot be cast to class com.sun.fortress.compiler.index.Method (...)
        FieldTupleBindingCompiled$Pair.<init>()V @9: putfield
        Type '\=Tuple?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?' (current frame, stack[1]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32'
    java.lang.NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null
    Caused by: java.lang.NoClassDefFoundError: TypecaseNestedPatternNameCompiled$s
    Tests run: 11,  Failures: 8,  Errors: 0

The tests of R-1158 and R-1258 were then amended (type tests of the three instances; the `_:` form and a nested element that does not match), and each was run again on the base build, R-1258's before its fix was built and R-1158's after it (the skill's route where the tree holds the fix; its first form had failed before any edit), `old-fortress.sh /home/user/fortress-base38b <private caches> junit <tree>/ProjectFortress/compiler_tests/X.test`:

    Expected failure (old code, the test as amended): ExtendsGenericAtNestedTuple.test red, its compile stops with a NullPointerException, 'id_or_op is null' (R-1158)
    java.lang.NullPointerException: Cannot invoke "com.sun.fortress.nodes.IdOrOp.getApiName()" because "id_or_op" is null
    Expected failure (old code, the test as amended): TypecaseNestedPatternNameCompiled.test red, its link passes and its run dies with 'NoClassDefFoundError: TypecaseNestedPatternNameCompiled$s' (R-1258)
    Caused by: java.lang.NoClassDefFoundError: TypecaseNestedPatternNameCompiled$s

R-1166, its pair then promoted, with the fourteen components filled into `caches-one` (`FORTRESS_LIBRARY=one ONE_JVM=1 junit.sh base1166 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryTryIgnorePairLink.test OneLibraryTryIgnorePair.test`, 19:18:33Z):

    Expected failure: OneLibraryComponents.test green (fills caches-one); OneLibraryTryIgnorePairLink.test green; OneLibraryTryIgnorePair.test red, its run dies with 'VerifyError: Inconsistent stackmap frames at branch target' in divides (R-1166)
    . run ProjectFortress/one_library_tests/OneLibraryTryIgnorePair (1122ms) Exception in thread "main" java.lang.VerifyError: Inconsistent stackmap frames at branch target 60
        OneLibraryTryIgnorePair.divides(L\=Arrow??,...) @56: goto
    Tests run: 17,  Failures: 1,  Errors: 0

R-1250: the two runs quoted under "R-1250" above (19:14:57Z, another kind; 19:18:22Z, as the row says).

R-1166's cause, `XXXPairCallAtAnyCompiled` (no fix: green as an expected failure), `junit.sh pairany ProjectFortress/compiler_tests PairCallAtAnyCompiledLink.test XXXPairCallAtAnyCompiled.test`, 19:26:21Z:

    . run ProjectFortress/compiler_tests/XXXPairCallAtAnyCompiled (1219ms) REACHED
    FAIL:  a ZZ32 =/= a pair; the callee receives the pair
    Saw expected failure (Exit code != 0)

Passing, each after its fix was built: `ONE_JVM=1 junit.sh fix1104 ... FieldTupleBindingCompiledLink.test FieldTupleBindingCompiled.test` (19:32:09Z), 'OK (3 tests)', and at one thread `FORTRESS_THREADS=1 bin/fortress run FieldTupleBindingCompiled`, 'PASS'; `junit.sh fix1158b ... ExtendsGenericAtNestedTuple.test`, 'OK (3 tests)'; `junit.sh fix1258 ... TypecaseNestedPatternNameCompiled.test TypecaseTupleNamesCompiled.test` (19:40:39Z), 'OK (5 tests)'. The last change of code is 9529a3f89 (the revert of R-1250); after it, `ant testQuick` ran every test of the rung (its output, at 9529a3f89):

    [junit]  run .../compiler_tests/FieldTupleBindingCompiled (1322ms) Passed
    [junit]  run .../compiler_tests/ExtendsGenericAtNestedTuple (1084ms) Passed
    [junit]  run .../compiler_tests/TypecaseNestedPatternNameCompiled (1383ms) Passed
    [junit] Tests run: 1924, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 1,120.292 sec

## Where each fix belongs, and the precedent search

The feature table of `explorations/coordinator/map/spec-to-implementation.md` gives `typecase` to `CodeGen.forTypecase` (its row, `:249`: "interp works / comp wrong answer, silently") and trait declarations to `CodeGen.forTraitDecl`; it has no row for an object's field declarations. Each site is where the section names it: an object's fields in `CodeGen.forObjectDeclPrePass` and `instanceInitForObject`; a static argument of an `extends` clause in `CodeGen.generateTypeReference`, called once, from the RTTI class's initialisation (`CodeGen.java:6561` at the base); a `typecase` clause's names in `forTypecase`'s `bindElementsAndGenerateClauseBody`. Each is the code generator's alone: walk, the checker and the library do not run it.

- R-1104. Ways: (a) one entry for the binding whose value gives each field its element (taken); (b) each field's initializer rewritten as a projection of the right side, which runs the call once per field; (c) a hidden field or local holding the tuple, the section's "into a local", which `instanceInitForObject`'s per-field evaluation, serial or parallel (`forExprsSerial`, `genParallelExprs`), has no slot for; (d) a desugaring of the binding before the code generator, which walk would share. Precedent: the file binds a tuple binding's variables from one evaluation in two places, `forLocalVarDecl` (`:4966-4990` at the base: evaluate, then `DUP`, `SWAP`, the element's getter, assign, and `POP`) and `forVarDeclPrePass` for a top-level binding (a holder class whose getters give the elements, `:7120-7140` at the base); (a) follows the first.
- R-1158. Ways: (a) the tuple and arrow cases as methods, called for a nested element (taken); (b) two more `else if` arms in each of the two element loops, duplicating the tuple and arrow code; (c) a `TypeArg` made for the element and `generateTypeReference` called again, which reads a name for every type it builds. Precedent: F-268's `Any` element, one arm added to each of the two loops; (a) keeps that arm and adds the two that recurse. One other site of the file builds an RTTI from a static type, `generateRTTIfromStaticType` (`OverloadSet.java`, not this file), which the section does not name.
- R-1258. Ways: (a) recursion over the nested pattern, binding the element itself where it is named (taken); (b) the nested names bound only where the element is named, leaving `_:` as today; (c) the nested pattern desugared into a nested `typecase`. Precedent: the top-level loop of `bindElementsAndGenerateClauseBody`, which (a) calls for each level, and walk's `Evaluator.bindNested` (F-417), which binds inside an element in the same way.

## What the specification settles

`Specification/basic/objects.tex:258-365`, "Field Declarations": "A field declaration in an object declaration is syntactically identical to a top-level variable declaration ..., with the same meanings attached to the form of variable declarations", and "Field initialization occurs in textual program order: evaluation of each initial-value expression must complete before evaluation of the next". So a tuple binding's right side is one initial-value expression, evaluated once, as R-1104's test asserts (the call runs once). R-1158: `basic/traits.tex`, "Trait Declarations", lets an `extends` clause name an instance of a generic trait at any type; walk runs the three instances (a probe, `bin/fortress NestedRtti.fss`: 'nested tuple', 'arrow in tuple'). R-1258: `basic/expressions/typecase.tex` binds the typecase's identifiers to the value and runs the first clause whose types the value's parts have; it says nothing of a name written inside a clause's pattern (its note at the head asks for the pattern matching proposal's revision, and R-1258's citation is "silent"), so the batch record's fork M1 settles the binding (`explorations/coordinator/CLIMB-BATCH-38.md:692`: "each name inside a nested tuple pattern of a `typecase` clause is bound to its element, as the pattern's top-level names are"), with walk, which binds `s` to `"k"` (`tests/TypecaseTypeOnlyElementWalk.fss`, F-417) (the second skeptic's correction). R-1166: a call passes the value of its argument expression; walk passes the pair. R-724: `advanced/overloading.tex`, "Declarations with Static Parameters", allows the pair; the checker accepts it.

## Programs run old against new

- `compiler_tests/FieldTupleBindingCompiled`, `ExtendsGenericAtNestedTuple`, `TypecaseNestedPatternNameCompiled`: failing on the base (above), passing on the rung's code.
- A probe of R-1158's instances at run time, `bin/fortress compile NestedRtti.fss && bin/fortress run NestedRtti` (a `typecase` of each object against its instance), on the rung's code: 'nested tuple', 'arrow in tuple'; under walk the same. On the base it does not compile (R-1158).
- Step 7's runner on `tests/TypecaseTypeOnlyElementWalk.fss`: on the base it stops in `third` (R-1258's notes, at 6b27ad02c); on the rung's code it passes under both libraries (below).

## Suites and stages

- `ant testQuick` at 9529a3f89, the final code: BUILD SUCCESSFUL, 'Total time: 18 minutes 55 seconds'; `CompilerJUTest` 'Tests run: 1924, Failures: 0, Errors: 0', `LibraryJUTest` 'Tests run: 86, Failures: 0', `OtherCompilerJUTest` 'Tests run: 263, Failures: 0'. An earlier run at 235f21f48 failed, `CompilerJUTest` 'Tests run: 1926, Failures: 217' (R-1250, above); the code changed after it.
- `ant testOneLibrary` at 9529a3f89: BUILD SUCCESSFUL, 'Tests run: 75, Failures: 0, Errors: 0'; `XXXOneLibraryTryIgnorePair` still dies at its class load, as an expected failure.
- Step 7's runner, after the last edit, on a list of the three programs the section names, each under both libraries (`explorations/coordinator/tools/suite-compiled/run.sh <list> - <work> <out>`, at 9529a3f89):

      LISTED	6	PASS 2	FAIL 4	LEAVES 0	GONE 0
      tests/TypecaseTypeOnlyElementWalk.fss	one	listed	PASS
      tests/TypecaseTypeOnlyElementWalk.fss	prelude	listed	PASS
      tests/GenericFunctionalMethodsExcludingWalk.fss	one	listed	FAIL	compile exit 1: Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.compiler.index.FunctionalMethod cannot be cast to class com.sun.fortress.compiler.index.Method
      tests/GenericTraitFunctionalMethodsNestedWalk.fss	prelude	listed	FAIL	compile exit 1: Exception in thread "main" java.lang.ClassCastException: (the same)

  The two `GenericFunctional...` programs fail under both libraries for R-724, open. No other program of `tests/` holds a nested tuple pattern in a `typecase` clause or a nested tuple or arrow static argument in an `extends` clause (`grep -lE` over `tests/*.fss`); `tests/FieldTupleBindingOnceWalk.fss`, R-1104's walk twin, binds its second pair in an object expression, which the code generator does not compile (R-375), so it was not run.
- The count stage and the distance stage: none, by the section ("The stages. None."). STAGE_BLIND, the files the rung's code commits edit: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`; `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressMethodAdapter.java` (235f21f48, reverted by 9529a3f89: no net change); `Specification/appendices/changes.tex`; and the tests under `ProjectFortress/compiler_tests/`. `git diff --name-only dc5a8bd2c HEAD` names no file of the checker (`scala_src/`), of walk, or of the library.
- The demos and microGPT: not run, by the brief; no model line is touched.

## Sentences of the specification made false

None. `grep -rn '~724\b\|~1104\|~1158\|~1166\|~1250\|~1258\|~368\b' Specification --include=*.tex` printed nothing on the base; on the rung's tree it prints only the clause the rung adds, `Specification/appendices/changes.tex:3153` ('beside \EXP{\VAR{g}(\KWD{self}, x\COLON \TYP{Pong})} (row~724); and the'), which is true: R-724 stays open. No `\note`, `\revision` or Appendix I effect speaks of a field's tuple binding, a nested static argument of an `extends` clause, a `typecase` clause's nested names or the native-wrapper generator's message (`grep -n -i 'tuple binding\|nested tuple\|tuple pattern\|foreign Java' Specification/appendices/changes.tex` prints nothing). Appendix I, before and after, at `changes.tex:3146-3154`: before, "... (row~537); and the interpreter reads two functions with static parameters, no"; after, "... (row~537), and on an object, or a trait that an object extends, that declares a functional method with static parameters of its own beside a plain one of its name, as \EXP{\VAR{g}\llbracket{}T \KWD{extends} \TYP{Ping}\rrbracket(\KWD{self}, x\COLON{}T)} beside \EXP{\VAR{g}(\KWD{self}, x\COLON \TYP{Pong})} (row~724); and the interpreter reads two functions with static parameters, no". Not built: the gather builds the specification once.

The skill's `compiler.md`, "What the compiled path cannot compile yet", says "Where a tuple's element type, or an arrow's parameter or result type there, is itself a tuple or an arrow type, as in `Holder[\((String, ZZ32), ZZ32)\]`, the code generator crashes (ledger R-1158)": false now (a rule for the skills, below).

## Points to report

- Each row's fix, by file and member: R-1104, `CodeGen.forObjectDeclPrePass` (its field initialisation) and the new `CodeGen.TupleBindingFields`; R-1158, `CodeGen.generateTypeReference` and the new `generateTupleTypeReference`, `generateArrowTypeReference` and `generateElementTypeReference`; R-1258, `CodeGen.bindElementsAndGenerateClauseBody`, `namesTupleElements` and the new `bindElements` and `namesNestedElements`.
- Each test, failing on the base and passing after, the verifier on (`bin/fortress run` and the harness leave it on): `compiler_tests/FieldTupleBindingCompiled` (promoted from `XXXFieldTupleBindingCompiled`), `ExtendsGenericAtNestedTuple` (promoted from `XXXExtendsGenericAtNestedTuple`), `TypecaseNestedPatternNameCompiled` (new). Promotions undone: `XXXGenericFunctionalMethodBesidePlain` (R-724) and `one_library_tests/XXXOneLibraryTryIgnorePair` (R-1166) keep their names and text. A new expected failure: `compiler_tests/XXXPairCallAtAnyCompiled` with `PairCallAtAnyCompiledLink`.
- Rows not small: R-724, R-1166 and R-1250, each with what was found (above) and its whole new line or note in `record.md`.
- The compiled tracks and the onelibrary track on the final code: green (above).
- Step 7's runner on the three programs: above; for the coordinator, `tests/TypecaseTypeOnlyElementWalk.fss` passes under both libraries and goes on step 7's list under `one`; the two others stay off (R-724).
- Sentences of the specification made false: none; R-724's clause added (above).
- Open rows that cite a file the rung edited, beyond its section's, and why each stays (P-180; fork X3): below.
- The files edited, for STAGE_BLIND: above. No file beyond those the section names, except the tests and, reverted, `FortressMethodAdapter.java`'s test helpers under `nativeHelpers/` (named by the section).
- A program of the compiled tracks that changes its verdict, besides the rung's tests: none; every track is green on the final code and no `XXX` test turned red.

## Open rows that cite the files edited

`python3 explorations/coordinator/tools/ledger.py find --cites ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java --all` prints 44 open rows. The rung closes R-1104, R-1158 and R-1258, and R-724 stays (above). The others stay because each lies outside the members the section names (the field initialisation of `forObjectDeclPrePass`, `generateTypeReference`, `forTry`, `bindElementsAndGenerateClauseBody`), and the section lets a rung fix no row beyond its own (fork X3):

- At or beside an edited member: R-406 (a `bool` static argument in an `extends` clause, 'Only emitting RTTI for types right now', in `generateTypeReference`'s `BoolArg` branch: its first defect is the checker's, which accepts the declaration); R-964 (a pattern that mixes typed and untyped binders, `getType`'s 'typcase match failure!', a member the section does not name, its way not given); R-1067 (a call on a clause's name typed above the selector's object type fails verification: the call's receiver type, not the binding); R-890 and R-891 (`forTry`'s `finally` clause; the section names `forTry` only for R-1166's frames, which are not at fault); R-1055 (an object's tuple value parameter: its constructor's parameters, not a field declaration); R-375 (an object expression, which the code generator does not compile).
- In other members of `CodeGen.java`: R-1255 (`fnDeclCompilableModifiers`, the batch after the three runs, by the record), R-1281 (`overrideBridges`, the bridges' rows R-1106 and R-1230), R-320, R-448, R-565, R-594, R-1054, R-1141, R-957, R-352, R-353, R-526, R-876, R-983, R-304, R-377, R-701, R-995, R-1001, R-1070, R-1082, R-1088, R-1098, R-1106, R-1140, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251.
- `OverloadSet.java` and `FortressMethodAdapter.java` end unchanged, so no row of theirs is a row of a file the rung edits; of theirs, R-1278 (a dispatch method's generic arm cast, the compiled one library's next walls) and R-368 (rewritten, above) stay.
- `Specification/appendices/changes.tex`: its rows (R-405, R-893, R-537, R-538, R-713, R-1212, R-1241) concern other passages; the rung adds one clause, R-724's.

## Decisions

1. **R-1104: one instance-field entry for the binding, evaluated once onto the stack and given to each field**, as `forLocalVarDecl` does. Not taken: a local in the constructor (the section's words), for which `instanceInitForObject`'s per-field evaluation has no slot; each field's initializer as a projection of the right side, which runs it once per field, against "Field Declarations"; a desugaring before the code generator, which walk shares. Evidence: `CodeGen.java:4966-4990` at the base; `objects.tex:258-365`.
2. **R-1104: the team's `sayWhat(vd, "incorrect initialization for declared fields tuple")` dropped.** Its error was never thrown (no `throw`); a tuple expression of another element count, which the checker refuses against the declared tuple type, now takes the whole-value path. Not taken: keeping the line as dead code; throwing it, a new refusal no test asks for. Evidence: `CodeGen.java:5408-5413` at the base.
3. **R-1158: the tuple and arrow cases as methods that recurse on an element**, following F-268's `Any` arm. Not taken: two more inline arms in each loop; a `TypeArg` built for the element and `generateTypeReference` called again. The factories are emitted on the method visitor passed in, where the team's lines used the field `mv`, the same object at the one call (`CodeGen.java:6561` at the base).
4. **R-1158's test checks the instance**, a `typecase` of each object against its own instance, beside its methods: a method call alone does not read the RTTI that the fix builds. The amended test was run failing on the base build through `old-fortress.sh`, after the fix was built in the tree; its first form had failed on the base before any edit.
5. **R-1258: recursion over the nested pattern, also under an element named `_`.** Not taken: the `q:`-named form only, which leaves `(ZZ32, _: (s: String, ZZ32))` unbound (the checker accepts it and walk answers 'string k', probes `bin/fortress typecheck` and `bin/fortress` of `UnderscoreNested.fss`); a desugaring into a nested `typecase`. The amended test was run failing on the base build before its fix was built.
6. **R-724 reported not small, its probe not landed** (fork X3: the fix reaches past `getFunctionToCall`, into `generateCall` and `makeTypeStructure`). Not taken: landing the probe's wider fix; landing the section's conversion alone, which moves the failure from the compile to the class load, 'VerifyError: Operand stack underflow'. Its promotion was undone; its clause was added to Appendix I, as the section asks of an open R-724.
7. **R-1166 reported not small; its cause recorded by a new `XXX` test.** `javap` shows the call leaves a pair's first element on the stack; `forTry`'s frames are not at fault, the section's condition for "not small". Not taken: a frame change in `forTry`, which would hide the leftover element; a fix of the call's argument emission, past the section's site. Its promotion was undone. The new test asserts the silent wrong answer, under the prelude (home 2).
8. **R-1250: the section's helper form replaced, then the row reported not small, the fix reverted.** The public `Class<?>` method never reaches the message (the import refuses it first), so the helper took a public method over its own class, which does. Then the gated test broke its track (217 failures in `ant testQuick`): a refused Java import stays in its JVM. Not taken: keeping the fix with the test, which turns the compiler track red; keeping the fix with no gated test, against "every edit of source has its test"; a JUnit unit test of the wrapper generator, a test the section does not give; a fix of the JVM's state, outside the section's files. The new defect is R-1299.
9. **Step 7's list not edited by the rung.** The section asks the rung to say what each program gives, "for the coordinator", and the batch record's tools line (`CLIMB-BATCH-38.md:1192`) puts each back where it passes after run 2; the brief's step 10 asks a rung to add its passes in its commit. Taken: the section's, the specific; `tests/TypecaseTypeOnlyElementWalk.fss` passing under `one` is in `record.md` for the coordinator. Not taken: adding the line to `explorations/compile-ladder/gate/suite-compiled.tsv` in the rung's commit.
10. **The tests' failing runs went through the base's code**: the four rows' tests in one run before any edit of code; the R-1250 helper's build had no fix; each amended test through `old-fortress.sh` on the base build. Not taken: the rung's own tree with an earlier row's fix built, which is not the base's code.
11. **The commit footer is the skill's** (`committing.md`), as the brief says, over the session's attribution note.

## Defects and their homes

- R-1104, R-1158, R-1258: home 1, repaired, each by its plain gated test (above).
- R-724: home 2, `compiler_tests/XXXGenericFunctionalMethodBesidePlain` (the specification settles it: `advanced/overloading.tex`, "Declarations with Static Parameters"), its row's whole new line; the trait form is in the row's claim, from a probe on the base (`CodeGen.forTraitDecl`, the same `ClassCastException`).
- The next wall after R-724, a duplicate wrapper class for two generic functional methods of a generic trait (`functionalMethodWrapper`, 'duplicate entry'): seen only in the probe of R-724's wider fix, not landed, so no run of the tree shows it: no row; R-724's new line names R-565, the same site.
- R-1166: home 2, `compiler_tests/XXXPairCallAtAnyCompiled` (a call passes its argument's value; walk passes the pair) and `one_library_tests/XXXOneLibraryTryIgnorePair`, its row's whole new line.
- R-1250: home 3, the row only (no gated test can pass while the refusal stays in its JVM, R-1299); a note with the reverted fix.
- R-368's form over a type of another Java package, as `java.lang`'s, refused by the import before the wrapper generator (the skeptic's probes over `java.util.List<?>` and `java.io.File` show the same, so the line says another Java package): home 3, R-368's whole new line, its reproducer `none`, the probes in its notes; no gated test, R-1299.
- A refused Java import that stays in its JVM: home 3, R-1299, reproducer `none`, its probe in the notes.

## For FACTS, commands, rules for the skills

For FACTS: in `record.md`. Commands worked out: a scratch helper class compiled into a scratch folder and put first on the class path (`javac -cp "$CP" -d <scratch>/classes <helper>.java`, then `java $JAVA_FLAGS -Dfortress.caches=<scratch caches> -cp "<scratch>/classes:$CP" com.sun.fortress.Shell compile P.fss` or `... Shell junit A.test B.test`) runs a binding of a helper that the build does not hold, with no build. Rules for the skills: `compiler.md`'s R-1158 sentence is false now (above); a gated compiled test may not assert a refused Java import, since the refusal stays in the track's JVM and fails the tests after it (R-1299); `compiler.md`, "Natives", should say that a public helper method over a type of another Java package that no Fortress type maps, as `java.lang.Class`, `java.util.List` or `java.io.File`, is refused by the import, 'Attempt to import an API not in the repository: java.lang' (`java.util`, `java.io`), before the wrapper generator (the skeptic's correction: the worker's sentence named `java.lang` alone); and `compiler.md`, "Traps of the compiled path", that a pair-valued call at a parameter of type `Any` passes its second element (R-1166), with its workaround.

## Questions for the curator

None that the rung leaves open beyond its rows: R-724, R-1166 and R-1250 stay with their new lines for a later rung, each with its way measured (R-724's probe; R-1166's cause in the call's argument emission; R-1250's fix, which waits for R-1299's).

## Two launches

Two launches worked this rung. The first, in the batch's first Workflow run, made every commit of the branch from af4710c9e to 2212ddf1f, and its skeptic the four from d3533f7b7 to 3f5503c85; the container's rebuild then took that run's journal and transcripts, and the batch was launched again with the same base and base build (`explorations/coordinator/BOOT.md:12` on `main` at a115211fe). The second launch found no worktree and the branch pushed at 3f5503c85: `seed-worktree.sh` checked out that branch ('worktree 3f5503c85d', 'seeded from /home/user/fortress-base38b (dc5a8bd2c6) in 4 s'), `git status -sb` printed no edit, and `git push` 'Everything up-to-date'. It took the head over and made no change of code, test or record line. The seeding also warned, 'WARNING: the branch changes the compiler's sources since the base; the copied build is the base's.', naming `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, and no launch rebuilt it: the worktree's `ProjectFortress/build/com/sun/fortress/compiler/codegen/CodeGen.class` is byte for byte the base build's (`cmp` against `/home/user/fortress-base38b`, the second skeptic's check), so the worktree holds no build of the rung's code, and every run of it that this report and SKEPTIC.md quote ran on the first launch's build, which the rebuild took (the second skeptic's correction).

It ran no build, test, suite, stage or probe again: the code is unchanged since 9529a3f89, the commit on which this report's tracks, step 7's runner and the skeptic's runs are quoted, and the skeptic's commits after it add test files and text only. Its checks, none of which starts a JVM:

- the diff of `CodeGen.java` and `Specification/appendices/changes.tex` against the base, read against this report and the skeptic's review: as they describe;
- the six whole row lines of `record.md`, `python3 explorations/coordinator/tools/ledger.py check --rows <file of the six lines>`: 'ledger.py check: ..., 6 rows, 3 fail the template; rows (or places) failing each rule: number 3', the three failing on their NEW-M numbers only ('the # cell is not a number: NEW-M-1', NEW-M-2, NEW-M-3, the placeholders of rows 1299, 1300 and 1301);
- the two notes, `ledger.py note 1250 TEXT --check`: 'row 1250: the note (267 characters) fits; with it the notes have 183 characters left of 700 and the row 391 of 1200'; `ledger.py note 917 TEXT --check`: 'row 917: the note (133 characters) fits; with it the notes have 19 characters left of 700 and the row 72 of 1200';
- `grep -rn '~724\b\|~1104\|~1158\|~1166\|~1250\|~1258\|~368\b' Specification --include=*.tex`: only `Specification/appendices/changes.tex:3153`, R-724's clause;
- decision 9 against the batch record: `explorations/coordinator/CLIMB-BATCH-38.md:1192` gives the coordinator, after run 2, rung M's three programs of step 7's runner, 'each put back on the list where it passes (section 8)'.
