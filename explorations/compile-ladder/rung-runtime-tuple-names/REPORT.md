<!-- Climb batch 40, run 1, rung R (rung-runtime-tuple-names): the run time's names of tuples, natives and inherited arms. R-1279 and R-1371 closed by naming a tuple static argument Tuple; R-1388 by the compiled ilk at the trait; R-1368 by an interface's element methods; the arrow form of R-1279 fixed beside it; R-1300 and R-1354 traced to the code generator for run 2's rung D; the Fable C5 compiled to R-1300 at seq(m). -->

# Rung R: the run time's names of tuples, natives and inherited arms

- problem: the planner's probe met R-1279 at C5's `flat`, `|ms|` and `seq(ms)` over a varargs array of matrices, 'ClassCastException' to a class at `ConcreteTuple` (`explorations/compile-ladder/plan-40/probes/recheck/notes.md:20`, wall 6); the rows R-1388, R-1354 and R-1368 came from climb batch 39's reviews (`explorations/coordinator/CLIMB-BATCH-40.md:485`, fork X2).
- spec: `Specification/basic/types-vals-vars.tex:309-362`, "Tuple Types" (a tuple type is its elements' types, whatever class carries it); `Specification/basic/expressions/method-invocation.tex`, "Dotted Method Invocations" (R-1368); none for the ilk, `grep -rn 'ilkName' Specification/basic Specification/basic-lib` prints nothing (R-1388 is silent; the rule is the curator's decision in the row).
- precedent: `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:7153-7161`, a payload object's RTTI `className()` that names its type as a static argument's name is formed (RTHelpers), its class staying the object's; for the ilk, walk's table of the five objects by their component, `ProjectFortress/src/com/sun/fortress/interpreter/evaluator/types/LanguageTypes.java:26-43`; for the element methods, the class loader's own twin of a method at a tuple's elements, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java:172-207`.
- deviation: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrowRTTI.java:60-78`, a file beyond the section's list, the arrow form of R-1279's fix (decision 7); `ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java:77-108`, the interface's element methods written at its end and not beside each method as the class's twin is, so that one the interface already declares is not written twice (decision 6).
- historical: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/TupleRTTI.java:43-53`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrowRTTI.java:60-78`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java:77-108,146,159-171`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java:101-116` (all four files are in the team's tree at `a874948ac`; the member `typeName` is the revival's, `6bec1b0045`).

Two launches worked this rung. The first (transcript `agent-ac7b316143cdafbda`, 12:46 to 12:48 UTC) seeded the worktree, pushed the branch and read code; it wrote, built and committed nothing. This launch ran from the start on what it left: the worktree at the base, no commits, no edits, its build the base's (no code differs between the base build's commit `f7f7f7edc4` and the base `206b7614a0`: `git diff --name-only f7f7f7edc4 206b7614a0 -- ProjectFortress/src ProjectFortress/src-one ProjectFortress/astgen build.xml Library ProjectFortress/LibraryBuiltin` printed nothing).

## 1. What changed and why, row by row

Commits on `wip/rung-runtime-tuple-names`, in order: `c408437021` (R-1279, R-1371), `5fd592a938` (R-1388), `6acc561fad` (R-1368), `79dc0a5472` (the arrow name). The last code state is `79dc0a5472`.

### R-1279: a tuple named from its run-time type (closes), and R-1371 run once after (closes)

`TupleRTTI.className()` (`compiler/runtimeValues/TupleRTTI.java:43-53`) gave `ConcreteTuple⟦…⟧`, the stem of the class of a tuple value. That name is read in one place only: where the run time forms a static argument's name from a run-time descriptor, in `RTHelpers.getRTTIclass` (`runtimeSystem/RTHelpers.java:35`, `:41`), which names a generic RTTI's class from its factory's arguments, and in `RTHelpers.loadClosureClass` (`:174-175`), which names a dispatcher's or an opened call's instance; and in `TupleRTTI` and `ArrowRTTI` for their elements (`grep -rn 'className()' ProjectFortress/src/com/sun/fortress/compiler ProjectFortress/src/com/sun/fortress/runtimeSystem ProjectFortress/src-one`). The code generator names the same type `Tuple⟦…⟧` (`NamingCzar.makeTupleDescriptor`, `compiler/NamingCzar.java:1276-1285`), so an instance made from run-time types and one the code names were two classes, and a cast between them failed: `|ms|` of a varargs array of matrices (`ReadableArray1⟦Array⟦FRR64,ConcreteTuple⟦…⟧⟧,0,2⟧`), `seq(ms)` (`MappedGenerator⟦…ConcreteTuple…⟧`), `|_|` of a list of pairs, and `array[\(ZZ32,String)\](m)` at a size computed at run time (R-1371, `PrimitiveArray⟦ConcreteTuple⟦…⟧,3⟧` cast to `Array⟦Tuple⟦…⟧,…⟧`). The method now writes `Tuple`. No class's stem comes from this name: each reader puts it inside the brackets of a name whose stem comes from elsewhere, the RTTI's own class from `Naming.rttiClassToBaseClass` (`runtimeSystem/Naming.java:1132-1141`, `ConcreteTuple` for a tuple's), a closure's from the code generator; so `ConcreteTuple` stays the stem of the class that the loader makes for a tuple value (`InstantiatingClassloader.java:342-343`), as fork R1 asks. A nested tuple's descriptor's own class is now `ConcreteTuple⟦Tuple⟦A,B⟧,C⟧`, the class the code generator gives the value (`CodeGen.makeTupleOfSpecifiedType`, `CodeGen.java:4690-4699`, "Concrete" before the type's name), where it was `ConcreteTuple⟦ConcreteTuple⟦A,B⟧,C⟧`, a class no value has.

R-1371's pair, run once after the fix, passed ('Did not see expected failure'), so it was promoted and closes.

### R-1300: traced, for run 2's rung D (stays open)

The first error is not in the RTTI's initialisation but in the class it names. Read with the JVM's exception log (`-Xlog:exceptions=info`) on R-1300's program and on `MatrixSeq.fss`, on this tree, no code changed:

- class `java.lang.StringIndexOutOfBoundsException`, message 'Range [0, -1) out of bounds for length 7', thrown by `InstantiatingClassloader.instantiateTupleRTTI` (`runtimeSystem/InstantiatingClassloader.java:1901-1905`, `name.substring(0,dollar_at)` with no `$` in the name), loading the class `Tuple*2`;
- that name comes from `CodeGen.generateTupleTypeReference` (`compiler/codegen/CodeGen.java:7586`), which calls the factory of `Naming.tupleRTTIclass(n)`, `Tuple*2`, where the RTTI class is `Tuple*2$RTTIc`: `MethodInstantiater.rttiReference` writes the same factory call through `Naming.stemClassToRTTIclass` (`runtimeSystem/MethodInstantiater.java:111`, `:135`). `generateArrowTypeReference` (`CodeGen.java:7605`) names `Arrow*N` alike, and `instantiateArrowRTTI` (`InstantiatingClassloader.java:1642-1646`) fails the same way;
- the `lazyInit` handler (`CodeGen.java:7235-7242`) then stores the exception in local 0 and calls `InstantiatingClassloader.eep`; the RTTI class's loader, the instantiating class loader, does not leave that class to the system loader (`InstantiatingClassloader.mustUseSystemLoader`, `:2969-2991`, lists `MainWrapper` and `Naming` but not `InstantiatingClassloader`), so it loads a second copy, whose static initializer throws 'Second classloader detected!!' (`InstantiatingClassloader.java:124`). That error leaves `lazyInit` with the monitor held, and the JVM reports 'IllegalMonitorStateException' at the frame's exit. So the handler's store into local 0, which probe A read as the cause, is never reached here: `eep` throws first. Exception log lines (R-1300's program, `tmp/` scratch copy, run by `bin/fortress run` with `JAVA_FLAGS=... -Xlog:exceptions=info:file=...`):

      Exception <a 'java/lang/StringIndexOutOfBoundsException'{0x000000070af69828}: Range [0, -1) out of bounds for length 7>
       thrown in interpreter method <{method} {0x00007fa62440c720} 'instantiateTupleRTTI' '(Ljava/lang/String;)[B' in 'com/sun/fortress/runtimeSystem/InstantiatingClassloader'>
      Found matching handler for exception of type "java.lang.StringIndexOutOfBoundsException" in method "lazyInit" at BCI: 40
      Exception <a 'java/lang/Error'{0x000000070af844e8}: Second classloader detected!!>
      Exception <a 'java/lang/IllegalMonitorStateException'{0x000000070af85f88}>

The cause is in `CodeGen.java`, rung F's file in this run, so nothing was fixed there (section's step 2). A scratch copy of `CodeGen.java` (never in the tree) with the two factory owners written `Naming.stemClassToRTTIclass(Naming.tupleRTTIclass(n))` and `…(Naming.arrowRTTIclass(n))`, and its handler rethrowing after `eep` in place of the store, compiled into a scratch class folder ahead of the build: R-1300's program compiled with it and run on this rung's final run time (`79dc0a5472`) printed `REACHED` and `PASS`, all six asserts, the arrow cases among them (which needed this rung's arrow name, section "The arrow form"; on the earlier code state `c408437021` the run reached the arrow case and died there, 'ArrowHolder cannot be cast to … Holder⟦AbstractArrow⟦String,FZZ32⟧⟧'). `RangeInternals` compiled with the same scratch class, and `MatrixSeq.fss` run on it, printed 's 9.0', walk's value. The scratch diff, for rung D:

    7237,7240c7237
    <            mv.visitVarInsn(ASTORE, 0);
    <            Label debugInternal = new Label();
    <            mv.visitLabel(debugInternal);
    <            mv.visitVarInsn(ALOAD, 0);
    ---
    >            mv.visitInsn(DUP);
    7241a7239
    >            mv.visitInsn(ATHROW);
    7586c7584
    <             String rttiClass = Naming.tupleRTTIclass(tupleElts.size());
    ---
    >             String rttiClass = Naming.stemClassToRTTIclass(Naming.tupleRTTIclass(tupleElts.size()));
    7605c7603
    <         String rttiClass = Naming.arrowRTTIclass(arrowTypeParts.size());
    ---
    >         String rttiClass = Naming.stemClassToRTTIclass(Naming.arrowRTTIclass(arrowTypeParts.size()));

The handler's call of `eep` cannot work from generated code under the instantiating class loader; rung D's handler should not call it (or the loader should leave `InstantiatingClassloader` to the system loader).

### R-1388: the compiled ilk (closes)

`stringOps.typeName` (`nativeHelpers/stringOps.java:96-99`), which the one library's `Object.ilkName` binds (`ProjectFortress/LibraryBuiltin/FortressBuiltin.fss:38-39`), named a value by its class: `FlatString` for a string literal, `Ratio` for a `QQ`. `fortressTypeName` (`:113-134`) now names the one library's five objects that hold a value of a trait of the language by that trait, from a table of their classes (`:101-111`): `FlatString$FlatString`, `String$CatString`, `String$EmptyString`, `String$SubString` by `String`, `fortress/FortressLibrary$Ratio` by `QQ`, at any depth of a type's name. Walk keeps its own answer: it answers this helper with its glue `ObjectPrims$ClassName` (`interpreter/glue/NativeApp.java:49-50`), so only the compiled path changes.

### R-1354: an inherited generic arm beside a plain method (traced; not small for this rung; stays open)

A scratch copy of `InstantiatingClassloader` printing the two lists that `Useful.map` pairs (`readAndExpandGenericThing`, `:474-476`), run on the base build's classes with R-1354's program, printed:

    SCRATCH expand XXXInheritedGenericBesidePlainMethod$Red?com/sun/fortress/compiler/runtimeValues/FZZ32?$DefaultTraitMethods
      xl=[R, L]
      sargs=[com/sun/fortress/compiler/runtimeValues/FZZ32]

The class loaded is `Red⟦FZZ32⟧$DefaultTraitMethods`, `Red`'s default-methods class at one static argument where `Red` has two. The dispatch method's inherited arm reads its closure table there (`javap` of the closure `…Sm☝distribute…`: `getstatic "…$Red⟦T⟧$DefaultTraitMethods".…distribute…`), a name that the method dispatch's `generateClosureTableOwner` (`compiler/OverloadSet.java:2796-2804`) forms from the declaring trait and the method's `FnNameInfo` static parameters, the receiver's (`Sm`'s `T`), where `Sm` extends `Red[\T, T\]`. The cause is in `OverloadSet.java`, rung F's file, so it is reported for run 2's rung D; R-1354's new line is in `record.md`.

### R-1368: a dotted call at a pair's elements on a generic trait (closes)

`g.pick(1, 2)` on `g: Grid[\(ZZ32,ZZ32)\]` calls `Grid⟦Tuple⟦FZZ32,FZZ32⟧⟧.pick(FZZ32, FZZ32)` through the interface. The class loader writes that element method only in a class instantiated at the tuple (`Instantiater.visitMethod`, its twin beside each method whose one parameter becomes a tuple, `:172-207`), as `Getter⟦Tuple⟦…⟧⟧$DefaultTraitMethods`, which `G` extends, holds it; the interface had none, so the call did not resolve: 'NoSuchMethodError'. The Instantiater now also declares each such method, abstract, in an interface instantiated at a tuple (`:159-171`), at the interface's end (`visitEnd`, `:77-108`), and not where the interface already declares one of that name and descriptor (the set `written`, `:107`, `:146`). A class file of version 1.6 holds no interface body, so the body stays the class's twin. The other way, the call passing the pair boxed (`CodeGen.callTakesTupleBoxed`) or `G` given the method (`CodeGen.tupleElementsMethods`), is in `CodeGen.java`, rung F's file (decision 6).

### The arrow form of R-1279 (fixed; no row)

`ArrowRTTI.className()` (`compiler/runtimeValues/ArrowRTTI.java:60-78`) wrote `AbstractArrow⟦d1,…,dn,r⟧`, the stem of a function value's class with the domain flattened, where the code generator names the type `Arrow⟦D,r⟧`, its domain one type, the snowman for none and a tuple for several (`NamingCzar.makeAnArrowDescriptor`, `compiler/NamingCzar.java:1358-1378`). R-1371's notes name it ('An arrow type's names `AbstractArrow⟦…⟧` (read, not run)'). Run on `c408437021`, a probe program in `tmp/` died where walk prints 'n 2' and 't 4':

    $ FORTRESS_LIBRARY=one bin/fortress run ArrowVarargs
    Caused by: java.lang.ClassCastException: class NativeArray$\=PrimImmutableArray?Arrow?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32?,2? cannot be cast to class fortress.FortressLibrary$\=ReadableArray1?AbstractArrow?…

The method now writes the code generator's name. It is the same mechanism as R-1279, one method, and R-1300's own test needs it to pass once rung D's fix lands (above); so it is fixed here, by its own test and commit (decision 7).

## 2. The tests: failing on the base, passing after

Each failing run below ran on the base's code: the first in this tree before its first edit, the others through `explorations/coordinator/tools/old-fortress.sh /home/user/fortress-base40 <tree>/tmp/rung-runtime-tuple-names/old-caches-one junit …` with `FORTRESS_LIBRARY=one`, the private caches a copy of the base build's `caches-one` (its fourteen jars), since this tree already held the R-1279 fix. Each passing line is from the last run after the last change of code, `junit.sh fix4` at `79dc0a5472`.

| test | expected failure, as echoed | failing run (base) | last run |
|---|---|---|---|
| `one_library_tests/OneLibraryRunTupleIndexedArrays` (new) | 'the harness reports FAILURES!!! for OneLibraryRunTupleIndexedArrays.test: its compile passes and its run exits non-zero with 'ClassCastException' naming a class at ConcreteTuple⟦FZZ32,FZZ32⟧ (R-1279), before PASS' | 12:54:20, below | PASS |
| `one_library_tests/OneLibraryRunOpenedSizeTupleElement` (promoted from `XXXOneLibraryRunOpenedSizeTupleElement`) | 'on the base's code the harness reports FAILURES!!! for OneLibraryRunOpenedSizeTupleElement.test: the link passes, and the run prints no PASS, dying with 'ClassCastException' naming PrimitiveArray at ConcreteTuple (R-1371)' | 13:00:04, below | PASS |
| `one_library_tests/ObjectIlkAtTraitOneLibrary` (promoted from `XXXObjectIlkAtTraitOneLibrary`) | 'on the base's code the harness reports FAILURES!!! for ObjectIlkAtTraitOneLibrary.test: the link passes, the run prints 'ilks FlatString Ratio' and dies at the first assert, 'FAIL: ... FlatString =/= ... String' (R-1388), so run_out_matches fails' | 13:06:47, below | PASS |
| `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait` (promoted from `XXXOneLibraryRunTupleElementsThroughGenericTrait`) | 'OneLibraryRunTupleElementsThroughGenericTrait.test's run dies with 'NoSuchMethodError' naming Grid⟦Tuple⟦FZZ32,FZZ32⟧⟧.pick(FZZ32, FZZ32) (R-1368)' | 13:15:05, below | PASS |
| `one_library_tests/OneLibraryRunArrowIndexedArrays` (new) | 'OneLibraryRunArrowIndexedArrays.test compiles, and its run dies at its first check with 'ClassCastException' naming ReadableArray1⟦AbstractArrow⟦FZZ32,FZZ32⟧,0,2⟧' | 13:15:05 and, with its cases of none and two parameters added, 13:16:20, below | PASS |

The R-1279 test, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh r1279base ProjectFortress/one_library_tests OneLibraryRunTupleIndexedArrays.test`, on the base's code (12:54:20):

    . compile ProjectFortress/one_library_tests/OneLibraryRunTupleIndexedArrays  OK (time = 6741ms)
    java.lang.ClassCastException
    Caused by: java.lang.ClassCastException: class NativeArray$\=PrimImmutableArray?fortress\|FortressLibrary\%Array?com\|sun\|fortress\|compiler\|runtimeValues\|FRR64,Tuple?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,com\|sun\|fortress\
    Tests run: 2,  Failures: 1,  Errors: 0

The harness cuts the line; the same jar run directly, `FORTRESS_LIBRARY=one bin/fortress run OneLibraryRunTupleIndexedArrays`, names the class cast to: '… cannot be cast to class fortress.FortressLibrary$\=ReadableArray1?fortress\|FortressLibrary\%Array?com\|sun\|fortress\|compiler\|runtimeValues\|FRR64,ConcreteTuple?…'. Two earlier runs of the test, before any edit, failed another way and were settled first: 'Operator <|_|> is not defined.' (the test lacked `import List.{...}`), then 'Right-hand side has type Any, but left-hand side is a tuple of 2 variables.' (the list literal had no static argument; it is now written `<|[\(ZZ32,String)\] …|>`).

R-1371's, on the old code (13:00:04):

    . link /home/user/fortress-runtime-tuple-names/ProjectFortress/one_library_tests/OneLibraryRunOpenedSizeTupleElement  OK (time = 6045ms)
    Caused by: java.lang.ClassCastException: class NativeArray$\=PrimitiveArray?ConcreteTuple?com\|sun\|fortress\|compiler\|runtimeValues\|FZZ32,fortress\|FortressLibrary\%String?,3? cannot be cast to class fortress.FortressLibrary$\=Array?Tuple?…
    Tests run: 3,  Failures: 1,  Errors: 0

R-1388's, on the old code (13:06:47):

    . run /home/user/fortress-runtime-tuple-names/ProjectFortress/one_library_tests/ObjectIlkAtTraitOneLibrary (1774ms) ilks FlatString Ratio
    FAIL: J10/0:FlatString =/= J6/0:String; a string literal's ilk is String
    Tests run: 3,  Failures: 1,  Errors: 0

R-1368's and the arrow test's, on the old code (13:15:05):

    Caused by: java.lang.NoSuchMethodError: 'com.sun.fortress.compiler.runtimeValues.FZZ32 OneLibraryRunTupleElementsThroughGenericTrait$\=Grid?Tuple?…FZZ32,…FZZ32??.pick(com.sun.fortress.compiler.runtimeValues.FZZ32, com.sun.fortress.compiler.runtimeValues.FZZ32)'
    Caused by: java.lang.ClassCastException: class NativeArray$\=PrimImmutableArray?Arrow?…FZZ32,…FZZ32?,2? cannot be cast to class fortress.FortressLibrary$\=ReadableArray1?AbstractArrow?…
    Tests run: 5,  Failures: 2,  Errors: 0

The arrow test with its three arities, on the old code (13:16:20): 'Caused by: java.lang.ClassCastException: class NativeArray$\=PrimImmutableArray?Arrow?… cannot be cast to class fortress.FortressLibrary$\=ReadableArray1?AbstractArrow?…', 'Tests run: 2,  Failures: 1,  Errors: 0'. Under walk the program prints `PASS` (`bin/fortress one_library_tests/OneLibraryRunArrowIndexedArrays.fss`).

The last run, `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh fix4 ProjectFortress/one_library_tests OneLibraryComponents.test OneLibraryRunTupleElementsThroughGenericTraitLink.test OneLibraryRunTupleElementsThroughGenericTrait.test OneLibraryRunArrowIndexedArrays.test OneLibraryRunTupleIndexedArrays.test OneLibraryRunOpenedSizeTupleElementLink.test OneLibraryRunOpenedSizeTupleElement.test ObjectIlkAtTraitOneLibraryLink.test ObjectIlkAtTraitOneLibrary.test`, after the build of `79dc0a5472`'s code (13:18 to 13:22):

    . run ProjectFortress/one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait (1198ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunArrowIndexedArrays (1322ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunTupleIndexedArrays (1479ms) PASS
    . run ProjectFortress/one_library_tests/OneLibraryRunOpenedSizeTupleElement (1473ms) PASS
    OK (27 tests)

and `ObjectIlkAtTraitOneLibrary`'s run in it printed 'ilks String QQ' and 'PASS'.

The rows that stay, on `79dc0a5472`'s code: `junit.sh r1354 ProjectFortress/compiler_tests InheritedGenericBesidePlainMethodLink.test XXXInheritedGenericBesidePlainMethod.test` printed 'Caused by: java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1', 'Saw expected failure (Exit code != 0)', 'OK (2 tests)'; `junit.sh r1300 ProjectFortress/compiler_tests TupleStaticArgDispatchCompiledLink.test XXXTupleStaticArgDispatchCompiled.test` (on `c408437021`) 'java.lang.IllegalMonitorStateException', 'Saw expected failure (Exit code != 0)', 'OK (2 tests)'.

The promotions renamed, each with `git mv`, its `component` line, `tests=` lines and keys: `XXXOneLibraryRunOpenedSizeTupleElement.fss`/`.test` to `OneLibraryRunOpenedSizeTupleElement.fss`/`.test`, `XXXObjectIlkAtTraitOneLibrary.fss`/`.test` to `ObjectIlkAtTraitOneLibrary.fss`/`.test`, `XXXOneLibraryRunTupleElementsThroughGenericTrait.fss`/`.test` to `OneLibraryRunTupleElementsThroughGenericTrait.fss`/`.test`; each `…Link.test` kept its name, its `tests=` renamed; each program's `REACHED` line removed; `ObjectIlkAtTraitOneLibrary` prints its two ilks, which its key `run_out_matches=(?s).*ilks String QQ\n.*PASS.*` checks, beside its two asserts.

## 3. Where the fix belongs, and the precedent search

- R-1279: the run time, not the code generator: the code generator's name is the type's everywhere it writes one, and the run time's `className()` is the one place a static argument's name is formed from a descriptor. The precedent, `CodeGen.java:7153-7161`, overrides `className()` for a payload object's RTTI for the same purpose ("where a static argument's name is formed from it (RTHelpers); its class stays the object's"); there is one other override of its kind, none fixed the tuple. Sites of the same defect in the same file: one, `ArrowRTTI.className()`, fixed beside it (decision 7); `RTTIsize.className()` and `VoidRTTI.className()` already give the code generator's names (`3`, the snowman).
- R-1388: the native that answers the ilk, `stringOps.typeName`, as the section names; walk's table (`LanguageTypes.java:26-43`) is the precedent, five objects told by their component.
- R-1368: the class loader's Instantiater, as the section names; the twin it writes in a class is the precedent.
- R-1300, R-1354: the code generator's `CodeGen.java` and `OverloadSet.java`, rung F's files in this run; not edited. The map's runtime section (`explorations/coordinator/map/modules-and-phases.md:421-439`, B.11) places the loader's generation of tuple and arrow RTTI classes and the Instantiater's renaming in the run time, where this rung's three fixes are, and the names the loader matches in `Naming.java`; the names it is handed come from the code generator.

## 4. What the specification settles

A tuple type is its elements' types and "Tuple types are covariant" (`Specification/basic/types-vals-vars.tex:330-334`): a value of `(ZZ32, ZZ32)` is one, whatever class carries it, so an array of them is an `Array[\RR64,(ZZ32,ZZ32)\]` whether its instance was named by the code or by its run-time type. The same holds of arrow types ("Arrow Types", same chapter). A dotted call with a pair at a parameter of the pair's type is applicable (`basic/expressions/method-invocation.tex`, "Dotted Method Invocations"), which R-1368's test asserts. The ilk's name is not in the specification (`grep -rn 'ilkName' Specification/basic Specification/basic-lib` prints nothing); R-1388's row states the curator's decision, the trait's name on both paths.

## 5. Old against new

- `OneLibraryRunTupleIndexedArrays`, `OneLibraryRunOpenedSizeTupleElement`, `ObjectIlkAtTraitOneLibrary`, `OneLibraryRunTupleElementsThroughGenericTrait`, `OneLibraryRunArrowIndexedArrays`: section 2.
- The probe's `VarargsMatrices.fss` on this tree (`c408437021`) printed 'n 2', walk's; `MatrixSeq.fss` still dies, 'IllegalMonitorStateException' in `RangeInternals$CompactFullRange2D$RTTIc.lazyInit` (R-1300). Their failures on the base are the probe's (`plan-40/probes/recheck/notes.md:20`), not run again.
- R-1354's program on the old code, `old-fortress.sh … compile` then `run XXXInheritedGenericBesidePlainMethod`: 'Caused by: java.lang.IndexOutOfBoundsException: Index 1 out of bounds for length 1', at `InstantiatingClassloader.readAndExpandGenericThing(InstantiatingClassloader.java:476)`.

## 6. The Fable C5 compiled

On `79dc0a5472`, C5's `src/`, `lib/` and `check/` and probe A's `programs/C5Step.fss` laid out in a scratch folder as `explorations/run-c5/fable/walk.sh` lays them out, `plan-40/probes/recheck/c5-program-hacks.patch` applied less its flat hack (the nine-parameter `flat` dropped from the `.fsi` and `.fss`; the hacks of R-448, R-1402, R-1352 and the `while` binding kept), and probe B's prototype (`plan-40/probes/loaders/loaders.patch`, its three library files) applied to copies of `File.fsi`, `FileSupport.fsi` and `FileSupport.fss` beside the programs; `FORTRESS_LIBRARY=one`, a private copy of the tree's `caches-one`. `bin/fortress compile` of `ArrayAlgebra`, `MicroGptData`, `MicroGpt` and `C5Step` exited 0, `link C5Step.fss` 0, and `run C5Step` printed walk's loader line and stopped in the step's `flat`:

    loader: params 4192 sum 4.289341802239118 abs 269.73691981194645
    Caused by: java.lang.IllegalMonitorStateException
    	at RangeInternals$CompactFullRange2D$RTTIc.lazyInit(/home/user/fortress-runtime-tuple-names/Library/RangeInternals.fss)
    	at ArrayAlgebra$\=fn@84\!9-21?4192?.apply(/home/user/fortress-runtime-tuple-names/tmp/rung-runtime-tuple-names/c5/w/src/ArrayAlgebra.fss:84)

`ArrayAlgebra.fss:84` is `for m ← seq(ms), e ← seq(m) do …`: past `seq(ms)`, R-1279's wall, it stops at `seq(m)`, R-1300, the probe's prediction. With `RangeInternals.jar` compiled by the scratch `CodeGen` of section 1 in a copy of the caches, the same `C5Step` ran to its end, exit 0, with the six lines that the probe's note gives as walk's (`plan-40/probes/recheck/notes.md:23-30`):

    loader: params 4192 sum 4.289341802239118 abs 269.73691981194645
    step 1 loss 3.365966947584851
    step 1 gradient sum -1.0199786713230348 abs 44.60259310986733 g[0] 0.0 g[4191] -0.002523065400316255
    Adam: theta sum 4.069264256348958 abs 270.53974334346765 m abs 6.6903889664801 v abs 0.04251130769099712
    step 2 loss 3.4242727838717717
    step 2 gradient sum -0.948002813184059 abs 41.39736306599763

## 7. Whole tracks, the stages, and the suite on the compiled path

The whole tracks, once, on the final code `79dc0a5472` (built, nothing changed after), in the background with logs under `tmp/`:

    $ ant testQuick
        [junit] Tests run: 86, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 150.561 sec
        [junit] Tests run: 263, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 228.59 sec
        [junit] Tests run: 2071, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 724.791 sec
    BUILD SUCCESSFUL
    Total time: 12 minutes 8 seconds

    $ ant testOneLibrary
        [junit] Tests run: 174, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 301.536 sec
    BUILD SUCCESSFUL
    Total time: 5 minutes 5 seconds

The library, othercompiler and compiler tracks (`ProjectFortress/TEST-RESULTS/fast-library`, `fast-othercompiler`, `fast-compiler`) and the onelibrary track. No `XXX` test of the tracks reported 'Did not see expected failure', so no program of the compiled tracks changed its verdict but this rung's own tests.

The stages: none, as the section says. Every path this rung edits: `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/TupleRTTI.java`, `ProjectFortress/src/com/sun/fortress/compiler/runtimeValues/ArrowRTTI.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/Instantiater.java`, `ProjectFortress/src/com/sun/fortress/nativeHelpers/stringOps.java`, the tests under `ProjectFortress/one_library_tests/`, and this folder (STAGE_BLIND). The four Java files are run time and a native the checker reads only by its methods' signatures, which did not change (`stringOps` gained a private field and a private method's lines); none is a checker's, walk's or a shared phase's file.

The suite on the compiled path (step 10): a list of 46 programs of `ProjectFortress/tests/` that the gate's list does not hold, each on two lines, under the one library and the prelude (`tmp/`, not committed): the 31 that the count of 2026-11-24 found stopping at their run (`explorations/compile-ladder/suite-compiled-2026-11-24/programs.tsv`, phase `run`) and still exist, R-1279's reproducer `tests/StrictEquivalenceRuleWalk.fss`, the programs that read an `ilkName` (`grep -l 'ilkName\|ilk(' tests/*.fss`) and those whose types put a tuple or an arrow inside a generic type (`grep -lE` for `array[\(`, `<|[\(`, `List[\(`, `(ZZ32, ZZ32)\]`, `-> ZZ32)...`, `Indexed[\(`), less those listed. Run on `79dc0a5472`, `explorations/coordinator/tools/suite-compiled/run.sh tmp/rung-runtime-tuple-names/suite-list.tsv - tmp/rung-runtime-tuple-names/suite tmp/rung-runtime-tuple-names/suite-out`, detached:

    LISTED	92	PASS 3	FAIL 89	LEAVES 0	GONE 0
    CANDIDATES	0	JOINS 0
    EXIT=1

(`EXIT=1` and the 89 failures are the list's own: every program of it is "listed" to the script.) `suite-out/verdicts.tsv` shows three passing, each under the one library, and this rung's commit adds them to `explorations/compile-ladder/gate/suite-compiled.tsv`: `tests/RatioReadAtQQWalk.fss`, `tests/StringIlkWalk.fss` and `tests/XXXListMapPairFunctionWalk.fss`. On the old code (`old-fortress.sh … compile` and `run`, `FORTRESS_LIBRARY=one`) each fails for one of this rung's rows: 'FAIL: J5/0:Ratio =/= J2/0:QQ; the ilk of a QQ' and 'FAIL: J10/0:FlatString =/= J6/0:String; a string literal's ilk is String' (R-1388), 'ClassCastException: class NativeArray$\=PrimImmutableArray?Tuple?…FZZ32,…String?,2? cannot be cast to class …ReadableArray1?ConcreteTuple?…' (R-1279).

Two programs of the list now stop at a wall that stood behind R-1279, each a case of an open row, whose new line `record.md` gives:

- `tests/StrictEquivalenceRuleWalk.fss`, R-1279's reproducer, gets past R-1279's site and stops at `:53`, `assert((s1, 1) = (s2, 1), …)`: 'ClassCastException: class fortress.FortressLibrary$ZZ32 cannot be cast to class fortress.FortressLibrary$NaturalNumeral?1,10,1?'. Reduced to `(s, 1) = (t, 1)` for two `String`s (a `tmp/` probe), it dies so on this tree and on the old code alike, and walk prints `PASS`: the checker keeps the numerals' own type at the pair `=`'s type parameter that they alone fix, the case of R-1380 ("here they stand as elements of a pair at a tuple parameter, which the checker's meeting rule does not reach"), whose new line names it.
- `tests/ListEqualityElementwise.fss` stops at `:22`, `p = q` for two lists of pairs, in `List`'s `=` (`Library/List.fss:126`): 'ClassCastException: class \=ConcreteTuple?…FZZ32,…FZZ32? cannot be cast to class fortress.FortressLibrary$\=StandardPartialOrder?Tuple?…FZZ32,…FZZ32??'. Reduced to that line (a `tmp/` probe), it dies so on this tree, and at R-1279's `ReadableArray1⟦ConcreteTuple⟦…⟧…⟧` on the old code; walk prints `PASS`. `List`'s `=` is declared in the body of `trait List[\E\]`, which extends `LexicographicOrder[\List[\E\],E\] where { E extends StandardTotalOrder[\E\] }` (`Library/List.fsi:67-68`), so the checker checks `a=b` with that condition holding and the code casts the element to the trait, which a pair is not: R-773's case ("lets a member that it checked under a conditional extension's condition be called where the condition fails"), read in the code, whose new line names it.

## 8. Sentences of the specification made false

- `Specification/appendices/changes.tex:1753-1755`: "such a call of \VAR{array} at a tuple element type fails, its instance named at the class of the tuple's run-time descriptor (row~1371);" — false: the call runs (`OneLibraryRunOpenedSizeTupleElement`). Words that make the passage true, for run 2's rung D: "A value that such a call returns at a type that names the opened size fails at a later dotted or functional call on it (row~1369); and the compiled type checker refuses such a call written as an operand of juxtaposition (row~1370)." (the clause on row~1371 dropped), or, to keep the history, "… (row~1369); before 10~December 2026 such a call of \VAR{array} at a tuple element type failed, its instance named at the class of the tuple's run-time descriptor (row~1371); and …".
- `grep -rn '~<row>' Specification --include=*.tex` for 1279, 1388, 1368, 1371, 1354, 1300: only `changes.tex:1755` (row 1371), above. No other sentence names the rows, `ConcreteTuple`, `AbstractArrow` or the compiled ilk (`grep -rn 'ConcreteTuple\|AbstractArrow\|ilkName' Specification --include=*.tex`: only `changes.tex:5124` and `:5141`, which name the helper `stringOps.typeName` and stay true).

## 9. Points to report

- Each row's fix as made: R-1279, `TupleRTTI.className()` (`compiler/runtimeValues/TupleRTTI.java:43-53`); R-1371, none of its own (passes after R-1279's); R-1388, `stringOps.fortressTypeName` and its table `LANGUAGE_TRAITS` (`nativeHelpers/stringOps.java:101-116`); R-1368, `Instantiater.visitMethod` and `visitEnd` (`runtimeSystem/Instantiater.java:77-108`, `:146`, `:159-171`); the arrow form, `ArrowRTTI.className()` (`compiler/runtimeValues/ArrowRTTI.java:60-78`).
- Each test, failing on the base and passing after, and each promotion by its old and new name: section 2.
- Rows not small for this rung: R-1300 (cause in `CodeGen.java:7586`, `:7605`, and the handler `:7235-7242`) and R-1354 (cause in `OverloadSet.java:2796-2804`), both rung F's files in this run; their whole new lines are in `record.md`.
- R-1300's cause as traced, by file and member, for run 2's rung D: section 1, "R-1300".
- The specification's sentence made false: section 8.
- Open rows that cite a file this rung edits, beyond its section's, and why each stays (P-180; fork X3, which fixes no row beyond the section's): R-321 (`stringOps.java`; the prelude's `Object` overflows the stack at a member `toString`; it ends with the prelude at the switch-over); R-896 (`stringOps.java`; walk's `getProperty` at an empty name, walk's path, not this rung's); R-913 (`stringOps.java`; CONTESTED, the order of strings, a decision not on record); R-1056 (`Instantiater.java:131` in its notes; a generic operator's static `the_function` at a tuple: the class loader writes no twin for a static method; fixable in the Instantiater, but beyond the section by X3; for a later batch).
- Files edited, for STAGE_BLIND: section 7; one beyond the section's list, `compiler/runtimeValues/ArrowRTTI.java` (decision 7). `RTHelpers.java`, `RTTI.java` and `InstantiatingClassloader.java`, named by the section, are not edited.
- Reserved point, a program of the compiled tracks that changes its verdict besides this rung's tests: no program of the testFast tracks changed its verdict but this rung's tests (section 7); three programs of `ProjectFortress/tests/` now pass on the compiled path and join the gate's list, `tests/RatioReadAtQQWalk.fss`, `tests/StringIlkWalk.fss` and `tests/XXXListMapPairFunctionWalk.fss`, each failing on the old code for R-1388 or R-1279 (section 7); no listed program leaves.

## 10. Decisions

1. **R-1279 fixed in `TupleRTTI.className()`**, which now writes `Tuple`. Ways not taken: (a) a second method, a static argument's name, on `RTTI` and its subclasses, read by `RTHelpers` in place of `className()`: the same names by more code, since `className()` has no other reader (the grep in section 1); (b) rewriting `ConcreteTuple` to `Tuple` in `RTHelpers`' strings: misses the name inside an RTTI class's own name, which `getRTTIclass` forms from the same method. Fork R1 named the one-line form as the way not taken unless tests show that no class is made from the name; the code shows no stem formed from it (section 1), and the tracks pass on it (section 7). Its default, the tuple named `Tuple` where the run time names a static argument and `ConcreteTuple` the stem of a tuple value's class, is what the tree now does.
2. **R-1371 promoted, not fixed apart**: its test passed once R-1279's fix was in (fork X2: "A row run once after a sibling's fix is closed only if its test then passes").
3. **R-1300 and R-1354 not fixed**: their causes are in `CodeGen.java` and `OverloadSet.java`, rung F's files in this run (section's steps 2 and 4; fork X1). Way not taken for R-1300: making `instantiateTupleRTTI` accept a name without `$RTTIc` (the class loader, this rung's file), which would define a second RTTI class for one tuple arity, `Tuple*2` beside `Tuple*2$RTTIc`, each with its own dictionary of descriptors.
4. **R-1388 by a table of the five objects' classes in `stringOps`**, as walk tells them by their component. Ways not taken: the library's five objects each given an `ilkName` of their own (the library is rung Y's this run, and five declarations where the native answers for all); the class's simple name alone (`FlatString`, `Ratio`), which would rename a program's own object of either name, as walk does not (`LanguageTypes.java:37-43`).
5. **ObjectIlkAtTraitOneLibrary's keys**: the program prints its two ilks and the `.test` checks them with `run_out_matches`, beside the asserts, as the section asks ("its keys asserting String and QQ"); the other promotions keep `run_out_contains=PASS`, the promotion form of the skill's tests-writing.md.
6. **R-1368 in the Instantiater**, the interface declaring the element method abstract, written at the interface's end and not where it already declares one of that name and descriptor. Ways not taken: the call passing the pair boxed (`CodeGen.callTakesTupleBoxed`) or `G` given the method (`CodeGen.tupleElementsMethods`), both in `CodeGen.java`, rung F's file; a body in the interface, which a class file of version 1.6 cannot hold (the version stays, `compiler.md`'s "What the code generator does"). The element method is written for interfaces at every tuple instance, as the class's twin is; a class that implements such an interface without inheriting the twin (an object whose first trait is another) would answer the call with 'AbstractMethodError' where it answered 'NoSuchMethodError' before, no program known to show it.
7. **The arrow form fixed here, beyond the section's files**, in `ArrowRTTI.className()`, by its own test and commit. Way not taken: an `XXX` test and a new row for run 2. Evidence: the same mechanism and one method; R-1371's notes name it; a probe run died on it (section 1); R-1300's own test needs it to pass once rung D's fix lands (the scratch run of section 1); P-180. A point to report (section 9).
8. **The whole tracks, `ant testQuick` and `ant testOneLibrary`, not `ant testSystem`**: the section asks for those two. `stringOps` is a helper class that a `builtinPrimitive` string of the interpreter's library names, for which the skill's tests-running.md asks for both suites, but walk answers `stringOps.typeName` with its own glue (`interpreter/glue/NativeApp.java:49-50`), and this rung changed only that method's private helper; the gate runs `testSystem` and the gather the demos.
9. **The two walls met behind R-1279 recorded in their open rows, R-1380 and R-773, as whole new lines, not as new rows and not fixed**: each is a case of the row's stated cause (`ledger.py find --open` on the new words printed no other row; R-1380's notes name pairs of numerals at a tuple parameter, R-773's claim a member checked under a conditional extension's condition and called where it fails); their sites are the checker's, outside this rung's files (fork X3), and R-1380 is run 2's rung N's. Ways not taken: a new row for each, which would split one cause over two rows; an `XXX` test for each, which the rows' own reproducers cover for R-1380 and which R-773, whose reproducer is none, records by its row. Each row's notes with a note added passed 700 characters (`ledger.py check --rows`: 'notes-length: 1078' and '896'), so each line's notes are cut back.

## 11. Defects and their homes

| defect | home | where |
|---|---|---|
| R-1279, a tuple static argument named `ConcreteTuple` from its run-time type | 1, repaired | `one_library_tests/OneLibraryRunTupleIndexedArrays` |
| R-1371, `array` at a tuple element type and an opened size | 1, repaired | `one_library_tests/OneLibraryRunOpenedSizeTupleElement` |
| R-1388, the compiled ilk of a string and a `QQ` | 1, repaired | `one_library_tests/ObjectIlkAtTraitOneLibrary` |
| R-1368, a dotted call at a pair's elements on a generic trait | 1, repaired | `one_library_tests/OneLibraryRunTupleElementsThroughGenericTrait` |
| the arrow form: an arrow static argument named `AbstractArrow` with its domain flattened | 1, repaired | `one_library_tests/OneLibraryRunArrowIndexedArrays` |
| R-1300, traced: `CodeGen`'s tuple and arrow RTTI factory owners lack `$RTTIc` | 2, deferred, its `XXX` test gated | `compiler_tests/XXXTupleStaticArgDispatchCompiled`; R-1300's new line in `record.md` |
| R-1300's handler: `lazyInit`'s call of `eep` loads a second `InstantiatingClassloader` and leaves the monitor held | 2, part of R-1300 (its test fails through it) | R-1300's new line; `CodeGen.java:7235-7242`, `InstantiatingClassloader.java:124`, `:2969-2991` |
| R-1354, traced: the inherited arm's closure-table owner named at the receiver's static parameters | 2, deferred, its `XXX` test gated | `compiler_tests/XXXInheritedGenericBesidePlainMethod`; R-1354's new line in `record.md` |
| a pair of numerals' `=`, `(s, 1) = (t, 1)`, compiled, 'ClassCastException' to `NaturalNumeral⟦1,10,1⟧` (`tests/StrictEquivalenceRuleWalk.fss:53`) | 2, a case of R-1380, deferred to its row's fix (run 2's rung N has R-1380) | R-1380's new line in `record.md`; its gated expected failure `one_library_tests/XXXOneLibraryRunPairWithNumeralsEquality` (the skeptic's) |
| `List`'s `=` on two lists of pairs, compiled, 'ClassCastException' to `StandardPartialOrder⟦Tuple⟦…⟧⟧` (`tests/ListEqualityElementwise.fss:22`) | 2, a case of R-773, deferred: List's and the pair's `=` give the answer, walk's | R-773's new line in `record.md`; its gated expected failure `one_library_tests/XXXOneLibraryRunListOfPairsEquality` (the skeptic's) |

## 12. Machine

4 CPUs, Intel Xeon @ 2.30 GHz, OpenJDK 25, `FORTRESS_THREADS=1` for direct runs and 4 in the harness; no timing here is a measurement.

## 13. Commands worked out

- The first error behind an 'IllegalMonitorStateException' in an RTTI's `lazyInit`: run the compiled program with the JVM's exception log, `JAVA_FLAGS="… -Xlog:exceptions=info:file=<tmp>/exc.log" bin/fortress run P`, then `grep -n "Exception <" <tmp>/exc.log`, skipping the loader's own caught `ClassNotFoundException`, `NoSuchMethodError` and `NoSuchFieldException` lines; the log names each exception, the method that threw it and the handler that caught it, which the handler's own failure hides from the program's output.
- The old code on a one-library test: `old-fortress.sh` fills a new private folder from the base build's `caches`, which holds the prelude's jars only; for `FORTRESS_LIBRARY=one`, make the private folder first as a copy of the base build's `default_repository/caches-one` (its fourteen jars, 65 MB), then `FORTRESS_LIBRARY=one old-fortress.sh <base-build> <that folder> junit <tree>/ProjectFortress/one_library_tests/X.test …`.
- A scratch class of the run time ahead of a compiled run: `java -cp "<scratch classes>:$(bin/run_classpath)" com.sun.fortress.runtimeSystem.MainWrapper P`, with `FORTRESS_HOME` and `FORTRESS_CACHES` set as `bin/run` would; the instantiating class loader reads the run time's own classes through the class path, so the scratch class wins.

## 14. Rules for the skills

- A failure inside an RTTI's `lazyInit` shows only as 'IllegalMonitorStateException' (NEW-R-1): read the first error from the JVM's exception log (section 13), not from the program's output.
- `RTTI.className()` is a static argument's name, read by `RTHelpers` alone: a descriptor writes there the code generator's name of its type, never the stem of a value's class.

## 15. For FACTS, and questions for the curator

For FACTS: `record.md`, "For FACTS". Questions for the curator: none.
