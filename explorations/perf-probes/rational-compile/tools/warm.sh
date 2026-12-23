#!/bin/bash
# warm.sh <tree> <pristine caches> <out-dir> <marks classes> <copies> <program.fss> ...
# Each program <copies> times over, each copy under a name of its own, compiled one after another in one JVM.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
source "$HERE/setup.sh" "$1" ; PRISTINE=$2 OUT=$3 MARKS=$4 COPIES=$5 ; shift 5
mkdir -p "$OUT/tmp" "$OUT/src" "$OUT/classes" ; rm -rf "$OUT/caches" ; cp -a "$PRISTINE" "$OUT/caches" ; export FORTRESS_CACHES=$OUT/caches
CP=$("$TREE/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$OUT/classes" "$HERE/Warm.java"
FILES= ; for i in $(seq "$COPIES") ; do for p in "$@" ; do n=$(basename "$p" .fss)
    sed "s/^component $n\$/component ${n}Copy$i/" "$p" > "$OUT/src/${n}Copy$i.fss" ; FILES="$FILES $OUT/src/${n}Copy$i.fss" ; done ; done
( cd "$TREE/ProjectFortress" && one_jvm java $(grep -v '^#' "$TREE/bin/fortress_jvm_flags") -Xmx2g -Xss64m -Djava.io.tmpdir="$OUT/tmp" \
    -Dfile.encoding=UTF-8 -Dfortress.autohome="$TREE" -Dfortress.caches="$OUT/caches" -cp "$OUT/classes:$MARKS:$CP" Warm $FILES ) > "$OUT/run.txt" 2>&1
awk -F'\t' '$1=="@@PHASE" && $3 ~ /component\/typecheck$/ {split($4,a," "); body=a[2]} $1=="@@PHASE" && $3=="TypeCheckPhase" {split($4,a," "); tc=a[2]}
    $1=="@@PHASE" && $3=="CodeGenerationPhase" {split($4,a," "); gen=a[2]}
    $1=="@@WARM" {printf "%-26s %s  %s  check of the body, CPU ms %d, checker %d, code generator %d\n", $2, $3, $4, body, tc, gen}' "$OUT/run.txt"
