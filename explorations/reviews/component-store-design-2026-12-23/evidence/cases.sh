#!/bin/bash
# cases.sh TREE [CASE] : the eleven faults of the caches folder, each on its small case, and five cases more, over one built
# tree. Every command is a fortress command of its own; the caches folders are private copies under X, outside the tree.
# Run on three trees: the team's code (main), our repair, and the prototype of the store (store-prototype.patch).
export JAVA_HOME=/usr/lib/jvm/java-25-openjdk-amd64 PATH=/usr/lib/jvm/java-25-openjdk-amd64/bin:$PATH
unset JAVA_TOOL_OPTIONS FORTRESS_LIBRARY FORTRESS_SOURCE_PATH FORTRESS_CACHES ; export FORTRESS_THREADS=1
T=$1 ; X=${X:?a scratch folder outside every tree} ; ONLY=$2
P=$(cd "$(dirname "$0")/../../disk-caches-2026-12-22/programs" && pwd)
rm -rf "$X/s" "$X/c" ; mkdir -p "$X/s" "$X/c" "$X/tmp" ; export FORTRESS_HOME=$T TMPDIR=$X/tmp
FLAGS="-Xmx3g -Xss64m -Djava.io.tmpdir=$X/tmp" ; export JAVA_FLAGS=$FLAGS
C () { rm -rf "$X/c/$1" ; cp -a "${2:-$T/default_repository/caches}" "$X/c/$1" ; export FORTRESS_CACHES=$X/c/$1 ; }
D () { rm -rf "$X/s/$1" ; mkdir -p "$X/s/$1" ; cd "$X/s/$1" ; }
f () { local o r ; o=$("$T/bin/fortress" "$@" 2>&1) ; r=$? ; echo "\$ fortress $*" | sed "s|$X|X|g;s|$T|TREE|g"
  echo "$o" | grep -v 'JAVA_OPT\|^\s*at \|^$' | sed "s|$X|X|g;s|$T|TREE|g" | cut -c1-170 | head -${H:-3} ; [ $r = 0 ] || echo "[exit $r]" ; }
p () { printf 'component %s\nexport Executable\nrun(): () = println("%s")\nend\n' "$1" "$2" > "${3:-$1.fss}" ; }
t () { case "$1" in $ONLY*) echo ; echo "== $1. $2" ;; *) return 1 ;; esac ; }
lib () { mkdir -p "$X/s/$1" ; cp -a "$T/Library" "$X/s/$1/Library" ; cp -a "$T/ProjectFortress/LibraryBuiltin" "$X/s/$1/LibraryBuiltin"
  export FORTRESS_SOURCE_PATH=";.;$X/s/$1/LibraryBuiltin;$X/s/$1/Library" ; }
echo "TREE $(git -C "$T" log -1 --format=%h), $(cd "$T" ; git status --short | grep -v '^??' | wc -l) files changed"

t 757 "an edit, a typecheck, a compile, a run" && { D 1 ; C 1 ; p Step "before the edit" ; f compile Step.fss ; f run Step
  sleep 1 ; p Step "after the edit" ; f typecheck Step.fss ; f compile Step.fss ; f run Step ; }
t 1612 "two programs of one name, in the folders a and b" && { D 2 ; C 2 ; mkdir a b ; p Twin "folder a" a/Twin.fss ; p Twin "folder b" b/Twin.fss
  cd a ; f compile Twin.fss ; cd ../b ; f compile Twin.fss ; cd ../a ; f compile Twin.fss ; f run Twin ; }
t 1613 "an older file put back" && { D 3 ; C 3 ; p Older "the older text" Old ; touch -d 2026-01-01 Old ; p Older "the newer text"
  f compile Older.fss ; cp -p Old Older.fss ; f compile Older.fss ; f run Older ; }
t 1614 "a tree that an earlier phase left" && { D 4 ; C 4 ; cp "$P"/alias/* . ; f disambiguate UseLengths.fss ; f compile Lengths.fss ; f compile UseLengths.fss ; f run UseLengths ; }
t 1615 "a name gone from an api that the library's root apis import" && { D 5 ; lib l5 ; C 5 ; p Step "compiled" ; f compile Step.fss
  sleep 1 ; sed -i 's/StandardTotalOrder/TotalOrder/g' "$X/s/l5/Library/CompilerAlgebra.fsi" ; echo "-- the name is gone" ; f compile Step.fss ; unset FORTRESS_SOURCE_PATH ; }
t 1616 "a compile that is killed while it writes the api CompilerBuiltin's tree, five times" && { D 6 ; bad=0
  for i in 1 2 3 4 5 ; do rm -rf "$X/c/6" ; mkdir "$X/c/6" ; export FORTRESS_CACHES=$X/c/6 ; p Step "whole"
    setsid "$T/bin/fortress" compile Step.fss > /dev/null 2>&1 & k=$!
    until [ -s "$(ls "$X"/c/6/analyzed_cache/CompilerBuiltin-*.tfi* 2>/dev/null | grep -v 'rec$\|from$' | head -1)" ] ; do kill -0 $k 2>/dev/null || break ; done ; kill -9 -- -$k 2>/dev/null ; wait $k 2>/dev/null
    o=$("$T/bin/fortress" compile Step.fss 2>&1) || { bad=$((bad+1)) ; echo "$o" | grep -v 'JAVA_OPT\|^\s*at ' | head -1 | cut -c1-120 ; } ; done
  echo "compiles that fail after the kill: $bad of 5" ; echo "-- a tree cut in half by hand"
  C 6 ; f compile Step.fss ; for g in "$X"/c/6/analyzed_cache/Step-*.tfs ; do truncate -s 900 "$g" ; done ; f compile Step.fss ; f run Step ; }
t 1617 "a method of a Java helper renamed, and named back" && { D 7 ; C 7 ; cp "$P/helper/Bound.fss" . ; CP=$("$T/bin/fortress_classpath" | tail -1)
  helper () { rm -rf cls src ; mkdir -p cls src ; echo "package com.sun.fortress.nativeHelpers; public class ProbeOps { public static int $1(int n) { return n + 1; } }" > src/ProbeOps.java
    javac -nowarn -cp "$CP" -d cls src/ProbeOps.java 2> /dev/null ; echo "-- the helper's method is $1" ; }
  c () { java $FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches=$FORTRESS_CACHES -cp "$PWD/cls:$CP" com.sun.fortress.Shell compile Bound.fss 2>&1 | grep -v 'JAVA_OPT\|^\s*at \|^$' | cut -c1-170 | head -3 ; echo "compile: exit ${PIPESTATUS[0]}" ; }
  helper pick ; c ; MORE_PATH=$PWD/cls f run Bound ; helper choose ; c ; helper pick ; c ; MORE_PATH=$PWD/cls f run Bound ; }
t 1618 "the caches folder named by a property alone" && { D 8 ; C 8 ; p Step "found" ; ( export JAVA_FLAGS="$FLAGS -Dfortress.caches=$FORTRESS_CACHES" ; unset FORTRESS_CACHES ; f compile Step.fss ; f run Step ) ; }
t 1619 "one folder, two libraries" && { D 9 ; C 9 ; cp "$P"/both/* . ; w () { unzip -p "$FORTRESS_CACHES/bytecode_cache/Greeting.jar" | strings -a | grep -o 'fortress/[A-Za-z]*Builtin\|fortress/FortressLibrary' | sort -u | tr '\n' ' ' ; echo ; }
  f compile Greeting.fss ; w ; FORTRESS_LIBRARY=one f compile Greeting.fss ; w ; f compile Greeting.fss ; w ; }
t 1576 "the same program with and without the library's trees in the folder" && { D 10 ; C 10 ; cp "$P/coercion/Seven.fss" . ; f compile Seven.fss
  k () { javap -c -p -constants -cp "$1/bytecode_cache/Seven.jar" Seven 2> /dev/null | md5sum | cut -c1-8 ; } ; k "$X/c/10"
  C 10b ; rm -f "$X"/c/10b/analyzed_cache/CompilerBuiltin*.tfs* ; f compile Seven.fss ; k "$X/c/10b" ; }
t 1611 "a constant taken from a library that changes" && { D 11 ; lib l11 ; mkdir "$X/c/11" ; export FORTRESS_CACHES=$X/c/11 ; cp "$P/coercion/Seven.fss" . ; L=$X/s/l11
  for u in LibraryBuiltin/AnyType LibraryBuiltin/CompilerBuiltin Library/CompilerLibrary Library/CompilerAlgebra ; do "$T/bin/fortress" compile "$L/$u.fss" > /dev/null 2>&1 ; done
  f compile Seven.fss ; f run Seven ; sleep 1 ; echo "-- the library's coercion now divides by ten, and is compiled again"
  sed -i 's/NaturalNumeral\[\\n, r, v\\\]) = jNumeralToDouble(v, r, 0)/NaturalNumeral[\\n, r, v\\]) = jNumeralToDouble(v, r, 1)/' "$L/LibraryBuiltin/CompilerBuiltin.fss"
  f compile "$L/LibraryBuiltin/CompilerBuiltin.fss" ; echo "-- run, with no compile of the program" ; f run Seven ; f compile Seven.fss ; f run Seven ; unset FORTRESS_SOURCE_PATH ; }

t back "a text changed and changed back: is anything compiled?" && { D 12 ; C 12 ; p Step "one" ; f compile Step.fss ; p Step "two" ; f compile Step.fss ; p Step "one"
  "$T/bin/fortress" compile -debug repository 1 Step.fss 2>&1 | grep -c 'Shell.analyze for' | sed 's/^/units compiled: /' ; f run Step ; }
t touch "a new date, the same text: is anything compiled?" && { D 13 ; C 13 ; p Step "one" ; f compile Step.fss ; sleep 1 ; touch Step.fss
  "$T/bin/fortress" compile -debug repository 1 Step.fss 2>&1 | grep -c 'Shell.analyze for' | sed 's/^/units compiled: /' ; }
t relink "a program linked to another implementation, edited and linked again" && { D 14 ; C 14 ; cp "$P"/../../repository-harvest-2026-12-23/evidence/programs/link/{Greeter.fsi,Ralph.fss,Blargh.fss} .
  "$T/bin/comp/tlink" alink Greeter Ralph 2>&1 | grep -v JAVA_OPT ; f link Blargh.fss ; f run Blargh ; sleep 1 ; sed -i 's/who is there/who is it/' Blargh.fss ; f link Blargh.fss ; f run Blargh ; }
t kept "a library changes its api under a program that was linked to it" && { D 15 ; C 15 ; cp "$P"/order/* . ; f link UseShapes.fss ; f run UseShapes ; sleep 1
  sed -i 's/double(/twice(/' Shapes.fsi Shapes.fss ; echo "-- Shapes' function double is twice now, and Shapes is compiled again" ; f compile Shapes.fss ; f run UseShapes ; f link UseShapes.fss ; }
exit 0
