#!/bin/bash
# count-compile.sh <prelude|one> <caches-dir> <out-file> <program.fss | list.txt> [<shadow-classes>]
#
# One `fortress compile` in one JVM at nice 19, with the counters of the probe
# explorations/perf-probes/checker-library-growth ahead of the base build on the class path.
# Given a .txt file, it compiles every program that the file names, in the current folder, in that one JVM.
# <shadow-classes> is a folder that the probe's tools/build-shadow.sh made (-i); without it, only the lines of
# the checker's CPU time (@@PHASE) are printed. BASE names the build (default /home/user/fortress-base42d).
# Nothing in the build's tree changes. sums.py reads the output.
set -u
LIB=$1 CACHES=$2 OUT=$3 WHAT=$4 SHADOW=${5:-}
HERE=$(cd "$(dirname "$0")" && pwd) ; E=$HERE/../.. ; T=${BASE:-/home/user/fortress-base42d}
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=1 FORTRESS_CACHES=$CACHES ; unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS
[ "$LIB" = one ] && export FORTRESS_LIBRARY=one
mkdir -p "$CACHES" "$OUT.classes" ; CP=$("$T/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$OUT.classes" "$E/reviews/disk-caches-2026-12-22/scripts/BatchCompile.java" \
      "$E/perf-probes/checker-library-growth/tools/shadow-src/com/sun/fortress/compiler/StaticChecker.java" || exit 1
case $WHAT in *.txt) RUN="BatchCompile $WHAT" ;; *) RUN="com.sun.fortress.Shell compile $WHAT" ;; esac
TIMEFORMAT='TIME real %R user %U sys %S'
{ time nice -n 19 java $(grep -v '^#' "$T/bin/fortress_jvm_flags") -Xmx3g -Xss64m -Dfile.encoding=UTF-8 -Djava.io.tmpdir="$OUT.classes" \
    -Dfortress.caches="$CACHES" -cp "$OUT.classes:${SHADOW:+$SHADOW:}$CP" $RUN > "$OUT" 2>&1 ; } 2>> "$OUT.time"
tail -1 "$OUT.time"
