#!/bin/bash
# checks.sh <tree> <variant>...: the values first (PLAN.md, section 2, item 1): both programs' quick checks,
# compiled, under each variant at one and four threads (run.sh check), then StoreCheck compiled (run.sh
# storecheck), one line each.
T=$1; shift
HERE=$(cd "$(dirname "$0")" && pwd)
for V in "$@"; do for N in 1 4; do for P in c4 c5; do
  echo "$(date -u +%H:%M:%S) $P $V t$N $("$HERE/run.sh" "$T" check $P $V $N)"
done; done
  echo "$(date -u +%H:%M:%S) storecheck $V $("$HERE/run.sh" "$T" storecheck $V)"
done
