<!-- Climb batch 43, run 1, rung X (rung-dead-files-deleted): 19 source files without a caller and the two caches folders presyntax_cache and syntax_cache deleted, by the patch on file; worktree /home/user/fortress-dead-files-deleted, branch wip/rung-dead-files-deleted, base a45ec22ded. -->

# Rung X: nineteen dead files and two cache folders deleted

- problem: 19 files with no caller, and two folders made in every caches folder that no code reads: `explorations/reviews/architecture-debt-2026-12-22/phases.md:231-254`, F-591 (`explorations/coordinator/FACTS.md:329`)
- spec: none; `git grep -nwE '<the names of section 2, Common aside>' -- Specification Documentation Papers` prints nothing
- precedent: none needed; the edit is the patch on file, `explorations/compile-ladder/plan-43/patches/X-dead-files.patch:1`
- deviation: none
- historical: the 19 deleted files (section 1), and two edited ones, `ProjectFortress/src/com/sun/fortress/compiler/nativeInterface/FortressTransformer.java:66` and `ProjectFortress/src/com/sun/fortress/repository/ProjectProperties.java:304-325`. `.gitignore`, `MethodSizeJUTest.java` and `huge-methods.known` are the revival's

**The gather and the gate must read section 4 first.** Over a build made before this change, `MethodSizeJUTest` is red, though the code is right. The merged tree's build is such a build.

## 1. What changed and why

Commit `68de004c44`: 24 files, 1,834 lines deleted, none added. It is the patch on file: `git patch-id --stable` prints the same id for both. 1,814 of them are the 19 files. Under `ProjectFortress/src/com/sun/fortress/`:

- `compiler/`: `ReturnTypeChecker.java`, `codegen/Common.java`, `codegen/SParallelismAnalyzer.scala`, `desugarer/AssignmentDesugarer.scala`, `desugarer/DottedMethodRewriteVisitor.java`, `disambiguator/LocalGetterSetterEnv.java`, `nativeInterface/FortressForeignAdapter.java`
- `nativeHelpers/simplePrintArgs.java`, `nativeHelpers/simplePrintResult.java`
- `nodes_util/HasSomeExtraState.java`, `nodes_util/NodeSpanEquals.java`
- `parser_util/ArrowTypeTail.java`, `parser_util/precedence_resolver/SpanGetterVisitor.java`
- `repository/JavaDBRepository.java`
- `runtimeSystem/FValueHandle.java`, `runtimeSystem/TransactionRecord.java`
- `scala_src/linker/HygienicRenamer.scala`, `scala_src/overloading/OverloadingChecker.scala`, `scala_src/useful/KindEnvWalker.scala`

The other 20 lines: `ProjectProperties.java` no longer declares or makes `presyntax_cache` and `syntax_cache`; `.gitignore` no longer names them; the commented block that named `FortressForeignAdapter` leaves `FortressTransformer.java`; `HygienicRenamer.walk` leaves the lists of `MethodSizeJUTest.java` and `explorations/coordinator/tools/huge-methods.known`.

## 2. Each name's search on the base

`git grep -nwI <name> -- ProjectFortress Library bin build.xml explorations/coordinator/tools`, at a45ec22ded, the hits outside the 19 files:

| name | hits outside the deleted files |
|---|---|
| `ReturnTypeChecker`, `SParallelismAnalyzer`, `AssignmentDesugarer`, `DottedMethodRewriteVisitor`, `LocalGetterSetterEnv`, `simplePrintArgs`, `simplePrintResult`, `HasSomeExtraState`, `NodeSpanEquals`, `ArrowTypeTail`, `SpanGetterVisitor`, `JavaDBRepository`, `FValueHandle`, `TransactionRecord`, `KindEnvWalker` | none |
| `FortressForeignAdapter` | `FortressTransformer.java:70`, in the commented block that the patch deletes |
| `HygienicRenamer` | `MethodSizeJUTest.java:47-48` and `huge-methods.known:10`, which the patch deletes |
| `presyntax_cache`, `syntax_cache` | `ProjectProperties.java:307`, `:311`, which the patch deletes (`.gitignore`'s two lines are outside the searched folders) |
| `OverloadingChecker` | only the live class of `scala_src/typechecker/` |
| `Common` | only the live trait of `scala_src/typechecker/impls/Common.scala`, comments, licences and demo output; nothing in `compiler/codegen/`, the deleted class's package |

No hit is beyond the patch's edits. Four wider searches found none either:

- the two classes nested in `FValueHandle.java`, `LocalFValueHandle` and `FieldFValueHandle`, and the constants `PRESYNTAX_CACHE_DIR` and `SYNTAX_CACHE_DIR`;
- the generated sources, which git ignores (`grep -r` over the same folders, `build/` aside);
- every `.fss`, `.fsi`, `.sh`, `.py`, `.java` and `.scala` file under `explorations/`, and `.claude/` (`Common` and `OverloadingChecker` there by their path, `codegen/Common` and `overloading/OverloadingChecker`);
- the constant pools of the base's 4,163 built classes, for each deleted class's name with `/` or `.`: one hit outside the deleted classes, `MethodSizeJUTest`'s string for `HygienicRenamer.walk`.

The team's `.hgignore:8` names `.presyntax_cache`, an older folder with a dot; the patch leaves it.

## 3. What shows the goal met

No program can observe a deletion that is right, so the rung has no test of its own. Its proof is the build, the unit test that the section names, and the runs below, all on `68de004c44`. The byte oracle on the merged patches is the planner's (`explorations/coordinator/CLIMB-BATCH-43.md`, section 2: X changes no class file of a program or the library).

- **The build with no old class to lean on.** `ant clean && ant compileAll`: `Compiling 1859 source files`, `BUILD SUCCESSFUL`, `Total time: 1 minute 44 seconds`. Afterwards no class of a deleted source is in `ProjectFortress/build`, and none of its 4,141 classes names one.
- **`ant testOnly -DtestPattern=MethodSizeJUTest`** on that build:

      [junit] Testsuite: com.sun.fortress.tests.unit_tests.MethodSizeJUTest
      [junit] Tests run: 2, Failures: 0, Errors: 0, Skipped: 0, Time elapsed: 0.597 sec
      BUILD SUCCESSFUL

- **`python3 explorations/coordinator/tools/huge-methods.py ProjectFortress/build`**, the tool that reads `huge-methods.known`: `11 methods over 8000 bytes of bytecode`, exit 0, none unlisted.
- **One compile and run into an empty caches folder.** `FORTRESS_CACHES=<empty folder> ../bin/fortress link other_compiler_tests/atomic0.fss`, exit 0, then `../bin/fortress run atomic0`: `PASS`, exit 0. The program is a transaction's, since two of the deleted files were in `runtimeSystem/`. `link` compiled the library too.
- **The same program under walk into a second empty caches folder:** `PASS`, exit 0.
- After each, the folder holds `analyzed_cache`, `bytecode_cache`, `environment_cache`, `global.map`, `interpreter_cache`, `interpreter_parsed_cache`, `logs` and `nativewrapper_cache`, and neither deleted folder.

The timings: 4 CPUs, Intel Xeon at 2.10 GHz (family 6, model 207, 2100 MHz), booted 2026-12-23 03:30:06, the load about 12 to 18 with the batch's other agents, JDK 25; `FORTRESS_THREADS` 4 for the test and the runs. They compare with nothing.

Not run: the checker count and the distance, since the section does not ask for them and no class that remains names a deleted one; no suite, as the batch's brief says.

## 4. The build keeps the classes of deleted sources, so the merged tree's gate would be red

My first build ran `ant compileAll` over the seeded base build, as each rung's does. It ended `BUILD SUCCESSFUL` in 2 minutes 4 seconds, and all 22 classes of the 19 deleted sources were still in `ProjectFortress/build`. The unit test then failed:

    [junit] Tests run: 2, Failures: 1, Errors: 0, Skipped: 0, Time elapsed: 1.11 sec
    [junit] Testcase: testNoUnlistedMethodOverTheLimit took 0.794 sec
    [junit]     FAILED
    [junit] com.sun.fortress.scala_src.linker.HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000
    BUILD FAILED

(`ant testOnly -DtestPattern=MethodSizeJUTest`, on `68de004c44`, before `ant clean`.) The code and the patch are right. The test reads every class in the build folder, and the patch takes `HygienicRenamer.walk` off its list while the old class file stays.

**Why it stays.** Neither step of `compileAll` removes the class of a source that is gone: scalac writes into `${build}` and deletes nothing (`build.xml:808-838`), and javac's step is the same (`:840-860`).

**Why it reaches the gate.** The gather and the gate work in the main tree, `/home/user/fortress` (`explorations/coordinator/climb-batch-workflow.js:1070`), and the gate's step 2 is `ant compileAll`, with no clean (`:1332`). On 2026-12-23 that tree's `ProjectFortress/build` held all 19 files' classes. It also held `ExclusionOracle.class`, whose source went on 2026-12-09 (`1821603602`), so its build is not made afresh between batches. `MethodSizeJUTest` is in testFast's misc track.

**What to do, once, in the merged tree after rung X is applied and before the gate's step 2:** `ant clean`, then the build as the step has it. I ran that pair here, and the test passed after it. It cost 11 s, and the build after it 1 minute 44 seconds, against 2 minutes 4 seconds for the build over the old classes. `ant clean` also deletes the caches, which the gate's build deletes in any case after a source change, and the generated sources, which the build makes again; `git status` was clean afterwards. Deleting only the old classes (each of the 19 paths with `*.class` in place of its suffix) before the build should do too; I did not run that.

The same holds in any worktree seeded from a build older than this change: there `ant testOnly -DtestPattern=MethodSizeJUTest` is red until a clean build.

**The other direction, read and not run:** `${build}` is on the compile class path (`build.xml:192-194`), so a source that still used a deleted class would compile in such a tree, and fail only on a clean one. That is why section 3's proof is the clean build and not the first one.

A probe of climb batch 42 met the same leftover without a failure: `explorations/compile-ladder/plan-42/probes/r1535-audit/REPORT.md:235`.

## 5. Sentences that the change makes false

Specification: none (the grep of the `spec` line). Skills: none names a deleted file or folder.

The record, for the gather; `record.md` gives the two FACTS entries' new lines:

- `explorations/coordinator/FACTS.md:162` (F-236): twelve listed methods are now eleven.
- `explorations/coordinator/FACTS.md:329` (F-591): four folders that serve nothing are now two.
- `explorations/coordinator/map/dormant-code.md:164`, `:231`, `:232`, `:233`: rows of deleted files. `:335` names `HygienicRenamer.scala` as the linker's.
- `explorations/coordinator/map/modules-and-phases.md:97` (`overloading/`, without `OverloadingChecker`), `:99` (`linker/`, now three files), `:116`, `:189`, `:486` (`JavaDBRepository`), `:151` (`compiler/codegen/Common.java` in the cycle), `:195` and `:417` (the two folders).
- `explorations/coordinator/map/spec-to-implementation.md:156` (`HygienicRenamer.scala`), `:182` (`TransactionRecord.java`), `:214` and `:357` (`overloading/OverloadingChecker.scala`). `:262` names `rewrite/DottedMethodRewriteVisitor.java`, which was wrong before: the file was in `compiler/desugarer/`, and nothing called it.

## 6. Points to report

- **Each name's search on the base, and any hit beyond the patch's edits:** section 2; no hit beyond them.
- **The build's verdict and MethodSizeJUTest's:** a clean build passes and the test passes (section 3). Over the base's build the build passes and the test fails, on an old class file (section 4).
- **Reserved point, a command or a tool that worked and no longer does:** none found on a clean build. The commands `link`, `run` and walk, `ant compileAll`, `ant testOnly` and `huge-methods.py` ran. On a build made before the change, `MethodSizeJUTest` goes from green to red, and `huge-methods.py` reports one method not in its list (this tree's copy of the tool, reading the base build's classes: `1 not in huge-methods.known`).

## 7. Decisions

1. **A clean build is the proof, and the red run is reported.** Ways not taken: to put `HygienicRenamer.walk` back on the list, which would then fail on every clean build (`testEveryListedMethodStillOverTheLimit`); to delete the old class files by hand, which proves nothing about a use that compiles against them. Evidence: section 4.
2. **`build.xml` is not changed.** A step that removes classes without a source would settle the defect for good, but the section limits the rung to the patch's files and builds nothing beyond it. It is a row for the ledger (`record.md`, NEW-X-1), and the clean build covers this batch. Evidence: the section's "Files. Those of the patch."
3. **No checker count, distance or timing of the checker.** The section asks for none, and the deleted Scala files were in no remaining class's constant pool. Way not taken: about 35 minutes of stages that cannot move. Evidence: section 2's last search.
4. **The maps are listed, not edited.** The brief limits the rung's own files under `explorations/` to these two. Evidence: section 5.

## 8. Defects

- **The build keeps the classes of deleted sources:** home 3, a ledger row only (`record.md`, NEW-X-1), since no Fortress program can observe it.

## 9. Left over, not touched

- `ProjectFortress/third_party/javadb/` (21 tracked files) and what names it: `build.xml:83`, `:206-207`, and two IDE settings files, `.classpath:19-37` and `DOT_idea/libraries/javadb.xml`: `JavaDBRepository.java` was the last source that named Derby (`git grep -niw derby -- ProjectFortress/src bin default_repository` prints nothing now). For a later deletion.
- No remaining top-level class was used only by the deleted ones (the base's constant pools, read the other way; the same script finds `WorseEnv` when the classes that use it are taken as deleted).

**Commands** that the skill does not give: `ant clean`, for a tree whose sources lost a file (section 4).

**Rules for the skills:** after the deletion of a Java or Scala source, run `ant clean` once before `ant compileAll`, in each tree whose build is older than the deletion (section 4). `build-and-caches.md` gives only `ant compileAll` for an edit of Java or Scala ("Two layers of code"), and for a build that fails "Clear nothing by hand" ("Building").

**Questions for the curator:** none.
