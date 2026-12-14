#!/bin/bash
# The gate's library monitor: the distance stage's driver over the components of the library outside the
# distance's fourteen, so that drift there is seen at every gate. Report-only: it exits 0 whatever it finds,
# and nothing it writes turns a gate red (README.md beside this script).
#
# Run from $FORTRESS_HOME, set up as the distance stage is, after ant compileAll:
#
#     explorations/coordinator/tools/library-monitor/run.sh <out-file> <scratch-dir> [baseline-sites]
#
# It writes <out-file> (library-monitor.txt) and, beside it, <out-file's stem>-sites.tsv, the run's site list,
# one line a site: hand kind, component, classify.py's class, errors.py's kind, location, message (the switch-over
# inventory's sites-b8fccfd90d.tsv's format). The delta compares that list with [baseline-sites], by default the
# newest landed explorations/compile-ladder/climb-batch-*/gate/library-monitor-sites.tsv, and before any landed
# one the inventory's sites-b8fccfd90d.tsv (F-290's count at climb batch 41's code).
#
# The method is explorations/perf-probes/switchover-inventory/sweep.sh's, adopted here: the distance stage's own
# run.sh, run unchanged but for its target list, over Library/FortressLibrary.fss first (so that its apis, at any
# depth, are checked with every stage, as in the stage), then every component of Library/ and
# ProjectFortress/LibraryBuiltin/ outside the stage's fourteen, the compiler's four files and GeneratorLibrary,
# in name order, then ExecutableProbe.fss beside this script, so that Executable, the one api without a
# component, is checked. The stage's shadows, driver and caches go to <scratch-dir>, nothing into the tree.
# DISTANCE_TOOLS names another distance folder (default: ../distance beside this one).
set -u
OUT=$(realpath -m "${1:?usage: run.sh <out-file> <scratch-dir> [baseline-sites]}")
SCRATCH=$(realpath -m "${2:?scratch-dir}")
FH=$(realpath "${FORTRESS_HOME:-$PWD}")
HERE=$(cd "$(dirname "$0")" && pwd)
D=$(cd "${DISTANCE_TOOLS:-$HERE/../distance}" && pwd)
SITES_OUT="${OUT%.txt}-sites.tsv"
REPO=$(git -C "$HERE" rev-parse --show-toplevel 2>/dev/null)
BASE=${3:-}
if [ -z "$BASE" ] ; then
  L=$(git -C "$REPO" log --diff-filter=A --name-only --pretty=format: -- \
        'explorations/compile-ladder/climb-batch-*/gate/library-monitor-sites.tsv' 2>/dev/null | grep -m1 'sites.tsv$')
  if [ -n "$L" ] ; then BASE="$REPO/$L"
  else BASE="$REPO/explorations/perf-probes/switchover-inventory/sites-b8fccfd90d.tsv" ; fi
fi
mkdir -p "$SCRATCH" "$(dirname "$OUT")"

FOURTEEN=$(sed -n '/^COMPONENTS="/,/"$/p' "$D/run.sh" | sed 's/^COMPONENTS=//' | tr -d '"' | tr ' ' '\n' | grep . | xargs -n1 basename)
T="Library/FortressLibrary.fss"
for f in $( cd "$FH" && ls Library/*.fss ProjectFortress/LibraryBuiltin/*.fss | sort -t/ -k2 ) ; do
  b=$(basename "$f")
  case " $(echo $FOURTEEN) CompilerBuiltin.fss CompilerLibrary.fss CompilerAlgebra.fss CompilerSystem.fss GeneratorLibrary.fss " in
    *" $b "*) continue ;; esac
  T="$T $f"
done
T="$T $HERE/ExecutableProbe.fss"
echo "$T" | tr ' ' '\n' | grep . > "$SCRATCH/targets.txt"

S=$(date +%s)
RC=
# the stage's script, with D pointing at the distance tools and the target list taken from TARGETS
sed -e "s#^D=.*#D=\"$D\"#" "$D/run.sh" | awk '{ print } /^COMPONENTS="/ { c = 1 } c && /"$/ { print "COMPONENTS=${TARGETS:-$COMPONENTS}" ; c = 0 }' > "$SCRATCH/run-copy.sh"
if grep -q '^COMPONENTS=\${TARGETS' "$SCRATCH/run-copy.sh" ; then
  ( cd "$FH" && FORTRESS_HOME="$FH" FORTRESS_CACHES="$SCRATCH/caches" TARGETS="$T" \
      bash "$SCRATCH/run-copy.sh" "$SCRATCH/sweep.txt" "$SCRATCH" ) > "$SCRATCH/sweep-run.txt" 2>&1
  RC=$?
else
  echo "library-monitor: the distance stage's target list moved; no run" > "$SCRATCH/sweep-run.txt"
  : > "$SCRATCH/sweep.txt"
fi
WALL=$(( $(date +%s) - S ))

python3 -B "$HERE/monitor.py" "$D" "$FH" "$SCRATCH" "$BASE" "$SITES_OUT" "$WALL" "${RC:-not run}" \
    > "$OUT" 2> "$SCRATCH/monitor-err.txt" \
  || printf '#library-monitor\tno report: monitor.py failed (%s); see %s\n' "$(tail -1 "$SCRATCH/monitor-err.txt")" "$SCRATCH/monitor-err.txt" >> "$OUT"
cat "$OUT"
echo "# library-monitor: the stage's table $SCRATCH/sweep.txt, its output $SCRATCH/run.txt, the sites $SITES_OUT"
exit 0
