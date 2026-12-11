#!/bin/bash
# Runs each compiled test that a list names (default: sample.txt beside this script) under the one library, on a
# base build's code (default /home/user/fortress-base40b, at eaf3b4ebc5), one JVM per test, with the harness's own
# verdict.  The base build's compiler_tests/ and caches-one/ are copied first into the calling worktree's
# tmp/onesample, so nothing is written under the base build.  One line per test goes to tmp/onesample/results.txt,
# and each test's whole output to tmp/onesample/out/.  Section 3.2 of REPORT.md beside it.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
W=$(git -C "$HERE" rev-parse --show-toplevel)
LIST=${1:-$HERE/sample.txt}
B=${2:-/home/user/fortress-base40b}
S=$W/tmp/onesample; mkdir -p $S/out
[ -d $S/compiler_tests ] || cp -a $B/ProjectFortress/compiler_tests $S/compiler_tests
[ -d $S/caches-one ] || cp -a $B/default_repository/caches-one $S/caches-one
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_THREADS=1 TMPDIR=$W/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$W/tmp" FORTRESS_LIBRARY=one
unset JAVA_TOOL_OPTIONS
OLD=$W/explorations/coordinator/tools/old-fortress.sh
for t in $(cat "$LIST"); do
  n=$(basename $t .test)
  [ -f $S/out/$n.txt ] && continue
  start=$(date +%s)
  nice -n 19 $OLD $B $S/caches-one junit $S/$t > $S/out/$n.part 2>&1
  rc=$?
  end=$(date +%s)
  mv $S/out/$n.part $S/out/$n.txt
  v=$(grep -E '^(OK|FAILURES|Tests run)' $S/out/$n.txt | tail -1)
  echo "$t	rc=$rc	$((end-start))s	$v" >> $S/results.txt
done
echo DONE >> $S/results.txt
