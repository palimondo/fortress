#!/bin/bash
# list-programs.sh: copies the 697 programs that e2, e3 and e9 compile to tmp/x/tests and writes their names to
# tmp/x/list.txt: each program of the base build's compiler_tests/ that exports Executable, imports nothing and is no XXX test.
. "$(cd "$(dirname "$0")" && pwd)/lib.sh"
mkdir -p "$X/tests" ; cd "$BASE/ProjectFortress/compiler_tests"
ls *.fss | grep -v '^XXX' | while read -r f ; do grep -q "export Executable" "$f" && ! grep -q "^ *import" "$f" && echo "$f" ; done > "$X/list.txt"
while read -r f ; do cp "$f" "$X/tests/" ; done < "$X/list.txt" ; echo "$(wc -l < "$X/list.txt") programs"
