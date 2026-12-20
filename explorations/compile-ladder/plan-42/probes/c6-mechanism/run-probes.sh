#!/bin/bash
# run-probes.sh <tree> <work-dir> [one]: runs the C6 probes under walk and compiled, with <tree>'s bin/fortress.
# It copies the probes of this folder, the review's GenTab programs (R-1492) and the compiler tests of R-1306 into
# <work-dir>/src, compiles the helper components first, then compiles and runs each program, against a private
# caches folder copied from <tree>'s default_repository/caches (or caches-one, with "one", which must hold the one
# library's fourteen jars). It prints one line a program: "<program> <path>: <output lines joined by |>".
# Run it from any directory, after setting up the call as the fortress-repo skill says; the old code runs with
# <tree> the base build only through a copy of its caches, which this script makes in <work-dir>.
set -u
TREE=$(realpath "${1:?usage: run-probes.sh <tree> <work-dir> [one]}"); WD=$(realpath -m "${2:?usage}"); LIB=${3:-prelude}
HERE=$(dirname "$(realpath "$0")"); SRC=$WD/src; Q=$WD/caches-$LIB
mkdir -p "$SRC"
cp "$HERE"/C6*.fs? "$SRC"/
cp "$TREE"/explorations/reviews/jvm-name-collisions-2026-12-17/probes/generated-names/xcomp/GenTab*.fs? "$SRC"/
cp "$TREE"/ProjectFortress/compiler_tests/CrossDispGen*.fs? "$TREE"/ProjectFortress/compiler_tests/XXXCrossComponentDispatchGenericReach.fss \
   "$TREE"/ProjectFortress/compiler_tests/CrossComponentDispatchGeneric.fss "$SRC"/
export FORTRESS_HOME=$TREE
if [ "$LIB" = one ]; then export FORTRESS_LIBRARY=one; C=caches-one; else unset FORTRESS_LIBRARY; C=caches; fi
rm -rf "$Q"; cp -a "$TREE/default_repository/$C" "$Q"; export FORTRESS_CACHES=$Q
F="$TREE/bin/fortress"; cd "$SRC"
PROGS="GenTabMix2 GenTabOne XXXCrossComponentDispatchGenericReach CrossComponentDispatchGeneric C6Own C6Three C6Ctx"
for p in $PROGS; do echo "$p walk: $("$F" $p.fss 2>&1 | grep -v _JAVA_OPTIONS | head -4 | tr '\n' '|')"; done
for c in GenTab CrossDispGenA CrossDispGenB C6Plain C6Str; do
  out=$("$F" compile $c.fss 2>&1 | grep -v _JAVA_OPTIONS); [ -n "$out" ] && echo "compile $c: $out" | head -5
done
for p in $PROGS; do
  out=$("$F" compile $p.fss 2>&1 | grep -v _JAVA_OPTIONS | head -5)
  if [ -n "$out" ]; then echo "$p compiled $LIB: COMPILE: $out"; continue; fi
  echo "$p compiled $LIB: $("$F" run $p 2>&1 | grep -v _JAVA_OPTIONS | grep -v '^\s*at ' | head -4 | tr '\n' '|')"
done
