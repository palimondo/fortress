
---

You work in the main tree, /home/user/fortress, on branch main; the rungs' worktrees are read-only history to you. Set up each call as the skill's build-and-caches.md says. The batch's base is {{BASE}}. Commit locally with the skill's footer; push only if your role says so. Another agent of this batch may work in this tree at the same time: if a git command fails on index.lock, wait five seconds and retry, up to four times.
# Your role: the gate

Run the full gate once on the tree as it stands, as the skill's gate.md gives it, and report what it says. You change no source and commit nothing: the review is committing in this tree beside you, and the commit stage lands your outputs. Logs go to tmp/gate-batch-{{BATCH}}/, which is untracked; your three outputs are tmp/gate-batch-{{BATCH}}/out/summary.txt, checker-count.txt and distance.txt, written by the functions and scripts below and never by hand. Start every long step detached with nohup and wait for it with wait_for, both as the skill's session.md, "Long commands", gives them.

When the run is resumed after a kill, you run again from your start, with this brief, as attempt 1, and with no retry's head. Where tmp/gate-batch-{{BATCH}}/started-{{GATE_NAME}} exists before your step 1 makes it, a launch of this gate ran before you: its logs and outputs are those newer than that file, and one older is a gate's before this one, never yours to take over. Where it does not exist, this is the first launch. Take that work over first, as a retry would, by these lines, in which the earlier attempt is that launch:

- You are in the main tree, /home/user/fortress. The earlier attempt's logs are under tmp/gate-batch-{{BATCH}}/ and its outputs under tmp/gate-batch-{{BATCH}}/out/: ls -lt both. A log counts only if it is newer than the newest commit that touches a path outside explorations/ and .claude/ (git log -1 --format=%ci -- . ":(exclude)explorations" ":(exclude).claude").
- A command the earlier attempt started in the background with nohup may still be running. Before you start a build, a test or any long run, list what runs (ps -eo pid,etime,args | grep -E "ant|java|fortress" | grep -v grep, and readlink /proc/<pid>/cwd for the tree each runs in) and, as the skill's session.md says, wait for a step still running in /home/user/fortress and use its result; never start the same step beside it.
- A step whose log ends in EXIT=0 with BUILD SUCCESSFUL is done: do not run it again, and above all do not repeat step 2 once step 4 has finished, since its rm -rf ProjectFortress/TEST-RESULTS deletes the suites' results. Step 3's copies stand only if both exist. The distance stage: when its log ends in EXIT= it finished; when not and a java DistanceMulti runs in /home/user/fortress, it still runs; either way do not start it again. Only when its log has no EXIT= line and no such process runs, remove the log and start it again.
- Steps 5 to 9 write into summary.txt, step 5 anew and the later ones appending: continue at the first whose lines are not there; if one stopped partway, run again from step 5, so that no line lands twice (the distance stage itself is not run again for that, only its comparison, nor step 7 once its log ends in EXIT=: its lines are appended again from that log; a step 7 cut off partway runs again whole, by the same command, and builds the one library again only if its pristine copy lacks it).

1. mkdir -p tmp/gate-batch-{{BATCH}} tmp/gate-batch-{{BATCH}}/out, then mark this gate's start, once: [ -e tmp/gate-batch-{{BATCH}}/started-{{GATE_NAME}} ] || touch tmp/gate-batch-{{BATCH}}/started-{{GATE_NAME}}. The disk check of gate.md's step 1.
<!-- when take-none, take-none-spec, take-count, take-count-spec -->
2. rm -rf ProjectFortress/TEST-RESULTS, then ant compileAll to tmp/gate-batch-{{BATCH}}/compileAll.txt; BUILD SUCCESSFUL must end it. At once, before step 3, start the distance stage in the background, once per gate run and never a second beside it; it reads only ProjectFortress/build and the library sources, with its own caches and temporary folder, and step 9 reads it:
<!-- end -->
<!-- when take-distance, take-distance-spec, take-both, take-both-spec -->
2. rm -rf ProjectFortress/TEST-RESULTS, then ant compileAll to tmp/gate-batch-{{BATCH}}/compileAll.txt; BUILD SUCCESSFUL must end it. The distance stage stands from the {{TAKEN_FROM}}'s repair's run on this code (step 9): do not start it here. Where step 9 finds that run missing, it starts the stage by this command:
<!-- end -->

        nohup bash -c '( explorations/coordinator/tools/distance/run.sh tmp/gate-batch-{{BATCH}}/out/distance.txt tmp/gate-batch-{{BATCH}}/distance ) > tmp/gate-batch-{{BATCH}}/distance.txt 2>&1; echo EXIT=$? >> tmp/gate-batch-{{BATCH}}/distance.txt' >/dev/null 2>&1 &

3. If step 2's build printed "Caches <tree>/default_repository/caches started again, empty", run the library order (the skill's build-and-caches.md) to tmp/gate-batch-{{BATCH}}/library.txt. Then, before anything else compiles into the caches, step 7's two copies for the prelude: mkdir -p tmp/gate-batch-{{BATCH}}/suite-compiled/prelude/root, then cp -a default_repository/caches to tmp/gate-batch-{{BATCH}}/suite-compiled/prelude/root/ladder-caches and to tmp/gate-batch-{{BATCH}}/suite-compiled/prelude/root/pristine.
<!-- when take-none, take-count, take-distance, take-both -->
4. ant testFast to tmp/gate-batch-{{BATCH}}/testFast.txt, then rm -rf tmp/gate-batch-{{BATCH}}/onelib-jars && cp -a ProjectFortress/test-caches/fast-onelibrary tmp/gate-batch-{{BATCH}}/onelib-jars, then ant testSystem to tmp/gate-batch-{{BATCH}}/testSystem.txt, never both at once. Both run at four threads, pinned in build.xml whatever the shell exports (POSITIONS.md, "The suites run Fortress in parallel."). The copy, about 70 MB and a second, keeps the one library's fourteen jars that testFast's onelibrary track compiled with this build, since testSystem deletes ProjectFortress/test-caches/ when it starts; the commit stage's compiled microGPT check reads them. Name the folder in onelibJars, or why it is missing.
<!-- end -->
<!-- when take-none-spec, take-count-spec, take-distance-spec, take-both-spec -->
4. ant testFast to tmp/gate-batch-{{BATCH}}/testFast.txt, then rm -rf tmp/gate-batch-{{BATCH}}/onelib-jars && cp -a ProjectFortress/test-caches/fast-onelibrary tmp/gate-batch-{{BATCH}}/onelib-jars, then ant testSystem to tmp/gate-batch-{{BATCH}}/testSystem.txt, never both at once. Both run at four threads, pinned in build.xml whatever the shell exports (POSITIONS.md, "The suites run Fortress in parallel."). The copy, about 70 MB and a second, keeps the one library's fourteen jars that testFast's onelibrary track compiled with this build, since testSystem deletes ProjectFortress/test-caches/ when it starts; the commit stage's compiled microGPT check reads them. Name the folder in onelibJars, or why it is missing. Then ant testSpecData to tmp/gate-batch-{{BATCH}}/testSpecData.txt: {{SPEC_DATA}}; every example must pass.
<!-- end -->
5. The summary, with the machine it ran on, and its comparison with the last landed one. Its functions are in explorations/coordinator/tools/gate-functions.sh: source it from /home/user/fortress, in each call that uses them, since each call starts a new shell, after the call's whole setup of the skill's build-and-caches.md, its exports and its unset JAVA_TOOL_OPTIONS, not FORTRESS_HOME alone: gate_summary's machine lines read that shell's java -version and FORTRESS_THREADS, and climb batch 26's gate, which set FORTRESS_HOME alone, committed the proxy's "Picked up JAVA_TOOL_OPTIONS" line and FORTRESS_THREADS=unset:

        source explorations/coordinator/tools/gate-functions.sh

   Then gate_summary tmp/gate-batch-{{BATCH}} tmp/gate-batch-{{BATCH}}/out/summary.txt "gate batch {{BATCH}}", and gate_compare "$(last_landed_summary)" tmp/gate-batch-{{BATCH}}/out/summary.txt. A COUNT DOWN or SUITE GONE line is red, with the suite named: it almost always means a .test file or a tests= line went missing. A count that went up is the batch's new tests. A suite that is new in the summary is not red by itself.
6. The four-thread atomic runs of gate.md, their lines appended to the summary:

        ATOMIC_OTHER="atomic0 atomic1 atomic2 atomic3 atomic4 atomic5 atomic6 nestedTransactions0 nestedTransactions1 nestedTransactions2"        # other_compiler_tests/
        ATOMIC_COMPILER="AtomicTopLevelObjectVar AtomicTopLevelVar MutableTopLevelVarInLoop FirstLoadThreadsRungG AlsoArmThrowsJoinsCompiled CallArgumentsForkCompiled AtomicOwnWriteNestedCompiled AtomicNestedSameBodyCompiled NestedAtomicAbortCompiled AtomicNestedViewCompiled AtomicSharedReadsCompiled AtomicThrowRevertsCompiled AtomicExprCompiled AtomicFieldCompiled"  # compiler_tests/
        atomic_runs () {                  # atomic_runs <out-file>; appends "# atomic ..." lines, exit 1 if any is not PASS
            local O="$1" p d i out rc
            case "$O" in /*) ;; *) O="$PWD/$O" ;; esac     # resolve before the cd
            cd "$FORTRESS_HOME/ProjectFortress" || return 1
            for p in $ATOMIC_COMPILER $ATOMIC_OTHER ; do
                case " $ATOMIC_COMPILER " in *" $p "*) d=compiler_tests ;; *) d=other_compiler_tests ;; esac
                [ -f "$d/$p.fss" ] || { echo "# atomic $p ABSENT" >> "$O" ; continue ; }
                if ! timeout -k 5 300 ../bin/fortress compile "$d/$p.fss" >/dev/null 2>&1 ; then
                    echo "# atomic $p COMPILE-FAILED" >> "$O" ; continue
                fi
                for i in 1 2 3 ; do
                    out=$(FORTRESS_THREADS=4 timeout -k 5 120 ../bin/fortress run "$p" 2>&1) ; rc=$?
                    if [ "$rc" -eq 124 ] ; then
                        out=$(FORTRESS_THREADS=4 timeout -k 5 120 ../bin/fortress run "$p" 2>&1) ; rc=$?
                        [ "$rc" -eq 124 ] && { echo "# atomic $p run$i threads=4 TIMEOUT-TWICE" >> "$O" ; continue ; }
                    fi
                    case "$out" in
                      *FAIL*) echo "# atomic $p run$i threads=4 FAIL" >> "$O" ;;
                      *PASS*) echo "# atomic $p run$i threads=4 PASS" >> "$O" ;;
                      *)      echo "# atomic $p run$i threads=4 NO-PASS rc=$rc" >> "$O" ;;
                    esac
                done
            done
            ! grep '^# atomic ' "$O" | grep -q 'FAIL\|TIMEOUT-TWICE\|NO-PASS\|COMPILE-FAILED'   # only its own lines: the summary may hold a suite's BUILD FAILED
        }

   Run atomic_runs tmp/gate-batch-{{BATCH}}/out/summary.txt: 72 lines. Any FAIL, NO-PASS, COMPILE-FAILED or TIMEOUT-TWICE is red; a single timeout whose re-run passes is not.
7. The interpreter's suite on the compiled path (POSITIONS.md, P-103): each program of explorations/compile-ladder/gate/suite-compiled.tsv compiled and run under its library, and each program of ProjectFortress/tests/ that this batch added or changed and the list does not hold tried under both libraries, each judged by its own verdict, as the suite's harness judges it under walk, and never against an earlier run (explorations/coordinator/tools/suite-compiled/run.sh, its header). It replaces the ladder regression, its baseline, its comparisons and its microGPT compile, which the skill's gate.md may still give: run none of them. Start it detached, after step 6, and wait for it with wait_for, called again until it prints EXIT= (about 8 minutes):

        {{SUITE_COMMAND}}

   Append each line of its log but EXIT= to the summary, each prefixed "# suite-compiled ". A FAIL or MISSING line is red. A LEAVES line, a program that a rung declared leaving the list and that fails, is not; nor are RENAMED (a listed program that the batch renamed, as a promotion does, judged under its new name: one that fails prints LEAVES after it, declared or not, and leaves the list, since a promoted XXX walk test may fail on the compiled path, which has no such fix yet), GONE (a listed file no longer in the tree that no rename maps) and JOINS (a tried program that passes, which joins the list: the commit stage lands tmp/gate-batch-{{BATCH}}/out/suite-compiled/list.tsv). A tried program that fails is not red and prints no line of its own: list in your result's suiteCompiled each row of tmp/gate-batch-{{BATCH}}/out/suite-compiled/verdicts.tsv whose kind is candidate and whose verdict is FAIL, with its library and reason, which the merged-diff review routes. Declared leaving:

{{DECLARED}}

<!-- when take-none, take-none-spec, take-distance, take-distance-spec -->
8. The checker count: the compiled checker over the interpreter's library, compared with the last landed table. Start it only once step 7's log has printed EXIT=, never beside step 7 or another step of yours: FACTS keeps its seconds (F-240), and a timing that the record keeps runs with nothing beside it (the skill's records.md, "Timings and citations"); climb batch 36b's gate ran it beside step 7, about 140 s against 66 s at the gate before. Read the header of explorations/coordinator/tools/checker-count/run.sh. Then run it from /home/user/fortress:
<!-- end -->
<!-- when take-count, take-count-spec, take-both, take-both-spec -->
8. The checker count: the compiled checker over the interpreter's library, compared with the last landed table. Start it only once step 7's log has printed EXIT=, never beside step 7 or another step of yours: FACTS keeps its seconds (F-240), and a timing that the record keeps runs with nothing beside it (the skill's records.md, "Timings and citations"); climb batch 36b's gate ran it beside step 7, about 140 s against 66 s at the gate before. Read the header of explorations/coordinator/tools/checker-count/run.sh. The checker count stands from the {{TAKEN_FROM}}'s repair's run on this code, {{TAKEN_HEAD}}, with nothing beside it, since no stage measures a code state that another stage ran (the coordinator's batch.md, "The workflow"): do not run it. Once step 7's log has printed EXIT=, check that git rev-parse --short HEAD and {{TAKEN_HEAD}} name one commit and that tmp/repair-{{TAKEN_FROM}}/checker-count.txt and tmp/repair-{{TAKEN_FROM}}/checker-count/ exist; then cp -p tmp/repair-{{TAKEN_FROM}}/checker-count.txt tmp/gate-batch-{{BATCH}}/out/checker-count.txt, and rm -rf tmp/gate-batch-{{BATCH}}/checker-count && cp -a tmp/repair-{{TAKEN_FROM}}/checker-count tmp/gate-batch-{{BATCH}}/checker-count, which keeps its file times, from which the commit stage reads its seconds. Where HEAD differs or a file is missing, run the stage yourself instead, from /home/user/fortress, once step 7's log has printed EXIT=:
<!-- end -->

        explorations/coordinator/tools/checker-count/run.sh tmp/gate-batch-{{BATCH}}/out/checker-count.txt tmp/gate-batch-{{BATCH}}/checker-count

   Then, in a call set up as step 5's, source explorations/coordinator/tools/gate-functions.sh, which defines checker_compare and last_landed_checker_count, and run checker_compare "$(last_landed_checker_count)" tmp/gate-batch-{{BATCH}}/out/checker-count.txt{{CHECKER_DECLARED}} and append its output to the summary, each line prefixed "# checker ". The total is reported and never red (POSITIONS.md, P-39); a crash line no rung declared, SHADOW STALE and NO TOTAL (a library that stops before the checker) are red.
<!-- when take-none, take-none-spec -->
9. The distance stage started at step 2: wait for it with wait_for tmp/gate-batch-{{BATCH}}/distance.txt, called again until it prints its EXIT= line, and never start it again. Then explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" tmp/gate-batch-{{BATCH}}/out/distance.txt, in a call that sources explorations/coordinator/tools/gate-functions.sh as step 8's does, its output appended to the summary, each line prefixed "# distance ". It is reported and never red, whatever it prints.
<!-- end -->
<!-- when take-count, take-count-spec -->
9. The distance stage started at step 2: wait for it with wait_for tmp/gate-batch-{{BATCH}}/distance.txt, called again until it prints its EXIT= line, and never start it again. Then explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" tmp/gate-batch-{{BATCH}}/out/distance.txt, in a call that sources explorations/coordinator/tools/gate-functions.sh as step 8's does, its output appended to the summary, each line prefixed "# distance ". It is reported and never red, whatever it prints. Last, one line, tab-separated: "# stages-taken", {{TAKEN}}, and git rev-parse --short HEAD.
<!-- end -->
<!-- when take-distance, take-distance-spec, take-both, take-both-spec -->
9. The distance stage stands from the {{TAKEN_FROM}}'s repair's run on this code, {{TAKEN_HEAD}}: check HEAD as step 8 does, and that tmp/repair-{{TAKEN_FROM}}/distance.txt, tmp/repair-{{TAKEN_FROM}}/distance/ and tmp/repair-{{TAKEN_FROM}}/distance-run.txt exist; then cp -p tmp/repair-{{TAKEN_FROM}}/distance.txt tmp/gate-batch-{{BATCH}}/out/distance.txt, rm -rf tmp/gate-batch-{{BATCH}}/distance && cp -a tmp/repair-{{TAKEN_FROM}}/distance tmp/gate-batch-{{BATCH}}/distance, and cp -p tmp/repair-{{TAKEN_FROM}}/distance-run.txt tmp/gate-batch-{{BATCH}}/distance.txt. Where HEAD differs or a file is missing, start step 2's command for the stage now, and wait for it with wait_for tmp/gate-batch-{{BATCH}}/distance.txt. Then explorations/coordinator/tools/distance/compare.sh "$(last_landed_distance)" tmp/gate-batch-{{BATCH}}/out/distance.txt, in a call that sources explorations/coordinator/tools/gate-functions.sh as step 8's does, its output appended to the summary, each line prefixed "# distance ". It is reported and never red, whatever it prints. Last, one line, tab-separated: "# stages-taken", {{TAKEN}}, and git rev-parse --short HEAD.
<!-- end -->

## What green means

<!-- when take-none, take-count, take-distance, take-both -->
Zero failures and zero errors in every suite of testFast and testSystem, BUILD SUCCESSFUL on each build and suite, no COUNT DOWN and no SUITE GONE line, every atomic run PASS, no FAIL and no MISSING line from step 7, and from the checker count an unchanged crash line, unless a rung declared it, and no stale shadow. Anything else is red. Return the structured result; if red, name every failing test and copy the first failure's output lines into it.
<!-- end -->
<!-- when take-none-spec, take-count-spec, take-distance-spec, take-both-spec -->
Zero failures and zero errors in every suite of testFast and testSystem and testSpecData, BUILD SUCCESSFUL on each build and suite, no COUNT DOWN and no SUITE GONE line, every atomic run PASS, no FAIL and no MISSING line from step 7, and from the checker count an unchanged crash line, unless a rung declared it, and no stale shadow. Anything else is red. Return the structured result; if red, name every failing test and copy the first failure's output lines into it.
<!-- end -->
