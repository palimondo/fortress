#!/bin/bash
# session.sh <rounds> <steps> <out-dir> <variant>=<tree> ...: the timed runs of the naive-costs probe
# (REPORT.md beside this file).  Each round runs C4h and C5h at FORTRESS_THREADS 1 and 4, and at each
# the variants in the order given, one after another, each through run.sh <tree> steps (run.sh, the
# speed probe's script beside this file, which waits while the gate's timed runs are live).  A run's
# output goes to <tree>/tmp/mgc/out/time-<prog>-t<n>-<variant>-r<round>.txt and is copied to <out-dir>.
# Each tree must have been laid out first with run.sh <tree> build c4h and build c5h.  FIRST_ROUND=<k>
# numbers the rounds from k (default 1), to add rounds to an earlier session's.
set -u
ROUNDS=$1 STEPS=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for P in c4h c5h; do for N in 1 4; do for VT in "$@"; do
  V=${VT%%=*} T=${VT#*=}; L=time-$P-t$N-$V-r$r
  "$HERE/run.sh" "$T" steps $P $N "$STEPS" "$L" base
  cp "$T/tmp/mgc/out/$L.txt" "$OUT/"
  echo "$(date -u +%H:%M:%S) $L $(tail -1 "$OUT/$L.txt")"
done; done; done; done
