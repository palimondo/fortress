#!/bin/bash
# The gate's checker-count stage: run the bytecode compiler's static checker over the
# INTERPRETER's library, with the interpreter's prelude in scope, and print the per-api
# error table, the total and the crash line that follows it.
#
# Why it exists: POSITIONS.md, 2026-09-21, "the library route" - one library, the
# interpreter's, becomes the library the compiler checks - and step 1 of
# coordinator/library-route-judgement.md, which makes the distance to that goal a
# permanent gate stage rather than a one-off script. A change in the count is reported, not red (checker-gate-review.md).
#
# Run from $FORTRESS_HOME with explorations/experiment/env.sh sourced, after ant compileAll:
#
#     explorations/coordinator/tools/checker-count/run.sh <out-file> [scratch-dir]
#
# It writes the table to <out-file> and prints it. Nothing in the tree is touched: the
# driver's class and the checker's caches go to the scratch directory (default: $TMPDIR
# or /tmp), and the caches are given to the JVM as -Dfortress.caches, honoured through
# repository/ProjectProperties.java, so default_repository/ is never read or written.
# Exit 0 if the table holds a total; 1 if no table could be produced, or if the table holds
# no total because the run's errors are not the checker's (#stopped, below). It needs no
# library rebuild and no warm cache.
#
# The compiler is the tree's own, as it is: ../check-stages/CheckStages.java gives it the
# settings of the command typecheck and the one library, so the run ends after the type
# checker, and prints what the checker's listener is told. Its header describes the lines.
#
# The overloading checker's memo is off (-Dfortress.analyzer.overload.cache=false, read by
# OverloadingChecker.scala), since 2026-09-27 (climb batch 7). The memo reuses a
# "valid" verdict only between contexts with the same key, but its exclusion test reads
# signatures that the key does not hold (FACTS.md, F-43), so the count runs with it off.
# The table's "#cache" row says so.
#
# The table, tab-separated, every row tagged:
#   #api        one row per api the checker checked, with the errors that it shows of that api
#   #total      the errors that the programmer is shown, which the run's last "File X has N
#               errors." line counts, or 0 for a clean check
#   #locations  the distinct file:line those errors were reported at
#   #stopped    in place of #total and #locations, when the checker never reached the
#               component and the run had errors: they are a phase's before it, such as the
#               parser's or the name binding's. It names the target, that line and the files
#               the errors were reported in. The gate's checker_compare reads a table with no
#               #total row as NO TOTAL, red.
#   #crash      the first crash of a stage of the check, or none
#   #cache      whether the overloading checker's memo is on (it is off: above)
# test_run.py beside this script tests these readings on canned run outputs.
#
# The scratch folder keeps its caches from one run to the next, and nobody empties it: the compiler finds there what it
# made of these very sources, and checks the rest (POSITIONS.md, P-211). Only a check without an error leaves an entry
# (repository/GraphRepository.java, keep), so an api of the last table that was found and not checked has 0 errors now,
# whatever it had in that table: a text that comes back is found again, and the table is the one between's. If the target
# was found, nothing was checked but the api of the Java helpers, which has no entry and is made in each run: the count is
# 0, and the crash line is that of the last table with a count of 0, clean.txt beside it. If then no entry of the target
# names this build of the compiler (repository/Fingerprint.java), the caches gave a stale answer: there is no table, and
# this exits 1. The out file is removed first, so that no table of an earlier run stands for this one's.
set -u

OUT=${1:-}
if [ -z "$OUT" ] ; then echo "usage: $0 <out-file> [scratch-dir]" >&2 ; exit 1 ; fi
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT" ;; esac
FH=${FORTRESS_HOME:-$PWD}
D="$FH/explorations/coordinator/tools/checker-count"
TARGET=Library/FortressLibrary.fss
SCRATCH=${2:-${TMPDIR:-/tmp}/checker-count.$$}
OVERLOAD_CACHE=false     # the overloading checker's memo, off: see the header

rm -f "$OUT"
rm -rf "$SCRATCH/classes"     # it stands first on the classpath, so a class that another driver left there would hide the tree's
mkdir -p "$SCRATCH/classes" "$SCRATCH/caches" "$(dirname "$OUT")" || exit 1
STAMP=$(cat "${COUNT_STAMP:-$FH/ProjectFortress/build/implementation.stamp}" 2>/dev/null)
CP=$("$FH/bin/fortress_classpath" 2>/dev/null | tail -1)
if [ -z "$CP" ] ; then echo "checker-count: no classpath from bin/fortress_classpath" >&2 ; exit 1 ; fi

# 1. build the driver against the tree's own classpath
if ! javac -nowarn -encoding UTF-8 -cp "$CP" -d "$SCRATCH/classes" "$D/../check-stages/CheckStages.java" > "$SCRATCH/javac.txt" 2>&1 ; then
    echo "checker-count: javac failed; see $SCRATCH/javac.txt" >&2 ; tail -20 "$SCRATCH/javac.txt" >&2 ; exit 1
fi

# 2. check the interpreter's library under a private cache
( cd "$FH" && timeout -k 10 1800 java $(grep -v '^#' "$FH/bin/fortress_jvm_flags") -Xmx4g -Xss64m -XX:-OmitStackTraceInFastThrow \
       -Dfortress.caches="$SCRATCH/caches" -Dfortress.library=one -Dfortress.analyzer.overload.cache=$OVERLOAD_CACHE \
       -cp "$SCRATCH/classes:$CP" CheckStages "$TARGET" ) > "$SCRATCH/run.txt" 2>&1
RC=$?
TAB=$(printf '\t')
if ! grep -q '^### all seconds=' "$SCRATCH/run.txt" || grep -q '^### target-crash ' "$SCRATCH/run.txt" ; then
    echo "checker-count: the run printed no error total (rc=$RC); see $SCRATCH/run.txt" >&2
    tail -20 "$SCRATCH/run.txt" >&2 ; exit 1
fi
CHECKED= CLEAN=
if grep -q "^@@SC UNIT${TAB}component " "$SCRATCH/run.txt" ; then
    CHECKED=yes
    # A clean check: no unit shows an error. What the check died of is the crash line's.
    grep -q "^@@SC UNIT${TAB}.*${TAB}shown=[1-9]" "$SCRATCH/run.txt" || CLEAN=yes
fi
# The target found: the run ended well, and the checker was not called for it.
FOUND=
if [ -z "$CHECKED" ] && [ "$RC" = 0 ] && [ -f "$SCRATCH/table.txt" ] ; then
    if [ "$STAMP" != "$(cat "$SCRATCH/table.stamp" 2>/dev/null)" ] \
       && ! grep -qsxF "compiler $STAMP" "$SCRATCH"/caches/analyzed_cache/FortressLibrary-*.fingerprint ; then
        echo "checker-count: another build of the compiler made the entries of $SCRATCH/caches, and it did not check $TARGET again: a stale answer" >&2
        exit 1
    fi
    CLEAN=yes FOUND=yes
fi
if [ -z "$CLEAN" ] && ! grep -q 'has [0-9]* errors\?\.$' "$SCRATCH/run.txt" ; then
    echo "checker-count: the run printed no error total (rc=$RC); see $SCRATCH/run.txt" >&2
    tail -20 "$SCRATCH/run.txt" >&2 ; exit 1
fi

# 3. the table. One row per api the checker checked, with the errors it shows of it; then the
#    total, the number of distinct file:line the errors were reported at, and the first crash
#    the checker survived. Rows are sorted so that two runs of the same tree are byte-equal.
#    A clean check's total and locations are 0. Errors of a run that never reached the
#    component are not all the checker's, and #stopped takes the total's place.
APIS_CHECKED=$(grep -c "^@@SC UNIT${TAB}api " "$SCRATCH/run.txt")
STOPPED=
if [ -z "$CLEAN" ] && [ -z "$CHECKED" ] ; then
    AT=$(grep -oE '^/[^ ]+:[0-9]+:' "$SCRATCH/run.txt" | sed -E "s#^$FH/##; s#:[0-9].*##" | sort -u | paste -sd, - | sed 's/,/, /g')
    STOPPED="$TARGET stopped with errors that the checker did not report, from a phase before it such as parse, so the run measured no total: \"$(grep -E '^File .* has [0-9]+ errors?\.$' "$SCRATCH/run.txt" | tail -1)\", at ${AT:-no location}; the checker checked $APIS_CHECKED apis and no component"
fi
{
    printf '#api\terrors\n'
    { sed -nE "s/^@@SC UNIT${TAB}api ([^ ]+)${TAB}shown=([0-9]+)$/\1${TAB}\2/p" "$SCRATCH/run.txt"
      # what was found and not checked; a run that stopped before the checker says nothing of it, and shows the last row
      [ ! -f "$SCRATCH/table.txt" ] || grep -v '^#' "$SCRATCH/table.txt" | if [ -n "$STOPPED" ] ; then cat ; else sed 's/\t.*/\t0/' ; fi ; } \
        | awk -F'\t' '!seen[$1]++' | sort -u
    if [ -n "$CLEAN" ] ; then
        printf '#total\t0\n#locations\t0\n'
    elif [ -z "$STOPPED" ] ; then
        printf '#total\t%s\n' "$(grep -oE 'has [0-9]+ errors?\.$' "$SCRATCH/run.txt" | tail -1 | grep -oE '[0-9]+')"
        printf '#locations\t%s\n' "$(grep -oE '^/[^ ]+:[0-9]+:' "$SCRATCH/run.txt" | sort -u | wc -l | tr -d ' ')"
    else
        printf '#stopped\t%s\n' "$STOPPED"
    fi
    crash=$(awk -F'\t' '
        $1 == "@@SC CRASH"      { print $3 " CRASHED on " $2 " : " $4 ": " $6 " at " $5 ; exit }
        $1 == "@@TC DECL-CRASH" { print "typecheck CRASHED on " $2 " " $3 " : " $4 ": " $6 " at " $5 ; exit }' "$SCRATCH/run.txt" | sed "s#$FH/##g")
    if [ -n "$FOUND" ] ; then grep '^#crash' "$SCRATCH/clean.txt" 2>/dev/null || grep '^#crash' "$SCRATCH/table.txt"
    else printf '#crash\t%s\n' "${crash:-none}" ; fi
    printf '#cache\toverloading memo %s (-Dfortress.analyzer.overload.cache=%s)\n' \
           "$( [ "$OVERLOAD_CACHE" = false ] && echo off || echo on )" "$OVERLOAD_CACHE"
} > "$OUT"

[ -n "$STOPPED" ] || { cp "$OUT" "$SCRATCH/table.txt" ; echo "$STAMP" > "$SCRATCH/table.stamp" ; }
[ -z "$CLEAN" ] || cp "$OUT" "$SCRATCH/clean.txt"
cat "$OUT"
[ -z "$FOUND" ] || echo "# checker-count: $TARGET was not checked again: $SCRATCH/caches holds what this compiler made of these sources"
echo "# checker-count: full output $SCRATCH/run.txt, rc=$RC"
[ -z "$STOPPED" ]
