#!/bin/bash
# run.sh ROW FILE: walks one program from its own folder; one line: row, file, exit status, first line that names a failure
H=/tmp/claude-0/s/942566632896/scratchpad/positive-rows
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_HOME=/home/user/fortress FORTRESS_THREADS=1 FORTRESS_CACHES=$H/caches TMPDIR=$H/tmp JAVA_FLAGS="-Xmx2g -Xss64m -Dfortress.caches=$H/caches -Djava.io.tmpdir=$H/tmp"
unset JAVA_TOOL_OPTIONS
o=$H/out/$1-$(basename $2 .fss).txt; cd "$(dirname $2)" && timeout 90 nice $FORTRESS_HOME/bin/fortress $(basename $2) > $o 2>&1; rc=$?
printf '%s\t%s\t%s\t%s\n' $1 $(basename $2) $rc "$(grep -m1 -i -E 'error|fail|exception|cannot|undefined|not defined|invalid' $o | cut -c1-230)" >> $H/results.tsv
