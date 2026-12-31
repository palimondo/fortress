#!/bin/bash
# compare.sh WORK libraries|suites|rows|PROGRAM.fss...: compares the classes that the code generator writes with their plans
# (ClassPlan.java, ClassPlanComparison.java), and prints the differences, each under its row of known.tsv or as new.
#
#   libraries   the compiler's prelude and the one library, each component of them, about 5 minutes
#   suites      every program of the compiled test folders, under the library of its folder, about 15 minutes; needs a run of libraries
#   rows        the programs of the gap ledger's rows and of programs/ beside this script, about 3 minutes; needs libraries
#   PROGRAM     one program, with its plan printed first; needs libraries; FORTRESS_LIBRARY says under which library
#
# WORK is a folder of the tree's tmp/.  It gets the caches and, for each run, plan-<name>.txt, whose form the head of differences.py gives.
# The tree must be built, with both libraries compiled.  It changes nothing outside WORK.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
[ $# -ge 2 ] || { sed -n '2,11s/^# \{0,1\}//p' "$0" >&2 ; exit 2 ; }
export FORTRESS_HOME=$(cd "$HERE/../../.." && pwd)
T=$FORTRESS_HOME ; mkdir -p "$1" ; W=$(cd "$1" && pwd) ; shift
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 LC_ALL=C.UTF-8 FORTRESS_THREADS=1
export PATH=$JAVA_HOME/bin:$PATH
unset JAVA_TOOL_OPTIONS
ASKED=${FORTRESS_LIBRARY:-}
FLAGS="$(grep -v '^#' "$T/bin/fortress_jvm_flags") -Xmx4g -Xss64m -Djava.io.tmpdir=$W -Dfile.encoding=UTF-8"

# shell LIBRARY CACHES PLAN ARGUMENTS...: the compiler, whose code generator compares each class that it writes
shell() {
    local lib=$1 caches=$2 plan=$3 ; shift 3
    export FORTRESS_CACHES=$caches
    if [ -n "$lib" ] ; then export FORTRESS_LIBRARY=$lib ; else unset FORTRESS_LIBRARY ; fi
    java $FLAGS -Dfortress.caches=$caches -Dfortress.class.plan=$plan ${SHOW:+-Dfortress.class.plan.show=true} \
        -cp "$W/classes:$("$T/bin/fortress_classpath" 2>/dev/null | tail -1)" "$@"
}
caches() { [ -d "$W/caches-${1:-prelude}" ] || { echo "compare.sh: first run: compare.sh $W libraries" >&2 ; exit 2 ; } ; rm -rf "$2" ; cp -a "$W/caches-${1:-prelude}" "$2" ; }

libraries() {
    local lib from c
    for lib in "" one ; do
        c=$W/caches-${lib:-prelude} ; rm -rf "$c" "$W/plan-library-${lib:-prelude}.txt"
        cp -a "$T/default_repository/caches${lib:+-one}" "$c" ; rm -f "$c"/analyzed_cache/*.jar* "$c"/bytecode_cache/*.jar
        if [ -z "$lib" ] ; then
            for f in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin ../Library/CompilerLibrary ../Library/CompilerAlgebra ../Library/CompilerSystem ; do
                ( cd "$T/ProjectFortress" ; shell "" "$c" "$W/plan-library-prelude.txt" com.sun.fortress.Shell compile $f.fss ) || echo "NOT COMPILED $f"
            done > "$W/library-prelude.log" 2>&1
        else
            ( cd "$T/ProjectFortress" ; shell one "$c" "$W/plan-library-one.txt" com.sun.fortress.Shell junit one_library_tests/OneLibraryComponents.test ) > "$W/library-one.log" 2>&1
        fi
        grep '^NOT COMPILED\|FAIL\|^OK' "$W/library-${lib:-prelude}.log" | cut -c1-200
    done
    python3 "$HERE/differences.py" "$W"/plan-library-*.txt
}

suites() {
    local lib c
    for lib in "" one ; do
        c=$W/caches-suite ; caches "$lib" "$c" ; rm -f "$W/plan-suites-${lib:-prelude}.txt"
        ( cd "$T/ProjectFortress"
          if [ -z "$lib" ] ; then ls prelude_tests/*.fss ; else ls {compiler,other_compiler,library,parser,one_library}_tests/*.fss ; fi > "$W/suites-${lib:-prelude}.list"
          shell "$lib" "$c" "$W/plan-suites-${lib:-prelude}.txt" AllPrograms "$W/suites-${lib:-prelude}.list" ) > "$W/suites-${lib:-prelude}.log" 2>&1
        tail -n 1 "$W/suites-${lib:-prelude}.log"
    done
    python3 "$HERE/differences.py" "$W"/plan-suites-*.txt
}

# Each program in a folder of its own, a copy, so that a component's api is found beside it.
programs() {
    local plan=$1 p c=$W/caches-programs ; shift
    caches "$ASKED" "$c" ; rm -rf "$W/programs" "$plan" ; mkdir -p "$W/programs"
    for p in "$@" ; do cp "$p" "$W/programs/" ; [ ! -f "${p%.fss}.fsi" ] || cp "${p%.fss}.fsi" "$W/programs/" ; done
    for p in "$@" ; do
        ( cd "$W/programs" ; shell "$ASKED" "$c" "$plan" com.sun.fortress.Shell compile "$(basename "$p")" ) > "$W/programs/log.txt" 2>&1 ||
            echo "NOT COMPILED $(basename "$p"): $(grep -v '^Picked\|^\s*at ' "$W/programs/log.txt" | tr '\n' ' ' | cut -c1-300)"
    done
}

mkdir -p "$W/classes" ; javac -d "$W/classes" -cp "$T/ProjectFortress/build" "$HERE/AllPrograms.java" || exit 2
case $1 in
    libraries) libraries ;;
    suites) suites ;;
    rows)
        programs "$W/plan-rows.txt" $(sed 's/#.*//' "$HERE/rows.list" | sed "/^\s*$/d; s|^|$T/|")
        python3 "$HERE/differences.py" "$W/plan-rows.txt" ;;
    *) SHOW=1 programs "$W/plan-program.txt" "$@" ; cat "$W/plan-program.txt" ;;
esac
