#!/bin/bash
# run.sh <list> <base|-> <work-dir> <out-dir> [declared ...]: the interpreter's suite on the compiled path, the
# gate's step 7 (POSITIONS.md, P-103, "The suite's verdict is the check."; a batch's gate, ../../batch-roles/gate.md).
#
# <list> holds, below its "#" lines, one "program<TAB>library" line per program of ProjectFortress/tests/ that
# passes compiled by its own verdict: the program as a path under ProjectFortress/, the library "one"
# (FORTRESS_LIBRARY=one) or "prelude" (the compiler's own). The gate's list is
# explorations/compile-ladder/gate/suite-compiled.tsv. Each listed program whose file exists is compiled and run
# under its library. Each program of ProjectFortress/tests/ that git diff --diff-filter=AMR <base> HEAD names, by its
# .fss or by its .test alone, and the list does not hold, a candidate, is tried under both libraries; with "-" for
# <base> there is none. A listed program that the batch renamed, its old file gone, is judged under its new name,
# which runs as a candidate does (<work-dir>/renames.tsv, below); one that fails prints LEAVES and is not red
# (judge.py's header).
# judge.py beside this script judges each by its own verdict, as the suite's harness judges it under walk, never
# against an earlier run, writes <out-dir>/verdicts.tsv and <out-dir>/list.tsv (the list after this run, which
# the gate's commit stage lands in the list's place) and prints its lines (its header). Exit 1 when a listed
# program fails, not renamed, and no [declared] argument names it: a program that a rung declared leaving the list.
#
# The two libraries run at once, each in <work-dir>/<library>/ by a copy of the compile ladder's driver,
# explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh: a private caches folder, pruned here to its
# pristine copy after every file, 120 s for a compile and 60 s for a run, FORTRESS_THREADS=1. A program whose
# compiled run fails and that imports an api whose component has no jar in the pristine caches, a helper in
# ProjectFortress/test_library/ or a library component outside the library that those caches hold (under the one
# library, any but its fourteen, as System), is linked (fortress link), which builds that component first, as it
# builds it for any program, and run again, its linked attempt standing: fortress compile builds no component that a
# program imports, so such a run dies at the component's first class (ledger R-1284, R-1594); a program whose compiled
# run passes is never linked (the driver's unbuilt_components, imports_unbuilt and attempt). Each program then
# compiles from the same caches, whatever ran before it: under the driver's own prune of every ten files,
# tests/OverloadSingleParamUnbounded.fss passed where an earlier compile had left the api Executable's analyzed
# entry in the caches and failed where none had (2026-11-24; ledger R-1130). The prelude's
# caches are <work-dir>/prelude/root/ladder-caches and pristine where the gate's step 3 copied the tree's caches
# there; without them the driver compiles the prelude itself (about 145 s). The one library's are made below
# (one_library), by one_library_tests/OneLibraryComponents.test in one JVM. It needs ProjectFortress/build
# and build-one, which ant compileAll makes. It runs the tree it sits in, from any directory; relative paths are
# taken from that tree's root. Its log lines are the judge's, and a line for a one library that did not build.
# Check the judge with: python3 -B explorations/coordinator/tools/suite-compiled/test_judge.py
set -u
U='usage: run.sh <list> <base|-> <work-dir> <out-dir> [declared ...]'
[ $# -ge 4 ] || { echo "$U" >&2 ; exit 2 ; }
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(cd "$HERE/../../../.." && pwd)
abs () { case "$1" in /*) echo "$1" ;; *) echo "$ROOT/$1" ;; esac ; }
LIST=$(abs "$1") BASE=$2 W=$(abs "$3") O=$(abs "$4")
shift 4
cd "$ROOT" || exit 2
[ -f "$LIST" ] || { echo "no list: $LIST" >&2 ; exit 2 ; }
[ "$BASE" = - ] || git rev-parse -q --verify "$BASE^{commit}" > /dev/null || { echo "no such base: $BASE, so nobody would know the batch's own programs" >&2 ; exit 2 ; }
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH="/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH" FORTRESS_HOME="$ROOT"
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_CACHES
mkdir -p "$W/prelude/root" "$W/one/root" "$O"

# The candidates: the programs of ProjectFortress/tests/ added, changed or renamed since <base>, a rename by its
# new name, so that a program promoted with git mv is tried again, and each program whose X.test beside it was
# added, changed or renamed while its X.fss was not, since the keys are its verdict's (judge.py) and a rung that
# widens a refusal's key leaves the program as it was (climb batch 42b's W2 and tests/ReturnRuleTupleInstanceRefused,
# reviews/batch-42b-review.md, process finding 5); each whose file exists, once, that the list does not hold, less
# the files the harness does not run as tests (FileTests.interpreterSuite).
{ [ "$BASE" = - ] || git diff --name-only --diff-filter=AMR "$BASE" HEAD -- ProjectFortress/tests ; } \
    | sed -n -e 's|^ProjectFortress/\(tests/[^/]*\.fss\)$|\1|p' \
             -e 's|^ProjectFortress/\(tests/[^/]*\)\.test$|\1.fss|p' \
    | awk '!seen[$0]++' | while read -r p ; do [ -f "ProjectFortress/$p" ] && echo "$p" ; done \
    | grep -v -E '(Syntax|DynamicSemantics|Satisfiability)\.fss$|GenomeUtil' \
    | grep -v -x -F -f <(grep -v '^#' "$LIST" | cut -f1) > "$W/candidates.txt"

# The renames since <base> among the programs of ProjectFortress/tests/, "old<TAB>new", by which judge.py judges a
# listed program whose file is gone under its new name, so that its failure is a LEAVES line, not a GONE one: git's own (-M), and a deleted program and an added one whose names differ by the XXX prefix alone, a
# promotion that rewrote the file past git's measure of a rename. Climb batch 38b's promotion of the listed
# tests/XXXOverrideKeepsOtherOverloadsWalk.fss, 30 % alike, which git lists as a deletion and an addition, left the
# list as GONE, its new name a failing candidate (reviews/batch-38b-review.md, Part 1, finding 3).
{ [ "$BASE" = - ] || git diff --name-status -M --diff-filter=ADR "$BASE" HEAD -- ProjectFortress/tests ; } \
    | awk -F'\t' '
        function prog(p) { return (p ~ /^ProjectFortress\/tests\/[^\/]*\.fss$/) ? substr(p, 17) : "" }
        $1 ~ /^R/ { if (prog($2) != "" && prog($3) != "") print prog($2) "\t" prog($3) ; next }
        $1 == "D" && prog($2) != "" { gone[prog($2)] = 1 ; next }
        $1 == "A" && prog($2) != "" { added[prog($2)] = 1 }
        END { for (o in gone) { b = substr(o, 7) ; n = "tests/" (b ~ /^XXX/ ? substr(b, 4) : "XXX" b)
                                if (n in added) print o "\t" n } }' > "$W/renames.tsv"

# Each library's subset, its listed programs whose file exists and then the candidates, and its driver.
for lib in prelude one ; do
    { grep -v '^#' "$LIST" | awk -F'\t' -v l=$lib 'NF >= 2 && $2 == l { print $1 }' ; cat "$W/candidates.txt" ; } \
        | while read -r p ; do [ -f "ProjectFortress/$p" ] && printf '%s\t%s\n' "${p%%/*}" "${p#*/}" ; done > "$W/$lib/subset.txt"
    : > "$W/$lib/results.tsv"           # an earlier run's results never stand for this one's
    cp explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh "$W/$lib/"
    sed -i -e "s|^OUT=.*|OUT=$W/$lib|" -e "s|^LADDER_ROOT=.*|LADDER_ROOT=$W/$lib/root|" \
           -e "s|^source .*/explorations/experiment/env.sh\"\$|source \"$ROOT/explorations/experiment/env.sh\"|" \
           -e 's/\$((n % 10))/$((n % 1))/' "$W/$lib/run-subset.sh"
    grep -q 'n % 1))' "$W/$lib/run-subset.sh" || { echo "run.sh: the driver's prune line has moved" >&2 ; exit 2 ; }
done

# The one library's fourteen components, once, into the one root's caches and its pristine copy.
# The compiler is asked for them at every run: it says which of the files there still hold, and makes the rest again. That a file is there answers for nothing, and no
# folder is emptied to be sure (POSITIONS.md, P-211). In a gate they are the tree's own, which its step 2 has just asked for
# and copied to <work-dir>/../onelib-jars. What does not belong to the fourteen stays out of the copy, since a program's files
# can decide the next one's verdict. Elsewhere they are what an earlier run left in <work-dir>.
one_library () {
    local R="$W/one/root" C="$W/one/root/library" old= new lib
    new=$(cat ProjectFortress/build/implementation.stamp 2>/dev/null)
    lib=$(sed -n 's/^tests=//p' ProjectFortress/one_library_tests/OneLibraryComponents.test | tr ' ' '\n' | sed 's|.*/||' | paste -sd'|')
    rm -rf "$C" ; mkdir -p "$C" "$R/ladder-tmp"
    if [ -d "$W/../onelib-jars" ] ; then
        cp -a "$W/../onelib-jars/." "$C/"
        find "$C/analyzed_cache" "$C/bytecode_cache" -type f 2>/dev/null | grep -v -E "/(fortress\.)?($lib)(\.jar|-[^/]*)\$" | tr '\n' '\0' | xargs -0 -r rm -f
    elif [ -d "$R/pristine" ] ; then cp -a "$R/pristine/." "$C/" ; old=$(cat "$R/library.stamp" 2>/dev/null) ; fi
    touch "$R/asked"
    ( cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" FORTRESS_THREADS=1 \
          JAVA_FLAGS="-Xmx4g -Xss64m -Dfortress.caches=$C -Djava.io.tmpdir=$R/ladder-tmp" \
          timeout -k 5 900 ../bin/fortress junit one_library_tests/OneLibraryComponents.test ) > "$W/one/library.txt" 2>&1
    grep -q '^OK (' "$W/one/library.txt" || { echo "ONE-LIBRARY-NOT-BUILT	$W/one/library.txt" ; return 1 ; }
    # What another build of the compiler left has to be made again. If it was not, the caches gave a stale answer.
    if [ -n "$old" ] && [ "$old" != "$new" ] && [ -z "$(find "$C/bytecode_cache" -name '*FortressLibrary.jar' -newer "$R/asked")" ] ; then
        echo "ONE-LIBRARY-STALE	the compiler has changed since the library in $R was made, and did not make it again" ; return 1
    fi
    rm -rf "$R/pristine" "$R/ladder-caches" ; mv "$C" "$R/pristine" ; cp -a "$R/pristine" "$R/ladder-caches" ; echo "$new" > "$R/library.stamp"
}

( one_library && FORTRESS_LIBRARY=one bash "$W/one/run-subset.sh" > "$W/one/driver.txt" 2>&1 ) &
bash "$W/prelude/run-subset.sh" > "$W/prelude/driver.txt" 2>&1
wait
python3 -B "$HERE/judge.py" "$LIST" "$W" "$O" "$@"
