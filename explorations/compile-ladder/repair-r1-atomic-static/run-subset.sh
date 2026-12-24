#!/bin/bash
# Compile-path ladder, restricted to the files this rung can affect.
#
# A copy of ../run-ladder.sh with two changes: the ladder root and output
# directory are private to this worktree, and the two whole-corpus loops are
# replaced by one driven by subset.txt (corpus<TAB>file per line).
#
# Pushes every interpreter test program (ProjectFortress/tests/*.fss) and every
# file in ProjectFortress/not_working_library_tests/ through the compiler path
# unchanged and records how far each one gets.
#
# Reproduce:  bash explorations/compile-ladder/run-ladder.sh
# Outputs:    explorations/compile-ladder/raw/<corpus>/<name>.{compile,run}
#             explorations/compile-ladder/results.tsv
#
# The run uses a private cache tree so it never touches default_repository/caches
# (fortress.caches system property + FORTRESS_CACHES env; ProjectProperties.java:283,
# same mechanism the suite uses at build.xml:941-943), and a private java.io.tmpdir
# so the 5.8 MB Rats! temp directory of every grammar-importing run (RatsUtil.java:138-144)
# is swept per file instead of filling the disk.

set -u

source "$(dirname "${BASH_SOURCE[0]}")/../../../explorations/experiment/env.sh"

LADDER_ROOT="${LADDER_ROOT:-$FORTRESS_HOME/tmp/ladder-r1}"
export LADDER_CACHES="$LADDER_ROOT/ladder-caches"
export LADDER_TMP="$LADDER_ROOT/ladder-tmp"
export FORTRESS_CACHES="$LADDER_CACHES"
export JAVA_FLAGS="-Xmx2g -Xss64m -Dfortress.caches=$LADDER_CACHES -Djava.io.tmpdir=$LADDER_TMP"

PRISTINE="$LADDER_ROOT/pristine"
OUT="$FORTRESS_HOME/explorations/compile-ladder/repair-r1-atomic-static"
RAW="$OUT/raw"
TSV="$OUT/results.tsv"

COMPILE_TIMEOUT=120
RUN_TIMEOUT=60
MIN_FREE_KB=512000

mkdir -p "$RAW/tests" "$RAW/not_working_library_tests" "$LADDER_TMP"

disk_guard () {
    local free
    free=$(df -P / | awk 'NR==2{print $4}')
    if [ "$free" -lt "$MIN_FREE_KB" ]; then
        echo "STOP: only ${free} KB free on / (floor ${MIN_FREE_KB} KB)" | tee -a "$OUT/ladder.log"
        exit 2
    fi
    echo "-- disk free ${free} KB, cache $(du -sm "$LADDER_CACHES/" | cut -f1) MB"
}

# Step 1: the compiler-world library, in the order repo-internals.md gives.
build_library () {
    cd "$FORTRESS_HOME/ProjectFortress" || exit 1
    local f
    for f in LibraryBuiltin/AnyType.fss LibraryBuiltin/CompilerBuiltin.fss \
             ../Library/CompilerLibrary.fss ../Library/CompilerAlgebra.fss \
             ../Library/CompilerSystem.fss ; do
        echo "library: $f"
        timeout 600 ../bin/fortress compile "$f" || { echo "LIBRARY BUILD FAILED on $f"; exit 1; }
    done
}

# Step 2: one known-good compiled program must print PASS before the ladder starts.
sanity () {
    cd "$FORTRESS_HOME/ProjectFortress" || exit 1
    timeout 200 ../bin/fortress compile library_tests/Integer1.fss > /dev/null 2>&1 || return 1
    timeout 60 ../bin/fortress run Integer1 2>&1 | grep -q PASS
}

# Keep only the library's own cache entries; a program's entries are never reused. Not where step 7 of the gate compiled
# the programs (take_compiled, below): they lie together in this folder, and every run finds its own there.
prune_cache () {
    [ -z "${SUITE_COMPILED:-}" ] || return 0
    # Links too, and the folders of links that a linked program has: bytecode_cache maps a component's name to its code by one.
    ( cd "$LADDER_CACHES" && find . \( -type f -o -type l \) -print ) | sort > "$LADDER_TMP/.now"
    ( cd "$PRISTINE" && find . \( -type f -o -type l \) -print ) | sort > "$LADDER_TMP/.keep"
    comm -23 "$LADDER_TMP/.now" "$LADDER_TMP/.keep" | while read -r p; do
        rm -f "$LADDER_CACHES/$p"
    done
    ( cd "$PRISTINE" && find . -type l -print ) | while read -r p; do
        [ "$(readlink "$LADDER_CACHES/$p")" = "$(readlink "$PRISTINE/$p")" ] || { rm -f "$LADDER_CACHES/$p"; cp -a "$PRISTINE/$p" "$LADDER_CACHES/$p"; }
    done
    [ ! -d "$LADDER_CACHES/bytecode_cache" ] || find "$LADDER_CACHES/bytecode_cache" -mindepth 1 -type d -name '*.parts*' -empty -delete
}

# A program whose compiled run fails, and that imports an api whose component is on the source path and has no jar in
# the pristine caches, is linked and run again, as fortress link links it: fortress compile builds no component that
# the program imports, so its run dies at that component's first class. So died tests/GenericMethodBoundSameNameWalk.fss
# at climb batch 38's gate step 7, its helper in ProjectFortress/test_library/, 'NoClassDefFoundError:
# BoundSameNameTrait$Wd' (ledger R-1284), and a program of tests/ that imports the library's System, which no jar of
# the one library's fourteen components holds, 'NoClassDefFoundError: System' (ledger R-1594). fortress link compiles
# each component that implements an api that the program imports and has no analysis in the caches, then the program
# (Shell.java, link; GraphRepository.java, getLinkedComponent and addRootComponents); walk loads such a component
# itself. The linked attempt's outputs and codes stand for the program, the first run's output is kept as
# <name>.fss.unlinked.run, and the driver's line names the command. A program whose compiled run passes is never
# linked, so no verdict that passes today changes: tests/oddJuxt.fss passes compiled, and linked its helper
# oddJuxtComp is refused, 'The following declarations in API oddJuxtComp are not matched by the declarations in
# component oddJuxtComp ... due to different excludes clauses for traits'.
#
# The components without a jar: each X.fss of the source path's folders (default_repository/configuration,
# fortress.source.path: the driver's directory ProjectFortress/, LibraryBuiltin/, Library/ and test_library/) whose
# jar, X.jar or fortress.X.jar, is not in the pristine caches' bytecode_cache/: every helper of test_library/, and
# every library component outside the library that the pristine caches hold (the prelude's five, or the one
# library's fourteen of one_library_tests/OneLibraryComponents.test). Read once, after the pristine caches are made.
unbuilt_components () {
    local d c
    for d in "$FORTRESS_HOME/ProjectFortress" "$FORTRESS_HOME/ProjectFortress/LibraryBuiltin" \
             "$FORTRESS_HOME/Library" "$FORTRESS_HOME/ProjectFortress/test_library" ; do
        ( cd "$d" 2>/dev/null && ls -- *.fss 2>/dev/null )
    done | sed 's/\.fss$//' | sort -u | while read -r c ; do
        [ -e "$PRISTINE/bytecode_cache/$c.jar" ] || [ -e "$PRISTINE/bytecode_cache/fortress.$c.jar" ] || echo "$c"
    done | sed 's/\./\\./g' | paste -sd'|'
}

imports_unbuilt () {
    [ -n "$UNBUILT" ] && grep -q -E "^[[:space:]]*import[[:space:]]+(api[[:space:]]+)?($UNBUILT)([.[:space:]]|$)" "$1"
}

component_of () {
    # component/api name as declared, which is what `fortress run` wants
    sed -n 's/^[[:space:]]*\(component\|api\)[[:space:]]\+\([A-Za-z0-9_.]\+\).*/\2/p' "$1" | head -1
}

run_one () {
    local corpus="$1" path="$2"
    local base name comp crc rrc t0 t1 ct rt note= cmd=compile
    base=$(basename "$path")
    name="${base%.*}"
    comp=$(component_of "$path")
    [ -n "$comp" ] || comp="$name"

    attempt "$cmd"
    [ -n "$crc" ] || { echo "$corpus/$base has no compile"; return; }
    if [ "${base##*.}" = "fss" ] && [ "$crc" -eq 0 ] && [ "$rrc" != 0 ] && imports_unbuilt "$path"; then
        mv -f "$RAW/$corpus/$base.run" "$RAW/$corpus/$base.unlinked.run"
        cmd=link
        attempt "$cmd"
    fi

    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
        "$corpus" "$base" "$comp" "$crc" "$rrc" "$ct" "$rt" "$note" >> "$TSV"
    echo "$corpus/$base $cmd crc=$crc rrc=$rrc ${ct}s"
}

# Step 7 of the gate compiles its programs together, before they run, into this caches folder
# (coordinator/tools/suite-compiled/run.sh, compile_all). Where SUITE_COMPILED names the folder of those compiles, a
# program's exit code, seconds and note come from its row there, and its output from beside it. A program without a row, its
# JVM never started, gets none here either: the judge calls it MISSING.
take_compiled () {
    local row
    row=$(awk -F'\t' -v c="$corpus" -v f="$base" '$1==c && $2==f' "$SUITE_COMPILED/compiles.tsv")
    [ -n "$row" ] || { crc= ; ct= ; return 1; }
    IFS=$'\t' read -r _ _ crc ct note <<< "$row"
    ct=$(awk "BEGIN{printf \"%.1f\", $ct/1000}")
    cp "$SUITE_COMPILED/raw/$corpus/$base.compile" "$RAW/$corpus/"
}

# attempt <compile|link>: the program compiled, or linked, then run if it is a component; sets crc, rrc, ct, rt.
attempt () {
    if [ "$1" = compile ] && [ -n "${SUITE_COMPILED:-}" ]; then
        take_compiled || return
    else
        t0=$(date +%s)
        timeout -k 5 "$COMPILE_TIMEOUT" ../bin/fortress "$1" "$path" \
            > "$RAW/$corpus/$base.compile" 2>&1
        crc=$?
        t1=$(date +%s); ct=$((t1-t0))
    fi

    rrc=""
    rt=""
    if [ "$crc" -eq 0 ] && [ "${base##*.}" = "fss" ]; then
        t0=$(date +%s)
        timeout -k 5 "$RUN_TIMEOUT" ../bin/fortress run "$comp" \
            > "$RAW/$corpus/$base.run" 2>&1
        rrc=$?
        t1=$(date +%s); rt=$((t1-t0))
    fi
}

main () {
    echo "=== ladder start $(date -Is) ==="
    disk_guard
    if [ ! -d "$PRISTINE" ]; then
        build_library
        rm -rf "$PRISTINE"; cp -a "$LADDER_CACHES" "$PRISTINE"
    fi
    [ -n "${SUITE_COMPILED:-}" ] || sanity || { echo "SANITY FAILED: library_tests/Integer1 did not print PASS"; exit 1; }
    [ -n "${SUITE_COMPILED:-}" ] || echo "sanity ok: library_tests/Integer1 compiles and prints PASS"
    prune_cache
    UNBUILT=$(unbuilt_components)

    : > "$TSV"
    cd "$FORTRESS_HOME/ProjectFortress" || exit 1

    # Several drivers share a list where SUITE_CLAIMS names a folder: each takes a program by making its number there.
    local n=0 i=0 line corpus f
    while IFS=$'\t' read -r corpus f; do
        [ -n "$corpus" ] || continue
        i=$((i+1)); [ -z "${SUITE_CLAIMS:-}" ] || mkdir "$SUITE_CLAIMS/$i" 2>/dev/null || continue
        run_one "$corpus" "$corpus/$f"
        n=$((n+1))
        rm -rf "${LADDER_TMP:?}"/fortress*rats
        if [ $((n % 10)) -eq 0 ]; then prune_cache; disk_guard; fi
    done < "$OUT/subset.txt"
    prune_cache
    echo "=== ladder done $(date -Is), $n files ==="
    disk_guard
}

main "$@"
