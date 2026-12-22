#!/bin/bash
# run-probe.sh <tree> <out-dir> [<shadow-classes-dir>] [-- <jvm options>]
#
# The count stage's checker run (explorations/coordinator/tools/checker-count/run.sh, step 2) over
# the library of <tree>, with this folder's StaticChecker, which prints a @@PHASE line with the
# thread's CPU time at each phase boundary, and with <shadow-classes-dir>, instrumented or patched
# classes, ahead of the build on the class path. Writes run.txt and table.txt into <out-dir>.
# CLG_TARGET names another component to check, by an absolute path or one under <tree>.
# Neither a gate stage nor a timed run by itself: it is the counting and profiling harness.
set -u
TREE=$1 ; OUT=$2 ; shift 2
SHADOW= ; [ $# -gt 0 ] && [ "$1" != -- ] && { SHADOW=$1 ; shift ; }
[ $# -gt 0 ] && [ "$1" = -- ] && shift
HERE=$(cd "$(dirname "$0")" && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$TREE FORTRESS_THREADS=1 ; unset JAVA_TOOL_OPTIONS
mkdir -p "$OUT/classes" ; rm -rf "$OUT/caches" ; mkdir -p "$OUT/caches"
CP=$("$TREE/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$OUT/classes" "$TREE/explorations/coordinator/tools/checker-count/WorldFlip.java" \
      "$HERE/shadow-src/com/sun/fortress/compiler/StaticChecker.java" > "$OUT/javac.txt" 2>&1 || { cat "$OUT/javac.txt" ; exit 1 ; }
S=$(date +%s)
( cd "$TREE" && java $(grep -v '^#' "$TREE/bin/fortress_jvm_flags") -Xmx4g -Xss64m -Djava.io.tmpdir="$OUT" \
     -Dfortress.caches="$OUT/caches" -Dfortress.analyzer.overload.cache=false "$@" \
     -cp "$OUT/classes:${SHADOW:+$SHADOW:}$CP" WorldFlip -stop check "${CLG_TARGET:-Library/FortressLibrary.fss}" ) > "$OUT/run.txt" 2>&1
echo "rc=$? seconds=$(( $(date +%s) - S ))" >> "$OUT/time.txt" ; tail -1 "$OUT/time.txt"
rm -rf "$OUT/caches"
