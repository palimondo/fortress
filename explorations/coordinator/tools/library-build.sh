#!/bin/bash
# library-build.sh: compiles the compiled path's two libraries into the tree's own caches, incrementally. The prelude's five
# components go to default_repository/caches, the one library's fourteen to default_repository/caches-one. The compiler is
# asked for each component. It says which kept result still holds, and makes the rest. Run it after ant compileAll.
# Then it takes the names of another build's code out of the two folders (others, below).
#
# library-build.sh --from-nothing FOLDER: compiles both once more, from nothing, in FOLDER/prelude and FOLDER/one, which it
# empties. Then it compares the class files with those of the tree's own caches, byte for byte (library-same.py).
#
# Why the second one. Every build of the project is incremental, and an incremental build has to give what a build from
# nothing gives (POSITIONS.md, P-211). We trust it because we use it all the time, and because each gate looks once whether
# it is true. If a class file differs, either the incremental build kept something that no longer holds, or the compiler gives
# two results for one source. Both are defects. Never empty a folder to get rid of a difference: it is the evidence. Both
# sets of class files stay where they are, for whoever looks into it.
#
# It runs from any folder, and compiles with the tree that it lies in. A build into the tree's caches compiles the two
# libraries at once, about 4 minutes from empty caches. The one from nothing compiles them one after the other, one JVM at a
# time, and takes only the processor time that others leave, so that a gate can run it beside its suites.
#
# Exit 0 if both libraries are complete, and with --from-nothing if they are also the same. It prints what is missing or
# differs. The compiles' own output goes to FOLDER/*.txt, or else to tmp/library/.
set -u
[ $# -eq 0 ] || { [ "$1" = --from-nothing ] && [ $# -eq 2 ] ; } || { echo "usage: library-build.sh [--from-nothing FOLDER]" ; exit 2 ; }
# The lowest share of the processors, in a session of its own: nice orders only the programs of one session.
if [ $# -eq 2 ] && [ -z "${LIBRARY_BUILD_LOW:-}" ] ; then
    export LIBRARY_BUILD_LOW=1
    if command -v setsid > /dev/null ; then exec setsid -w bash "$0" "$@" ; else exec nice -n 19 bash "$0" "$@" ; fi
fi
[ $# -eq 0 ] || { echo 19 > /proc/self/autogroup ; } 2>/dev/null
HERE=$(cd "$(dirname "$0")" && pwd) ; ROOT=$(cd "$HERE/../../.." && pwd)
case "${2:-}" in '') OUT=$ROOT/tmp/library ;; /*) OUT=$2 ;; *) OUT=$PWD/$2 ;; esac
cd "$ROOT/ProjectFortress" || exit 2
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 FORTRESS_HOME=$ROOT FORTRESS_THREADS=1
export PATH="$JAVA_HOME/bin:$PATH"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
KEPT_PRELUDE=$ROOT/default_repository/caches KEPT_ONE=$ROOT/default_repository/caches-one
if [ $# -eq 2 ] ; then
    PRELUDE=$OUT/prelude ONE=$OUT/one
    rm -rf "$PRELUDE" "$ONE"
else
    PRELUDE=$KEPT_PRELUDE ONE=$KEPT_ONE
fi
mkdir -p "$PRELUDE" "$ONE" "$OUT/tmp-prelude" "$OUT/tmp-one"

fortress () {    # fortress <caches folder> <folder for temporary files> <arguments>; the tree's own caches need no naming
    local flags="-Xmx4g -Xss64m -Djava.io.tmpdir=$2" caches=$1 ; shift 2
    case "$caches" in
        "$KEPT_PRELUDE"|"$KEPT_ONE") JAVA_FLAGS=$flags timeout -k 5 1800 ../bin/fortress "$@" < /dev/null ;;
        *) FORTRESS_CACHES=$caches JAVA_FLAGS="$flags -Dfortress.caches=$caches" timeout -k 5 1800 ../bin/fortress "$@" < /dev/null ;;
    esac
}
prelude () {
    local c
    for c in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem ; do
        fortress "$PRELUDE" "$OUT/tmp-prelude" compile $c.fss || echo "NOT COMPILED: $c, exit $?, $OUT/prelude.txt"
    done > "$OUT/prelude.txt" 2>&1
    ! grep '^NOT COMPILED' "$OUT/prelude.txt"
}
one () {
    FORTRESS_LIBRARY=one fortress "$ONE" "$OUT/tmp-one" junit one_library_tests/OneLibraryComponents.test > "$OUT/one.txt" 2>&1
    grep -q '^OK (' "$OUT/one.txt" || { echo "NOT COMPILED: the one library, $OUT/one.txt" ; return 1 ; }
}
# others <caches folder>: a build of the compiler empties no folder, so a name of bytecode_cache/ can still lead to code that
# another build made, and the wrapper of a Java class can be another build's. No run takes either. Here they go, so that who
# reads the folder next, as the gate's class check does, finds this build's alone. With a linked program's name go the names
# of its parts, NAME.parts, which no run finds without it, and for which the store would keep the parts' code, a library's
# among it, as long as they stand. The code stays in analyzed_cache/ until the store drops it.
others () {
    local stamp f n=0
    stamp=$(cat build/implementation.stamp 2>/dev/null) || return 0
    for f in "$1"/bytecode_cache/*.jar ; do
        [ ! -L "$f" ] || grep -qsxF "compiler $stamp" "$(readlink -f "$f").fingerprint" || { rm -rf "$f" "${f%.jar}.parts" ; n=$((n+1)) ; }
    done
    while IFS= read -r -d '' f ; do
        grep -qsxF "compiler $stamp" "$f.fingerprint" || { rm -f "$f" "$f.fingerprint" ; n=$((n+1)) ; }
    done < <(find "$1/nativewrapper_cache" -name '*.class' -print0 2>/dev/null)
    [ $n -eq 0 ] || echo "$n names of another build's code taken out of $1"
}

bad=0 ; t0=$(date +%s)
if [ $# -eq 2 ] ; then
    prelude || bad=1
    one || bad=1
else
    one & pid=$!
    prelude || bad=1
    wait $pid || bad=1
    others "$PRELUDE" ; others "$ONE"
fi
rm -rf "$OUT/tmp-prelude" "$OUT/tmp-one"
if [ $# -eq 2 ] ; then
    echo "compiled from nothing in $(($(date +%s)-t0)) s: $OUT"
    python3 -B "$HERE/library-same.py" prelude="$KEPT_PRELUDE,$PRELUDE" one="$KEPT_ONE,$ONE" || bad=1
else
    python3 -B "$HERE/library-same.py" prelude="$PRELUDE,$PRELUDE" one="$ONE,$ONE" | grep '^NO JAR' && bad=1
    [ $bad -ne 0 ] || echo "the tree's two libraries stand, asked for in $(($(date +%s)-t0)) s"
fi
exit $bad
