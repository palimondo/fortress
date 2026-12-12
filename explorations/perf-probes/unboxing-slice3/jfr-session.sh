#!/bin/bash
# jfr-session.sh <steps> <delay> <out-dir> <label>=<tree>:<variant> ...: one JFR recording of each labelled variant
# of C4 and C5 at one thread (run.sh <tree> jfr), copied to <out-dir> as jfr-<prog>-<label>.{txt,jfr}; then for
# each, jfr-breakdown.py (with the product's closure lines of its library: F0's 3144|3170, B1's 3161|3190|3218,
# the others' 3152|3170|3198) into jfr-<prog>-<label>.breakdown.  PROGS="c4 c5" by default.
set -u
STEPS=$1 DELAY=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
for P in ${PROGS:-c4 c5}; do for E in "$@"; do
  L=${E%%=*} TV=${E#*=}; T=${TV%%:*} V=${TV#*:}
  "$HERE/run.sh" "$T" jfr $P "$V" "$STEPS" "$DELAY"
  cp "$T/tmp/ub3/out/jfr-$P-$V.txt" "$OUT/jfr-$P-$L.txt"; cp "$T/tmp/ub3/out/jfr-$P-$V.jfr" "$OUT/jfr-$P-$L.jfr"
  echo "$(date -u +%H:%M:%S) jfr-$P-$L $(grep -c '^step ' "$OUT/jfr-$P-$L.txt") steps, $(tail -1 "$OUT/jfr-$P-$L.txt")"
done; done
for J in "$OUT"/jfr-*.jfr; do
  B=${J%.jfr}; L=${B##*-}
  case $L in F0*) M='3144|3170' ;; F1B1) M='3161|3190|3218' ;; *) M='3152|3170|3198' ;; esac
  python3 "$HERE/jfr-breakdown.py" "$J" "$M" > "$B.breakdown"
done
