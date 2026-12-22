#!/bin/bash
# e11-helper.sh: a helper class edited under a compiled program: a method renamed at the same signature, then a method
# with another result type. The helper class is the probe's own, on the class path before the base build's classes.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
fresh h "$X/c/warm" ; H=$X/hcls ; mkdir -p "$X/bound" ; cd "$X/bound" ; cp "$P/helper/Bound.fss" .
CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/h "$BASE/bin/fortress_classpath" | tail -1)
helper () { rm -rf "$H" "$X/hsrc" ; mkdir -p "$H" "$X/hsrc" ; echo "package com.sun.fortress.nativeHelpers; public class ProbeOps { $1 }" > "$X/hsrc/ProbeOps.java"
  echo "-- ProbeOps: $1" ; javac -nowarn -cp "$CP" -d "$H" "$X/hsrc/ProbeOps.java" 2>&1 | grep -v JAVA_OPT ; }
c () { echo '$ fortress compile Bound.fss' ; FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/h java $FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches=$X/c/h -cp "$H:$CP" com.sun.fortress.Shell compile Bound.fss 2>&1 | grep -v JAVA_OPT | cut -c1-220 | head -5 ; echo "[exit ${PIPESTATUS[0]}]" ; }
r () { echo '$ fortress run Bound' ; MORE_PATH=$H FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/h JAVA_FLAGS="$FLAGS" "$BASE/bin/fortress" run Bound 2>&1 | grep -v "JAVA_OPT\|^\s*at " | cut -c1-220 | head -4 ; echo "[exit ${PIPESTATUS[0]}]" ; }
helper 'public static int pick(int n) { return n + 1; }' ; c ; r
helper 'public static int choose(int n) { return n + 1; }' ; c ; r
echo "-- the same helper, from a folder without the program's entries" ; rm -f "$X"/c/h/*/Bound* "$X"/c/h/*/*/Bound* ; c
rm -f "$X"/c/h/*/Bound* ; helper 'public static int pick(int n) { return n + 1; }' ; c ; r
helper 'public static long pick(int n) { return n + 1; }' ; c
