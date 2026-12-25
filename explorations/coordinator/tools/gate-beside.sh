#!/bin/bash
# gate-beside.sh LOGS OUT BATCH [demos]: the gate's jobs that need nothing of its suites, one after another, beside them.
#
# The suites, the atomic runs and step 7 follow one another, since each needs the whole machine or the folder of the last.
# These jobs need neither. Each reads the build and writes only a folder of its own:
#   distance            the distance to the switch-over (distance/run.sh)                OUT/distance.txt, LOGS/distance/
#   from-nothing        both libraries compiled once from nothing, and their class files compared with those of the
#                       incremental build, on which everything else in the gate runs (library-build.sh)   LOGS/from-nothing/
#   count-run           the checker count (checker-count/run.sh)                          OUT/checker-count.txt, LOGS/checker-count/
#   microgpt-compiled   the three quick programs of microGPT, compiled and run (mg-compiled.sh)     LOGS/microgpt-compiled/
#   class-check-models  whether the classes of those three fit together, each run once more for the classes that a run
#                       makes; its other parts stand between testFast and testSystem and after step 7 (class-check.py)   LOGS/class-check/
#   demos               the team's 52 demos under walk, if the last argument asks for them (run-demos.sh)       LOGS/demos/
# The log of each is LOGS/<name>.txt, and ends in EXIT=<status>.
#
# One at a time, because each takes a JVM of up to 4 GB, and the suites leave room for one. At the lowest share of the
# processors, so that the suites lose nothing: the jobs live on what these leave, which is much while testFast ends with its
# longest track alone. So their seconds are not those of a machine with nothing beside. The line "beside" that this prints
# for each job gives its seconds, and the load of the machine at its start and end. If the memory runs out, the system stops
# one of these jobs and not a suite.
#
# Start it from the tree's root once LOGS/library.txt has ended, since the second job compares with that build, and the
# fourth takes the library from LOGS/onelib-jars. After a restart start it again: a job stands whose log has its EXIT= line
# and is newer than LOGS/started-$GATE, but one that the system stopped (EXIT=137) runs again. It does not start beside itself.
set -u
[ $# -ge 3 ] || { echo "usage: gate-beside.sh LOGS OUT BATCH [demos]" ; exit 2 ; }
if [ -z "${GATE_BESIDE:-}" ] && command -v setsid > /dev/null ; then GATE_BESIDE=1 exec setsid -w bash "$0" "$@" ; fi
{ echo 19 > /proc/self/autogroup ; echo 1000 > /proc/self/oom_score_adj ; } 2>/dev/null
T=$(cd "$(dirname "$0")" && pwd)
L=$1 O=$2 BATCH=$3 DEMOS=${4:-} STARTED=$1/started-${GATE:-gate}
mkdir -p "$L" "$O"
if [ -s "$L/beside.pid" ] && ps -o args= -p "$(cat "$L/beside.pid")" 2>/dev/null | grep -q gate-beside ; then
    echo "it runs already, as process $(cat "$L/beside.pid")" ; exit 1
fi
echo $$ > "$L/beside.pid"
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 FORTRESS_HOME=$PWD FORTRESS_THREADS=1
export PATH="$JAVA_HOME/bin:$PATH" JAVA_FLAGS="${JAVA_FLAGS:--Xmx4g -Xss64m}"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
load () { cut -d' ' -f1 /proc/loadavg 2>/dev/null || uptime | sed 's/.*average[s]*: *//; s/[, ].*//' ; }
job () {         # job <name> <command ...>
    local log=$L/$1.txt name=$1 t0 at rc ; shift
    if grep -q '^EXIT=' "$log" 2>/dev/null && ! grep -q '^EXIT=137' "$log" && { [ ! -e "$STARTED" ] || [ "$log" -nt "$STARTED" ] ; } ; then
        echo "stands	$name" ; return
    fi
    t0=$(date +%s) at=$(load)
    ( "$@" ) > "$log" 2>&1 ; rc=$?
    echo "EXIT=$rc" >> "$log"
    echo "beside	$name	exit $rc	$(($(date +%s)-t0)) s	load $at at its start, $(load) at its end"
}
demos () {       # a demo that met its time limit, or that the system stopped, gets one more run at the full share
    local again
    "$T/../../compile-ladder/rung-team-demos/run-demos.sh" "$L/demos"
    again=$(awk -F'\t' '$2 == "LIMIT" { print $1 }' "$L/demos/summary.tsv")
    [ -n "$again" ] || return 0
    echo "at their limit beside the suites, run again: $(echo $again)"
    { echo 0 > /proc/self/autogroup ; } 2>/dev/null
    "$T/../../compile-ladder/rung-team-demos/run-demos.sh" "$L/demos-again" $again
}
job distance "$T/distance/run.sh" "$O/distance.txt" "$L/distance"
job from-nothing "$T/library-build.sh" --from-nothing "$L/from-nothing"
job count-run "$T/checker-count/run.sh" "$O/checker-count.txt" "$L/checker-count"
job microgpt-compiled "$T/mg-compiled.sh" "$L/microgpt-compiled" "batch-$BATCH"
job class-check-models python3 -B "$T/class-check.py" "$L" models
[ "$DEMOS" != demos ] || job demos demos
rm -f "$L/beside.pid"
