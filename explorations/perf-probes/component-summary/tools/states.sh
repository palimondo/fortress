#!/bin/bash
# states.sh: compiles the single-component programs of compiler_tests/ twice, by BASE over the caches as its library order
# leaves them, and by PROTO over a folder that holds nothing of the library's components but their jars, and compares the
# jars. By BASE, 290 of 404 differ between these two states (disk-caches-2026-12-22/REPORT.md, section 3.1).
. "$(dirname "$0")/lib.sh" ; library "$BASE" base ; library "$PROTO" proto
rm -f "$X"/c/proto/analyzed_cache/*.{tfs,facts,reads}
# The programs lie outside both trees, since a class name can hold a part of a folder's name (tools/sibling-folder.sh).
TESTS=${TESTS:-$(TMPDIR= mktemp -d)} ; cd "$PROTO/ProjectFortress/compiler_tests"
ls *.fss | grep -v '^XXX' | while read -r p ; do grep -q "export Executable" "$p" && ! grep -q "^ *import" "$p" && echo "$p" ; done > "$X/list.txt"
while read -r p ; do cp "$p" "$TESTS/" ; done < "$X/list.txt" ; cd "$TESTS"
for s in base proto ; do t=$BASE ; [ $s = proto ] && t=$PROTO ; batch "$t" $s "$X/list.txt" > "$X/$s.out" 2>&1
  rm -rf "$X/j-$s" ; mkdir -p "$X/j-$s" ; sed -n 's/^RC 0 //p' "$X/$s.out" | while read -r p ; do cp "$X/c/$s/bytecode_cache/${p%.fss}.jar" "$X/j-$s/" ; done
  echo "$s: $(grep -c '^RC 0 ' "$X/$s.out") of $(grep -c '^RC ' "$X/$s.out") compiled" ; done
$JARCMP "$X/j-base" "$X/j-proto" | grep -v '^same'
