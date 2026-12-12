#!/bin/bash
# session.sh <rounds> <steps> <out-dir> <label>=<tree>:<variant> ...: the timed runs of slice 2 (REPORT.md
# beside this file).  Each round runs C4 and C5 at FORTRESS_THREADS 1 and 4, and at each every variant in the
# order given, one after another, through run.sh <tree> steps.  A run's output goes to
# <tree>/tmp/ub2/out/time-<prog>-t<n>-<label>-r<round>.txt and is copied to <out-dir>.  FIRST_ROUND=<k>
# numbers the rounds from k (default 1); THREADS="1 4" by default; PROGS="c4 c5" by default.
set -u
ROUNDS=$1 STEPS=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for P in ${PROGS:-c4 c5}; do for N in ${THREADS:-1 4}; do for LTV in "$@"; do
  LB=${LTV%%=*} TV=${LTV#*=}; T=${TV%%:*} V=${TV#*:}; L=time-$P-t$N-$LB-r$r
  "$HERE/run.sh" "$T" steps $P $N "$STEPS" "$L" "$V"
  cp "$T/tmp/ub2/out/$L.txt" "$OUT/"
  echo "$(date -u +%H:%M:%S) $L $(grep -c '^step ' "$OUT/$L.txt") steps $(tail -1 "$OUT/$L.txt") load $(cut -d' ' -f1 /proc/loadavg)"
done; done; done; done
