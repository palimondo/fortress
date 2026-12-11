# Climb batch 40b, rung C: the checker's overloading and export forms, and a field initializer's scope

- problem: the seven ledger rows of the rung's section, R-1382, R-1391, R-1395, R-1366, R-1264, R-1404, R-1405 (`explorations/coordinator/CLIMB-BATCH-40.md:770`; the rows at `explorations/fortress-gap-ledger.md:734`, `:737`, `:738`, `:733`, `:436`, `:1411`, `:451`)
- spec: the Meet Rule for dotted methods (`Specification/advanced/overloading.tex:417`); a method's self in a self-typed trait (`Specification/basic/traits.tex:610`); an abstract method's definition (`Specification/basic/traits.tex`, "Method Declarations", the paragraph of the abstract method declaration); the export rule (`Specification/basic/components/source-code.tex:459-464`); a field's initial-value expression (`Specification/basic/objects.tex:310-316`)
- precedent: `OverloadingChecker.paramsWithoutSelf`, which reads one tuple-typed parameter as the tuple (`ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala:197` at the base); `FunctionalMethod.parameters`, the plain self of a functional method (`ProjectFortress/src/com/sun/fortress/compiler/index/FunctionalMethod.java:156`); `OverloadingChecker.boundedStaticParameters` (`OverloadingChecker.scala:292` at the base); the disambiguator's own undefined-variable refusal (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala:454` at the base)
- deviation: a dotted method's receiver is plain only where its trait's self type comes from its F-bound, not for a trait with a `comprises` clause, which `FunctionalMethod.parameters` also makes plain (`OverloadingChecker.scala:232`); the disambiguator's message adds "here: a field's initial value names only the fields declared before it." to its "Variable x is not defined" (`ExprDisambiguator.scala:387`)
- historical: `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/OverloadingChecker.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/typechecker/AbstractMethodChecker.scala`, `ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/ExprDisambiguator.scala`

## What changed and why

Four rows of seven are fixed, one row at a time, each with its test first and its own commit; two are reported not small and left as they were; the loaders' line is rung Z's in this run.

| row | fix, by file and member | test | commit |
|---|---|---|---|
| R-1382 | `OverloadingChecker.toMethodArrows` with `tupleParamSpread` (`OverloadingChecker.scala:209`, `:242`): a dotted method whose one parameter has a tuple type of two or more elements, after the trait's static arguments are put in, is read at the receiver and the tuple's elements, as a method that takes them as its parameters | `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test` over `MeetRuleDottedTupleParamRefused.fss`, which `BridgeTieByPlaceCompiled` became | 5357db65b8 |
| R-1391 | `OverloadingChecker.toMethodArrows` with `plainReceiver` (`OverloadingChecker.scala:209`, `:232`): a dotted method of a trait whose self type comes from its F-bound is read at the plain trait type, the self-typed arrow kept in `exclusionArrows` for the exclusion test alone (P-157) | `compiler_tests/XXXSelfTypedDottedReceiverRefused.test` over `SelfTypedDottedReceiverRefused.fss` | ca6bfa0a2d |
| R-1395, the checker's half | `AbstractMethodChecker.domainApart` (`AbstractMethodChecker.scala:190`) reads a method's own static parameters through `OverloadingChecker.boundedStaticParameters`, moved into the companion object (`OverloadingChecker.scala:1198`, `:1204`), so a `where` constraint on a method's own static parameter bounds it there as in the overloading check (P-151) | `compiler_tests/WhereBoundImplementsAbstract.test` | 0c94fc8599 |
| R-1404, R-1405 | `ExprDisambiguator`, the object declaration's case and `walkFieldsInOrder` (`ExprDisambiguator.scala:261`, `:730`), and the variable reference's case (`:387`): a name in a field's initial-value expression that names a field declared after it is refused, whether or not that field shadows a top-level name; methods keep every field in scope | `compiler_tests/XXXFieldInitializerShadowedNameRefused.test` over `FieldInitializerShadowedNameRefused.fss` (promoted from `XXXFieldInitializerShadowedName`), `tests/FieldInitializerLaterFieldRefusedWalk.fss` and `.test` (promoted from `XXXFieldInitializerReadsLaterFieldWalk`) | 921b98d2b6 |
| R-1366 | not small, reported (below); nothing landed | `compiler_tests/XXXOprArmDispatch.test` unchanged | none |
| R-1264 | not small, reported (below); nothing landed | none | none |
| the loaders' line | skipped: this run holds rung Z, whose decision-D diffs rewrite both loaders | none | none |

The refusal tests follow the compiled folders' form for a compile that must fail, an `XXX`-named `.test` over a plain-named component, as `compiler_tests/XXXAsIfAbstractDeclarationRefused.test` and `XXXLiteralNoCoercionRefused.test` do: the harness takes the expected failure from the file name (`ProjectFortress/src/com/sun/fortress/tests/unit_tests/FileTests.java:396-411`), so a plain-named `.test` whose command fails is red.

### R-1382

`toMethodArrows` built a dotted arrow's domain as `(self, p1, ..., pn)` before the trait's static arguments were put in, so `Wide[\I\]`'s `m(x: I)` at `I = (ZZ32, ZZ32)` read `(Wide[\(ZZ32, ZZ32)\], (ZZ32, ZZ32))`, a pair, beside `Pairs`'s `m(a: ZZ32, b: ZZ32)` at `(Pairs, ZZ32, ZZ32)`, a triple; the two excluded each other by their lengths, and the Meet Rule was never read. A dotted call passes its arguments as one tuple, so the two take one parameter type, as `paramsWithoutSelf` already reads them for inheritance. Spread after the replacer, they meet at no declaration of the object and are refused; an object that declares `m(a: ZZ32, b: ZZ32)` at the meet is accepted.

`compiler_tests/BridgeTieByPlaceCompiled` became this refusal's test (fork C1): its twelve objects `Both1()` to `Both12()` all held the refused pair (`BridgeTieByPlaceCompiled.fss:26-37` at the base), so none could stay. The new program keeps `Wide`, `Pairs` and their marks, one object `Both` that the rule refuses, and one object `Met` that declares the meet and is accepted. The place order of a bridge's candidates (`CodeGen.PLACE_ORDER`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1359`) has no JUnit test: `grep -rln PLACE_ORDER ProjectFortress/src` prints `CodeGen.java` alone and no `*JUTest.java`; the section's "keeps its JUnit test, run 3's" names a test that run 3 set aside (`reviews/batch-39c-review.md`, "`compiler_tests/BridgeTieByPlaceCompiled`, judged against P-102, P-103 and P-180"). `CodeGen.java` is rung D's file in this run, so the test is not written here (For the curator, below).

### R-1391

`toMethodArrows` read a dotted method's receiver as its self type, `Again[\O\] & O` for `Again[\T extends Again[\T\]\]` at `O`, below `Other`; so `Again`'s `m(o: T)` was more specific than `Other`'s `m(o: O)`, the compiled path ran `Other`'s and walk `Again`'s (R-1391's notes). P-157 reads the self type in the exclusion test alone. Now the receiver is the plain trait type where the self type lists its self-type parameter, the one form that the disambiguator writes for an F-bound (`ProjectFortress/src/com/sun/fortress/scala_src/disambiguator/SelfParamDisambiguator.scala:78-81`, read the same way at `:259-269`), and the self-typed arrow goes to `exclusionArrows`, which `validOverloadingInner`'s exclusion test reads, as for a functional method. The pair is unordered and meets at `O`, which declares no `m`: refused. Two self-typed traits on one line, as `TraitMethodDiamondRedeclaredGenericCompiled`, stay ordered by their plain receivers, which `lowerByReceiver` read before.

### R-1395, the checker's half

`domainApart` read a method's own static parameters by `getStaticParameters(f, false)`, so `O`'s `m[\U\](u: U) where { U extends A }` had the domain `[\U\]U` and did not lie below `T`'s `[\U extends A\]U`: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O'. It now reads them as the overloading check does (F-250), and the program compiles and runs. Walk's half is rung W1's.

### R-1404 and R-1405

The disambiguator, which both paths run, put every field of an object in scope of the whole body (`extendWithFields(joinFields(params, vars))`), so `m: ZZ32 = n + 1` before a field `n` resolved to that field: the compiled constructor read `this.n` before it was set, and walk read the later field's value (3 for `early: ZZ32 = later + 1` before `later: ZZ32 = a`, `a = 2`). Only the previous fields are in scope of an initial-value expression (`Specification/basic/objects.tex:310-316`), and a later field shadows the top-level `n` in all of the object (`basic/declarations.tex`, "Reach and Scope of Declarations"), so neither declaration is in scope there. The object declaration's members are now walked in order: while a field's initial-value expression is walked, the fields declared after it are in `laterFields`, and a variable reference without an api name that names one of them is refused, "Variable n is not defined here: a field's initial value names only the fields declared before it." Methods, and every other member, walk with the set empty. The shadowed name gets no other meaning: removing the later fields from the environment would have resolved `n` to the top-level variable, which the reach rule forbids.

### R-1366, not small

Promoted for one run as `compiler_tests/OprArmDispatch.test` (`link`, `run`, `run_out_contains=PASS`), its program `XXXOprArmDispatch.fss` unchanged but its component line. With `SNodeUtil.alphaRenameTypeSchema` renaming an `opr` parameter as an operator name (its fresh `NamedOp` kept, a `StaticParam` made with it), the crash did not end; it moved one frame on, to the inference variables of `TypeSchemaAnalyzer.reduceED`:

    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1366fix ProjectFortress/compiler_tests OprArmDispatch.test
    . link ProjectFortress/compiler_tests/OprArmDispatch
     UNEXPECTED exception
    java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id (...)

    $ ../bin/fortress compile -debug stacktrace compiler_tests/OprArmDispatch.fss
    Exception in thread "main" java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id (...)
    	at com.sun.fortress.scala_src.types.TypeSchemaAnalyzer.$anonfun$reduceED$2(TypeSchemaAnalyzer.scala:375)
    	at com.sun.fortress.scala_src.types.TypeSchemaAnalyzer.reduceED(TypeSchemaAnalyzer.scala:373)

`TypeSchemaAnalyzer.scala` holds three such sites (`:353`, `:375`, `:497`, each `n.asInstanceOf[Id]` in a static parameter's pattern). With each guarded as `n: Id` in a scratch copy compiled ahead of the build on the class path (`compiler.md`'s quick loop, `tmp/quick/`), the crash ends and the checker refuses the valid pair by the Return Type Rule:

    $ java $JAVA_FLAGS -Dfortress.caches=$Q/caches -cp "$Q/classes:$CP" com.sun.fortress.Shell compile -debug stacktrace compiler_tests/OprArmDispatch.fss
        For pick,
    the return type of [\opr ODOT\]OpBox[\ODOT\]->OpBox[\ODOT\] @ .../OprArmDispatch.fss:16:1-54 should be a subtype of the
        return type of Shape->Shape @ .../OprArmDispatch.fss:15:1-31

So the fix reaches past the member the section names, into `TypeSchemaAnalyzer` and the Return Type Rule's reading of an `opr` parameter (`OverloadingOracle.satisfiesReturnTypeRule`, `ProjectFortress/src/com/sun/fortress/scala_src/overloading/OverloadingOracle.scala:83`), fork X3's case. The edit and the promotion were reverted; `XXXOprArmDispatch.test` stays as it was, its key `compile_exception_contains=NamedOp` true at either site. The row's whole new line is in `record.md`.

### R-1264, not small

The rule: a satisfying trait or object "may contain method and field declarations not exported by the API but these might not be overloaded with method or field declarations provided by (contained in or inherited by) any declarations exported by the API" (`Specification/basic/components/source-code.tex:459-464`). Built in `ExportChecker.equalListMembers` as a refusal of each component method that matches no api member and has the name of a method that the api's declaration declares (the contained case), it refused the test's component and also the compiler's prelude:

    $ ant compileAll && bash tmp/liborder.sh      (the library order, after the edit)
    .../ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:12:11-25:
        The following declarations in API CompilerBuiltin are not matched
        by the declarations in component CompilerBuiltin.
            (TraitDecl TotalComparison at .../ProjectFortress/LibraryBuiltin/CompilerBuiltin.fsi:685.1,
             due to method CMP, not exported by the API, overloads its declarations of CMP @ .../ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1490:5-58)
    compile LibraryBuiltin/CompilerBuiltin.fss rc=255

`TotalComparison` declares `opr CMP(self, other: Unordered)` beside the exported `opr CMP(self, other: TotalComparison)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1490-1491`, `CompilerBuiltin.fsi:691`). The rule is right by the text; landing it needs the prelude's text changed, which is the library's and not this rung's, and which the record leaves until the switch-over deletes the prelude. The edit was reverted and its test not committed: no gated test of a checker that wrongly accepts can be green while the defect shows, so the row keeps reproducer `none` (`tests-writing.md`, "How a defect is recorded", way 3). The inherited case ("inherited by") was not built. The row's whole new line is in `record.md`.

## The failing runs and the passing runs

Each failing run went through the harness before the fix was built: for R-1382 on this tree before its first build (its code then the base's), for the others on the base build through `old-fortress.sh`, and for R-1405 through `harness-one.sh` on this tree before the disambiguator's edit.

**R-1382.**

    Expected failure: the harness reports XXXMeetRuleDottedTupleParamRefused red on the base's code, its typecheck passing where the test asks a refusal ('Saw wrong failure' or 'Did not see expected failure'), FAILURES!!! with 1 failure
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1382base ProjectFortress/compiler_tests XXXMeetRuleDottedTupleParamRefused.test
     Saw failure, but did not satisfy typecheck_err_contains; expected
    File MeetRuleDottedTupleParamRefused.fss has 1 error.
    1) ProjectFortress/compiler_tests/MeetRuleDottedTupleParamRefused(com.sun.fortress.tests.unit_tests.FileTests$CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. typecheck
    Tests run: 1,  Failures: 1,  Errors: 0

The harness's "Saw failure" is its wording for any unmet key; `bin/fortress typecheck compiler_tests/MeetRuleDottedTupleParamRefused.fss` on the same code printed no error and exited 0. Passing, after the fix (`junit.sh r1382fix`): "Invalid overloading of m in object Both: (Pairs, ZZ32, ZZ32)->Pairs ... and (Wide[\(ZZ32, ZZ32)\], ZZ32, ZZ32)->Wide[\(ZZ32, ZZ32)\]", "File MeetRuleDottedTupleParamRefused.fss has 1 error.", "Saw expected failure", "OK (1 test)".

**R-1391.**

    Expected failure: on the base's code the harness reports XXXSelfTypedDottedReceiverRefused red, the checker accepting O ('Saw wrong failure. typecheck'), FAILURES!!! Tests run: 1, Failures: 1
    $ old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXSelfTypedDottedReceiverRefused.test
     Saw failure, but did not satisfy typecheck_err_contains; expected
    File SelfTypedDottedReceiverRefused.fss has 1 error.
    1) .../SelfTypedDottedReceiverRefused(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. typecheck
    Tests run: 1,  Failures: 1,  Errors: 0

Passing (`junit.sh r1391fix`, with R-1382's test): "(Again[\O\], O)->String ... and (Other, O)->String", "File SelfTypedDottedReceiverRefused.fss has 1 error.", "Saw expected failure", "OK (2 tests)". Beside it, the 48 other `.test` files of `compiler_tests/` over the programs that declare a self-typed trait (49 files, the new one apart) ran on this build in one JVM: `OK (79 tests)`.

**R-1395.**

    Expected failure: on the base's code the harness reports WhereBoundImplementsAbstract red at its link, the checker refusing O: 'The inherited abstract method m[\U extends A\](u:U):String from the trait T has no concrete implementation in the object O'; FAILURES!!!
    $ old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/WhereBoundImplementsAbstract.test
        The inherited abstract method m[\U extends A\](u:U):String from the trait T
        has no concrete implementation in the object O in component WhereBoundImplementsAbstract.
    File WhereBoundImplementsAbstract.fss has 1 error.
    Tests run: 2,  Failures: 2,  Errors: 0

Passing (`junit.sh r1395fix`): ". link ... WhereBoundImplementsAbstract  OK", ". run ... WhereBoundImplementsAbstract (790ms) PASS", "OK (2 tests)".

**R-1366** (promoted for one run, then reverted).

    Expected failure: on the base's code the harness reports OprArmDispatch red at its link, the checker crashing 'ClassCastException: ... NamedOp cannot be cast to ... Id' in SNodeUtil.alphaRenameTypeSchema, and its run red; FAILURES!!! Tests run: 2, Failures: 2
    $ old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/OprArmDispatch.test
    java.lang.ClassCastException: class com.sun.fortress.nodes.NamedOp cannot be cast to class com.sun.fortress.nodes.Id (...)
    1) .../OprArmDispatch(...CommandTest)junit.framework.AssertionFailedError: link
    Tests run: 2,  Failures: 2,  Errors: 0

After `SNodeUtil`'s rename alone the same two failures, at `TypeSchemaAnalyzer.scala:375` (above).

**R-1264** (built, then reverted).

    Expected failure: on the base's code the harness reports XXXExportExtraOverloadRefused red, the compile passing where the test asks the export check's refusal ('Saw wrong failure. compile'); FAILURES!!! Tests run: 1, Failures: 1
    $ old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXExportExtraOverloadRefused.test
    1) .../ExportExtraOverloadRefused(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

**R-1404.**

    Expected failure: on the base's code the harness reports XXXFieldInitializerShadowedNameRefused red, the compile passing where the test asks the disambiguator's refusal ('Saw wrong failure. compile'); FAILURES!!! Tests run: 1, Failures: 1
    $ old-fortress.sh /home/user/fortress-base40b <tree>/tmp/old-caches junit <tree>/ProjectFortress/compiler_tests/XXXFieldInitializerShadowedNameRefused.test
     Saw failure, but did not satisfy compile_err_contains; expected
    File FieldInitializerShadowedNameRefused.fss has 1 error.
    1) .../FieldInitializerShadowedNameRefused(...CommandTest)junit.framework.AssertionFailedError: Saw wrong failure. compile
    Tests run: 1,  Failures: 1,  Errors: 0

**R-1405.**

    Expected failure: before the disambiguator's edit the harness reports FieldInitializerLaterFieldRefusedWalk red, walk loading and running the program ('Missing expected refusal at load', the run printing 3); FAILURES!!! Tests run: 1, Failures: 1
    $ explorations/compile-ladder/rung-inference-walk/harness-one.sh <tree>/tmp/h1 ProjectFortress/tests/FieldInitializerLaterFieldRefusedWalk.fss ProjectFortress/tests/FieldInitializerLaterFieldRefusedWalk.test
    . interpret tmp/h1/tests/FieldInitializerLaterFieldRefusedWalk
    3
     Missing expected refusal at load
    Tests run: 1,  Failures: 1,  Errors: 0

Passing, after the fix: `harness-one.sh` ". interpret tmp/h1/tests/FieldInitializerLaterFieldRefusedWalk  OK Saw expected refusal at load", "OK (1 test)"; `junit.sh r1404fix` with `FieldInitializerReadsEarlierField`'s two files: "FieldInitializerShadowedNameRefused.fss:8:13: Variable n is not defined here: a field's initial value names only the fields declared before it.", "Saw expected failure", ". run ... FieldInitializerReadsEarlierField (244ms) PASS", "OK (4 tests)".

**The last run on the final code,** commit 921b98d2b6, after the last edit's build: `ant testQuick` and `ant testSystem` below, each holding every test named here.

## Whole suites

Both, once, on 921b98d2b6 after its build (the checker's Scala and a phase both paths run):

    $ ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 223.288 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 300.028 sec
        [junit] Tests run: 2083, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 840.341 sec
    BUILD SUCCESSFUL
    Total time: 14 minutes 8 seconds

    $ ant testSystem
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 315.673 sec
        [junit] Tests run: 250, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 323.533 sec
        [junit] Tests run: 257, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 326.863 sec
        [junit] Tests run: 253, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 343.561 sec
    BUILD SUCCESSFUL
    Total time: 5 minutes 46 seconds

The team demos under walk, by the demo driver of `compile-ladder/rung-team-demos/REPORT.md`, "Commands worked out", once on 921b98d2b6 (a phase that both paths run changed):

    $ bash tmp/run-demos.sh tmp/demos
    demos: 52 run, 52 reached their end

The microGPT quick checks under walk, once on 921b98d2b6:

    $ explorations/coordinator/tools/mg-run.sh <tree>/tmp/mg c
    rc=0 secs=35 MicroGptFlatQuick total=19 step2=5182ms threads=1 load=12.49 jvms-beside=5 | ...
    rc=0 secs=45 MicroGptAplQuick total=18 step2=5081ms threads=1 load=13.60 jvms-beside=5 | ...
    rc=0 secs=33 MicroGptQuick total=17 step2=5006ms threads=1 load=12.98 jvms-beside=5 | ...
    all 3: secs=114 passed=3 of 3 | under P-30's two minutes

Each program's own verdict: "VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS".

## The count, the distance and the checker's time

Both stages ran once, on 921b98d2b6, after its build; no code changed after either started.

The count (`checker-count/run.sh`, the timed run named `change`, its table copied to `tmp/rung-checker-overloading-forms/checker-count-postedit.txt`): its table equals the last landed gate's, `diff explorations/compile-ladder/climb-batch-40/gate/checker-count.txt` printing nothing; total 0, locations 0, crash none.

The distance (`distance/run.sh`):

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-40/gate/distance.txt tmp/rung-checker-overloading-forms/distance-postedit.txt
    DISTANCE SAME   0

The two tables differ in their `#seconds` and `#machine` rows only. `dist-post/errors.tsv` holds its header line alone, as `explorations/compile-ladder/gate/distance-sites.tsv` does: no site before, none after, none moved.

The checker's time (`compiler.md`, "The checker's time"), one session, the same command: `base` on the base build `/home/user/fortress-base40b` before the first edit, `change` on this tree at 921b98d2b6. Machine: nproc 4, `model name: Intel(R) Xeon(R) Processor @ 2.30GHz`, `cpu family: 6`, `model: 173`, `cpu MHz: 2300.000`, boot 2026-12-10 20:52:30, openjdk 25.0.5.1, `FORTRESS_THREADS=1`.

| run | commit | load at start | real | user |
|---|---|---|---|---|
| base | 0f595ad34f (the base build's code) | 1.81 | 76.7 s | 128.1 s |
| change | 921b98d2b6 | 2.44 | 79.2 s | 119.7 s |

The two tables are equal (`diff tmp/count/base.txt tmp/count/change.txt` prints nothing), and the two `run.txt` files are equal after each run's tree and scratch paths are replaced by one word (34 lines each, `diff` prints nothing). The second pass: a JFR profile of the count's checker on 921b98d2b6 (`-XX:StartFlightRecording=settings=profile`, an empty caches folder, 6,054 execution samples) puts the generated `Walker.walkCases7`, `walkCases5`, `walkCases4`, `walkCases2` and `walkCases0` first by own samples (402, 279, 221, 207, 191), then `BoxesRunTime.equals2` (227) and `List.prependedAll` (176); by inclusive samples the type analyzer's `pSub` (138) and `TraitTable.groundAnswer` (118) lead the checker's own classes. None of the members this rung edits is among them (`ExprDisambiguator.walk` 17 inclusive samples, `OverloadingChecker.returnTypeCheck` 28): the profile shows no gain in this rung's code, so the second pass changed nothing, and `change`'s results stand for `pass`'s.

## Where the fixes belong, and the precedents

`explorations/coordinator/map/modules-and-phases.md`, B.4 (the disambiguator, where a bare name becomes a `VarRef` or an `FnRef`, run by both paths) and B.6 (the checker's overloading rules and export check after the type check, `compiler/StaticChecker.java:268-290`), and the section's Files list place each fix: the overloading check's arrows (`OverloadingChecker.scala`), the abstract-method check (`AbstractMethodChecker.scala`) and the disambiguator's object walk (`ExprDisambiguator.scala`). The ways the language and the library offer, and the precedent followed, are in Decisions.

- R-1382: the precedent `paramsWithoutSelf` reads a single tuple-typed parameter as the tuple (`STypesUtil.paramsToType` of one parameter answers its type); `toMethodArrows` was the one site in `OverloadingChecker.scala` that built a dotted method's domain with the receiver in front of the parameters, and `withDeclaredReceiver` and `dropReceiver` work on its result.
- R-1391: the precedent `FunctionalMethod.parameters` and `selfTyped`'s `exclusionArrows` (`OverloadingChecker.scala`, the comment above `exclusionArrows`). Sites in `OverloadingChecker.scala` that read a dotted method's self type: three; `toMethodArrows` fixed, `getterArrow` and `withDeclaredReceiver` already reading the plain receiver (`receiverOf`), which keeps an object expression's own self type.
- R-1395: the precedent `OverloadingChecker.boundedStaticParameters`. Sites in `AbstractMethodChecker.scala` that read a method's own static parameters: one, `domainApart`.
- R-1404, R-1405: the precedent is the disambiguator's own undefined-variable refusal and its save-and-restore of the environment. Sites in `ExprDisambiguator.scala` that put fields in scope: three; the object declaration's (fixed), the trait declaration's (a trait's fields are abstract, with no initial value) and the object expression's (`extendWithFields(vars)` before `walk(decls)`, not changed, no run shows a defect there).

## What the specification settles

The Meet Rule for dotted methods (`advanced/overloading.tex:417`) asks a declaration at the meet for two dotted methods at one parameter type, which R-1382's pair lacks; a dotted call's arguments are one tuple. P-157 reads the self type in the exclusion test alone (`basic/traits.tex:610`'s revision says the same of a functional method's self). P-151: a `where` condition on a method's own static parameters bounds them. `basic/objects.tex:310-316`: only the previous fields are in scope of an initial-value expression. `basic/components/source-code.tex:459-464`: R-1264's rule, settled by the text; its obstacle is the prelude, not the rule.

## Programs run old against new

- `compiler_tests/MeetRuleDottedTupleParamRefused.fss`: base, `typecheck` exits 0 with no error; new, refused, one error.
- `compiler_tests/SelfTypedDottedReceiverRefused.fss`: base accepted; new, refused, one error.
- `compiler_tests/WhereBoundImplementsAbstract.fss`: base refused at link; new, links and runs PASS.
- `compiler_tests/FieldInitializerShadowedNameRefused.fss`: base compiles (its run died in the constructor, R-1404's notes); new, refused by the disambiguator.
- `tests/FieldInitializerLaterFieldRefusedWalk.fss` under walk: base prints 3; new, refused at load.
- `compiler_tests/OprArmDispatch.fss` (R-1366's program): base crashes at `SNodeUtil.scala:197`; with the probe's edits, at `TypeSchemaAnalyzer.scala:375`, then a Return Type Rule refusal.
- `ExportExtraOverloadRefused` (R-1264's program, `tmp/` only): base compiles; with the probe's rule, refused, and the prelude's `CompilerBuiltin` too.

## The interpreter's suite on the compiled path

No list: the one acceptance that this rung adds on the compiled path is R-1395's, a method under a `where` bound that implements an abstract method, and no program of `ProjectFortress/tests/` has that shape (`grep` for a generic method or function with a `where` clause finds eight files, `GenericWhereBesideUnboundedWalk`, `GenericWhereOverloadsSameParamNameWalk`, `OverrideObjectExpressionWhereBoundWalk`, `WhereBoundFunctionCallWalk`, `XXXGenericMethodTraitWhereWalk`, `XXXGenericPairWhereExcludesTogetherWalk`, `XXXWhereBoundOwnParamMethodCallWalk`, `XXXWhereVariableMethodWalk`, and none declares an abstract method that such a method implements). The rest are refusals, which make no program pass. `explorations/compile-ladder/gate/suite-compiled.tsv` is unchanged. The plain walk test that this rung adds asserts a refusal that the compiled path judges too, and `fortress typecheck` on it with this build gives the same refusal, which the specification asks (`basic/objects.tex:310-316`):

    $ cd ProjectFortress && ../bin/fortress typecheck tests/FieldInitializerLaterFieldRefusedWalk.fss
    .../ProjectFortress/tests/FieldInitializerLaterFieldRefusedWalk.fss:7:17-20:
        Variable later is not defined here: a field's initial value names only the fields declared before it.
    File FieldInitializerLaterFieldRefusedWalk.fss has 1 error.

## Sentences of the specification made false

None. `grep -rn '~1382\b\|~1391\b\|~1395\b\|~1366\b\|~1264\b\|~1404\b\|~1405\b' Specification --include=*.tex` prints nothing; no Appendix I Effect or note says that walk or the compiled path accepts a field initializer naming a later field, orders a self-typed dotted method by its self type, or refuses a `where`-bounded implementation. `Specification/appendices/changes.tex:6795` (the interpreter stops on an object whose `opr` static parameter names an operator method, row 1157) is untouched by this rung.

## Points to report

- Each row's fix as made, by file and member: the table above (R-1382 and R-1391 in `OverloadingChecker.toMethodArrows`, with `tupleParamSpread` and `plainReceiver`; R-1395 in `AbstractMethodChecker.domainApart` and `OverloadingChecker`'s companion `boundedStaticParameters`; R-1404 and R-1405 in `ExprDisambiguator`'s object case, `walkFieldsInOrder` and its variable reference's case).
- Each test, failing on the base and passing after: the six runs above. Expected failures promoted: `compiler_tests/XXXFieldInitializerShadowedName.fss` and `.test`, with `FieldInitializerShadowedNameLink.test`, to `FieldInitializerShadowedNameRefused.fss` and `XXXFieldInitializerShadowedNameRefused.test` (the Link file removed: the program no longer links); `tests/XXXFieldInitializerReadsLaterFieldWalk.fss` and `.test` to `tests/FieldInitializerLaterFieldRefusedWalk.fss` and `.test`. `compiler_tests/BridgeTieByPlaceCompiled.fss` and `.test` became `MeetRuleDottedTupleParamRefused.fss` and `XXXMeetRuleDottedTupleParamRefused.test`.
- Each line of a test whose asserted value changed, before and after:
  - `BridgeTieByPlaceCompiled.test`: `link`, `run`, `run_out_contains=PASS` (the program accepted, its run passing) became `typecheck`, `typecheck_err_contains=File MeetRuleDottedTupleParamRefused.fss has 1 error.`, `typecheck_err_WIcontains=Invalid overloading of m in object Both:`; its twelve lines `assert(viaTop(BothN()), "wide", "BothN: the bridge at Top's m takes the first declaration by place")` are gone with the objects whose pair the rule refuses.
  - `XXXFieldInitializerShadowedName.test`: `run`, `run_out_contains=REACHED` became `compile`, `compile_err_contains=File FieldInitializerShadowedNameRefused.fss has 1 error.`, `compile_err_WIcontains=Variable n is not defined here: a field's initial value names only the fields declared before it.`; `FieldInitializerShadowedNameLink.test`'s `link` is gone; the program's `println("REACHED")` is gone.
  - `XXXFieldInitializerReadsLaterFieldWalk.test`: `load_exception_contains=Variable later is not defined` became `load_exception_contains=Variable later is not defined here: a field's initial value names only the fields declared before it.`
- Each row that turned out not to be small: R-1366 and R-1264, above, each with its whole new line in `record.md`.
- The loaders' `parseRow` line: none; this run holds rung Z, which makes both lines with decision D's diffs.
- The count's and the distance's tables after the change against the last landed gate's, and the checker's timing: above (count equal, distance SAME 0, 76.7 s and 79.2 s).
- Each open row that cites a file this rung edited, beyond its section's, and why it stays (P-180, fork X3): each is a gap of its own outside the section's rows, which the rung fixes no row beyond (X3).
  - `OverloadingChecker.scala`: R-817 (a demo's driver refusal), R-835 (the export check and functional methods), R-1304 (walk's setter check), R-1073 (sibling getters), R-545 (CONTESTED, a design limit), R-813 and R-814 (imports), R-918 (the library's operators; its repair would refuse C4's product of two arrays without sizes until decision D's sizes land, as the section says), R-1096 (crashes on three components that no stage checks).
  - `AbstractMethodChecker.scala`: R-725 (cover through `comprises` clauses with static parameters), R-1303 (object expressions' abstract methods), R-1096.
  - `ExprDisambiguator.scala`: R-92, R-147, R-167 (design limits of shadowing), R-852 (duplicate parameter names), R-50 (array comprehensions).
- Each sentence of the specification that the change makes false: none.

## Decisions

1. **R-1382's test: the bridge tie's test became the refusal's** (fork C1), by `git mv` to `MeetRuleDottedTupleParamRefused`, its program cut to the row's pair and one object at the meet. Ways not taken: keeping `BridgeTieByPlaceCompiled` with the refused objects taken out (all twelve are refused, `BridgeTieByPlaceCompiled.fss:26-37` at the base, so nothing would remain); a second program for the refusal beside it (one case asserted in two tests).
2. **A refusal test is an `XXX`-named `.test` over a plain-named component,** for the five refusal tests of the compiled folders, as `XXXAsIfAbstractDeclarationRefused.test` does; the section's "plain-named compile test" read as the program's name. Way not taken: a plain-named `.test`, red when its command fails (`FileTests.java:396-411`).
3. **R-1382: the spread is made after the replacer, only for one parameter whose type is a tuple of two or more elements without varargs or keywords.** Ways not taken: spreading before the replacer, in `paramsToType(self, params)`, which misses `Wide[\I\]` at a tuple; spreading a functional method's parameters, whose self is one element of the argument tuple, so that `f(s, (a, b))` and `f(s, a, b)` differ; spreading `()`, which no row names.
4. **R-1391: the plain receiver only for a self type from the F-bound,** the one form whose `comprised` list is one type variable (`SelfParamDisambiguator.scala:78-81`). Ways not taken: a comprising trait's receiver plain too, as `FunctionalMethod.parameters` reads a functional method's self, which no row names and which could move refusals in the library; `d._3`, the declaring trait at the instance, as the receiver, which differs for an object expression's own methods.
5. **R-1395: `boundedStaticParameters` moved into `OverloadingChecker`'s companion object** and called by both checks. Ways not taken: a copy in `AbstractMethodChecker.scala`; a helper in `STypesUtil.scala`, a file outside the section's list.
6. **R-1366: reported not small, nothing landed** (fork X3). Ways not taken: landing `SNodeUtil`'s rename alone, which moves the crash one frame and leaves the row's claim and every test as they were; widening into `TypeSchemaAnalyzer` and the Return Type Rule's reading of an `opr` parameter, past the member the section names.
7. **R-1264: reported not small, nothing landed** (fork X3). Ways not taken: landing the rule with the prelude's `TotalComparison` changed (the library, not this rung's file, and the prelude's text is left to the switch-over); exempting the prelude, which no rule allows; a committed test of today's acceptance, which would pin a behaviour the text forbids.
8. **R-1404, R-1405: the refusal is the disambiguator's,** at the variable reference, for a name without an api in a field's initial-value expression that names a later field of the object declaration; message "Variable n is not defined here: a field's initial value names only the fields declared before it.", which keeps the words of the disambiguator's undefined-variable message. Ways not taken: a refusal in the checker's `impls/Decls.scala`, which walk does not run; taking the later fields out of the environment, which would resolve a shadowed `n` to the top-level variable that the reach rule hides; the object expression's case, which no row names and no run shows.
9. **No suite-compiled list,** since no program of `tests/` has the shape that R-1395's acceptance reaches (above).
10. **No second pass on the checker's speed,** since the profile shows none of the edited members among the hot frames (above).
11. **The place order's JUnit test is not written,** since `CodeGen.java`, where `PLACE_ORDER` is private, is rung D's file in this run; it goes to For the curator as a settled fix.

## Defects and their homes

- R-1382: home 1, repaired, `compiler_tests/XXXMeetRuleDottedTupleParamRefused.test`.
- R-1391: home 1, repaired, `compiler_tests/XXXSelfTypedDottedReceiverRefused.test`.
- R-1395, the checker's half: home 1, repaired, `compiler_tests/WhereBoundImplementsAbstract.test`; walk's half is rung W1's.
- R-1404: home 1, repaired, `compiler_tests/XXXFieldInitializerShadowedNameRefused.test`.
- R-1405: home 1, repaired, `tests/FieldInitializerLaterFieldRefusedWalk.fss` and `.test`.
- R-1366: home 2, deferred, settled by `basic/overloading.tex`'s "Overloading Resolution": `compiler_tests/XXXOprArmDispatch.test`, unchanged; its row's new line names the three further sites and the Return Type Rule refusal behind them.
- R-1264: home 3's last case, the row only: settled by `basic/components/source-code.tex`'s "Export Statements", but no gated test can be green while the checker accepts; its row's new line names the prelude's refused declaration.
- The prelude's `TotalComparison` overloads its exported `CMP` with `CMP(self, other: Unordered)` (`ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss:1490`), which the export rule forbids: within R-1264's new line, not a row of its own, the prelude being deleted at the switch-over.
- The place order of a bridge's candidates has no test now (`CodeGen.java:1352-1369`): not a defect of behaviour; For the curator, a settled fix.
