#!/usr/bin/env bash
# Apply round 2's chunk "r2-owed" of the FACTS re-sort (2026-12-04, its run from 6c2502b6a) to the record
# of the tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 6),
# with the K check's reading (gate.md beside this file): the judge's final.apply whole, the seven entries
# F-92, F-93, F-237, F-298, F-417, F-146 and F-176 rewritten in place; nothing held.
# The chunk writes no row, no split and no repoint, so steps 1, 2, 4 and 5 have nothing to do, and its
# judgement has no line "For the chunks that follow", so step 7 has none either.
# Tried by K on a scratch worktree of main at 1f068ba65; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if one of the seven entries is not as it stood at the run's start
# commit 6c2502b6a, or if a pointer of the new lines names an entry that is gone from ROOT's FACTS (a chunk
# landed since retired it): then adjust final.apply to main as A-apply.md, step 2, and the README's step 0
# say (a change made since stays; a retired number is repointed by its chunk's judge's lines).
# It runs no check that needs a commit: the applier's chain then runs record.py check --base <head before>,
# ledger.py landing-check <head before> and check-index.sh. It commits nothing; the paths to commit are
# printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-owed
START=6c2502b6a
cd "$ROOT"
T=explorations/coordinator/tools

# 0. The guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" <<'PY'
import re, subprocess, sys
chunk, root, start = sys.argv[1:4]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
apply = open(f'{chunk}/final.apply').read()
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
names = re.findall(r'^- (F-\d+) ', apply, re.M)
assert sorted(names) == sorted(['F-92', 'F-93', 'F-237', 'F-298', 'F-417', 'F-146', 'F-176']), names
assert not re.search(r'^(merge|remove|move) ', apply, re.M), 'final.apply holds a merge, a removal or a move'
bad = [n for n in names if entry(facts_then, n) is None or entry(facts_then, n) != entry(facts_now, n)]
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds.
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index(' ', 2):])}
gone = sorted((p for p in cited if entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: {len(names)} entries as at {start}; {len(cited)} pointers resolve ({", ".join(sorted(cited, key=lambda x: int(x[2:])))})')
PY

# 1. final.add: none. 2. final.rewrite: none.
# 3. final.apply: the seven lines, each with its own provenance line.
python3 $T/record.py apply "$CHUNK/final.apply" --by 'the re-sort, chunk r2-owed' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md: none.
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
python3 -I - "$CHUNK" "$ROOT" <<'PY'
import re, sys
chunk, root = sys.argv[1:3]
facts = open(f'{root}/explorations/coordinator/FACTS.md').read()
for l in open(f'{chunk}/final.apply').read().split('\n'):
    if l.startswith('- F-'):
        n = l.split(' ')[1]
        m = re.search(rf'^- {n} .*$', facts, re.M)
        assert m and m.group(0) == l, f'{n} does not stand as final.apply writes it'
print('apply.sh: the seven entries stand as final.apply writes them')
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-owed/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-owed/ explorations/coordinator/overnight-2026-12-04/tests/r2-owed/'
