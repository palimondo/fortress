<!-- Climb batch 43, run 1, rung X (rung-dead-files-deleted): the skeptic's check of the deletion of 19 source files and two caches folders; head judged 6fd6388931, base a45ec22ded. -->

# Skeptic of rung X: the dead files deleted

**Verdict: approved.** The landed code is the patch on file, and it changes nothing that a program, the checker or a command can reach. One correction of the record (`e3db470c88`), no defect of the change, nothing contested. The gather must act on one item before the gate: section 5.

## 1. The landed code is the patch on file

`git diff a45ec22ded 68de004c44 | git patch-id --stable` and `git patch-id --stable < explorations/compile-ladder/plan-43/patches/X-dead-files.patch` print one id, `1c8c99435202dbf0a475caed264523ce6248515c`. The one commit after it held only `REPORT.md` and `record.md`. I read the five edited files' hunks line by line: each takes out a declaration, a call, a list entry, an ignored path or a commented block that names a deleted thing, and nothing else.

## 2. The search, on every name and not on five

`git grep -nwI <name> a45ec22ded -- ProjectFortress Library bin build.xml explorations/coordinator/tools`, for the 19 files' names, the two classes nested in `FValueHandle.java`, the two folders and their two constants. The hits outside the 19 files are those of REPORT.md, section 2: `FortressTransformer.java:70`, `MethodSizeJUTest.java:47-48`, `huge-methods.known:10` and `ProjectProperties.java:307`, `:311`, `:324`, `:329`, all deleted by the patch. Beyond the section's folders:

- No tracked file outside `explorations/` and `ProjectFortress/src` names one of the 19 files (`Common` and `OverloadingChecker` aside), and only `.gitignore`, whose lines the patch deletes, names the two folders. No file imports `codegen.Common` or `overloading.OverloadingChecker`: each import of the second is `scala_src.typechecker.OverloadingChecker`.
- No sentence of `Specification/`, `Documentation/`, `Papers/` or the skills names one, but for the live `OverloadingChecker`.
- None of the other five rungs' branches adds a line that uses one, nor edits a file that X edits (`git diff a45ec22ded...wip/<rung>`, each branch at its head of 2026-12-23 05:58 UTC).
- No tool pins an edited or deleted file: the count stage's checksum is `StaticChecker.java`'s (`explorations/coordinator/tools/checker-count/run.sh:70`).

## 3. What shows the goal met

No program can observe a right deletion, so no test is owed. I read the worker's runs in its transcript: the patch committed at 05:21:46, `ant clean && ant compileAll` started at 05:25, 'BUILD SUCCESSFUL', then `ant testOnly -DtestPattern=MethodSizeJUTest`, 'Tests run: 2, Failures: 0, Errors: 0, Skipped: 0', then the link, the run and the walk run into empty caches folders. No code changed after them.

**A stronger proof than the runs: the two builds, file by file.** The base build's `ProjectFortress/build` against the head's clean one, every file compared by its bytes:

    head 4144 base 4166
    only head []
    only base 22
    differ 6 [FortressTransformer.class, ProjectProperties.class, MethodSizeJUTest.class, implementation.sources, implementation.stamp, scalac-compileAll.args]
    build-one 36 36 0 []

The 22 are the classes of the 19 deleted sources. By `javap -c -p`, `FortressTransformer`'s instructions are the same (its line numbers moved), and `ProjectProperties` lost the two constants and the two calls that make the folders. Every other class of the implementation is the same file.

**The count and the distance.** The report says that neither ran. The diff touches `scala_src/`, where the brief asks a skeptic for the count stage when the compiled checker changed. It did not change: every class of the checker is byte for byte the base's, so the stage would run the same code twice. I did not run it.

## 4. My own programs, old code against new

`DeadFilesSkeptic`: an object with a `var` field, a getter and a method that adds in an `atomic` block, called 100 times from a parallel `for`; a compound assignment; a swap by a tuple assignment; three overloads. `DeadFilesSkepticJava`: a print through an `import java` of `simplePrintln.nativePrintln`, so that `FortressTransformer` writes a wrapper. New code: `fortress link` and `run`, and walk, each into an empty private caches folder. Old code: the same through `old-fortress.sh`.

| program | path | threads | old | new |
|---|---|---|---|---|
| `DeadFilesSkeptic` | compiled | 1 and 4 | `sum  5050 , twice  10100`; `t  42`; `a  2 , b  1`; `an integer ,  a string ,  any` | the same |
| `DeadFilesSkeptic` | walk | 1 and 4 | `sum 5050, twice 10100`; `t 42`; `a 2, b 1`; `an integer, a string, any` | the same |
| `DeadFilesSkepticJava` | compiled | 1 and 4 | `through a wrapper`; `and by the library` | the same |

The compiled path's extra spaces are R-76, on the old code too.

The jars of `DeadFilesSkeptic` and of the four library components that it links, 586 classes, are byte for byte the same when the old code links into an empty caches folder as the new code did. The 18 native wrappers are the same files. The new code's caches folders hold neither `presyntax_cache` nor `syntax_cache`; the old code's hold both.

## 5. For the gather: `ant clean` once, before the gate

REPORT.md, section 4, is right, and I checked its three parts. The worker's red run shows 'HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000' over a build that kept the old classes. The main tree's `ProjectFortress/build` holds all 22 of them today. The gate's step 2 is `ant compileAll` with no clean (`explorations/coordinator/climb-batch-workflow.js:1332`), and `MethodSizeJUTest` runs in testFast's misc track. So the gate would be red on right code.

In `/home/user/fortress`, after the last rung is applied and before any build of the merged tree: `ant clean` (11 s in the worker's tree). `find ProjectFortress/build -name 'HygienicRenamer*.class'` must then print nothing. It empties both caches folders, so the gate's library order is due after its build.

The rung could not avoid this inside its files. To keep the list's entry would fail on every clean build, by the test's second case.

## 6. The correction, `e3db470c88`

- REPORT.md, section 9, named only `build.xml` beside the Derby jars. `.classpath:19-37` and `DOT_idea/libraries/javadb.xml` name them too, so a later deletion must take those lines with it.
- REPORT.md had the rule for the skills, `ant clean` after the deletion of a source, only inside the findings. It has its own heading now.
- record.md, the map: `spec-to-implementation.md:357`, a line that the gather edits, and `:194` also name `ExclusionOracle.scala`, deleted in climb batch 39c.

The rest of both files I checked and leave as written: each file:line that they cite, the map's lines, the two FACTS lines against F-236 and F-591, and row NEW-X-1, which passes the template but for the number that the gather gives it. My own finds in the ledger ("stale class", "deleted source", "ant clean", "build folder", "class files") show no row that holds it, and no open row cites a deleted file.

## 7. The curator's three criteria

- **Slower?** No. The code that runs is the same but for two folders no longer made at each start.
- **The smallest change?** Yes: deletions only, 1,834 lines, each named by the patch. The list entry and the commented block had to go with the files that they name.
- **Correct?** Yes, by sections 2 to 4.

**The failure mode:** no loud failure becomes a quiet value. A command that names `-Dfortress.presyntax.cache` or `-Dfortress.syntax.cache` is ignored now, as it had no effect before but to place an empty folder; nothing in the tree sets either.

## 8. Points to report reached

- Each name's search: no hit beyond the patch's edits (section 2).
- The build's verdict and `MethodSizeJUTest`'s: both pass on a clean build; over an older build the test is red (section 5).
- The reserved point, a command or a tool that worked and no longer does: only in a tree built before the deletion, until `ant clean`. Reversible, and it holds no push.

## 9. Left open

- Form, the coordinator's: `explorations/coordinator/CLIMB-BATCH-44-notes.md:554` still gives rung S the two folders that this rung deleted, and `:220` says that X edits only `JavaDBRepository.java` under `repository/`, where it edits `ProjectProperties.java:304-325` too.
- Settled fixes for a later batch, the worker's: `compileAll` should drop the classes of a source that is gone (NEW-X-1), and the Derby jars can go with the lines that name them.
