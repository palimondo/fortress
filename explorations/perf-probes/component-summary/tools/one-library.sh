#!/bin/bash
# one-library.sh: the one library's fourteen components from an empty folder by PROTO, in OneLibraryComponents.test's
# order, each read and write of a tree logged; then its jars beside BASE's caches-one, where the same test filled that.
. "$(dirname "$0")/lib.sh" ; export FORTRESS_LIBRARY=one FORTRESS_THREADS=4 ; rm -rf "$X/c/one" "$X/one.log" ; mkdir -p "$X/c/one"
( cd "$PROTO/ProjectFortress" && MORE="-Dfortress.astio.logfile=$X/one.log" f "$PROTO" one junit one_library_tests/OneLibraryComponents.test )
rm -rf "$X/o1" "$X/o2" ; mkdir -p "$X/o1" "$X/o2"
for u in fortress.AnyType fortress.FortressBuiltin fortress.FortressLibrary RangeInternals NativeArray FlatString String List Stream NatReflect TypeProxy Writer CovariantCollection OneShotFlag ; do
  cp "$BASE/default_repository/caches-one/bytecode_cache/$u.jar" "$X/o1/" ; cp "$X/c/one/bytecode_cache/$u.jar" "$X/o2/" ; done
$JARCMP "$X/o1" "$X/o2" ; python3 "$HERE/class-diff.py" "$X/o1/fortress.FortressBuiltin.jar" "$X/o2/fortress.FortressBuiltin.jar"
echo "trees read: $(grep -c '^R.*\.tfs' "$X/one.log")" ; wc -c "$X"/c/one/analyzed_cache/*.{tfs,facts,reads}
