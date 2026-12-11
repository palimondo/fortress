<!-- Climb batch 40b, rung D's skeptic: the check of rung-compiled-lazyinit-bridges, its fix of R-1300's arrow form, its expected failure of NEW-D-4, and its verdict. -->

# Skeptic of rung D, climb batch 40b (rung-compiled-lazyinit-bridges)

One launch of this role. Head judged: `ce50b4f241` (the worker's last commit). My commits after it: `c11a33b179` (fix), `fa3c578dae`, `d3cf1e3b20`, `16d2f0d04b` (corrections), then this file. The report's tables (the R-996 measure) are those of the worker's head; I ran no count or distance stage, and none was due: the diff changes no checker code (`git diff --name-only 0f595ad34f...ce50b4f241` names, outside explorations/, Specification/ and the test folders, only `compiler/codegen/CodeGen.java`, `compiler/OverloadSet.java` and three JUnit tests beside `CodeGen.java`, the code generator, for which the section says "The stages. None").

## 1. What I checked

- **Test first** (the worker's transcript `agent-aad4b229d6065b324.jsonl`, one launch). The order tests failed by hand on the base's build before any edit, each with its "Expected failure:" line echoed (22:16:34Z, 22:16:44Z): 'expected:<[Ka, Kb, Kc, Kd, Ke]> but was:<[Kb, Ke, Kd, Kc, Ka]>' (default), 'but was:<[Kd, Ke, Kc, Ka, Kb]>' (`-XX:hashCode=0`), and the inference test under both. `junit.sh base1` (22:17:35Z) and `base1one` (22:17:53Z, ended 22:18:39Z) ran on the base's build before the first edit of code (22:18:21Z) and its first build (22:18:50Z): 'F. run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (412ms) REACHED', 'java.lang.IllegalMonitorStateException', 'Tests run: 14,  Failures: 6'; 'Caused by: java.lang.NoClassDefFoundError: T$RTTIc', 'Tests run: 24,  Failures: 4'. Each `XXX` test was renamed before its edit (22:02:18Z on). One departure, stated in REPORT.md and accepted: `GenericFinderOrderJUTest` failed (22:40:26Z) on the build of `bfa95e82fc`, not the base's, whose `genericMethodFinderName` is the base's member unchanged (`git show bfa95e82fc` touches only `dumpOverloadedMethodChaining` and the inference); it failed under both hash modes. The whole tracks ran on the worker's last code (`ant testQuick`: 'Tests run: 2085, Failures: 0', `ant testOneLibrary`: 'Tests run: 201, Failures: 0').
- **The diff, line by line**, against the section, fork D1 and the specification: the `lazyInit` handler (`aload 0; monitorexit; athrow` over the code inside the monitor, javac's form); the two factory owners through `Naming.stemClassToRTTIclass`, as `MethodInstantiater.rttiReference` (`runtimeSystem/MethodInstantiater.java:135`) names them; `byPlace` in `dumpOverloadedMethodChaining`'s loop (each inherited declaration is handled alone there, so only the bridges' order moves); the inference's three lists of locals sorted (`OverloadSet.java:1702-1708`, `Integer` locals); the finder by place; the payload object's passes; the generic arm's arity and `pushUntypedTupleElements` (its `DUP`/`SWAP` order read for 2 and 3 elements); `isSymbolic` reading the whole static argument. One defect, in the arrow branch of R-1300's site (section 2).
- **Programs of my own, old against new** (section 3), for each construct the rung touches, under walk and compiled, the old code by `old-fortress.sh` (with a private copy of the base build's `caches-one` for the one library).
- **The three homes**: every defect the report names has one; my programs measured two more, one fixed (section 2) and one recorded (NEW-D-4, section 4).
- **Rows and record**: every row line of `record.md`, NEW-D-1 to NEW-D-4 and the four whole new lines, lints clean (`ledger.py check --rows`: '8 rows, 0 fail the template'); the note for R-1430 fits (`ledger.py note 1430 ... --check`: 'fits'). F-471 is now inside F-294, which the record handles. The report's provenance lines open to what they claim (`CodeGen.java:1321` 'stable, and reads no identity hash and no absolute path.', `MethodInstantiater.java:135`, `source-code.tex:410`, `CodeGen.java:7395-7398` the handler's labels).
- **Competing names**: `PairArrowHolder`, `NoArgArrowHolder`, `measure`, `three` and `DispatchGenericArgumentsOfTwoTypes` appear only in their own files (`grep -rl` over `ProjectFortress/tests`, the `*_tests` folders and `src/com/sun/fortress`).
- **Reserved points**: no library text changed (`git diff --stat 0f595ad34f HEAD -- Library ProjectFortress/LibraryBuiltin` prints nothing), and a whole array prints by the code generator's fix (`SkPrintArrays`, below); a compiled-track program near R-1300's mechanism keeps its verdict, `compiler_tests/ExtendsGenericAtNestedTuple`, 'PASS' on the base (`old-fortress.sh ... junit`, 'OK (3 tests)') and on my build (`junit.sh skfix1`, '. run ... ExtendsGenericAtNestedTuple (369ms) PASS'). No model line changed.
- **Threads**: the handler holds a monitor while it writes the RTTI's fields, so `SkLazyInitParallel.fss` (two `SUM`s of 200 dispatches, each first reaching an RTTI's `lazyInit` in parallel) ran compiled on the one library at `FORTRESS_THREADS=1` and three times at 4: 'n 200 k 200' each time, as under walk at 1 and 4.

## 2. The fix: R-1300's arrow form at no and several parameters (`c11a33b179`)

**Finding.** `generateArrowTypeReference` (`CodeGen.java:7797-7811` at `ce50b4f241`) unpacked a tuple domain into separate inputs, so `object PairArrowHolder extends Holder[\(String, ZZ32) -> ZZ32\]` got an `Arrow*3` RTTI and `Holder[\() -> ZZ32\]` an `Arrow*1`, where a function value's RTTI is built by `MethodInstantiater.rttiReference` from its class's name, `Arrow⟦D,R⟧` with one domain type, a tuple for several and the snowman for none (`NamingCzar.makeAnArrowDescriptor`, `compiler/NamingCzar.java:1358-1378`; `InitializedStaticField.StaticForUsualRttiField.forClinit`), an `Arrow*2`. `ArrowRTTI.runtimeSupertypeOf` compares the inputs' counts, so the dispatch answered the plain declaration where walk answers the generic. On the base the program died 'IllegalMonitorStateException'; R-1300's fix made the arrow branch reachable and left it giving a quiet wrong answer at every arity but one. My programs, prelude, `bin/fortress run` on the worker's build:

    $ ./run4.sh SkArrowRtti2 prelude        (walk, old and new:)        (compiled, the worker's build:)
    na f0 generic                                                        na f0  any
    th f3 generic                                                        th f3  any
    bn f0 generic   (B[\() -> ZZ32\], the loader's RTTI)                 bn f0  generic

**Settled by** `Specification/basic/overloading.tex:312-314`: "A declaration with static parameters is applicable to a call at run time, as to a static call, when some instance of it whose static arguments satisfy their bounds is applicable to the call"; and by the section's R-1300, which closes a dispatch "at a tuple or arrow type", its owner named "as MethodInstantiater.rttiReference names them". The worker's report does not argue for the unpacked form. The fix is in the section's file and member.

**Test**, the rung's own: `compiler_tests/TupleStaticArgDispatchCompiled.fss` gains `PairArrowHolder`, `NoArgArrowHolder` and four assertions. On the worker's head:

    $ echo "Expected failure: on the worker's head ...: TupleStaticArgDispatchCompiled's run red, REACHED, then the assertion 'a function of two parameters at an arrow static argument of two' fails (any where generic), no PASS; ..."
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh skhead1 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test ...   (01:59:28Z)
    . run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (528ms) REACHED
    FAIL:  any =/= generic; a function of two parameters at an arrow static argument of two
    Tests run: 5,  Failures: 1,  Errors: 0

The fix builds the domain as one type (`generateElementTypeReference` on it: a tuple's RTTI, or the void type's singleton for none). After `ant compileAll` and the library order (my `chain.sh`, 02:00:36Z):

    $ ONE_JVM=1 .../junit.sh skfix1 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test DispatchGenericTupleArmLink.test DispatchGenericTupleArm.test ExtendsGenericAtNestedTuple.test DispatchGenericArgumentsOfTwoTypesLink.test XXXDispatchGenericArgumentsOfTwoTypes.test XXXGenericBoundsSharedNameCompiled.test InheritedGenericBesidePlainMethodLink.test XXXInheritedGenericBesidePlainMethod.test WhereBoundMethodOverloadCompiledLink.test XXXWhereBoundMethodOverloadCompiled.test
    . run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (620ms) REACHED
    PASS
    OK (16 tests)
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh skfix1one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunMatrixElements.test OneLibraryRunStringIndicesThroughIndexedLink.test OneLibraryRunStringIndicesThroughIndexed.test OneLibraryRunArrayAsString.test OneLibraryRunMatrixBoundsEqualityLink.test XXXOneLibraryRunMatrixBoundsEquality.test OneLibraryRunOpenedSizeResultLink.test XXXOneLibraryRunOpenedSizeResult.test
    . run ProjectFortress/one_library_tests/OneLibraryRunArrayAsString (1204ms) PASS
    OK (25 tests)

The order tests, by hand on my build (`junit.textui.TestRunner`, a private copy of the caches): 'NarrowingBridgeOrderJUTest OK (2 tests)', 'DispatchInferenceOrderJUTest OK (1 test)', 'GenericFinderOrderJUTest OK (1 test)', 'ClosureTableOrderJUTest OK (5 tests)'. `SkArrowRtti2` and `SkTupleRtti` on my build print walk's answers ('na f0  generic', 'th f3  generic', 'ta f  generic'). No whole suite was due: the edit is the code generator's (the skill's tests-running.md, "When to run a whole suite"); the gate runs the tracks. No library or C5 source extends a trait at an arrow (`grep -n "extends[^=]*->"` over `Library/` and `explorations/run-c5/fable/` finds only bounds of static parameters), so C5's compiled quick check, which the worker ran on its final tree, does not reach the changed branch; I did not run it again.

## 3. My programs, old code against new

Each under `tmp/rung-compiled-lazyinit-bridges/skeptic/`, run by its `run4.sh` (walk new, walk old, compiled new, compiled old), FORTRESS_THREADS=1, the one library unless named:

| program | construct | walk (old = new) | compiled, base | compiled, worker's head |
|---|---|---|---|---|
| `SkTupleRtti` (prelude) | a generic object extending at `(U, ZZ32)`, an arrow `(String, ZZ32) -> ZZ32`, a trait extending at a tuple | 8 answers | 'IllegalMonitorStateException' | 7 of 8 as walk; 'ta f  any' where walk 'generic' (fixed by `c11a33b179`) |
| `SkArrowRtti`, `SkArrowRtti2` (prelude) | arrows of 0, 1, 2, 3 parameters, by `extends` and by `B[\...\]` | all 'generic' where applicable | 'IllegalMonitorStateException' | by `extends`, 'any' at 0, 2 and 3 parameters (fixed) |
| `SkGenericTupleArm` | generic arms at triples, mixed pairs, element arms, a returned element | 9 answers | 'ClassCastException' at the triple | as walk, except at elements of two types (NEW-D-4) |
| `SkJoinDispatch` | `h[\T\](a: T, b: T)` at a number and a string | 'generic' | 'h n s any', 'g ns any' | the same: NEW-D-4, not the rung's |
| `SkTupleAmongParams`, `SkMethodTupleArm` | a pair among two parameters; generic dotted methods at a pair | 'k generic pair and number', 'O.m pr generic pair' | as walk | as walk |
| `SkSymbolicSargs`, `SkSymbolicFn` | a generic method's or function's static argument naming `T` in a tuple, an arrow, a nested tuple | 's tuple a', 'z arrow 14', 's nested a' | as walk | as walk |
| `SkSymbolicRecv` | a receiver `Box[\(T, ZZ32)\]` and `Box[\T -> ZZ32\]` in a generic trait | 'pair receiver', '9' | 'NoClassDefFoundError: T$RTTIc' | as walk |
| `SkPrintArrays` | a vector of `ZZ32`, an array of `String`, an empty vector, a matrix, a rank-3 array printed | '[0#2,0#2]' ... | 'NoClassDefFoundError: T$RTTIc' | as walk, every line |
| `SkPayloadBridges` | a `String` as `Indexed` and `Generator`, `MAX` through `StandardTotalOrder` | 8 answers | 'AbstractMethodError ... indices()' | as walk |
| `SkFinderChoice` | generic methods redeclared by an object, abstract and with a body, placed before and after the trait | 6 answers | as walk | as walk |
| `SkLazyInitParallel` | 400 parallel first reaches of an RTTI's `lazyInit` | 'n 200 k 200' at 1 and 4 threads | not run | 'n 200 k 200', 1 thread once and 4 threads three times |

## 4. Corrections

- **NEW-D-4, an expected failure (`fa3c578dae`).** The compiled dispatch method's run-time inference takes a type parameter's first invariant place and requires every other place's run-time type equal to it (`OverloadSet.java`, `generateCall`, the lists sorted at `:1702-1708`), so `both[\T extends Object\](a: T, b: T)` beside `both(a: Any, b: Any)` runs the plain declaration at a number and a string, and so does a generic arm at a pair of two types, which R-1353's fix reaches only where the elements share a type. The text settles it (`basic/overloading.tex:312-314`, above), so home 2: `compiler_tests/XXXDispatchGenericArgumentsOfTwoTypes` with `DispatchGenericArgumentsOfTwoTypesLink`. On the base (`old-fortress.sh ... junit`, 01:59:41Z) and on the head (`junit.sh skhead1`) alike: 'FAIL:  any =/= generic; a number and a string run the generic declaration, at an instance that holds both', 'Saw expected failure (Exit code != 0)'. With the two expected values set to today's 'any' for one run (`junit.sh skred1`): 'PASS', 'Did not see expected failure', 'FAILURES!!!'; restored. Its row, NEW-D-4, is in `record.md` (`16d2f0d04b`).
- **R-1417's text (`d3cf1e3b20`).** The box `revival-export-unexported-abstract` said the 2012 rule is one "which the code generator relies on", and the entry's rationale stated the reason as a fact; no run can show it, since the checker refuses such a component first. The box now states the rule alone; the rationale says the reason is a reading of the code.
- **record.md (`16d2f0d04b`).** R-1300 closes by `c11a33b179` after `4725926284`, its record line, its revival change and the handover line saying so; NEW-D-4's row added.

## 5. Where I differ from the report

- The report's measure (section 4) and the order tests stand; my fix adds no set iteration. Fork D1 asks the orders to read "no identity hash and no absolute path"; `byPlace` reads `PLACE_ORDER`, which compares absolute file names (`CodeGen.java:1361-1369`), so where a program's declaration and the library's meet in a bridge loop or a finder's choice, the order follows where the program sits on disk. The worker reports it (decision 4) as a settled fix for the batch after; I agree that it is no hash order and leave it, but R-996's close removes the only row whose notes name it, so it is carried by the result's settled-fix item until a row with a run holds it.
- R-1300 was not closed by `4725926284` alone: at an arrow of no or several parameters the dispatch answered wrongly and quietly (section 2).

## 6. Verdict

**approved.** The rung's changes are right, with my fix of R-1300's arrow form, which the specification's applicability sentence and the section's R-1300 settle; none is contested. headJudged `ce50b4f241`.
