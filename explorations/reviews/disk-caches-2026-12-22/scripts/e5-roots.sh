#!/bin/bash
# e5-roots.sh: an edit of an api that a root api of the library imports, over a copy of the library's sources.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-300 | head -${H:-8} ; }
L=$X/lib ; rm -rf "$L" ; mkdir -p "$L"
cp -a "$BASE/Library" "$L/Library" ; cp -a "$BASE/ProjectFortress/LibraryBuiltin" "$L/LibraryBuiltin" ; cp -a "$BASE/ProjectFortress/test_library" "$L/test_library"
export FORTRESS_SOURCE_PATH=";.;$L/LibraryBuiltin;$L/Library;$L/test_library"
mkdir -p "$X/step" ; cd "$X/step" ; cp "$P/step/Step1.txt" Step.fss
rewritten () { find "$X/c/$1" -name '*.tf[is]' -newer "$X/mark" -printf '%P\n' | sed 's/-[0-9a-f]*\(\.tf[is]\)$/\1/' | sort | tr '\n' ' ' ; echo ; }
echo "=== the compile path: a program over the copied library's apis, from an empty caches folder"
rm -rf "$X/c/r1" ; mkdir -p "$X/c/r1" ; q r1 compile Step.fss
touch "$X/mark" ; sleep 1
echo "=== a comment added to CompilerAlgebra.fsi, which CompilerBuiltin.fsi and CompilerLibrary.fsi import"
sed -i '0,/^api CompilerAlgebra/s//(* edited *)\napi CompilerAlgebra/' "$L/Library/CompilerAlgebra.fsi" ; q r1 compile Step.fss ; echo "rewritten: $(rewritten r1)"
touch "$X/mark" ; sleep 1
echo "=== StandardTotalOrder renamed in CompilerAlgebra.fsi; CompilerBuiltin.fsi still imports it by its old name"
sed -i 's/StandardTotalOrder/TotalOrder/g' "$L/Library/CompilerAlgebra.fsi" ; q r1 compile Step.fss ; echo "rewritten: $(rewritten r1)"
echo "=== the same sources, from an empty caches folder" ; rm -rf "$X/c/r2" ; mkdir -p "$X/c/r2" ; q r2 compile Step.fss
echo "=== walk, from an empty caches folder" ; rm -rf "$X/c/r3" ; mkdir -p "$X/c/r3" ; q r3 walk Step.fss
touch "$X/mark" ; sleep 1
echo "=== a comment added to Stream.fsi, which FortressLibrary.fsi imports"
sed -i '0,/^api Stream/s//(* edited *)\napi Stream/' "$L/Library/Stream.fsi" ; q r3 walk Step.fss ; echo "rewritten: $(rewritten r3)"
