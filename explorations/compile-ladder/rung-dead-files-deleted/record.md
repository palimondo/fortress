<!-- Climb batch 43, run 1, rung X (rung-dead-files-deleted): the record lines that the gather folds. The detail is in REPORT.md beside it. -->

# Record lines of rung X

## Before the gate, in the merged tree

Run `ant clean` once after rung X is applied and before the gate's `ant compileAll`. The main tree's `ProjectFortress/build` still holds the classes of the 19 deleted sources, and `MethodSizeJUTest`, in testFast's misc track, fails on the old `HygienicRenamer.class`. REPORT.md, section 4, has the run.

## New FACTS entry

Section "The harness and the gate".

- **`ant compileAll` keeps the class files of a deleted source, so after a deletion only a build that follows `ant clean` shows that the tree compiles and that a test over the built classes passes.** Limits: Java and Scala sources under `ProjectFortress/src`; measured on 19 deleted files, whose 22 classes all stayed in a build made over the base's; `ant clean` removes them, with the caches and the generated sources, which the next build makes again (1 minute 44 seconds at a load of about 12 on 4 CPUs). The choice that a later worker would get wrong: taking `BUILD SUCCESSFUL` in a seeded worktree as proof that nothing uses a deleted class, or taking a red `MethodSizeJUTest` there for a fault of the change. That such a build also accepts a source that still uses a deleted class is read in `build.xml:192-194`, and no run shows it. Its defect: R-NEW-X-1. Evidence: `ant testOnly -DtestPattern=MethodSizeJUTest` on `68de004c44`, 'HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000' over the base's build, and 'Tests run: 2, Failures: 0' after `ant clean` and `ant compileAll`. Detail: `compile-ladder/rung-dead-files-deleted/REPORT.md`, "4. The build keeps the classes of deleted sources, so the merged tree's gate would be red".

## Changed FACTS entries, each the whole new line

- F-236 **Every method of the build is within HotSpot's 8,000-byte limit but eleven listed ones.** `MethodSizeJUTest`, a test of the misc track, reads every class of `ProjectFortress/build` with `java.lang.classfile`. It fails on an unlisted method past the limit, and on a listed one gone from the build or back under it. Each entry of its list carries its size and what runs it. The eleven: `NodeReader.readNode`, the three parsers' `pCharLiteralContent$1`, `ExprDisambiguator.walk`, `Misc.checkExprMisc`, `MagicNumbers.<clinit>` and four `DirectedRoundingTestData` data methods that no suite runs. The test reads class files, not sources, so in a tree built before a source with a listed method was deleted it fails until `ant clean` (R-NEW-X-1). `WalkerJUTest` still guards `Walker` (F-231). Detail: `compile-ladder/rung-solver-speed/REPORT.md` section 8.

- F-591 **Two folders of the caches serve nothing, `environment_cache` and `optimizedbytecode_cache`, and the entry `com.sun.fortress.nativeHelpers-*.tfi` of `analyzed_cache` is written and never read.** `environment_cache` was for walk's compiled name tables: the phase that fills it, `ENVGEN`, is in no phase list, and its reader is behind the property `fortress.test.compiled.environments`, off by default (`interpreter/env/CUWrapper.java:41`). A caches folder made by an older build can also hold an empty `presyntax_cache` and `syntax_cache`, which no code names. `optimizedbytecode_cache` was for the team's bytecode optimizer (F-502), and the scripts `bin/runOpt`, `bin/debugOpt` and `bin/runOptCollect` name it. The helpers' entry holds what the last command imported: 4,837 bytes in the base build, 731,740 after one `fortress link`. The choice a later worker would get wrong: carrying these through a change of the caches, or looking for what fills them. Read in the code; in the runs at `e95e207f4e` `environment_cache` was empty, `optimizedbytecode_cache` was not made, and no traced command opened the entry to read it. Detail: `reviews/disk-caches-2026-12-22/REPORT.md`, "1. What is in the folder, who made it, and why".

## Changes to existing ledger rows

None. The rung closes no row, and no open row names a deleted file or folder.

## New ledger row

| NEW-X-1 | `ant compileAll` keeps the class files of a deleted Java or Scala source in `ProjectFortress/build`, so a test that reads every built class judges code that the tree no longer has, and passes or fails by the build's history | NEGATIVE-VERIFIED | implementation gap (tools) | silent | none | climb batch 43 rung X | no step of `compileAll` removes a class without a source (`build.xml:808-860` at `68de004c44`). There, over a build of `a45ec22ded`, the 22 classes of 19 deleted sources stayed, and `ant testOnly -DtestPattern=MethodSizeJUTest` failed: "HygienicRenamer.walk is 11599 bytes of bytecode, more than 8000". After `ant clean` and `ant compileAll` it passed. `${build}` is on the compile class path (`build.xml:192-194`), so a source that still uses a deleted class should compile too (read, not run). Workaround: `ant clean` once, then `ant compileAll`, in each tree built before the deletion |

## The territory map

These lines name a deleted file or folder; each needs the name taken out, or the row deleted where the file is its whole subject:

- `map/dormant-code.md:164`, `:231`, `:232`, `:233` (rows of deleted files), `:335` (`HygienicRenamer.scala`).
- `map/modules-and-phases.md:97`, `:99`, `:116`, `:151`, `:417`, `:486` (the name in a line that stays), `:189`, `:195` (rows of deleted things).
- `map/spec-to-implementation.md:156`, `:182`, `:214`, `:357` (the name in a line that stays). `:262` names `rewrite/DottedMethodRewriteVisitor.java`, a file that was never at that path and is gone from `compiler/desugarer/`. `:357` also names `ExclusionOracle.scala`, as `:194` does; that file went in climb batch 39c (`1821603602`), so take it out of both lines.

## Handover line

Rung X deleted 19 source files that nothing used (1,814 lines) and the caches folders `presyntax_cache` and `syntax_cache`. A tree built before it needs `ant clean` once, or `MethodSizeJUTest` fails on an old class file (R-NEW-X-1).

## Revival change

Revival change: none. No deleted file had a caller, and no program, command or library declaration could reach one, so revived Fortress does nothing differently.
