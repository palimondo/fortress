#!/usr/bin/env bash
# Apply round 2's chunk "r2-integers" of the FACTS re-sort (2026-12-04, its run from 6c2502b6a,
# runs/round2/r2-integers/) to the record of the tree ROOT, as the clarity workflow's README says ("After a
# chunk of the re-sort", steps 0 to 7), with the K check's reading (gate.md beside this file): the judge's
# final.apply, F-305, F-326, F-403 and F-411 rewritten in place, and final.add's one row (R-?1, the
# specification's NOR entry), which lands with F-411; the judge's held group G1 (F-124, F-125, F-132, F-261,
# F-263, F-331, F-172) keeps its lines, as final.apply already leaves it out. HOLD below lists K's own holds
# (gate.md); a Fable ruling that lifts or adds one edits it; holding F-411 holds its row too.
# The chunk rewrites no row and writes no split and no repoint, so steps 2, 4 and 5 have nothing to do; its
# judgement's lines "For the chunks that follow" owe nothing at this apply (step 7).
# Tried by K on a scratch worktree of main at cd78ee5c8; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry that it rewrites is not as it stood at the run's start
# commit 6c2502b6a, if the new row is in the ledger already, or if a pointer of the new lines names an entry
# that ROOT's FACTS or POSITIONS no longer holds (a chunk landed since retired it): then adjust final.apply
# to main as A-apply.md, step 2, and the README's step 0 say (a change made since stays; a retired number
# is repointed by its chunk's judge's lines). It runs no check that needs a commit: the applier's chain then
# runs record.py check --base <head before>, ledger.py landing-check <head before> and check-index.sh.
# It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-integers
START=6c2502b6a
WORK=$MAIN/tmp/overnight-12-04/apply-r2-integers.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# 0. The apply file without K's holds; then the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
HOLD = set()                      # K's holds (gate.md); a Fable ruling on the chunk edits this set
ROW = 'F-411' not in HOLD         # final.add's one row is F-411's (R-?1): it is held with F-411
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    if m:
        skip = m.group(1) in HOLD
    elif l.startswith('<!--') or re.match(r'(merge|remove|move|note) ', l):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
names = re.findall(r'^- (F-\d+) ', apply, re.M)
assert sorted(names + sorted(HOLD)) == sorted(['F-305', 'F-326', 'F-403', 'F-411']), names
assert not re.search(r'^(merge|remove|move) ', apply, re.M), 'final.apply holds a merge, a removal or a move'
facts_then = at('explorations/coordinator/FACTS.md')
facts_now = open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
led_now = open(f'{root}/explorations/fortress-gap-ledger.md').read()
bad = [n for n in names if entry(facts_then, n) is None or entry(facts_then, n) != entry(facts_now, n)]
# Every pointer of the new lines must name an entry that ROOT's record still holds.
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\b[FP]-\d+\b', l[l.index(' ', 2):])}
gone = sorted(p for p in cited if entry(facts_now if p[0] == 'F' else pos_now, p) is None)
bad += [f"{p} (cited, gone from the record: repoint by the landed chunk's judge)" for p in gone]
if ROW:
    if 'describes `OR`, "returns false if both arguments are false' in led_now:
        bad.append('the new row of final.add (already in the ledger)')
    add = open(f'{chunk}/final.add').read()
    sec = re.search(r'^## (.+)$', add, re.M).group(1).strip()
    row = [l for l in add.splitlines() if l.startswith('| ? |')]
    assert len(row) == 1 and add.count('<!-- R-?1 -->') == 1, 'final.add: one row, labelled R-?1'
    if f'\n## {sec}\n' not in led_now:
        bad.append(f'the ledger has no section "{sec}"')
    open(f'{work}/row-1.md', 'w').write(row[0] + '\n')
    open(f'{work}/row-1.section', 'w').write(sec)
else:
    assert 'R-?1' not in apply, 'R-?1 left in the apply file while its row is held'
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
open(f'{work}/held.apply', 'w').write(apply)
print(f'guard: held {", ".join(sorted(HOLD)) or "nothing"}; {len(names)} entries as at {start}; '
      f'{len(cited)} pointers resolve ({", ".join(sorted(cited, key=lambda x: (x[0], int(x[2:]))))}); '
      + (f'one row to add in "{sec}"' if ROW else 'no row to add (held with F-411)'))
PY

# 1. final.add: the one new row, where F-411 applies; its label R-?1 becomes its number in F-411's line.
if [ -f "$WORK/row-1.md" ]; then
    OUT=$(python3 $T/ledger.py add "$WORK/row-1.md" --section "$(cat "$WORK/row-1.section")" --root "$ROOT")
    echo "$OUT"
    N=$(printf '%s\n' "$OUT" | grep -o 'row [0-9]\+' | head -1 | grep -o '[0-9]\+')
    [ -n "$N" ] || { echo "apply.sh: no row number in ledger.py add's output" >&2; exit 1; }
    sed "s/R-?1\b/R-$N/g" "$WORK/held.apply" > "$WORK/r2-integers.apply"
    if grep -q 'R-?1' "$WORK/r2-integers.apply" || ! grep -q "(R-$N)" "$WORK/r2-integers.apply"; then
        echo "apply.sh: the label R-?1 not replaced by R-$N" >&2; exit 1; fi
else
    cp "$WORK/held.apply" "$WORK/r2-integers.apply"
fi
# 2. final.rewrite: none.
# 3. final.apply, without K's holds: each entry with its own provenance line.
python3 $T/record.py apply "$WORK/r2-integers.apply" --by 'the re-sort, chunk r2-integers' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md: none (repoint.md lists no line to change).
# 6. The checks that need no commit, and each entry as the apply file writes it.
python3 $T/ledger.py check --root "$ROOT"
python3 -I - "$WORK/r2-integers.apply" "$ROOT" <<'PY'
import re, sys
apply, root = sys.argv[1:3]
facts = open(f'{root}/explorations/coordinator/FACTS.md').read()
n = 0
for l in open(apply).read().split('\n'):
    if l.startswith('- F-'):
        k = l.split(' ')[1]
        m = re.search(rf'^- {k} .*$', facts, re.M)
        assert m and m.group(0) == l, f'{k} does not stand as the apply file writes it'
        n += 1
print(f'apply.sh: the {n} entries stand as the apply file writes them')
PY
# 7. judgement.md's "For the chunks that follow": nothing is owed at this apply. G1 keeps its lines (no other
#    chunk names it); F-313 (landed) names no NN32 CHOOSE binding, so F-305 is that claim's one home, and
#    nothing is cut; F-403's claims 7 to 9 stand in F-429 and its claim 10 in F-430 (overloading, landed).
echo 'step 7: nothing owed'
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-integers/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-integers/ explorations/coordinator/overnight-2026-12-04/tests/r2-integers/'
