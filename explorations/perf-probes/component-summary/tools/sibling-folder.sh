#!/bin/bash
# sibling-folder.sh TREE: a program compiled by the built tree TREE from a folder beside it whose name begins with TREE's:
# names in the program's class file hold the rest of the folder's name.
PROTO=${PROTO:-$1} ; . "$(dirname "$0")/lib.sh" ; T=$1 ; rm -rf "$X/c/sibling" ; cp -a "$T/default_repository/caches" "$X/c/sibling"
D=$(TMPDIR= mktemp -d "$T-XXXX") ; trap 'rm -rf "$D"' EXIT ; P=TupleStaticArgDispatchCompiled
cp "$T/ProjectFortress/compiler_tests/$P.fss" "$D/" ; ( cd "$D" && f "$T" sibling compile $P.fss )
echo "folder ${D##*/}" ; javap -p -cp "$X/c/sibling/bytecode_cache/$P.jar" $P | grep table
