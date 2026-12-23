#!/bin/bash
# spec-pdf.sh BASE-BUILD OUT.pdf [COMMIT]: builds the specification's PDF from the text of COMMIT, or of HEAD, in a tree of its
# own, and removes that tree. BASE-BUILD is a built, clean worktree; seed-worktree.sh copies its build.
#
# Why a tree of its own: the build writes .tex files beside the sources in SpecData/examples, Library and LibraryBuiltin, and
# moves them away again (Specification/fortress/build.xml, texExs). Git does not ignore them there. In the main tree a gate that
# looks for changed code meanwhile would be red.
#
# It takes the committed text, so commit first. It prints LaTeX's warnings of a reference or label that is wrong. Exit 0 if the
# PDF is made and there is none. About two minutes: start it detached, with a log.
set -u
[ $# -ge 2 ] || { echo "usage: spec-pdf.sh BASE-BUILD OUT.pdf [COMMIT]" ; exit 2 ; }
HERE=$(cd "$(dirname "$0")" && pwd)
MAIN=$(dirname "$(git -C "$HERE" rev-parse --path-format=absolute --git-common-dir)")
COMMIT=$(git rev-parse -q --verify "${3:-HEAD}^{commit}") || { echo "no such commit: ${3:-HEAD}" ; exit 2 ; }
case "$2" in /*) OUT=$2 ;; *) OUT=$PWD/$2 ;; esac
TREE=$(dirname "$MAIN")/fortress-pdf-${COMMIT:0:10}
gone () { git -C "$MAIN" worktree remove --force "$TREE" 2>/dev/null ; rm -rf "$TREE" ; git -C "$MAIN" worktree prune ; }
gone                    # what an earlier run left that a stop had cut
trap gone EXIT
"$HERE/seed-worktree.sh" "$1" "$TREE" - "$COMMIT" || exit 1
cd "$TREE/Specification/fortress" || exit 1
export JAVA_HOME=${JAVA_HOME:-/usr/lib/jvm/java-25-openjdk-amd64} FORTRESS_HOME=$TREE
export PATH="$JAVA_HOME/bin:$PATH"
unset JAVA_TOOL_OPTIONS
./ant genSource && ./ant tex || { echo "the specification does not build" ; exit 1 ; }
mkdir -p "$(dirname "$OUT")" && cp fortress.pdf "$OUT" || exit 1
echo "built from $COMMIT: $OUT"
! grep 'LaTeX Warning: Reference\|LaTeX Warning: Label .* multiply defined\|LaTeX Warning: There were multiply-defined labels\|^! Undefined control sequence' fortress.log
