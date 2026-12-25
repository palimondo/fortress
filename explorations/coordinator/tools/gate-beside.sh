#!/bin/bash
# gate-beside.sh LOGS OUT BATCH [demos | only JOB...]: the gate's jobs that need nothing of its suites, one after another,
# beside them.
# gate-beside.sh full LOGS: the suites have ended, so what is left of these jobs gets the share of any other program.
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
# The log of each is LOGS/<name>.txt, and ends in EXIT=<status>. With "only" and names, it runs the jobs named and no other,
# as a gate after a repair asks: the logs of the others stay as the gate before left them.
#
# One at a time, because each takes a JVM of up to 4 GB, and the suites leave room for one. (The demos are small, and run two
# to four at a time by the room that there is.) At the lowest share of the
# processors, so that the suites lose nothing: the jobs live on what these leave, which is much while testFast ends with its
# longest track alone. Once the suites have ended there is nothing left to spare them for: "full" takes that share back to the
# usual one. In climb batch 44b's last gate nobody did: the demo BirdCount1u took 253 seconds after the suites' end, at the
# lowest share, and 66 at the usual one on the same machine an hour later. So their seconds are not those of a machine with nothing beside. The line "beside" that this prints
# for each job, and keeps in LOGS/<name>.beside, gives its seconds, and the load of the machine at its start and end. If the memory runs out, the system stops
# one of these jobs and not a suite.
#
# Start it from the tree's root once LOGS/library.txt has ended, since the second job compares with that build, and the
# fourth takes the library from LOGS/onelib-jars. After a restart start it again: a job stands whose log has its EXIT= line
# and is newer than LOGS/started-$GATE, but one that the system stopped (EXIT=137) runs again. It does not start beside itself.
set -u
if [ "${1:-}" = full ] ; then
    p=$(cat "${2:?the folder of the logs}/beside.pid" 2>/dev/null) || { echo "nothing of it runs" ; exit 0 ; }
    { echo 0 > "/proc/$p/autogroup" ; } 2>/dev/null && echo "process $p and what it started have the usual share"
    exit 0
fi
[ $# -ge 3 ] || { echo "usage: gate-beside.sh LOGS OUT BATCH [demos | only JOB...]" ; exit 2 ; }
if [ -z "${GATE_BESIDE:-}" ] && command -v setsid > /dev/null ; then GATE_BESIDE=1 exec setsid -w bash "$0" "$@" ; fi
{ echo 19 > /proc/self/autogroup ; echo 1000 > /proc/self/oom_score_adj ; } 2>/dev/null
T=$(cd "$(dirname "$0")" && pwd)
L=$1 O=$2 BATCH=$3 STARTED=$1/started-${GATE:-gate} ; shift 3
case "${1:-}" in
  only) shift ; JOBS=" $* " ;;
  *) JOBS=" distance from-nothing count-run microgpt-compiled $* " ;;
esac
case "$JOBS" in *" microgpt-compiled "*) JOBS="$JOBS class-check-models " ;; esac       # it reads the classes that these programs have now
for j in $JOBS ; do case $j in distance|from-nothing|count-run|microgpt-compiled|class-check-models|demos) ;; *) echo "no such job: $j" ; exit 2 ;; esac ; done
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
    case "$JOBS" in *" $name "*) ;; *) return ;; esac
    if grep -q '^EXIT=' "$log" 2>/dev/null && ! grep -q '^EXIT=137' "$log" && { [ ! -e "$STARTED" ] || [ "$log" -nt "$STARTED" ] ; } ; then
        echo "stands	$name" ; return
    fi
    t0=$(date +%s) at=$(load)
    ( "$@" ) > "$log" 2>&1 ; rc=$?
    echo "EXIT=$rc" >> "$log"
    echo "beside	$name	exit $rc	$(($(date +%s)-t0)) s	load $at at its start, $(load) at its end" | tee "$L/$name.beside"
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
job demos demos
rm -f "$L/beside.pid"
