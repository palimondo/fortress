#!/bin/bash
# one-library.sh: the one library's fourteen components, compiled by HEAD into an empty folder in the order of
# OneLibraryComponents.test; then their jars beside those of BASEJARS, a bytecode_cache that BASE filled so.
: "${BASEJARS:?the bytecode_cache of the one library made without the patches}"
. "$(dirname "$0")/lib.sh" ; export FORTRESS_LIBRARY=one FORTRESS_THREADS=4 ; rm -rf "$X/c/one" ; mkdir -p "$X/c/one"
( cd "$HEAD/ProjectFortress" && f "$HEAD" one junit one_library_tests/OneLibraryComponents.test )
rm -rf "$X/o1" "$X/o2" ; mkdir -p "$X/o1" "$X/o2"
for u in fortress.AnyType fortress.FortressBuiltin fortress.FortressLibrary RangeInternals NativeArray FlatString String List Stream NatReflect TypeProxy Writer CovariantCollection OneShotFlag ; do
  cp "$BASEJARS/$u.jar" "$X/o1/" ; cp "$X/c/one/bytecode_cache/$u.jar" "$X/o2/" ; done
$JARCMP "$X/o1" "$X/o2"
