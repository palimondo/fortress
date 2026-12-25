# Rung F of climb batch 46: lines for the record

## FACTS: a new entry, section "The harness and the gate", after F-589

`F-?` stands for its number, here and in the lines below.

- F-? **`fortress run` compares the parts of a program before its first statement, and refuses parts that were not made for each other.** The parts are the program's code, that of each component whose classes the parts' classes name, at any depth, and the library's root components. They fit if this build of the compiler made them all, for this run's library; if they saw one text of each api and one version of each imported Java class; if each fact that a part's code was made for (F-630) is what the other part publishes now, where it was not nothing: code that was compiled while the other component was not written yet, or did not pass its check, rests on nothing of it and fits it; if each component that the code names has code; and if each wrapper of a Java class that the code calls is there and this build's. A run that refuses exits with 1 and prints on standard error 'The parts of P do not fit together, so it is not run.', at most six lines that name what does not fit, and the command 'fortress link P.fss'. It compares what lies beside the parts' code in the store, `.fingerprint` and `.asked` (F-589), and reads no source and no jar. A part's code is the jar in which the class loader finds the component's class, and not the one to which the component's name leads by then: the JVM follows the names of the class path once, as it starts, and a compile can end between that and the judging, some 250 ms at a run under `strace` (observed; 4 of 60 runs beside a loop of compiles started with a part that did not fit, before this was so). A linked program is judged by the parts that it was linked to, so a later compile of a part does not touch it. Limits: a program can be refused that would run to its end, where an api's text differs in a comment alone, where a part's numeral coercion has another body and the same value, or where the run would never come to a missing component; code with nothing beside it, made by hand, is not judged; after a build of Fortress that failed, which has no stamp, nothing is said of builds; what a tool writes over a jar is not seen; and where the files beside a part go away while the run reads them, the program starts unjudged (the last four read in the code). The choice that a later worker would get wrong: to take the message for a fault of the caches and to empty a folder, where `fortress link` of the program is the step; if it is refused after a link, that is a defect. The judging takes 20 to 35 ms of processor time at a start on the prelude (measured by a probe, 15 runs). Source: `runtimeSystem/ProgramParts.java`, `NativeWrappers.java`, `MainWrapper.main`. Tests: `repository/ProgramPartsJUTest`, against the prelude in `testFast`'s misc track and against the one library in `OneLibraryJUTest`. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`; `perf-probes/facts-fields/REPORT.md`, "3. The check at `run`" and "4. Decisions".

## FACTS: entries that this rung makes false

Each pair of texts was looked up in FACTS.md as it stands at the rung's base, where the first stands once in its entry.

### F-100, the whole new line

- F-100 **`ant compileAll` leaves the caches folders as they are, and nothing takes what another build of the compiler made.** The folders are `default_repository/caches`, `local_repository/caches` and `default_repository/caches-one`. The build's stamp is in the name of each entry (F-589), so a compile, a link and walk find none of another build's, and after a build that changed the implementation each component is made again when it is next asked for. `fortress run` compiles nothing, and refuses a program with a part or a wrapper of another build (F-?). So an old library jar in a folder is no sign that a build failed to clean. `explorations/coordinator/tools/library-build.sh`, run after such a build, makes both libraries. Then it takes out of the tree's two folders the names of `bytecode_cache/` that lead to another build's code, each with the folder of a linked program's parts, `NAME.parts`, and the wrappers that another build made, so that a reader of the whole folder, as the gate's class check, finds this build's code alone. A program that lost its name so is not found by a run, 'Could not load NAME', until it is compiled or linked again. The older code stays in `analyzed_cache/` until the store drops it. The folders grow with the builds: one worktree held 42 and 74 MB when it was seeded, and 140 and 216 MB after two builds with both libraries and some unit tests (measured once). A folder that a compiled run has used also holds the linker's `global.map`, which git does not track; the linker writes a missing one again, as four zero bytes (`RepoState.initRepoState`). A file `implementation.stamp` in a caches folder is an older build's, and nothing reads it. `ant cleanCache` deletes the three folders. `Shell.resetRepository` empties the calling run's caches folder (`ProjectProperties.CACHES`): `CompilerJUTest`, `LibraryJUTest` and `OneLibraryJUTest` call it unless `fortress.junit.reset` is false, as `testFast` sets it, and `NightlyCompilerJUTest`'s `main` calls it always. Evidence: `build.xml`, "The caches and the implementation" (read); a program that was run after a second build, before and after `library-build.sh` (observed). Tests: `repository/ProgramPartsJUTest.testAnotherBuildAndAnotherLibrary`, `explorations/coordinator/tools/test_library_build.py`. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`, "3. The runs" and "5. Points to report".

### F-348, the whole new line

- F-348 **A compiled program initializes the class of every component that it uses before `run`, in a root task on a pool of one thread.** The root task is one task that initializes every class in turn, on a pool of one thread made for it and shut down after. The classes are the program's component class, then that of each component whose declarations its classes name, at any depth, by the names that lie beside each component's code since its compile (`ProgramParts.classes`). The program's arguments are set before it. Where a numeral's value is no JVM constant, the numeral's coercion makes it once and a static field keeps it (F-347, a numeral's one value at its place). Such a numeral at a type that names no type parameter is converted by the root task, with no transaction, in an imported component too, and the coercion's side effects come before the program's first output. A coercion that raises there ends the program before `run`, also where a `try` in `run` surrounds the numeral's place (observed for an imported component). A coercion whose body puts two calls of the program's own functions in one operator or one argument list, as `small(n) - small(m)` does, forks a task; in the root task such tasks run in place, one after another. A numeral at a type that names a type parameter is converted at its first evaluation. A top-level variable's initializer is not in the class's initializer: it runs at the variable's first use, inside the transaction of an `atomic` block that reads it first (R-1751). A component that is imported and whose declarations no class names is not initialized. The initialization of the imported components costs each start about 30 ms of processor time on the prelude and 130 to 180 ms on the one library, the median and the least of 15 runs. Source: `runtimeSystem/`, `MainWrapper.main`, `FortressExecutable.initializeInRootTask`, `ProgramParts.classes`. Tests: `compiler_tests/NumeralPlaceFilledBeforeRun`, `NumeralCoercionSpawnCompiled`. `NumeralCoercionSpawnImported` passes also where the imported component waits for its first use: its coercion's work is too short to show it. Detail: `compile-ladder/rung-parts-that-fit/REPORT.md`, "1. What was wrong, and what stands there now"; the program that stopped for good, `reviews/batch-45-review.md`, "1.2 An imported component is not initialized before `run`"; the root task, `compile-ladder/rung-numeral-leftovers/REPORT.md`, "1. What changed and why" and "10. Points to report"; the cost, `perf-probes/facts-fields/REPORT.md`, "3. The check at `run`".

### F-589

Now: `` the name of a jar holds each fact that its code took from another component (F-630). ``

Then: `` the name of a jar holds each fact that its code took from another component (F-630). Beside a jar lies `X-<hash>.jar.asked`, with the classes that the code names and the digest of each group of facts that the component publishes, which a run compares (F-?), and beside the wrapper of an imported Java class a note, `.class.fingerprint`, of the build and the version of the class that it was made for. A compile finds a component's code only while each wrapper that the code calls is there and as the note says this build's (`ComponentCode.has`). ``

Now: `` Limits: `fortress run` judges nothing and looks at no jar's content, so a program that was only compiled can meet a component that was compiled since against another api, and dies as it runs, `NoSuchMethodError` (R-1748, observed). The others are read in the code: a compile ``

Then: `` Limits, read in the code: a compile ``

Now: ``  the class headers of other components that the code generator reads for a stack-map frame are in no fingerprint (R-1610); ``

Then: nothing; the text goes.

### F-630

Now: `` all its declarations of that name, as text beside its tree ``

Then: `` all its declarations of that name, and for each trait and object the headers of its classes (`class NAME`, `compiler/codegen/TypeClasses.java`) and for a value object what its value holds (`fields NAME`), as text beside its tree ``

Now: `` and the numeral fold alone asks (F-347). ``

Then: `` and two ask: the numeral fold (F-347), and the registry of stack-map frames for the class of another component (F-521). Nothing asks for `fields NAME` yet. ``

Now: `` Limit: for a stack-map frame the code generator reads the headers of other components' classes (F-521, the frames' registry; R-1610). ``

Then: `` Limit: the headers of a type's descriptors, the `$RTTIi` classes, are not published. The frames' registry gets no answer for them, and no class file of the two libraries is another for it (observed once, by a probe). ``

### F-521 (rung R moves the file to `runtimeSystem/`, and corrects the path that the entry cites)

Now: `` the class's file (the jar being written, the bytecode cache's jar of its component, the class path), or, for a stamped name, its template's header put through the loader's `Instantiater`; a name that none holds answers `java/lang/Object`. So a component's frames depend on whether the jar of a component that it imports lies in `bytecode_cache` when it compiles (R-1610). ``

Then: `` the class's file in the jar being written, for a class of another component at a compile what that component publishes (F-630; `ManglingClassWriter.Others`), or the class's file on the class path. A name that none holds answers `java/lang/Object`, and so does a class that the loader stamps from a template and that no writer has begun: with an exact answer the verifier would load both classes of the join. So which jars lie in `bytecode_cache` changes no class file (`compiler/codegen/ComponentFactsJUTest.testAClassFileIsTheSameWhateverJarsAreThere`). ``

### F-537

Now: `` without those fixed rules (F-521, the class-file version and its registry) ``

Then: `` without those fixed rules and without the headers of the loader's stamped names (F-521, the class-file version and its registry) ``

### F-354

Now: ``  "Cold" matters for one thing: a stack-map frame names another component's class only where that component's jar is in `bytecode_cache` (R-1610), so two compiles of one source from caches in different states can differ there; where both forms were run they ran alike. ``

Then: nothing; the text goes.

Now: ``  the states of the caches, `reviews/disk-caches-2026-12-22/REPORT.md`, "3.1 The class files"; ``

Then: nothing; the text goes.

### F-404

Now: `` so a seeded worktree's first `ant` target keeps the seeded caches.** ``

Then: `` so what the seeded caches hold is still found after a seeded worktree's first `ant` target.** ``

Now: `` rebuilds the Scala and starts both `default_repository/caches` and `caches-one` again, empty; ``

Then: `` rebuilds the Scala, and gives the build another stamp, so that every entry of `default_repository/caches` and `caches-one` is made anew when it is asked for; ``

### F-340 (the section of the batch does not name it)

Now: `` In the program's own component, a place whose value is no JVM constant and whose type names no type parameter is filled before `run()`, so a coercion that raises there stops the program before `run()`; in an imported component such a place is filled at the component's first use inside `run()` (F-348, when a component's class is initialized); ``

Then: `` A place whose value is no JVM constant and whose type names no type parameter is filled before `run()`, in an imported component too (F-348, when a component's class is initialized), so a coercion that raises there stops the program before `run()`; ``

### F-347 (the section of the batch does not name it)

Now: `` The class of the program's own component is initialized in a root task before `run`, that of an imported component at its first use inside `run` (F-348). ``

Then: `` The class of each component is initialized in a root task before `run` (F-348). ``

### POSITIONS, for whoever may write there

- P-200: "one registry answers every question of two classes' common supertype" has the exception that the curator has heard of: for two classes that the class loader stamps from templates, and that no writer has begun, the answer is `java/lang/Object`, since the exact one makes each start later (`perf-probes/facts-fields/REPORT.md`, section 4).
- P-211: "the steps that still do so, which stood in for caches that could not tell a stale entry, go now that the caches can (F-100, the folders that the build deletes)". The build deletes none now.

## The gap ledger

### Closed

- R-1610: `ComponentFactsJUTest`, its `testAClassFileIsTheSameWhateverJarsAreThere`.
- R-1748: `ProgramPartsJUTest`, its `testAnotherInterface`. The batch's section does not name this row. `fortress run` says now which part was compiled for another api, and what to link again.
- R-1797: `NumeralPlaceFilledBeforeRun`.

### A changed row, its whole new line

R-1483's component scan is gone. The class files are read when a compile keeps the code.

| 1483 | the compiled path reads components' class files with the bundled ASM 9.10.1, which refuses class-file version 72: a class of version 72.65535 in a component's jar stops the listing of the classes that its code names, so ASM must be replaced before any version raise past 71 | NEGATIVE-VERIFIED | implementation gap (runtime) | silent | explorations/perf-probes/valhalla-ea/REPORT.md | Valhalla early-access probe | 'IllegalArgumentException: Unsupported class file major version 72' at `ClassReader.<init>`. The listing is `ProgramParts.namesIn` (`runtimeSystem/`): a compile makes it when it keeps the code, and a run only where no list lies beside the code. Observed on JDK 25 with a program whose classes were set to 72.65535 by hand: that message without the list, and with it the JVM's own `UnsupportedClassVersionError`. ASM 9.10.1 accepts majors up to 71 (`Opcodes.V27`, read). `MethodInstantiater` reads class files the same way (read, no run). No program fails today: nothing writes version 72. Fix: a newer ASM or the JDK's class-file API. Probe: report section 4.2. |

### New rows

None. The report's draft row on the imported component is R-1797.

## Revival change

### The change

`Specification/preliminaries/overview.tex:132-134` says that the kept code of a compiled program is used when it runs, whatever has become of its source since, and that a run compiles nothing. The specification does not say what a run does with components that were not compiled for each other. The team's `fortress run` started them, and their build emptied the caches whenever the compiler changed, "because we can't ensure that existing target code is still valid" (`build.xml`, the comment at `compileCommon`).

Now `fortress run` compares the components of a program before its first statement. It refuses them if one was made by another build of the compiler, for the other library, for another text of an api, for another version of an imported Java class or its wrapper, or for another body of a numeral coercion, or if one that the code names is missing. It says which, and names the command that mends it: `fortress link`. A program that was linked keeps its parts and is judged by those. `ant compileAll` empties no caches folder. Tests: `repository/ProgramPartsJUTest`, `compiler/codegen/ComponentFactsJUTest`.

The reason: a compile after any change gives what a compile from nothing gives, so nobody has to clean, and a run, which compiles nothing, has to tell where that compile is missing. Without the check, such a program died in the midst of its run with an error of the JVM.

### Provenance

Climb batch 46, rung F; the probe `facts-fields`; P-211; R-1610, R-1748, R-1797. Report: `explorations/compile-ladder/rung-parts-that-fit/REPORT.md`.

## For the skills

The report, section 7. With it, `references/worktrees.md`, "Finding or building a base build": that the two library jars are in `caches/` and `caches-one/` does not show that they are this build's. `library-build.sh` in the base build does. `seed-worktree.sh` refuses a base whose prelude is another build's.
