#!/bin/bash
# The demo driver: runs the team's demos under walk, two to four at a time, and says which reach their end. A demo
# reaches its end if it exits 0 within 1800 s and its output holds no "fail" in upper or lower case (REPORT.md,
# sections 3 and 13). The limit only stops a demo that hangs: Generator2Demo takes from 5 to over 10 minutes by the
# machine's speed, and longer beside the suites (../climb-batch-44/JUDGE-gate.md, "What the runs show").
#
# usage, from the tree's root, after the lines that set up a call (the fortress-repo skill's build-and-caches.md):
#   run-demos.sh OUT [DEMO...]     DEMO without .fss; with none, the 52 that the team's DemoTests lists
#
# OUT gets DEMO.txt, each demo's output, and summary.tsv, one line for each demo in the order they ended, with its
# seconds at the end. The last line printed is "demos: N run, M reached their end".
#
# The lanes: two always run. Each further one, up to four, starts a demo only if a processor has stood idle for five
# seconds and 4 GB of memory are free. So the demos leave the gate's suites their room, and fill the machine once these
# have ended: on 2026-12-24 two lanes ran alone for 29 minutes, on half of the machine. Without /proc, as on macOS, the
# two run alone. The longest demos start first, so that none of them is left for the end. A demo's JVM takes about 1 GB
# of the set-up's 4 GB of heap.
#
# Each lane has a caches folder of its own under OUT, removed at the end: walk writes a cache entry in place, so one run
# could read another's half-written entry (ledger R-1616).
set -u
OUT=${1:?the output folder} ; shift
FH=$PWD
case "$OUT" in /*) ;; *) OUT="$FH/$OUT" ;; esac
mkdir -p "$OUT" && cd "$FH/ProjectFortress/demos" || exit 1
rm -rf "$OUT"/caches-[0-9] "$OUT/queue.lock" "$OUT/room.lock"
: > "$OUT/summary.tsv"
LONG="Generator2Demo BiCGSTAB BirdCount1u mg BirdCount1v BirdCount1t BiCGSTAB2 BirdCount1s"     # over 150 s each in climb batch 44b's last gate

demo () {
  local n=$1 rc fl v t0 ; t0=$(date +%s)
  case "$n" in
    wordcount2) ( cd "$FH" && timeout -k 15 1800 bin/fortress "ProjectFortress/demos/$n.fss" < /dev/null ) > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
    tennisRanking) timeout -k 15 1800 ../../bin/fortress $n.fss "$PWD/tennis050307" "$OUT/tennis051707" "$PWD/tennisGames" < /dev/null > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
    *) timeout -k 15 1800 ../../bin/fortress "$n.fss" < /dev/null > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
  esac
  if grep -qi fail "$OUT/$n.txt" ; then fl=fail-in-output ; else fl=clean ; fi
  if [ $rc -eq 0 ] && [ $fl = clean ] ; then v=END ; elif [ $rc -eq 124 ] || [ $rc -eq 137 ] ; then v=LIMIT ; else v=STOP ; fi
  printf '%s\t%s\trc=%s\t%s\t%s\t%s s\n' "$n" "$v" "$rc" "$fl" "$(grep -v '^ *$' "$OUT/$n.txt" | tail -1 | cut -c1-160)" $(($(date +%s)-t0)) >> "$OUT/summary.tsv"
}
idle () { awk '/^cpu / { print $5 + $6 }' /proc/stat ; }
room () {          # one lane looks at a time, so that the demo which one starts is seen by the next
  ( flock 9
    was=$(idle) ; sleep 5
    [ $(($(idle)-was)) -ge $((5*$(getconf CLK_TCK))) ] && [ "$(awk '/^MemAvailable/ { print $2 }' /proc/meminfo)" -ge 4194304 ]
  ) 9> "$OUT/room.lock"
}
take () {          # the next demo of the queue, taken off it
  if [ -r /proc/stat ] ; then ( flock 9 ; sed -n 1p "$OUT/queue" ; sed -i 1d "$OUT/queue" ) 9> "$OUT/queue.lock"
  else until mkdir "$OUT/queue.lock" 2> /dev/null ; do sleep 1 ; done
       sed -n 1p "$OUT/queue" ; sed 1d "$OUT/queue" > "$OUT/queue.rest" ; mv "$OUT/queue.rest" "$OUT/queue" ; rmdir "$OUT/queue.lock" ; fi
}
lane () {
  local n ; export FORTRESS_CACHES="$OUT/caches-$1" ; mkdir -p "$FORTRESS_CACHES"
  while [ -s "$OUT/queue" ] ; do
    if [ "$1" -ge 2 ] && ! room ; then continue ; fi
    n=$(take) ; [ -z "$n" ] || demo "$n"
  done
}

if [ $# -gt 0 ] ; then printf '%s\n' "$@"
else
  printf '%s\n' $LONG
  ls *.fss | sed 's/\.fss$//' | grep -v -E 'Syntax$|DynamicSemantics$|Satisfiability$|GenomeUtil' | grep -v -x -F "$(printf '%s\n' $LONG)"
fi > "$OUT/queue"
lane 0 & lane 1 &
if [ -r /proc/stat ] ; then lane 2 & lane 3 & fi
wait
rm -rf "$OUT"/caches-[0-9] "$OUT/queue" "$OUT/queue.lock" "$OUT/room.lock"
echo "demos: $(grep -c . "$OUT/summary.tsv") run, $(awk -F'\t' '$2=="END"' "$OUT/summary.tsv" | wc -l) reached their end"
