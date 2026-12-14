#!/bin/bash
# The timed and allocation runs of E1: one JVM a (label, round), the labels interleaved round by round, under
# nice -n 19, each process printing its samples to $OUT/<label>-<round>.txt. Then the statistics of
# explorations/perf-probes/bench-stats.py over each label's files, and the median steady allocation of each.
# Usage: run-e1.sh <jdk28 home> <classes dir> <out dir> <rounds> <sweeps> <label>... [-- extra JVM flags]
set -u
JDK=$1 CLS=$2 OUT=$3 ROUNDS=$4 SWEEPS=$5; shift 5
LABELS=(); while [ $# -gt 0 ] && [ "$1" != "--" ]; do LABELS+=("$1"); shift; done
[ "${1:-}" = "--" ] && shift
EXTRA=("$@")
mkdir -p "$OUT"
FLAGS=(--enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED -Xmx4g -Xss64m
       -XX:CompileCommand=quiet -XX:CompileCommand=dontinline,E1::orbitOut* -XX:CompileCommand=dontinline,E1::step*)
for r in $(seq 1 "$ROUNDS"); do
  for l in "${LABELS[@]}"; do
    nice -n 19 "$JDK/bin/java" "${FLAGS[@]}" "${EXTRA[@]}" -cp "$CLS" E1 "$l" "$SWEEPS" > "$OUT/$l-$r.txt" 2>&1
    tail -1 "$OUT/$l-$r.txt" | grep -q "^PASS $l" || echo "FAILED $l round $r"
  done
done
for l in "${LABELS[@]}"; do
  echo "== $l"
  python3 -I "$(dirname "$0")/../../bench-stats.py" "$OUT/$l"-*.txt | grep -v 'ventiles'
  for f in "$OUT/$l"-*.txt; do
    grep "^$l alloc " "$f" | python3 -I -c '
import sys, statistics
v = [int(x.split()[3]) for x in sys.stdin][50:]
print("  %s steady alloc (sweeps 50 on, n %d): median %d bytes, min %d, max %d" % (sys.argv[1], len(v), statistics.median_low(v), min(v), max(v)))' "$(basename "$f")"
  done
done
