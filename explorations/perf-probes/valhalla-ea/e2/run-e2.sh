#!/bin/bash
# E2's timed runs: explorations/cc64-stress/CC64MandelbrotStoredBench, compiled against the one library, run through
# AllocProbe (per-sweep allocation) in six variants, interleaved round by round, one JVM at a time, nice -n 19:
#   j25        JDK 25, the classes as compiled
#   j25coh     JDK 25 with -XX:+UseCompactObjectHeaders (JDK 28 EA's default), the classes as compiled
#   j28np      JDK 28 EA without --enable-preview, the classes as compiled
#   j28        JDK 28 EA with --enable-preview, the classes as compiled
#   j28conv    the same, with CC64 and its three superclasses converted to value classes (ToValue), first on the path
#   j28convld  the same, and the component class raised to 72.65535 with LoadableDescriptors naming CC64
# Usage (from the tree's root, after the setup lines): [STOPN=n] [OUTD=name] run-e2.sh <jdk28 home> <e2 scratch dir> <rounds> [variants...]
# STOPN ends each JVM after n sample lines (AllocProbe's -Dallocprobe.stop); else each runs the benchmark's 45 s budget.
set -u
J28=$1 E=$2 ROUNDS=$3; shift 3
J25=/usr/lib/jvm/java-25-openjdk-amd64
VARIANTS=("$@"); [ ${#VARIANTS[@]} -eq 0 ] && VARIANTS=(j25 j25coh j28np j28 j28conv j28convld)
TD=$PWD/tmp
BASE="$(FORTRESS_LIBRARY=one bin/run_classpath)"
OUTD=${OUTD:-bench}; STOPF=""; [ -n "${STOPN:-}" ] && STOPF="-Dallocprobe.stop=$STOPN"
mkdir -p "$E/$OUTD"
for r in $(seq 1 "$ROUNDS"); do
  for v in "${VARIANTS[@]}"; do
    case $v in
      j25)       JH=$J25; F="";                          PRE="" ;;
      j25coh)    JH=$J25; F="-XX:+UseCompactObjectHeaders"; PRE="" ;;
      j28np)     JH=$J28; F="";                          PRE="" ;;
      j28)       JH=$J28; F="--enable-preview";          PRE="" ;;
      j28conv)   JH=$J28; F="--enable-preview";          PRE="$E/convbench:" ;;
      j28convld) JH=$J28; F="--enable-preview";          PRE="$E/ld-bench:$E/convbench:" ;;
    esac
    ( cd explorations/cc64-stress && FORTRESS_LIBRARY=one nice -n 19 "$JH/bin/java" $F -Xmx4g -Xss64m -Djava.io.tmpdir=$TD \
        $STOPF -Dfile.encoding=UTF-8 -cp "$PRE$E/probe:$BASE" AllocProbe CC64MandelbrotStoredBench ) > "$E/$OUTD/$v-$r.txt" 2>&1
    grep -q '^PASS\|^STOP after' "$E/$OUTD/$v-$r.txt" || echo "FAILED $v round $r"
  done
done
for v in "${VARIANTS[@]}"; do
  echo "== $v"
  python3 -I explorations/perf-probes/bench-stats.py "$E/$OUTD/$v"-*.txt | grep -v 'ventiles\|pass (dropped'
  for f in "$E/$OUTD/$v"-*.txt; do
    grep '^stored alloc ' "$f" | python3 -I -c '
import sys, statistics
v = [int(x.split()[3]) for x in sys.stdin][50:]
print("  %s steady alloc (sweeps 50 on, n %d): median %d bytes, min %d, max %d" % (sys.argv[1], len(v), statistics.median_low(v), min(v), max(v)))' "$(basename "$f")"
  done
done
