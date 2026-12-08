#!/bin/bash
# walk.sh <tree> <Program> [threads]: runs one of this folder's quick checks under walk on <tree>, from
# <tree>/tmp/c4s/w/src, a folder laid out as explorations/run-c4/src is: C4's six model files and this folder's
# files beside each other, with ../../apl and ../../run-c reaching the tree's weights, corpus and goldens.
# A fresh private caches folder each run, as explorations/coordinator/tools/mg-run.sh does. Output to
# <tree>/tmp/c4s/<Program>.txt, ended by rc=.
T=$(cd "$1" && pwd) || exit 2; P=$2; HERE=$(cd "$(dirname "$0")" && pwd)
R=$T/tmp/c4s; S=$R/w/src; mkdir -p "$S"
ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$S/"
cp "$HERE"/*.fss "$HERE"/*.fsi "$S/"
C=$(mktemp -d "$R/caches-$P-XXXX"); printf '\0\0\0\0' > "$C/global.map"
export FORTRESS_HOME=$T FORTRESS_THREADS=${3:-1}
unset FORTRESS_LIBRARY
start=$(date +%s)
( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" "$P.fss" < /dev/null ) > "$R/$P.txt" 2>&1
echo "rc=$? secs=$(( $(date +%s) - start ))" >> "$R/$P.txt"
rm -rf "$C"
