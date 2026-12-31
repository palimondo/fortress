#!/bin/bash
# Brings the finished patches of one branch of the probe session into this tree, for the rung that applies them: from
# probe/<name> the change of the original tree and of the tools, as 1-tests.patch and 2-code.patch in
# explorations/coordinator/evidence/climb-batch-45/<rung>/, and the probe's folder explorations/perf-probes/<name>/ as it is.
# Then it tries them on HEAD in a scratch index: alone, and beside the patches of the other rungs that lie there.
#   bash take-probe.sh E entry | P native-node | J tree-check      in the plan's or the main tree, after a fetch
# Exit 1 if a patch does not apply alone; exit 2 if the branch does not hold the landed tree of climb batch 44b yet, on
# which it has to stand before it is called ready. It commits nothing and builds nothing.
set -u
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 2
RUNG=${1:?the rung} ; NAME=${2:?the branch after probe/}
REF=origin/probe/$NAME
LANDED=1a0e96e513
git rev-parse -q --verify "$REF^{commit}" >/dev/null || { echo "no $REF: fetch refs/heads/probe/* first" >&2 ; exit 2 ; }
git merge-base --is-ancestor $LANDED "$REF" || { echo "$REF does not hold $LANDED, the landed code of climb batch 44b: merge main into it first" >&2 ; exit 2 ; }
BASE=$(git merge-base HEAD "$REF")
DIR=explorations/coordinator/evidence/climb-batch-45/$RUNG
mkdir -p "$DIR"
TESTS=(ProjectFortress/tests ProjectFortress/compiler_tests ProjectFortress/one_library_tests ProjectFortress/library_tests ProjectFortress/parser_tests ProjectFortress/other_compiler_tests)
NOT=(':(exclude)explorations/perf-probes' ':(exclude)explorations/coordinator/PROBE-*')
git diff --binary "$BASE" "$REF" -- "${TESTS[@]}" > "$DIR/1-tests.patch"
git diff --binary "$BASE" "$REF" -- . "${NOT[@]}" "${TESTS[@]/#/:(exclude)}" > "$DIR/2-code.patch"
[ -s "$DIR/1-tests.patch" ] || { rm "$DIR/1-tests.patch" ; echo "no test program in $REF: the section says what shows the change" ; }
git checkout "$REF" -- "explorations/perf-probes/$NAME" || exit 2
grep -h '^diff --git' "$DIR"/*.patch | sed 's/.* b\///' | grep -v '/nodes/' | sort -u
GIT_INDEX_FILE=$(mktemp -u) ; export GIT_INDEX_FILE
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
bad=0
git read-tree HEAD
for f in "$DIR"/*.patch ; do git apply --cached "$f" 2>/dev/null && echo "ok   $f" || { echo "BAD  $f" ; bad=1 ; } ; done
for o in explorations/coordinator/evidence/climb-batch-45/*/ ; do
  [ "$o" = "$DIR/" ] && continue
  for f in "$o"*.patch ; do git apply --cached "$f" 2>/dev/null || echo "beside $RUNG, git stops at $f (git apply asks for more than a merge does: the gather may join it)" ; done
done
exit $bad
