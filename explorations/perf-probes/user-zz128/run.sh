#!/bin/bash
# run.sh [setup|compiled|walk|opened]...: a program's own ZZ128 beside the library's ZZ64, for
# explorations/reviews/library-special-cases-2026-12-22.md, on a built tree that nothing writes into.
#
#   setup     the one library's jars in a private caches folder (its fourteen components, several minutes;
#             nothing where the folder is there, or where ONE names a folder to copy)
#   compiled  the programs against the one library: what the checker refuses, what the runs print
#   walk      the same programs under walk
#   opened    walk again, with the library's closed lists opened by openings.patch (a copy of the library's text)
#
# Without an argument, all four. The twin of a program X128 is X64, the same text at ZZ64. One JVM runs at a time.
#   BASE     the built tree (default /home/user/fortress-base42d)
#   SCRATCH  where the copies and the private caches go (default <this tree>/tmp/user-zz128)
#   ONE      a caches folder that holds BASE's one library, compiled
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd) ; TREE=${TREE:-$(cd "$HERE/../../.." && pwd)}
BASE=${BASE:-/home/user/fortress-base42d} ; SCRATCH=${SCRATCH:-$TREE/tmp/user-zz128}
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 ; export PATH=$JAVA_HOME/bin:$PATH
mkdir -p "$SCRATCH/src" "$SCRATCH/opened" "$SCRATCH/tmp"
export FORTRESS_THREADS=1 TMPDIR=$SCRATCH/tmp
export JAVA_FLAGS="-Xmx3g -Xss64m -XX:ActiveProcessorCount=1 -Djava.io.tmpdir=$SCRATCH/tmp"
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS FORTRESS_HOME FORTRESS_LIBRARY
old() { nice -n 19 "$TREE/explorations/coordinator/tools/old-fortress.sh" "$BASE" "$@" ; }
one() { FORTRESS_LIBRARY=one old "$SCRATCH/caches-one" "$@" ; }
trim() { grep -v '^\s*at \|^\s*$\|^Turn on\|^java.lang.Throwable\|^toplevel\|^Context\|is not applicable to an argument' |
         sed "s|$SCRATCH/src/||g" | cut -c1-200 | head -${N:-12} ; }

# The programs, and their twins at the library's type.
cp "$HERE"/*.fss "$HERE"/*.fsi "$SCRATCH/src/" ; cd "$SCRATCH/src"
for p in Checks Consts ConstPlaces Min Over ArrayLiteral Range ; do
    sed "s/ZZ128/ZZ64/g; s/${p}128/${p}64/g; /^import UserZZ64/d
         s/170141183460469231731687303715884105728/9223372036854775808/
         /^small/d; s/small()/val()/g; s/show(a: ZZ32): String = \"ZZ32\"/show(a: NN32): String = \"NN32\"/" ${p}128.fss > ${p}64.fss
done
python3 -I "$HERE/values.py" Checks128 Vals128 n3,n4,n5,n7,n9,q1,q4,s9,v4,m8
python3 -I "$HERE/values.py" Checks64 Vals64 b16,s9,v5
BOTH="Basics128 Vals128 Vals64 Consts128 Consts64 ConstPlaces128 ConstPlaces64 Min128 Min64 Over128 Over64 \
      ClosedTrait OwnEquals Conversions128 GroupSum Nested TraitArg Range128 Range64"

compiled() {
    for p in "$@" ; do
        echo "== $p, compiled"
        if one compile "$p.fss" > "$SCRATCH/tmp/out" 2>&1 ; then one run "$p" 2>&1 | trim ; else trim < "$SCRATCH/tmp/out" ; fi
    done
}
walk() { for p in "$@" ; do echo "== $p, walk" ; old "$SCRATCH/caches-walk" "$p.fss" 2>&1 | trim ; done ; }

part_setup() {
    [ -e "$SCRATCH/caches-one/bytecode_cache/fortress.FortressLibrary.jar" ] && return
    if [ -n "${ONE:-}" ] ; then cp -a "$ONE" "$SCRATCH/caches-one" ; return ; fi
    mkdir -p "$SCRATCH/caches-one"
    for c in ProjectFortress/LibraryBuiltin/{AnyType,FortressBuiltin} Library/{FortressLibrary,RangeInternals} \
             ProjectFortress/LibraryBuiltin/NativeArray Library/{FlatString,String,List,Stream} \
             ProjectFortress/LibraryBuiltin/NatReflect Library/{TypeProxy,Writer,CovariantCollection,OneShotFlag} ; do
        one compile "$BASE/$c.fss" || echo "setup: $c did not compile"
    done
}
part_compiled() {
    one compile UserZZ128.fss
    N=40 compiled Checks128 Checks64
    N=90 compiled $BOTH
}
part_walk() { N=90 walk $BOTH Folded128 ArrayLiteral128 ArrayLiteral64 ; }
part_opened() {
    cp UserZZ128.fs? Vals128.fss GroupSum.fss ArrayLiteral128.fss "$SCRATCH/opened/" ; cd "$SCRATCH/opened"
    cp "$BASE/Library/FortressLibrary.fss" . && patch -s FortressLibrary.fss "$HERE/openings.patch"
    N=90 walk Vals128 GroupSum ArrayLiteral128 ; cd "$SCRATCH/src"
}
for part in ${*:-setup compiled walk opened} ; do echo "=== $part" ; "part_$part" ; done
