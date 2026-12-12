<!-- The design of a gate step for climb batch 41 and after: microGPT's three quick checks compiled on the one library and run, report-only, beside the walk check, as a change to the gate's scripts and to the batch workflow's manual, for the coordinator to apply before the launch. Written by the planner of climb batch 41 on 2026-12-11. -->

# A step that compiles and runs microGPT's three quick checks

## Why

Climb batch 40b's review found that no stage of a batch compiles microGPT, so a record's compiled forecast is checked by none: run 1's "meets wall 7 alone" held by composition only, and run 2's "runs to its end" failed, C5 stopping at R-1436 and C4 at R-1435 (`explorations/reviews/batch-40b-review.md`, section 6, "Why the batch's acceptance did not catch it", and Part 2, process finding 1). Climb batch 41's target is the three quick checks compiled on the one library, 7 of 7, with no workaround (its record, section 2). So its gate must show that result on the landed tree, beside the walk check, every landing from now on.

The planner's composition probe ran the step's form by hand on climb batch 41's base with the four wall fixes applied (`explorations/compile-ladder/plan-41/probes/composition/notes.md`, section 2): the three programs laid out, each with a private copy of the one library's fourteen jars, each linked and run at one thread, about 2 minutes 10 seconds for the three on the 2.30 GHz host at a load of about 4 (`run3.sh` beside those notes).

## What the step does

A new tool, `explorations/coordinator/tools/mg-compiled.sh <work-dir> <label> [threads]`, built from the probe's `run3.sh` and in the form of `tools/mg-run.sh`:

1. **The one library's jars.** The tool takes the fourteen jars of the landed build from `<work-dir>/../onelib-jars` where the gate left them (below). Where that folder is missing, it compiles them itself into `<work-dir>/onelib-jars`: `FORTRESS_LIBRARY=one FORTRESS_CACHES=<that folder> bin/fortress junit ProjectFortress/one_library_tests/OneLibraryComponents.test`, about 3 minutes on a quiet machine and up to about 7.5 minutes under load (the R-1435 probe's 450 s for `FortressLibrary` at a load of 20), and says so in its output. The coordinator checks once, before the first use, that `fortress junit` writes there with `FORTRESS_CACHES` set; if it does not, the tool sets `-Dfortress.caches` as `explorations/compile-ladder/climb-batch-N/merged-tests/junit.sh` does not, by running `java $JAVA_FLAGS -Dfortress.caches=<folder> ... com.sun.fortress.Shell junit` with the class path of `bin/fortress_classpath`, under `FORTRESS_LIBRARY=one`.
2. **The three programs, one after another,** each in a fresh folder under `<work-dir>` with its own copy of the jars, since two programs' components of one name (C4's `FlatArrays`, which C5's layout also holds) would share one `bytecode_cache/FlatArrays.jar`:
   - C4: `explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si]` and `MicroGptFlatQuick.fss`, with `../apl` and `../run-c` linked to the tree's, as `explorations/compile-ladder/plan-41/probes/r1435/run-c4-quick.sh` lays them out; `fortress link MicroGptFlatQuick.fss`, then `fortress run MicroGptFlatQuick`.
   - The APL program: `explorations/apl/mg/*.fs[si]` in `x/mg`, with `x/reference` and `run-c` linked, as `plan-41/probes/apl-compiled/run.sh` lays them out, no program hack; `fortress link MicroGptAplQuick.fss`, then `fortress run MicroGptAplQuick`.
   - C5: laid out as `explorations/run-c5/fable/walk.sh` lays it out (C4's three components, C5's `AdamC4` shim, `lib/`, `src/` and `check/`); `fortress compile` of `ArrayAlgebra`, `MicroGptData` and `MicroGpt`, then `fortress link MicroGptQuick.fss` and `fortress run MicroGptQuick`.
   All with `FORTRESS_LIBRARY=one`, `FORTRESS_THREADS=<threads>` (1 by default), `JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=<folder>/tmp"`, each command under `timeout -k 10 900`. The tool removes the parser directories that the APL program's grammar leaves in its folders' `tmp/`.
3. **One line a program,** in `mg-run.sh`'s form, so that the two checks read alike and a later landing compares each program with its own last line: `rc=<run's exit> secs=<link start to run end> <program> link=<link's exit> total=<the program's own total> step2=<ms> threads=<n> load=<1-minute load at the start> jvms-beside=<n> | <host: model name, MHz, family, model, boot> | <the last landing's line for the program, and a ratio only on the same host and threads>`. The last landing's line is the newest landed gate summary's `# microgpt-compiled rc=` line for the program (`last_landed_summary` of `tools/gate-functions.sh`, as `mg-run.sh` reads its `# microgpt-walk` lines); at the first landing there is none, and the line says "no line for <program>". `SLOWER` marks twice the last time or more, as in `mg-run.sh`, and changes nothing. Where the link fails, the line gives `link=<exit>` and the first line of the checker's or the code generator's message, so a wall reads by its first error.
4. **Its last line** is `all 3: secs=S passed=K of 3`, and it exits 0 only where the three print `-- ALL PASS` and end `rc=0`. Each program's whole output stays in `<work-dir>/<program>.txt`.

Its exit holds nothing: the step is report-only, as the walk check is (`climb-batch-workflow.md`, "Commit, and the push held", step 0), and the record of each batch states what it expects of it ("The measures").

## Where it runs

**The gate, step 4,** one sentence more: after `ant testFast` ends and before `ant testSystem` starts, `cp -a ProjectFortress/test-caches/fast-onelibrary <LOG_DIR>/onelib-jars`, since `testSystem` deletes `ProjectFortress/test-caches/` when it starts (`build.xml`, the `<delete quiet="true" dir="${test.caches}"/>` of the system target), and the onelibrary track has just compiled the fourteen there with the landed build (`OneLibraryComponents.test`, its first test). About 70 MB, a second. A gate run again whole after a repair copies again; a gate that runs only the stages a test-only repair reached keeps the copy, which the unchanged build made. The gate's result names the folder.

**The commit stage, a step 0b,** after step 0's walk check has ended, never beside it, since P-30 times each walk program against its own last run and a compiled run beside it would load the host:

    wait_for <LOG_DIR>/microgpt-walk.txt        # its EXIT= line: the walk check has ended
    [ -e <LOG_DIR>/microgpt-compiled.txt ] || nohup bash -c '( explorations/coordinator/tools/mg-compiled.sh <LOG_DIR>/microgpt-compiled batch-<N> ) > <LOG_DIR>/microgpt-compiled.txt 2>&1; echo EXIT=$? >> <LOG_DIR>/microgpt-compiled.txt' >/dev/null 2>&1 &

and, where step 1 appends the walk check's verdict lines, it waits for this log's `EXIT=` too (up to 15 minutes, which it reports where they pass) and appends `grep -h "VERDICT\|^rc=\|^all 3" <LOG_DIR>/microgpt-compiled/*.txt` to the summary, each line prefixed `# microgpt-compiled `. The commit stage's result gains `microgptCompiled`, the three programs' `VERDICT` and `rc=` lines; where not all three print `ALL PASS`, the script lists `microgpt-compiled.1` among the batch's items, with the first wall of each failing program, and holds nothing. A resumed commit stage finds the log and does not start the tool again, as step 0 does for the walk check.

Why the commit stage and not the gather: the gather's tree is the merged tree before the review's corrections and the gate's repairs, and the commit stage's is the landed one, whose verdict the next landing compares with; the walk check runs there already, and the two lines then sit side by side in `summary.txt`. Why not beside the walk check: P-30's limit and each walk program's comparison with its own last run (finding 1 of climb batch 40b's review had a probe's JVM beside the walk check). The cost: about 2 to 4 minutes after the walk check on a quiet 2.30 GHz host, the more under load, inside the commit stage's wait.

## The changes, file by file

- **`explorations/coordinator/tools/mg-compiled.sh`**, new, as above; its header gives its call, its layout, its line and its exit, in `mg-run.sh`'s form.
- **`explorations/coordinator/climb-batch-workflow.js`:**
  - the gate role's step 4 (`'4. ant testFast to ' + LOG_DIR + ...`): the copy of `fast-onelibrary` between the two suites, and `onelibJars` in the gate's result;
  - `MG_COMPILED_LOG` and `MG_COMPILED_DIR` beside `MG_LOG` and `MG_DIR`;
  - the commit role: step 0b after step 0, and step 1's wait and append of the `# microgpt-compiled` lines;
  - the commit role's schema: `microgptCompiled`, a string, required;
  - after the commit stage: `if (commit && !mgPassed(commit.microgptCompiled)) mergedItems.push(...numbered('microgpt-compiled', [...]))`, beside the walk check's line, and `microgptCompiled` in `finish(...)`;
  - the resumed commit stage's text: lines `# microgpt-compiled` already in the summary are the earlier attempt's, not appended twice.
- **`explorations/coordinator/climb-batch-workflow.md`:** "Gate", step 4, the copy; "Commit, and the push held", a step 0b after step 0, with this file's why; the opening paragraph, "the quick microGPT walk check" and "the compiled check of the same three programs, report-only".
- **`explorations/coordinator/tools/workflow-scenarios.js`:** a scenario that the commit brief starts the compiled check only after the walk check's `EXIT=`, that a resumed commit stage does not start it twice, and that a failed compiled check lists `microgpt-compiled.1` and holds no push.
- **The batch record's form** (`climb-batch-workflow.md`, "Preparing a batch record"): "The measures" states the compiled check's expected verdicts only as a probe ran them without a program hack, or as a bound (climb batch 40b's review, Part 1, finding 2); "After the landing" no longer asks the coordinator for C5's compiled quick check by hand, which the step now runs.

## What it does not do

- It runs neither the full checks nor C5's check beside C4: with the four wall fixes, the full checks of C4 and the APL program stop at the compiled checker on one line each of their own (`MicroGptFlatCheck.fss:71`, `MicroGptAplCheck.fss:73`; the composition notes, section 3), which climb batch 41's rung K respells. A `full` word, as `mg-run.sh` takes, can come once they run.
- It times nothing that a decision rests on: a quick check's two step times are the JIT's warm-up (F-488), and the steady step is measured by the speed probes' 300-step drivers (`explorations/perf-probes/naive-costs/run.sh`). Its lines show a program that stops or slows by twice.
- It runs at one thread only. A four-thread line doubles its time; the record's measures name four threads where a rung changes the forking (climb batch 41's rungs T and G).
