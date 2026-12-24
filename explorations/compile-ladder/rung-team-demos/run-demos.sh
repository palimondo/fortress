#!/bin/bash
# The demo driver: runs the team's demos under walk, two at a time, and says which reach their end. A demo
# reaches its end if it exits 0 within 1800 s and its output holds no "fail" in upper or lower case (REPORT.md,
# sections 3 and 13). The limit only stops a demo that hangs: Generator2Demo takes from 5 to over 10 minutes by the
# machine's speed, and longer beside the suites (../climb-batch-44/JUDGE-gate.md, "What the runs show").
#
# usage, from the tree's root, after the lines that set up a call (the fortress-repo skill's build-and-caches.md):
#   run-demos.sh OUT [DEMO...]     DEMO without .fss; with none, the 52 that the team's DemoTests lists
#
# OUT gets DEMO.txt, each demo's output, and summary.tsv, one line for each demo in the order they ended. The
# last line printed is "demos: N run, M reached their end".
#
# Generator2Demo, the longest, starts first. Each of the two lanes has a caches folder of its own under OUT,
# removed at the end: walk writes a cache entry in place, so one run could read another's half-written entry
# (ledger R-1616). The two JVMs take at most the set-up's 4 GB of heap each, of the machine's 15 GB.
set -u
OUT=${1:?the output folder} ; shift
export FH=$PWD
case "$OUT" in /*) ;; *) OUT="$FH/$OUT" ;; esac
export OUT
mkdir -p "$OUT" && cd "$FH/ProjectFortress/demos" || exit 1
rm -rf "$OUT/caches-0" "$OUT/caches-1"
: > "$OUT/summary.tsv"

demo () {
  local n=$1 rc fl v
  export FORTRESS_CACHES="$OUT/caches-$LANE" ; mkdir -p "$FORTRESS_CACHES"
  case "$n" in
    wordcount2) ( cd "$FH" && timeout -k 15 1800 bin/fortress "ProjectFortress/demos/$n.fss" < /dev/null ) > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
    tennisRanking) timeout -k 15 1800 ../../bin/fortress $n.fss "$PWD/tennis050307" "$OUT/tennis051707" "$PWD/tennisGames" < /dev/null > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
    *) timeout -k 15 1800 ../../bin/fortress "$n.fss" < /dev/null > "$OUT/$n.txt" 2>&1 ; rc=$? ;;
  esac
  if grep -qi fail "$OUT/$n.txt" ; then fl=fail-in-output ; else fl=clean ; fi
  if [ $rc -eq 0 ] && [ $fl = clean ] ; then v=END ; elif [ $rc -eq 124 ] || [ $rc -eq 137 ] ; then v=LIMIT ; else v=STOP ; fi
  printf '%s\t%s\trc=%s\t%s\t%s\n' "$n" "$v" "$rc" "$fl" "$(grep -v '^ *$' "$OUT/$n.txt" | tail -1 | cut -c1-160)" >> "$OUT/summary.tsv"
}
export -f demo

if [ $# -gt 0 ] ; then printf '%s\n' "$@"
else
  echo Generator2Demo
  ls *.fss | sed 's/\.fss$//' | grep -v -E 'Syntax$|DynamicSemantics$|Satisfiability$|GenomeUtil|^Generator2Demo$'
fi | xargs -P 2 --process-slot-var=LANE -I{} bash -c 'demo "$1"' _ {}
rm -rf "$OUT/caches-0" "$OUT/caches-1"
echo "demos: $(grep -c . "$OUT/summary.tsv") run, $(awk -F'\t' '$2=="END"' "$OUT/summary.tsv" | wc -l) reached their end"
