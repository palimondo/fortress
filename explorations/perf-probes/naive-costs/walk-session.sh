#!/bin/bash
# walk-session.sh <rounds> <out-dir> <variant>=<tree> ...: walk's three quick checks (the tree's own
# explorations/coordinator/tools/mg-run.sh, from empty private caches) for the naive-costs probe (REPORT.md
# beside this file): each round runs FORTRESS_THREADS 1 and 4, and at each the variants in the order given.
# The program lines of each mg-run.sh go to <out-dir>/walk-<variant>-t<n>-r<round>.txt; the checks' own
# outputs stay under <tree>/tmp/naive-walk/.  Waits first while another agent's mg-run.sh or checker-count
# runs (pgrep), for at most 30 minutes.  FIRST_ROUND=<k> numbers the rounds from k (default 1).
set -u
ROUNDS=$1 OUT=$2; shift 2; mkdir -p "$OUT"
R0=${FIRST_ROUND:-1}
for r in $(seq "$R0" $((R0 + ROUNDS - 1))); do for N in 1 4; do for VT in "$@"; do
  V=${VT%%=*} T=${VT#*=}; L=walk-$V-t$N-r$r; n=0
  while pgrep -f 'mg-run.sh|checker-count' > /dev/null && [ $n -lt 1800 ]; do sleep 10; n=$((n + 10)); done
  { echo "variant $V tree $T threads $N round $r waited ${n}s load '$(cut -d' ' -f1-3 /proc/loadavg)'"
    MG_LAST=none "$T/explorations/coordinator/tools/mg-run.sh" "$T/tmp/naive-walk/$L" "$L" "$N"
    echo "rc=$? load after '$(cut -d' ' -f1-3 /proc/loadavg)'"; } > "$OUT/$L.txt" 2>&1
  echo "$(date -u +%H:%M:%S) $L $(tail -1 "$OUT/$L.txt")"
done; done; done
