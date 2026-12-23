#!/bin/bash
# harness-one.sh <scratch-dir> <file.fss>... : rung C's harness-one.sh (explorations/compile-ladder/
# rung-interp-coercion/, itself rung I's shape): the testSystem harness (SystemJUTest, the class build.xml's
# testSystem shards run) over a directory holding only the named test files, with the JVM settings of
# build.xml's systemShard macro and a private cache. Run from FORTRESS_HOME with explorations/experiment/env.sh.
#
# The scratch directory is deleted when the call starts and when it ends. The private cache is the folder
# <scratch-dir>.cache beside it, kept between calls: an entry of it is named by what it was made from
# (repository/Fingerprint.java), so none of another build or of other sources is ever found. COLD_CACHE=1 empties it first.
set -u
S=$(realpath -m -- "${1:?scratch dir}") ; shift
FH=${FORTRESS_HOME:?}
C=$S.cache
rm -rf "$S" ; mkdir -p "$S/tests" "$S/tmp"
[ -n "${COLD_CACHE:-}" ] && rm -rf "$C"
[ -d "$C" ] && CACHE=filled || CACHE=empty
mkdir -p "$C"
for f in "$@" ; do cp "$f" "$S/tests/" ; done
CP=$("$FH/bin/fortress_classpath" 2>/dev/null | tail -1)
echo "# harness-one $(date -u +%FT%TZ); tree $(git -C "$FH" rev-parse --short HEAD); nproc=$(nproc); load $(cut -d' ' -f1-3 /proc/loadavg); $(java -version 2>&1 | head -1); FORTRESS_THREADS=4; cache $CACHE"
cd "$FH/ProjectFortress" && FORTRESS_THREADS=4 FORTRESS_JUNIT_VERBOSE=1 FORTRESS_CACHES="$C" \
  java $(grep -v '^#' "$FH/bin/fortress_jvm_flags") -Xmx768m -Xss32m -Djava.io.tmpdir="$S/tmp" -Dfortress.caches="$C" -Dtests="$S/tests" \
       -Dfile.encoding=UTF-8 -cp "$CP" com.sun.fortress.tests.unit_tests.SystemJUTest 2>&1 | grep -v '^\s*at ' | sed "s#$FH/##g"
RC=${PIPESTATUS[0]}
echo "exit=$RC"
rm -rf "$S"
