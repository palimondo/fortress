#!/bin/bash
# count.sh <tree> <pristine caches> <counters classes> <out-dir> <program.fss> ...
# One counted compile of each program; <out-dir>/<program>.txt keeps its marks and counters. table.py reads them.
HERE=$(cd "$(dirname "$0")" && pwd)
TREE=$1 PRISTINE=$2 CLASSES=$3 OUT=$4 ; shift 4 ; mkdir -p "$OUT"
for p in "$@" ; do n=$(basename "$p" .fss)
    R=$("$HERE/compile-one.sh" "$TREE" "$PRISTINE" "$OUT/work" "$CLASSES" "$p")
    awk '!s[$0]++' "$OUT/work/run.txt" > "$OUT/$n.txt" ; echo "$n $R" ; rm -rf "$OUT/work"
done
