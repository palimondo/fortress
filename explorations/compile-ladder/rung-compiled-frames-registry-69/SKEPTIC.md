# Rung F of climb batch 42: the skeptic's check

One launch of the skeptic took this rung: the branch held no `SKEPTIC.md` and no skeptic's commit when it started. The head judged is the worker's `989dee415b`. Java paths without a prefix are under `ProjectFortress/src/com/sun/fortress/`. Every program below ran under `timeout -k 5 120`, in the rung's worktree, with the old code from `/home/user/fortress-base42` through `old-fortress.sh` and private caches folders under the worktree's `tmp/` (the one library's old side a copy of the base build's `caches-one`).

**Verdict: approved.** The rung applies `rung-f.patch` whole, its tree's source is the finish-up's last code state, its test was seen red on the base and green on that state, and my own programs show what the change claims on both libraries: every class at version 69, no verifier fall-back, the same values as the old code and walk, and two cold compiles equal. I made two correction commits and one trim; none is contested.

## What I checked

### The tree against the finished patch

`git show 005e9577aa --format= -- ProjectFortress` and `rung-f.patch`, both without their `index` lines, compared by `diff`: no output, exit 0. `git diff --stat 059a990bb5 cc98657cc4 -- ProjectFortress Library build.xml` prints nothing (the finish-up's base and the batch's base hold the same implementation, library and tests). `git diff --name-only cc98657cc4...989dee415b` lists the patch's five files, `REPORT.md` and `record.md`, no other.

### The stages

None, by the section ("The stages. None", STAGE_BLIND). The diff's paths lie outside the stage-free list of the brief's check 1 (`compiler/codegen/`, `runtimeSystem/`), but neither stage runs the code generator, and the checker reads none of the patch's declarations: `grep -rln 'ManglingClassWriter\|CodeGenClassWriter\|JVM_BYTECODE_VERSION\|genericTemplateName\|topLevelName' scala_src/ compiler/typechecker` prints nothing. No count stage is owed (the diff changes no Scala and no generated checker code).

### Test first

The worker ran no test, as its section directs (step 2: cite, run again nothing that "The patch, finished" reports on that state). The test's own order is in the transcript of the agent that wrote it, the finish-up (`agent-a4a4d4a2c98ab2857.jsonl`, the coordinating session's subagent): the test written at 12:18:20 UTC (call `pAyZoT`), the base run started at 12:18:31 (`8fHN3x`) with its line echoed first, 'Expected failure: StackMapJoinJUTest on the base's code: both tests red (Failures: 2), each 'fails verification: ... Bad return type', since the frame at the join records java/lang/Object', before the first edit of code at 12:19:55 (`YvUeBW`, `ManglingClassWriter.java`); the corrected test red again on the base build's own classes at 12:22:26 (`eaVrdy`): 'There were 2 failures: ... fails verification: Bad return type'; the last edit of code at 12:22:14 (`jFjEip`, the test), and green after it at 12:22:31 (`aXY3UC`): '[junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.118 sec'. No code changed after it until the patch was committed (13:31, its report alone). `explorations/perf-probes/frames-probe/REPORT.md:349-371` quotes these lines, and the worker's `recordedFailure` and `recordedPass` quote that report. After my trim (below) the test passes again on the head.

### The diff, line by line

- **The join** (`compiler/codegen/ManglingClassWriter.java:262-287`). It is ASM's `ClassWriter.getCommonSuperClass` over headers: where either is an interface, the other if it lies below it, else `java/lang/Object` (ASM's `isAssignableFrom` both ways, then `Object` for an interface); between two classes, the first superclass of the first that the second lies below (ASM's walk of `class1.getSuperclass()` until it is assignable from `class2`; for classes, assignable means on the superclass chain). A name that no source holds answers `Object`, as the base's catch did. The class under construction is answered from its own header (`lookup`, `:236-240`, `noteThis` at `:230-234`, called from `visit` at `:358`), R-1477's case.
- **The sources of a header** (`:84-196`): `WRITTEN` (every writer's `visit`), `READ` (a cache, cleared when a bytecode-cache jar changes), the jar being written (`PENDING`), the component's jar (`ProjectProperties.fileName(BYTECODE_CACHE_DIR, top, "jar")`, as `linker/Linker.java:99` names it), the class path as a resource, and a stamped name's template put through the loader's own `Instantiater` with `SKIP_CODE`. No class is loaded.
- **The jar held until it closes** (`compiler/codegen/CodeGenClassWriter.java:56-76`, `:169`, `:173-187`, `:199`): the files kept in their order, each class read back and its frames computed again by a fresh writer (`recomputeFrames`, `ManglingClassWriter.java:199-205`, which reads with `SKIP_FRAMES` and does not copy unchanged methods). The only root writer is `CodeGen.java:494` (and the test's); the native wrappers' writer has no parent and never reaches `dumpClass0` (`compiler/nativeInterface/FortressTransformer.java:43-62`), so its null `pending` is not read.
- **Way (ii)** (`compiler/codegen/CodeGen.java:9631-9653`, `:9814-9855`): the final field's one write is the `PUTSTATIC` in `<clinit>`; the place's method fills and reads the private field `numeral$early$k` (declared at `:9834`). A read before the place's turn in `<clinit>` finds the value already made, or makes it, and the initializer's turn then answers that same value. A place whose type names a type parameter is unchanged (`early` null, skipped as before). JVM class initialization serialises the threads, so the private field has no race: a thread that reads the place while another initializes the class waits for it.
- **The version and two names** (`runtimeSystem/InstantiatingClassloader.java:78`, `:223`, `:574`): `Opcodes.V25`, and two methods made `public static`, the second needing no instance (it reads no field).

Nothing in the diff goes beyond the section's three steps, and I found nothing to make smaller in the forms the code around it uses: the `Unknown` exception and the `OpenJar` record are the shapes the two lookups need; the caches are each read where a long-running JVM needs them current, the cost P-200 names.

### Where the fix belongs, and the library's way

The one override of `getCommonSuperClass` in the tree is `ManglingClassWriter.java:269` (`grep -rn getCommonSuperClass` under the source). The header of a stamped name is the loader's own rewrite (`Instantiater`) with the loader's own name rules (`topLevelName`, `genericTemplateName`), shared, not copied. The loader already reads a class's access flags from its class file without loading it (`runtimeSystem/MethodInstantiater.java:311-333`, `interfaceByClassFile`), through the loader's resources and for the opcode of a call; the registry reads headers likewise with `ClassReader`, from the jar being written and the bytecode cache's jar, which the loader's method cannot see at compile. Not a duplicate decision: the one answers an opcode, the other a join.

### The test

`StackMapJoinJUTest` exercises R-1477 twice: a class that extends `FZZ32` joining `this` with a value of `FZZ32`, defined at 69 in a fresh loader and called (the section's case), and a join of two classes of one jar begun after the joining method, through `CodeGenClassWriter`. It cites no specification. It is named by its topic. It held six comment lines, where a test file holds one (`explorations/coordinator/CLIMB-BATCH-42.md:1636`; `.claude/skills/fortress-repo/references/tests-writing.md:144`): trimmed to its class comment (below). No case of it is one that the checker judges, so no `fortress typecheck` is owed.

### My programs, the differential

Each ran under walk, compiled on the old code and compiled on the rung's; the compiled runs at `FORTRESS_THREADS=1` and `4`, each JVM writing the verifier's log (`_JAVA_OPTIONS` extended by `-Xlog:verification=info:file=<dir>/<P>-<threads>-%p.log:none`). The programs and their logs are scratch under the worktree's `tmp/rung-compiled-frames-registry-69/skeptic/`; the two that ground rows are committed under `probes/skeptic/` beside this file. Walk's copies compare by `===` where the compiled ones bind `nativeHelpers.equality.sEquiv`.

| program | what it joins or places | walk | old, compiled | rung, compiled | "Fail over" lines, old / rung |
|---|---|---|---|---|---|
| `SkJoins` (prelude) | two objects at their trait, `self` with another shape, `self` with its own class, two function expressions, a number with an object at `Any`, two numbers at `Any`, a generic object's `self` with another instance | PASS | PASS, PASS | PASS, PASS | 3 / 0 (each thread count) |
| `SkNumeralEarly` (prelude) | a place read before its turn in `<clinit>` from another place's coercion; a place in a parallel loop's body (40 iterations); coercion runs counted | PASS | PASS, PASS | PASS, PASS | 2 / 0 |
| `SkNumeralEarlyOne` (one library) | the same | | PASS, PASS | PASS, PASS | 4 / 0 |
| `SkJoinsTwo` (one library) | `SkJoins` without its two cases of numbers at `Any` (below) | | PASS, PASS | PASS, PASS | 4 / 0 |
| `SkNumberJoinsOne` (one library) | `ZZ32`, `ZZ64`, `QQ`, `RR64`, `NN32` and `ZZ` values at one join, each told by `typecase` and summed | | PASS, PASS | PASS, PASS | 5 / 0 |
| `CC64MandelbrotStored` (one library, the tree's) | the stress program of F-354 and F-537 | | PASS, PASS | PASS, PASS | 7 / 0 |
| `CC64Mandelbrot` (one library, the tree's) | | | PASS, PASS | PASS, PASS | 4 / 0 |

The rung's every run printed what the old code's printed, `totals 19046 19046 19046; sum of z.re -470.30029335429936` for the stored program among them. The old code's fall-backs are the number classes of F-521 and their prelude twins:

    $ grep -h 'Fail over' vlog-old1/SkNumberJoinsOne-1-*.log | sort | uniq -c        (old code, one library)
          1 Fail over class verification to old verifier for: fortress.FortressBuiltin$NN32
          1 Fail over class verification to old verifier for: fortress.FortressLibrary$RR64
          1 Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ
          1 Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ32
          1 Fail over class verification to old verifier for: fortress.FortressLibrary$ZZ64
    $ grep -h 'Fail over' vlog-old/*.log | sort | uniq -c                            (old code, prelude)
          2 Fail over class verification to old verifier for: fortress.CompilerBuiltin$RR64
          4 Fail over class verification to old verifier for: fortress.CompilerBuiltin$ZZ
          4 Fail over class verification to old verifier for: fortress.CompilerBuiltin$ZZ32

`SkNumeralEarly`'s component class, `javap -c -p -v` on the rung: 'major version: 69'; `<clinit>` calls `\=numeral\%init\%0` (the `Big` place, whose coercion calls `smallFive()`) before `\=numeral\%init\%1` (the `Small` place that `smallFive()` reads), so the second place is read before its turn, and the program asserts it one object and its coercion run once per place ('the small place read in the big coercion is the place's one object', 'each of the two small places runs its coercion once').

The one library's fourteen jars for the rung's side were compiled by `FORTRESS_LIBRARY=one ONE_JVM=1 explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh onelib ProjectFortress/one_library_tests OneLibraryComponents.test`: 'OK (14 tests)'.

### The reserved points, each run on the base's code and the rung's

- **A difference between the tree's source and the finished patch's state**: none at the worker's head (the `diff` above). My trim adds one, five comment lines of the test (below), which changes no class.
- **A test that fails in the tree**: none of the programs above fails on the rung; each that passes on the old code passes on the rung, at one thread and four.
- **A class that the verifier refuses at 69**: in the rung's 18 verifier logs of the runs above, 0 "Fail over" lines, and the one `VerifyError` of the rung's runs is `SkHandlersOne`'s, which the old code throws alike (NEW-F-3, below); the old code's 18 logs hold the fall-backs above.
- **Two cold compiles that differ**: `SkJoins` and `SkNumeralEarly` compiled twice, each time into a fresh copy of the prelude's caches without the programs' entries, on each code, and compared by `jarcmp_norm.py` (`explorations/perf-probes/frames-probe/REPORT.md`, "Appendix: the scripts, verbatim"):

      $ python3 -I jarcmp_norm.py cold/j-new-A cold/j-new-B x x        (the rung)
      TOTAL common jars 2, entries 34, classes 30, entries differing 0, jars differing 0
      $ python3 -I jarcmp_norm.py cold/j-old-A cold/j-old-B x x        (the old code)
      TOTAL common jars 2, entries 34, classes 30, entries differing 0, jars differing 0
      class-file versions (zipfile and struct): j-new-A {(69, 0): 30}; j-old-A {(50, 0): 30}

  The finish-up's comparison of the libraries' two cold compiles stands for the libraries (`explorations/perf-probes/frames-probe/REPORT.md:393`, `:395`: 14 jars, 3,321 entries, 0 differing; 5 jars, 583 entries, 0 differing).

### The three homes, the ledger and the sibling sites

R-1477: home 1, `StackMapJoinJUTest`. R-1531: home 1, no test of its own, the compiled tracks fail wholesale without it (F-539), as the section gives it. NEW-F-1: home 3, a row only, as the finish-up drafted it; its two runs are on this code state (`explorations/perf-probes/frames-probe/REPORT.md:397`). The open rows that cite the patch's files are as `REPORT.md` lists them (`ledger.py find --open --all --cites` for each: 1, 2, 3 and 39 rows); none is reached by the hunks. The other sites of a join's answer: none (one override); of a frame computed with ASM's loading answer, `compiler/asmbytecodeoptimizer/ByteCodeVisitor.java:68` (no caller: `grep` finds only `CodeGenMethodVisitor.java:123`'s use of its opcode names) and `compiler/environments/TopLevelEnvGen.java:131` (its phase is in no phase order, and its unit test is excluded from every suite, `build.xml:1310`, `:1353`, `:1392`).

### The report

Its five provenance lines name what they claim; I opened each cited line (`sed -n`) at its commit: the base's answer at `ManglingClassWriter.java:39-57` of `cc98657cc4`, the team's comment at `:72-73` of `a874948ac`, the specification's `literals.tex:209-214` and `changes.tex:5556-5560` (both still true under way (ii): one value, made when the class loads), `changes.tex:4660`. Three citations were off by a line or named the wrong line (`WRITTEN` at `:83`, `classFile` at `:126-145`, the private field "at `:9642`", where it is named, not declared): corrected. The counts in "The drift check's places" hold: 12 `visit` calls of the code generator and 11 of the loader read `JVM_BYTECODE_VERSION`, and the loader makes twelve `ManglingClassWriter`s. No sentence of the specification is made false: it names no class-file version, frame or verifier (`grep -rln -i 'class-file version\|stack-map\|stackmap\|verifier' Specification --include=*.tex` prints only `changes.tex`, at a past event). No whole suite is owed: the change is the code generator's and the loader's, whose rule is the rung's own tests and the four-thread atomic runs, which the finish-up ran on this state (72 of 72).

`record.md` missed three sentences that the change makes false or narrows, now added: F-347's "filled once in its static initializer by the coercion's method" (narrowed: the method fills a private field, the initializer the final one), and P-199's and P-200's "Today ..." sentences, the curator's to rewrite. Its "Revival change: none" holds: no program observes a class's version, its frames or which field a place's method writes.

### Competing declarations

`StackMapJoinJUTest` is the tree's only class of that name; `numeral$early$` is named once (`CodeGen.java:9642`), beside the place's two other generated names, and no Fortress identifier holds `$`; `recomputeFrames`, `notePending`, `forgetPending`, `clearPending` and `noteThis` have no other declaration or caller outside the two writers.

### The failure-mode question

The change turns no loud failure into a quiet value. Where a header is unknown, the answer is `java/lang/Object`, as the base's catch gave; at 69 a frame that needs more than that fails loudly at load, with `VerifyError`, where at 50 the fall-back hid it. One quiet path, read in the code, that no run shows: `stampedHeader` catches every exception (`ManglingClassWriter.java:192-194`), and the loader's `Instantiater.visitMethod` writes an extra method through the visitor it wraps where a method's one generic parameter is stamped at a tuple (`runtimeSystem/Instantiater.java:172-208`); the registry's recorder returns no method visitor there, so such a template's header is dropped and the join answers `Object`. No class of the compiled path is joined at such a stamped class's superclass rather than at an interface, so no run shows a difference; a header lost so costs precision, not correctness, unless a frame needs the class.

## The drift check

Each decision site that the diff adds or widens, of the five kinds:

- A value's representation or a boxing: none. The registry chooses no representation and no store's layout; way (ii) keeps each place's field and its type.
- A mangled name or a naming-table entry: one new generated name, the private field `numeral$early$k`, made in `NumeralCoercionSite`'s constructor (`CodeGen.java:9642`) beside the place's `numeral$coercion$k` and `numeral$init$k`, the place that already names them. The registry reads the names that the writers give and makes none.
- A dispatch arm, or the declaration a call runs: none.
- A rewrite that the class loader makes: none new. The registry runs the loader's own rewrite (`Instantiater`) over a template's header with the loader's own name rules, made `public static` and shared (`InstantiatingClassloader.java:223`, `:574`); the probe's fixed shapes for arrows, tuples and unions, which restated the loader's headers, are left out.
- A `builtinPrimitive` binding's code: none.

For F: one place answers a join, `FortressClassWriter.getCommonSuperClass` (`ManglingClassWriter.java:269-287`), and every frame-computing writer of the compiled path reaches it (the code generator's `CodeGenClassWriter`s, the native wrappers', the loader's twelve `ManglingClassWriter`s); the two writers that keep ASM's loading answer run in no compile or run (above). No class is loaded while a frame is computed: the sources are maps, `ClassReader` over bytes, `JarFile` and `ClassLoader.getSystemResourceAsStream`, a read of a resource, and `Instantiater` with `SKIP_CODE` and no loader, so `MethodInstantiater`'s `Class.forName` (`:287`), reached from code alone, is not reached. The version is one constant, `JVM_BYTECODE_VERSION` (`InstantiatingClassloader.java:78`), which every `visit` of the code generator and the loader reads; beside it, not this rung's (the clean-up pile's N2), walk's `interpreter/env/ClosureMaker.java:105` and `TopLevelEnvGen.java:133` at `V1_5`, and the native wrappers, which pass on the version of the class they wrap (`compiler/nativeInterface/FortressMethodAdapter.java:234-239`). No finding.

## The curator's three criteria

- **Could it slow the compiler or the run time needlessly?** At compile, every class of a jar has its frames computed twice, the second time at the jar's close: a second pass over each class, the cost P-200 names and needs, since a class's first frames are computed before the component's later classes are begun. A join walks the supertypes by recursion without a memo, but a class of the one library's fourteen jars has at most 128 paths to `Object` through its superclasses and interfaces, and 16,392 over all 2,246 classes (`paths.py`, a count over the jars' headers, scratch), so no search grows past that; the headers are read once each and kept (`READ`). At run, a join reads a header from a jar that stays open, where the base loaded the class, a second copy of it in the system loader (P-200). No quadratic or exponential search.
- **Is it the smallest change that does the job?** Yes for the code: each piece is one of the section's three steps, and the patch deletes the one path it leaves without a caller (ASM's loading answer). The test file was larger than its rule: trimmed.
- **Is it correct?** Yes, by the diff read against ASM's rule and the JVM's rule for a final static field's write, by the finish-up's runs on this state, and by my programs above: the same values as the old code and walk, at one thread and four, on both libraries, every class at 69 with no fall-back, and two cold compiles equal.

## Fixes

- **`b080803ada`, a correction** (`REPORT.md`, `record.md`, `probes/skeptic/`): three citations of `REPORT.md` (above); F-347, P-199 and P-200 added to `record.md`'s sentences made false; two draft rows for the gather, NEW-F-2 and NEW-F-3, from my programs (below), with their probes; and **`be901b5592`**, NEW-F-3's notes made to name what ran where. Settled by the brief's check 9 and check 7. NEW-F-2's probe ran on the old code too: 'untyped binding: RR64', 'binding at Any: RR64', 'argument at Any: RR64'.
- **`41b850df93`, "Skeptic's trim:"** (`compiler/codegen/StackMapJoinJUTest.java`): the five comments of the test's helpers and cases cut, its class comment kept, so the file holds one comment line (`explorations/coordinator/CLIMB-BATCH-42.md:1636`, "A test file that you write holds one comment line, which says what the test checks"; `.claude/skills/fortress-repo/references/tests-writing.md:144`). No code changed. Built and run after it, on the head:

      $ ant testOnly -DtestPattern=StackMapJoinJUTest
          [junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.096 sec
      BUILD SUCCESSFUL
      Total time: 29 seconds

  That build started the worktree's `caches` and `caches-one` again, empty. No whole suite is owed: the trim changes no code of the checker, walk or a shared phase.

None is contested: the worker's report argues for none of what they change.

## Defects the programs measured

Both on the base's code and on the rung's alike, so neither is rung F's; each is a draft row in `record.md` for the gather, its case waiting for the rung that fixes it (fork X18), its row carrying its probe.

- **NEW-F-2: compiled on the one library, an `if` of a `ZZ32` value and a float numeral converts the value.** `SkJoinsOne`, the one-library copy of `SkJoins`, failed on both codes, 'FAIL: J5/0:other =/= J3/0:int; a join of two numbers, the integer', where walk and the prelude pass. The probe `probes/skeptic/SkIfJoinProbe.fss`:

      $ FORTRESS_LIBRARY=one bin/fortress compile SkIfJoinProbe.fss && FORTRESS_LIBRARY=one bin/fortress run SkIfJoinProbe
      untyped binding: RR64
      binding at Any: RR64
      argument at Any: RR64
      $ bin/fortress SkIfJoinProbe.fss          (walk)
      untyped binding: ZZ32

  The text gives walk's answer: "The type of an if expression is the union of the types of the expression blocks of each clause ... The result of the if expression is the result of the expression block which is evaluated" (`Specification/basic/expressions/if.tex:66-70`); `inference.tex`'s narrowest default reads only numerals. R-1444's claim names this `RR64` as the compiled join beside an array literal's, and has 40 characters of notes left, so the case is a row of its own.
- **NEW-F-3: compiled, `throw f()` where `f`'s declared result is an exception trait fails verification.** `SkHandlersOne` died on both codes as its class loaded, at 50 too; the probe `probes/skeptic/SkThrowTraitValue.fss`:

      $ FORTRESS_LIBRARY=one bin/fortress run SkThrowTraitValue          (the rung; the old code on the one library and the rung on the prelude alike)
      Exception in thread "main" java.lang.VerifyError: Bad type on operand stack
        Location: SkThrowTraitValue.run()Lcom/sun/fortress/compiler/runtimeValues/FVoid; @7: invokespecial
        Reason: Type 'fortress/FortressLibrary$UncheckedException' (current frame, stack[2]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FValue'
      $ bin/fortress SkThrowTraitValue.fss      (walk)
      caught: odd

  A throw's subexpression need only be a subtype of `Exception` (`Specification/basic/expressions/throw.tex`, "Throw Expressions"). The stack's type there comes from the call's descriptor, not from a join, so the frames registry neither causes nor cures it.

## Where I differ from the worker

Only where corrected above: three citations, three sentences made false that `record.md` did not list, and the test's comments. The worker's decisions stand as written.
