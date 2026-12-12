#!/bin/bash
# ktime.sh <tree> <rounds> <out-dir> <label>=<variant>[:<flag>,<flag>...] ...: the kernels' own time (run.sh
# steps with SizedBounds' timer), C4 and C5 at one thread, 300 steps, the timer's steady part from the products
# of the first 100 steps (C4 47 products a step, C5 23); the entries of a round one after another.
set -u
T=$1 ROUNDS=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd); mkdir -p "$OUT"
for r in $(seq 1 "$ROUNDS"); do for P in c4 c5; do for E in "$@"; do
  L=${E%%=*} REST=${E#*=}; V=${REST%%:*}; FL=""
  case $REST in *:*) FL=$(echo "${REST#*:}" | tr ',' ' ') ;; esac
  case $P in c4) FROM=4700 ;; c5) FROM=2300 ;; esac
  F=ktime-$P-$L-r$r
  "$HERE/run.sh" "$T" steps $P 1 300 "$F" "$V" -Dfortress.sb.time=true -Dfortress.sb.time.from=$FROM $FL; cp "$T/tmp/sb/out/$F.txt" "$OUT/"
  echo "$(date -u +%H:%M:%S) $F $(grep -a '^\[sb\] kernels from' "$OUT/$F.txt" | cut -c1-90) load $(cut -d' ' -f1 /proc/loadavg) $(tail -1 "$OUT/$F.txt")"
done; done; done
