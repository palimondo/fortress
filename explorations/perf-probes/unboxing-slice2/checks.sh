#!/bin/bash
# checks.sh <tree> <variant>...: for each variant compiled by libs.sh on the tree, overlay its jars into both
# programs' caches (run.sh overlay), then run both quick checks at FORTRESS_THREADS 1 and 4 (run.sh check):
# the values first (REPORT.md, section on the values).  The base variant takes no overlay.
set -u
T=$1; shift
R=$(cd "$(dirname "$0")" && pwd)/run.sh
for V in "$@"; do for P in c4 c5; do
  [ "$V" = base ] || "$R" "$T" overlay $P $V > /dev/null
  for N in 1 4; do
    echo "$(date -u +%H:%M:%S) $P $V t$N: $("$R" "$T" check $P $V $N | tr '\n' ' ') losses $(grep -o "step [12] loss [0-9.]*" "$T/tmp/ub2/out/run-$P-$V-t$N.txt" | head -2 | tr '\n' ' ')"
  done
done; done
