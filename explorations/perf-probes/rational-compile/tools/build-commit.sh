#!/bin/bash
# build-commit.sh <built tree> <commit> <from commit> <out-classes>: the Scala files that <commit> changes beside
# <from commit>, whose build <built tree> holds, compiled into <out-classes>, with the marks and the node count of
# build-shadow.sh's "nodes". So one step of a series is counted without a build of its own.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
source "$HERE/setup.sh" "$1" ; C=$2 FROM=$3 OUT=$4
"$HERE/build-shadow.sh" "$TREE" "$OUT" nodes
S=$OUT.src/commit ; rm -rf "$S" ; mkdir -p "$S" ; CP=$("$TREE/bin/fortress_classpath" | tail -1)
for f in $(git -C "$TREE" diff --name-only "$FROM" "$C" -- ProjectFortress/src | grep 'scala$' | grep -v JUTest) ; do
    mkdir -p "$S/$(dirname "$f")" ; git -C "$TREE" show "$C:$f" > "$S/$f" ; done
F=$(find "$S" -name '*.scala') ; [ -z "$F" ] || one_jvm java -Xmx3g -Xss64m -cp "$CP" scala.tools.nsc.Main -nowarn -classpath "$OUT:$CP" -d "$OUT" -encoding UTF-8 $F
