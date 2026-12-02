#!/bin/bash
# Part B of brief 13, after the freeze's checks: the rewrite applied on BASE as the branch row-citations-2 in
# the worktree /home/user/fortress-row-citations-2, committed there, then the list, the sort, the chunks and
# the arguments files against it, in fresh folders.  usage: part-b.sh BASE
# WT, BR, RUN, CH, AR, VD and PREFIX may be set to try it under other names.
set -euo pipefail
BASE=$(git -C /home/user/fortress rev-parse "$1")
WT=${WT:-/home/user/fortress-row-citations-2}
BR=${BR:-row-citations-2}
R=/home/user/fortress/tmp/overnight/review
S=$R/scripts
RUN=${RUN:-$R/run2}           # the rewrite's dry-run output, the list and the sort
CH=${CH:-$R/chunks}
AR=${AR:-$R/args}
VD=${VD:-$R/verdicts}
PREFIX=${PREFIX:-review}
mkdir -p $RUN
git -C /home/user/fortress worktree add -q -b $BR $WT "$BASE"
cd $WT
( time python3 explorations/coordinator/tools/rewrite-row-citations.py --write --out $RUN/ ) > $RUN/rewrite.log 2>&1
tail -3 $RUN/rewrite.log
git diff --name-only -z > $RUN/paths.nul
git add --pathspec-from-file=$RUN/paths.nul --pathspec-file-nul
git commit -q --pathspec-from-file=$RUN/paths.nul --pathspec-file-nul -F - <<EOF
Row citations rewritten into R-N, on $(git rev-parse --short=9 "$BASE"), for the review (local, not landed)

Run: python3 explorations/coordinator/tools/rewrite-row-citations.py --write, from this worktree's copy.
Every prose citation of a gap-ledger row becomes R-N, each row written out; the ledger, FACTS and
POSITIONS through their tools, with their history blocks. It edits the original tree too: comments of
tests and of other sources (.fss, .fsi, .java, .scala, .py, .sh), and other text files there.

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB
EOF
test -z "$(git status --porcelain)"
echo "branch $BR: base $BASE, head $(git rev-parse HEAD)"
cd $R
python3 $S/list-citations.py --repo $WT --base "$BASE" --branch $BR --out $RUN/citations.jsonl
python3 $S/sort-citations.py --list $RUN/citations.jsonl --aid $RUN/aid.tsv --out $RUN/sort.tsv
python3 $S/make-chunks.py --list $RUN/citations.jsonl --sort $RUN/sort.tsv --chunks $CH \
    --args $AR --out $VD --prefix $PREFIX
mkdir -p $VD
