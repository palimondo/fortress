<!-- The raise-69 probe of 2026-12-17, a scratch probe for the curator's question before climb batch 42: does the tree work with every class that the compiled path writes at class-file version 69 (JDK 25), on top of the frames probe's fix (F-536, rung F)? Written by a probe worker at the coordinator's brief, in the scratch worktree /home/user/fortress-r69, seeded (detached) from the base build /home/user/fortress-base42 at 059a990bb5 (the same code as main). Nothing of the original tree was changed on main; the scratch is raise-69.patch beside this report. Marks: "(inferred)" is reasoning with no run; "(read in source)" was read in code, with no run. Java paths without a prefix are under ProjectFortress/src/com/sun/fortress/. No timing was taken. Round 3 (2026-12-18, way (ii) of section 5, at the coordinator's message) ran in a second scratch worktree, /home/user/fortress-r69ii, seeded the same way; round 4 (way (iii), dynamic constants, at the coordinator's message) in a third, /home/user/fortress-r69c, stopped at P-176 as the message directs. -->

# The raise to class-file version 69: what passes, what fails, and why (2026-12-17)

## 1. For the curator

**The tree works at 69, with one more change beside rung F: two lines of the code generator.** With the frames fix alone and the version at 69, 768 compiled tests, all 72 atomic runs and all three microGPT quick checks fail, every one for a single reason that is not the frames: the code generator declares each numeral's place as a `static final` field and fills it from a method of its own (`=numeral%init%k`), not from `<clinit>`, and the JVM refuses that write from class-file version 53. With that field declared not final (`compiler/codegen/CodeGen.java:9825`), everything passes at 69:

| run | frames fix + 69 (round 1) | + numeral places not final (round 2) |
|---|---|---|
| compiler track | 2,119 tests, 539 failures | 2,119, 0 |
| othercompiler track | 263, 111 | 263, 0 |
| library track | 86, 35 | 86, 0 |
| onelibrary track | 243, 83 | 243, 0 |
| misc track | 512, 0 | 512, 0 |
| `testSystem` (walk) | 1,048, 0 | not run again (walk runs no code generator) |
| `testSpecData` (walk) | 130, 0 | not run again (same reason) |
| atomic runs, 24 programs x 3 at 4 threads | 0 of 72 pass | 72 of 72 pass |
| microGPT's three quick checks, compiled on the one library | 0 of 3 | 3 of 3 (each `7 PASS, 0 FAIL of 7`) |
| "Fail over" lines in the verifier's logs | 0 (946 JVMs) | 0 (938 JVMs) |

**It is not a failure of the frames, nor of a rule of version 52, nor of ASM.** Every failing test of round 1 dies with the one message `IllegalAccessError: Update to static final field ... =numeral%coercion%k attempted from a different method (=numeral%init%k) than the initializer method <clinit>`; no new `VerifyError` appears at 69 (the only ones are the six expected failures that fail at 50 and 51 alike). The version boundary, measured on the same code with the fields final: 51 passes, 52 passes, 53 fails (section 4). ASM 9.10.1 writes and reads 69 (its `ClassReader` refuses only above 71, R-1483).

**Round 3 verified way (ii), which keeps the field final** (section 7): each place's value is made into a private non-final field by the place's method, and `<clinit>` alone writes the final field. At 69 it passes what round 2 passed (all five tracks with 0 failures, 72 of 72 atomic runs, 3 of 3 microGPT checks, no "Fail over" line), and `javap` shows each place's final field written in `static {}` alone. It is 18 lines added and 9 removed in `CodeGen.java`, 7 and 4 of them code.

**Round 4 tried way (iii), a dynamic constant for each place, and stopped at P-176** (section 8). The value stays one at every place, but at a place whose type names a type parameter, four threads that evaluate it first at once each ran its coercion: 4 runs in 20 of 20 runs of a race program, where round 3's build ran it once in 10 of 10. The two ways side by side:

| | way (ii), round 3 | way (iii), round 4 |
|---|---|---|
| lines, beyond the frames fix and the constant | `CodeGen.java` +18 −9, 7 and 4 of them code (measured) | `CodeGen.java` +55 −71, `ManglingMethodVisitor.java` +22, `MethodInstantiater.java` +20 (measured) |
| what it deletes | nothing; adds a private field for each place of a component | every place's field, the read's null test, the generic place's synchronized method |
| one value per place (P-176) | kept, on every path: all suites (measured) | kept, also across racing threads and in each stamped instance (measured: the place tests, the race program's identity check) |
| made once (P-176) | kept: a component's place in `<clinit>`, a generic place by its synchronized method, unchanged (measured: race program, 1 run in 10 of 10) | a component's place: kept (inferred: made in `<clinit>`); **a generic place: not kept**, one coercion run per racing thread, which a program sees (measured: 4 runs in 20 of 20) |
| the gate's runs at 69 | all pass (measured) | not run (stopped) |
| a read at run time, after the first | a `getstatic` of a final field and a null test, which the JIT may fold to a constant (inferred, not timed) | an `invokestatic` of a method that is `ldc` of a resolved constant, which the JIT may inline to a constant (inferred, not timed) |
| the loader's stamping | untouched | must rename each constant's handle and descriptor; 20 lines, measured on `NumeralGenericPlaceCompiled` |

**What the raise costs after rung F:** the constant (`runtimeSystem/InstantiatingClassloader.java:78`, `Opcodes.V1_6` to `Opcodes.V25`) and the numeral places' change: way (ii), 7 lines of code added and 4 removed, measured in round 3; or way (i), 1 line, measured in round 2, which gives up the field's `final`. One rung, F1477b of the frames probe's table, grown by that change; the skill's sentence "Do not raise the version" (`.claude/skills/fortress-repo/references/compiler.md:102`) goes with it.

**Questions for you** (last section): which fix of the numeral places (round 3 has verified way (ii)); whether the raise is to 69 at once, or to 52, which needs no change of the numeral places; whether walk's two writers at version 49 rise too.

## 2. What was built and run

- **Tree.** `explorations/coordinator/tools/seed-worktree.sh /home/user/fortress-base42 /home/user/fortress-r69 - 059a990bb5` (19 s). Base build: `059a990bb5`, clean, its caches holding the five prelude jars and the one library's fourteen.
- **Round 1, the frames fix and 69.** `explorations/perf-probes/frames-probe/a-current-class.patch` applied unchanged (F-536; 78 lines of `compiler/codegen/ManglingClassWriter.java`), and `JVM_BYTECODE_VERSION = Opcodes.V25` (69). `CodeGen.java` touched so that javac recompiles it with the inlined constant. Then `ant compileAll` (it emptied both caches: "Caches ... started again, empty"), the library order, `ant testFast` (all five tracks), `ant testSystem`, `ant testSpecData`, the gate's atomic runs (`references/gate.md`, its loop verbatim, with each failing run's output kept), and `explorations/coordinator/tools/mg-compiled.sh` on the one library's jars that the onelibrary track compiled.
- **Round 2.** Round 1's tree plus one edit: the numeral place's field declared `ACC_PUBLIC + ACC_STATIC`, without `ACC_FINAL` (`compiler/codegen/CodeGen.java:9825`). Then the build, the library order, `ant testFast`, the atomic runs and `mg-compiled.sh` again. `raise-69.patch` is round 2's whole diff (3 files, 82 lines added, 2 removed); round 1 is the same patch without its `CodeGen.java` hunk.
- **The boundary** (section 4): round 1's tree (fields final) with the constant at `Opcodes.V1_7` (51), `V1_8` (52) and `V9` (53) in turn; for each, the build, the library order, and failing tests of round 1 through `junit.sh`.
- **"Everywhere it is written."** The constant is read 13 times in `compiler/codegen/CodeGen.java` and 12 times in `runtimeSystem/InstantiatingClassloader.java` (grep); the loader's stamped classes keep their template's version (`runtimeSystem/Instantiater.java:48-62`, `super.visit(version, ...)`, read in source). The census of the written jars, round 2:

      $ python3 -I versions.py .../fortress.FortressLibrary.jar .../fortress.FortressBuiltin.jar .../fortress.CompilerBuiltin.jar
      fortress.FortressLibrary.jar: classes 1575 versions {(69, 0): 1575} with StackMapTable 456
      fortress.FortressBuiltin.jar: classes 49 versions {(69, 0): 49} with StackMapTable 22
      fortress.CompilerBuiltin.jar: classes 241 versions {(69, 0): 241} with StackMapTable 88

  Left at version 49, outside the compiled path: walk's closures (`interpreter/env/ClosureMaker.java:105`, `V1_5`) and `compiler/environments/TopLevelEnvGen.java:133` (`V1_5`), whose phase `ENVGEN` is commented out of every phase order (`compiler/phases/PhaseOrder.java:137`) and runs only in its own unit test. The native wrappers already carry 69 (F-525).
- **The verifier's log.** The suites pin `JAVA_FLAGS`, so each step ran with `_JAVA_OPTIONS` extended by `-Xlog:verification=info:file=<dir>/v-%p.log:none`: one log for every JVM, the ant JVMs, the compile JVMs and every run step alike (Commands).
- **Machine.** 4 CPUs, Intel(R) Xeon(R) Processor @ 2.10GHz, family 6 model 207, boot 2026-12-17T23:02Z, JDK 25.0.5.1, `FORTRESS_THREADS=1` outside the suites (which pin 4), nothing else running.

## 3. Round 1: the frames fix and 69

    $ ant testFast       BUILD FAILED, Total time: 9 minutes 12 seconds
      compiler 2119 tests, 539 failures; othercompiler 263, 111; library 86, 35; onelibrary 243, 83; misc 512, 0
    $ ant testSystem     BUILD SUCCESSFUL; system-0..3: 263, 258, 264, 263 tests, 0 failures
    $ ant testSpecData   BUILD SUCCESSFUL; 130 tests, 0 failures
    atomic runs:         72 of 72 "NO-PASS rc=1"
    mg-compiled.sh:      all 3: passed=0 of 3; each "wall: run: Exception in thread "main" java.lang.IllegalAccessError: ..."

Each of the 768 failing tests holds one `IllegalAccessError` line, and no failing test holds another cause (`grep -c IllegalAccessError` over the compiler track's results: 539, its failure count). The fields named, over every result and output of round 1:

      751 fortress.CompilerBuiltin.\=numeral\%coercion\%0      (the prelude: every program compiled on it)
       88 fortress.FortressLibrary.\=numeral\%coercion\%0      (the one library: its 82 run tests, microGPT)
        7 the programs' own places: GrammarApiTemplatesUse, LiteralDefaultCompiled, NumeralCoercionBodyCompiled,
          NumeralCoercionGenericTypeCompiled, RadixPointLeadingZerosCompiled, XXXNumeralCoercionNumberAtCallCompiled,
          XXXNumeralCoercionNumberInfinityImported

The stack (`library_tests/Pattern1`, run step):

    Exception in thread "main" java.lang.IllegalAccessError: Update to static final field fortress.CompilerBuiltin.\=numeral\%coercion\%0
      attempted from a different method (\=numeral\%init\%0) than the initializer method <clinit>
        at fortress.CompilerBuiltin.\=numeral\%init\%0(CompilerBuiltin.fss:566)
        at fortress.CompilerBuiltin.<clinit>(CompilerBuiltin.fss)
        at com.sun.fortress.runtimeSystem.FortressExecutable$1.compute(FortressExecutable.java:118)

**Why** (read in source). A numeral's place is one value (P-176), computed once and kept in a static field of the component's class. `emitNumeralSiteInitializers` (`compiler/codegen/CodeGen.java:9820-9847`) declares the field `ACC_PUBLIC + ACC_STATIC + ACC_FINAL` and writes a method `=numeral%init%k` that fills it where it is still null (`PUTSTATIC` at `:9839`) and returns it. `<clinit>` calls each place's method in turn (`emitNumeralCoercionSites`, `:9808-9813`), and any read that code run there makes before the place's turn calls the same method (`readPlace`, `:9663-9671`; the comment at `:9684-9685`). So the `PUTSTATIC` of a final field sits in a method other than `<clinit>`. The JVM refuses that at link time from class-file version 53 (section 4). The class under construction dies in its own `<clinit>`, so every program that initializes `CompilerBuiltin` or `FortressLibrary` dies before `run()`; walk is untouched, since its tests compile nothing.

The rule names instance fields too (a `putfield` of a final field outside `<init>`, per the message's form; not read in the JVM's source here). The code generator's other static final fields that were read are written in `<clinit>` (`CodeGen.java:3192-3198`, `:6908-6912`; the loader's at `InstantiatingClassloader.java:2261` and `:2774`; read in source); the final instance fields of `VarCodeGen.java:626-695` were not read. Round 2 met no other `IllegalAccessError`, so the suites reach no other such write.

## 4. The version boundary: 51 and 52 pass, 53 fails

Round 1's tree, the numeral fields final as the base writes them, the constant set in turn; each version a build, the library order, and two tests of round 1's failures (each a compile and a run step):

    $ ONE_JVM=1 .../climb-batch-N/merged-tests/junit.sh <V>-comp ProjectFortress/compiler_tests \
          RadixPointLeadingZerosCompiled.test NumeralCoercionGenericTypeCompiled.test
    V1_7 (51):  CompilerBuiltin.jar {(51, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V1_8 (52):  CompilerBuiltin.jar {(52, 0): 241}   OK (4 tests)                     IllegalAccessError lines: 0
    V9   (53):  CompilerBuiltin.jar {(53, 0): 241}   Tests run: 4, Failures: 2        IllegalAccessError lines: 2
    $ ONE_JVM=1 .../junit.sh V9-lib ProjectFortress/library_tests NumeralFoldFloats.test Pattern.test      # at 53
                                                     Tests run: 11, Failures: 4       4 x fortress.CompilerBuiltin.\=numeral\%coercion\%0

At 53 the two compiler tests die on their own places' fields, which their `<clinit>` fills first; the library tests at 53 die on `CompilerBuiltin`'s. At 51 and 52 both programs ran to their end, which initializes `CompilerBuiltin` and writes its place (inferred: round 1's 751 deaths show that every prelude program runs that write). The frames probe's own runs at 51, on the code of `b8fccfd90d`, agree: the one-library track and `testQuick` passed there (F-536; `frames-probe/REPORT.md`, section 3.5). So this failure is a rule of version 53, the JVM's of JDK 9, and not of the frames.

The other rules above 51 that the dossier names showed nothing: no class failed at 52 or 69 for its interface methods (`verifier-class-version-dossier-2026-12-14.md`, section 5.4; inferred: the code generator writes no interface method with a body, which version 50 allows none of), and the code generator writes no `jsr` or `ret` (the dossier's grep).

## 5. Round 2: the numeral places not final

    $ ant testFast       BUILD SUCCESSFUL, Total time: 11 minutes 22 seconds
      compiler 2119 tests, 0 failures; othercompiler 263, 0; library 86, 0; onelibrary 243, 0; misc 512, 0
    atomic runs:         72 of 72 "PASS" (24 programs, 3 runs each, 4 threads)
    mg-compiled.sh:      all 3: passed=3 of 3
      rc=0 MicroGptFlatQuick link=0 ...   rc=0 MicroGptAplQuick link=0 ...   rc=0 MicroGptQuick link=0 ...
      VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS   (each of the three)

`VerifyError` lines in round 2's results belong only to expected failures that fail at 50 and 51 too: `XXXAtomicBlockLaterArgument`, `XXXComprisesValueAtTypecaseArmRun`, `XXXTryOperandRungE`, `XXXTypecaseClauseNameAboveSelector`, `XXXUnionReturnRungS` (compiler track) and `XXXOneLibraryTryIgnorePair` (onelibrary, R-1166): the same five and one that the frames probe saw at 51 (`frames-probe/REPORT.md`, section 3.5).

`testSystem` and `testSpecData` were not run again: walk runs no code generator, and round 2's edit is in `CodeGen.java` alone (inferred from the phase lists, `compiler/phases/PhaseOrder.java`); their round-1 runs, on the frames fix and 69, stand.

**The verifier's logs.** No "Fail over" line in any JVM of either round:

| logs | round 1 | round 2 |
|---|---|---|
| `testFast`'s JVMs | 854 logs, 0 fail-over | 854 logs, 0 fail-over; 218,607 classes verified by the type checker, 80,599 of them Fortress's or a program's |
| `testSystem`, `testSpecData` | 6 and 2 logs, 0 | not run |
| atomic run steps | 72, 0 | 72, 0 |
| microGPT (compiles, links, runs) | 12, 0 | 12, 0 |

At 69 the JVM has no fall-back (it falls back at version 50 alone, JVMS SE 25 §4.10.1, quoted in the dossier, section 3.2), so a frame that fails is a `VerifyError`, and none appeared outside the expected failures. The classes verified "with old format" (the inference verifier, for versions below 50) are only the third-party jars: `org.objectweb.asm`, `edu.rice`, `junit.framework`, `xtc` (round 2's logs).

**The fix, and its cost.**

- **(i) The field not final, measured:** `CodeGen.java:9825`, `ACC_PUBLIC + ACC_STATIC + ACC_FINAL` to `ACC_PUBLIC + ACC_STATIC`; 1 line and a comment. What it gives up (inferred, no timing taken): HotSpot folds a `static final` field of an initialized class into a constant, so today the JIT can fold a place's read (`GETSTATIC`, `IFNONNULL`) away; a plain static field is loaded and tested at each evaluation of the place. The microGPT runs above printed their times, but on another host than the last landing's, so they measure nothing.
- **(ii) The field kept final, not run:** the place's method fills a second, non-final field on its first call and returns it, and `<clinit>`, after its call for the place, writes the final field from the returned value; `readPlace` reads the final field and, while it is null, calls the method. One value per place holds (P-176), the only write of the final field is in `<clinit>`, and the JIT's folding stays. About 15 to 25 lines in `emitNumeralCoercionSites`, `emitNumeralSiteInitializers` and `readPlace` (estimate). A place of another class (`site.owner != null`) is filled by its owner's `<clinit>` the same way (inferred).

Either way, the test first is the suites themselves at 69: 768 compiled tests, the atomic runs and microGPT fail before the change and pass after it (rounds 1 and 2).

## 6. What decides the raise

- **After rung F, and with it.** At 69 the frames fix is needed as at 51 (inferred: the same frames; the probe's 51 run without it lost 83 one-library tests to `VerifyError: Bad return type`, F-536). Round 1 had it and met no frame failure.
- **Size.** One rung after rung F: the constant, the numeral places' change ((i) or (ii) above), the skill's line. The suites at 69 are its measure; the misc track, `testSystem`, `testSpecData`, the atomic runs and microGPT, which the probe left open at 51, pass at 69 here.
- **52 without the numeral change.** The boundary's two tests pass at 52 with the fields final; the whole suites at 52 were not run.
- **What 69 opens** (dossier, section 6.1): `invokedynamic`, method-handle constants (51), interface default and static methods (52), condy (55), all with the frames that rung F gives. A value class of Valhalla needs 72.65535 and an ASM newer than 9.10.1 (R-1483).

## 7. Round 3: way (ii)

**Way (ii) works at 69: every compiled track, the atomic runs and microGPT pass, and the place's field stays `static final`, written in `<clinit>` alone.** Built on round 1's tree (the frames fix and 69, the field final), in place of round 2's one-liner; patch `raise-69-ii.patch`.

**The change** (`compiler/codegen/CodeGen.java`, read against `raise-69-ii.patch`):

- each place of a component's class gets a second field, `numeral$early$k`, `ACC_PRIVATE + ACC_STATIC`, beside its final `numeral$coercion$k`;
- the place's method `numeral$init$k` makes the value into the private field, where that field is still null, and answers it; it no longer touches the final field;
- `<clinit>`, at the place's turn, calls the method and writes its answer into the final field (`PUTSTATIC` where it had `POP`);
- `readPlace` is unchanged: it reads the final field, and while that is null (a read before the place's turn in `<clinit>`) it calls the method, which answers the value already made, or makes it.

So a place is made once (the method's null test on the private field), read as one value before and after its turn, and its final field has one write, in `<clinit>`. After `<clinit>` the field is final and non-null, which the JIT may fold into a constant (inferred, not timed).

| file | added | removed | of them comments |
|---|---|---|---|
| `compiler/codegen/CodeGen.java` | 18 | 9 | 11 added, 5 removed |
| `compiler/codegen/ManglingClassWriter.java` (the frames fix, F-536) | 78 | 0 | |
| `runtimeSystem/InstantiatingClassloader.java` (69) | 1 | 1 | |

The code of way (ii) alone is 7 lines added and 4 removed.

**Places it does not serve, and what was done there.** A place whose type names a type parameter (`genericNumeralPlace`, `CodeGen.java:9763-9800` before the change) is filled at its first evaluation, inside `run()`, by a synchronized method of the instance class that the loader stamps, not in any `<clinit>`; its field `numeral$place$k` is already declared `ACC_PUBLIC + ACC_STATIC`, not final (`:9776`), so the version-53 rule does not touch it. Way (ii) leaves it as it is: the second constructor of `NumeralCoercionSite` gives it no private field (`early` null), and `emitNumeralSiteInitializers` and `emitNumeralCoercionSites` skip it as before (`site.owner != null`). A place of another class (a task class or the in-line copy of an arm reading a place that the component's class holds) reads the component's final field and calls its public method, as before; no class writes another's field.

**Runs**, each with the verifier's log as in round 2 (`tmp/r3/r3.sh`, the round-2 driver with an added `javap` step):

    $ ant testFast       BUILD SUCCESSFUL, Total time: 11 minutes 1 second
      compiler 2119 tests, 0 failures; othercompiler 263, 0; library 86, 0; onelibrary 243, 0; misc 512, 0
      VerifyError lines: compiler 7, onelibrary 1 (the expected failures of section 5); IllegalAccessError lines: 0
    atomic runs:         72 of 72 "PASS"
    mg-compiled.sh:      all 3: passed=3 of 3; VERDICT: 7 PASS, 0 FAIL of 7 -- ALL PASS (each)
    verifier's logs:     fast 854 logs, atomic 72, mg 12; "Fail over" lines: 0

**The written classes, and the final field's one write.** `javap -c -p -v` of the prelude's component class and of one program's, after their compile at 69 (`bin/fortress compile compiler_tests/RadixPointLeadingZerosCompiled.fss`), every `putstatic` of a numeral place with the method that holds it:

    $ javap -c -p -v -cp .../RadixPointLeadingZerosCompiled.jar RadixPointLeadingZerosCompiled     # major version: 69
     in public static RadixPointLeadingZerosCompiled$Digits \=numeral\%init\%0(); -> 29: putstatic // Field "\\=numeral\\%early\\%0"
     in public static RadixPointLeadingZerosCompiled$Digits \=numeral\%init\%1(); -> 29: putstatic // Field "\\=numeral\\%early\\%1"
     in static {}; -> 3: putstatic // Field "\\=numeral\\%coercion\\%0"
     in static {}; -> 9: putstatic // Field "\\=numeral\\%coercion\\%1"
       \=numeral\%coercion\%0  flags: (0x0019) ACC_PUBLIC, ACC_STATIC, ACC_FINAL
       \=numeral\%early\%0     flags: (0x000a) ACC_PRIVATE, ACC_STATIC

`fortress.CompilerBuiltin`'s five places read the same way (`=numeral%coercion%0` to `%4` written in `static {}` alone, at bci 73 to 97). The census: `CompilerBuiltin.jar` 241 classes, `RadixPointLeadingZerosCompiled.jar` 5, `FortressLibrary.jar` 1,575, `FortressBuiltin.jar` 49, all `(69, 0)`.

**A generic place's first evaluation from four threads**, the baseline for round 4: `NumeralPlaceRace.fss` (appendix) counts the runs of a coercion whose place, `mk[\T\](): Gen[\T\] = 4`, 64 iterations of a parallel `for` evaluate first at once. On round 3's build, whose generic places are the base's (a field and a synchronized method):

    $ bin/fortress compile NumeralPlaceRace.fss ; for i in 1..10: FORTRESS_THREADS=4 bin/fortress run NumeralPlaceRace
         10 PASS: the coercion ran once

## 8. Round 4: dynamic constants

**Stopped at P-176: a dynamic constant keeps one value per place, but at a generic place the coercion runs once for each thread that first evaluates it at the same time, and a program sees each run.** The coordinator's message says to stop if a constraint cannot be kept and not to work around it. So round 4 built the change and ran the checks that decide this question, but not round 3's full suites. Patch: `raise-69-condy.patch` (round 1's tree, the frames fix and 69, plus way (iii)).

**The change.** Each place gets two methods in the class that holds it. `make` computes the place's expression. `init` is `ldc` of a dynamic constant and `areturn`. The constant's bootstrap is `java/lang/invoke/ConstantBootstraps.invoke`, and its one argument is a method handle to `make` (`CodeGen.emitNumeralPlaceMethods`). It serves both kinds of place:

- **A component's place.** `readPlace` becomes a single `invokestatic` of `init`, and `<clinit>` still calls each `init` at the place's turn (`emitNumeralCoercionSites`, unchanged), so the value is still made when the class loads. A task class or an arm's in-line copy calls the component's `init`, so every path reads one constant-pool entry.
- **A generic place.** `genericNumeralPlace` makes the same two methods in the class that the place's code is in, so each stamped instance holds its own constant.

What it deletes: every numeral place's field (the component's `static final` one and the generic place's non-final one), `readPlace`'s null test and its fall-back call, each place method's null test and field write, and the generic place's `synchronized` method.

**Two consumers had to learn the constant:**
- `ManglingMethodVisitor.visitLdcInsn` mangled only a `Type` constant (`compiler/codegen/ManglingMethodVisitor.java:150-158`). It now mangles a dynamic constant's descriptor as `visitFieldInsn` mangles a field's, and each method handle among its arguments as `visitMethodInsn` mangles a call.
- **The loader's stamping did not carry a condy through renamed.** `MethodInstantiater.visitLdcInsn` passed every constant through unchanged (`runtimeSystem/MethodInstantiater.java:199-201`, read in source). A template's constant would have kept the template's owner and descriptor. It now instantiates the constant's descriptor with `xlation.getFieldDesc`, and the handle's owner, name and descriptor with `getTypeName`, `getMethodName` and `getMethodDesc`, as `visitMethodInsn` does for a call.

| file | added | removed | of them comments (about) |
|---|---|---|---|
| `compiler/codegen/CodeGen.java` | 55 | 71 | 19 added, 14 removed |
| `compiler/codegen/ManglingMethodVisitor.java` | 22 | 0 | 2 |
| `runtimeSystem/MethodInstantiater.java` | 20 | 0 | 3 |
| `compiler/codegen/ManglingClassWriter.java` (the frames fix) | 78 | 0 | |
| `runtimeSystem/InstantiatingClassloader.java` (69) | 1 | 1 | |

Way (iii) alone is 97 lines added and 71 removed in three files.

**What ran.** The build, then the library order, then the place tests in one `junit.sh` call:

    $ ONE_JVM=1 .../junit.sh smoke ProjectFortress/compiler_tests NumeralGenericPlaceCompiledLink.test \
          NumeralGenericPlaceCompiled.test RadixPointLeadingZerosCompiled.test NumeralCoercionGenericTypeCompiled.test
    OK (7 tests)

`NumeralGenericPlaceCompiled` asserts that two evaluations at one instance's type are one object and that two instances' types give two objects. That holds for a generic function, a generic method, a generic object's method and a generic trait's method. So the loader, with its change, carries each template's constant into each instance, renamed. `javap -c -p -v` of the prelude's component class:

    major version: 69; numeral fields: 0; putstatic of a numeral place: 0; ldc of a Dynamic: 5
     \=numeral\%init\%0():  0: ldc_w #1771 // Dynamic #0:numeral:Lcom/sun/fortress/compiler/runtimeValues/FZZ;   3: areturn
     BootstrapMethods: 0: REF_invokeStatic java/lang/invoke/ConstantBootstraps.invoke:(...)Ljava/lang/Object;
       Method arguments: REF_invokeStatic fortress/CompilerBuiltin."\\=numeral\\%make\\%0":()Lcom/sun/fortress/compiler/runtimeValues/FZZ;

**A first use from several threads at once.** `NumeralPlaceRace.fss` (appendix) evaluates a generic place for the first time in a parallel `for` of 64 iterations. The place's coercion counts its own runs. Round 3's build, whose generic places keep the base's field and synchronized method, ran the coercion once every time (section 7). On round 4's build:

    $ bin/fortress compile NumeralPlaceRace.fss ; for i in 1..20: FORTRESS_THREADS=4 bin/fortress run NumeralPlaceRace
         20 FAIL: the coercion ran  4  times

The JVM ran the bootstrap, and so the coercion, in each of the four worker threads, and kept one result. A variant, `NumeralPlaceRaceSame.fss`, adds `sEq(a: Any, b: Any): Boolean = builtinPrimitive("com.sun.fortress.nativeHelpers.equality.sEquiv")` and asserts, in every iteration, `sEq(g, mk[\RR64\]())`: that the first value each task read is the one value of the place. Its asserts all held in 10 of 10 runs, which each ended on the same `FAIL: the coercion ran  4  times`. So:

- **One value: kept** (measured). Every task read the one installed object.
- **Made once: not kept at a generic place** (measured). A program sees the extra runs through its own type's coercion, by any effect of the coercion: here a counter that an `atomic` block increments, in the same way a `println`.
- **The library's coercions** construct a number and have no other effect, so their extra runs are not seen, beyond the time and the discarded objects (inferred, no run).
- **A component's place** is made in `<clinit>`. Another thread that reads it waits until the class is initialized (JVMS §5.5), so it is made once (inferred; the race program has no such place).

P-176 says the place's value is "made once". F-347's generic place is "filled once, at the place's first evaluation, by a synchronized method". Way (iii) keeps the value but not the "once" at a generic place. Keeping it would need a lock and a mark that the coercion has run: state outside the constant, which is what the field is today. That is the workaround the message rules out, so it was not built.

**Not run, because of the stop:** `testFast`, the atomic runs, microGPT and the verifier's logs. Also not run: how a coercion that raises is reported. A bootstrap's exception reaches the program wrapped in a `BootstrapMethodError`, where today `<clinit>` wraps it in an `ExceptionInInitializerError` (inferred from the JVM's linkage rules; no test was run).

**P-190 and P-193.** Neither is touched (read in the change): no function gets a fast path, and no representation becomes visible. The constants hold the same boxed objects that the fields held.

## Defects

- **New, no row yet: a numeral's place is a `static final` field that its own method writes, outside `<clinit>`; from class-file version 53 the JVM refuses the write with `IllegalAccessError` at the class's initialization.** Latent at version 50 today: no run fails. Measured: round 1 (768 compiled tests, 72 atomic runs, 3 microGPT checks at 69) and the boundary (53 fails, 52 and 51 pass). Draft row (not added: the brief lands only this report and the patch):

      | ? | the code generator declares each numeral's place a `static final` field and fills it from the place's own method `=numeral%init%k`, which `<clinit>` and earlier reads call (`compiler/codegen/CodeGen.java:9820-9847`); from class-file version 53 the JVM refuses that `putstatic` outside `<clinit>` with `IllegalAccessError: Update to static final field ... than the initializer method <clinit>`, so every program on either library dies at load; at version 50 nothing fails | NEGATIVE-VERIFIED | implementation gap (codegen) | latent: shows only with the class-file version at 53 or above | none | raise-69 probe | siblings: 1477, 1483. At 059a990bb5 with F-536's patch: at 69, 768 compiled tests fail, all with this message; with the field not final all pass; the version boundary 52 passes, 53 fails. The probe: `explorations/perf-probes/frames-probe/raise-69/REPORT.md`. |

- R-1477 (the frames) shows nothing more at 69 with F-536's patch than at 51.
- R-1166, R-322, R-365, R-1070, R-1459 (the expected `VerifyError` failures): unchanged at 69.

## Sentences of the specification made false

None. Nothing of the tree was changed on `main`.

## Decisions

- **The raise is the one constant, at `Opcodes.V25`.** The brief asks for 69 "everywhere it is written"; the constant is what the compiled path writes (section 2). Walk's `ClosureMaker` and the dead `TopLevelEnvGen`, at 49, were left as they are: neither writes a class of the compiled path. Alternative: raise them too; not asked, and walk's suites pass with them at 49.
- **A second round with the numeral fix, not a report of round 1 alone.** Round 1's failure stopped every compiled program in `<clinit>`, before any other class of the program could fail, so round 1 could not say what else 69 breaks. The fix chosen for the run was (i), the smallest; (ii) is a design choice left to you.
- **Not run again in round 2:** `testSystem` and `testSpecData` (walk; the edit is in the code generator only). Alternative: rerun them, about 5 minutes; the brief asks to run nothing twice that one run answers.
- **The boundary run with two compiled tests and two library tests**, not whole suites: one build per version, each a different code state. The library tests at 51 and 52 were not run (a wrong file name in the script: `library_tests/Pattern1.test` does not exist, `Pattern.test` runs it); the compiler tests at 51 and 52 cover the same writer.
- **The verifier's log through `_JAVA_OPTIONS`**, not the frames probe's `MainWrapper` hook: no code change, and it logs every JVM, compiles included. Cost: 737 MB of logs for round 2, deleted with the worktree.
- **Round 4 stopped after the race program, before round 3's full suites.** The coordinator's message says to stop where a constraint cannot be kept. The race program shows that P-176's "made once" fails at a generic place (section 8), so `testFast`, the atomic runs and microGPT were not run on way (iii). Alternatives: run them anyway, which costs about 15 minutes and decides nothing that the stop leaves open; or build way (iii) at the component's places alone, which the message rules out as a workaround.
- **Round 4's race measure is a counter in the coercion, incremented in `atomic`**, not a `println`. One output line is checked in the program itself, and the count does not depend on how the output of tasks interleaves.
- No decision of the curator covers the class-file version (`positions:` finds none, per the dossier).

## Points to report

1. Which of the tree's test runs and programs pass at 69, and which fail: sections 1, 3, 5 (all of the brief's list: `testQuick`'s three tracks, `testOneLibrary`, `testSystem`, the misc track, `testSpecData`, the atomic runs, microGPT's three quick checks on the one library).
2. Why each failure happens: one cause, a rule of version 53, not the frames, not 52's rules, not ASM: sections 3, 4.
3. Whether it also fails at 51: no; 51 and 52 pass, 53 fails: section 4.
4. The fix and its size: section 5; the raise's size: section 6.
5. The verifier's log: no "Fail over" line in any of 946 and 938 JVMs: section 5.

## For FACTS

1. **With the frames fix of F-536, every class that the compiled path writes loads and runs at class-file version 69 once the numeral places' fields are not `final`.**
   - Limits: `testFast`'s five tracks (2,119, 263, 86, 243 and 512 tests), the gate's 72 atomic runs and microGPT's three quick checks on the one library, at 059a990bb5 on JDK 25.0.5.1; `testSystem` and `testSpecData` (walk) ran at 69 before the numeral change only; the gate's step 7 (the interpreter's suite on the compiled path) not run.
   - The choice a later worker would get wrong: reading the failures of a raise above 52 as frame failures; they are `IllegalAccessError`s of the numeral places.
   - Numbers: at 69 with the fields final, 539, 111, 35 and 83 failures in the compiler, othercompiler, library and onelibrary tracks, 0 of 72 atomic runs and 0 of 3 microGPT checks; with them not final, 0 failures, 72 of 72, 3 of 3; no "Fail over" line in 938 JVMs' verification logs.
   - Defects not fixed: the draft row above; R-1477 (F-536's patch, not landed).
   - Evidence: this report, sections 3 and 5; `raise-69.patch`.
2. **From class-file version 53 the JVM refuses a write of a `static final` field outside `<clinit>`, which the code generator's numeral places make; at 51 and 52 the same classes load.**
   - Limits: measured on two compiled tests at 51, 52 and 53 and two library tests at 53, and on the whole suites at 69.
   - The choice a later worker would get wrong: raising to 53 or above and keeping `ACC_FINAL` on a field that a method other than `<clinit>` fills.
   - Evidence: section 4.

## Commands

- **The verifier's log of every JVM of a suite, though the suites pin `JAVA_FLAGS`:** export `_JAVA_OPTIONS="$_JAVA_OPTIONS -Xlog:verification=info:file=<dir>/v-%p.log:none"` before `ant testFast` (or any run), then `grep -c 'Fail over' <dir>/v-*`. The shell's `_JAVA_OPTIONS` already prints "Picked up _JAVA_OPTIONS" in every test's output, so the suites' verdicts do not change. One `testFast` writes about 630 MB.
- **The class-file versions of a jar:** `versions.py` of the frames probe (`frames-probe/REPORT.md`, appendix), the same script.
- **A run at another version:** set `JVM_BYTECODE_VERSION` in `runtimeSystem/InstantiatingClassloader.java:78`, `touch compiler/codegen/CodeGen.java` (it inlines the constant), `ant compileAll`, then the library order.

## Rules for the skills

- `.claude/skills/fortress-repo/references/compiler.md:102` says "Do not raise the version." With F-536's patch and the numeral places not final, the tree passes its gate's tracks, atomic runs and microGPT at 69 (sections 1, 5). The rung that raises it rewrites the sentence.
- `references/tests-running.md`, "Compiled tests": a program of `library_tests/` can be run by a `.test` of another name (`Pattern.test` runs `Pattern1.fss`); find it with `grep -l <name> library_tests/*.test` before `junit.sh`.

## Questions for the curator

These are decisions not taken.

1. **How the numeral places stop writing a final field.** Ways: (i) the field not final, 1 line, measured in round 2, giving up the JIT's folding of the place's read (inferred, not timed); (ii) the field kept final, written only in `<clinit>`, with a private non-final field for an early read: 7 lines of code added and 4 removed, measured in round 3 (section 7), every track, atomic run and microGPT check passing at 69; the coordinator takes (ii); (iii) a dynamic constant (`ldc` of a condy, version 55) for every place, tried in round 4 (section 8). It keeps one value on every path, including a task class and its in-line copy, because both call the holder's `init`, and each stamped instance, once the loader renames the constant. But at a generic place it runs the coercion once for each thread that first evaluates the place at the same time, which P-176's "made once" forbids and a program sees. Way (iii) at the component's places alone, with the generic places kept as today, was not built: the message rules out working around the constraint. Evidence: sections 3, 5, 7, 8.
2. **To 69 at once, or to 52 first.** Ways: (i) 69 after rung F with the numeral change, as measured here; (ii) 52 after rung F with no numeral change (only the boundary's two tests ran at 52); (iii) per class, as the dossier's section 5.5 proposes. Evidence: sections 4, 6.
3. **Walk's two writers at 49** (`ClosureMaker`, and `TopLevelEnvGen`, whose phase runs nowhere): raise them too, or leave them. Evidence: section 2.

## Appendix: `NumeralPlaceRace.fss`

The race program of sections 7 and 8. `NumeralPlaceRaceSame.fss` is the same program under that name, with the `sEq` declaration of section 8 after `mk` and the assert `assert(sEq(g, mk[\RR64\]()), "every task's first value is the one value of the place")` after the loop's first assert.

```
(* A numeral at a place whose type names a type parameter, first evaluated by
   several tasks at once: its coercion counts its runs. P-176: the place is one
   value, made once, so the coercion runs once. *)
component NumeralPlaceRace
export Executable

made: ZZ32 := 0

bump(): () = atomic do made := made + 1 end

object Gen[\T\](v: ZZ32)
  coerce[\nat n, nat r, nat v\](x: NaturalNumeral[\n, r, v\]) = do
    bump()
    Gen[\T\](v)
  end
end

mk[\T\](): Gen[\T\] = 4

run(): () = do
  for i <- 1#64 do
    g = mk[\RR64\]()
    assert(g.v, 4, "the place's value")
  end
  if made = 1 then println("PASS: the coercion ran once") else println("FAIL: the coercion ran " made " times") end
end

end
```
