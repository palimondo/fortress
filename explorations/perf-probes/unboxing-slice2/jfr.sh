#!/bin/bash
# jfr.sh <out-dir> <label>=<tree>:<variant>:<product-lines> ...: for each variant, one recording of the driver
# of each program, 600 steps at one thread (run.sh jfr, as the store probe's), then jfr-breakdown.py on it with
# the lines of the variant's product closures (a|b|c, as fn@<line> names them); the step lines, the recording's
# breakdown and the run's text go to <out-dir> as jfr-<prog>-<label>.{txt,breakdown}.  PROGS="c4 c5" by default.
set -u
OUT=$1; shift; HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
for LTV in "$@"; do for P in ${PROGS:-c4 c5}; do
  LB=${LTV%%=*} REST=${LTV#*=}; T=${REST%%:*} REST=${REST#*:}; V=${REST%%:*} LINES=${REST#*:}
  "$HERE/run.sh" "$T" jfr $P $V ${JFR_STEPS:-1000} ${JFR_DELAY:-15s} 1
  F=$T/tmp/ub2/out/jfr-$P-$V-t1
  cp "$F.txt" "$OUT/jfr-$P-$LB.txt"
  JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 nice -n 19 python3 "$HERE/jfr-breakdown.py" "$F.jfr" "$LINES" > "$OUT/jfr-$P-$LB.breakdown" 2>&1
  echo "$(date -u +%H:%M:%S) jfr $P $LB: $(grep -c '^step ' "$OUT/jfr-$P-$LB.txt") steps, $(tail -1 "$OUT/jfr-$P-$LB.txt"), breakdown $(wc -l < "$OUT/jfr-$P-$LB.breakdown") lines"
done; done
