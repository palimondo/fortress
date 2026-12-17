#!/bin/bash
# Runs Tear.java's layouts on JDK 28 EA, each layout and mode in its own JVM, for <ms> milliseconds each,
# <rounds> times, and prints each run's result line.
# Usage: run-tear.sh <jdk28 home> <classes dir> <out dir> <ms> <rounds> [label...]
set -u
JDK=$1 CLS=$2 OUT=$3 MS=$4 ROUNDS=$5; shift 5
LABELS=("$@"); [ ${#LABELS[@]} -eq 0 ] && LABELS=(naDDIZ naDD naDIZ naISB naBB aISB pISB pBB pDDIZ fISB kDDIZ kISB)
mkdir -p "$OUT"
for r in $(seq 1 "$ROUNDS"); do
  for l in "${LABELS[@]}"; do
    for m in 1w 2w; do
      nice -n 19 "$JDK/bin/java" --enable-preview --add-exports java.base/jdk.internal.value=ALL-UNNAMED -Xmx1g \
        -cp "$CLS" Tear "$l" "$m" "$MS" > "$OUT/$l-$m-$r.txt" 2>&1
      grep -q "^PASS $l $m" "$OUT/$l-$m-$r.txt" || echo "FAILED $l $m round $r"
      grep "^$l $m:" "$OUT/$l-$m-$r.txt"
    done
  done
done
