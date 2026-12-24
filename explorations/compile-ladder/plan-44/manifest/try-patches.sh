#!/bin/bash
# Tries the finished patches of climb batch 44's run 2 on a commit's tree, in a scratch index: each rung's alone, as its
# worker applies them, then all together in the manifest's order. No file of the checkout changes, and nothing is built.
# Which patch belongs to which rung: explorations/coordinator/evidence/climb-batch-44-run-2-patches/README.md; B's last,
# infinities.patch, came after it.
#   bash try-patches.sh [COMMIT]     the landed tree of run 1, HEAD by default; exit 1 if a rung's patches do not apply alone
# Together, git stops at M1-2-code.patch alone, in CodeGen.methodCall, beside G's: the gather has its lines.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 2
TREE=$(git rev-parse --verify "${1:-HEAD}^{tree}") || exit 2
FIT=explorations/coordinator/evidence/climb-batch-44-run-2-patches
TRIAL=explorations/perf-probes/batch-44-trials/patches
declare -A P
P[A]="$TRIAL/A3-1-tests.patch $TRIAL/A3-2-code.patch $FIT/A/typecase-variable-1-tests.patch $FIT/A/typecase-variable-2-code.patch"
P[F]="$TRIAL/F1-1-tests.patch $TRIAL/F1-2-code.patch"
P[G]=$(echo explorations/perf-probes/dying-programs/patches/[1-6]-*.patch)
P[W]="$TRIAL/W5-1-tests.patch $TRIAL/W5-2-code.patch"
P[M]="$TRIAL/M1-1-tests.patch $TRIAL/M1-2-code.patch"
P[E]="$TRIAL/E1-1-tests.patch $TRIAL/E1-2-code.patch"
P[B]="$FIT/B/7-any-is-one-type.patch $FIT/B/8-equals-by-value.patch explorations/reviews/equality-across-types-2026-12-23/infinities.patch"
P[K]=explorations/compile-ladder/plan-44/probes/array-witness.patch
GIT_INDEX_FILE=$(mktemp -u); export GIT_INDEX_FILE
trap 'rm -f "$GIT_INDEX_FILE"' EXIT
bad=0
for r in A F G W M E B K; do
  git read-tree "$TREE"
  for f in ${P[$r]}; do git apply --cached "$f" 2>/dev/null && echo "ok   $r $(basename "$f")" || { echo "BAD  $r $(basename "$f")"; bad=1; }; done
done
echo together:
git read-tree "$TREE"
for r in A F G W M E B K; do for f in ${P[$r]}; do git apply --cached "$f" 2>/dev/null || echo "  stops at $r $(basename "$f")"; done; done
exit $bad
