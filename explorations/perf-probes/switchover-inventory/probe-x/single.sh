#!/bin/bash
# single.sh <tree> <worker> <n workers> <list>: each .test of the list whose index mod n is worker, in a JVM of its
# own (fortress junit), FORTRESS_LIBRARY=one, one private copy of caches-one for the worker, FORTRESS_THREADS=4.
set -u
TREE=$1; W=$2; N=$3; LIST=$4
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS
C="$TREE/tmp/px/caches-single$W"; rm -rf "$C"; cp -a "$TREE/default_repository/caches-one" "$C"
mkdir -p "$TREE/tmp/px/tt-single$W"
export FORTRESS_LIBRARY=one FORTRESS_HOME="$TREE" FORTRESS_CACHES="$C" FORTRESS_THREADS=4 TMPDIR="$TREE/tmp/px/tt-single$W"
export JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$TREE/tmp/px/tt-single$W -Dfortress.caches=$C"
cd "$TREE/ProjectFortress"
i=0
while read -r t; do
  if [ $((i % N)) -eq "$W" ]; then echo "#### $t"; timeout -k 5 600 ../bin/fortress junit "$t" 2>&1; echo "#### END rc=$?"; fi
  i=$((i+1))
done < "$LIST"
