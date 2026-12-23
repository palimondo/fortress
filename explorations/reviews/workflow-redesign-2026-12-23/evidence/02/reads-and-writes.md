<!-- What each step of the gate reads, writes and deletes, with the caches folders that it touches, its threads, heaps and limits, read in the code of the runners and of build.xml at 6260266268 on 2026-12-23; the list behind the constraints of 02-the-gate.md. -->

# What each step reads, writes and deletes

`S` is `explorations/coordinator/climb-batch-workflow.js`, `B` is `build.xml`, `R` is `explorations/coordinator/tools/suite-compiled/run.sh`, `D` is the driver that `R` copies, `explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh`. `<log>` is `tmp/gate-batch-<N>`, `<out>` is `<log>/out`. PF is `ProjectFortress`. "The tree's caches" are `default_repository/caches`. The history of the caches and the ways to copy them are in 07-builds-and-caches.md.

Every ant target, `compileAll`, `testFast`, `testSystem` and `testSpecData`:
- depends on `compileAll` (B:1283, :1540, :1474), which takes 3 to 4 s with nothing changed;
- at its start deletes `PF/build/implementation.stamp` and `implementation.sources` and writes them again at its end; twice or three times it makes and deletes `PF/build/.fingerprint/` (B:438-451, :529-583, :779-805, :840-902);
- deletes `default_repository/caches`, `caches-one` and `local_repository/caches` if the sources, the build folder or a stamp differ from the last build's (B:580-582).

## Step 1, the disk (S:1331)
- Reads: `df`. Writes: `<log>/started-<label>`. Deletes, under 1 GB: `/tmp/fortress*rats`, `PF/test-tmp`, `PF/test-caches`. Stops under 500 MB.

## Step 2, the build (S:1332)
- Deletes `PF/TEST-RESULTS`. Reads `PF/src`, `src-one`, `astgen`, `third_party`, `bin`, `build.xml`. Writes `PF/build`, `PF/build-one`. Caches: as every ant target. javac's heap 768 MB, scalac's 1 GB.

## The distance stage, started at once after step 2, read at step 9 (S:1332-1334, `tools/distance/run.sh`)
- Reads: `PF/build` through `bin/fortress_classpath` with the tree's jars cut from the class path (`:95`); 8 tracked sources that it patches; the 14 library components and their apis; the last landed `distance.txt`.
- Writes: `<log>/distance/` (sources, classes, `run.txt`, `errors.tsv`), `<out>/distance.txt`.
- Caches: `<log>/distance/caches` of its own, deleted at its start and end (`:92`, `:134`). Shared with nobody.
- One JVM, `-Xmx4g`, limit 5,400 s, `FORTRESS_THREADS` from the shell (1).

## Step 3, the library order and two copies (S:1336)
- The library order only if step 2 started the caches again: five `fortress compile`, which write jars, trees and wrappers into the tree's caches.
- Copies the tree's caches whole to `<log>/suite-compiled/prelude/root/ladder-caches` and `pristine`: 102 MB each at climb batch 42d, with walk's entries of every program that the gather had run.

## Step 4a, ant testFast (S:1337, B:1283)
- Deletes `PF/test-caches` whole at its start, `PF/test-tmp` whole at its end.
- Five JVMs, four at once: compiler, library, othercompiler, misc, then onelibrary (B:1290-1324; four fixed by `threadcount`). Each 768 MB with 32 MB stacks (B:40, :150). A compiled test's run step is a process of its own, `bin/fortress run`, at 4 GB and 64 MB stacks (B:1268).
- Reads `PF/build` (onelibrary: `build-one` first), `Library/`, `PF/LibraryBuiltin/`, the test folders, not `PF/tests/`. The order of the tests is shuffled anew at each run, but for the one library's components, which come first (`FileTests.java:1280-1298`; `OneLibraryJUTest.java`, `suite`).
- Caches: `PF/test-caches/fast-<track>/`, one for each JVM, empty at the start (B:1264). Read by nobody else but the next copy.
- Writes `PF/TEST-RESULTS/fast-<track>/`, and files of the tests' own in the tree's root (`*.out`).
- `FORTRESS_THREADS=4`, `FORTRESS_LIBRARY` and `JAVA_FLAGS` pinned (B:1265-1269).

## Between the suites (S:1337)
- `cp -a PF/test-caches/fast-onelibrary <log>/onelib-jars`. Read by the compiled microGPT check of the commit stage.

## Step 4b, ant testSystem (S:1337, B:1540)
- Deletes `PF/test-caches` whole at its start, `PF/test-tmp` at its end.
- Four JVMs at once, 768 MB, 32 MB stacks, `FORTRESS_THREADS=4` pinned; `JAVA_FLAGS` and `FORTRESS_LIBRARY` are the caller's (B:1509-1537).
- Each JVM lists `PF/tests/` itself at its start and takes every fourth name (`FileTests.java:918-936`).
- Caches: `PF/test-caches/system-<i>/`, empty at the start.
- Writes `PF/TEST-RESULTS/system-<i>/`; the programs' own files in the root (`testFile.txt`, `*.out`) and, for the time of one test, `PF/tests/printing/test_output.txt` (`tests/concurrentPrinting.sh`).

## Step 4c, ant testSpecData (S:1338, B:1474)
- One JVM, 768 MB, the JVM's own stack size, and no thread count pinned: it takes the caller's, 1 in the gate.
- Caches: the tree's own `default_repository/caches`: `SpecDataJUTest` gets no folder of its own (B:1474-1497). It reads walk's library entries there and writes the 130 examples' entries, which stay (`logs.txt`, "testSpecData writes").
- Deletes `PF/test-tmp` at its end. Writes `PF/TEST-RESULTS/TEST-...SpecDataJUTest.txt`.

## Step 5, the summary and the comparison of counts (S:1340-1344, `tools/gate-functions.sh:50-111`)
- Reads all of `PF/TEST-RESULTS`, four logs of `<log>`, the machine, the shell's JDK and threads; the newest landed `summary.txt`, found by `git log`.
- Writes `<out>/summary.txt` anew. Steps 6 to 9 append to it.

## Step 6, the atomic runs (S:1345-1349, `ATOMIC_FN`)
- Reads 24 programs of `compiler_tests/` and `other_compiler_tests/`, `PF/build`, the prelude's jars.
- Caches: the tree's own: each program is compiled into `default_repository/caches` and stays there.
- One process at a time, 4 GB and 64 MB stacks from the shell's `JAVA_FLAGS`, `FORTRESS_THREADS=4`; 300 s for a compile, 120 s for a run, a run that times out taken once more.

## Step 7, the interpreter's suite compiled (S:1350-1357, `R`, `D`, `judge.py`)
- Reads: the list `compile-ladder/gate/suite-compiled.tsv`; `git diff <base> HEAD -- PF/tests` for the programs that the batch changed (R:57, :69); `PF/tests/`, `test_library/`, `Library/`; `PF/build` and `build-one`.
- Two lanes at once, one shell loop each (R:102-103, D:173-180): the prelude's and the one library's. Each program is two processes, a compile and a run, 2 GB heap, 64 MB stacks, one thread (`env.sh`), 120 s and 60 s.
- Caches: `<log>/suite-compiled/<library>/root/ladder-caches`, and `pristine` beside it, which names what may stay. The prelude's are step 3's copies; the one library's are filled here by `OneLibraryComponents.test` in one JVM of 4 GB, limit 900 s, unless `pristine` already holds `fortress.FortressLibrary.jar` (R:91-100). After each program every file whose name is not in `pristine` is deleted (D:73-79).
- Writes `<lane>/results.tsv`, `raw/`, `driver.txt`, `ladder-tmp/`; `<out>/suite-compiled/verdicts.tsv` and `list.tsv`. Stops under 500 MB of disk.
- Runs from `PF/`, so a program's own output files land there.

## Step 8, the checker count (S:1358-1362, `tools/checker-count/run.sh`)
- Reads `PF/build`, its own copy of `StaticChecker.java` with the checksum of the tracked one, `Library/FortressLibrary.fss` and its apis; the last landed `checker-count.txt`.
- Caches: `<log>/checker-count/caches` of its own, made if absent and never emptied (`:82`).
- One JVM, 4 GB, limit 900 s. Writes `<log>/checker-count/`, `<out>/checker-count.txt`. Its seconds are read from the dates of `javac.txt` and `run.txt` there (S:1946).

## The commit stage's checks (S:1936-1946)
- **Walk** (`tools/mg-run.sh`): three programs, one after another, one thread, 4 GB, each after the same program of the base build; a fresh empty caches folder for each run under `<log>/microgpt-walk/`. Reads the base build's tree, the last landed summary's lines.
- **Compiled** (`tools/mg-compiled.sh`): the three programs on the one library, one after another, one thread; each in a folder of its own under `<log>/microgpt-compiled/` with a copy of `<log>/onelib-jars`; compiles the library itself if that folder is missing.

## Shared by all: beside each source file
Every parse makes `<source>.syntaxError.log`, reads it back and deletes it, and reads and deletes `<source>.parserError.log`, both beside the source, whatever caches folder the run uses (`compiler/Parser.java:349-374`, `:379`; `useful/Useful.java:1018-1031`; `parser/Fortress.rats:167`). `tools/mg-run.sh`'s header says the same of the base build.
