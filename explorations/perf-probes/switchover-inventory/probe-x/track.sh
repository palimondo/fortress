#!/bin/bash
# track.sh <tree> <class> <label> <library: one|prelude>: one compiled JUnit track's class (CompilerJUTest,
# OtherCompilerJUTest, LibraryJUTest) run as build.xml's fastTrack runs it, with a private caches folder
# <tree>/tmp/px/caches-<label> made from caches-one (or caches); its output to standard output. Probe X.
set -u
TREE=$1; CLS=$2; LABEL=$3; LIB=$4
cd "$TREE"
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS
mkdir -p "$TREE/tmp/px/tt-$LABEL"
C="$TREE/tmp/px/caches-$LABEL"
rm -rf "$C"
if [ "$LIB" = one ]; then cp -a "$TREE/default_repository/caches-one" "$C"; export FORTRESS_LIBRARY=one;
else cp -a "$TREE/default_repository/caches" "$C"; export FORTRESS_LIBRARY=; fi
export FORTRESS_HOME="$TREE" FORTRESS_CACHES="$C" FORTRESS_THREADS=4
export JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$TREE/tmp/px/tt-$LABEL" TMPDIR="$TREE/tmp/px/tt-$LABEL"
CP=$(CLASSPATH= "$TREE/bin/fortress_classpath")
echo "LIB=$LIB CLASS=$CLS CACHES=$C"
echo "CP_HEAD=${CP%%:*}"
date
time java -Xmx768m -Xss32m -Djava.io.tmpdir="$TREE/tmp/px/tt-$LABEL" -Dfortress.junit.reset=false -Dfortress.caches="$C" \
  -cp "$CP" com.sun.fortress.tests.unit_tests.$CLS
