#!/bin/bash
# run-probes.sh <tree> <work-dir> [one]: this probe's programs under walk and compiled, with <tree>'s bin/fortress.
# It copies this folder's programs, compiler_tests' CrossDispFn programs with XXXCrossComponentDispatchMethod (R-1307)
# and R-1635's GenBelow programs into <work-dir>/src, compiles the helper components, then compiles and runs each
# program against a private copy of <tree>'s default_repository/caches (with "one", caches-one, which must hold the
# one library's fourteen jars), and prints one line for each line that a program prints: "<path> <program>: <line>".
# <tree> is built, with the patch or without it.  Set up the call first, as the fortress-repo skill says.
set -u
TREE=$(realpath "${1:?usage: run-probes.sh <tree> <work-dir> [one]}"); WD=$(realpath -m "${2:?usage}"); LIB=${3:-prelude}
HERE=$(dirname "$(realpath "$0")"); SRC=$WD/src; Q=$WD/caches-$LIB-$$
mkdir -p "$SRC"
cp "$HERE"/Dfm*.fs? "$SRC"/
cp "$TREE"/ProjectFortress/compiler_tests/CrossDispFn*.fs? "$TREE"/ProjectFortress/compiler_tests/*CrossComponentDispatchMethod.fss "$SRC"/
cp "$TREE"/explorations/compile-ladder/rung-compiled-generic-call-reaches-plain/probes/skeptic/GenBelow*.fs? "$SRC"/
export FORTRESS_HOME=$TREE
if [ "$LIB" = one ]; then export FORTRESS_LIBRARY=one; C=caches-one; else unset FORTRESS_LIBRARY; C=caches; fi
unset FORTRESS_CACHES; F="$TREE/bin/fortress"; cd "$SRC"
PROGS="XXXCrossComponentDispatchMethod GenBelowPlain DfmPlain DfmGen DfmOwn DfmTrait DfmMeth DfmMethOne DfmGPlain DfmGGen DfmGMethRun DfmInter DfmHidRun DfmFwRun DfmTwoOwn DfmWfOne DfmOprB DfmOprC"
[ "$LIB" = one ] && PROGS="$PROGS DfmEqOne"
show () { grep -v '_JAVA_OPTIONS\|^\s*at ' | sed 's/  */ /g; s/ | /|/g' | head -6 | cut -c1-240 | sed "s/^/$1: /"; }
for p in $PROGS; do "$F" "$p.fss" 2>&1 | show "walk $p"; done
cp -a "$TREE/default_repository/$C" "$Q"; export FORTRESS_CACHES=$Q
for c in CrossDispFnTraits CrossDispFnA GenBelowA DfmShapes DfmTop DfmMa DfmMb DfmG DfmGMeth DfmIb DfmIa DfmHid DfmFw DfmFwT DfmOprT; do
  "$F" compile "$c.fss" 2>&1 | show "compile $c"
done
for p in $PROGS; do
  "$F" compile "$p.fss" 2>&1 | show "compile $p"
  "$F" run "$p" 2>&1 | show "$LIB $p"
done
