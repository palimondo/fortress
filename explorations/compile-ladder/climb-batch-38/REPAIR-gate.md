<!-- The repair of climb batch 38's red gate: the count stage's instrumented copy of StaticChecker and its checksum refreshed to the tracked file at 1a997bf88, the distance stage's four stale anchors re-anchored, and both stages run once on the merged tree at 0 and 0, no crash. -->

# Climb batch 38: the repair of the red gate

Written on `main` above `3ad3504be`, the judge's ruling (`explorations/compile-ladder/climb-batch-38/JUDGE-gate.md`). One launch of the repair worked this stage: `tmp/repair-gate/` was absent and `git status --short` of the main tree printed nothing at the start. Every call was set up as the skill's `build-and-caches.md` gives it, from `/home/user/fortress`.

The repair edits three files of the gate's tools and no file of the original tree:

- `explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java`, the count stage's instrumented copy;
- `explorations/coordinator/tools/checker-count/run.sh`, its checksum (`:70`) and header (`:42-44`);
- `explorations/coordinator/tools/distance/add-patch.py`, four anchors (`:122-194`) and one sentence of the docstring (`:27-30`).

It also writes the judge's three items for the curator into `explorations/coordinator/PLAN.md` ("For the curator", below).

## What was done, by the ruling's steps

| step | done |
|---|---|
| 1 | The tracked `StaticChecker.java` (unchanged since `1a997bf88`: `git diff --name-only 1a997bf88 HEAD` prints only `JUDGE-gate.md`) copied over the count stage's copy, and the four instrumentation hunks put back by a script of exact text edits. The same script, run on the base's file (`git show da7e3d7eb:...`), gives a file byte-equal to the old copy (`cmp` silent), so the hunks are the old ones word for word. The try/catch wraps the overloading check's call alone; the comment and `if ( errors.isEmpty() ) errors.addAll(heldErrors);` stay after the catch, unwrapped (the copy's `:310-313`). |
| 2 | `STOCK_SHA` set to `3aa230556ec942d78e90535dd61c012d450acfa8950d0569f8ab1e047bed59ab`, read again with `sha256sum < ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`, its comment dated 2026-12-07; the header's sentence on the copies kept, and a sentence added that the `StaticChecker` copy was refreshed to the tracked file at `1a997bf88`, with the same instrumentation points. `python3 explorations/coordinator/tools/checker-count/test_run.py`: `Ran 5 tests in 0.436s`, `OK`. |
| 3 | The four anchors of `add-patch.py` re-anchored as the ruling gives them (below), and the docstring's sentence added. The check passed (below, "Deviations", 2). |
| 4 | The distance stage, then the count stage alone, each detached with `nohup` and waited for with `wait_for`; no build before them (`ProjectFortress/build/.../StaticChecker.class` 08:01:03, newer than the source's 08:00:24; the gate's `compileAll` `BUILD SUCCESSFUL`). Both compare lines are as the ruling expects (below). |
| 5 | One commit on `main`, not pushed. No FACTS entry or ledger row changes. |

## Step 1: the four hunks

    $ diff <(git show HEAD:ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java) \
           explorations/coordinator/tools/checker-count/shadow-src/com/sun/fortress/compiler/StaticChecker.java
    125a126
    >             System.err.println("@@PROBE checkApi " + api.getKey());
    126a128,136
    >             System.err.println("@@PROBE checkApi " + api.getKey() + " -> errors=" + edu.rice.cs.plt.iter.IterUtil.sizeOf(checked.errors()));
    >             if (System.getProperty("probe.dropApiErrors") != null) {
    >                 // PROBE ONLY: keep the checked ast, throw the api's errors away, so the
    >                 // pipeline runs on to the component, DESUGAR and CODEGEN. Results past
    >                 // this point are only meaningful as "what is the NEXT wall", not as a
    >                 // claim that the library is well typed.
    >                 checkedApis.add((Api)checked.ast());
    >                 continue;
    >             }
    148a159
    >             System.err.println("@@PROBE checkComponent " + component.getKey());
    290c301,309
    <             errors.addAll(new OverloadingChecker(index, env).checkOverloading());
    ---
    >             try {
    >                 errors.addAll(new OverloadingChecker(index, env).checkOverloading());
    >             } catch (Throwable probeT) {
    >                 System.err.println("@@PROBE OverloadingChecker CRASHED on " + index.ast().getName()
    >                                    + " : " + probeT);
    >                 StackTraceElement[] probeSt = probeT.getStackTrace();
    >                 for (int probeI = 0; probeI < Math.min(6, probeSt.length); probeI++)
    >                     System.err.println("@@PROBE    at " + probeSt[probeI]);
    >             }

The first three hunks are at the base copy's lines; the fourth moved from `275c286,294` to `290c301,309`, the call's place in the tracked file.

## Step 3: the four anchors

Each anchor is the tracked text at `1a997bf88`, which `shadow-patch.py` leaves alone (its three edits of `StaticChecker`, `shadow-patch.py:83-152`, touch `checkApis`, `checkComponents` and the line `ast = (Component)typeChecker.typeCheck(component_ast);`):

- the type check's errors (`add-patch.py:125-145`): the block `StaticChecker.java:253-262`, its three comment lines to `result = new TypeCheckerResult(ast, errors, typeChecker);`, kept whole, with `__mark = probeStage(__all, __unit, "typecheck", errors, __mark);` before the `result =` line. A held error is not in `errors` there, so the typecheck stage does not count it;
- the leftover-inference assertion (`:148-157`): `StaticChecker.java:277-280`, the two-line condition with `heldErrors.isEmpty()`, wrapped in the same `try`/`CATCH % "leftover"`;
- the second well-formedness check (`:160-172`): `StaticChecker.java:282-287`, with `errors.addAll(heldErrors);` kept as the first line inside `if ( ! errors.isEmpty() && !__all ) {`;
- the overloading check (`:173-194`): `StaticChecker.java:290-298`, replaced by the `try`/`CATCH % "overloading"` around the call, the tracked comment, `if ( errors.size() == __mark ) errors.addAll(heldErrors);`, the overloading `probeStage` and the `if ( ! errors.isEmpty() && !__all )` return. `probeStage` returns `errors.size()` in both modes (`add-patch.py:50`, `:55`), so `__mark` is the list's size before the check, and the condition reads "the check added nothing": without `-Dprobe.all` the list is empty there or the method returned at the well-formedness check, so it is the tracked `errors.isEmpty()` (`StaticChecker.java:293`); under `-Dprobe.all`, where the earlier stages' errors stay in the list, it is that test's only reading. A held error is so counted in the overloading stage's lines.

The check:

    $ python3 explorations/coordinator/tools/distance/shadow-patch.py ProjectFortress/src/com/sun/fortress tmp/repair-gate/shadow-src \
        && python3 explorations/coordinator/tools/distance/add-patch.py tmp/repair-gate/shadow-src
    shadow sources written to tmp/repair-gate/shadow-src
    probe.all edits written to tmp/repair-gate/shadow-src/com/sun/fortress/compiler/StaticChecker.java
    shadow tmp/repair-gate/shadow-src/com/sun/fortress/compiler/Desugarer.java
    shadow tmp/repair-gate/shadow-src/com/sun/fortress/nodes_util/NodeComparator.java

On the gate's run of the old tools, the same script stopped at the first stale anchor (`grep '^#shadow' tmp/gate-batch-38/out/distance.txt`):

    #shadow	STALE: a shadow edit no longer matches the tracked sources: AssertionError: ('anchor not unique or missing', ' errors.addAll(Lists.toJavaList(typeChecker.getErro', 0); ...

## Step 4: the two stages on the merged tree

The distance stage, `explorations/coordinator/tools/distance/run.sh tmp/repair-gate/distance.txt tmp/repair-gate/distance`, its log `tmp/repair-gate/distance-run.txt`, ended `EXIT=0`. Its rows:

    #total	0
    #crash	none
    #seconds	152	FortressLibrary 93
    #machine	nproc=4; Intel(R) Xeon(R) Processor @ 2.10GHz; 2100.000 MHz; load at start 0.02 0.27 1.28; openjdk version "25.0.4.1" 2026-08-18; FORTRESS_THREADS=1
    #shadow	every shadow edit matched the tracked sources

Every re-anchored stage printed its lines: `grep -c` of the run's `@@SC STAGE` lines finds 14 `typecheck` lines, one for each component, and 29 `overloading` lines, one for each api and component, and no `@@SC ERR` line. FortressLibrary's component, for one:

    @@SC STAGE	component FortressLibrary	typecheck	errors=0
    @@SC STAGE	component FortressLibrary	wellformed2	errors=0
    @@SC STAGE	component FortressLibrary	overloading	errors=0

    $ explorations/coordinator/tools/distance/compare.sh explorations/compile-ladder/climb-batch-37b/gate/distance.txt tmp/repair-gate/distance.txt
    DISTANCE SAME   0

Then the count stage, with no other JVM on the machine (`ps` showed none; load 1.04 0.83 1.34 at its start), `explorations/coordinator/tools/checker-count/run.sh tmp/repair-gate/checker-count.txt tmp/repair-gate/cc`, its log `tmp/repair-gate/count-run.txt`, ended `EXIT=0`. Its rows (`#api`: 14 apis, each 0):

    #total	0
    #locations	0
    #crash	none
    #cache	overloading memo off (-Dfortress.analyzer.overload.cache=false)
    #shadow	matches the tracked StaticChecker

The table has no `#seconds` row, since `run.sh` writes none; the log's two `date -u +%s` stamps around the run read `START=1796636468` and `END=1796636567`, 99 s on the machine above. The run compiled the refreshed copy into its scratch classes, ahead of `ProjectFortress/build` (`run.sh:87-88`, `:98`), so this 0 is the repaired checker's, where the gate's was the base's.

    $ checker_compare explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt tmp/repair-gate/checker-count.txt none; echo "rc=$?"
    COUNT SAME   0, declared none
    rc=0

No `SHADOW STALE` line, and no line of the tables' diff: the table is byte-equal to climb batch 37b's. The gate's run of the old copy had printed `SHADOW STALE   the instrumented StaticChecker copy no longer matches the tracked one` (`cat tmp/gate-batch-38/checker-compare.txt`). Neither total moved and no crash line appeared, so the reserved point of `coordinator/CLIMB-BATCH-38.md:717` was not reached.

## Deviations from the ruling

1. **`checker_compare` is not in `gate-functions.sh`.** The ruling's step 4 sources `explorations/coordinator/tools/gate-functions.sh` for it, but that file defines only `gate_summary`, `gate_compare` and `last_landed_summary` (`gate-functions.sh:28`, `:45`, `:59`); `checker_compare` is defined in the gate's prompt, `explorations/coordinator/climb-batch-workflow.js:1293-1312`. I transcribed it into a scratch file and checked the transcription against the workflow's text by evaluating its string lines with `node` ("transcription matches the workflow text"), then ran it as the ruling gives.
2. **The check's last line.** The ruling's step 3 expects the check to end `probe.all edits written to ...`. `add-patch.py` prints that line (`:207`) and then one `shadow ...` line for each of its two further shadows (`:230`), as it did before the repair, so the output ends with the `NodeComparator.java` line. The `probe.all` line is there and the exit status is 0.
3. **Line numbers.** `STOCK_SHA` is at `run.sh:70`, not `:68`, since the header's added sentence takes two more lines (`:42-44`).
4. **`PLAN.md` in the commit.** The ruling's step 5 names the three tool files and this report; the repair's brief adds the judge's items for the curator as entries of `PLAN.md`, in the same commit.
5. **The distance stage's time.** The ruling expected about 13 minutes; the run took 152 s on an idle machine, against 199 s at climb batch 37b's landed gate (its `#seconds` row).

## The record's slices

The repair's brief asks for the briefing extracts of the rungs that the ruling's instructions name, by letter, slug or a path a rung's commit changed. They name none: no rung's letter or slug, and the paths they name are `StaticChecker.java`, whose only edit after the base is `1a997bf88`, the review's repair (`git log --oneline da7e3d7eb..HEAD -- ProjectFortress/src/com/sun/fortress/compiler/StaticChecker.java`), and the two tool folders, which no commit after the base touched before this one. So no extract ran.

## Defects

None measured. The two stages read the merged tree at 0 and 0 with no crash.

## Decisions

1. **How the hunks were put back.** By a script of exact text edits, each matching once, checked by reproducing the old copy from the base's file byte for byte; not by `patch` with the old diff, whose fourth hunk's trailing context no longer matches the tracked file (`StaticChecker.java:291-294` stand after the call now) and would apply only with fuzz. No decision of the curator covers it; the result is the same four hunks either way.
2. **The tracked comment kept in the overloading anchor's replacement.** The ruling lists the replacement's statements; I kept the tracked two-line comment between the `try` and the held-errors test, as the type check's anchor keeps its comment, so the shadow reads as the tracked method does. It changes no statement.

## Points to report

None reached. Neither total moved, no crash line appeared, and no step was taken that cannot be undone or that acts against a decision on record.

## For FACTS

None. The two tables are the gate's to land (F-53, F-240).

## Commands

- `checker_compare`, outside a gate prompt: its definition from `explorations/coordinator/climb-batch-workflow.js:1293-1312`, written to a scratch file and sourced; the gate's step 8 defines it in its own prompt.

## Rules for the skills

- A judge's or a brief's instruction to source `gate-functions.sh` for `checker_compare` fails: the function lives only in the workflow's gate prompt (deviation 1). Either `gate-functions.sh` gains it, or instructions cite the workflow's lines.

## For the curator

The judge's three items are entries of `explorations/coordinator/PLAN.md`, "Off the path, parked", "Climb batch 38, listed for his review": judge-gate.1 (the count stage's copied checker, ways a to c, default a as taken here), judge-gate.2 (a repair round that edits what the two stages read runs them; the judge's recommendation) and judge-gate.3 (the step 9 command's pick of the last landed distance table). On judge-gate.3, the workflow's command (`climb-batch-workflow.js:1315`) picks the wrong table today, and the count stage's (`:1288-1292`) the right one:

    $ git log --name-only --pretty=format: -- 'explorations/compile-ladder/climb-batch-*/gate/distance.txt' | grep -m1 'distance.txt$'
    explorations/compile-ladder/climb-batch-10/gate/distance.txt
    $ git log --name-only --pretty=format: -- 'explorations/compile-ladder/gate-baseline/checker-count.txt' 'explorations/compile-ladder/climb-batch-*/gate/checker-count.txt' | grep -m1 'checker-count.txt$'
    explorations/compile-ladder/climb-batch-37b/gate/checker-count.txt

This repair compared both tables with climb batch 37b's by name, as the ruling gives.
