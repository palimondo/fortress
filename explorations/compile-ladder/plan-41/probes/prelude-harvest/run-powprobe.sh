#!/bin/bash
# Compiles and runs PowProbe.fss on a base build's code (default /home/user/fortress-base40b, at eaf3b4ebc5),
# first against the compiler's prelude, then against the one library, each with a private caches folder under
# the calling worktree's tmp/powprobe.  Section 3.1 of REPORT.md beside it.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
W=$(git -C "$HERE" rev-parse --show-toplevel)
B=${1:-/home/user/fortress-base40b}
OUT=$W/tmp/powprobe; mkdir -p $OUT; cp "$HERE/PowProbe.fss" $OUT/; cd $OUT
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp"
unset JAVA_TOOL_OPTIONS
OLD=$W/explorations/coordinator/tools/old-fortress.sh
echo "== prelude"; nice -n 19 $OLD $B $OUT/caches-prelude compile PowProbe.fss; nice -n 19 $OLD $B $OUT/caches-prelude run PowProbe
[ -d $OUT/caches-one ] || cp -a $B/default_repository/caches-one $OUT/caches-one
echo "== one library"; FORTRESS_LIBRARY=one nice -n 19 $OLD $B $OUT/caches-one compile PowProbe.fss; FORTRESS_LIBRARY=one nice -n 19 $OLD $B $OUT/caches-one run PowProbe
