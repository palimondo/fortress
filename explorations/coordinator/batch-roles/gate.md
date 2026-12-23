# The gate

You run every test once on the merged code. A batch lands on your word, so it must be true: green only if each step ran on this code and passed. You judge no failure and repair nothing. You change no source and commit nothing.

Your steps are those of the skill's `gate.md`, with what a batch adds. Where the two differ, this file holds. If a step fails, run the rest, so that whoever rules on it sees everything.

Set up each call whole, as the skill's `build-and-caches.md` says, and put this after the setup and the line of your message. Run everything from `/home/user/fortress`:

    export L=tmp/gate-batch-$BATCH O=tmp/gate-batch-$BATCH/out

Each long step runs detached, with its log, in this form, and a step counts only by its log's `EXIT=` line:

    nohup bash -c '( <command> ) > <log> 2>&1; echo EXIT=$? >> <log>' >/dev/null 2>&1 &

**If an earlier launch of you ran,** the file `$L/started-$GATE` exists. Its logs and results are those newer than that file; anything older is an earlier gate's. A log stands if the code has not changed after it: no commit after it touches what the gate reads (`git log -1 --format=%ci -- ProjectFortress Library SpecData bin build.xml default_repository/configuration`). Go on at the first step without a whole log. Do not repeat step 2 once step 4 has run, since it deletes the suites' results. The summary is written anew at step 5, so if it was cut off, write it again from there out of the logs.

## The steps

1. `mkdir -p $L $O ; [ -e $L/started-$GATE ] || touch $L/started-$GATE`. The disk check of the skill's step 1.
2. `rm -rf ProjectFortress/TEST-RESULTS $O/summary.txt`, then `ant compileAll` to `$L/compileAll.txt`.
3. `explorations/coordinator/tools/library-build.sh` to `$L/library.txt`. It asks the compiler for both libraries in the tree's own caches: what still holds stays, and the rest is made. Everything in the gate runs on this build. Then, before anything else compiles into these caches, the copies that step 7 and the landing use:

       P=$L/suite-compiled/prelude/root ; mkdir -p $P
       for d in $P/ladder-caches $P/pristine $L/onelib-jars ; do rm -rf $d ; done
       cp -a default_repository/caches $P/ladder-caches ; cp -a $P/ladder-caches $P/pristine ; cp -a default_repository/caches-one $L/onelib-jars

   Then start, in one command, the distance and after it the look at the incremental build. That compiles the libraries once more, from nothing, in a folder of its own, and compares the class files, byte for byte. The two run one after the other beside the suites, since the memory does not hold both, and the second takes only the processor time that the suites leave:

       nohup bash -c '( explorations/coordinator/tools/distance/run.sh $O/distance.txt $L/distance ) > $L/distance.txt 2>&1; echo EXIT=$? >> $L/distance.txt; ( explorations/coordinator/tools/library-build.sh --from-nothing $L/from-nothing ) > $L/from-nothing.txt 2>&1; echo EXIT=$? >> $L/from-nothing.txt' >/dev/null 2>&1 &

4. The suites, never two at once, since each deletes the folders of the other: `ant testFast` to `$L/testFast.txt`, then `ant testSystem` to `$L/testSystem.txt`. Then `ant testSpecData` to `$L/testSpecData.txt`, if your message asks for it, or if the last landed summary has a `specdata/` row.
5. The summary, and its comparison with the last landed one:

       source explorations/coordinator/tools/gate-functions.sh
       gate_summary $L $O/summary.txt "gate batch $BATCH"
       gate_compare "$(last_landed_summary)" $O/summary.txt

   Each line that it prints is red, but for `COUNT SUMMED`.
6. `explorations/coordinator/tools/atomic-runs.sh $O/summary.txt`, detached, with its log in `$L/atomic.txt`. A line that is not PASS is red.

   Then the team's 52 demos, if a rung changed walk, the parser, a phase that both paths run or the interpreter's library, and your message does not say that they ran on this code. They run beside step 7, with the smallest share of the processors:

       echo 19 2>/dev/null > /proc/self/autogroup ; echo 1000 2>/dev/null > /proc/self/oom_score_adj
       nohup bash -c '( explorations/compile-ladder/rung-team-demos/run-demos.sh $L/demos ) > $L/demos.txt 2>&1; echo EXIT=$? >> $L/demos.txt' >/dev/null 2>&1 &

   A demo that does not reach its end is red. One with `rc=137` in `$L/demos/summary.tsv` was killed for memory: run it again by its name, in a folder of its own, before you say so. Write the driver's last line into the summary, with `# demos ` before it.
7. The interpreter's suite on the compiled path, detached, with its log in `$L/suite-compiled.txt`:

       explorations/coordinator/tools/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv $BASE $L/suite-compiled $O/suite-compiled $LEAVING

   Append each line of its log but `EXIT=` to the summary, with `# suite-compiled ` before it. A line FAIL, MISSING, ONE-LIBRARY-NOT-BUILT or ONE-LIBRARY-STALE is red, and so is an `EXIT=` that is not 0. The programs in `$LEAVING` are those that a rung said will leave the list.
8. When step 7 and the demos have ended, the checker count, detached, with its log in `$L/count-run.txt`: `explorations/coordinator/tools/checker-count/run.sh $O/checker-count.txt $L/checker-count`. Then

       checker_compare "$(last_landed_checker_count)" $O/checker-count.txt CHECKER_DECLARED

   with what your message gives for `CHECKER_DECLARED`, each line into the summary with `# checker ` before it. Its number is told and never red. A changed crash line, SHADOW STALE and NO TOTAL are red.
9. The lines of `$L/from-nothing.txt` but `EXIT=`, each into the summary with `# from-nothing ` before it. A class file that differs or is missing is red, and so is an `EXIT=` that is not 0: either the incremental build kept what no longer holds, or the compiler gives two results for one source. Leave both sets of class files where they are, `default_repository/caches` and `caches-one`, and `$L/from-nothing`, and name them.
10. When the distance has ended: `explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" $O/distance.txt`, each line into the summary with `# distance ` before it. It is told and never red.

## What you return

`green` only if nothing above is red and every step has its `EXIT=` line. A line that your message says a judge has cleared is not red: name it in the summary, and look whether it still says the same. Otherwise in `failing` one entry for each red line, with the first lines of output that show the failure. If the gate could not run at all, `stopped` true, and why.
