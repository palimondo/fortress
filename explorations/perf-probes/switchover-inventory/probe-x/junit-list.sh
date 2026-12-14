#!/bin/bash
# junit-list.sh <tree> <label> <list of .test paths under ProjectFortress/>: one fortress junit JVM over the list,
# FORTRESS_LIBRARY=one, a fresh private copy of the tree's caches-one, FORTRESS_THREADS=4, as the tracks run.
set -u
TREE=$1; LABEL=$2; LIST=$3
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS
C="$TREE/tmp/px/caches-$LABEL"; rm -rf "$C"; cp -a "$TREE/default_repository/caches-one" "$C"
mkdir -p "$TREE/tmp/px/tt-$LABEL"
export FORTRESS_LIBRARY=one FORTRESS_HOME="$TREE" FORTRESS_CACHES="$C" FORTRESS_THREADS=4 TMPDIR="$TREE/tmp/px/tt-$LABEL"
export JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$TREE/tmp/px/tt-$LABEL -Dfortress.caches=$C"
cd "$TREE/ProjectFortress"
time ../bin/fortress junit $(cat "$LIST")
