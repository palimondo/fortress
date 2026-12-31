#!/bin/bash
# link-check.sh [-o FILE] [-run PROGRAM] CACHES [MADE...]: checks that the classes of a caches folder fit together.
# README.md beside it says what the report means, and how to read the folders that a batch's gate keeps.
#
#   CACHES        a caches folder of compiled programs: its bytecode_cache/ and nativewrapper_cache/ are read
#   MADE          an expanded.jar, or a folder that holds one: the classes that the class loader made in a run
#   -run PROGRAM  runs the compiled PROGRAM of CACHES first, in the current folder, and reads the classes that it makes
#   -o FILE       writes every case to FILE, one on a line, in words and in the JVM's names
#
# It loads no class of what it reads, writes nothing but FILE, and ends with 0 whatever it finds; with 2 if it cannot run, 137 if it was killed.
# It needs a built tree: the one that it lies in, or the one that LINK_TREE names.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
usage () { sed -n '2,11s/^# \{0,1\}//p' "$0" >&2 ; exit 2 ; }
OUT=() RUN=
while [ $# -gt 0 ] ; do case "$1" in
    -o) [ $# -gt 1 ] || usage ; OUT=(-o "$2") ; shift 2 ;;
    -run) [ $# -gt 1 ] || usage ; RUN=$2 ; shift 2 ;;
    -*) usage ;;
    *) break ;;
esac ; done
[ $# -gt 0 ] || usage
T=$(cd "${LINK_TREE:-$HERE/../../../..}" && pwd) || exit 2
P=$T/ProjectFortress
[ -d "$P/build/com" ] || { echo "link-check: $T is not built" >&2 ; exit 2 ; }
CACHES=$(cd "$1" 2>/dev/null && pwd) || { echo "link-check: no folder $1" >&2 ; exit 2 ; } ; shift
[ -d "$CACHES/bytecode_cache" ] || { echo "link-check: $CACHES holds no bytecode_cache" >&2 ; exit 2 ; }
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 LC_ALL=C.UTF-8       # the JDK of the build; the files' names hold ⟦ and ⟧
export PATH=$JAVA_HOME/bin:$PATH
unset JAVA_TOOL_OPTIONS

# The run time's own classes, as bin/fortress_classpath orders them: under the one library build-one comes first.
MAY=("$P/build") LIBRARY=
if [ -f "$CACHES/bytecode_cache/fortress.FortressLibrary.jar" ] ; then MAY=("$P/build-one" "${MAY[@]}") LIBRARY=one ; fi

MADE=("$@")
if [ -n "$RUN" ] ; then
    TMP=$(mktemp -d) ; trap 'rm -rf "$TMP"' EXIT
    FORTRESS_HOME=$T FORTRESS_CACHES=$CACHES FORTRESS_LIBRARY=$LIBRARY FORTRESS_THREADS=${FORTRESS_THREADS:-1} \
        JAVA_FLAGS="-Xmx4g -Xss64m -Djava.io.tmpdir=$TMP -Dfortress.bytecodes.expanded.directory=$TMP" "$T/bin/fortress" run "$RUN" > "$TMP/run.txt" 2>&1 < /dev/null
    echo "run of $RUN: exit $?, last line: $(grep -v '^Picked up' "$TMP/run.txt" | tail -1 | cut -c1-200)"
    MADE+=("$TMP")
fi
JARS=()
for m in "${MADE[@]}" ; do
    [ -d "$m" ] && m=$m/expanded.jar
    [ -s "$m" ] && JARS+=("$m") || echo "link-check: no classes in $m"
done
A=$P/third_party
CP=$(printf '%s:' "$A"/asm/asm-9*[0-9].jar "$A"/asm/asm-tree-*[0-9].jar "$A"/asm/asm-analysis-*[0-9].jar "$A"/plt/plt.jar)$P/build
java -Xss64m -Xmx2g -XX:+UseSerialGC -cp "$CP" "$HERE/LinkCheck.java" "${OUT[@]}" -known "$HERE/known.tsv" \
    "${JARS[@]}" "$CACHES/bytecode_cache" "$CACHES"/bytecode_cache/*.jar "$CACHES/nativewrapper_cache" \
    -- "${MAY[@]}" "$A"/*/*[0-9a-z].jar 2> >(grep -v '^Picked up' >&2)
rc=$?
[ $rc -eq 0 ] || { echo "link-check: it stopped, exit $rc" >&2 ; [ $rc -eq 137 ] && exit 137 ; exit 2 ; }
