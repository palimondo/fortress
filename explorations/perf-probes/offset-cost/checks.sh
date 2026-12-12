#!/bin/bash
# checks.sh <tree> <prog>:<variant>...: (a copy of perf-probes/sized-bounds/checks.sh that reads $OCR/out) the values first: each program's quick check, compiled, under each
# variant at one and four threads (run.sh check; an untimed run, so NOWAIT), then its lines beside the floor's
# own run at the same thread count (<prog without g>, variant base), the machine, variant, total and JVM
# lines and the "(… ms)" cut: "same" where no line differs.  One line each.
T=$1; shift
HERE=$(cd "$(dirname "$0")" && pwd); O=${OCR:-$T/tmp/oc}/out; export NOWAIT=1
cut_ () { grep -a -v '^machine:\|^variant \|^total \|^\[ub\|^\[sb\|_JAVA_OPTIONS' "$1" | sed 's/ ([0-9]* ms)//'; }
for E in "$@"; do P=${E%%:*} V=${E#*:}; for N in 1 4; do
  B=${P%g}
  [ -s "$O/run-$B-base-t$N.txt" ] || "$HERE/run.sh" "$T" check $B base $N > /dev/null
  R=$("$HERE/run.sh" "$T" check $P $V $N)
  if diff <(cut_ "$O/run-$B-base-t$N.txt") <(cut_ "$O/run-$P-$V-t$N.txt") > /dev/null; then D=same; else D=DIFFERENT; fi
  echo "$(date -u +%H:%M:%S) $P $V t$N $R lines against the floor's: $D"
done; done
