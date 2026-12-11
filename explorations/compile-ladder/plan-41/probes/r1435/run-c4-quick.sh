#!/bin/bash
# run-c4-quick.sh <tree> <label>: decision D's compiled mode (plan-40/decision-d/run.sh, "compiled") for the quick check only:
# C4's files laid out in <tree>/tmp/c4q-<label>/w/src (outputs in <tree>/tmp/c4q-<label>/out, each ended by rc=), a private copy of the tree's caches-one, then
# FORTRESS_LIBRARY=one fortress link MicroGptFlatQuick.fss and fortress run MicroGptFlatQuick at FORTRESS_THREADS=1.
set -u
T=$(cd "$1" && pwd) || exit 2; L=$2
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1} TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
R=$T/tmp/c4q-$L; S=$R/w/src; O=$R/out; rm -rf "$R"; mkdir -p "$S" "$O"
ln -sfn "$T/explorations/apl" "$R/apl"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$T"/explorations/run-c4/src/{FlatArrays,FlatData,MicroGptFlat}.fs[si] "$T"/explorations/run-c4/src/MicroGptFlatQuick.fss "$S/"
C=$R/caches-one; cp -a "$T/default_repository/caches-one" "$C"
P=MicroGptFlatQuick
( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1500 "$T/bin/fortress" link "$P.fss" ) > "$O/link-$P.txt" 2>&1
echo "rc=$?" >> "$O/link-$P.txt"
( cd "$S" && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" timeout -k 10 1500 "$T/bin/fortress" run "$P" ) > "$O/run-$P.txt" 2>&1
echo "rc=$?" >> "$O/run-$P.txt"
