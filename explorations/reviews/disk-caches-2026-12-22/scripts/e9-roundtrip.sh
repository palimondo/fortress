#!/bin/bash
# e9-roundtrip.sh: what a cache entry loses. Runs RoundTrip, from an empty caches folder, over the prelude's five
# components, the programs of LIST (files of DIR) and the apis of the DSL grammars' tests.
S=$(cd "$(dirname "$0")" && pwd) ; . "$S/lib.sh"
LIST=$1 ; DIR=$2 ; rm -rf "$X/c/rt" ; mkdir -p "$X/c/rt" "$X/cls"
{ for n in ProjectFortress/LibraryBuiltin/AnyType ProjectFortress/LibraryBuiltin/CompilerBuiltin Library/CompilerLibrary Library/CompilerAlgebra Library/CompilerSystem ; do echo "$BASE/$n.fss" ; done
  sed "s#^#$DIR/#" "$LIST" ; ls "$BASE"/ProjectFortress/syntax_abstraction_tests/*.fsi ; } > "$X/rt-list.txt"
CP=$(FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/rt "$BASE/bin/fortress_classpath" | tail -1)
javac -nowarn -cp "$CP" -d "$X/cls" "$S/RoundTrip.java" 2>&1 | grep -v JAVA_OPT
cd "$DIR"
FORTRESS_HOME=$BASE FORTRESS_CACHES=$X/c/rt nice -n 19 java $(grep -v '^#' "$BASE/bin/fortress_jvm_flags") $FLAGS \
  -Dfile.encoding=UTF-8 -Dfortress.caches=$X/c/rt -cp "$X/cls:$CP" RoundTrip "$X/rt-list.txt" > "$X/rt.out" 2> "$X/rt.err"
echo "exit $?" ; cut -c1-330 "$X/rt.out"
