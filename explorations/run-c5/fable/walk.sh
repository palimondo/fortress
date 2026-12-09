#!/bin/bash
# walk.sh <tree> <form folder> [<program>]: runs <program>.fss (MicroGptQuick by default, the 7 checks against the
# goldens; MicroGptAgainstC4 for the 14 checks beside C4 on the same inputs; MicroGpt for the five training steps)
# under walk on <tree>, from a scratch folder laid out as explorations/run-c4/src is: the library candidate (lib/),
# the model and its data from <form folder> (src/, or the short form expanded by expand.py), the two checks
# (check/), C4's files and C5's AdamC4 shim beside each other, with ../../apl and ../../run-c reaching the tree's
# weights, corpus and goldens. A fresh private caches folder each run. Output to <tree>/tmp/c5f/<form>/<program>.txt,
# ended by rc=.  The running form's MicroGptQuick also runs in place: explorations/coordinator/tools/mg-run.sh.
T=$(cd "$1" && pwd) || exit 2; HERE=$(cd "$(dirname "$0")" && pwd)
F=$(cd "${2:-$HERE/src}" && pwd) || exit 2; P=${3:-MicroGptQuick}
R=$T/tmp/c5f/$(basename "$F"); S=$R/w/src; rm -rf "$S"; mkdir -p "$S"
ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$T"/explorations/run-c5/src/AdamC4.fs[si] "$S/"
cp "$HERE"/lib/*.fs[si] "$F"/*.fs[si] "$HERE"/check/*.fss "$S/"
C=$(mktemp -d "$R/caches-XXXX"); printf '\0\0\0\0' > "$C/global.map"
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1}
unset FORTRESS_LIBRARY
start=$(date +%s)
( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1500 "$T/bin/fortress" "$P.fss" < /dev/null ) > "$R/$P.txt" 2>&1
echo "rc=$? secs=$(( $(date +%s) - start ))" >> "$R/$P.txt"
rm -rf "$C"
