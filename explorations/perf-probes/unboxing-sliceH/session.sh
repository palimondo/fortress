#!/bin/bash
# session.sh <rounds> <steps> <out-dir> <threads> <label>=<tree>:<variant> ...: the timed runs of slice H
# (REPORT.md beside this file), as slice 3's session.sh: each round runs C4 and C5 at each thread count of
# <threads> (as "1 4"), and at each the labelled variants in the order given, one after another.  A variant of
# slice 2's tree (a <tree> under /home/user/fortress-ub2) runs through slice 2's run.sh there (its output under
# <tree>/tmp/ub2/out), any other through run.sh beside this file (its output under <tree>/tmp/ub3/outH); each
# run's file is time-<prog>-t<n>-<label>-r<round>.txt, copied to <out-dir>.  FIRST_ROUND=<k> numbers the rounds
# from k (default 1); PROGS="c4 c5" by default.
set -u
ROUNDS=$1 STEPS=$2 OUT=$3 THREADS=$4; shift 4
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
S2=/home/user/fortress-ub2/explorations/perf-probes/unboxing-slice2/run.sh
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for P in ${PROGS:-c4 c5}; do for N in $THREADS; do for E in "$@"; do
  L=${E%%=*} TV=${E#*=}; T=${TV%%:*} V=${TV#*:}; F=time-$P-t$N-$L-r$r
  case $T in
    /home/user/fortress-ub2*) "$S2" "$T" steps $P $N "$STEPS" "$F" "$V"; cp "$T/tmp/ub2/out/$F.txt" "$OUT/" ;;
    *) "$HERE/run.sh" "$T" steps $P $N "$STEPS" "$F" "$V"; cp "$T/tmp/ub3/outH/$F.txt" "$OUT/" ;;
  esac
  echo "$(date -u +%H:%M:%S) $F $(grep -c '^step ' "$OUT/$F.txt") steps, load $(cut -d' ' -f1 /proc/loadavg), $(tail -1 "$OUT/$F.txt")"
done; done; done; done
