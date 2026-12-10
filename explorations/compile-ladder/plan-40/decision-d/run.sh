#!/bin/bash
# run.sh <tree> [walk] [check] [compiled]: decision D's sized C4 (this folder's seven files) laid out as
# explorations/run-c4/src is, in <tree>/tmp/decision-d/w/src, with ../../apl and ../../run-c reaching the
# tree's weights, corpus and goldens; then, as asked (all three by default):
#   walk      the quick check MicroGptFlatQuick and the five training steps MicroGptFlat under walk,
#             each from an empty private cache;
#   check     F-58's count command (compile-ladder/plan-31/probes/model-closure/run.sh check) over
#             FlatArrays, FlatData, MicroGptFlat and MicroGptFlatQuick, counted by
#             plan-39/probes/static-hyperparameters/sites.py;
#   compiled  FORTRESS_LIBRARY=one: fortress link, then fortress run, of MicroGptFlatQuick and of
#             MicroGptFlat, with a private copy of the tree's default_repository/caches-one (its 14 jars).
# Outputs under <tree>/tmp/decision-d/out, each ended by rc=.  Run from anywhere, after nothing else.
set -u
T=$(cd "$1" && pwd) || exit 2; shift; WHAT="${*:-walk check compiled}"
HERE=$(cd "$(dirname "$0")" && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1} TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
R=$T/tmp/decision-d; S=$R/w/src; O=$R/out; rm -rf "$R/w"; mkdir -p "$S" "$O"
ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$HERE"/*.fsi "$HERE"/*.fss "$S/"
for w in $WHAT; do case $w in
  walk) for P in MicroGptFlatQuick MicroGptFlat; do
          C=$(mktemp -d "$R/caches-XXXX"); printf '\0\0\0\0' > "$C/global.map"; start=$(date +%s)
          ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 900 "$T/bin/fortress" "$P.fss" < /dev/null ) > "$O/walk-$P.txt" 2>&1
          echo "rc=$? secs=$(( $(date +%s) - start ))" >> "$O/walk-$P.txt"; rm -rf "$C"
        done ;;
  check) rm -rf "$O/check"
        ( cd "$T" && bash explorations/compile-ladder/plan-31/probes/model-closure/run.sh check "$O/check" "$S" \
            "$T/Library/FortressLibrary.fss" FlatArrays.fss FlatData.fss MicroGptFlat.fss MicroGptFlatQuick.fss ) > "$O/check.txt" 2>&1
        python3 "$T/explorations/compile-ladder/plan-39/probes/static-hyperparameters/sites.py" "$O/check/run.txt" > "$O/sites.txt"
        echo "crashes $(grep -c DECL-CRASH "$O/check/run.txt")" >> "$O/sites.txt" ;;
  compiled) C=$R/caches-one; rm -rf "$C"; cp -a "$T/default_repository/caches-one" "$C"
        for P in MicroGptFlatQuick MicroGptFlat; do
          ( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" link "$P.fss" ) > "$O/link-$P.txt" 2>&1
          echo "rc=$?" >> "$O/link-$P.txt"
          ( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1200 "$T/bin/fortress" run "$P" ) > "$O/run-$P.txt" 2>&1
          echo "rc=$?" >> "$O/run-$P.txt"
        done ;;
esac; done
