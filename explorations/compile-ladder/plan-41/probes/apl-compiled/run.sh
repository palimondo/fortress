#!/bin/bash
# run.sh <tree> [hack]: the APL program (the tree's explorations/apl/mg) compiled on the one library, laid out
# as explorations/apl/mg is, in <tree>/tmp/apl-compiled/x/mg, with ../reference and ../../run-c reaching the
# tree's weights, corpus and goldens; with "hack", r1435-program-hack.patch beside this file applied to the
# laid-out FlatArrays2.fss only.  FORTRESS_LIBRARY=one, a private copy of the tree's
# default_repository/caches-one: fortress link, then fortress run, of MicroGptAplQuick and of MicroGptApl.
# The tree must be built, with caches-one holding the one library's fourteen jars.  Outputs under
# <tree>/tmp/apl-compiled/out, each ended by rc=.
set -u
T=$(cd "$1" && pwd) || exit 2; HACK=${2:-}
HERE=$(cd "$(dirname "$0")" && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
export FORTRESS_HOME=$T FORTRESS_THREADS=${FORTRESS_THREADS:-1} TMPDIR=$T/tmp JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$T/tmp"
unset JAVA_TOOL_OPTIONS FORTRESS_CACHES
export FORTRESS_LIBRARY=one
R=$T/tmp/apl-compiled; O=$R/out; S=$R/x/mg; C=$R/caches-one
rm -rf "$R"; mkdir -p "$O" "$S"
ln -sfn "$T/explorations/apl/reference" "$R/x/reference"; ln -sfn "$T/explorations/run-c" "$R/run-c"
cp "$T"/explorations/apl/mg/*.fsi "$T"/explorations/apl/mg/*.fss "$S/"
if [ "$HACK" = hack ]; then ( cd "$R/x" && sed 's#explorations/apl/mg/##' "$HERE/r1435-program-hack.patch" | patch -p1 -d mg ) || exit 1; fi
cp -a "$T/default_repository/caches-one" "$C"
for P in MicroGptAplQuick MicroGptApl; do
  ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1800 nice -n 19 "$T/bin/fortress" link "$P.fss" ) > "$O/link-$P.txt" 2>&1
  echo "rc=$?" >> "$O/link-$P.txt"
  ( cd "$S" && FORTRESS_CACHES="$C" timeout -k 10 1800 nice -n 19 "$T/bin/fortress" run "$P" ) > "$O/run-$P.txt" 2>&1
  echo "rc=$?" >> "$O/run-$P.txt"
done
rm -rf "$T"/tmp/fortress*rats 2>/dev/null
grep -h 'VERDICT\|step [0-9] loss\|FAIL\|error\|rc=' "$O"/*.txt
