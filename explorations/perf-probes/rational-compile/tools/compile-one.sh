#!/bin/bash
# compile-one.sh <tree> <pristine caches> <out-dir> <shadow classes or -> <program.fss, absolute> [<jvm option> ...]
#
# One `fortress compile` of a program against the one library, as step 7 compiles it: from a fresh copy of
# <pristine caches>, a 2 GB heap, one thread; with <shadow classes>, copies of classes with marks or counters
# in them, ahead of the build on the class path; fortress.autohome names the tree, since Fortress else takes the
# library's sources of the tree that the first class folder lies in. Writes <out-dir>/run.txt; its last lines are the exit
# code and the seconds. RATIO_CWD names a folder to compile in, where the program imports others of its own.
# The caches copy stays in <out-dir>/caches for a run of the program.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
source "$HERE/setup.sh" "$1" ; PRISTINE=$2 OUT=$3 SHADOW=$4 PROGRAM=$5 ; shift 5
[ "$SHADOW" = - ] && SHADOW=
mkdir -p "$OUT/tmp" ; rm -rf "$OUT/caches" ; cp -a "$PRISTINE" "$OUT/caches"
export FORTRESS_CACHES=$OUT/caches
CP=$("$TREE/bin/fortress_classpath" | tail -1)
S=$(date +%s.%N)
( cd "${RATIO_CWD:-$TREE/ProjectFortress}" && one_jvm java $(grep -v '^#' "$TREE/bin/fortress_jvm_flags") -Xmx2g -Xss64m -Djava.io.tmpdir="$OUT/tmp" \
    -Dfile.encoding=UTF-8 -Dfortress.autohome="$TREE" -Dfortress.caches="$OUT/caches" "$@" -cp "${SHADOW:+$SHADOW:}$CP" com.sun.fortress.Shell compile "$PROGRAM" ) > "$OUT/run.txt" 2>&1
echo "rc=$? seconds=$(echo "$(date +%s.%N) - $S" | bc | cut -c1-6)" | tee -a "$OUT/run.txt"
