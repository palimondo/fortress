#!/bin/bash
# The timed runs of Loop.java: one JVM a (label, round), the labels interleaved round by round, under
# nice -n 19, each process printing its samples to $OUT/<label>-<round>.txt; then the statistics of
# explorations/perf-probes/bench-stats.py over each label's files (50 samples dropped as warm-up).
# Usage: run-loop.sh <jdk28 home> <classes dir> <out dir> <rounds> <samples> <label>...
set -u
JDK=$1 CLS=$2 OUT=$3 ROUNDS=$4 SAMPLES=$5; shift 5
LABELS=("$@")
mkdir -p "$OUT"
for r in $(seq 1 "$ROUNDS"); do
  for l in "${LABELS[@]}"; do
    nice -n 19 "$JDK/bin/java" --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED -Xmx4g \
      -cp "$CLS" Loop "$l" "$SAMPLES" > "$OUT/$l-$r.txt" 2>&1
    tail -1 "$OUT/$l-$r.txt" | grep -q "^PASS $l" || echo "FAILED $l round $r"
  done
done
for l in "${LABELS[@]}"; do
  echo "== $l: $(grep "^$l: " "$OUT/$l-1.txt")"
  python3 -I "$(dirname "$0")/../../bench-stats.py" "$OUT/$l"-*.txt | grep -v 'ventiles'
done
