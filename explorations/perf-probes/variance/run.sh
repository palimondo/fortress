#!/bin/bash
# run.sh [1|2|3]: the probes of explorations/representation-design/05-variance.md, on a built tree that nothing writes into.
#
#   1  the upcast at run time: bound, called, tested, dispatched, through a generic function, nested, contravariant
#   2  dispatch's instance; what the checker takes; today's covariant types, tuples and arrows
#   3  the ways' shapes: the boxed entry by hand on both paths, the run-time descriptors, hand-made JVM classes,
#      the count of a direct mapping's interfaces, and walk on R-404's program
#
# Without an argument, all three. A part takes about a minute on an idle machine. One JVM runs at a time.
#   BASE     the built tree (default /home/user/fortress-base42d)
#   SCRATCH  where the copies, the private caches and the classes go (default <this tree>/tmp/variance)
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd) ; TREE=$(cd "$HERE/../../.." && pwd)
BASE=${BASE:-/home/user/fortress-base42d} ; SCRATCH=${SCRATCH:-$TREE/tmp/variance}
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 ; export PATH=$JAVA_HOME/bin:$PATH
mkdir -p "$SCRATCH/src" "$SCRATCH/classes" "$SCRATCH/tmp"
cp "$HERE"/*.fss "$HERE"/*.java "$SCRATCH/src/"
export FORTRESS_THREADS=1 TMPDIR=$SCRATCH/tmp
export JAVA_FLAGS="-Xmx2g -Xss64m -XX:ActiveProcessorCount=1 -Djava.io.tmpdir=$SCRATCH/tmp"
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS FORTRESS_HOME FORTRESS_LIBRARY
old() { nice -n 19 "$TREE/explorations/coordinator/tools/old-fortress.sh" "$BASE" "$SCRATCH/caches" "$@" ; }
trim() { grep -v '^\s*at \|^\s*$\|^Turn on\|^java.lang.Throwable\|^toplevel\|^Context' | sed "s|$SCRATCH/src/||g" | cut -c1-260 | head -9 ; }
compiled() {
    for p in "$@" ; do
        echo "== $p, compiled"
        if old compile "$p.fss" > "$SCRATCH/tmp/out" 2>&1 ; then old run "$p" 2>&1 | trim ; else trim < "$SCRATCH/tmp/out" ; fi
    done
}
walk() { for p in "$@" ; do echo "== $p, walk" ; old "$p.fss" 2>&1 | trim ; done ; }
cd "$SCRATCH/src"

part1() { compiled CovBind CovRead CovNumber CovTypecase CovDispatch CovGeneric CovNested ContraNumber ; }
part2() { compiled CovInstance CovExcludes CovDirect CovOverInvariant CovObject TupleUp TupleAtT NarrowAtParameter ; }
part3() {
    compiled StemByHand CovRead ; walk StemByHand CovRead TupleAtT NarrowAtParameter
    javac -nowarn -d "$SCRATCH/classes" -cp "$BASE/ProjectFortress/build" RttiProbe.java JvmShapes.java
    CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$SCRATCH/caches "$BASE/bin/run_classpath" | tail -1)
    echo "== RttiProbe, on the classes of CovRead"
    java -XX:ActiveProcessorCount=1 -Dfile.encoding=UTF-8 -cp "$SCRATCH/classes:$CP" RttiProbe
    echo "== JvmShapes" ; java -XX:ActiveProcessorCount=1 -cp "$SCRATCH/classes" JvmShapes
    echo "== supertypes" ; python3 -I "$HERE/supertypes.py" "$BASE"
}
for part in ${1:-1 2 3} ; do echo "=== part $part" ; "part$part" ; done
