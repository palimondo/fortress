#!/bin/bash
# quick.sh <tree> [<C5 folder>] [<check folder>]: runs C5's quick check, MicroGptC5Quick.fss of <check folder>, under
# walk on <tree>, from <tree>/tmp/c5/w/src, a folder laid out as explorations/run-c4/src is: C4's six model files
# (<tree>/explorations/run-c4/src), C5's model, vocabulary and data from <C5 folder>, and the check's files
# (MicroGptC5Quick and AdamC4) beside each other, with ../../apl and ../../run-c reaching the tree's weights,
# corpus and goldens. Both folders default to this script's src/; for the split variant, name split/src (or
# split/short) and split/src. A fresh private caches folder each run. Output to <tree>/tmp/c5/MicroGptC5Quick.txt,
# ended by rc=.
# The folders: short/, split/short/ and hybrid/short/ hold each variant's shortest form, as the language should allow
# it; src/, split/src/ and hybrid/src/ the form that walk runs and the compiled checker accepts.
T=$(cd "$1" && pwd) || exit 2; HERE=$(cd "$(dirname "$0")" && pwd)
F=$(cd "${2:-$HERE/src}" && pwd) || exit 2; Q=$(cd "${3:-$HERE/src}" && pwd) || exit 2
R=$T/tmp/c5; S=$R/w/src; rm -rf "$S"; mkdir -p "$S"
ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$S/"
cp "$F"/{ArraysC5,DataC5,MicroGptC5}.fs[si] "$S/"; cp "$Q"/{MicroGptC5Quick.fss,AdamC4.fss,AdamC4.fsi} "$S/"
C=$(mktemp -d "$R/caches-XXXX"); printf '\0\0\0\0' > "$C/global.map"
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1}
unset FORTRESS_LIBRARY
start=$(date +%s)
( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" MicroGptC5Quick.fss < /dev/null ) > "$R/MicroGptC5Quick.txt" 2>&1
echo "rc=$? secs=$(( $(date +%s) - start ))" >> "$R/MicroGptC5Quick.txt"
rm -rf "$C"
