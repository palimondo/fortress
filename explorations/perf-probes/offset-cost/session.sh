#!/bin/bash
# session.sh <tree> <rounds> <steps> <out-dir> <threads> <label>=<suffix>:<variant>[:<flag>,<flag>...] ...
# The timed runs of the offset-cost probe (a copy of perf-probes/sized-bounds/session.sh that reads $OCR/out), as slice H's session.sh: each round
# runs C4 and C5 at each thread count of <threads> (as "1 4"), and at each the labelled entries in the order
# given, one after another, so that the entries of one round, program and thread count pair.  An entry runs
# the program c4<suffix> or c5<suffix> (suffix empty, or g for the vocabulary with its proven sites reading by
# get) under <variant> of run.sh, with the JVM flags after the second colon.  Each run's file is
# time-<prog>-t<n>-<label>-r<round>.txt, copied to <out-dir>.  FIRST_ROUND=<k> numbers the rounds from k.
set -u
T=$1 ROUNDS=$2 STEPS=$3 OUT=$4 THREADS=$5; shift 5
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for P in ${PROGS:-c4 c5}; do for N in $THREADS; do for E in "$@"; do
  L=${E%%=*} REST=${E#*=}; SUF=${REST%%:*} REST=${REST#*:}; V=${REST%%:*}; FL=""
  case $REST in *:*) FL=$(echo "${REST#*:}" | tr ',' ' ') ;; esac
  F=time-$P-t$N-$L-r$r
  "$HERE/run.sh" "$T" steps $P$SUF $N "$STEPS" "$F" "$V" $FL; cp "${OCR:-$T/tmp/oc}/out/$F.txt" "$OUT/"
  echo "$(date -u +%H:%M:%S) $F $(grep -a -c '^step ' "$OUT/$F.txt") steps, load $(cut -d' ' -f1 /proc/loadavg), $(grep -a -c WARNING "$OUT/$F.txt") warnings, $(tail -1 "$OUT/$F.txt")"
done; done; done; done
