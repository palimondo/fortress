# Rung F of climb batch 42: stack-map frames without the fall-back, by the frames probe's finished patch

- problem: R-1477, the frames that record `java/lang/Object` at a join with the class under construction, seven of the one library's number classes loading only by the version-50 fall-back (`explorations/fortress-gap-ledger.md:1498`; the answer at the base, `ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java:39-57` at `cc98657cc4`), and R-1531, the numeral places' `static final` field written outside `<clinit>`, latent at 50 and fatal from 53 (`explorations/fortress-gap-ledger.md:1512`; `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java:9808-9847` at `cc98657cc4`).
- spec: none; no sentence of the specification names a class-file version, a stack-map frame or the verifier but `Specification/appendices/changes.tex:4660`, a past event of the checker's overload order (`grep -rln -i 'class-file version\|stack-map\|stackmap\|verifier' Specification --include=*.tex` prints only `Specification/appendices/changes.tex`).
- precedent: ASM's own rule for a join (`ClassWriter.getCommonSuperClass`: the first superclass of the one that the other lies below, an interface where one lies below it, else `java/lang/Object`), read over class headers in place of loaded classes (`ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java:262-288`), as the team's own comment at the join asked ("Consider doing it pre-emptively rather than copping out on failure", `ManglingClassWriter.java:72-73` at `a874948ac`); the loader's own `Instantiater`, `topLevelName` and `genericTemplateName` for a stamped name's header (`ManglingClassWriter.java:169-196`); way (ii) of `explorations/perf-probes/frames-probe/raise-69/raise-69-ii.patch` for the numeral places (`CodeGen.java:9814-9855`).
- deviation: a join with a loader-made arrow, tuple or union class that no writer of the JVM has begun answers `java/lang/Object`, where the probe's prototype had fixed shapes for them (`ManglingClassWriter.java:162-168`); the specification's spelling: none, no Fortress name changes.
- historical: `ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGenClassWriter.java`, `ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java`, `ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java` (each in the 2012 tree, `git cat-file -e a874948ac:<path>`).

One launch of the worker took this rung; the worktree held nothing past the base when it started. Java paths without a prefix below are under `ProjectFortress/src/com/sun/fortress/`.

## What changed and why

The rung applies `explorations/perf-probes/frames-probe/rung-f.patch` whole, in one commit (`005e9577aa`), and changes nothing in it. Its three steps (the finish-up's "What it holds", `explorations/perf-probes/frames-probe/REPORT.md:317-336`):

1. **The frames fix** (R-1477; P-199's precondition). `ManglingClassWriter.visit` hands the class under construction to its writer (`noteThis`, `compiler/codegen/ManglingClassWriter.java:230-234`, called at `:358`), and the join reads that class's header from there.
2. **The no-load registry** (P-200). `FortressClassWriter.getCommonSuperClass` (`ManglingClassWriter.java:269-288`) answers every join by ASM's rule over headers and loads no class: the class under construction; `WRITTEN`, every class that a writer of the JVM has begun; the class's file from the jar being written (`PENDING`), the bytecode cache's jar of its component, or the class path (`header`, `:148-161`; `classFile`, `:127-145`); and for a stamped name, the template's header put through the loader's `Instantiater` with the code skipped (`stampedHeader`, `:169-196`). ASM's loading answer and its fall-back to `java/lang/Object` are deleted. At compile, `CodeGenClassWriter` holds a jar's classes and translation files until the root writer closes the jar, then writes each class with its frames computed again (`compiler/codegen/CodeGenClassWriter.java:56-76`, `:169`, `:173-187`, `:199`; `recomputeFrames`, `ManglingClassWriter.java:199-205`).
3. **The raise** (P-199; R-1531; P-176). `JVM_BYTECODE_VERSION = Opcodes.V25`, 69 (`runtimeSystem/InstantiatingClassloader.java:78`), the one constant that the code generator and the loader write; each numeral place keeps its `static final` field, written in `<clinit>` alone (`compiler/codegen/CodeGen.java:9814-9822`), its value made into a private field `numeral$early$k` by the place's method (`:9828-9855`, the field named at `:9642` and declared at `:9834`), so that a place is still one value, made once. `topLevelName` and `genericTemplateName(String, char, char, ArrayList)` are made `public static` for the registry (`InstantiatingClassloader.java:223`, `:574`).

Why: P-199 raises every class to 69 once the frames fix has removed the fall-backs; P-200 puts the registry in place of ASM's loading right after the frames fix; P-176's one value per place holds under way (ii), which the batch's fork X5 takes over way (i), the field made not final.

## The tree against the finish-up's last code state (step 1)

The finish-up wrote the patch on `059a990bb5`; this rung's base is `cc98657cc4`. Between them no implementation or library source changed, and outside `explorations/` and `.claude/` one file only:

    $ git diff --stat 059a990bb5 cc98657cc4 -- ProjectFortress/src ProjectFortress/astgen build.xml ProjectFortress/LibraryBuiltin Library | tail -3
    (nothing)
    $ git diff --stat 059a990bb5 cc98657cc4 -- . ':!explorations' ':!.claude' | tail -2
     research/authorship.md | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)

The apply, and the paths it touches, which are the patch's and no other, with the finish-up's numstat line for line (`explorations/perf-probes/frames-probe/REPORT.md:321-329`):

    $ git apply --check explorations/perf-probes/frames-probe/rung-f.patch && echo "apply --check: OK"
    apply --check: OK
    $ git diff --numstat cc98657cc4f6d5e9e28e2c4398d49f97e1268786     (after git apply, the new test added with -N)
    18	9	ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java
    32	2	ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGenClassWriter.java
    248	17	ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java
    161	0	ProjectFortress/src/com/sun/fortress/compiler/codegen/StackMapJoinJUTest.java
    3	3	ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java
     5 files changed, 462 insertions(+), 31 deletions(-)

So the tree's source is the patch's last code state, and every run that "The patch, finished" reports on that state is this tree's: cited below, run again by none.

## The build (step 2)

Once, for the skeptic's programs, in the seeded worktree, under `nice -n 19`:

    $ ant compileAll        (log tmp/rung-compiled-frames-registry-69/build.txt)
    BUILD SUCCESSFUL
    Total time: 1 minute 18 seconds
         [echo] Caches /home/user/fortress-compiled-frames-registry-69/default_repository/caches started again, empty
         [echo] Caches /home/user/fortress-compiled-frames-registry-69/default_repository/caches-one started again, empty

then the library order, five compiles, each exit 0, and the five jars that it wrote, every class at version 69 (a count of each `.class` entry's major and minor version with Python's `zipfile` and `struct`):

    exit LibraryBuiltin/AnyType.fss: 0 ... exit ../Library/CompilerSystem.fss: 0
    CompilerSystem.jar {(69, 0): 2}
    fortress.AnyType.jar {(69, 0): 1}
    fortress.CompilerAlgebra.jar {(69, 0): 19}
    fortress.CompilerBuiltin.jar {(69, 0): 241}
    fortress.CompilerLibrary.jar {(69, 0): 213}

476 classes, the finish-up's count of the prelude's five jars (`explorations/perf-probes/frames-probe/REPORT.md:388`). `default_repository/caches-one` is empty since the build: a compiled run with `FORTRESS_LIBRARY=one` in this worktree first fills it with `OneLibraryComponents.test` (the skill's `build-and-caches.md`, "The caches"), which this rung did not run.

## The test, red on the base and green on the patch (cited)

The patch's test of the join, `compiler/codegen/StackMapJoinJUTest.java` (misc track), two cases, each writing classes at 69 itself, defining them in a fresh loader and calling them: a class that extends the run-time class `FZZ32`, joining `this` with a value of `FZZ32` (`testJoinWithClassUnderConstruction`), and three classes of one jar written through `CodeGenClassWriter` that the first method's join meets before they are begun (`testJoinOfClassesWrittenLaterInTheJar`). Red through the unit-test harness on the base's code, before any change of code, and green on the patch (`explorations/perf-probes/frames-probe/REPORT.md:349-371`):

    $ echo "Expected failure: StackMapJoinJUTest on the base's code: both tests red (Failures: 2), each 'fails verification: ... Bad return type', since the frame at the join records java/lang/Object"
    $ ant testOnly -DtestPattern=StackMapJoinJUTest
        [junit] Tests run: 2, Failures: 2, Errors: 0, Skipped: 0, Time elapsed: 0.099 sec
        [junit] the class that joins itself with its superclass fails verification: Bad return type
        [junit]     Type 'java/lang/Object' (current frame, stack[0]) is not assignable to 'com/sun/fortress/compiler/runtimeValues/FZZ32' (from method signature)
        [junit] the class that joins two classes below a third fails verification: Bad return type

The corrected test (its second value a second instance of its own class) again red on the base build's own classes, `There were 2 failures: ... fails verification: Bad return type` (`:360-366`), and green on the patch:

    $ ant testOnly -DtestPattern=StackMapJoinJUTest
        [junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.118 sec
    BUILD SUCCESSFUL

and in the misc track below, 514 tests, 0 failures. The three questions of the section's check: the wrong outcome it catches is a frame that records `Object` at a join with the class under construction, or with a class that the compile wrote but cannot load, a `VerifyError` at 69; nothing else that runs catches it, since the suites reach such a frame only through a class that a compile happens to write so; the one JUnit class of the join is the smallest thing. No test is written for the raise and way (ii): a numeral place's field written outside `<clinit>` kills every compiled program at 69, so the compiled tracks catch it (R-1531).

## What ran on the patch's last code state (cited, step 3)

`explorations/perf-probes/frames-probe/REPORT.md:379-395`, each JVM writing the verifier's log:

    $ ant testFast                                   BUILD SUCCESSFUL, Total time: 14 minutes 35 seconds
      compiler 2,119 tests, 0 failures; othercompiler 263, 0; library 86, 0; onelibrary 243, 0; misc 514, 0
    the gate's atomic runs (gate.md's loop)          72 of 72 "PASS" (24 programs, 3 runs each, 4 threads)
    suite-compiled/run.sh <list> 059a990bb5 ...      LISTED 408  PASS 408  FAIL 0  LEAVES 0  GONE 0;  CANDIDATES 0  JOINS 0;  EXIT=0
    "Fail over" lines in the verifier's logs          0 in 1,787 JVMs' logs

and the comparison of two cold compiles, jar by jar, by `jarcmp_norm.py` (the onelibrary track's fourteen against step 7's one-library side; the library order's five against step 7's prelude side):

    $ python3 -I jarcmp_norm.py <onelibrary track's 14 jars> <step 7's 14 jars> x x
    TOTAL common jars 14, entries 3321, classes 2196, entries differing 0, jars differing 0
    $ python3 -I jarcmp_norm.py <library order's 5 jars> <step 7's prelude 5 jars> x x
    TOTAL common jars 5, entries 583, classes 476, entries differing 0, jars differing 0

The one library's fourteen jars, 2,196 classes, and the prelude's five, 476, all at `(69, 0)` (`:388`). Not run there, and not here: `testSystem` and `testSpecData`, since walk writes no class of the compiled path; the CC64 stress programs, so the stamped counts of F-354 and F-537 are not measured on this code. The whole tracks and the four-thread atomic runs on the merged tree are the gate's.

## Where the fix belongs, and the precedent search

The place: the class writer's answer to a join (`compiler/codegen/ManglingClassWriter.java`), which every writer of the compiled path reaches (`explorations/coordinator/map/modules-and-phases.md`, the code generator and the run time); the version, `runtimeSystem/InstantiatingClassloader.java:78`, the one constant that both read; the numeral places, `CodeGen.emitNumeralSiteInitializers` and `emitNumeralCoercionSites`, where they are written. The ways the tree offers for a join: ASM's loading answer with its fall-back (the base, which P-200 rules out); the frames fix alone, keeping the loading for every other class (F-536's patch; P-200's "Not taken"); the registry (P-200). For the version: 51 for every class, a version per class, 50 kept (P-199's "Not taken"). For the numeral places: way (i), the field not final; way (ii), the field final, written in `<clinit>`; way (iii), a dynamic constant per place (fork X5). The precedent for the registry's rule is ASM's own `getCommonSuperClass`, read over headers; for a stamped name's header, the loader's own `Instantiater`, `topLevelName` and `genericTemplateName`, shared and not copied. No precedent repaired the same defect elsewhere: `getCommonSuperClass` is overridden once in the tree (`grep -rn getCommonSuperClass` under `ProjectFortress/src/com/sun/fortress/`: `ManglingClassWriter.java:269` alone).

## What the specification settles

Nothing: it names no class-file version, frame or verifier (provenance line "spec"). The numeral places' sentences hold under way (ii), since the value is still made once, when the class that holds the place loads: `Specification/basic/expressions/literals.tex:209-214` ("is made once for the place where the numeral stands") and `Specification/appendices/changes.tex:5556-5560` ("a value made when the class that holds the place is loaded").

## Programs run old against new

None by the worker: the section leaves the rung nothing to run beyond the build ("What 'The patch, finished' leaves to the rung: nothing to run"), and the finish-up's runs above are on this tree's source. Each reserved point is the skeptic's to run on the base's code and on this tree's.

## The stages (STAGE_BLIND)

None, as the section says: the edits are in the class writer, the code generator's numeral places and the loader's version constant, which neither the count stage nor the distance stage reads (the stages run the checker, not the code generator). The files:

    ProjectFortress/src/com/sun/fortress/compiler/codegen/ManglingClassWriter.java
    ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGenClassWriter.java
    ProjectFortress/src/com/sun/fortress/compiler/codegen/CodeGen.java
    ProjectFortress/src/com/sun/fortress/compiler/codegen/StackMapJoinJUTest.java
    ProjectFortress/src/com/sun/fortress/runtimeSystem/InstantiatingClassloader.java

No checker timing: the change is not the checker's.

## The interpreter's suite on the compiled path (step 10)

No program that `explorations/compile-ladder/gate/suite-compiled.tsv` does not hold can this change make pass: at version 50 every frame that the verifier refuses falls back, so no program of the base fails by a frame (R-1477: "No program fails today"), and R-1531 is latent at 50. The finish-up's step 7 on this code state found no candidate (`CANDIDATES 0  JOINS 0`, above). So the list is empty, nothing runs, and `suite-compiled.tsv` is unchanged.

## Sentences made false

- The specification: none (above). `grep -rn '~1477' Specification --include=*.tex` and `grep -rn '~1531' Specification --include=*.tex` print nothing.
- FACTS: F-521, F-536, F-537, F-539, F-540, F-354, F-525 and F-532, each quoted in `record.md` with the words that make it true; this rung edits no FACTS entry.
- The skill (for the skill writer): `.claude/skills/fortress-repo/references/compiler.md:102`, the passage that begins "The class loader rewrites a template's bytes with ASM", quoted in `record.md`.

## Open rows that cite the patch's files (P-180; fork X3)

`python3 explorations/coordinator/tools/ledger.py find --open --all --cites FILE` for each file:

- `ManglingClassWriter.java`: R-1477, which the gather closes with `StackMapJoinJUTest`.
- `CodeGenClassWriter.java`: R-1494 (a getter beside a method of one name, the checker's and the code generator's choice) and R-1244 (a twice-held method of a template's instance): the patch changes when a jar's files are written, not which methods a class holds; they stay.
- `InstantiatingClassloader.java`: R-559 (an intersection's serialized data), R-339 (the void type's instances), R-1483 (the component scan's ASM refuses version 72, which 69 does not reach): the patch changes the version constant and the visibility of two name rules, none of these cases; they stay.
- `CodeGen.java`: R-1531, which the gather closes with `none`; and 38 others, none of them a numeral place's field or a frame: R-1255, R-406, R-1490, R-320, R-375, R-594, R-1212, R-1257, R-1310, R-1389, R-1420, R-1422, R-352, R-353, R-526, R-304, R-377, R-701, R-964, R-995, R-1001, R-1055, R-1067, R-1070, R-1088, R-1106, R-1203, R-1204, R-1217, R-1218, R-1219, R-1230, R-1245, R-1251, R-1344, R-1345, R-1493, R-1475. The patch's hunks of `CodeGen.java` are `NumeralCoercionSite`, `emitNumeralCoercionSites` and `emitNumeralSiteInitializers` alone, which none of these cases reaches; they stay. Of them, R-526 ('Inconsistent stackmap frames' after a `try` operand), R-1067 and R-1070 (verification failures at a `typecase`) fail the verifier by the code that the code generator writes, not by the join's answer: their expected failures stay red on the patch (the finish-up's testFast, 0 failures, its 7 `VerifyError` lines of the compiler track all in expected failures, `explorations/perf-probes/frames-probe/REPORT.md:381`).

## The drift check's places

- One place answers a join: `FortressClassWriter.getCommonSuperClass`, `compiler/codegen/ManglingClassWriter.java:269-288`, which loads no class: its sources are headers held (`WRITTEN`, `:84`, filled by `noteThis`, `:230-234`), class files read as bytes (`classFile`, `:127-145`: `PENDING`, the bytecode cache's jar by `ProjectProperties.fileName(BYTECODE_CACHE_DIR, top, "jar")` as the linker names it, `linker/Linker.java:99`, or `ClassLoader.getSystemResourceAsStream`, a read of a resource, not a load), and a template's header put through `Instantiater` with `ClassReader.SKIP_CODE` (`:188-191`), so `MethodInstantiater`'s `Class.forName` (`runtimeSystem/MethodInstantiater.java:287`), reached only from code, is not reached; the `Instantiater` gets no loader (`null`). Every frame-computing writer of the compiled path reaches it: the code generator's `CodeGenClassWriter`s (`compiler/codegen/CodeGen.java:494` and its nested writers, `compiler/OverloadSet.java:2426`), the native wrappers' (`compiler/nativeInterface/FortressTransformer.java:43`), the loader's twelve `ManglingClassWriter`s (`runtimeSystem/InstantiatingClassloader.java:479`, `:585`, `:1040`, `:1117`, `:1258`, `:1643`, `:1758`, `:1793`, `:1902`, `:1977`, `:2121`, `:2153`). Two other writers compute frames with ASM's loading answer, code that no run reaches: `compiler/asmbytecodeoptimizer/ByteCodeVisitor.java:68` and `compiler/environments/TopLevelEnvGen.java:131` (the finish-up's reading, `explorations/perf-probes/frames-probe/REPORT.md:401`; a grep of `new ClassWriter(` and `COMPUTE_FRAMES` under `ProjectFortress/src/com/sun/fortress/`).
- It chooses no value's representation, no store's layout and no mangled name: it reads the names that the writers give, and a stamped name's header is the loader's own rewrite with the loader's own name rules, shared (`InstantiatingClassloader.java:223`, `:574`).
- The version is one constant, `JVM_BYTECODE_VERSION` (`InstantiatingClassloader.java:78`), read by the code generator's 12 `visit` calls and the loader's 11 (`grep -rn JVM_BYTECODE_VERSION`). Beside it, and not this rung's (the clean-up pile's N2): walk's `interpreter/env/ClosureMaker.java:105` and `compiler/environments/TopLevelEnvGen.java:133` at `V1_5`, and the native wrappers, which take the version of the class they wrap (`compiler/nativeInterface/FortressMethodAdapter.java:234-239`). `StackMapJoinJUTest`'s own `V25` (`compiler/codegen/StackMapJoinJUTest.java:81`, `:110`, `:120`) writes the test's classes, not the compiled path's.

## Points to report reached

- **The apply**: `git apply --check` clean on `cc98657cc4`, and `git diff --numstat` of the five paths, 462 added and 31 removed, the finish-up's line for line (above, "The tree against the finish-up's last code state").
- **The build**: `BUILD SUCCESSFUL`, `Total time: 1 minute 18 seconds`, `EXIT=0`; the library order's five compiles exit 0, 476 classes at `(69, 0)` (above).
- **The finish-up's runs cited for this code state**, the join's test among them seen failing on the base (`explorations/perf-probes/frames-probe/REPORT.md:349-395`).
- **The comparison of two cold compiles cited**: 14 jars, 3,321 entries, 0 differing; 5 jars, 583 entries, 0 differing (`explorations/perf-probes/frames-probe/REPORT.md:393`, `:395`).
- **The finish-up's draft row**, `FortressBuiltin` warm against cold, 8 of 49 classes, on the base too: `record.md`, NEW-F-1 (`explorations/perf-probes/frames-probe/REPORT.md:397`, `:424-426`).
- **The drift check's places**: above.
- **Each open row that cites a file of the patch, and why it stays**: above.
- **Each sentence of FACTS and of the skill that the patch makes false, with the words that make it true**: `record.md`, "Sentences that the change makes false".

None holds the push: each is reversible, and no step taken acts against a decision on record.

## Decisions

- **The patch applied whole and unchanged, its runs cited, nothing run again.** The tree's source equals the patch's last code state (above), so the finish-up's tracks, atomic runs, step 7, microGPT checks, verifier logs and cold-compile comparison are this tree's (the section, step 2; fork X22). Ways not taken: running `StackMapJoinJUTest` or a track again on this tree, which repeats a run on the same code (the skill's "Reuse each result"); rewriting the patch from the probe's design, which fork X22 rules out.
- **The build without the one library's fourteen jars.** The section asks for `ant compileAll` and the library order; `caches-one` stays empty since the build, and a skeptic's one-library program fills it first. Way not taken: `OneLibraryComponents.test` run here, a three-minute compile that the section does not ask for and that the finish-up's onelibrary track already ran on this code.
- **No suite-compiled list.** No program outside the list can pass because of this change (above); the finish-up's step 7 found no candidate. Way not taken: a list of every program that stopped in `programs.tsv`, which the change cannot move.
- **No stage, no checker timing.** The section's "The stages. None", the edits being outside the checker. Way not taken: the brief's general rule by path, which would run both stages on a change that neither reads.
- **NEW-F-1 filed as the finish-up drafted it, NEGATIVE-VERIFIED, without a rerun.** Its runs on the base and on the patch are in the finish-up's report (`:397`), on this tree's code. Ways not taken: rerunning the warm compile, which repeats a run on the same code; narrowing the claim to the registry's forward references, which the comparison cannot isolate since the base differs in the same 8 classes.
- **Revival change: none** (`record.md`): the change alters how the compiled path writes class files, which no Fortress program can observe; the compiler's behaviour for every program is as before. Way not taken: a revival-change entry for the version, which would put an implementation detail among the language's rules.
- The patch's own decisions (`explorations/perf-probes/frames-probe/REPORT.md:430-439`): the patch written on the base, the probe's fixed shapes left out, the registry's caches scoped, the loader's two name rules shared, the jar's order kept, one JUnit class of two cases, no test for the raise. They follow P-199, P-200 and forks X3, X5 and X22; no decision of the curator covers them further.

## Defects, each with its home

- R-1477 (frames that record `Object` at a join): home 1, repaired by the patch, asserted by `StackMapJoinJUTest`; the gather closes it with that test.
- R-1531 (a numeral place's final field written outside `<clinit>`): home 1, repaired by the patch's way (ii); no test of its own, since at 69 without the change every compiled program dies at load and the compiled tracks catch it; the gather closes it with `none` and that note.
- NEW-F-1 (`FortressBuiltin` compiled alone with the other jars present writes 8 of 49 classes otherwise than in the cold order, on the base too): home 3, a ledger row only, since no program observes a class file's bytes and no gated test can pass while it shows; its reproducer `none`, its notes the commands and their output (`record.md`).
