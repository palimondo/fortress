#!/bin/bash
# T=TREE X=SCRATCH [ONLY="1 5"] faults.sh : the eleven known faults of the caches folder, each on its small case, by
# fortress commands of their own.  Beside each command: what it wrote into the folder, counted from the files.
. "$(dirname "$0")/lib.sh"
echo "TREE $(basename "$T"), stamp $(cut -c1-12 "$T/ProjectFortress/build/implementation.stamp")"
t 1 "R-757: an edit, a typecheck, a compile, a run" && { D 1 ; C 1 ; p Step "before the edit" ; f compile Step.fss ; p Step "after the edit"
  sleep 1 ; touch Step.fss ; f typecheck Step.fss ; f compile Step.fss ; f run Step ; }
t 2 "R-1612: two programs of one name, compiled a, b, a" && { D 2 ; C 2 ; mkdir a b ; p Twin "a's program" a/Twin.fss ; p Twin "b's program" b/Twin.fss
  cd a ; f compile Twin.fss ; cd ../b ; f compile Twin.fss ; cd ../a ; f compile Twin.fss ; f run Twin ; }
t 3 "R-1613: a source replaced by an older file" && { D 3 ; C 3 ; p Older "the old text" Old ; touch -d 2026-01-01 Old ; p Older "the new text"
  f compile Older.fss ; cp -p Old Older.fss ; say "cp -p Old Older.fss" ; f compile Older.fss ; f run Older ; }
t 4 "R-1614: a tree that an earlier phase left" && { D 4 ; C 4 ; cp "$P"/alias/* . ; f disambiguate UseLengths.fss ; f compile Lengths.fss ; f compile UseLengths.fss ; f run UseLengths ; }
t 5 "R-1615: a name gone from an api that the library's root apis import" && { D 5 ; lib l5 ; C 5 ; p Step "compiled" ; q compile Step.fss ; sleep 1
  sed -i 's/StandardTotalOrder/TotalOrder/g' "$L/Library/CompilerAlgebra.fsi" ; say "StandardTotalOrder is gone from CompilerAlgebra.fsi" ; f compile Step.fss ; unset FORTRESS_SOURCE_PATH ; }
t 6 "R-1616: a compile killed at twelve moments, then compiled and run" && { D 6 ; bad=0 ; wrong=0 ; left=0
  for i in 1 2 3 4 5 6 7 8 9 10 11 12 ; do E 6 ; p Step "whole"
    setsid "$T/bin/fortress" compile Step.fss > /dev/null 2>&1 & k=$! ; sleep $(python3 -c "print(1.2+0.25*$i)") ; kill -9 -- -$k 2> /dev/null ; wait $k 2> /dev/null
    left=$((left + $(find "$X/c/6" -type f | wc -l)))
    o=$("$T/bin/fortress" compile Step.fss 2>&1) || { bad=$((bad+1)) ; echo "$o" | short | head -1 ; }
    unzip -p "$X/c/6/bytecode_cache/Step.jar" 2> /dev/null | grep -aq whole || wrong=$((wrong+1)) ; done
  echo "   killed 12 times, $left files left behind by the killed; next compiles that failed: $bad; next jars without the program's text: $wrong"
  echo "   part files that stay: $(find "$X/c/6" -name '*.part' | wc -l)"
  C 6 ; q compile Step.fss ; for g in "$X"/c/6/analyzed_cache/Step-*.tfs ; do truncate -s 900 "$g" ; done ; say "Step's tree cut to 900 bytes by hand" ; f compile Step.fss ; f run Step ; }
t 7 "R-1617: a method of a Java helper renamed" && { D 7 ; C 7 ; cp "$P/helper/Bound.fss" . ; CP=$("$T/bin/fortress_classpath" | tail -1)
  helper () { rm -rf cls src ; mkdir -p cls src ; echo "package com.sun.fortress.nativeHelpers; public class ProbeOps { public static int $1(int n) { return n + 1; } }" > src/ProbeOps.java
    javac -nowarn -cp "$CP" -d cls src/ProbeOps.java 2> /dev/null ; say "the helper's method is $1" ; }
  c () { java $FLAGS -Dfile.encoding=UTF-8 -Dfortress.caches=$FORTRESS_CACHES -cp "$PWD/cls:$CP" com.sun.fortress.Shell compile Bound.fss 2>&1 | short ; echo "   compile: exit ${PIPESTATUS[0]}" ; }
  helper pick ; c ; MORE_PATH=$PWD/cls f run Bound ; helper choose ; c ; MORE_PATH=$PWD/cls f run Bound ; }
t 8 "R-1618: the caches folder named by a property alone" && { D 8 ; C 8 ; p Step "found" ; ( export JAVA_FLAGS="$FLAGS -Dfortress.caches=$FORTRESS_CACHES" ; unset FORTRESS_CACHES ; q compile Step.fss ; FORTRESS_CACHES= ; "$T/bin/fortress" run Step 2>&1 | short ) ; }
t 9 "R-1619: one folder, two libraries" && { D 9 ; C 9 ; cp "$P"/both/* . ; w () { echo "   Greeting's code calls $(unzip -p "$FORTRESS_CACHES/bytecode_cache/Greeting.jar" | strings -a | grep -o 'fortress/[A-Za-z]*Builtin\|fortress/FortressLibrary' | sort -u | tr '\n' ' ')" ; }
  f compile Greeting.fss ; w ; say "FORTRESS_LIBRARY=one" ; FORTRESS_LIBRARY=one f compile Greeting.fss ; w ; say "and without" ; f compile Greeting.fss ; w ; }
k () { unzip -p "$1/bytecode_cache/Seven.jar" Seven.class > "$X/tmp/Seven.class" ; javap -c -p -constants "$X/tmp/Seven.class" | grep -c "$2" ; }
t 10 "R-1576: the same program with and without the library's trees in the folder" && { D 10 ; C 10 ; cp "$P/coercion/Seven.fss" . ; f compile Seven.fss ; echo "   constants 7.0d in its code: $(k "$X/c/10" '7.0d')"
  C 10b ; rm -f "$X"/c/10b/analyzed_cache/CompilerBuiltin*.tfs* ; say "the tree of the library's component CompilerBuiltin is deleted" ; f compile Seven.fss ; echo "   constants 7.0d in its code: $(k "$X/c/10b" '7.0d')" ; }
t 11 "R-1611: a constant taken from a library that changes" && { D 11 ; lib l11 ; E 11 ; cp "$P/coercion/Seven.fss" . ; q link Seven.fss ; q compile Seven.fss ; f run Seven
  sed -i '894s/jNumeralToDouble(v, r, 0)/jNumeralToDouble(v, r, 1)/' "$L/LibraryBuiltin/CompilerBuiltin.fss" ; say "the library now divides a numeral by ten, and is compiled again"
  f compile "$L/LibraryBuiltin/CompilerBuiltin.fss" ; f compile Seven.fss ; f run Seven ; unset FORTRESS_SOURCE_PATH ; }
exit 0
