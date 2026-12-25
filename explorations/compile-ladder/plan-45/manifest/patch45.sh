#!/bin/bash
# Writes one finished patch of climb batch 45's run 2, a commit of the stack that stack45.py made, as the two files that a
# worker puts on: 1-tests.patch, the test programs with their libraries, and 2-code.patch, all the rest, its unit tests
# among it, since they need the classes that it brings.
#   bash explorations/compile-ladder/plan-45/manifest/patch45.sh <commit> <folder>       in the tree that takes the patch
set -eu
C=${1:?the commit} ; D=${2:?the folder for the two files}
git cat-file -e "$C^{commit}" 2>/dev/null || git fetch -q origin wip/climb-batch-45b-stack
mkdir -p "$D"
T=() ; X=()
for d in tests compiler_tests one_library_tests library_tests other_compiler_tests parser_tests test_library ; do
  T+=("ProjectFortress/$d") ; X+=(":(top,exclude)ProjectFortress/$d")
done
git diff --binary --full-index "$C^" "$C" -- "${T[@]/#/:(top)}" > "$D/1-tests.patch"
git diff --binary --full-index "$C^" "$C" -- ':(top)' "${X[@]}" > "$D/2-code.patch"
for f in "$D/1-tests.patch" "$D/2-code.patch" ; do echo "$f: $(grep -c '^diff --git' "$f" || true) files" ; done
