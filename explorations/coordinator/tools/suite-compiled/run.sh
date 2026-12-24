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
# The two libraries run at once, each in <work-dir>/<library>/. First one JVM compiles all its programs, one after
# another (compile_all; CompileSuite.java beside this script): a program gets 120 s, one past half of that a SLOW line,
# and where a compile reaches the limit, overflows the stack, fills the heap or kills the JVM, that is the program's own
# failure, a JVM-ENDED line says so, and a new JVM goes on with the rest. Nothing is compiled a second time, and nothing
# is cleared in the JVM: a compile gives what it gives alone (NeighbourCompilesJUTest). Then two copies of the compile
# ladder's driver, explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh, take the programs from one list and
# run each in a JVM of its own (run_all), with FORTRESS_THREADS=1 and 60 s a run. Every one of the three has its own
# caches folder, made anew from the pristine copy, and gives it back as it was after each program. A program whose
# compiled run fails and that imports an api whose component has no jar in the pristine caches, a helper in
# ProjectFortress/test_library/ or a library component outside the library that those caches hold (under the one
# library, any but its fourteen, as System), is linked (fortress link), which builds that component first, as it
# builds it for any program, and run again, its linked attempt standing: fortress compile builds no component that a
# program imports, so such a run dies at the component's first class (ledger R-1284, R-1594); a program whose compiled
# run passes is never linked (the driver's unbuilt_components, imports_unbuilt and attempt). The caches are as they were
# before each program because its files can decide the next one's verdict: tests/OverloadSingleParamUnbounded.fss passed
# where an earlier compile had left the api Executable's analyzed entry in the caches and failed where none had
# (2026-11-24; ledger R-1130). <work-dir>/<library>/compiled/compiles.tsv has each compile's milliseconds, and
# results.tsv beside it each program's seconds, its note last. The prelude's
# caches are <work-dir>/prelude/root/ladder-caches and pristine where the gate's step 3 copied the tree's caches
# there; without them the driver compiles the prelude itself (about 145 s). The one library's are made below
# (one_library), by one_library_tests/OneLibraryComponents.test in one JVM. It needs ProjectFortress/build
# and build-one, which ant compileAll makes. It runs the tree it sits in, from any directory; relative paths are
# taken from that tree's root. Its log lines are the judge's, before them a COMPILES line for each library, with the
# compiles' time and the JVM's largest memory, and the SLOW and JVM-ENDED lines, and one for a one library that did not
# build.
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

# Each library's subset, its listed programs whose file exists and then the candidates.
for lib in prelude one ; do
    { grep -v '^#' "$LIST" | awk -F'\t' -v l=$lib 'NF >= 2 && $2 == l { print $1 }' ; cat "$W/candidates.txt" ; } \
        | while read -r p ; do [ -f "ProjectFortress/$p" ] && printf '%s\t%s\n' "${p%%/*}" "${p#*/}" ; done > "$W/$lib/subset.txt"
    : > "$W/$lib/results.tsv"           # an earlier run's results never stand for this one's
done

# driver <folder>: the compile ladder's driver on the folder's subset.txt, with the folder's root/ for its caches.
driver () {
    mkdir -p "$1/root"
    sed -e "s|^OUT=.*|OUT=$1|" -e "s|^LADDER_ROOT=.*|LADDER_ROOT=$1/root|" \
        -e "s|^source .*/explorations/experiment/env.sh\"\$|source \"$ROOT/explorations/experiment/env.sh\"|" \
        -e 's/\$((n % 10))/$((n % 1))/' explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh > "$1/run-subset.sh"
    grep -q 'n % 1))' "$1/run-subset.sh" || { echo "run.sh: the driver's prune line has moved" >&2 ; exit 2 ; }
    bash "$1/run-subset.sh" > "$1/driver.txt" 2>&1
}

# compile_all <library's folder>: its programs compiled by CompileSuite.java, into compiled/. A JVM that ended holds the
# program that current names; that program's row says how it ended, and the next JVM starts from the pristine caches.
compile_all () {
    local D="$1" lib=${1##*/} C="$1/root/ladder-caches" X="$1/compiled" jvms=0 t0 rc row most
    rm -rf "$X" ; mkdir -p "$X" "$D/root/ladder-tmp" ; : > "$X/compiles.tsv" ; : > "$X/notes.txt" ; t0=$(date +%s)
    while [ "$(wc -l < "$X/compiles.tsv")" -lt "$(wc -l < "$D/subset.txt")" ] ; do
        rm -rf "$C" "$X/current" ; cp -a "$D/root/pristine" "$C" ; jvms=$((jvms+1))
        { ( cd ProjectFortress && FORTRESS_CACHES="$C" FORTRESS_THREADS=1 exec java $(grep -v '^#' "$ROOT/bin/fortress_jvm_flags") \
            -Xmx2g -Xss64m -XX:+ExitOnOutOfMemoryError -XX:-OmitStackTraceInFastThrow $SUITE_JAVA_FLAGS \
            -Dfile.encoding=UTF-8 -Dfortress.caches="$C" -Djava.io.tmpdir="$D/root/ladder-tmp" \
            -cp "$(FORTRESS_CACHES="$C" "$ROOT/bin/fortress_classpath" | tail -1)" \
            "$HERE/CompileSuite.java" "$D/subset.txt" "$X" "$D/root/pristine" ) >> "$X/notes.txt" 2> "$X/jvm-$jvms.txt"
        rc=$? ; } 2>/dev/null          # not the shell's own word on a JVM that was killed
        [ $rc -eq 0 ] && break
        [ -f "$X/current" ] || { echo "COMPILER-JVM-FAILED	$lib	exit $rc before a program	$X/jvm-$jvms.txt" ; break ; }
        row=$(cat "$X/current")
        if ! grep -qF "$row	" "$X/compiles.tsv" ; then
            echo "The compiler's JVM died at this program, exit $rc." >> "$X/raw/$(tr '\t' / <<< "$row").compile"
            printf '%s\t%s\t%s\t%s\n' "$row" $rc $((($(date +%s)-$(stat -c %Y "$X/current"))*1000)) "its JVM died, exit $rc, a new one goes on" >> "$X/compiles.tsv"
        fi
        printf 'JVM-ENDED\t%s\t%s\t%s\n' "$lib" "$(tr '\t' / <<< "$row")" "$(grep -F "$row	" "$X/compiles.tsv" | cut -f5)" >> "$X/notes.txt"
    done
    rm -rf "$C"
    most=$(sed -n 's/^MEMORY\t//p' "$X/notes.txt" | sort -n | tail -1)
    echo "COMPILES	$lib	$(wc -l < "$X/compiles.tsv") programs in $(($(date +%s)-t0)) s, $jvms JVM(s), at most ${most:-?} MiB"
    sed -e '/^MEMORY/d' -e "s/^SLOW\t/SLOW\t$lib\t/" "$X/notes.txt"
}

# run_all <library's folder>: the compiled programs run, two at a time, and the two drivers' results in the subset's order.
run_all () {
    local D="$1" q
    rm -rf "$D/claims" "$D/raw" "$D"/queue[12] ; mkdir -p "$D/claims"
    for q in 1 2 ; do
        mkdir -p "$D/queue$q/root" ; cp "$D/subset.txt" "$D/queue$q/"
        cp -a "$D/root/pristine" "$D/queue$q/root/ladder-caches" ; ln -s "$D/root/pristine" "$D/queue$q/root/pristine"
        SUITE_COMPILED="$D/compiled" SUITE_CLAIMS="$D/claims" driver "$D/queue$q" &
    done
    wait
    cat "$D"/queue[12]/results.tsv | awk -F'\t' 'NR==FNR { row[$1 FS $2] = $0 ; next } ($1 FS $2) in row { print row[$1 FS $2] }' - "$D/subset.txt" > "$D/results.tsv"
    mkdir -p "$D/raw" ; cp -a "$D"/queue1/raw/. "$D"/queue2/raw/. "$D/raw/"
    rm -rf "$D"/queue[12]/root "$D"/queue[12]/raw "$D/claims"
    [ -n "${SUITE_KEEP:-}" ] || rm -rf "$D/compiled/files"     # SUITE_KEEP=1 keeps each program's jar and trees
}

# lane <library's folder>: the pristine caches first, by the driver on an empty list, which makes them where there are
# none, and sees one program of the library's print PASS.
lane () {
    local D="$1"
    [ -s "$D/subset.txt" ] || return 0
    mkdir -p "$D/first" ; : > "$D/first/subset.txt" ; ln -sfn "$D/root" "$D/first/root"
    [ ! -d "$D/root/pristine" ] || { rm -rf "$D/root/ladder-caches" ; cp -a "$D/root/pristine" "$D/root/ladder-caches" ; }
    driver "$D/first" || { echo "NOT-STARTED	${D##*/}	$D/first/driver.txt" ; return 1 ; }
    compile_all "$D" && run_all "$D"
}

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
        find "$C/analyzed_cache" "$C/bytecode_cache" \( -type f -o -type l \) 2>/dev/null | grep -v -E "/(fortress\.)?($lib)(\.jar|-[^/]*)\$" | tr '\n' '\0' | xargs -0 -r rm -f
        find "$C/bytecode_cache" -mindepth 1 -type d -name '*.parts*' -empty -delete 2>/dev/null     # of a linked program
    elif [ -d "$R/pristine" ] ; then cp -a "$R/pristine/." "$C/" ; old=$(cat "$R/library.stamp" 2>/dev/null) ; fi
    touch "$R/asked"
    ( cd ProjectFortress && FORTRESS_LIBRARY=one FORTRESS_CACHES="$C" FORTRESS_THREADS=1 \
          JAVA_FLAGS="-Xmx4g -Xss64m -Dfortress.caches=$C -Djava.io.tmpdir=$R/ladder-tmp" \
          timeout -k 5 1800 ../bin/fortress junit one_library_tests/OneLibraryComponents.test ) > "$W/one/library.txt" 2>&1
    grep -q '^OK (' "$W/one/library.txt" || { echo "ONE-LIBRARY-NOT-BUILT	$W/one/library.txt" ; return 1 ; }
    # What another build of the compiler left has to be made again. If it was not, the caches gave a stale answer.
    if [ -n "$old" ] && [ "$old" != "$new" ] && [ -z "$(find "$C/bytecode_cache" -name '*FortressLibrary.jar' -newer "$R/asked")" ] ; then
        echo "ONE-LIBRARY-STALE	the compiler has changed since the library in $R was made, and did not make it again" ; return 1
    fi
    rm -rf "$R/pristine" "$R/ladder-caches" ; mv "$C" "$R/pristine" ; cp -a "$R/pristine" "$R/ladder-caches" ; echo "$new" > "$R/library.stamp"
}

SUITE_JAVA_FLAGS=${SUITE_JAVA_FLAGS:-}   # more options for the compiling JVM, as -Dsuite.limit=<seconds>
( one_library && FORTRESS_LIBRARY=one lane "$W/one" ) > "$W/one/lane.txt" 2>&1 &
lane "$W/prelude" > "$W/prelude/lane.txt" 2>&1
wait
cat "$W/prelude/lane.txt" "$W/one/lane.txt"
python3 -B "$HERE/judge.py" "$LIST" "$W" "$O" "$@"
