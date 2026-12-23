#!/bin/bash
# same-code.sh: the prelude in the library order and the single-component programs of compiler_tests/, compiled by BASE
# and by HEAD, each into a folder of its own; then the jars of the two beside each other, and the two outputs.
. "$(dirname "$0")/lib.sh" ; library "$BASE" base ; library "$HEAD" head
$JARCMP "$X/c/base/bytecode_cache" "$X/c/head/bytecode_cache"
# One folder outside both trees: a class name can hold a part of a folder's name (R-1668).
SRC=$X/src ; rm -rf "$SRC" ; mkdir -p "$SRC" ; cd "$HEAD/ProjectFortress/compiler_tests"
ls *.fss | grep -v '^XXX' | while read -r p ; do grep -q "export Executable" "$p" && ! grep -q "^ *import" "$p" && echo "$p" ; done > "$X/list.txt"
while read -r p ; do cp "$p" "$SRC/" ; done < "$X/list.txt" ; cd "$SRC"
for s in base head ; do t=$BASE ; [ $s = head ] && t=$HEAD ; batch "$t" $s "$X/list.txt" > "$X/$s.out" 2>&1
  rm -rf "$X/j-$s" ; mkdir -p "$X/j-$s" ; sed -n 's/^RC 0 //p' "$X/$s.out" | while read -r p ; do cp "$X/c/$s/bytecode_cache/${p%.fss}.jar" "$X/j-$s/" ; done
  echo "$s: $(grep -c '^RC 0 ' "$X/$s.out") of $(grep -c '^RC ' "$X/$s.out") compiled" ; done
$JARCMP "$X/j-base" "$X/j-head" | grep -v '^same'
cmp <(sed "s#$BASE/#T/#g" "$X/base.out") <(sed "s#$HEAD/\(ProjectFortress\|Library\)#T/\1#g" "$X/head.out") && echo "outputs equal"
