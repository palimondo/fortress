#!/usr/bin/env bash
# Apply round 2's chunk "r2-inference" of the re-sort (runs/round2/r2-inference/, run from 6c2502b6a) to the
# record of the tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7),
# with the K check's reading (gate.md beside this file): the judge's final.apply (F-51, F-73, F-78, F-137, F-60,
# F-85, F-285, F-141, F-271, and F-55 merged into F-73; F-228's line is not written, as on main), final.rewrite
# (R-510, R-717, R-1008) and final-repoint.md (sources.md:795 with the group G1; F-250's pointer to F-85, for the
# applier, with the group G4), without the entries and rows held. A hold takes its whole group: G1 is F-51, F-55,
# F-73, F-78 and F-137 with R-510 and sources.md:795; G4 is F-85 and F-285 with F-250's pointer; F-60, F-141 and
# F-271 are alone; R-717 and R-1008 are alone (F-228's line does not change). No final.add, no final-splits/.
# Step 7: every chunk of round 1 has landed on main at the start commit. The one judge's line still owed is
# F-51's claim 2 for F-119 and F-151 (chunk arrays, landed without it): no landed entry takes it, so F-51 keeps
# it as its whole line until a later pass, and nothing is acted on here for it. F-250 (chunk comprises, landed)
# cites F-85 for `embiggen`, which F-85 no longer states: its pointer is cut here, with G4. No other chunk of
# round 2 writes an entry or a row of this one (their final.apply and final.rewrite, read at cd78ee5c8; r2-owed
# landed at a28d02111 without one); F-73 points to F-342 (chunk r2-numbers), whose new line keeps the claim it is
# cited for.
# Tried by K on a scratch worktree of main at cd78ee5c8 and again at b734102c8, with no hold and with a hold of
# three groups; the applier runs it on main.
#
#   usage: [HOLD='F-n R-m ...'] apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it writes is not as it stood at
# the run's start, if F-342 no longer holds the numeral default that F-73 cites it for, or if a pointer of the new
# lines names an entry, a decision or a row gone from ROOT's record: then adjust as A-apply.md, step 2, says. It
# runs no check that needs a commit: the applier's chain runs record.py check --base <head before>, ledger.py
# landing-check <head before> and check-index.sh after it. It commits nothing; the paths to commit are printed
# last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-inference
START=6c2502b6a
BY='the re-sort, chunk r2-inference'
WORK=$MAIN/tmp/overnight-12-04/apply-r2-inference.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD="${HOLD-}"   # K's holds (gate.md); a Fable ruling may add any entry or row of the chunk

# 0. The apply file and the rewrite file without the held groups, the two repoints of the applied groups, and
#    the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
G1, G4 = ['F-51', 'F-55', 'F-73', 'F-78', 'F-137', 'R-510'], ['F-85', 'F-285']
GROUPS = [G1, G4, ['F-60'], ['F-141'], ['F-271'], ['R-717'], ['R-1008']]
ENTRIES = ['F-51', 'F-55', 'F-73', 'F-78', 'F-137', 'F-60', 'F-85', 'F-285', 'F-141', 'F-271']
ROWS = ['510', '717', '1008']
HOLD = set(os.environ['HOLD'].split())
assert HOLD <= set(ENTRIES) | {f'R-{n}' for n in ROWS}, HOLD
HOLD = {m for g in GROUPS if HOLD & set(g) for m in g}       # a hold takes its whole group
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
# final.apply without the held entries' blocks (each entry line or merge line with its provenance line).
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l) or re.match(r'merge (F-\d+) into ', l)
    if m or re.match(r'(remove|move|note) ', l):
        skip = bool(m and m.group(1) in HOLD)
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
written = re.findall(r'^- (F-\d+) ', apply, re.M) + re.findall(r'^merge (F-\d+) into F-73$', apply, re.M)
assert sorted(written) == sorted(set(ENTRIES) - HOLD), written
assert not re.search(r'^(remove|move) ', apply, re.M), 'the chunk removes or moves no entry'
open(f'{work}/r2-inference.apply', 'w').write(apply)
os.makedirs(f'{work}/rewrite')
def num(l):
    m = re.match(r'\| *(\d+) *\|', l)
    return m.group(1) if m else None
rewrite = [l for l in open(f'{chunk}/final.rewrite').read().split('\n') if num(l) and 'R-' + num(l) not in HOLD]
assert sorted(map(num, rewrite)) == sorted(n for n in ROWS if 'R-' + n not in HOLD)
open(f'{work}/rewrite/final.rewrite', 'w').write('\n'.join(rewrite) + ('\n' if rewrite else ''))
# The repoints: sources.md:795 with G1 (final-repoint.md, "Lines to change"); F-250's pointer to F-85 with G4
# (final-repoint.md, "FACTS and POSITIONS, for the applier", step 7: chunk comprises has landed).
SRC = ('.claude/skills/fortress-repo/references/sources.md', 'P-153; F-55, F-73, F-366, F-128,', 'P-153; F-73, F-137, F-366, F-128,')
F250 = ('and F-85\'s (`embiggen` typed `BigReduction[\\T,T\\]`)', 'and `embiggen` typed `BigReduction[\\T,T\\]`')
repoints = []
if 'F-55' not in HOLD:
    repoints.append(SRC)
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
bad = [n for n in ENTRIES + ['F-228', 'F-250'] if entry(facts_then, n) != entry(facts_now, n)]
bad += [f'R-{n}' for n in ROWS if row(led_then, n) != row(led_now, n)]
src_then = subprocess.run(['git', '-C', root, 'show', f'{start}:{SRC[0]}'], capture_output=True, text=True, check=True).stdout
src_now = open(f'{root}/{SRC[0]}').read()
if src_now.count(SRC[1]) != 1 or src_then.count(SRC[1]) != 1:
    bad.append(f'{SRC[0]}: "{SRC[1]}" not once')
if (entry(facts_now, 'F-250') or '').count(F250[0]) != 1:
    bad.append(f'F-250: "{F250[0]}" not once')
if 'A type parameter that numerals alone fix takes the narrowest default holding them all' not in (entry(facts_now, 'F-342') or ''):
    bad.append('F-342 no longer holds the numeral default that F-73 cites it for')
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\b[FP]-\d+\b', l)}
gone = sorted(p for p in cited if entry(facts_now if p[0] == 'F' else pos_now, p) is None)
bad += [f'{p} (cited by a new line, gone from the record: repoint it by the landed chunk\'s judge)' for p in gone]
rcited = {p for l in lines + rewrite for p in re.findall(r'\bR-(\d+)\b', l)}
bad += [f'R-{p} (cited by a new line or row, not in the ledger)' for p in sorted(rcited, key=int) if row(led_now, p) is None]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
# F-250's new line, for step 7.
if 'F-85' not in HOLD:
    open(f'{work}/F-250.md', 'w').write(entry(facts_now, 'F-250').replace(F250[0], F250[1]) + '\n')
open(f'{work}/repoints', 'w').write('\n'.join('\t'.join(r) for r in repoints) + ('\n' if repoints else ''))
print(f'guard: held {", ".join(sorted(HOLD, key=lambda s: (s[0], int(s[2:])))) or "none"}; {len(ENTRIES)} entries, F-228, '
      f'F-250 and {len(ROWS)} rows as at the start; sources.md:795 and F-250\'s pointer once each; F-342 holds the '
      f'numeral default; {len(cited)} entry and decision pointers and {len(rcited)} row pointers resolve')
PY

# 1. final.add: none.
# 2. final.rewrite: R-510, R-717 and R-1008, each without "(F-228)", R-510 without "(F-55)" and "(P-12)" too,
#    and with the sentences that findings.md corrects; less any held row.
python3 $T/ledger-clarity/apply.py "$WORK/rewrite" --root "$ROOT"
# 3. final.apply: F-55 merged into F-73 (record.py merge repoints the pointers to F-55: none today), nine entry
#    lines rewritten; less any held group.
python3 $T/record.py apply "$WORK/r2-inference.apply" --by "$BY" --root "$ROOT"
# 4. final-splits: none.
# 5. final-repoint.md, "Lines to change": sources.md:795 cites F-73 and F-137 for F-55, with G1.
python3 -I - "$ROOT" "$WORK/repoints" <<'PY'
import sys
root, path = sys.argv[1:3]
n = 0
for l in open(path).read().split('\n'):
    if not l:
        continue
    f, old, new = l.split('\t')
    t = open(f'{root}/{f}').read()
    assert t.count(old) == 1, (f, old)
    open(f'{root}/{f}', 'w').write(t.replace(old, new)); n += 1
print(f'written: {n} repoint(s) outside the record')
PY
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
# 7. The judges' lines. F-250 (chunk comprises, landed) cites F-85 for `embiggen`'s type, which F-85 no longer
#    states (its claim 5 removed, R-631 closed): "F-85's" is cut, the words stay F-250's own; with G4.
if [ -f "$WORK/F-250.md" ]; then
    python3 $T/record.py set F-250 "$WORK/F-250.md" --by "$BY" --root "$ROOT" \
        --note "the re-sort, round 2, chunk r2-inference, step 7: the pointer \"F-85's\" cut before \`embiggen\`'s type, which F-85 no longer states (its claim 5 removed as history; R-631, embiggen's fix by climb batch 17's rung L, closed); the words stay F-250's own"
fi
if grep -q '^- F-51 \*\*Under walk, the library' "$ROOT/explorations/coordinator/FACTS.md"; then
    echo "step 7: F-51 keeps its claim 2 (the array-scalar and matrix-scalar operators under walk) as its whole line until a later pass on F-119 and F-151 takes it; then retire F-51 as merged into the entry that holds it"
else
    echo "step 7: G1 held; F-51's old line keeps its claim 2 for F-119 and F-151 as before"
fi
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-inference/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-inference/ explorations/coordinator/overnight-2026-12-04/tests/r2-inference/'
