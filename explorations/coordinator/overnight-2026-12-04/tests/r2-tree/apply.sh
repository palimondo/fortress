#!/usr/bin/env bash
# Apply round 2's chunk "r2-tree" of the re-sort (runs/round2/r2-tree/, run from 6c2502b6a) to the record of the
# tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K
# check's reading (gate.md beside this file): the judge's final.apply (F-373, F-374, F-112, F-162, F-283, F-23)
# and final.rewrite (R-308, R-833, R-1172, R-1079), without the entries and rows named in HOLD. The judge holds
# F-235, which final.apply already leaves out: F-235's line stays as on main, and F-365 keeps its claim 7 on the
# memo of normalized arrow types, so the plan's step-7 line that cuts that claim from F-365 lapses with the hold.
# The chunk has no final.add, no final-splits/ and no final-repoint.md. Step 7: every chunk of round 1 has
# landed on main at the start commit, and no judge wrote a line for this chunk that is still owed; no other chunk
# of round 2 writes an entry or a row of this one (their plans and apply files, read at 1f068ba65).
# Tried by K on scratch worktrees of main at 1f068ba65 and, after r2-owed landed, at 33342640b; the applier runs
# it on main.
#
#   usage: [HOLD='F-n R-m ...'] apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry or a row that it writes is not as it stood at the run's start, if
# F-235 or F-365 changed since (the lapsed line rests on both), if F-365 no longer holds its claim on the arrow
# memo, or if a pointer of the new lines names an entry, a decision or a row gone from ROOT's record: then adjust
# as A-apply.md, step 2, says. It runs no check that needs a commit: the applier's chain runs record.py check
# --base <head before>, ledger.py landing-check <head before> and check-index.sh after it. It commits nothing;
# the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-tree
START=6c2502b6a
BY='the re-sort, chunk r2-tree'
WORK=$MAIN/tmp/overnight-12-04/apply-r2-tree.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD="${HOLD-}"   # K holds none (gate.md); a Fable ruling may add any of the six entries or four rows

# 0. The apply file and the rewrite file without the held entries and rows, and the guard, before anything is
#    written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
ENTRIES = ['F-373', 'F-374', 'F-112', 'F-162', 'F-283', 'F-23']
ROWS = ['308', '833', '1172', '1079']
HOLD = set(os.environ['HOLD'].split())
assert HOLD <= set(ENTRIES) | {f'R-{n}' for n in ROWS}, HOLD
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
# final.apply without the held entries' blocks (each entry line with its provenance line).
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    if m or re.match(r'(merge|remove|move|note) ', l):
        skip = bool(m and m.group(1) in HOLD)
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
written = re.findall(r'^- (F-\d+) ', apply, re.M)
assert set(written) == set(ENTRIES) - HOLD, written
assert not re.search(r'^(merge|remove|move) ', apply, re.M), 'the chunk merges, removes or moves no entry'
open(f'{work}/r2-tree.apply', 'w').write(apply)
os.makedirs(f'{work}/rewrite')
def num(l):
    m = re.match(r'\| *(\d+) *\|', l)
    return m.group(1) if m else None
rewrite = [l for l in open(f'{chunk}/final.rewrite').read().split('\n') if num(l) and 'R-' + num(l) not in HOLD]
assert sorted(map(num, rewrite)) == sorted(n for n in ROWS if 'R-' + n not in HOLD)
open(f'{work}/rewrite/final.rewrite', 'w').write('\n'.join(rewrite) + ('\n' if rewrite else ''))
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
bad = [n for n in ENTRIES + ['F-235', 'F-365'] if entry(facts_then, n) != entry(facts_now, n)]
bad += [f'R-{n}' for n in ROWS if row(led_then, n) != row(led_now, n)]
ARROW = ('The memo of normalized arrow types keys an arrow type by its static parameters too, so that a generic '
         "function's type and an instance written alike are not taken for each other")
if ARROW not in (entry(facts_now, 'F-365') or ''):
    bad.append("F-365 no longer holds its claim 7 on the arrow memo, which F-235's hold keeps there")
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\b[FP]-\d+\b', l)}
gone = sorted(p for p in cited if entry(facts_now if p[0] == 'F' else pos_now, p) is None)
bad += [f'{p} (cited by a new line, gone from the record: repoint it by the landed chunk\'s judge)' for p in gone]
rcited = {p for l in lines + rewrite for p in re.findall(r'\bR-(\d+)\b', l)}
bad += [f'R-{p} (cited by a new line or row, not in the ledger)' for p in sorted(rcited, key=int) if row(led_now, p) is None]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: held {", ".join(sorted(HOLD)) or "none"}; {len(ENTRIES)} entries, F-235, F-365 and {len(ROWS)} rows as at '
      f'the start; F-365 holds its arrow-memo claim; {len(cited)} entry and decision pointers and {len(rcited)} row '
      f'pointers resolve')
PY

# 1. final.add: none.
# 2. final.rewrite: R-308, R-833, R-1172 and R-1079, each without the entry and decision numbers it named, less
#    any held row.
python3 $T/ledger-clarity/apply.py "$WORK/rewrite" --root "$ROOT"
# 3. final.apply: the six entry lines rewritten, less any held entry.
python3 $T/record.py apply "$WORK/r2-tree.apply" --by "$BY" --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md: none.
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
# 7. The judges' lines: none owed. The plan's line that cuts F-365's claim 7 into F-235 lapses with F-235's hold
#    (judgement.md, "For the chunks that follow"); it is owed again when a later pass applies F-235's rewrite.
echo "step 7: none owed; F-365's claim 7 on the arrow memo stays in F-365 while F-235 is held (queue.md, item 1)"
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-tree/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-tree/ explorations/coordinator/overnight-2026-12-04/tests/r2-tree/'
