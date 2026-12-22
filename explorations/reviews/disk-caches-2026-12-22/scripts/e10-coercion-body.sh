#!/bin/bash
# e10-coercion-body.sh: a program's constant after an edit of the library body that it was folded from. Over a copy of
# the library's sources, whose five components are compiled into a folder of its own first (about two minutes).
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
q () { echo "\$ fortress ${*:2}" ; f "$@" | grep -v JAVA_OPT | cut -c1-300 | head -${H:-8} ; }
L=$X/lib10 ; rm -rf "$L" ; mkdir -p "$L"
cp -a "$BASE/Library" "$L/Library" ; cp -a "$BASE/ProjectFortress/LibraryBuiltin" "$L/LibraryBuiltin" ; cp -a "$BASE/ProjectFortress/test_library" "$L/test_library"
export FORTRESS_SOURCE_PATH=";.;$L/LibraryBuiltin;$L/Library;$L/test_library"
rm -rf "$X/c/l10" "$X/num" ; mkdir -p "$X/c/l10" "$X/num" ; cd "$X/num" ; cp "$P/coercion/Seven.fss" . ; sed 's/Seven/Later/' Seven.fss > Later.fss
order () { for c in "$@" ; do q l10 compile "$L/$c.fss" ; done ; }
order LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin Library/CompilerLibrary Library/CompilerAlgebra Library/CompilerSystem
q l10 compile Seven.fss ; q l10 run Seven
echo "=== the body of RR64's coercion of a natural numeral edited, for the probe only: v / r in place of v"
sleep 1 ; sed -i 's/NaturalNumeral\[\\n, r, v\\\]) = jNumeralToDouble(v, r, 0)/NaturalNumeral[\\n, r, v\\]) = jNumeralToDouble(v, r, 1)/' "$L/LibraryBuiltin/CompilerBuiltin.fss"
diff "$BASE/ProjectFortress/LibraryBuiltin/CompilerBuiltin.fss" "$L/LibraryBuiltin/CompilerBuiltin.fss"
echo "=== a new program, before the library component is compiled again: its entry is stale, so the place calls the old jar"
q l10 compile Later.fss ; q l10 run Later
order LibraryBuiltin/CompilerBuiltin
echo "=== after it: the first program, compiled again as the user would, and a new one"
q l10 compile Seven.fss ; q l10 run Seven ; q l10 run Later ; rm -f "$X"/c/l10/*/Later* ; q l10 compile Later.fss ; q l10 run Later
