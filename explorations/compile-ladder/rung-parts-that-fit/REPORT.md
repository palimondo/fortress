<!-- What a compiled component publishes of its classes, so that no class file depends on the jars in the caches (R-1610); fortress run compares a program's parts before its first statement and refuses those that do not fit, by name (R-1748); imported components are initialized before run again (R-1797); ant compileAll empties no caches folder. What was applied, what was mended on top, the runs, the points to report, and how much the caches grow. -->

# Rung F of climb batch 46: parts that fit

The probe worked this change out: `explorations/perf-probes/facts-fields/REPORT.md`, and for its form on this tree `explorations/perf-probes/together/REPORT.md`, sections 8.8 and 8.9. This report says what landed, what differs from the probe's patch, and what I ran.

## 1. What was wrong, and what stands there now

| Before | Now |
|---|---|
| A component's class file depended on which jars lay in `bytecode_cache` when it compiled: the registry of stack-map frames opened them (R-1610). | A component publishes the headers of its types' classes, the fact `class NAME`, and what a value object holds, `fields NAME`. The code generator asks for another component's class what that component publishes, and opens no jar (`compiler/codegen/TypeClasses.java`, `runtimeSystem/ManglingClassWriter.java`, `Others`). |
| `fortress run` compared nothing. Parts that were made for another api or by another build started, and died later with a `NoSuchMethodError` (R-1748). | `runtimeSystem/ProgramParts.java` compares what lies beside the parts' code before the first statement. Parts that do not fit are refused by name, with the command that mends it. |
| The class of an imported component was initialized at its first use inside `run`, since the store gave jars another name. A program could stop for good (R-1797). | The names of the components come from `ProgramParts.classes`, and `MainWrapper` initializes them all before `run`, in the one root task. |
| For fear of all this `ant compileAll` emptied the caches folders when the implementation had changed. | It leaves them as they are. `library-build.sh` takes the names of another build's code out of the tree's two folders after it has made the libraries. |

The way is the tree's own: the facts of a component, which the numeral fold already asks for (`repository/ComponentFacts.java`), and the store, whose entries are named by what they were made from (`repository/Fingerprint.java`).

### What the specification says

- The order. `Specification/basic/components/initialization.tex:22-24`: "If a component is a compound component, all constituent components are initialized nondeterministically, but before first use." And `:15-17`: "To ensure that all objects and all variables are initialized before their use, execution of program components proceeds according to the procedure defined in this section." `Specification/basic/evaluation/environments.tex:25-27` has the top-level environment built "After initializing all top-level variables and singleton objects". So all components come before `run`, in any order among them, which also settles two components that import each other. `source-code.tex`, which the batch's record names for the order, says nothing of it (search for "initializ" and "before").
- The run of kept code. `Specification/preliminaries/overview.tex:132-134`: "Once a program is compiled, the cached code will be used during execution even if modifications have been made to the source file since the most recent compilation. If the source file is newer, the program is not recompiled before execution." This stays true: a run reads no source and compiles nothing. It compares what was compiled.
- A program that was linked keeps its parts, whatever is compiled later: `Specification/basic/components/overview.tex:49-51`, "upgrading one component does not affect any other component, even those produced by linking with the component that was upgraded. Abstractly, each component has its own copy of its constituents." The check judges a linked program by the parts that it was linked to.
- Nothing in `Specification/` says what a run does with parts that do not fit, or what a build keeps (searched: "incompatib", "compatib", "recompil", "cache", "fortress run").

No sentence of the specification is made false.

## 2. The patches as applied

`patch46.sh 5cde83ba8e` wrote `1-tests.patch` (4 files) and `2-code.patch` (24 files). Both went on with `git apply --index` and no hunk was moved. After both, `git diff 5cde83ba8e -- ProjectFortress Library default_repository/configuration` printed nothing.

### Mended on top, in a commit of its own

1. **A wrapper that is not there fits no program.** The patch judged the wrapper of an imported Java class by the note beside it alone. With the note there and the class gone, a program started and died at the call:

        started
        java.lang.NoClassDefFoundError: native/com/sun/fortress/nativeHelpers/simplePrintResult

   `library-build.sh` now removes wrappers of another build while other commands may write theirs, the class first and then the note, and a compile writes them in that order too, so this state can come about (read in the code; I made it by hand). `NativeWrappers.fits` asks for the class too. Such a program is refused with the message that was there for it, "... with a wrapper of the Java class ... that is not there now", and a compile makes both again. The cases are at the end of `ProgramPartsJUTest.wrapped`, for an `import java` and for a helper that a string names.
2. **`library-build.sh` takes a linked program's parts with its name.** It removed `bytecode_cache/P.jar` where another build had made P, and left the folder `P.parts`. No run finds these parts without the name (`bin/run_classpath`). But `StoreSweep.used` counts them, so the store would have kept that build's code of every part, some 70 MB for the one library, until somebody links P again. `test_library_build.py` has the case.
3. The comment in `.gitignore` that named the deleted target `checkCaches`.

Lines of the patch that changed: in `NativeWrappers.java` the methods `note`, `inCaches`, `made` and `fits`; in `library-build.sh` one `rm` and its comment; `ProgramPartsJUTest.wrapped`; one case of `test_library_build.py`. The piece above this one in the stack, C, touches none of these files.

## 3. The runs

**The test on the code before**, by `old-fortress.sh` on the base build:

    Expected failure: the program prints started, filled, three: an imported component is not initialized before run
    $ old-fortress.sh <base build> <folder> junit ProjectFortress/compiler_tests/NumeralPlaceFilledBeforeRun.test
    . run .../NumeralPlaceFilledBeforeRun (362ms) started
    filled
    three
    Failed to satisfy run_out_equals; expected
    Tests run: 2,  Failures: 1,  Errors: 0

The new unit tests need classes that the patch brings, so they do not compile on the old code. The probe ran them over it, `facts-fields/REPORT.md`, section 5: four of `ProgramPartsJUTest` fail because the program starts, and `testAClassFileIsTheSameWhateverJarsAreThere` is red. The wrapper's note has no old behaviour.

**My own case, on the patch without the mend:**

    Expected failure: FitWrapped without the wrapper starts: started ... NoClassDefFoundError
    1) testAWrapperOfAnotherVersionOfTheClass: FitWrapped without the wrapper starts: started java.lang.NoClassDefFoundError
    2) testAHelperThatAStringNames: FitHelper without the wrapper starts: started java.lang.NoClassDefFoundError
    Tests run: 6,  Failures: 2,  Errors: 0

**On the change.** `ant compileAll`, then both libraries by `library-build.sh`: built, twice, the second time with the mends.

| Test | Result | On the build |
|---|---|---|
| `NumeralPlaceFilledBeforeRun`, `NumeralCoercionSpawnImported`, `NumeralCoercionSpawnCompiled`, by `junit.sh` | filled, started, three; `OK (6 tests)` | both |
| `ProgramPartsJUTest`, prelude and one library | `OK (6 tests)` each | both |
| `ComponentFactsJUTest` | `OK (6 tests)` | the first |
| `ComponentStoreJUTest` | `OK (29 tests)` | the first |
| `test_library_build.py` | `problems: 0` | with the mend |

The first build differs from the second by `NativeWrappers.java` and a unit test alone.

**One build after another, nothing emptied.** Two programs were linked, or tried, on the first build. Then came the second build, whose `NativeWrappers.java` differs:

    after ant compileAll, nothing compiled:
      The parts of WithNative do not fit together, so it is not run.
        WithNative, AnyType, CompilerAlgebra and 2 more were compiled by another build of Fortress than this one.
      To compile what has changed and to link the program again:  fortress link WithNative.fss
    library-build.sh:
      49 names of another build's code taken out of .../default_repository/caches
      12 names of another build's code taken out of .../default_repository/caches-one
    then fortress run WithNative:   Could not load WithNative
    then fortress link and run:     started / result = 42;  the one library's program: 30

The whole matrix of builds back and forth is the skeptic's, by the batch's record.

**Searched, not run.** The patch changes what a run accepts and not what the compiler accepts. The gate before the launch ran every gated program on the tree of all pieces: "No program was refused as not fitting together" (`explorations/compile-ladder/plan-46/before-the-launch.md`). No suite, no comparison of class files, no count and no timing was run again.

## 4. Decisions

The probe's are in `facts-fields/REPORT.md`, section 4. Two of them the curator has heard of: the words of the message, and that the common class of two stamped classes stays `java/lang/Object`, an exception to P-200. Mine:

1. **Mend the lost wrapper in `fits`, not in the script.** Not taken: to remove the note before the class in `library-build.sh`, which leaves the same state if a compile writes its note last; and to leave it, since a compile heals it, but the change promises a refusal by name. A note says what a wrapper is, and not that it is there.
2. **Remove `P.parts` in `library-build.sh`.** Not taken: that `StoreSweep` leaves out the parts of a program without a name. That file is not this rung's, and the folder would stay.
3. **R-1748 closes with this rung,** though the batch's record did not name it. It asks for a run that says what to compile again, and `ProgramPartsJUTest.testAnotherInterface` is its case.

## 5. Points to report

1. **A program that is refused at its start and that ran before.** Reached, by design. None of the tree's gated programs is one. These are refused now, also where they would have run to their end:
   - a part that another build of the compiler made (observed, section 3; `testAnotherBuildAndAnotherLibrary`);
   - two parts that saw two texts of an api, also where only a comment differs (`testAnotherInterface`; the comment read in the code, since the store's hash of the text is compared);
   - a part whose numeral coercion has another body than the one that the program's code was made for, also where the value is the same (`testWhatTheCodeOfAPartWasKnownFor`);
   - a component that the code names and that has no code, though the program never comes to it (`testAMissingPart`);
   - a program of the other library (`testAnotherBuildAndAnotherLibrary`).

   And one that is not refused, but ends before its first statement. Where a numeral stands in an imported component at a type whose coercion raises, the exception comes before `run`. A `try` around the call printed "started", "raises", "caught" on the base build and does under walk. It now prints "raises", and the program ends with the exception (observed). In the program's own component this is decided and tested (P-176; `NumeralCoercionRaisesCompiled`), and for an imported component it was so until climb batch 44.
2. **A step that counted on empty caches.** Four, and all are mended, the last by the skeptic:
   - `ComponentStoreJUTest.testACheckWithASwitchTurnedDoesItsWork` counted the trees in the folder; the patch makes it forget them first.
   - The gate's class check reads every jar that `bytecode_cache/` names; `library-build.sh` takes the names of older code away before it.
   - The store's sweep counted on it that no linked program outlives its build: mend 2 above.
   - `seed-worktree.sh` took a base build for whole where its library jars were there. After an `ant compileAll` that changed the compiler they are there and another build's. It looks now by whose build they were made.

   I read the other scripts for it. `suite-compiled/run.sh`, `checker-count/run.sh`, `mg-compiled.sh`, `expected-failures.sh`, `count-run.sh`, `tree-check/run.sh`, `atomic-runs.sh`, `distance/run.sh`, `byte-oracle/oracle.sh` and `old-fortress.sh` ask the compiler, or start from a folder of their own.
3. **How much the two folders hold,** in MB:

   | after | `caches` | `caches-one` |
   |---|---|---|
   | the seed | 42 | 74 |
   | the first build, both libraries | 55 | 144 |
   | the unit tests, two of which run walk | 107 | 145 |
   | the second build, both libraries | 112 | 215 |
   | the tests again | 140 | 216 |

   Of the 140, walk's trees are 83. The probe measured the end at 296 MB for the one library. A gate copies the tree's two folders several times (`batch-roles/gate.md`, step 2; `expected-failures.sh`; `suite-compiled/run.sh`), and each copy holds the old generations too. `StoreSweep`, which would keep fewer, is on the list after this batch.

## 6. Defects

- R-1610, R-1748, R-1797: closed.
- R-1483 stays open and moves. The start of a run no longer reads the classes of the program's jars. A compile reads them when it keeps the code, and a run where nothing lies beside the code. Its new line is in `record.md`, with the two runs.
- No new defect stays open.

## 7. For the skills

The probe's list holds (`facts-fields/REPORT.md`, section 8, "Rules for the skills"). With it:

- `references/build-and-caches.md`, "Before you believe a result": "`fortress run` is different. It compares nothing." is false. A run refuses parts that do not fit. What stays: after a compile that failed, a run uses the last good code where that still fits.
- The same file: the row on Java, Scala and grammars in "After an edit" keeps its steps. The reason changes: the library's entries are another build's.
- `references/worktrees.md`, "Ask the base build what the old code did": "and empties the caches twice" goes.
- `references/compiler.md`, "What the code generator does": the imported component is initialized before `run` again; and the frames' registry asks what a component publishes, and lies in `runtimeSystem/ManglingClassWriter.java` since rung R.
- After `library-build.sh`, a program that an older build compiled has no name: "Could not load P". Link it.
