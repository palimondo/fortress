#!/bin/bash
# A probe of R-1436 (plan-41/probes/r1436): lays out nothing; run it on a folder laid out as explorations/run-c5/fable/walk.sh lays one out.
# c5-compiled.sh <tree> <src dir>: with FORTRESS_LIBRARY=one, compile ArrayAlgebra, MicroGptData, MicroGpt, link and run MicroGptQuick, one library
T=$1; S=$2
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=1 TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS
export FORTRESS_LIBRARY=one
cd "$S" || exit 2
for c in ArrayAlgebra MicroGptData MicroGpt; do echo "== compile $c"; nice -n 19 "$T/bin/fortress" compile $c.fss 2>&1 | grep -v '^Picked up'; echo "rc=${PIPESTATUS[0]}"; done
echo "== link MicroGptQuick"; nice -n 19 "$T/bin/fortress" link MicroGptQuick.fss 2>&1 | grep -v '^Picked up'; echo "rc=${PIPESTATUS[0]}"
echo "== run MicroGptQuick"; nice -n 19 "$T/bin/fortress" run MicroGptQuick 2>&1 | grep -v '^Picked up'; echo "rc=${PIPESTATUS[0]}"
