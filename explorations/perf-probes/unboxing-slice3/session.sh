#!/bin/bash
# session.sh <rounds> <steps> <out-dir> <threads> <label>=<tree>:<variant> ...: the timed runs of slice 3
# (REPORT.md beside this file).  Each round runs C4 and C5 at each thread count of <threads> (as "1 4"),
# and at each the labelled variants in the order given, one after another, each through run.sh <tree> steps
# (which waits while another tree's timed run is live).  A run's output goes to
# <tree>/tmp/ub3/out/time-<prog>-t<n>-<label>-r<round>.txt and is copied to <out-dir>.  FIRST_ROUND=<k>
# numbers the rounds from k (default 1), to add rounds to an earlier session's; PROGS="c4 c5" by default.
set -u
ROUNDS=$1 STEPS=$2 OUT=$3 THREADS=$4; shift 4
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for P in ${PROGS:-c4 c5}; do for N in $THREADS; do for E in "$@"; do
  L=${E%%=*} TV=${E#*=}; T=${TV%%:*} V=${TV#*:}; F=time-$P-t$N-$L-r$r
  "$HERE/run.sh" "$T" steps $P $N "$STEPS" "$F" "$V"
  cp "$T/tmp/ub3/out/$F.txt" "$OUT/"
  echo "$(date -u +%H:%M:%S) $F $(grep -c '^step ' "$OUT/$F.txt") steps, $(tail -1 "$OUT/$F.txt")"
done; done; done; done
