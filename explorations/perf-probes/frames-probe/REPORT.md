<!-- The frames probe of 2026-12-14, a scratch probe that sizes rung F1477 (the frames fix of the representation program) for the curator's discussion of the class-file version block (R-1477, F-521): whether answering `getCommonSuperClass` for the class under construction removes the seven verifier fall-backs and lets the one library load at class-file version 51 (question a), whether a no-load registry can answer every query of a compile and a run (question b), and why the ASM bump (question c) was skipped. Written by a probe worker at the coordinator's brief, from `main` at `7462ce4ef5` (implementation equal to `b8fccfd90d`), in the seeded worktree `/home/user/fortress-frames` (branch `probe-frames-2026-12-14`, not pushed). Nothing of the original tree was changed on `main`: the scratch is the patch files beside this report. Marks: "(inferred)" is reasoning with no run; "(read in source)" was read in code, with no run. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. No timing was taken. -->

# The frames probe: the class under construction, a no-load registry, and rung F1477 (2026-12-14)

## 1. For the curator

**(a) Yes: the seven fall-backs go to zero, and the one library loads at version 51.** A 78-line change of one class (`a-current-class.patch`, `compiler/codegen/ManglingClassWriter.java`) lets `FortressClassWriter.getCommonSuperClass` answer a join with the class under construction from that class's own `visit` (its name, superclass and interfaces), loading nothing for it. With it:

| run | fall-backs before (today's code) | after (the patch) |
|---|---|---|
| `CC64MandelbrotStored`, version 50 | 7 (the 7 of F-521) | 0 |
| `CC64Mandelbrot`, version 50 | 4 | 0 |
| one-library suite (`ant testOneLibrary`, 243 tests, 84 run steps), version 50 | 366 lines over the 7 classes, plus 1 of R-1166's expected failure | not run at 50; at 51 no fall-back exists |
| one-library suite at version 51 | 83 of 243 tests fail, `VerifyError: Bad return type` in `FortressLibrary$ZZ` | 243 pass, 0 failures |

Built alone with the version raised (`a-raise-51.patch`), it passes the one-library track and `testQuick`'s three tracks at 51 (2,114, 263 and 86 tests, 0 failures). The compiled jars change in 8 classes only: the 7 number classes and `FlatString$FlatString`. The patch still loads every other class as ASM does, and still answers `java/lang/Object` for a name that it cannot load: 263 of the 510 compile queries and 826 of the 3,973 run queries of the one-library suite. None of those is load-bearing for the type-checking verifier today: the suite passes at 51.

**(b) Almost, at a design cost.** A registry that loads nothing (the class under construction, every class a writer of the JVM has begun, class-file headers from the bytecode cache's jars and the class path as F-385 reads them, and the loader's stamped names worked out from their templates without defining them) answers all 4,889 queries of the suite's 84 runs and all queries of both stress programs. At compile it needs a second pass at each jar's close (the frames computed again once the component's classes are all known); then it answers 447 of 474 queries. The 27 left are 15 forward references to a component that a cold library order compiles later (the cycles `FortressBuiltin`/`FortressLibrary`, `FortressLibrary`/`String`, `FlatString`/`String`, `String`/`List`), 6 inside templates (static-parameter names such as `T`, whose frames the loader computes again at stamping), and 6 of the loader's synthesised tuple RTTI names. With it the suite also passes at 51 (243/0). The costs: a second pass over every class of a jar, a registry scoped per JVM that a long-lived JVM keeps stale, cold-compile cycles, and more stamping: precise frames make the verifier load 31 more stamped classes in `CC64MandelbrotStored` (918 against 887).

**(c) Skipped.** (a) and (b) took the session's runs. One fact for it: ASM 9.11.1 is on Maven Central and its `Opcodes` declares `V28 = 72`; 9.10.1's `ClassReader` refuses any major above `V27` = 71, which R-1483 records (section 5).

**Rung F1477, sized** (section 6): 2 rungs make the raise: F1477a, the patch with its test; F1477b, `JVM_BYTECODE_VERSION` to 51, with the suites. The registry of (b) is not needed for the raise; it is 2 to 3 more rungs if a later step needs frames that load nothing. One defect found beside it, of the byte oracle (section 7): the one library's cold compile writes one of two forms of a `narrowToRange` dispatch in four `RangeInternals` classes, chosen by the identity-hash sequence.

**Questions for you** ("Questions for the curator", below): whether the raise is global at 51 after F1477a; whether the frames model must load nothing (b) or may load as ASM does (a); and whether the byte oracle waits for the bridge-order defect.

## 2. What was built and run

- **Tree.** `seed-worktree.sh /home/user/fortress-base41 /home/user/fortress-frames probe-frames-2026-12-14 main`; `main` was `7462ce4ef5`. `git diff --name-only b8fccfd90d main -- ProjectFortress/src ProjectFortress/src-one ProjectFortress/astgen build.xml Library ProjectFortress/LibraryBuiltin ProjectFortress/third_party` prints nothing, so the implementation and the libraries are the base build's.
- **One switchable scratch build** (`probe-switches.patch`, 4 files): environment variables pick the behaviour at run time, so one build runs every mode and a comparison changes one thing:
  - `FORTRESS_CSC_MODE`: `old` (default; the team's `getCommonSuperClass`, unchanged), `current` (question a), `registry` (question b, with the second pass at a jar's close).
  - `FORTRESS_CLASSFILE_VERSION`: the major version that the code generator and the loader write, 50 by default (`InstantiatingClassloader.JVM_BYTECODE_VERSION` made a run-time value; `CodeGen.java` recompiled so that it reads it).
  - `FORTRESS_CSC_LOG`: each JVM logs every query with its answer; in mode `old` it also logs what modes `current` and `registry` would answer (shadow answers; the answer returned is the team's).
  - `FORTRESS_VERIFY_LOG`: `MainWrapper` turns on the JVM's verification log of the run through the `DiagnosticCommand` MBean (`vmLog`), because the suite pins `JAVA_FLAGS` (`build.xml`, macro `fastTrack`).
- **The patch alone, built on its own** (section 3.5): `a-current-class.patch` and `a-raise-51.patch` (`Opcodes.V1_6` to `V1_7`) on `main`'s code, with no switch.
- **Runs.** Each mode: a cold compile of the one library's 14 components into an empty private caches folder (`fortress junit one_library_tests/OneLibraryComponents.test`), then compile and run of `explorations/cc64-stress/CC64MandelbrotStored.fss` and `CC64Mandelbrot.fss` with `-Xlog:verification=info` and the stamped classes saved (`-Dfortress.bytecodes.expanded.directory`). Then `ant testOneLibrary`. `FORTRESS_THREADS=1` for the programs; the suite pins 4. JDK 25.0.5.1. Scripts: the appendix.

## 3. Question (a): the class under construction

### 3.1 What the patch knows

ASM computes a method's frames when the method ends and asks `getCommonSuperClass(t1, t2)` for each join of two reference types. Its default loads both classes (`asm-9.10.1-sources.jar`, `org/objectweb/asm/ClassWriter.java:1056-1084`); the team's override answers `java/lang/Object` whenever that throws (`compiler/codegen/ManglingClassWriter.java:38-57`). The class under construction cannot be loaded: ASM's own comment names that case (`ClassWriter.java:1043-1049`).

The patch records the class under construction where `ManglingClassWriter.visit` hands the mangled names on to the writer (`ManglingClassWriter.java:128`): its name, access, superclass and interfaces. When one of the two types is that class, it runs ASM's rule by names: assignability through the superclass chain and the interfaces, `Object` when either is an interface, else the first common superclass. That class is read from its `visit`; every other class is loaded through the writer's class loader, as ASM loads it. Where a load fails, it answers `Object`, as today. The same `visit` serves all 30 writers, the code generator's and the loader's (dossier section 5.1), because both reach `ManglingClassWriter.visit`.

The seven queries that it changes, in the library's compile (mode `old`, its log of the shadow answers):

    this=fortress/FortressLibrary$ZZ32   t1=fortress/FortressLibrary$ZZ32   t2=com/sun/fortress/compiler/runtimeValues/FZZ32
       old=java/lang/Object fallback:fortress/FortressLibrary$ZZ32
       cur=com/sun/fortress/compiler/runtimeValues/FZZ32

and alike for `$ZZ` (`FZZ`), `$ZZ64`, `$RR64`, `$NN64`, `FortressBuiltin$NN32` and `FortressBuiltin$RR32`: each class joined with the payload class that it extends. The eighth, `FlatString$FlatString` against the interface `fortress/FortressLibrary$String`, now answers the interface where it answered `Object`; the type checker reads both alike (JVMS SE 25 §4.10.1.2, `isJavaAssignable` to an interface).

`javap -c -v` of `FortressLibrary$ZZ32`, the absolute value's frame at bci 22 (the join of `this` and `prefix -`), before and after:

    old:  frame_type = 67 /* same_locals_1_stack_item */   stack = [ class java/lang/Object ]
    cur:  frame_type = 67 /* same_locals_1_stack_item */   stack = [ class com/sun/fortress/compiler/runtimeValues/FZZ32 ]

Three of `ZZ32`'s four `Object` stack frames become `FZZ32`; the fourth stays `Object`, a join that is `Object`.

### 3.2 The fall-back counts

Mode `old` is the team's code (section 3.4 shows that the build writes the same classes). The verification logs:

    $ grep -c 'Fail over' out-old50/CC64MandelbrotStored-x/verif.log        # mode old, version 50
    7      FortressLibrary$ZZ, $ZZ32, $RR64, $ZZ64, $NN64, FortressBuiltin$NN32, $RR32
    $ grep -c 'Fail over' out-old50/CC64Mandelbrot-x/verif.log
    4      FortressLibrary$ZZ, $ZZ32, $RR64, $ZZ64
    $ grep -c 'Fail over' out-cur50/CC64MandelbrotStored-x/verif.log        # mode current, version 50
    0
    $ grep -c 'Fail over' out-cur50/CC64Mandelbrot-x/verif.log
    0

The one-library suite, mode `old`, version 50 (`suite.sh old50 old 50`), the run steps' logs together:

    Tests run: 243, Failures: 0, Errors: 0, Skipped: 0
    run-step verification logs: 84; classes verified: 41058
    fail-over lines: 366
         83 fortress.FortressLibrary$ZZ64
         83 fortress.FortressLibrary$ZZ32
         83 fortress.FortressLibrary$ZZ
         83 fortress.FortressLibrary$RR64
         12 fortress.FortressBuiltin$NN32
         11 fortress.FortressBuiltin$RR32
         10 fortress.FortressLibrary$NN64
          1 XXXOneLibraryTryIgnorePair

So the suite meets no fall-back that F-521 did not name: the seven classes, in every run step that loads them, and one line of `XXXOneLibraryTryIgnorePair`, R-1166's expected failure ('Inconsistent stackmap frames', a stack shape that both verifiers reject; dossier section 3.3). This widens F-521's limits from one program to the 84 run steps of the one-library suite.

### 3.3 Version 51

Today's code with only the version raised (`suite.sh old51 old 51 nolog`):

    Tests run: 243, Failures: 83, Errors: 0, Skipped: 0
    VerifyError lines in results: 84
         83 Caused by: java.lang.VerifyError: Bad return type
            Location: fortress/FortressLibrary$ZZ.|_|?0? (74), .MIN?0? (8), .MAX?0? (1)
          1 Exception in thread "main" java.lang.VerifyError: Inconsistent stackmap frames at branch target 60   (the XXX test)

`ZZ` is the first of the seven that a run verifies, so the runs die there. With mode `current` at 51 (`moderun.sh cur51 current 51`, `suite.sh cur51 current 51 nolog`):

    CC64MandelbrotStored: PASS, verifying: 1077  fail-over: 0
    CC64Mandelbrot:       PASS, verifying: 557   fail-over: 0
    fortress.FortressLibrary.jar: classes 1575 versions {(51, 0): 1575}
    CC64MandelbrotStored.jar:     classes 64   versions {(51, 0): 64}
    expanded.jar (stamped):       classes 887  versions {(51, 0): 887}
    one-library suite: Tests run: 243, Failures: 0, Errors: 0; VerifyError lines: 1 (the XXX test, as at 50)

### 3.4 What else changed: 8 classes, and 7 stamped classes fewer

- **The byte oracle on the build.** Two cold compiles of the 14 in mode `old` (`old50`, `old50b`) agree in all 16 jars (2,280 classes; `jarcmp.py`), and their two runs stamp the same 894 classes. Against the base build's own cold compile (`old-fortress.sh`), mode `old` differs in one class, `RangeInternals$CompactFullRange2D`; the base build differs from itself in the same family under another hash mode (section 7). Outside that family the scratch build writes the base build's classes.
- **Mode `current` against mode `old`**, both cold at version 50: `FlatString$FlatString`, `FortressBuiltin$NN32`, `$RR32`, `FortressLibrary$NN64`, `$RR64`, `$ZZ`, `$ZZ32`, `$ZZ64` differ; every other class of the 16 jars is equal.
- **Seven stamped classes fewer.** The run of `CC64MandelbrotStored` stamps 887 classes in mode `current` against 894; the 887 are byte-identical to mode `old`'s. The seven missing: `Just⟦FRR32⟧`, `Just⟦FRR64⟧`, `Nothing⟦FRR32⟧`, `Nothing⟦FRR64⟧`, `Maybe⟦FRR32⟧$DefaultTraitMethods`, `Maybe⟦FRR64⟧$DefaultTraitMethods`, `Equality⟦AnyUniqueItem⟧$DefaultTraitMethods`. These are the types that the old verifier merges in `RR32`'s and `RR64`'s methods: the inference verifier loads both classes of a join to find their common superclass (inferred from the names; no run traced the loads). So F-354's "894 stamped classes" is a count with the fall-back; with the fix the program stamps 887.

### 3.5 The patch alone

`a-current-class.patch` (`ManglingClassWriter.java`, 78 lines added, nothing else) and `a-raise-51.patch` (`InstantiatingClassloader.java:78`, `Opcodes.V1_6` to `Opcodes.V1_7`), built on `main`'s code with no switch, `CodeGen.java` recompiled with the constant:

    $ ant testOneLibrary
    Tests run: 243, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 345.563 sec
    VerifyError lines: 1                                    (the XXX test)
    test-caches/fast-onelibrary/.../fortress.FortressLibrary.jar: classes 1575 versions {(51, 0): 1575}
    test-caches/fast-onelibrary/.../fortress.FortressBuiltin.jar: classes 49 versions {(51, 0): 49}
    $ ant testQuick
    Tests run: 2114, Failures: 0, Errors: 0, Skipped: 0      (compiler; 7 VerifyError lines, below)
    Tests run: 263, Failures: 0, Errors: 0, Skipped: 0       (othercompiler; none)
    Tests run: 86, Failures: 0, Errors: 0, Skipped: 0        (library; none)

The compiler track's `VerifyError` lines belong to five expected failures of the other family, which both verifiers reject at version 50 too (dossier §3.3): `XXXTypecaseClauseNameAboveSelector`, `XXXTryOperandRungE`, `XXXComprisesValueAtTypecaseArmRun`, `XXXUnionReturnRungS`, `XXXAtomicBlockLaterArgument`. Each still fails, as an `XXX` test must for its track to pass. So the compiler's prelude, which F-521 did not log, loads at 51 too. Not run at 51: `testSystem` (walk; its classes of `ClosureMaker` are written at version 49 and do not read the constant), the misc track, `testSpecData`, the gate's four-thread atomic runs and the microGPT programs.

### 3.6 What the patch still cannot answer

The suite's log in mode `old` (`FORTRESS_CSC_LOG`, `cscsum.py`) holds every query of the junit JVM, which compiles the 14 components and the 243 tests' programs, and of the 83 run steps that made one:

| JVM | queries | the team's answer falls back to `Object` | the patch answers otherwise | the patch cannot answer (answers `Object`, as today) |
|---|---|---|---|---|
| compile | 510 | 455 | 8 (the 7 classes and `FlatString`) | 263: 135 `$RTTIi`/`$RTTIc` classes and 79 other classes, of the component being compiled or of another (the compile's class path holds no component's jar); 49 stamped names (`⟦…⟧`) |
| run | 3,973 | 1,360: 712 stamped names, 648 `NoClassDefFoundError` for a library class whose supertypes name a stamped class | 0 | 826: 609 stamped names, 217 library classes whose supertypes name one |

Why they fail (read in source): at compile, `bin/fortress_classpath` puts `$CACHES/bytecode_cache` on the class path as a folder, not its jars, so no component's class loads, and `ProjectFortress/build-one/fortress/` and `build/fortress/` hold bootstrap stubs that do load (in the library's compile, `fortress/FortressLibrary$String` loads from the stub, which extends only `fortress/AnyType$Any`). At run, `FortressClassWriter` is loaded by the system loader (`InstantiatingClassloader.java`, `ClassLoadChecker.mustUseSystemLoader`, the prefix `com.sun.fortress.compiler.codegen.ManglingClassWriter`), so `Class.forName` loads library classes a second time in the system loader, from `bin/run_classpath`'s `bytecode_cache/*`, and cannot load a stamped name at all. The patch keeps all of that: it loads as ASM does.

## 4. Question (b): a registry that loads nothing

### 4.1 What the prototype does

Mode `registry` (`probe-switches.patch`) answers every query from class headers (access, superclass, interfaces), looked up in this order, and never loads a class:

1. the class under construction (as in a);
2. `WRITTEN`: every class that a `ManglingClassWriter` of this JVM has begun, filled in `ManglingClassWriter.visit`: the code generator's classes and the loader's stamped ones;
3. class-file headers read with `ClassReader`: the bytecode cache's jar of the name's component (`ProjectProperties.BYTECODE_CACHE_DIR/<top-level name>.jar`, the rule of `InstantiatingClassloader.componentJar`), then `ClassLoader.getSystemResource`, which at run is F-385's trick (`runtimeSystem/MethodInstantiater.java:319`, `interfaceByClassFile`);
4. a stamped name: the header that the loader would write, without defining it: for a generic type, the template's class file and its `.xlation`, put through `Instantiater`'s `visit` alone (the code skipped), as `readAndExpandGenericThing` does (`InstantiatingClassloader.java:484-485`); for `Arrow⟦⟧`, `Tuple⟦⟧`, `AnyTuple⟦⟧`, `Union⟦⟧`, `AnyConcreteTuple⟦⟧` and `ConcreteTuple⟦⟧`, the fixed shapes of their `instantiate…` methods.

At compile the code generator's frames come before the component's later classes are visited, so in mode `registry` a component's classes are held in memory (`CodeGenClassWriter.dumpClass0`) and written when the root writer closes the jar, each read back and its frames computed again (`ManglingClassWriter.recomputeFrames`), once `WRITTEN` and the held bytes know every class and `.xlation` of the component. A `ClassWriter` made from the `ClassReader` would copy an unchanged method as is, frames and all (`ClassWriter.java:260-261`), so the pass makes a fresh writer.

Its answer is ASM's, except in one case: where one of the two is an interface and the interfaces above the other cannot all be read, it answers `java/lang/Object`, which the type checker accepts wherever an interface is wanted (JVMS SE 25 §4.10.1.2). Between two classes it reads only their superclass chains.

### 4.2 What it answers

The one-library suite in mode `registry` at version 51 (`suite.sh reg51 registry 51`), and the two programs (`moderun.sh reg50 …`, `reg51 …`):

| JVM | queries | answered | not answered |
|---|---|---|---|
| suite, compile, first pass (discarded) | 508 | 172 | 336 |
| suite, compile, second pass (written) | 474 | 447 | 27 |
| suite, run steps | 4,889 | 4,889 | 0 |
| `CC64MandelbrotStored`, run | 91 | 91 | 0 |
| `CC64Mandelbrot`, run | 58 | 58 | 0 |

The run steps' queries read headers from (a query counts once for each source that it read): a bytecode-cache jar 4,763; the JDK 3,076; the class path 2,395; `ProjectFortress/build/fortress/` 2,233 (`fortress/AnyType$Any` and its kin, which no one-library jar holds: the one library's `fortress.AnyType.jar` has one class); `WRITTEN` 1,946; a stamped name's template 879; the class under construction 800; a fixed shape 19.

The 27 compile queries left, all in the library's compile (the tests' programs add none):

- **15 forward references in a cold library order.** `FortressBuiltin` (compiled second) joins `FortressLibrary`'s `EqualTo`, `LessThan`, `GreaterThan`, `Just⟦FRR32⟧`, `Nothing⟦FZZ32⟧` (12 queries, in `$RR32`, `$NN32`, `$Boolean`, `$Char`); `FortressLibrary` joins `String$Concatenable`; `FlatString$FlatString` joins `String$CatString`; `String$SubString` joins `List⟦…⟧`. Those components are compiled later in `OneLibraryComponents.test`'s order, and their jars do not exist yet. In a warm recompile the jars of an earlier compile would answer, so the frames would then depend on the caches' state (inferred).
- **6 inside templates**: `T` in `StandardTotalOrder⟦T⟧$DefaultTraitMethods`, `Contains⟦T⟧$DefaultTraitMethods`, `fn@3173⟦T,…⟧`; `NativeArray$PrimitiveArray⟦T,s0⟧` in `array1⟦T,s0⟧`; `Just⟦G⟧`, `Generator⟦Tuple⟦☃,G⟧⟧` in two of `FortressBuiltin`'s generic functions. The loader computes a template's frames again when it stamps it (`readAndExpandGenericThing` writes with `COMPUTE_FRAMES`), so these do not reach a loaded class (read in source).
- **6 tuple RTTI names**: `Tuple*2$RTTIc`, `Tuple*3$RTTIc`, which the loader writes (`instantiateTupleRTTI`) and a fixed shape like those of step 4 would answer (not built).

With it, the suite at 51: `Tests run: 243, Failures: 0, Errors: 0`, `classes verified: 40975`, `VerifyError lines in results: 1` (the XXX test). Both programs PASS at 50 and 51, 0 fall-backs, every class at 51.0.

### 4.3 What it costs, in design terms

- **Where the registry lives.** In the probe, static maps on `ManglingClassWriter`, which the run loads once, in the system loader (`ClassLoadChecker`); so the loader's writers and the code generator's share it, and the "two copies of the run-time classes" (`representation-design/02-loader-pass.md` §5) do not split it. A real design needs a scope: in the probe a JVM that compiles many programs (the junit JVM) keeps every class it ever began under its name, and an open `JarFile` of a jar that a later compile rewrites; a later component of the same name would read stale headers (read in source; no run shows it).
- **When it is filled.** At each writer's `visit`, which comes after the frames of the classes written before. So the compile needs one of: the second pass of the prototype (every class of a jar held until the jar closes, then read and written once more); headers registered ahead from the code generator's own rule for each class's superclass and interfaces (dossier section 5.2, item 2; not built); or frames left to a pass at link time.
- **Cycles.** A cold library order compiles `FortressBuiltin` before `FortressLibrary`, which it uses, and so on (above). Headers from the apis' declarations, or a pass after the whole library order, would close that gap; the jars of a previous compile would close it non-reproducibly.
- **More stamping at verification.** A precise frame names a stamped class where `Object` named none, and the type checker loads a class to check an assignment between two class types. `CC64MandelbrotStored` stamps 918 classes in mode `registry` against 887 in mode `current`: 31 more, such as `ExtentRange⟦…⟧`, `StridedFullRange⟦…⟧` and `Just⟦FZZ32⟧`. The suite verifies 40,975 classes against 40,892. Loading does not initialise a class, so no Fortress code runs (inferred).
- **Not load-bearing today.** Mode `current` passes the same suite at 51 with `Object` for every query that it cannot answer (section 3.3). So the registry is not the raise's prerequisite; it is the answer for a writer that must load nothing: the representation design's loader pass, which may not re-enter the loader while it writes (`02-loader-pass.md` §2.2), if that pass computes frames at all.

## 5. Question (c): skipped

Skipped: (a) and (b) took the session's builds and suites, and the brief puts (c) last and optional. What was learned toward it, by reading:

- `asm-9.10.1-sources.jar`, `org/objectweb/asm/ClassReader.java:198`: `if (checkClassVersion && readShort(classFileOffset + 6) > Opcodes.V27)` throws "Unsupported class file major version"; `Opcodes.V27` is 71. R-1483 holds the refusal at `InstantiatingClassloader.java:201`.
- Maven Central's `org/ow2/asm/asm/maven-metadata.xml` lists 9.11 and 9.11.1 (`<release>9.11.1</release>`, `<lastUpdated>20261017190841</lastUpdated>`); `javap -constants` of the downloaded `asm-9.11.1.jar` shows `public static final int V28 = 72;`. Its checksum was not verified: the request for the `.sha1` was refused by Maven Central's rate limit.
- The oracle for (c) moves with the fix: with the fix the stress program stamps 887 classes, not 894 (section 3.4).

## 6. Rung F1477, sized

The rung table's row (`representation-design/00-rungs.md:52`) asks for a model that loads nothing, for the code generator's classes, and says that the byte oracle cannot verify the rung (`:33`). The probe shows a smaller first rung, which the byte oracle can verify, and puts the model that loads nothing after the raise, where a step needs it.

| rung | what it changes | its measure | size |
|---|---|---|---|
| **F1477a, the class under construction** | `a-current-class.patch`: `ManglingClassWriter.java` alone, 78 lines; serves the code generator's 18 writers and the loader's 12 | test first: a unit test (proposed; the probe wrote none) that writes a class extending a run-time class (as `ZZ32` extends `FZZ32`) with a join of `this` and a value of the superclass, defines it at version 51, and fails today with `VerifyError: Bad return type`; the fall-back list from 7 to 0 on the two stress programs and the one-library suite's run steps (section 3.2); the byte oracle: exactly the 8 classes of section 3.4 change, the stamped classes lose the 7 of section 3.4 and are otherwise equal (outside section 7's four classes) | 1 |
| **F1477b, the raise** | `a-raise-51.patch`: `JVM_BYTECODE_VERSION` to `Opcodes.V1_7`; the skill's `compiler.md:101` ("Do not raise the version") | the suites at 51: the one-library track and `testQuick`'s three tracks pass (243, 2,114, 263 and 86 tests, 0 failures; section 3.5); still to run: `testSystem`, the misc track, `testSpecData`, the atomic runs, microGPT | 1 |
| F1477c, the no-load registry at run (optional) | `WRITTEN`, header reads from jars and the class path, the loader's stamped names from their templates and fixed shapes, all in `ManglingClassWriter` (the dossier's point 5) | every run query answered without a load (section 4.2: 4,889 of 4,889); the suites at 51; the extra stamping counted | 1 |
| F1477d, the no-load registry at compile (optional) | the second pass at a jar's close, or headers registered ahead from the code generator's rules; the tuple RTTI shapes; the cold order's cycles | the 27 compile queries of section 4.2 answered or shown harmless; the suites | 1 to 2 |

So 2 rungs make the raise, inside the dossier's estimate of 2 to 4 (its §5.6), and the registry is 2 to 3 more, needed only by a writer that must load nothing at a version above 50. What each of the later steps needs, from this probe's evidence:

- **`invokedynamic`, method-handle constants, interface default methods** (dossier §6.1): version 51 or 52 with valid frames: F1477a and F1477b. A raise to 52 was not run (inferred: the frames are the same; §4.6's rule on interface methods applies from 52).
- **The representation design's loader pass** (`02-loader-pass.md:276-279`, `COMPUTE_MAXS`, version 50): it can stay as designed after F1477b only if the classes that it rewrites keep version 50, which works per class (F-525: the native wrappers are 69 beside 50 today). If it computes frames instead, F1477a's writer gives them, but F1477a loads classes while it writes, which the pass's design forbids (`02-loader-pass.md` §2.2); then F1477c is the pass's prerequisite.
- **Valhalla (72.65535)**: F1477a and F1477b, and an ASM that reads 72 (section 5).

## 7. A defect beside the question: the one library's compile is not reproducible in four classes

Two cold compiles of the one library's 14 components by one build differ where the JVM's identity-hash sequence differs. On the base build itself, unchanged (`old-fortress.sh`, private caches folders, `fortress junit one_library_tests/OneLibraryComponents.test`):

    $ python3 -I jarcmp.py c-base/bytecode_cache c-base-h0/bytecode_cache     # default hashes against -XX:hashCode=0
    DIFFER RangeInternals.jar: 291 entries (271 classes), 3 differ, 0 in one only
       differs: RangeInternals$CompactFullRange3D.class
       differs: RangeInternals$StridedFullRange2D.class
       differs: RangeInternals$StridedFullRange3D.class
    TOTAL jars 14, entries 3321, classes 2196, jars differing 1

The same base build compiled twice under the default hashes agrees with itself and with its stored jars (`TOTAL jars 14, entries 3321, classes 2196, jars differing 0`), and so do two compiles of the scratch build in one mode. But the scratch build, whose JVM loads a few more classes, differs from the base build in `CompactFullRange2D`, and with its log off in `StridedFullRange2D` and `StridedFullRange3D` too. The `instanceof` count of each class (`javap -c -p`):

| compile | `CompactFullRange2D` | `CompactFullRange3D` | `StridedFullRange2D` | `StridedFullRange3D` |
|---|---|---|---|---|
| base build, default hashes (twice) | 21 | 21 | 21 | 21 |
| base build, `-XX:hashCode=0` | 21 | 19 | 19 | 19 |
| scratch build, mode `old`, log on (twice) | 19 | 21 | 21 | 21 |
| scratch build, mode `old`, log off | 19 | 21 | 19 | 19 |

In `CompactFullRange2D` the difference is one method, `narrowToRange(Range⟦Tuple⟦FZZ32,FZZ32⟧⟧): FullRange⟦…⟧`: the 21 form tests `OpenRange⟦…⟧`, `OpenRange⟦…⟧` again and `Range⟦…⟧` before its default arm; the 19 form tests `OpenRange⟦…⟧` once. Both call `narrowToRange` at `OpenRange` for an `OpenRange` and at `Range` otherwise, so they behave alike (read in `javap`; no run shows a difference). The other three classes differ by the same 2 `instanceof`s and 34 bytes (alike, inferred). Where the order comes from was not located; R-1099's fix writes the first of two bridges of one name and descriptor (`compiler/codegen/CodeGenClassWriter.java:40-50`, `visitEnd`), so an order that follows identity hashes would decide which is kept (inferred). F-354's trial did not compile the one library ("copied, not compiled, so they prove nothing"); this is the case it left open.

It matters to F1477: a byte-oracle check of F1477a must exclude these four classes, or this defect must be fixed first. Draft row (not added: the brief lands only the report and the patches):

    | ? | two cold compiles of the one library by one build can write a different `narrowToRange` dispatch in `RangeInternals`' `CompactFullRange2D`, `CompactFullRange3D`, `StridedFullRange2D` and `StridedFullRange3D`, with or without two redundant arms, by the compile JVM's identity-hash sequence | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | none | frames probe | siblings: 996, 1099. At b8fccfd90d, `OneLibraryComponents.test` compiled cold twice by one build, default hashes against -XX:hashCode=0, differs in 3 of the 4 classes (21 against 19 `instanceof`); the two forms call the same bodies. The probe: `explorations/perf-probes/frames-probe/REPORT.md`, section 7. Source of the order not located. |

## Defects

- **The draft row of section 7**: the one library's cold compile writes one of two forms of `narrowToRange` in four `RangeInternals` classes, by the identity-hash sequence; measured on the base build. No ledger row yet.
- **R-1477** stands as written; this probe measures its repair (sections 3, 6). R-1166's `XXXOneLibraryTryIgnorePair` fails at 50 and 51 alike, as expected.
- Read in source, no run shows it as a defect: at compile, ASM's own `getCommonSuperClass` answers from the bootstrap stubs in `ProjectFortress/build-one/fortress/` and `build/fortress/` where a name has one; in the library's compile `fortress/FortressLibrary$String` loads from the stub, which extends only `AnyType$Any`, while the compiled trait also extends `StandardTotalOrder⟦String⟧` (the registry's log reads that from the jar). Both are interfaces, so no answer differed in the logs.
- Read in source, no run shows it: at run, ASM's `getCommonSuperClass` loads library classes a second time, in the system loader (section 3.6). F1477a keeps this; F1477c removes it.

## Sentences of the specification made false

None. Nothing of the tree was changed on `main`.

## Decisions

- **One switchable build, not one build for each patch.** The modes and the version are environment variables read at run, so the before and after of each question ran on one build, one thing changed. The alternative, a build for each, would have mixed a build's difference into each comparison. Evidence that mode `old` is the team's behaviour: section 3.4. The minimal patch was then built on its own (section 3.5) so that the rung's patch is the one measured.
- **The raise was global (one constant), not per class.** The brief asked for the affected output at 51; the constant covers the code generator and the loader, so the stamped classes were tested at 51 too. The alternative, per class (dossier §5.5), would have tested less.
- **The suite's verification log in process.** The suite pins `JAVA_FLAGS` (`build.xml`, `fastTrack`), so the probe's `MainWrapper` turns the log on through the `DiagnosticCommand` MBean. The alternative, `JAVA_TOOL_OPTIONS`, would also log every compile JVM and print a notice into each test's output.
- **The registry's answer for interfaces.** Where an interface's supertypes cannot all be read, mode `registry` answers `java/lang/Object`, not ASM's interface; the type checker accepts it wherever an interface is wanted (JVMS SE 25 §4.10.1.2). The alternative, an unknown answer, would have counted as unanswered queries whose answer is fixed by the verifier's rule.
- **The second pass, not headers registered ahead.** It was the smaller scratch, and it shows what a complete registry answers at compile. The alternative is the design option of section 4.3; neither is decided.
- **(c) skipped**, as the brief allows.
- **No ledger row added for section 7**: the brief lands only the report and the patches; the row is a draft.
- No decision of the curator covers these (`positions:` for class-file version finds none).

## Points to report

The brief's items, all reached but (c):

1. (a), with the fall-back counts before and after: sections 3.2, 3.3, 3.5; what the patch knows and cannot answer: sections 3.1, 3.6.
2. (b), whether a no-load answer covers every query, with its design cost: section 4.
3. (c): skipped, section 5.
4. Rung F1477 sized: section 6.
5. Defects, decisions, facts, questions: below and above.

## For FACTS

1. **Answering `getCommonSuperClass` for the class under construction from its own `visit` removes the seven verifier fall-backs, and the one library's classes then load at class-file version 51.**
   - Limits: the one library's 14 components, the one-library suite (243 tests, 84 run steps) and the two CC64 stress programs; the prelude's three `testQuick` tracks pass at 51 too; `testSystem`, the misc track and microGPT not run at 51; version 52 and above not run.
   - The choice a later worker would get wrong: building a model of the whole hierarchy, or a registry, as the fix's first rung; the class under construction alone is enough for the raise.
   - Numbers: before, 7 fall-backs in `CC64MandelbrotStored`, 4 in `CC64Mandelbrot`, 366 lines over the same 7 classes (plus 1 of R-1166's XXX test) in the suite's run steps at 50; at 51, 83 of 243 tests fail with `VerifyError: Bad return type` in `FortressLibrary$ZZ`; after, 0 fall-backs and 243 of 243 at 51.
   - Defects not fixed: R-1477 (this is its repair, not landed).
   - Evidence: runs at `7462ce4ef5` (implementation of `b8fccfd90d`), JDK 25.0.5.1, the scratch build and the minimal patch; the commands of section 3. The change names no library code and gives every program the same effect.
   - Detail: this report, section 3.
2. **With the fix, the stress program stamps 887 classes, not 894: the version-50 fall-back verifier loads seven stamped classes that the program never otherwise loads.**
   - Limits: one program, `CC64MandelbrotStored`; which loads are the old verifier's is inferred from the names (`Just`, `Nothing`, `Maybe…$DefaultTraitMethods` at `FRR32` and `FRR64`, `Equality⟦AnyUniqueItem⟧$DefaultTraitMethods`), not traced.
   - The choice a later worker would get wrong: taking F-354's count of 894 as the oracle after the fix.
   - Evidence: the two expanded jars compared by name; the 887 common entries are byte-identical. Detail: section 3.4.
3. **`getCommonSuperClass` answers by loading in a run of the one-library suite, and falls back to `Object` for most compile queries and a third of the run queries.** Of 510 compile queries 455 fall back (no component's class is on the compile's class path; stamped names); of 3,973 run queries 1,360 fall back (712 stamped names, 648 `NoClassDefFoundError` for a library class whose supertypes name a stamped class).
   - Limits: the one-library suite only; the prelude's not logged.
   - The choice a later worker would get wrong: reading the `Object` answers as rare.
   - Evidence: the suite's query log in mode `old`; detail: section 3.6.
4. **A registry that loads nothing answers every query of the one-library suite's runs, and at compile all but 27 of 474 once each jar's frames are computed again at its close.** The 27: 15 forward references to components compiled later in a cold library order, 6 inside templates, 6 tuple RTTI names. With it the suite passes at 51, and the stress program stamps 31 more classes (918).
   - Limits: a prototype; per-JVM registry; one suite and two programs.
   - The choice a later worker would get wrong: assuming the registry is complete without the second pass, or free of extra stamping.
   - Evidence: the suite in mode `registry` at 51; detail: section 4.
5. **Two cold compiles of the one library by one build differ in four `RangeInternals` classes when the identity-hash sequence differs** (section 7's draft row); F-354's oracle holds for the one library only outside them.

## Commands

- **A cold compile of the one library into a private caches folder:** from `ProjectFortress`, `FORTRESS_LIBRARY=one FORTRESS_CACHES=$P JAVA_FLAGS="... -Dfortress.caches=$P" ../bin/fortress junit one_library_tests/OneLibraryComponents.test`, with `$P` an empty folder (about 3 minutes). With the base build: `old-fortress.sh <base-build> <empty folder> junit one_library_tests/OneLibraryComponents.test`; an empty folder made beforehand stops the script's copy of the base's caches.
- **Comparing two trees' jars:** `jarcmp.py` of the architecture review, after replacing one tree's absolute path in the class bytes with the other's of equal length (`/home/user/fortress-base41` and `/home/user/fortress-frames`): the `SourceFile` attributes hold the path, so otherwise every class differs (`jarcmp_norm.py`, appendix).
- **The verification log of every run step of a suite:** a `vmLog` call of the `com.sun.management:type=DiagnosticCommand` MBean at the start of `MainWrapper.main`, with `output=file=<dir>/verif-<pid>.log` and `what=verification=info` (in `probe-switches.patch`).
- **Counting class-file versions:** `versions.py` (appendix).

## Rules for the skills

- `.claude/skills/fortress-repo/references/compiler.md:101` (on `main` at `dd2603e332`) says that the seven classes "load only through the verifier fall-back" and "Do not raise the version." Once F1477a lands, the first is false and the second loses its ground: with it the one-library track and `testQuick` pass at version 51 (section 3.5).
- A comparison of jars across two trees must replace the trees' paths first (Commands).
- The one library's cold compile is not reproducible in four classes (section 7): a byte-oracle check of a compiler change on the one library excludes them until the draft row is fixed.

## Questions for the curator

These are decisions not taken.

1. **Raise now, and how wide.** Ways: (i) F1477a then F1477b, version 51 for every class that the code generator and the loader write; (ii) F1477a, then a per-class version (dossier §5.5), only where a class needs 51 or more; (iii) F1477a alone, version 50 kept. Evidence: section 3 (the one-library track and `testQuick` pass at 51 with F1477a), section 6. With it: whether the loader pass's classes keep 50 (section 6).
2. **May the frames model load classes?** Ways: (i) F1477a's, which loads as ASM does (a second copy of library classes in the system loader at run, the bootstrap stubs at compile); (ii) the registry of (b), which loads nothing, at the cost of section 4.3 (a second pass, cycles, 31 more stamped classes in the stress program); (iii) (i) now and (ii) when the loader pass or another step needs it. Evidence: sections 3.6, 4.
3. **The byte oracle on the one library.** Ways: fix section 7's defect before F1477a; or exclude the four classes in F1477a's check. Evidence: section 7.

## The patch, finished

Climb batch 42's rung F (its section "F. Stack-map frames without the fall-back", `explorations/coordinator/CLIMB-BATCH-42.md`) applies `rung-f.patch`, beside this report, to the batch's base `059a990bb5` and lands it. This section is what the patch holds, its tests, what ran on its last code state, and what it leaves to the rung. It was finished in the scratch worktree `/home/user/fortress-rungf`, seeded detached from the base build `/home/user/fortress-base42` at `059a990bb5` (`seed-worktree.sh ... - 059a990bb5`, 5 s), and removed after. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. The machine: 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, family 6 model 207, boot 2026-12-18T10:00Z, JDK 25.0.5.1; another agent's builds and runs (`/home/user/fortress-wordprobe`) shared it from 12:45 UTC, so no time below is a timing.

### What it holds

`git apply --check rung-f.patch` on `059a990bb5` passes; `git diff --numstat 059a990bb5` of the finished tree:

| file | added | removed | what |
|---|---|---|---|
| `compiler/codegen/ManglingClassWriter.java` | 248 | 17 | the frames fix and the registry; ASM's loading removed (code +186 −5, comments +43 −11, blank +19 −1) |
| `compiler/codegen/CodeGenClassWriter.java` | 32 | 2 | a jar's files held until it closes, each class's frames computed again then |
| `compiler/codegen/CodeGen.java` | 18 | 9 | way (ii) of the numeral places, `raise-69/raise-69-ii.patch`'s `CodeGen.java` hunks unchanged (code +8 −4) |
| `runtimeSystem/InstantiatingClassloader.java` | 3 | 3 | `JVM_BYTECODE_VERSION` to `Opcodes.V25` (69); `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` made `public static` for the registry |
| `compiler/codegen/StackMapJoinJUTest.java` (new) | 161 | 0 | the two tests |
| total | 462 | 31 | |

The three steps of the section, in the code:

1. **The frames fix** (R-1477; F-536). `ManglingClassWriter.visit` hands the class under construction, its mangled name, access, superclass and interfaces, to its `FortressClassWriter` (`noteThis`), and `getCommonSuperClass` reads that class from there: it is the registry's first source.
2. **The no-load registry** (P-200; F-537). `FortressClassWriter.getCommonSuperClass` answers every join by ASM's rule over class headers and loads no class; ASM's own answer, `super.getCommonSuperClass`, which loaded both classes, and its fall-back to `java/lang/Object` on a failed load, are gone. A header comes from the first of: the class under construction; `WRITTEN`, every class that a writer of the JVM has begun, filled at each `visit`, the code generator's writers and the class loader's alike; the class's file, read with `ClassReader` from the jar being written (`PENDING`), the bytecode cache's jar of its component (`ProjectProperties.fileName(BYTECODE_CACHE_DIR, top, "jar")`, as the linker names it), or the class path; and for a name that the loader stamps from a template, the template's header put through the loader's own `Instantiater` with the code skipped, as `readAndExpandGenericThing` stamps it, without defining it. A name that none holds answers `java/lang/Object`; where one of the two is an interface, the answer is the other if it lies below it, else `java/lang/Object`, which the type-checking verifier takes wherever an interface is wanted. At compile, `CodeGenClassWriter` holds each class and translation file of a component's jar from the class's end until the root writer closes the jar, then writes them in their order, each class read back and its frames computed again by a fresh writer (`recomputeFrames`), once every class of the component is in `WRITTEN`.
3. **The raise** (P-199; F-539, F-540). `JVM_BYTECODE_VERSION = Opcodes.V25`, the one constant that the code generator and the loader write; each numeral place keeps its `static final` field, written in `<clinit>` alone, its value made into a private field `numeral$early$k` by the place's method (way (ii), `raise-69/REPORT.md`, section 7).

The probe's switches (`FORTRESS_CSC_MODE`, `FORTRESS_CLASSFILE_VERSION`), its logs (`FORTRESS_CSC_LOG`, `MainWrapper`'s `FORTRESS_VERIFY_LOG`) and its modes `old` and `current` are not in the patch: it was written on the base, from `a-current-class.patch`, `probe-switches.patch`'s mode `registry` and `raise-69-ii.patch`, so nothing of them entered. The one path that the change leaves without a caller, ASM's loading answer with its fall-back, is deleted; no other method, class or field of the base loses its last caller (read in the diff: the patch removes no other call).

### The tests, written first

One JUnit class of the misc track, `compiler/codegen/StackMapJoinJUTest.java`, two cases, each writing classes at version 69 itself, defining them in a fresh class loader and calling them:

- `testJoinWithClassUnderConstruction`: a class that extends the run-time class `FZZ32`, as `ZZ32`'s does, returns `flag ? this : other` at `FZZ32`. The wrong outcome it catches: a frame that records `java/lang/Object` at a join with the class under construction, a `VerifyError` at 69 (R-1477). Nothing that runs catches it: at version 50 the verifier's fall-back hides it, and the suites reach such a frame only through a class that a compile happens to write so.
- `testJoinOfClassesWrittenLaterInTheJar`: a component's class, written through `CodeGenClassWriter` into a jar, returns `flag ? left : right` at `Base`, where `Left` and `Right` extend `Base` and all three are classes of the same jar begun after that method's frames are first computed, as a component's nested classes are. The wrong outcome it catches: a frame that records `java/lang/Object` at a join of two classes that the compile wrote but cannot load, a `VerifyError` at 69 where the value is used at their common superclass. Nothing that runs catches it: ASM's loading answers `Object` for every class of the component being compiled (F-536's limits), and the tracks pass at 69 with it (F-539), so no suite reaches such a join where its type matters. It fails without the registry and without the jar's second pass alike.

No test is put in for the raise or way (ii): a numeral place's field written outside `<clinit>` kills every compiled program at 69 (F-539: 768 compiled tests, all 72 atomic runs, all 3 microGPT checks), so the compiled tracks catch it; R-1531 closes with `none` and that note.

Red on the base, through the unit-test harness, before any change of code (the tree: the base and the test only):

    $ echo "Expected failure: StackMapJoinJUTest on the base's code: both tests red (Failures: 2), each 'fails verification: ... Bad return type', since the frame at the join records java/lang/Object"
    $ ant testOnly -DtestPattern=StackMapJoinJUTest
        [junit] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.099 sec
        [junit] the class that joins itself with its superclass fails verification: Bad return type
        [junit]     stackmapjoin/Num.pick(Lcom/sun/fortress/compiler/runtimeValues/FZZ32;Z)Lcom/sun/fortress/compiler/runtimeValues/FZZ32; @9: areturn
        [junit]     Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32' (from method signature)
        [junit] the class that joins two classes below a third fails verification: Bad return type
    BUILD FAILED

The first run on the patch showed the first case calling `FZZ32.make`, which needs the library's `ZZ32` class (`Error: No class fortress.CompilerBuiltin$ZZ32 for the type ZZ32`), after the point where the base fails; its second value is now a second instance of its own class. The corrected test was run red again on the base build's own classes, compiled against them into the scratch tree's `tmp/` (`javac -cp $(bin/fortress_classpath of the base build)`), with a private caches folder:

    $ echo "Expected failure: StackMapJoinJUTest on the base's code (the base build's classes): 'Tests run: 2,  Failures: 2', each 'fails verification: Bad return type'"
    $ java -Dfortress.caches=<scratch>/tmp/oldjut/caches -cp "<scratch>/tmp/oldjut/classes:<base build's class path>" junit.textui.TestRunner com.sun.fortress.compiler.codegen.StackMapJoinJUTest
    There were 2 failures:
    1) testJoinWithClassUnderConstruction(...)junit.framework.AssertionFailedError: the class that joins itself with its superclass fails verification: Bad return type
        stack: { 'java/lang/Object' }
    2) testJoinOfClassesWrittenLaterInTheJar(...)junit.framework.AssertionFailedError: the class that joins two classes below a third fails verification: Bad return type

Green on the patch:

    $ ant testOnly -DtestPattern=StackMapJoinJUTest
        [junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.118 sec
    BUILD SUCCESSFUL

and again in the misc track below (514 tests, 512 before).

### What ran on the last code state

The code state is `rung-f.patch` as committed; each run below is after its last change. Each JVM of every run below, compiles, run steps and ant's own alike, wrote the verifier's log (`_JAVA_OPTIONS` extended by `-Xlog:verification=info:file=<dir>/v-%p.log:none`, the raise probe's command).

    $ ant testFast                                   BUILD SUCCESSFUL, Total time: 14 minutes 35 seconds
      compiler 2,119 tests, 0 failures; othercompiler 263, 0; library 86, 0; onelibrary 243, 0; misc 514, 0
      VerifyError lines: compiler 7, onelibrary 1, all in expected failures (the five XXX tests and R-1166's of raise-69/REPORT.md, section 5); IllegalAccessError lines: 0
    the gate's atomic runs (gate.md's loop)          72 of 72 "PASS" (24 programs, 3 runs each, 4 threads)
    mg-compiled.sh tmp/mg/run rungf                  all 3: passed=3 of 3; VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS (each)
      (the one library's jars: the copy of the onelibrary track's test-caches/fast-onelibrary)
    suite-compiled/run.sh <list> 059a990bb5 ...      LISTED 408  PASS 408  FAIL 0  LEAVES 0  GONE 0;  CANDIDATES 0  JOINS 0;  EXIT=0
    "Fail over" lines in the verifier's logs          0 in 1,787 JVMs' logs (library order 5, two smoke tests 4, testFast 855, atomic runs 96, microGPT 12, step 7 815); the atomic runs' logs alone hold 59,018 classes checked by the type-checking verifier, and the older verifier's "with old format" only for classes of `edu.rice.cs`, `org.objectweb.asm` and `xtc`, below version 50

Not run: `testSystem` and `testSpecData`, which the section leaves out: walk writes no class of the compiled path. The class-file versions written: the one library's fourteen jars, 2,196 classes, all `(69, 0)`, 680 with a StackMapTable; the prelude's five jars, 476 classes, all `(69, 0)` (`versions.py`'s count).

**Two cold compiles compared, jar by jar** (the section's step 3, done here, so the rung need not): the onelibrary track's compile of the fourteen (`OneLibraryComponents.test`, first in its JVM, into `test-caches/fast-onelibrary`) against step 7's (its one-library side, into its own private caches folder), and the library order's prelude (five compiles into the tree's emptied caches) against step 7's prelude side, each by `jarcmp_norm.py` with no path to replace (the base writes `SourceFile` without folders):

    $ python3 -I jarcmp_norm.py <onelibrary track's 14 jars> <step 7's 14 jars> x x
    TOTAL common jars 14, entries 3321, classes 2196, entries differing 0, jars differing 0
    $ python3 -I jarcmp_norm.py <library order's 5 jars> <step 7's prelude 5 jars> x x
    TOTAL common jars 5, entries 583, classes 476, entries differing 0, jars differing 0

**A warm compile beside a cold one, not this rung's.** The registry reads a later component's jar where the bytecode cache holds one (F-537's 15 forward references of the cold order), so a component compiled with the later jars present may get other frames than in the cold order. `FortressBuiltin` was compiled again alone, with the other thirteen jars of the onelibrary track's compile present and its own jar and analyzed entry removed, and compared with its cold jar: 8 of 49 classes differ (`$Boolean`, `$Char`, `$NN32`, `$RR32`, `$Object$DefaultTraitMethods`, the component class, a closure and a `coerce_RR32` instance). The base build does the same, its own cold `caches-one` jar against the same warm recompile through `old-fortress.sh`: the same 8 classes differ, and `javap` shows the numeral places numbered otherwise (`numeral%coercion%8` and on), not only frames. So the difference is the base's, and this comparison cannot isolate the registry's part (Defects, below).

### The drift check's places

- One place answers a join: `FortressClassWriter.getCommonSuperClass` in `ManglingClassWriter.java`, which loads no class. Every writer of the compiled path that computes frames reaches it: the code generator's `CodeGenClassWriter`s (`CodeGen.java`, `compiler/OverloadSet.java:2426`), the native wrappers' (`compiler/nativeInterface/FortressTransformer.java:43`) and the loader's twelve `ManglingClassWriter`s. Two other writers compute frames with ASM's loading answer, both code that no run reaches: the bytecode optimizer's `compiler/asmbytecodeoptimizer/ByteCodeVisitor.java:68`, which nothing in the compiler calls, and `compiler/environments/TopLevelEnvGen.java:131`, whose phase `ENVGEN` is in no phase order (read in source).
- It chooses no value's representation, no store's layout and no mangled name: it reads the names that the writers give.
- The stamped names' headers are the loader's own rewrite (`Instantiater`), with the loader's own template name (`genericTemplateName`) and component name (`topLevelName`), shared, not copied. The probe's fixed shapes for the loader's arrow, tuple and union classes are left out (Decisions).
- The version is one constant, `JVM_BYTECODE_VERSION`, read by `CodeGen.java` and the loader alone (grep). Beside it, and not this rung's (the section; the clean-up pile's N2): walk's `interpreter/env/ClosureMaker.java:105` and `TopLevelEnvGen.java:133` at `V1_5`, and the native wrappers, at 69 already (F-525).

### Open rows that cite the patch's files (P-180)

`ledger.py find --open --all --cites` for each file: R-1477 (`ManglingClassWriter.java`), which the gather closes with `StackMapJoinJUTest`; R-1531 (`CodeGen.java:9820-9847`), closed with `none` (above). Each other stays, since the patch does not reach its case: R-1494 and R-1244 (`CodeGenClassWriter.java`: a getter beside a method, and a twice-held method of a template's instance; the patch changes when a jar's files are written, not which methods a class holds); R-559, R-339 and R-1483 (`InstantiatingClassloader.java`: an intersection's serialized data, the void type's instances, and the component scan's ASM at version 72, which 69 does not reach); R-1493 (`CodeGen.java:724`, the entry point).

### What the rung still owes

- Step 1, the apply and `git diff --stat`, and step 2, the build once for the skeptic's programs; then cite this section for every run above, which is the rung's tree's code state.
- Step 3's two cold compiles: done above, 0 differing class files; nothing left.
- The record's sentences (the section's "For the landing"), quoted in `record.md`:
  - F-521, "The compiled path writes its class files at class-file version 50 with stack-map tables, and seven of the one library's number classes load only through the verifier fallback that the JVM allows at version 50 alone": true with "at class-file version 69, with frames that a registry computes without loading a class, and no class falls back".
  - F-536, "It is R-1477's repair, measured and not landed" and "today's resolver answers a join by loading": landed, inside the registry, which loads nothing.
  - F-537, "A scratch prototype, not landed; it is needed only by a writer that must load nothing": landed as the compiled path's only answer, without the probe's fixed shapes.
  - F-539, "once the numeral places' fields are not `final`", and F-540, "So a raise to 53 or above takes `ACC_FINAL` off each field that a method other than `<clinit>` fills": with way (ii) the fields stay `final`, written in `<clinit>` alone.
  - F-354's stamped counts (918 against 887 for `CC64MandelbrotStored`): not measured here; the CC64 programs were not run.
- For the skill writer: `.claude/skills/fortress-repo/references/compiler.md`, the passage that begins "The class loader rewrites a template's bytes with ASM": "Every class file is version 50", "Seven of the one library's number classes have wrong frames (F-521, ledger R-1477). They load only through the verifier fall-back.", "The JVM falls back only at version 50." and "Raise the version only in the change that fixes those frames, and then to 69 ... Before the raise, run that check and see that no class fails over." are false once the rung lands: every class is version 69, its frames from the registry.

### Defects

- **Drafted, not added: `FortressBuiltin` compiled alone with the one library's other jars present differs from its compile in `OneLibraryComponents.test`'s cold order in 8 classes, on the base's code too.** Measured above. Draft row:

      | ? | the one library's `FortressBuiltin`, compiled alone with the other thirteen components' jars and analyzed entries present, writes 8 of its 49 classes otherwise than its compile in `OneLibraryComponents.test`'s cold order (the numeral places numbered otherwise among them) | NEGATIVE-VERIFIED | implementation gap (codegen) | silent | none | rung F's finish-up | siblings: 1484. At 059a990bb5, the base build's `caches-one` jar against `old-fortress.sh <base> <copy of caches-one without the component's jar and .tfs> compile LibraryBuiltin/FortressBuiltin.fss` with `FORTRESS_LIBRARY=one`: `jarcmp_norm.py` 8 differ, `$Boolean`, `$Char`, `$NN32`, `$RR32`, `$Object$DefaultTraitMethods`, the component class, a closure, a `coerce_RR32` instance; the same 8 with rung F's patch. Detail: `explorations/perf-probes/frames-probe/REPORT.md`, "The patch, finished". |

- R-1477 and R-1531: repaired by the patch, closed at the gather.

### Decisions

- **The patch written on the base, not `probe-switches.patch` cut down.** The probe's modes, switches and logs never entered, so the only thing to delete was ASM's loading answer. The alternative, deleting them from the probe's patch, ends at the same code with more to check.
- **The probe's fixed shapes left out** (its `stampedHeader` rules for `Arrow`, `Tuple`, `AnyTuple`, `Union`, `AnyConcreteTuple`, `ConcreteTuple`). They restate the headers that the loader's `instantiate...` methods write, a second place deciding a rewrite of the loader (the drift check). The loader puts each such class in `WRITTEN` when it writes it, so only a join with one not yet written answers `Object`, as today's loading does for every stamped name; the tracks, atomic runs, step 7 and microGPT pass so. Alternatives: keep them (F-537 counted 19 of 4,889 run queries answered by them); or move the headers into one method of the loader that both use, which edits six of its `instantiate` methods. How many queries this leaves to `Object` was not counted: the patch has no log.
- **The registry's caches scoped.** The probe kept every class file that the code generator wrote for the JVM's whole life (`BYTES`); here `PENDING` holds only the jar being written, emptied as it closes and when a new root writer starts (a compile that stopped before closing its jar). A jar of the bytecode cache stays open while its file's time and length are unchanged, and is opened again, with the headers read before dropped, when they change, as in a JVM that compiles many programs. The probe's two readers of class files (`headerFromBytes`, `rawBytes`) are one (`classFile`).
- **The loader's two name rules shared, not copied**: `topLevelName` and `genericTemplateName` made `public static` (one word each); the probe had a copy of the first and re-derived the second. Neither is rung Z's `readAndExpandGenericThing`.
- **The jar's order kept**: a generic class's translation file is held with the classes and written after its class, as before, so the jar's entries keep the base's order.
- **One JUnit class, two cases, in the misc track**, not a Fortress program: the join is the writer's, and a program reaches it only where a compile happens to write such a frame (the section's check "The join's test, in the patch"). The second case goes through `CodeGenClassWriter` so that it needs both the registry and the jar's second pass.
- **No test for the raise and way (ii)** (above), and none for the registry's not loading a class, which no run observes as a wrong outcome.
- No decision of the curator covers these choices beyond P-199, P-200 and the section's forks X3, X5 and X22, which they follow.

### For FACTS

1. **With rung F's patch, every class that the compiled path writes is at class-file version 69, with frames from a registry that loads no class, and testFast's five tracks, the gate's atomic runs, its step 7 and microGPT's three compiled quick checks pass with no verifier fall-back.** Limits: at `059a990bb5` plus the patch, JDK 25.0.5.1; `testSystem` and `testSpecData` not run (walk); the CC64 stress programs not run, so the stamped counts of F-354 and F-537 not measured. The choice a later worker would get wrong: taking F-537's fixed shapes as part of the landed registry; a join with a loader-made arrow, tuple or union class not yet written answers `Object`. Evidence: this section, "What ran on the last code state"; the test that fails if the frames regress: `StackMapJoinJUTest`.
2. **Two cold compiles of the one library's fourteen components, and of the prelude's five, by the patched build give the same class files** (3,321 and 583 entries). Evidence: above.
3. **`FortressBuiltin` compiled alone with the other jars present differs in 8 classes from its cold-order compile, on the base too** (the draft row). Evidence: above.

### Commands

- **A unit test on the base's code**: compile the test class against the base build's class path (`FORTRESS_HOME=<base> <base>/bin/fortress_classpath | tail -1`) into a folder under the tree's `tmp/`, then `java -Dfortress.caches=<a private folder> -cp "<that folder>:<the class path>" junit.textui.TestRunner <class>`; the private caches folder keeps `ProjectProperties` from writing into the base build.
- **A component compiled warm, for a comparison with its cold compile**: copy the caches folder, remove the component's jar and its `analyzed_cache/<Component>-<hash>.tfs` (with the jar alone removed, `fortress compile` writes nothing), and compile it with `FORTRESS_CACHES` and `-Dfortress.caches` naming the copy.

## Appendix: the scripts, verbatim

They ran from the worktree's `tmp/`, which is gitignored; `jarcmp.py` is the architecture review's (`reviews/compiler-architecture-review-2026-12-14.md`, appendix). `moderun.sh LABEL MODE VERSION` and `suite.sh LABEL MODE VERSION [nolog]` need the switchable build (`probe-switches.patch`); `minimal.sh` ran the build of `a-current-class.patch` and `a-raise-51.patch`.

`moderun.sh`:

```bash
#!/bin/bash
# moderun.sh LABEL MODE VERSION : cold compile of the one library's 14 components into a private caches
# folder, then compile and run the two CC64 stress programs, with the probe's logs.
set -u
W=/home/user/fortress-frames
L=$1 MODE=$2 VER=$3
cd $W
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$W FORTRESS_THREADS=1 TMPDIR=$W/tmp
unset JAVA_TOOL_OPTIONS
P=$W/tmp/c-$L ; O=$W/tmp/out-$L
rm -rf $P $O ; mkdir -p $P $O
export FORTRESS_LIBRARY=one FORTRESS_CACHES=$P FORTRESS_CSC_MODE=$MODE FORTRESS_CLASSFILE_VERSION=$VER
BASEFLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp -Dfortress.caches=$P"
echo "== compile the 14 ($(date +%T))"
( cd ProjectFortress && FORTRESS_CSC_LOG=$O/csc-lib JAVA_FLAGS="$BASEFLAGS" ../bin/fortress junit one_library_tests/OneLibraryComponents.test ) > $O/lib.txt 2>&1
grep -n '^OK (\|^FAILURES\|^Tests run' $O/lib.txt
ls $P/bytecode_cache | wc -l
for prog in CC64MandelbrotStored CC64Mandelbrot ; do
  echo "== $prog compile ($(date +%T))"
  ( cd tmp/prog && FORTRESS_CSC_LOG=$O/csc-$prog-compile JAVA_FLAGS="$BASEFLAGS" ../../bin/fortress compile $prog.fss ) > $O/$prog-compile.txt 2>&1 ; echo "compile exit $?"
  tail -3 $O/$prog-compile.txt
  mkdir -p $O/$prog-x
  echo "== $prog run ($(date +%T))"
  ( cd tmp/prog && FORTRESS_CSC_LOG=$O/csc-$prog-run JAVA_FLAGS="$BASEFLAGS -Dfortress.bytecodes.expanded.directory=$O/$prog-x -Xlog:verification=info:file=$O/$prog-x/verif.log" ../../bin/fortress run $prog ) > $O/$prog-run.txt 2>&1 ; echo "run exit $?"
  tail -4 $O/$prog-run.txt
  echo "verifying: $(grep -c 'Verifying class' $O/$prog-x/verif.log)  fail-over: $(grep -c 'Fail over' $O/$prog-x/verif.log)"
  grep 'Fail over' $O/$prog-x/verif.log | sed 's/.*for: //'
done
echo "== done ($(date +%T))"
```

`suite.sh`:

```bash
#!/bin/bash
# suite.sh LABEL MODE VERSION [nolog] : ant testOneLibrary with the probe's switches; the verification log
# of every run step, and (unless nolog) the getCommonSuperClass log of every JVM, under tmp/out-suite-LABEL.
set -u
W=/home/user/fortress-frames
L=$1 MODE=$2 VER=$3 NOLOG=${4:-}
cd $W
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$W FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_CSC_LOG
O=$W/tmp/out-suite-$L ; rm -rf $O ; mkdir -p $O
export FORTRESS_CSC_MODE=$MODE FORTRESS_CLASSFILE_VERSION=$VER FORTRESS_VERIFY_LOG=$O/verif
[ -z "$NOLOG" ] && export FORTRESS_CSC_LOG=$O/csc
echo "== ant testOneLibrary $MODE $VER ($(date +%T))"
ant testOneLibrary > $O/ant.txt 2>&1 ; echo "ant exit $?"
cp -a ProjectFortress/TEST-RESULTS/fast-onelibrary $O/results
grep -h 'Tests run' $O/results/*.txt
echo "run-step verification logs: $(ls $O/verif | wc -l); classes verified: $(cat $O/verif/*.log | grep -c 'Verifying class.*new format')"
echo "fail-over lines: $(cat $O/verif/*.log | grep -c 'Fail over')"
cat $O/verif/*.log | grep 'Fail over' | sed 's/.*for: //' | sort | uniq -c | sort -rn
echo "VerifyError lines in results: $(grep -h -c 'VerifyError' $O/results/*.txt)"
echo "== done ($(date +%T))"
```

`minimal.sh`:

```bash
#!/bin/bash
# minimal.sh : build the tree as it stands (a-current-class.patch + a-raise-51.patch), then the one-library
# track and testQuick's three tracks, with their results kept under tmp/out-minimal.
set -u
W=/home/user/fortress-frames
cd $W
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$W FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES FORTRESS_CSC_LOG FORTRESS_CSC_MODE FORTRESS_CLASSFILE_VERSION FORTRESS_VERIFY_LOG
O=$W/tmp/out-minimal ; rm -rf $O ; mkdir -p $O
echo "== build ($(date +%T))"; ant compileAll > $O/build.txt 2>&1 ; echo "build exit $?"; grep '^BUILD' $O/build.txt
echo "== testOneLibrary ($(date +%T))"; ant testOneLibrary > $O/onelib.txt 2>&1 ; echo "exit $?"
cp -a ProjectFortress/TEST-RESULTS/fast-onelibrary $O/onelib-results; grep -h 'Tests run' $O/onelib-results/*.txt
echo "VerifyError lines: $(grep -h -c 'VerifyError' $O/onelib-results/*.txt)"
echo "== testQuick ($(date +%T))"; ant testQuick > $O/quick.txt 2>&1 ; echo "exit $?"
for t in compiler othercompiler library; do cp -a ProjectFortress/TEST-RESULTS/fast-$t $O/$t-results; grep -h 'Tests run' $O/$t-results/*.txt; echo "  $t VerifyError lines: $(cat $O/$t-results/*.txt | grep -c 'VerifyError')"; done
echo "== done ($(date +%T))"
```

`jarcmp_norm.py`:

```python
#!/usr/bin/env python3
# jarcmp_norm.py DIR_A DIR_B FROM TO : jarcmp.py, with every occurrence of the bytes FROM in A's entries
# replaced by TO first (two trees' absolute paths, of equal length, so constant-pool lengths hold).
import sys, os, zipfile, hashlib
a, b, frm, to = sys.argv[1], sys.argv[2], sys.argv[3].encode(), sys.argv[4].encode()
assert len(frm) == len(to)
def jars(d):
    out = {}
    for root, _, files in os.walk(d):
        for f in files:
            if f.endswith('.jar') or f.endswith('.class'):
                p = os.path.join(root, f); out[os.path.relpath(p, d)] = p
    return out
def entries(p, norm):
    def h(data):
        if norm: data = data.replace(frm, to)
        return hashlib.sha256(data).hexdigest()
    if p.endswith('.class'):
        return {os.path.basename(p): h(open(p,'rb').read())}
    with zipfile.ZipFile(p) as z:
        return {i.filename: h(z.read(i.filename)) for i in z.infolist() if not i.is_dir()}
ja, jb = jars(a), jars(b)
bad = 0; tot_e = 0; tot_cls = 0; ndiff = 0
for name in sorted(set(ja) & set(jb)):
    ea, eb = entries(ja[name], True), entries(jb[name], False)
    only = sorted(set(ea) ^ set(eb))
    diff = sorted(k for k in set(ea) & set(eb) if ea[k] != eb[k])
    ncls = sum(1 for k in ea if k.endswith('.class'))
    tot_e += len(ea); tot_cls += ncls; ndiff += len(diff)
    status = 'same' if not only and not diff else 'DIFFER'
    print(f"{status} {name}: {len(ea)} entries ({ncls} classes), {len(diff)} differ, {len(only)} in one only")
    for k in diff[:40]: print(f"   differs: {k}")
    for k in only[:20]: print(f"   in one only: {k}")
    if status != 'same': bad += 1
print(f"TOTAL common jars {len(set(ja)&set(jb))}, entries {tot_e}, classes {tot_cls}, entries differing {ndiff}, jars differing {bad}")
sys.exit(1 if bad else 0)
```

`versions.py`:

```python
#!/usr/bin/env python3
# versions.py JAR... : count the class files of each jar by major.minor version, and those with a StackMapTable.
import sys, zipfile, collections, struct
for p in sys.argv[1:]:
    z = zipfile.ZipFile(p); c = collections.Counter(); smt = 0; n = 0
    for i in z.infolist():
        if not i.filename.endswith('.class'): continue
        b = z.read(i.filename); n += 1
        minor, major = struct.unpack('>HH', b[4:8]); c[(major, minor)] += 1
        if b'StackMapTable' in b: smt += 1
    print(f"{p}: classes {n} versions {dict(c)} with StackMapTable {smt}")
```

`cscsum.py` (mode `old`'s logs, with the shadow answers):

```python
#!/usr/bin/env python3
# cscsum.py DIR... : summarise the probe's getCommonSuperClass logs (csc-<pid>.log) under each DIR.
# Fields: this, t1, t2, answer, old=A, oldnote, cur=A, curnote, reg=A, regnote.
import sys, os, collections
def cls(a, o):
    if a == 'null': return 'UNK'
    if a == '-': return '-'
    if o in ('-', None): return 'OBJ' if a == 'java/lang/Object' else 'REAL'
    return 'same' if a == o else 'DIFF'
for d in sys.argv[1:]:
  for kind in ('compile', 'run'):
    rows = []
    for root, _, files in os.walk(d):
        for f in files:
            if f.startswith('csc-') and f.endswith('.log'):
                lines = open(os.path.join(root, f), encoding='utf-8').read().split('\n')
                k = 'run' if 'MainWrapper' in lines[0] else 'compile'
                if k != kind: continue
                for ln in lines[1:]:
                    p = ln.split('\t')
                    if len(p) < 10: continue
                    rows.append(p)
    c = collections.Counter(); unk = collections.Counter(); objans = 0
    for p in rows:
        old = p[4][4:]; cur = p[6][4:]; reg = p[8][4:]
        oldk = '-' if old == '-' else ('FB' if p[5].startswith('fallback') else 'ok')
        c[(oldk, cls(cur, None if old == '-' else old), cls(reg, None if old == '-' else old))] += 1
        if p[3] == 'java/lang/Object': objans += 1
        for note in (p[7], p[9]):
            if note.startswith('unknown:'):
                u = note[8:]; unk['generic' if '⟦' in u else 'plain'] += 1
    print(f"== {d} [{kind}]: {len(rows)} queries; answer java/lang/Object in {objans}")
    print("   (old, cur, reg) where same/DIFF compare with old's answer, UNK = could not answer, OBJ/REAL = answer when old was not computed")
    for k, v in sorted(c.items(), key=lambda kv: -kv[1]): print(f"   {v:6d}  old={k[0]:3s} cur={k[1]:4s} reg={k[2]:4s}")
    if unk: print("   unknown names (cur and reg notes):", dict(unk))
```

`regsum.py` (mode `registry`'s logs):

```python
#!/usr/bin/env python3
# regsum.py DIR... : mode registry's getCommonSuperClass logs (csc-<pid>.log), split by JVM (a run step's
# MainWrapper, else a compile) and, in a compile, by pass ("@2 " marks the second pass at a jar's close):
# how many queries the registry answered, the sources it read, and the unknown names by kind.
import sys, os, collections
for d in sys.argv[1:]:
    by = collections.Counter(); unk = collections.Counter(); names = collections.Counter(); srcs = collections.Counter()
    for f in os.listdir(d):
        lines = open(os.path.join(d, f), encoding='utf-8').read().split('\n')
        kind = 'run' if 'MainWrapper' in lines[0] else 'compile'
        for ln in lines[1:]:
            p = ln.split('\t')
            if len(p) < 10: continue
            ps = kind if kind == 'run' else ('compile pass 2' if p[0].startswith('@2 ') else 'compile pass 1')
            reg = p[8][4:]
            if reg == 'null':
                by[(ps, 'unknown')] += 1
                u = p[9][8:]
                k = ('closure/gear' if ('✉' in u or '⚙' in u) else 'stamped' if '⟦' in u
                     else 'RTTI' if (u.endswith('$RTTIi') or u.endswith('$RTTIc')) else 'plain')
                unk[(ps, k)] += 1; names[(ps, u.split('⟦')[0])] += 1
            else:
                by[(ps, 'answered')] += 1
                for s in p[9].split(','): srcs[(ps, s)] += 1
    print(f"== {d}")
    for ps in ('compile pass 1', 'compile pass 2', 'run'):
        a, u = by[(ps, 'answered')], by[(ps, 'unknown')]
        if a + u == 0: continue
        print(f"   {ps}: {a + u} queries, {a} answered, {u} unknown")
        print(f"      sources: {dict((k[1], v) for k, v in srcs.items() if k[0] == ps)}")
        if u:
            print(f"      unknown by kind: {dict((k[1], v) for k, v in unk.items() if k[0] == ps)}")
            print(f"      unknown names: {[(k[1], v) for k, v in names.most_common() if k[0] == ps][:15]}")
```
