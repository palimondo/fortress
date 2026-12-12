#!/bin/bash
# jfr-session.sh <steps> <delay> <out-dir> <label>=<tree>:<variant> ...: one JFR recording of each labelled variant
# of C4 and C5 at one thread, as slice 3's jfr-session.sh (run.sh <tree> jfr; a variant of slice 2's tree through
# slice 2's run.sh there), copied to <out-dir> as jfr-<prog>-<label>.{txt,jfr}; then jfr-breakdown.py on each
# (the product's closure lines of F1: 3152|3170|3198) into jfr-<prog>-<label>.breakdown.  PROGS="c4 c5" by default.
set -u
STEPS=$1 DELAY=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
S2=/home/user/fortress-ub2/explorations/perf-probes/unboxing-slice2/run.sh
for P in ${PROGS:-c4 c5}; do for E in "$@"; do
  L=${E%%=*} TV=${E#*=}; T=${TV%%:*} V=${TV#*:}
  case $T in
    /home/user/fortress-ub2*) "$S2" "$T" jfr $P "$V" "$STEPS" "$DELAY" 1; S=$T/tmp/ub2/out/jfr-$P-$V-t1 ;;
    *) "$HERE/run.sh" "$T" jfr $P "$V" "$STEPS" "$DELAY"; S=$T/tmp/ub3/outH/jfr-$P-$V ;;
  esac
  cp "$S.txt" "$OUT/jfr-$P-$L.txt"; cp "$S.jfr" "$OUT/jfr-$P-$L.jfr"
  echo "$(date -u +%H:%M:%S) jfr-$P-$L $(grep -c '^step ' "$OUT/jfr-$P-$L.txt") steps, load $(cut -d' ' -f1 /proc/loadavg), $(tail -1 "$OUT/jfr-$P-$L.txt")"
done; done
for J in "$OUT"/jfr-*.jfr; do
  B=${J%.jfr}
  [ -s "$B.breakdown" ] || python3 "$HERE/jfr-breakdown.py" "$J" '3152|3170|3198' > "$B.breakdown"
done
