#!/bin/bash
# sweep.sh <built tree> <out-file> <scratch-dir> [extra targets...]
#
# The switch-over inventory's full-library sweep: the gate's distance stage
# (explorations/coordinator/tools/distance/run.sh), run unchanged but for its target list, over
# Library/FortressLibrary.fss first (so that its apis, at any depth, are checked with every stage,
# as in the stage) and then every component of Library/ and ProjectFortress/LibraryBuiltin/ outside
# the stage's fourteen, the compiler's four files (CompilerBuiltin, CompilerLibrary, CompilerAlgebra,
# CompilerSystem) and GeneratorLibrary, in name order, then any extra targets (absolute paths).
# F-290's census took the same driver over the same set, without FortressLibrary first.
#
# <built tree> is a built, clean tree, such as a base build; nothing is written in it but the
# parser's own transient logs (old-fortress.sh's header): the stage's copy, its shadows, its
# caches (-Dfortress.caches and FORTRESS_CACHES, the same folder) and the JVM's temporary folder
# all go under <scratch-dir>, which must lie outside the tree. The distance tools are this
# checkout's, or the folder that DISTANCE_TOOLS names (for an older tree, that tree's own, whose
# shadow edits match its sources). Set up the call as the fortress-repo skill's build-and-caches
# part says. It exits as the stage does: 1 where the table has no total, as when Library/Avl.fss, a
# program kept in the library, stops before the checker (R-830); errors.py's tally in <scratch-dir>
# still counts every site.
set -u
TREE=$(realpath "${1:?usage: sweep.sh <built tree> <out-file> <scratch-dir> [extra targets...]}")
OUT=$(realpath -m "${2:?out-file}") ; SCRATCH=$(realpath -m "${3:?scratch-dir}") ; shift 3
case "$SCRATCH/" in "$TREE"/*) echo "sweep: scratch $SCRATCH is inside $TREE" >&2 ; exit 2 ;; esac
HERE=$(cd "$(dirname "$0")" && pwd) ; D=$(cd "${DISTANCE_TOOLS:-$HERE/../../coordinator/tools/distance}" && pwd)
mkdir -p "$SCRATCH"
FOURTEEN=$(sed -n '/^COMPONENTS="/,/"$/p' "$D/run.sh" | sed 's/^COMPONENTS=//' | tr -d '"' | tr ' ' '\n' | grep . | xargs -n1 basename)
T="Library/FortressLibrary.fss"
for f in $( cd "$TREE" && ls Library/*.fss ProjectFortress/LibraryBuiltin/*.fss | sort -t/ -k2 ) ; do
  b=$(basename "$f")
  case " $(echo $FOURTEEN) CompilerBuiltin.fss CompilerLibrary.fss CompilerAlgebra.fss CompilerSystem.fss GeneratorLibrary.fss " in
    *" $b "*) continue ;; esac
  T="$T $f"
done
T="$T $*"
# the stage's script, with D pointing at this checkout's tools and the target list taken from TARGETS
sed -e "s#^D=.*#D=\"$D\"#" "$D/run.sh" | awk '{ print } /^COMPONENTS="/ { c = 1 } c && /"$/ { print "COMPONENTS=${TARGETS:-$COMPONENTS}" ; c = 0 }' > "$SCRATCH/run-copy.sh"
grep -q '^COMPONENTS=\${TARGETS' "$SCRATCH/run-copy.sh" || { echo "sweep: the stage's target list moved" >&2 ; exit 1 ; }
# SWEEP_ORDER=full (with FORTRESS_LIBRARY=one, for the one library's tables): the code generator too, with
# the flags of the zero audit's census of refused declarations
# (one "@@CG OK|FAIL|PREFAIL" line a declaration in <scratch>/run.txt); the table's counts are then the checker's
if [ "${SWEEP_ORDER:-check}" = full ] ; then
  sed -i -e 's#-order check#-order full#' \
         -e 's#^FLAGS="\(.*\)"$#FLAGS="\1 -Dprobe.bottomCompare=true -Dprobe.skipOverloads=true -Dprobe.dumpErrors=true"#' "$SCRATCH/run-copy.sh"
  grep -q -- '-order full' "$SCRATCH/run-copy.sh" && grep -q 'probe.dumpErrors' "$SCRATCH/run-copy.sh" || { echo "sweep: the stage's order or flags moved" >&2 ; exit 1 ; }
fi
echo "$T" | tr ' ' '\n' | grep . > "$SCRATCH/targets.txt"
cd "$TREE" && FORTRESS_HOME="$TREE" FORTRESS_CACHES="$SCRATCH/caches" TARGETS="$T" \
    bash "$SCRATCH/run-copy.sh" "$OUT" "$SCRATCH"
