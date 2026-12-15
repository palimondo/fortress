#!/bin/bash
# The gate's distance stage: the compiled checker over the whole interpreter library, the
# fourteen components, the prelude's twelve and the two that List imports, and their apis,
# every stage of every unit run whatever the earlier stages reported, so that nothing hides
# behind an early return; one table.
#
# Why it exists: Pavol's answer 11 (POSITIONS.md, 2026-09-26): the full measurement of the
# distance to the switch-over "becomes a report-only stage of phase 3's gates, whose job is
# driving it down". The checker-count stage beside it (../checker-count/run.sh) sees only
# the errors before each api's early return, 62 of about 1,740 on 2026-09-27.
#
# Run from $FORTRESS_HOME with explorations/experiment/env.sh sourced, after ant compileAll:
#
#     explorations/coordinator/tools/distance/run.sh <out-file> [scratch-dir] [setting]
#
# It writes the table to <out-file> and prints it. Nothing in the tree is touched: the
# shadow sources and classes, the driver, the checker's caches (-Dfortress.caches) and the
# JVM's temporary directory (so Rats! leaves nothing in /tmp) go to the scratch directory
# (default: $TMPDIR or /tmp), and the caches are deleted at the end. It never removes
# /tmp/fortress*rats, which other runs on the machine use. Exit 0 if the table was
# produced, 1 if it could not be. One JVM, -Xmx4g, one busy core: 789 s on the idle 4-CPU
# container on 2026-09-27, 14 to 24 minutes under load 7 to 18 (switch-over-distance-flat.md
# section 5); the table's #seconds and #machine rows say what each run took and where.
#
# The setting: "compile" by default, the compile command's own: DistanceMulti's -setting
# compile takes the extends-Object pre-desugaring from the line that opens
# Shell.useCompilerLibraries() in the tracked ProjectFortress/src/com/sun/fortress/Shell.java,
# read at each run (the run stops, with no total, if that line is not there; its "### order="
# line prints the switch it read, extendsObject=...), and turns the compiled-expression
# desugaring on, as the compile path does. Answer 11 names the compile path's setting. That
# line sets the switch off, the implicit bound Any of P-42 (R-412), so the default runs as
# "any", which fixes the switch off whatever Shell.java says; with the switch on, the compile
# setting gave 685 errors on climb batch 22's code, 580 on the bound Object (F-111). "any"
# differs from walk's setting by the compiled-expression desugaring: on the tree of 2026-09-27
# 1,746 to 1,747 errors against 1,737 to 1,738 (FACTS.md, "The true distance to the
# switch-over"). The third argument, any or walk, runs another setting, for a comparison
# with the measurements on file; the gate never passes it.
#
# The overloading checker's memo is off (-Dfortress.analyzer.overload.cache=false), as in
# every run of the measurement: it reuses a "valid" verdict only between contexts with
# the same key, but its exclusion test reads signatures that the key does not hold
# (FACTS.md, F-43).
#
# The sources beside this script are copies, taken 2026-09-27, so that the gate does not
# depend on a probe directory, as the checker-count stage's were: DistanceMulti.java from
# perf-probes/prelude/switch-over-distance-flat/ (35ef70584); shadow-patch.py from
# perf-probes/prelude/desugar-codegen/ (e5d8cdbd2); add-patch.py and errors.py from
# perf-probes/prelude/switch-over-distance/ (a7e3df9ad, 14d2f9839); classify.py from
# perf-probes/prelude/distance-triage/ (e17a9badc); all unchanged but classify.py, which since
# R-577 finds the library places that name three of its classes by their declarations in
# the tree's sources ($FH, passed to table.py), not by line ranges. table.py is new: it
# counts as those scripts count and prints the rows below. The shadow classes are not
# copies: they are made from the tracked sources at every run by text edits that must each
# match exactly once (shadow-patch.py, add-patch.py), so there is no copied checker to go
# stale silently; an edit that no longer matches stops the run before the checker starts,
# and the table then says so in its #shadow row, with no counts.
#
# The table, tab-separated, every row tagged:
#   #distance   the setting, the switches and the fourteen targets
#   #total      distinct errors; or "none:" and why, when no total was measured, as when a
#               target stopped with errors the stage does not count, such as a parse error,
#               or an api that only a later target checks reported errors (table.py)
#   #kind       by kind (errors.py): exclusion, comprises, overloading, return-type, ...
#   #class      by root cause (classify.py, distance-triage.md section 2), with its name
#   #check      a disagreement: errors.py's and table.py's totals, or sites classify.py cannot
#               find in the tree's library source
#   #unit       by the unit that printed the error first
#   #crash      each declaration, stage or target the checker crashed on
#   #seconds    the run's wall time, and FortressLibrary's, the part that takes it
#   #machine    nproc, CPU model and MHz, load at start, JDK, FORTRESS_THREADS
#   #shadow     whether every shadow edit matched the tracked sources; the last row
# ../distance/compare.sh compares two tables. The run-to-run variation is 2 to 4 errors,
# in the comparisons' and Maybe's pairs and the joins of array bodies (switch-over-
# distance-flat.md section 5).
set -u

OUT=${1:-}
if [ -z "$OUT" ] ; then echo "usage: $0 <out-file> [scratch-dir] [any|walk|compile]" >&2 ; exit 1 ; fi
case "$OUT" in /*) ;; *) OUT="$PWD/$OUT" ;; esac
FH=${FORTRESS_HOME:-$PWD}
D="$FH/explorations/coordinator/tools/distance"
SCRATCH=${2:-${TMPDIR:-/tmp}/distance.$$}
case "$SCRATCH" in /*) ;; *) SCRATCH="$PWD/$SCRATCH" ;; esac
SETTING=${3:-compile}
case "$SETTING" in any|walk|compile) ;; *) echo "distance: unknown setting $SETTING" >&2 ; exit 1 ;; esac
FLAGS="-Dprobe.tolerant=true -Dprobe.all=true -Dfortress.analyzer.overload.cache=false"
COMPONENTS="Library/FortressLibrary.fss Library/RangeInternals.fss ProjectFortress/LibraryBuiltin/FortressBuiltin.fss
 ProjectFortress/LibraryBuiltin/NativeArray.fss Library/List.fss Library/String.fss Library/FlatString.fss Library/Stream.fss
 ProjectFortress/LibraryBuiltin/NatReflect.fss Library/TypeProxy.fss Library/Writer.fss ProjectFortress/LibraryBuiltin/AnyType.fss
 Library/CovariantCollection.fss Library/OneShotFlag.fss"

rm -rf "$SCRATCH/shadow-src" "$SCRATCH/shadow-classes" "$SCRATCH/classes" "$SCRATCH/caches" "$SCRATCH/tmp"
mkdir -p "$SCRATCH/shadow-src" "$SCRATCH/shadow-classes" "$SCRATCH/classes" "$SCRATCH/caches" "$SCRATCH/tmp" \
         "$(dirname "$OUT")" || exit 1
CP=$("$FH/bin/fortress_classpath" 2>/dev/null | tail -1 | sed 's#:[^:]*/default_repository/caches/bytecode_cache##')
if [ -z "$CP" ] ; then echo "distance: no classpath from bin/fortress_classpath" >&2 ; exit 1 ; fi
# The JDK is java -version's version line, not its first: a JVM prints "Picked up _JAVA_OPTIONS: ..." before it
# when that variable is set, as the container rebuilt on 2026-12-07 sets it, and climb batch 38b's table held that
# notice in place of its JDK (reviews/batch-38b-review.md, Part 1, finding 6).
MACHINE="nproc=$(nproc); $(grep -m1 'model name' /proc/cpuinfo | sed 's/^[^:]*: *//'); $(grep -m1 'cpu MHz' /proc/cpuinfo | sed 's/^[^:]*: *//') MHz; load at start $(cut -d' ' -f1-3 /proc/loadavg); $(java -version 2>&1 | grep -m1 ' version "'); FORTRESS_THREADS=${FORTRESS_THREADS:-unset}"

# 1. the shadows, from the tracked sources (perf-probes/prelude/switch-over-distance/make-shadows.sh's
#    steps), and the driver; a text edit that no longer matches is the one way this can go stale
SHADOW="every shadow edit matched the tracked sources"
if ! ( cd "$FH" && python3 "$D/shadow-patch.py" ProjectFortress/src/com/sun/fortress "$SCRATCH/shadow-src" \
                && python3 "$D/add-patch.py" "$SCRATCH/shadow-src" ) > "$SCRATCH/shadows.txt" 2>&1 ; then
    SHADOW="STALE: a shadow edit no longer matches the tracked sources: $(grep -E '^AssertionError' "$SCRATCH/shadows.txt" | tail -1 | tr -s ' ' | cut -c1-200); see $SCRATCH/shadows.txt"
elif ! javac -nowarn -encoding UTF-8 -cp "$CP" -d "$SCRATCH/shadow-classes" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/StaticChecker.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/phases/TypeCheckPhase.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/phases/DesugarPhase.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/phases/CodeGenerationPhase.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/codegen/CodeGen.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/compiler/Desugarer.java" \
        "$SCRATCH/shadow-src/com/sun/fortress/nodes_util/NodeComparator.java" >> "$SCRATCH/shadows.txt" 2>&1 ; then
    SHADOW="STALE: the shadow sources no longer compile against the tree; see $SCRATCH/shadows.txt"
elif ! javac -nowarn -cp "$CP" -d "$SCRATCH/classes" "$D/DistanceMulti.java" >> "$SCRATCH/shadows.txt" 2>&1 ; then
    SHADOW="STALE: DistanceMulti.java no longer compiles against the tree; see $SCRATCH/shadows.txt"
fi

# 2. the run: one JVM, the fourteen components, FortressLibrary first so that its run checks
#    the apis that it imports, at any depth, with every stage (DistanceMulti.java's header);
#    an api that only a later target imports, as OneShotFlag's, is checked as the tracked
#    method checks it and prints only its count, which table.py reads
RC=
case "$SHADOW" in
  STALE*) : > "$SCRATCH/run.txt" ;;
  *) S=$(date +%s)
     ( cd "$FH" && timeout -k 30 5400 java $(grep -v '^#' "$FH/bin/fortress_jvm_flags") -Xmx4g -Xss64m -XX:-OmitStackTraceInFastThrow \
           -Djava.io.tmpdir="$SCRATCH/tmp" -Dfortress.caches="$SCRATCH/caches" $FLAGS \
           -cp "$SCRATCH/shadow-classes:$SCRATCH/classes:$CP" DistanceMulti -order check -setting "$SETTING" $COMPONENTS
     ) > "$SCRATCH/run.txt" 2>&1
     RC=$? ; ELAPSED=$(( $(date +%s) - S ))
     rm -rf "$SCRATCH/caches" "$SCRATCH/tmp" ;;
esac

# 3. the table. errors.py's tally and its one-row-per-error list stay in the scratch
#    directory for whoever needs the sites (compare-sites, the review); table.py's rows go
#    into the table, and their total is checked against errors.py's own count.
{
    printf '#distance\tsetting %s; %s; %s\n' "$SETTING" "$FLAGS" "$(echo $COMPONENTS | wc -w) components in one JVM (DistanceMulti -order check)"
    if grep -q '^### all seconds=' "$SCRATCH/run.txt" ; then
        python3 -B "$D/table.py" "$SCRATCH/run.txt" "$FH" > "$SCRATCH/rows.txt" 2>&1
        cat "$SCRATCH/rows.txt"
        python3 "$D/errors.py" "$SCRATCH/errors.tsv" "$SCRATCH/run.txt" > "$SCRATCH/tally.txt" 2>&1
        E=$(sed -n 's/^# \([0-9]*\) distinct errors.*/\1/p' "$SCRATCH/tally.txt")
        T=$(awk -F'\t' '$1 == "#total" { print $2 }' "$SCRATCH/rows.txt")
        case "$T" in none*) ;; *)
        [ "$E" = "$T" ] || printf '#check\terrors.py counts %s, table.py %s: the two normalisations differ on this run; see %s\n' "$E" "$T" "$SCRATCH/tally.txt" ;; esac
        printf '#seconds\t%s\tFortressLibrary %s\n' "${ELAPSED:-?}" "$(sed -n 's/^### done Library\/FortressLibrary.fss rc=-\{0,1\}[0-9]* seconds=\([0-9]*\)$/\1/p' "$SCRATCH/run.txt")"
    else
        case "$SHADOW" in
          STALE*) printf '#total\tnone: the checker did not run\n' ;;
          *) printf '#total\tnone: the run ended without its last line (rc=%s); see %s\n' "${RC:-?}" "$SCRATCH/run.txt" ;;
        esac
    fi
    printf '#machine\t%s\n' "$MACHINE"
    printf '#shadow\t%s\n' "$SHADOW"
} > "$OUT"

cat "$OUT"
echo "# distance: full output $SCRATCH/run.txt, rc=${RC:-not run}; errors.py's tally $SCRATCH/tally.txt"
grep -q '^#total	[0-9]' "$OUT"
