#!/bin/bash
# atomic-runs.sh <out-file>: the gate's four-thread runs of the programs that use atomic blocks, each compiled once and
# run three times, since a race can hide in one run. Appends a line "# atomic <program> run<i> threads=4 <PASS or what
# else>" for each run; exit 1 if any is not PASS. A run that meets its time limit once is run once more. Run it from the
# tree's root in a call that is set up as the fortress-repo skill's build-and-caches.md says. The programs run against
# the one library, as their tracks do, and need its jars in the tree's caches (default_repository/caches-one).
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
    ! grep '^# atomic ' "$O" | grep -q 'FAIL\|TIMEOUT-TWICE\|NO-PASS\|COMPILE-FAILED\|ABSENT'   # only its own lines: the summary may hold a suite's BUILD FAILED
}
export FORTRESS_LIBRARY=one
atomic_runs "${1:?usage: atomic-runs.sh <out-file>}"
