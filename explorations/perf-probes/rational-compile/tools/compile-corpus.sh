#!/bin/bash
# compile-corpus.sh <tree> <library: one|prelude> <pristine caches> <out-dir> <list> [<shadow classes>]
# Every program of <list> compiled by <tree>'s compiler in one JVM (Compiles.java), from a copy of <pristine caches>.
# <out-dir>/texts holds what each compile printed, <out-dir>/caches/bytecode_cache the jars, <out-dir>/run.txt the
# exit codes and the CPU milliseconds. compare-compiles.sh compares two such folders.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
source "$HERE/setup.sh" "$1" ; LIB=$2 PRISTINE=$3 OUT=$4 LIST=$5 SHADOW=${6:-}
[ "$LIB" = one ] || unset FORTRESS_LIBRARY
rm -rf "$OUT" ; mkdir -p "$OUT/tmp" "$OUT/classes" ; cp -a "$PRISTINE" "$OUT/caches" ; export FORTRESS_CACHES=$OUT/caches
CP=$("$TREE/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$OUT/classes" "$HERE/Compiles.java"
( cd "$TREE/ProjectFortress" && one_jvm java $(grep -v '^#' "$TREE/bin/fortress_jvm_flags") -Xmx4g -Xss64m -Djava.io.tmpdir="$OUT/tmp" -Dfile.encoding=UTF-8 \
    -Dfortress.autohome="$TREE" -Dfortress.caches="$OUT/caches" -cp "$OUT/classes:${SHADOW:+$SHADOW:}$CP" Compiles "$OUT/texts" "$LIST" ) > "$OUT/run.txt" 2> "$OUT/err.txt"
echo "rc=$?" >> "$OUT/run.txt"
# a failed compile leaves a jar without its end, which no reader opens
for j in "$OUT"/caches/bytecode_cache/*.jar ; do python3 -I -c 'import sys, zipfile; sys.exit(not zipfile.is_zipfile(sys.argv[1]))' "$j" || { echo "unfinished $(basename "$j")" >> "$OUT/run.txt" ; rm "$j" ; } ; done
tail -2 "$OUT/run.txt" ; rm -rf "$OUT/tmp"
