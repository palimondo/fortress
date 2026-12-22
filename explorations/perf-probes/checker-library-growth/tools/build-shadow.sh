#!/bin/bash
# build-shadow.sh <tree> <out-classes> [-i | -a] <Scala files relative to scala_src ...>
#
# Compiles copies of the checker's sources into <out-classes>, to be put ahead of <tree>'s build on
# the class path (run-probe.sh's third argument). With -i, the sources are <tree>'s, instrumented
# (instrument.py), all that it writes, with Probe.java; with -a, the sources that <tree> changes beside
# its commit, audited (audit.py); without, the named files of <tree> as they are.
set -eu
TREE=$1 ; OUT=$2 ; shift 2
HERE=$(cd "$(dirname "$0")" && pwd)
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH FORTRESS_HOME=$TREE
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS || true
CP=$("$TREE/bin/fortress_classpath" | tail -1)
rm -rf "$OUT" ; mkdir -p "$OUT"
if [ "${1:-}" = -i ] || [ "${1:-}" = -a ] ; then
    [ "$1" = -i ] && BY=instrument.py || BY=audit.py ; shift
    rm -rf "$OUT.src" ; python3 -I "$HERE/$BY" "$TREE" "$OUT.src"
    javac -nowarn -d "$OUT" "$HERE/probe-src/clg/Probe.java"
    FILES=$(find "$OUT.src" -name '*.scala')
else
    FILES= ; for f in "$@" ; do FILES="$FILES $TREE/ProjectFortress/src/com/sun/fortress/scala_src/$f" ; done
fi
java -Xmx3g -Xss64m -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$OUT:$CP" -d "$OUT" -encoding UTF-8 $FILES
