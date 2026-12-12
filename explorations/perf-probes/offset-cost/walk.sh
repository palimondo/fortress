#!/bin/bash
# walk.sh: the offset-cost probe's run of OffsetErrorCheck under walk (REPORT.md beside this file): on the floor's library, then with offset-plain.patch applied to the tree's
# Library/FortressLibrary.fss for the run (its date kept), each with a private caches folder of its own
T=/home/user/fortress-ub3; H=/home/user/fortress-offcost/explorations/perf-probes/offset-cost; W=/home/user/fortress-offcost/tmp/walk
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=1 TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY
rm -rf $W; mkdir -p $W/src; cp $H/OffsetErrorCheck.fss $W/src/
run () { ( cd $W/src && FORTRESS_CACHES=$W/caches-$1 timeout -k 10 1800 nice -n 19 $T/bin/fortress OffsetErrorCheck.fss ) > $W/walk-$1.txt 2>&1; echo "rc=$?" >> $W/walk-$1.txt; echo "$1: $(grep 'VERDICT\|^rc=' $W/walk-$1.txt | tr '\n' ' ')"; }
run floor
touch -r $T/Library/FortressLibrary.fss $W/FL.date
( cd $T && git apply $H/offset-plain.patch ) || exit 1
run L
( cd $T && git apply -R $H/offset-plain.patch ) || { echo "could not take the patch off" ; exit 1; }
touch -r $W/FL.date $T/Library/FortressLibrary.fss
( cd $T && git diff --stat -- Library/FortressLibrary.fss | tail -1 )
