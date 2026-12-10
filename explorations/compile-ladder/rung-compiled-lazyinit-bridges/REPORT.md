<!-- Climb batch 40b, rung D (rung-compiled-lazyinit-bridges): the code generator's lazy initialisation (R-1300, R-1426), R-996's byte orders, a payload object's bridges (R-1357), a generic arm at a pair (R-1353), a whole array printed compiled (NEW-D-1), the four rows found not small (R-1369, R-1212, R-1389, R-1354), and the specification's sentences of R-1417 and of a rank-3 literal (P-184). -->

# Rung D, climb batch 40b: the code generator's lazy initialisation, byte orders, bridges, dispatch arms and a whole array's printing

- problem: the Fable C5's last compiled wall, seq(m) over a matrix dying 'IllegalMonitorStateException' in `CompactFullRange2D`'s RTTI (`explorations/compile-ladder/plan-40/probes/recheck/notes.md:21`), traced by run 1's rung R (`explorations/compile-ladder/rung-runtime-tuple-names/REPORT.md:23`)
- spec: `Specification/basic/overloading.tex`, "Overloading Resolution" (the dispatch rows); `Specification/basic/components/source-code.tex:459` (R-1417); `Specification/basic/expressions/aggregate.tex:164` (P-184)
- precedent: `ProjectFortress/src/com/sun/fortress/runtimeSystem/MethodInstantiater.java:135` (an RTTI factory's owner); `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:1321` (run 1's F: an order by place); `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java:1971` (the plain arm's tuple elements); `Specification/basic/components/source-code.tex:410` (the box revival-export-abstract)
- deviation: the handler of `lazyInit` covers the code inside the monitor only, where the team's covered the double check outside it too (`ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7395-7398`); none from the specification's spelling
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, `Specification/basic/components/source-code.tex`, `Specification/basic/expressions/aggregate.tex`, `Specification/appendices/changes.tex`, `ProjectFortress/tests/XXXRankThreeLiteralOrderWalk.fss` (a revival file, withdrawn)

One launch worked this rung. The worktree was seeded by the brief's command from `/home/user/fortress-base40b` (at `eaf3b4ebc5`, whose code equals the base `0f595ad34f`'s: `git diff --stat eaf3b4ebc5 0f595ad34f -- ProjectFortress Library Specification build.xml bin` prints nothing), 'seeded ... in 4 s', with no warning.

## 1. What changed, and why, row by row

Commits on `wip/rung-compiled-lazyinit-bridges`, in order:

| commit | row | change |
|---|---|---|
| `f31699059b` | R-1426 | `CodeGen.java`, the `lazyInit` writer (`:7385`): the handler covers the code inside the monitor, keeps local 0, calls no `eep`, exits the monitor and throws again |
| `4725926284` | R-1300 | `CodeGen.java`, `generateTupleTypeReference` and `generateArrowTypeReference` (`:7788`, `:7808`): the factory's owner through `Naming.stemClassToRTTIclass`; tests promoted and added |
| `bfa95e82fc` | R-996 | `CodeGen.java`, `dumpOverloadedMethodChaining` (`:1921`): the inherited declarations of a name by place (`byPlace`); `OverloadSet.java`, the run-time inference of `generateCall` (`:1706`): the places of a static parameter sorted by their locals; two JUnit tests |
| `96e2030466` | R-996 | `CodeGen.java`, `genericMethodFinderName` (`:3713`): the declarations by place; one JUnit test (the third order, found by the measure) |
| `1deea73452` | R-1357 | `CodeGen.java`, `dumpMethodChaining` (`:1156-1166`) and the object pass (`:6301`): a payload object's class writes `laterSupertraitBridges`, `tupleElementsMethods` and `narrowingBridges` |
| `ec8e6f1ce9` | R-1353 | `OverloadSet.java`, `generateCall`'s generic arm (`:1928-1951`) and the new `pushUntypedTupleElements` (`:2009`): the arrow of the tuple's arity, the elements passed |
| `5fbd97a3cc` | NEW-D-1 | `CodeGen.java`, `isSymbolic` (`:8166`): a static argument that names a parameter anywhere, a tuple's element among them, makes the call's string at load |
| `7fcc665bd7` | R-1417 | `Specification/basic/components/source-code.tex`, `Specification/appendices/changes.tex`: the 2012 rule, box and entry `revival-export-unexported-abstract` |
| `5b42143876` | P-184 | `Specification/basic/expressions/aggregate.tex`, `Specification/appendices/changes.tex`: a rank-3 literal's layout, box and entry `revival-array-rank-three`; `tests/XXXRankThreeLiteralOrderWalk.fss` withdrawn |
| `564085f8a0` | R-1212, NEW-D-2 | expected failures: `compiler_tests/XXXGenericBoundsSharedNameCompiled`, `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality` with `OneLibraryRunMatrixBoundsEqualityLink` |

### R-1426, then R-1300 (fork D1)

The handler that the `lazyInit` writer emitted stored the caught error in local 0, `this`, and called `InstantiatingClassloader.eep`, whose class the instantiating class loader loads a second time ('Second classloader detected!!'), so the error left `lazyInit` with the monitor held and the program saw 'IllegalMonitorStateException' (R-1426). The handler now covers only the code between `MONITORENTER` and the store of `initFlag`, and is `aload 0; monitorexit; athrow`, the exception on the stack, as javac's handler for a synchronized block is; the class writer computes the frames (`ClassWriter.COMPUTE_FRAMES`, `CodeGen.java:482`), and the class passes the JVM's verifier (on by default for every class that the instantiating loader defines; every run below ran with it). The way that rung R named beside it, the loader leaving `InstantiatingClassloader` to the system loader, was not needed. With the handler alone, R-1300's program died with its first error:

    $ echo "Expected failure: with the handler's change alone, ... run red with StringIndexOutOfBoundsException ..."; ONE_JVM=1 .../junit.sh h1426 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test   (22:20:21Z)
    . run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (403ms) REACHED
    java.lang.StringIndexOutOfBoundsException
    Caused by: java.lang.StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7

and by hand (`bin/fortress run TupleStaticArgDispatchCompiled`, rc=1): `at com.sun.fortress.runtimeSystem.InstantiatingClassloader.instantiateTupleRTTI(InstantiatingClassloader.java:1905)` from `at TupleStaticArgDispatchCompiled$PairHolder$RTTIc.lazyInit(...)`, where the base printed 'java.lang.IllegalMonitorStateException' (section 2). Then R-1300: the two factory owners, `Tuple*N` and `Arrow*N`, are named `Naming.stemClassToRTTIclass(...)`, the RTTI class `Tuple*N$RTTIc`, as `MethodInstantiater.rttiReference` names them (`MethodInstantiater.java:135`).

Decision D's probe `WholeAssign2D.fss` (`m[:] := n`), run once compiled on the one library after R-1300 (`FORTRESS_LIBRARY=one bin/fortress link WholeAssign2D.fss; bin/fortress run WholeAssign2D`, rc=1), passes R-1300's wall and dies at the next:

    FAIL: Can't assign indexed with bounds ([0,1] BY [0,1])
     to differently-sized subarray ([0,1] BY [0,1])
    FortressException: class fortress.FortressLibrary$FailCalled with string FAIL: Can't assign indexed with bounds ([0,1] BY [0,1])
    	at fortress.FortressLibrary$\=Array?...?$DefaultTraitMethods.\=_\{_\}\!=(.../Library/FortressLibrary.fss:2476)

The library's subarray assignment compares `a0.bounds = s0.bounds` (`Library/FortressLibrary.fss:2471`); compiled, two 2 by 2 matrices' bounds compare unequal, where walk compares them equal (a probe, `m.bounds = n.bounds`, printed 'false' compiled and 'true' under walk). Filed as NEW-D-2 with an expected failure (section 6); not traced.

### R-996's orders (fork D1, the curator's word of 15:07:33 UTC on 2026-12-09)

The trace: two cold compiles of the prelude's `CompilerBuiltin` and of the one library's fourteen components, one under each hash mode, compared class by class (section 4). On the base, every differing class of the one library and the prelude was one of two kinds, each traced to its site:

- **"order only", 17 classes of the one library and 1 of the prelude** (as `RangeInternals$LeftScalarRange`, `imposeStride` returning `ScalarRange` and `Range⟦FZZ32⟧` in two orders; `FortressLibrary$ReadableArray⟦⟧$DefaultTraitMethods`, `opr[_]` at `TrivialOpenRange` and at `Range⟦I⟧`): the bridges by which a type's own declaration narrows the inherited declarations of its name, written by `dumpOverloadedMethodChaining`'s loop over `toConsiderFixed.getEmptyIfMissing(name)` (`CodeGen.java:1913` at the base), a set of triples whose hash reads the `Functional`'s identity. Not `narrowingBridges`, which sorts by place already (`byPlace`, run 4's E): the brief's reading of the site, from R-996's row, is corrected by the trace. Fix: the loop takes `byPlace(...)`.
- **"code", 16 classes of the one library and 2 of the prelude** (the library's generic `+`, `-`, `=`, `CAP`, `CMP`, `FORWARD_CMP` three times, `SQCAP` three times, `SQCUP`, the reductions' `distribute`, `List`'s `||` and `List.class`, `FortressLibrary.class`; the prelude's two `nest` closures): a dispatch method's run-time inference compared a static parameter's invariant places in the order of a set of `TypeStructure`s and took the first as the instance (`OverloadSet.java:1685` at the base, `for (TypeStructure ts: instances)`, then `invariantInstances.get(0)`), 'aload 5' against 'aload_3' in each class's first differing lines. In a generic function class this code is the function's own body's dispatch, the 'aload 5' against 'aload 9' of the review. Fix: the three lists of places are sorted by local, the parameters' order.

The measure after these two (at `bfa95e82fc`) left one class: `RangeInternals$\=fn@1345\!13-1355\!18⟦⟧`, the local function of `CompactFullScalarRange.generate`, whose call `CompactFullSeqScalarRange(lo,hi).generate[\T\](red,body)` named `Generator`'s finder (`...Arrow⟦fortress\|FortressBuiltin\%Object,...⟧`) on one draw and the object's own (`...Arrow⟦com\|sun\|...\|FZZ32,...⟧`) on the other: `genericMethodFinderName` returned the first declaration, in `allMethods`' set order, whose types at the receiver's instance give the call's schema, and the receiver's class has both finders (a generic narrowing finder forwards one to the other). Fix (`96e2030466`): the declarations by place. Both behave alike; the order is the only difference.

The closure tables' edge that the brief named (two tabled declarations of one name, line and column): the measures show no closure-table field differing (section 4), read, not built. `PLACE_ORDER`'s absolute file names (`CodeGen.java:1363`) were left: they order the same way in two compiles of one source at one path, so no hash mode reaches them, and no test inside one tree can show a layout's order (decision 4).

### R-1357, a payload object's bridges

A payload object's class (`FlatString` over `FJavaString`, the number objects over their `F...` classes) extends its payload class, the class of no supertrait, so it lacked every bridge that its supertraits' classes hold, as `String`'s `Generator⟦ZZ32⟧ indices()` at `Indexed`'s descriptor ('AbstractMethodError'). The object pass skipped three passes for it (`payloadObjectSuper == null` and `payload == null` guards). Now a payload object's class writes `laterSupertraitBridges` and `tupleElementsMethods` with an empty first-supertrait set (its `alreadyIncluded` is empty, `CodeGen.java:1147`), and `narrowingBridges`. The prelude's number objects take the same passes: the library order compiled `CompilerBuiltin` and every compiled test of the rung ran on it.

### R-1353, a generic arm at a pair

The generic arm cast the member's closure to the arrow of `f.getParameters().size()` parameters, one, and passed the pair as one value, where the closure's `apply` takes the pair's elements (F-378). Now, where the dispatch method takes the pair as one value (`tuple_arms[i]`), the arm casts to the arrow of the tuple's arity and passes the elements, read as `Any` through the pair's `AnyTuple⟦2⟧` interface (`o1`, `o2`; the closure's `apply` takes `Object`s), and where the dispatch method takes the elements (`element_arms[i]`), it casts to the arrow of their number and passes them as loaded. The plain arm's `pushTupleElements` reads the typed getters of the tuple's interface, which a generic arm cannot name at its unfilled `T`.

### A whole array printed (NEW-D-1)

Traced: the class that failed, `\=AbstractArrow⟦Tuple⟦Indexed⟦Tuple⟦FZZ32,T⟧,FZZ32⟧,Arrow⟦Tuple⟦FZZ32,FRR64⟧,String⟧,…⟧,String⟧`, is the closure of `mapReduce[\String\]` loaded by `RTHelpers.findGenericMethodClosure`, whose class name joins the call site's string of static arguments, its first the receiver's type. In `ReadableArray1[\T,b0,s0\]`'s `asString` (`Library/FortressLibrary.fss:2616-2627`) the receiver, `self.indexValuePairs`, is an `Indexed[\(ZZ32,T),ZZ32\]`, and `javap -c -p` of `FortressLibrary$ReadableArray1⟦⟧$DefaultTraitMethods` (the one library's jar at `1deea73452`) shows the string written as a constant that names `T`:

    112: ldc2_w        #87                 // long -8365542841512620608l
    115: ldc           #90                 // String ⟦fortress/FortressLibrary$Indexed⟦Tuple⟦com/sun/fortress/compiler/runtimeValues/FZZ32,T⟧,...FZZ32⟧,fortress/FortressLibrary$String⟧

where `b0` and `s0` in the same method go through `CONST."\=Nat\,⟦b0⟧"`, the string that the class loader makes when it instantiates the template. `isSymbolic` (`CodeGen.java:8158` at the base) found a type variable only at the top of a static argument or in a trait type's arguments, not in a tuple. Fix: it reads the whole static argument, a type variable or a size's name anywhere (`5fbd97a3cc`). The cause is the code generator's; the library's text is unchanged (the brief's reserved point not reached).

R-1430's program, run once after this fix compiled on the one library (the list concatenation of `tests/AnyListElementTypeWalk.fss:11`, in a scratch program with a `typecase` in place of `|c|`, which the checker refuses on an `AnyList`), still dies: 'REACHED', then 'java.lang.NoClassDefFoundError: E#160$RTTIc'. Its class names a `where`-clause variable of `AnyList`'s `comprises` clause, which no static argument's string carries: one cause does not hold both, and R-1430 stays as it is.

### The rows found not small (fork X3)

- **R-1354.** The closure-table owner of `OverloadSet.generateClosureTableOwner` was named at the declaring trait's arguments from the method's self type, `Red[\T, T\]` (a change tried and reverted; its diff is not committed). The run then passed the index error and died at the next site of the same mechanism: 'Unable to read serialized data for ...Red☝distribute⟦⟧✉$\=✚Arrow⟦Tuple⟦☝,...Red⟦T,K⟧⟧,...Pair⟦K⟧⟧' (`junit.sh r1354b`, 22:59Z), the arm naming the template at the instance's arrow (`Red⟦T,K⟧`) where the template is `Red⟦R,K⟧`'s, and passing the RTTIs of `Sm`'s one parameter where the template takes `R` and `L`. The fix reaches the generic arm's template name and its static arguments in `generateCall`, past the member that the section names. Stays open; the test stays `XXXInheritedGenericBesidePlainMethod`.
- **R-1212.** Code generation stops, 'duplicate entry' (`compiler_tests/XXXGenericBoundsSharedNameCompiled`, section 2). The two arms' classes are named from the name, an empty static-parameter part and the generic arrow, which names `T` and not its bound, at the definition (`CodeGen.nonCollidingClosureName`) and at the arm's use (`OverloadSet.generateCall`); named apart, as with the second parameter renamed `U`, the program compiles and the run dies as R-537's does ('Unable to read serialized data', `XXXOverloadTwoGenericBare`, `junit.sh r1354`, 22:57Z). So the section's test, compiled and run asserting both calls, cannot pass by this row's fix: not small. The row gains a reproducer, the expected failure.
- **R-1389.** The table's name is the finder's with a suffix (`table_name = cacheTableName(method_name)`, `CodeGen.generateGenericMethod`), so the two methods' finders share a name too, and a call names its finder from the checker's overloading schema (`genericMethodFinderName`), which erases the method's static parameter at its header's bound, `Object` for both: naming the two apart reaches the finder's name and the call's, past the table's. Read in the code, not built. The test stays `XXXWhereBoundMethodOverloadCompiled`.
- **R-1369.** A later dotted or functional call on `w` names the class of `w`'s static type at the opened size, at each call site (the receiver's cast and the method's owner, a functional method's parameter cast); carrying `w` at its nearest supertype that names no opened size reaches every such site, and a call of a declaration that the supertype does not declare, as `ReadableArray1`'s `|self|`. Read in the code, not built. The test stays `XXXOneLibraryRunOpenedSizeResult`.

Each of the four tests was promoted before the attempt and renamed back; none of the four rows' promotions is in a commit.

## 2. The failing runs and the passing runs

The failing runs, on the base's code, each before the first build of an edit (22:18:50Z):

    $ echo "Expected failure: on the base's code, NarrowingBridgeOrderJUTest and DispatchInferenceOrderJUTest, compiled alone ahead of the base's build and run by hand under the default identity hashes, fail their 3 tests ..."
    $ (cd ProjectFortress && java $JAVA_FLAGS [-XX:+UnlockExperimentalVMOptions -XX:hashCode=0] -Dfortress.caches=<copy of the caches> -cp "<scratch classes>:$CP" junit.textui.TestRunner com.sun.fortress.compiler.codegen.<Class>)   (22:16:34Z, 22:16:44Z)
    default: ... the object's bridges of m ... expected:<[Ka, Kb, Kc, Kd, Ke]> but was:<[Kb, Ke, Kd, Kc, Ka]>
    default: ... the trait's bridges of m ... but was:<[Kb, Kd, Ka, Kc, Ke]>
    hashCode=0: ... the object's bridges of m ... but was:<[Kd, Ke, Kc, Ka, Kb]>; the trait's ... but was:<[Kd, Kc, Ka, Ke, Kb]>
    default: ... expected:<...6,8 8,6 6,10 10,6 6,12 12,6 6,14 14,6> but was:<...8,12 12,8 8,14 14,8 8,10 10,8 8,6 6,8>
    hashCode=0: ... but was:<...12,10 10,12 12,14 14,12 12,8 8,12 12,6 6,12>

    $ echo "Expected failure: on the base's code: TupleStaticArgDispatchCompiledLink green, ... run red with IllegalMonitorStateException; DispatchGenericTupleArmLink green, ... ClassCastException; WhereBoundMethodOverloadCompiledLink green, ... ClassFormatError ...; InheritedGenericBesidePlainMethodLink green, ... IndexOutOfBoundsException; GenericBoundsSharedNameCompiled's link red, ZipException duplicate entry, and its run red"
    $ ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh base1 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test DispatchGenericTupleArmLink.test DispatchGenericTupleArm.test WhereBoundMethodOverloadCompiledLink.test WhereBoundMethodOverloadCompiled.test InheritedGenericBesidePlainMethodLink.test InheritedGenericBesidePlainMethod.test GenericBoundsSharedNameCompiled.test   (22:17:35Z)
    F. run ProjectFortress/compiler_tests/TupleStaticArgDispatchCompiled (412ms) REACHED
    java.lang.IllegalMonitorStateException
    F. run ProjectFortress/compiler_tests/DispatchGenericTupleArm (366ms) REACHED
    Caused by: java.lang.ClassCastException: class DispatchGenericTupleArm?$\=g?...?$\=?Arrow?Tuple?T,T?,fortress\|CompilerBuiltin\%String? cannot be cast to class \=AbstractArrow?java\|lang\|Obje...
    Tests run: 14,  Failures: 6,  Errors: 0

    $ echo "Expected failure: on the base's code, under the one library: OneLibraryRunMatrixElements's compile green and its run red with IllegalMonitorStateException; OneLibraryRunStringIndicesThroughIndexedLink green, its run red with AbstractMethodError at indices; ...; OneLibraryRunArrayAsString's link green and its run red with NoClassDefFoundError: T$RTTIc"
    $ FORTRESS_LIBRARY=one ONE_JVM=1 .../junit.sh base1one ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunMatrixElements.test OneLibraryRunStringIndicesThroughIndexedLink.test OneLibraryRunStringIndicesThroughIndexed.test OneLibraryRunOpenedSizeResultLink.test OneLibraryRunOpenedSizeResult.test OneLibraryRunArrayAsString.test   (22:17:53Z)
    java.lang.IllegalMonitorStateException
    Caused by: java.lang.AbstractMethodError: Receiver class FlatString$FlatString does not define or inherit an implementation of the resolved method 'abstract fortress.FortressLibrary$\=Generator?...
    Caused by: java.lang.NoClassDefFoundError: T$RTTIc
    Tests run: 24,  Failures: 4,  Errors: 0

The third order's test, on the code before its edit (`bfa95e82fc`, whose `genericMethodFinderName` is the base's, unchanged; built before it was edited), by hand as above, 22:40:27Z:

    Expected failure: on the code before the edit of genericMethodFinderName (the base's member, unchanged at bfa95e82fc), GenericFinderOrderJUTest by hand fails under the default hashes and under -XX:hashCode=0 ...
    default: ... g2 calls the finder that g1 calls, by the same declaration expected:<...fortress/CompilerBuiltin$Object...> but was:<...com/sun/fortress/compiler/runtimeValues/FZZ32...>
    hashCode=0: ... expected:<...com/sun/fortress/compiler/runtimeValues/FZZ32...> but was:<...fortress/CompilerBuiltin$Object...>

The passing runs:

- R-1300: `ONE_JVM=1 .../junit.sh r1300 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test TupleStaticArgDispatchCompiled.test`: 'OK (3 tests)', the run 'REACHED', 'PASS'; `FORTRESS_LIBRARY=one ... junit.sh r1300one ... OneLibraryComponents.test OneLibraryRunMatrixElements.test`: '. run ProjectFortress/one_library_tests/OneLibraryRunMatrixElements (1442ms) PASS', 'OK (16 tests)'.
- R-996: by hand on the build of `bfa95e82fc`, under each mode: 'default NarrowingBridgeOrderJUTest: OK (2 tests)', 'default DispatchInferenceOrderJUTest: OK (1 test)', 'hc0 NarrowingBridgeOrderJUTest: OK (2 tests)', 'hc0 DispatchInferenceOrderJUTest: OK (1 test)', and the three earlier order tests 'OK (5 tests)', 'OK (6 tests)', 'OK (4 tests)' under each; on the build of `1deea73452`: 'default GenericFinderOrderJUTest: OK (1 test)', 'hc0 GenericFinderOrderJUTest: OK (1 test)'.
- R-1357 and R-1353: `junit.sh r1357 ... DispatchGenericTupleArmLink.test DispatchGenericTupleArm.test`: 'OK (3 tests)'; `FORTRESS_LIBRARY=one ... junit.sh r1357one ... OneLibraryRunStringIndicesThroughIndexedLink.test OneLibraryRunStringIndicesThroughIndexed.test OneLibraryRunHello.test OneLibraryRunSeqOverStrings.test OneLibraryRunStringEquality.test OneLibraryRunGenericAsString.test`: 'REACHED', 'PASS' for the string's indices, each other run 'Passed'; 'Tests run: 24, Failures: 1' for `OneLibraryRunGenericAsString`, whose link is another file that the list left out ('Could not load OneLibraryGenericAsString'); with it, below, it passes.
- NEW-D-1: `FORTRESS_LIBRARY=one ... junit.sh arr ... OneLibraryComponents.test OneLibraryRunArrayAsString.test OneLibraryRunMatrixElements.test OneLibraryRunMatrixRead.test OneLibraryRunSeqOverStrings.test OneLibraryGenericAsString.test OneLibraryRunGenericAsString.test`: '. run ProjectFortress/one_library_tests/OneLibraryRunArrayAsString (1886ms) PASS', 'OK (24 tests)'.
- The expected failures on the final code (`5b42143876`'s build): 'compile ProjectFortress/compiler_tests/XXXGenericBoundsSharedNameCompiled java.lang.RuntimeException: java.util.zip.ZipException: duplicate entry: ... OK Saw expected exception', 'OK (1 test)'; 'run ProjectFortress/one_library_tests/XXXOneLibraryRunMatrixBoundsEquality (1646ms) REACHED', 'FAIL: two 2 by 2 matrices have equal bounds', 'Saw expected failure (Exit code != 0)', 'OK (16 tests)'. The first of them shown red on a deliberate fix, the second declaration's parameter renamed `U` for one run and restored: 'Saw failure, but did not satisfy compile_exception_contains; expected duplicate entry', 'FAILURES!!!'.


## 3. Where the fixes belong, and the precedents

- R-1300 and R-1426: the code generator's RTTI class writer, where rung R's trace put both; `MethodInstantiater.rttiReference` is the precedent for the factory's owner, its one other writer of a tuple's or an arrow's factory call (`grep -n "tupleRTTIclass\|arrowRTTIclass" ProjectFortress/src/com/sun/fortress -r` finds no third). The handler: the only `lazyInit` writer (`grep -rn '"lazyInit"' ProjectFortress/src/com/sun/fortress/`: `CodeGen.java:7385`, its call at `:7549`).
- R-996: run 4's E and run 1's F ordered a dispatch method's tests, a trait's forwarders and the closure tables by place; `byPlace` and `PLACE_ORDER` are the precedent, whose other sites in `CodeGen.java` already sort (`narrowingBridges`, `laterSupertraitBridges`, `overrideBridges`, `tabledInWrittenOrder`, `inWrittenOrder`): 3 more sites took the set's order, the two fixed here and the finder's.
- R-1357: `laterSupertraitBridges` and `narrowingBridges` are the passes that give an object's class the bridges its superclass does not hold; the payload guards were their only exception.
- R-1353: the plain arm's tuple elements (`pushTupleElements`, climb batch 39's rung P) are the precedent; the untyped getters of `AnyTuple⟦n⟧` are the run time's own way to read a tuple's elements as `Object`s (`InstantiatingClassloader.java:1768`, `:2304`).
- NEW-D-1: `isSymbolic`'s one caller, the generic method call (`CodeGen.java:8556`); `CONST` strings are the class loader's way for a template's strings (`Naming.opForString`, `RTHelpers.symbolicLdc`), already used where a static argument is a type variable.

## 4. R-996's measure, before and after

Two cold compiles, one under the default identity hashes and one under `-XX:+UnlockExperimentalVMOptions -XX:hashCode=0`, of the prelude's `LibraryBuiltin/CompilerBuiltin.fss` (into a copy of the build's caches without its entries) and of the one library's fourteen components (`OneLibraryComponents.test`'s list and order, `FORTRESS_LIBRARY=one`, into an empty caches folder), by the tree's `bin/fortress`; the classes compared by bytes, then by `javap -c -p` with constant-pool indices blanked, then the members as a multiset ("order only"). The script and the comparer are scratch (`tmp/`), as run 4's E ran them.

| code | prelude `CompilerBuiltin` (241 classes) | the one library's 14 components (2,194 classes) |
|---|---|---|
| base `0f595ad34f` (run 1's landing) | 3 differ: 1 order only (`CompilerBuiltin$Boolean$DefaultTraitMethods`), 2 code (the `NoneObject` and `SequentialGenerator` `nest` closures) | 33 differ: 17 order only, 16 code |
| `bfa95e82fc` (the two traced orders) | 0 | 1: `RangeInternals$\=fn@1345\!13-1355\!18⟦⟧`, code (the finder's name) |
| final, the build of `5b42143876` (the code of `564085f8a0`, the rung's last code) | 0 | 0 |

The base's 33 of the one library: `List.class`, `List⚙$||…`, `RangeInternals$BoundedRange2D$DefaultTraitMethods`, `…BoundedRange3D$DefaultTraitMethods`, `…BoundedScalarRange$DefaultTraitMethods`, `…ExtentScalarRange`, `…FullRange2D$DefaultTraitMethods`, `…FullRange3D$DefaultTraitMethods`, `…LeftScalarRange`, `…OpenScalarRange`, `FortressLibrary$Condition⟦⟧$DefaultTraitMethods`, `…FilterGenerator2⟦⟧$DefaultTraitMethods`, `…FullRange⟦⟧$DefaultTraitMethods`, `…ImmutableArray⟦⟧$DefaultTraitMethods`, `…ReadableArray⟦⟧$DefaultTraitMethods`, `…SimpleMappedIndexed⟦⟧`, `…SimpleMappedSeqGenerator⟦⟧`, `…SimpleNestedSeqGenerator⟦⟧`, `…ZeroIndexed⟦⟧$DefaultTraitMethods`, `FortressLibrary.class`, and the generic function classes `+`, `-`, `=`, `CAP`, `CMP`, `FORWARD_CMP` (three), `SQCAP` (three), `SQCUP`, `ProdReduction.distribute`, `SumReduction.distribute`. No closure-table field differed in any run.

## 5. What the specification settles, and its sentences

- R-1417: `Specification/basic/components/source-code.tex:459-468` now holds, after the sentence that lets a satisfying declaration contain undeclared members, "Each method declaration of a satisfying trait or object declaration that has no body, which is an abstract method declaration (\secref{methods}), and does not include the modifier \KWD{private} must be declared by the exported trait or object declaration.", in the box `revival-export-unexported-abstract` and its entry (`Specification/appendices/changes.tex`, "A method without a body that the API does not export"). The rule is `ExportChecker.allAbstractsMadePublic` (`scala_src/typechecker/ExportChecker.scala:881-893`; Tristan King's `aadfc4befe`, 2012-05-03): checked on R-1417's probe, `FORTRESS_LIBRARY=one bin/fortress typecheck ProbeAbstractMethodNotExported.fss`: 'due to Asbtract method k @ .../ProbeAbstractMethodNotExported.fss:7:3-8:1 is not declared in the API'. The label `revival-export-abstract` was taken (the 2026-10-25 entry on an abstract method of an exported trait, `changes.tex:4869`), so the new one has its own.
- P-184: `Specification/basic/expressions/aggregate.tex:164-180`. Before: "The horizontal dimension of an array is the last dimension mentioned in the array index." After: "The horizontal dimension of a two-dimensional array is the last dimension mentioned in the array index. ... A three-dimensional array expression keeps the indices of its two-dimensional parts and adds the plane as the last index: index 0 is the row, index 1 the position along the row, and index 2 the plane, the dimension that the repeated semicolons separate. Thus [1 2; 3 4;; 5 6; 7 8] holds 2 at index [0,1,0] and 5 at index [0,0,1].", in the box `revival-array-rank-three` and its entry ("The indices of a three-dimensional array expression"). Walk builds it: a scratch program printed 'cube[0,1,0] = 2, cube[0,0,1] = 5, cube[1,0,0] = 3'.
- The reasoning of both changes is here and in the entries; the brief asks for no decision record.
- Sentences made false: none. `grep -rn '~<row>' Specification --include=*.tex` for the rows closed here (1300, 1426, 996, 1357, 1353, 1417) prints nothing; for the rows that stay, `changes.tex:1753` (R-1369) and `:3294` (R-1212) stay true. No passage of the specification speaks of `lazyInit`, a payload object's bridges or the byte orders (`grep -rni "IllegalMonitor\|lazyInit\|payload object" Specification --include=*.tex`).
- The LaTeX: `(cd Specification/fortress && ./ant genSource && ./ant tex)` on the final tree: 'BUILD SUCCESSFUL' twice, and `grep -c 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' Specification/fortress/fortress.log` printed 0; the build's files removed (`git clean -fXq -- Specification`).

## 6. Every defect, with its home

| defect | home | where |
|---|---|---|
| R-1426, the `lazyInit` handler | 1, fixed | `TupleStaticArgDispatchCompiled` and the quoted run (section 1) |
| R-1300, an RTTI factory's owner at a tuple or an arrow | 1, fixed | `compiler_tests/TupleStaticArgDispatchCompiled`, `one_library_tests/OneLibraryRunMatrixElements` |
| R-996, three byte orders | 1, fixed | `compiler/codegen/NarrowingBridgeOrderJUTest`, `DispatchInferenceOrderJUTest`, `GenericFinderOrderJUTest`, and the measure |
| R-1357 | 1, fixed | `one_library_tests/OneLibraryRunStringIndicesThroughIndexed` |
| R-1353 | 1, fixed | `compiler_tests/DispatchGenericTupleArm` |
| NEW-D-1, a whole array printed | 1, fixed | `one_library_tests/OneLibraryRunArrayAsString`; its row in `record.md` for the gather to file and close |
| R-1417's sentence | 1, the text | `source-code.tex` (no test: prose) |
| R-1354 | 2, deferred, settled by "Applicability to Dotted Method Calls" | `compiler_tests/XXXInheritedGenericBesidePlainMethod` (unchanged); new line in `record.md` |
| R-1212 | 2, deferred | `compiler_tests/XXXGenericBoundsSharedNameCompiled` (new); new line |
| R-1389 | 2, deferred | `compiler_tests/XXXWhereBoundMethodOverloadCompiled` (unchanged); new line |
| R-1369 | 2, deferred | `one_library_tests/XXXOneLibraryRunOpenedSizeResult` (unchanged); new line |
| NEW-D-2, a matrix's bounds unequal compiled | 2, deferred: walk answers `true` and the library declares `Range2D`'s `=` (`Library/RangeInternals.fss:248`), the most specific declaration | `one_library_tests/XXXOneLibraryRunMatrixBoundsEquality` with its Link file; row in `record.md` |
| R-1430 | unchanged | run once after NEW-D-1's fix: the same failure (section 1) |
| NEW-D-3, C5's quick check compiled: a generic object's generic functional method called from another component | 2, deferred: walk passes the check, the dispatch's rule settles it; its reduced `XXX` test not written (it needs two components), the batch after's | reproducer `explorations/run-c5/fable/check/MicroGptQuick.fss`; row in `record.md` |

## 7. Decisions

1. **The handler of `lazyInit`: `aload 0; monitorexit; athrow` over the code inside the monitor** (fork D1's first way). Ways not taken: the loader leaving `InstantiatingClassloader` to the system loader (rung R's second way), which leaves the handler's store into `this` and its call of a debugging printer; keeping the try block over the double check outside the monitor, where a handler that exits the monitor would exit one not entered. Evidence: R-1300's program reached its first error, section 1.
2. **R-996's bridges: `byPlace` in `dumpOverloadedMethodChaining`'s loop**, not in `narrowingBridges` that the brief named: the trace put the order there (section 1). Way not taken: sorting the set's tuples by the `Functional`'s span alone, which `PLACE_ORDER` already extends with the providing type's name.
3. **R-996's inference: sort the lists of places by local**, the parameters' order; ways not taken: a `LinkedHashSet` in the `MultiMap` (a change to a shared utility, read by every user) or sorting the `TypeStructure`s by name (their names are a type's, not unique).
4. **`PLACE_ORDER`'s absolute file names left as they are.** Fork D1 asks an order that reads no absolute path; but two compiles of one source at one path order alike, no hash mode reaches it, and no test inside one tree shows the order of another layout, so a change there would go untested. Way not taken: compare the file names with the tree's home stripped, as `NodeFactory.terseSpan` names spans. Reported (forCurator, a settled fix for the batch after).
5. **The third order (the finder's name) fixed in this rung**, though the brief named two orders: it is R-996's claim ("two compiles of one source by one build can write ... in different orders"), in `CodeGen.java`, small, with its own test; without it the row could not close. Way not taken: reporting it with R-996's whole new line.
6. **R-1357: the three passes for a payload object, with an empty first-supertrait set**, as the brief gives it; way not taken: `narrowingBridges` alone, enough for the test, which would leave the later supertraits' generic finders and tuple-joining bridges out of the payload object's class.
7. **R-1353: the elements read through `AnyTuple⟦n⟧`'s untyped getters**; way not taken: the typed getters of the tuple's interface (`pushTupleElements`), which name the generic tuple's unfilled `T`.
8. **NEW-D-1 fixed in `isSymbolic`, the code generator** (fork D1: "the library's text unchanged"); ways not taken: in `RTHelpers.findGenericMethodClosure` (the string arrives with `T` already written), or `asString`'s text (a reserved point).
9. **R-1354, R-1212, R-1389, R-1369 reported, not fixed** (fork X3), each with its evidence in section 1; R-1354's partial change reverted rather than landed without a passing test.
10. **R-1212's reproducer an expected failure of the compile**, the row's pair as written, since its run test cannot pass by the row's fix (home 2).
11. **NEW-D-2 filed with an expected failure, not traced**: met behind R-1300 in the probe that the brief asked to run once; its cause is in the dispatch of `=` between components (by its shape, not read), outside the members this rung names.

## 8. Programs run old against new

- R-1300's program: base 'IllegalMonitorStateException' (`junit.sh base1`), handler alone 'StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7' (`junit.sh h1426`), both fixes 'PASS'.
- `MatrixSeq.fss`'s case (`OneLibraryRunMatrixElements`): base 'IllegalMonitorStateException', after 'PASS'.
- `WholeAssign2D.fss`: after, section 1 (the base's run is decision D's report's, 'IllegalMonitorStateException', not run again).
- The page's program (`OneLibraryRunArrayAsString`): base 'NoClassDefFoundError: T$RTTIc', after 'PASS'; walk printed 'u = [0#3][ 1.5 1.5 1.5 ]' (a scratch copy, `bin/fortress PrintVec.fss`).

## 9. Points to report

- Each row's fix by file and member: section 1's table.
- Tests failing on the base and passing after: section 2. Promoted: `XXXTupleStaticArgDispatchCompiled` to `TupleStaticArgDispatchCompiled`, `XXXOneLibraryRunStringIndicesThroughIndexed` to `OneLibraryRunStringIndicesThroughIndexed`, `XXXDispatchGenericTupleArm` to `DispatchGenericTupleArm`. New: `OneLibraryRunMatrixElements`, `OneLibraryRunArrayAsString`, the three JUnit order tests, and the expected failures `XXXGenericBoundsSharedNameCompiled` and `XXXOneLibraryRunMatrixBoundsEquality` (with `OneLibraryRunMatrixBoundsEqualityLink`). Withdrawn: `tests/XXXRankThreeLiteralOrderWalk.fss`.
- Rows not small: R-1354, R-1212, R-1389, R-1369, section 1, their new lines in `record.md`.
- R-1300's program with the handler's change alone: 'StringIndexOutOfBoundsException: Range [0, -1) out of bounds for length 7' in `instantiateTupleRTTI`, against 'IllegalMonitorStateException' on the base.
- R-996: section 4 and section 2.
- A whole array's printing: section 1; R-1430's run once after: the same 'NoClassDefFoundError: E#160$RTTIc'.
- C5's quick check compiled: the Fable C5's `check/MicroGptQuick.fss`, laid out as `explorations/run-c5/fable/walk.sh` lays it out, with a private copy of the tree's `caches-one` (filled by the rung's last one-library run), `FORTRESS_LIBRARY=one bin/fortress compile` on `ArrayAlgebra`, `MicroGptData` and `MicroGpt` (rc=0 each), `link MicroGptQuick.fss` (rc=0) and `run MicroGptQuick` (rc=1, 5 s), on the build of `5b42143876`. It ran past R-1300's wall and printed its first two checks, then died:

      loader: max |θ - P0| over 4192: diff 0.0 PASS
      corpus: rows of documents 0..15 that differ from the golden: diff 0.0 PASS
      java.lang.Error: java.lang.Error: Unable to read serialized data for MicroGpt?$juxtaposition???$\=?Arrow?Tuple?ArrayAlgebra\%Blocks?B?H? ,n,n?,ArrayAlgebra\%Blocks?B?H? ,n,c??,ArrayAlgebra\%Blocks?B?H? ,n,c??, recommend you delete the Fortress bytecode cache and relink
      Caused by: java.io.IOException: Resource not found : MicroGpt?$juxtaposition???$\=?Arrow?...xlation

  The call of `Blocks`' generic functional `juxtaposition` (`explorations/run-c5/fable/lib/ArrayAlgebra.fss:60`) from `MicroGpt` names the closure's template in the caller's component and at the call's instance, where `ArrayAlgebra.jar` holds `ArrayAlgebra⚙$juxtaposition⟦⟧✉$\=✚Arrow⟦Tuple⟦…Blocks⟦p,r,c⟧,…Blocks⟦p,c,e⟧⟧,…Blocks⟦p,r,e⟧⟧` (`unzip -l`): R-1402's mechanism across components. Filed NEW-D-3 (not reduced, not traced). Under walk on the same code (`explorations/run-c5/fable/walk.sh <tree> explorations/run-c5/fable/src MicroGptQuick`): 'VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS', 'rc=0 secs=26'.
- The specification's sentences: section 5.
- Open rows that cite a file edited, beyond the section's, each staying since fork X3 has the rung fix no row beyond its section's (P-180's list): `CodeGen.java`: R-1255, R-406, R-320, R-375, R-594, R-1257, R-1310, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345, R-1404; `OverloadSet.java`: R-509, R-854, R-499, R-538, R-724, R-851, R-1086, R-1228; `source-code.tex`: R-1432, R-320, R-343, R-354, R-357, R-769, R-834, R-835, R-841, R-844, R-1264 (rung C's), R-1348, R-30, R-237, R-465, R-1146, R-1147, R-1267, R-1287, R-1306, R-1307, R-1310, R-1311, R-1385, R-1425, R-813, R-814; `aggregate.tex`: R-1410, R-1077, R-1331, R-104, R-106, R-107, R-292, R-729, R-1356, R-1412, R-1413, R-1414, R-1415, R-1416, R-1245 (rungs N's and W2's where the batch names them).
- Files edited (STAGE_BLIND): `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/compiler/OverloadSet.java`, three JUnit tests beside `CodeGen.java`, `Specification/basic/components/source-code.tex`, `Specification/basic/expressions/aggregate.tex`, `Specification/appendices/changes.tex`, the tests of section 9, `ProjectFortress/tests/XXXRankThreeLiteralOrderWalk.fss` (withdrawn). No file beyond those the section names; no file of the library, the checker or walk; `RTHelpers.java`, `InstantiatingClassloader.java` and `Naming.java` unchanged.
- The stages: none run (the brief: "None"); the edits are the code generator's and the specification's.

## 10. The whole tracks

Once, on the final code (the build of `5b42143876`, whose code is the rung's last, `564085f8a0` adding only tests), after the measure, in one detached script (`tmp/`):

    $ ant testQuick   (23:23:05Z)
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 146.956 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 234.04 sec
        [junit] Tests run: 2085, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 761.072 sec
    BUILD SUCCESSFUL
    Total time: 12 minutes 45 seconds
    $ ant testOneLibrary   (23:35:52Z)
        [junit] Tests run: 201, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 333.568 sec
    BUILD SUCCESSFUL
    Total time: 5 minutes 37 seconds

The misc track's JUnit tests that read the build are the three new order tests and the three earlier ones, run by hand under both hash modes (section 2); `ant testSystem` is not run (no edit of walk or a shared phase). The four-thread atomic runs are the gate's (step 6): the rung's change of `lazyInit` alters only the path of an error inside an RTTI's initialisation, and no transaction or top-level variable.

The interpreter's suite on the compiled path (the brief's step 10): a list of the programs of `ProjectFortress/tests/` that the gate's list does not hold, that `suite-compiled-2026-11-24/programs.tsv` shows stopping at the run, and that this rung's changes could reach (generic method calls, dispatch at run time, tuples), each under both libraries: `TraitGenericMethodInference`, `MethodStaticArgOverloadedReceiver`, `DispatchWrittenStaticArgWalk`, `DispatchConvertedAgain`, `InferLoneBoundMentionsParamWalk`, `TopLevelTupleBindingOnceWalk`, and R-1430's `AnyListElementTypeWalk`. `explorations/coordinator/tools/suite-compiled/run.sh <list> - tmp/.../suite tmp/.../suite-out` (23:41:29Z): 'LISTED 14 PASS 0 FAIL 14 LEAVES 0 GONE 0', each failing by its own verdict for another cause (an inference or a conversion that differs from walk's, 'IndexOutOfBoundsException' for `MethodStaticArgOverloadedReceiver`, `AnyListElementTypeWalk`'s 'NoClassDefFoundError' of R-1430 under the one library and 12 checker errors under the prelude). No program joins `explorations/compile-ladder/gate/suite-compiled.tsv`; no listed program was run, the gate's step 7 runs them.

## 11. Names, commands, rules for the skills, questions

- Competing declarations of the names added (`git grep -l <name> -- ProjectFortress/tests ProjectFortress/*_tests ProjectFortress/src/com/sun/fortress`): `OneLibraryRunMatrixElements`, `OneLibraryRunArrayAsString`, `GenericBoundsSharedNameCompiled`, `OneLibraryRunMatrixBoundsEquality`, `NarrowingBridgeOrder`, `DispatchInferenceOrder`, `GenericFinderOrder` and `pushUntypedTupleElements` are found only in their own files.
- Commands worked out: the two cold compiles under the two hash modes and their class-by-class comparison, as section 4 describes them (scratch scripts, as run 4's E's); a JUnit test of the build run by hand under `-XX:hashCode=0` (run 4's E's command, `rung-compiled-exits-tasks/REPORT.md:272`); `javap` of a class whose name holds `⟦⟧` in a shell whose locale is not UTF-8: copy the class file to an ASCII name first ('Error: class not found: ...??????...' otherwise); C5's quick check compiled, laid out as `explorations/run-c5/fable/walk.sh` lays it out, with `FORTRESS_LIBRARY=one` and a private copy of `caches-one`, `compile` on `ArrayAlgebra`, `MicroGptData`, `MicroGpt`, then `link MicroGptQuick.fss` and `run MicroGptQuick`.
- Rules for the skills: a loop of the code generator over a set of `Functional`s, of triples holding them or of `TypeStructure`s iterates in identity-hash order, so it writes bytes in an order that two compiles can disagree on; sort it, by place or by local (this rung's three tests). A script that `cd`s before a `fortress` command takes `FORTRESS_CACHES` as an absolute path: a relative one names a folder under the new directory (this rung's first measure wrote its caches under `ProjectFortress/tmp/` and was stopped and run again). `references/compiler.md`, "What the compiled path cannot compile yet", the sentence on R-1300 ('can die at run time with `IllegalMonitorStateException`'), is false now (`record.md`).
- Questions for the curator: none. The items left open are settled fixes for the batch after (the result's `forCurator`).
