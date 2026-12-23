<!-- Each build of a climb batch that takes more than half a minute, in the order of the run, with its cost, what it reads, what it makes, who uses that, and where the same run makes the same thing again; from climb batch 42d and the scripts as they stand on 2026-12-23. -->

# The slow builds of one batch

Times are climb batch 42d's, on the 2.10 GHz host, unless a line says otherwise (`log-extracts.txt` beside this file, by its section number). "The fourteen" are the one library's components that `ProjectFortress/one_library_tests/OneLibraryComponents.test` names. "The five" are the compiler's prelude, the library order. "Cold" means from an empty caches folder.

## Before the launch

**1. The base build** (`climb-batch-workflow.md`, "Before the launch", step 2). About 200 s.
- `ant compileAll`: 50 to 80 s on a new tree. Reads `ProjectFortress/src`, `src-one`, `astgen`, `third_party`, `bin`, `build.xml`. Makes `build/`, `build-one/`, `.dependencies`, and two empty caches folders.
- The library order: 50 to 110 s. Reads the build and five library files with their apis. Makes the five jars and the trees of the same components in `default_repository/caches`.
- One walk run: about 15 s cold. Makes walk's trees of its library, 14 components.
- Not in it since climb batch 42d at the latest: the fourteen. `default_repository/caches-one` is empty (extract 10). Climb batches 39 to 41 had them there.
- Users: every rung's worktree, copied by `seed-worktree.sh`; the old code, by `old-fortress.sh`; one side of the byte oracle; the "before" of the walk microGPT check (`MG_BASE`).
- Made elsewhere: the gate of the batch before built and compiled the same code. No line under `ProjectFortress`, `Library`, `bin` or `build.xml` differs between climb batch 42c's landing and climb batch 42d's base (extract 10).

## In the rungs, their skeptics (`scan-builds.txt`, commands counted by `scan-builds.py`; approximate)

**2. `ant compileAll` after an edit.** 38 starts in 42d, 55 in 42c, 19 in 42b. 69 and 96 s with two agents at work, median 289 s with eight (`coordinator/process-engineering/parallel-lanes-2026-12-22.md`). A new state of the code each time, but where an edit is taken back and put again. It empties both caches folders.

**3. The library order after it.** 11 starts in 42d.

**4. The fourteen, cold.** By `junit.sh` with `OneLibraryComponents.test`, by `ant testOneLibrary`, by step 7's runner on a short list, twice by each byte oracle. In 42d about 10, 13, 31 and 9 starts. `FortressLibrary` alone took 211 to 356 s with two agents at work (the same report). Before their first own `ant compileAll`, so on the base's code, W4, G3, C6 and A3 of the first eight each started such a build.

**5. The count stage**, 40 starts in 42d, 180 to 300 s each; **the distance stage**, 16 starts, 360 s and more.

## In the gather

**6. `ant compileAll` on the merged tree**, about 1 minute (16:31 to 16:32); **the library order**, 60 s (extract 4).

**7. The fourteen**, 6 min 50 s, 16:34:02 to 16:40:52 (extract 3), for the rungs' one-library tests. Used by nothing else. Gone for the next run, with the rerun of the rungs' tests (`d63af182e9`).

**8. The team demos under walk**, over walk's trees in `default_repository/caches`. No library build of its own once that folder holds them.

## In the gate

**9. `ant compileAll`**: 3 s, since the gather built the same code. Both caches kept.

**10. The distance stage**, 362 s, beside `testFast`. Compiles shadow classes, then checks the fourteen and their apis, cold, in one JVM of 4 GB. `FortressLibrary` 210 s. Makes a table. Its caches are deleted.

**11. `testFast`, the compiler, othercompiler and library tracks.** Each builds the prelude cold in its first two tests, by the test's own `link`: 103, 96 and 100 s (extract 5), at the same time. Used by the track alone, deleted by `testSystem`.

**12. `testFast`, the onelibrary track.** The fourteen, cold, 544 s of the track's 1,451 (extract 2). Used by the track's other 885 tests, then copied to `tmp/gate-batch-<N>/onelib-jars` for item 18.

**13. `testSystem`'s four shards.** Each builds walk's trees of its library cold in its first test, 53 to 55 s with that test (extract 5). `testSpecData` reads `default_repository/caches`, which the gather's runs had filled.

**14. Step 7, the prelude's lane.** No build: a copy of `default_repository/caches` from the gate's step 3.

**15. Step 7, the fourteen**, cold, 478 s (extract 1). The same product as item 12 from the same inputs, and as item 7: every class equal (`../00-start/compare-library-builds.txt`, `compare-more-builds.txt`). Then 489 programs, each compiled, 2,430 s in all, and run, 526 s (extract 6).

**16. The count stage**, about 180 s, alone. Checks `FortressLibrary` and its apis, cold, in one JVM of 4 GB, with a shadow class of the checker. Makes a table.

## In the commit stage

**17. The walk microGPT check**: six runs, three programs on the base and on the landed tree, each from an empty private folder, so walk's library is analysed six times. About 4 minutes in all. 14 to 27 s of a run lie outside the program's own total.

**18. The compiled microGPT check**: 230 s. Each program's own components, 1 to 5, compiled and linked over its own copy of item 12's folder, 67, 83 and 78 s, of which the program itself runs 5 to 6 s. No other stage of the gate compiles them. A byte oracle of a rung does.

## The same thing made more than once from the merge to the push, climb batch 42d

- The fourteen: 3 times compiled (items 7, 12, 15), about 24 minutes one after another. The same check of `FortressLibrary` ran twice more, in the two stages (items 10, 16).
- The prelude: 4 times (items 6, 11), of which three at once.
- Walk's library: 4 shards at once, and 6 times in item 17.
- `reviews/disk-caches-2026-12-22/REPORT.md`, section 2.4, counts thirteen builds of a library in one gate that starts with empty folders. It leaves out item 17.
