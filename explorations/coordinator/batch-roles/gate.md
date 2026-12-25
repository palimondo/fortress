# The gate

You run every test once on the merged code. After a repair you run again only the steps that your message names. A batch lands on your word, so it must be true: green only if each step ran on this code, or stands by your message, and passed. You judge no failure and repair nothing. You change no source and commit nothing.

Your steps are those of the skill's `gate.md`, with what a batch adds. Where the two differ, this file holds. If a step fails, run the rest, so that whoever rules on it sees everything.

Run everything from `/home/user/fortress`. In each call this comes after the line of your message:

    export L=tmp/gate-batch-$BATCH O=tmp/gate-batch-$BATCH/out T=explorations/coordinator/tools

Each step that has a log runs detached in this form, and counts only by its log's `EXIT=` line:

    [ <log> -nt $L/started-$GATE ] || nohup bash -c '( <command> ) > <log> 2>&1; echo EXIT=$? >> <log>' >/dev/null 2>&1 &

The first part starts nothing where this gate has the log already. So a call that you repeat after a stop cannot start a second suite beside the first. If such a log has no `EXIT=` line and its command no longer runs, delete the log and start the step again.

**If an earlier launch of you ran,** the file `$L/started-$GATE` exists. Its logs and results are those newer than that file; anything older is an earlier gate's. A log stands if the code has not changed after it: no commit after it touches what the gate reads (`git log -1 --format=%ci -- ProjectFortress Library SpecData bin build.xml default_repository/configuration`). Go on at the first step without a whole log. Step 3, started again, does what is left of it. Do not repeat step 2 once step 4 has run, since it deletes the suites' results. The summary is written anew at step 5, so if it was cut off, write it again from there out of the logs.

## The steps

1. `mkdir -p $L $O ; [ -e $L/started-$GATE ] || git rev-parse HEAD > $L/started-$GATE`. The disk check of the skill's step 1.
2. `rm -rf ProjectFortress/TEST-RESULTS $O/summary.txt`, then `ant compileAll` to `$L/compileAll.txt`, then `$T/library-build.sh` to `$L/library.txt`. The second asks the compiler for both libraries in the tree's own caches: what still holds stays, and the rest is made. Everything in the gate runs on this build. Then, before anything else compiles into these caches, the copies that later steps use:

       P=$L/suite-compiled/prelude/root ; mkdir -p $P
       for d in $P/ladder-caches $P/pristine $L/onelib-jars ; do rm -rf $d ; done
       cp -a default_repository/caches $P/ladder-caches ; cp -a $P/ladder-caches $P/pristine ; cp -a default_repository/caches-one $L/onelib-jars

3. Beside all that follows, `$T/gate-beside.sh $L $O $BATCH` to `$L/beside.txt`. It runs the jobs that need nothing of the suites, one after another and at the lowest share of the processors: the distance, a second build of the libraries from nothing that is compared with the first, the checker count, microGPT compiled, and the class check of its three programs. Give it `demos` as a last argument if a rung changed walk, the parser, a phase that both paths run, the interpreter's library, or a class under `nativeHelpers/` that a `builtinPrimitive` string of that library names: then it runs the team's 52 demos last.
4. The suites, never two at once, since each deletes the folders of the other: `ant testFast` to `$L/testFast.txt`, then the class check, `$T/class-check.py $L suites`, to `$L/class-check.txt`, then `ant testSystem` to `$L/testSystem.txt`. The class check reads the classes of both libraries and of every program that `testFast` compiled, and looks whether they fit together, also where no program runs. It has to stand there, whether `testFast` passed or not: `testSystem` deletes what it reads. Then `ant testSpecData` to `$L/testSpecData.txt`, if your message asks for it, or if the last landed summary has a `specdata/` row.
5. The summary, and its comparison with the last landed one:

       source $T/gate-functions.sh
       gate_summary $L $O/summary.txt "gate batch $BATCH"
       # here, if your message declares test counts: append its lines `# count-declared` to $O/summary.txt, as they are
       gate_compare "$(last_landed_summary)" $O/summary.txt

   Each line that it prints is red, but for `COUNT SUMMED` and `COUNT DECLARED`. The second says that a unit-test class has fewer tests, by no more than a rung declared before the launch, and why.
6. The atomic runs: `rm -f $L/atomic-lines.txt ; $T/atomic-runs.sh $L/atomic-lines.txt`, with its log in `$L/atomic.txt`. Append the lines to the summary when it has ended. One that is not PASS is red.
7. The interpreter's suite on the compiled path, with its log in `$L/suite-compiled.txt`:

       SUITE_KEEP=1 $T/suite-compiled/run.sh explorations/compile-ladder/gate/suite-compiled.tsv $BASE $L/suite-compiled $O/suite-compiled $LEAVING

   Append each line of its log but `EXIT=` to the summary, with `# suite-compiled ` before it. A line FAIL, MISSING, NOT-STARTED, COMPILER-JVM-FAILED, ONE-LIBRARY-NOT-BUILT or ONE-LIBRARY-STALE is red, and so is an `EXIT=` that is not 0. A line SLOW names a program whose compile took more than half of its 120 seconds. That limit is there to catch a compiler that gets slower, so return each such line in `nearTheLimit`. It is told and not red. MISSING with "the system killed" says nothing about the program: once all else has ended, run it again with `$T/after-repair/step7-again.py $L/suite-compiled $O/suite-compiled $L/step7-again <programs>`, and take what that says. The programs in `$LEAVING` are those that a rung said will leave the list.

   When it has ended, the class check of the programs that it compiled: `$T/class-check.py $L step7` to `$L/class-check-step7.txt`.
8. As soon as step 7 has ended, `$T/gate-beside.sh full $L`: what is left of step 3 no longer has to spare the suites, and the demos then run up to four at a time. When `$L/beside.txt` has its `EXIT=` line, its results. Append the lines of `$L/*.beside` to the summary, each with `# ` before it, then the lines of each job with the mark given here:
   - `# from-nothing `: the lines of `$L/from-nothing.txt` but `EXIT=`. A class file that differs or is missing is red, and so is an `EXIT=` that is not 0: either the incremental build kept what no longer holds, or the compiler gives two results for one source. Leave both sets of class files where they are, `default_repository/caches` and `caches-one`, and `$L/from-nothing`, and name them.
   - `# class-check `: the lines of `$L/class-check.txt`, `$L/class-check-models.txt` and `$L/class-check-step7.txt` but `EXIT=`. A line NEW is red: a class of this code calls what the JVM will refuse, and a program that comes there dies. So is a line NOT CHECKED, and an `EXIT=` that is not 0. The other lines are told and not red. NOT CHECKED with "the system stopped it" or "it met its limit" says nothing about the classes: once all else has ended, run that command again, and take what it says then.
   - `# checker `: what `checker_compare "$(last_landed_checker_count)" $O/checker-count.txt CHECKER_DECLARED` prints, with what your message gives for `CHECKER_DECLARED`. The number is told and never red. A changed crash line that no rung declared, SHADOW STALE and NO TOTAL are red.
   - `# distance `: what `$T/distance/compare.sh "$(last_landed_distance)" $O/distance.txt` prints. It is told and never red.
   - `# microgpt-compiled `: the lines `VERDICT` and `rc=` of `$L/microgpt-compiled/*.txt`, and the line `all 3` of its log. They are told and never red.
   - `# demos `: the lines of `$L/demos.txt` that begin with `demos:` or `at their limit`. A demo that does not reach its end is red.
9. Last, that nobody changed the code under you: `git diff --name-only $(cat $L/started-$GATE) HEAD -- ProjectFortress Library SpecData bin build.xml default_repository/configuration`, and `git status --porcelain` on the same paths. A path in either is red, a demo's excepted: then what you tested is not what would land.

## When only some steps run again

If your message names the steps that run again, the judge of a repair has ruled what the repair can reach. A step goes by the name of its log: `testFast`, `testSystem` and `testSpecData` are step 4, `atomic` is step 6, `suite-compiled` is step 7, and `distance`, `from-nothing`, `count-run`, `microgpt-compiled` and `demos` are the jobs of step 3. Run steps 1 to 9 with these differences:

- Step 2 deletes the results of the suites that run again, and of no other: `ProjectFortress/TEST-RESULTS/fast-*` for `testFast`, `ProjectFortress/TEST-RESULTS/system-*` for `testSystem`, `ProjectFortress/TEST-RESULTS/TEST-*SpecDataJUTest.txt` for `testSpecData`. The builds and the copies are made as always.
- Step 3 gets the named jobs: `$T/gate-beside.sh $L $O $BATCH only <jobs>`. If your message names none, it does not run.
- Each part of the class check goes with the step whose classes it reads, and stands where that step stands: `suites` with `testFast`, `class-check-models` with `microgpt-compiled`, by which `gate-beside.sh` starts it, and `step7` with `suite-compiled`.
- Of steps 4, 6 and 7 run what is named. The log, the results and the tables of a step that stands stay untouched, though they are older than `$L/started-$GATE`.
- The summary is written whole, from the logs of the steps that ran now and of those that stand: the atomic lines are then those of `$L/atomic-lines.txt`. Append also the lines `# stands` of your message, as they are.
- A step that should stand and has no whole log in `$L` runs again too, except a suite or the demos that the gate before left out.

A red line of a step that stands is still red, unless your message says that its judge cleared it or that a repair's own run answers it.

## What you return

`green` only if nothing above is red, every step has its `EXIT=` line, and every build and suite ends with BUILD SUCCESSFUL. A line that your message says a judge has cleared is not red: name it in the summary, and look whether it still says the same. Nor is a line that a repair's own run answers, as long as its step stands. Otherwise in `failing` one entry for each red line, with the first lines of output that show the failure. If the gate could not run at all, `stopped` true, and why.
