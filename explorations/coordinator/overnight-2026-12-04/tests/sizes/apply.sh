#!/usr/bin/env bash
# Apply the re-sort's chunk "sizes" (runs/chunks/sizes/, run from 832988d7c) to the record of the tree ROOT, as
# the clarity workflow's README says ("After a chunk of the re-sort"), with the K check's verdict (gate.md beside
# this file): the judge's final.rewrite and final-repoint.md as written, and its final.apply without the lines of
# the entries in HOLD below, each held entry keeping its old line: K holds F-67 (R07's section 5, item 5: its
# pointer to R-406 drops "a part of P-40", and no scenario of the test reads F-67) with F-140, whose new line cites
# F-67 for the checker's ZZ32 of a size read as a value, which only F-67's new line holds. The judge's held group G5 (F-268, F-315, the
# split of F-315 and its new row R-?1, and sources.md:1007) keeps its old lines and is not written, as final.apply,
# final.rewrite and final-repoint.md already leave it out: there is no final.add and no final-splits/. The claim
# that this chunk takes from the giver F-342 (chunk numerals, not landed) stays in F-342 as well, until the numerals
# chunk has landed too (step 7). F-40 is merged into F-129; the one pointer to F-40 outside the chunk, F-12's
# "(F-40, what a size costs at run time, whose sized loop pays the same check)", is cut, not repointed, by the
# judge's line (final-repoint.md: F-129 holds no loop cost; the runtime chunk's own F-12 line cuts it too), and
# only where F-12 still holds it. Tried by K on a scratch worktree of main at 76dc3dead; the applier runs it on
# main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood at
# the run's start commit 832988d7c (F-12: as then, or already without its pointer to F-40): then adjust it to
# main as A-apply.md, step 2, says. A Fable ruling that adds or lifts a hold changes HOLD; the script refuses a
# hold that would leave a moved claim in no entry, and holds R-1052's rewrite with F-385. It prints, last, each
# line of the judges' "For the chunks that follow" that concerns this chunk and whose other chunk has landed by
# then (step 7 of the README), for the applier to act on. It runs no check that needs a commit: the applier's
# chain runs record.py check --base <head before>, ledger.py landing-check <head before> and check-index.sh after
# it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/sizes
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-sizes.$$
mkdir -p "$WORK/rewrite"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
BY='the re-sort, chunk sizes'
HOLD="${SIZES_HOLD-F-67 F-140}"  # K's holds (gate.md): F-67, whose R-406 pointer drops "a part of P-40", and F-140,
                                 # whose new line cites F-67 for what only F-67's new line holds; a Fable ruling overrides them

# 0. The apply file and the rows without the held entries; then the guard, before anything is written: each entry
#    that the apply file writes or merges, each row that it rewrites, F-12, and the repointed line once.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" "$HOLD" <<'PY'
import re, subprocess, sys
chunk, root, start, work, hold = sys.argv[1:6]
HOLD = set(hold.split())
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
# A hold that would leave a moved claim in no entry, or an applied pointer that cites an old line for a claim
# that only the new line holds, is refused: hold the whole group.
NEEDS = {'F-136': 'F-129',   # F-129's claim 10 (NatBoundDisp, TypeBoundDisp) moves to F-136
         'F-20': 'F-140',    # F-140's claims 4, 8, 11 move to F-20; F-140 cites F-20 for walk's ZZ64
         'F-67': 'F-140',    # F-140 cites F-67 for the checker's ZZ32 of a size read as a value
         'F-417': 'F-384',   # F-384's claims 2, 4, 5 move to F-417
         'F-134': 'F-384'}   # F-384's claim 7 (R-1067) moves to F-134
bad = [f'{a} held needs {b} held' for a, b in NEEDS.items() if a in HOLD and b not in HOLD]
if bad:
    sys.exit('apply.sh: ' + '; '.join(bad))
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    g = re.match(r'merge (F-\d+) into (F-\d+)', l)
    if m or re.match(r'(merge|remove|move|note) ', l):
        skip = bool((m and m.group(1) in HOLD) or (g and (g.group(1) in HOLD or g.group(2) in HOLD)))
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
assert not [h for h in HOLD if re.search(rf'^(- {h} |merge {h} )', apply, re.M)], 'a held entry is still written'
for g in ('F-268', 'F-315'):
    assert not re.search(rf'^(- {g} |merge {g} )', apply, re.M), f'the judge held {g}, final.apply writes it'
assert 'R-?' not in apply and 'F-?' not in apply, 'a label of the held G5 in the apply file'
open(f'{work}/sizes.apply', 'w').write(apply + '\n')
MERGE = bool(re.search(r'^merge F-40 into F-129$', apply, re.M))
open(f'{work}/merge', 'w').write('yes' if MERGE else 'no')
# The rows: R-1052's note is F-385's corrected claim 4, held with F-385.
ROWHOLD = {'1052'} if 'F-385' in HOLD else set()
rows = []
with open(f'{work}/rewrite/final.rewrite', 'w') as out:
    for l in open(f'{chunk}/final.rewrite').read().split('\n'):
        m = re.match(r'^\| *(\d+) *\|', l)
        if m and m.group(1) in ROWHOLD:
            continue
        if m:
            rows.append(m.group(1))
        out.write(l + '\n')
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^merge (F-\d+) into', apply, re.M)) \
      | set(re.findall(r'^merge F-\d+ into (F-\d+)', apply, re.M))
bad = [n for n in sorted(names, key=lambda s: int(s[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
PTR = ' (F-40, what a size costs at run time, whose sized loop pays the same check)'
f12 = entry(facts_now, 'F-12') or ''
CUT = MERGE and PTR in f12
if MERGE and not CUT and (entry(facts_then, 'F-12') == f12 or re.search(r'\bF-40\b', f12)):
    bad.append('F-12 (its pointer to F-40 is neither as at the start nor cut)')
if CUT and (f12.count(PTR) != 1 or entry(facts_then, 'F-12') != f12):
    bad.append('F-12 (changed since the start beside its pointer to F-40)')
if CUT:
    open(f'{work}/f12.md', 'w').write(f12.replace(PTR, '') + '\n')
REPOINT = 'F-417' not in HOLD
R = [('explorations/coordinator/review-queue.md', '(`5073eb2aaf`; F-384), and walk binds each name')] if REPOINT else []
bad += [f'{f}: "{w}"' for f, w in R if open(f'{root}/{f}').read().count(w) != 1]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + ', '.join(bad))
print(f'guard: held {", ".join(sorted(HOLD)) or "none"} (and the judge\'s G5: F-268, F-315); {len(names)} entries and '
      f'{len(rows)} rows as at {start}; F-12: ' + ('its pointer to F-40 to cut' if CUT else 'nothing to do')
      + f'; {len(R)} repoint line once')
PY

# 1. final.add: none (the one new row, R-?1, is held with G5).
# 2. final.rewrite: R-307, R-763, R-764, R-962 and R-1052, each its entry numbers said in words; R-1052's note
#    from F-385's corrected claim 4 (held with F-385).
python3 $T/ledger-clarity/apply.py "$WORK/rewrite" --root "$ROOT"
# 3. F-12's pointer to F-40 cut, where it stands, before the merge would repoint it to F-129; then final.apply
#    without the held entries: 21 entry lines and F-40 merged into F-129 when nothing is held.
if [ -f "$WORK/f12.md" ]; then
    python3 $T/record.py set F-12 "$WORK/f12.md" --by "$BY" \
        --note 'the re-sort, chunk sizes: F-40 is merged into F-129, which holds no loop cost; the pointer to F-40 is cut, not repointed (runs/chunks/sizes/final-repoint.md; the runtime chunk cuts it too)' \
        --root "$ROOT"
fi
python3 $T/record.py apply "$WORK/sizes.apply" --by "$BY" --root "$ROOT"
# 4. final-splits: none (the split of F-315 is held with G5). 5. final-repoint.md, in place, by its words.
python3 -I - "$ROOT" "$HOLD" <<'PY'
import sys
root, hold = sys.argv[1], set(sys.argv[2].split())
R = [] if 'F-417' in hold else [('explorations/coordinator/review-queue.md', '(`5073eb2aaf`; F-384), and walk binds each name',
                                 '(`5073eb2aaf`; F-417), and walk binds each name')]
for f, old, new in R:
    t = open(f'{root}/{f}').read()
    assert t.count(old) == 1, (f, old)
    open(f'{root}/{f}', 'w').write(t.replace(old, new))
print(f'written: {len(R)} repoint(s)')
PY
python3 $T/ledger.py check --root "$ROOT"
# 7. The judges' "For the chunks that follow" lines that concern this chunk: none can be acted on until the other
#    chunk lands. Report each whose other chunk has landed by now, read in the record, for the applier to act on
#    as the README's step 7 says.
python3 -I - "$ROOT" "$START" "$HOLD" <<'PY'
import re, subprocess, sys
root, start, hold = sys.argv[1], sys.argv[2], set(sys.argv[3].split())
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
owed = []
numerals = entry(now, 'F-74') == '' or entry(now, 'F-341') != entry(then, 'F-341')
if numerals and 'F-67' not in hold and 'A `nat` or `int` parameter read as a value is a `ZZ32`;' in entry(now, 'F-342'):
    owed.append('F-342 (chunk numerals landed): cut its clause "A `nat` or `int` parameter read as a value is a `ZZ32`;" only, '
                'which F-67 now holds; the clause on a numeral coercion\'s four numbers and its sources stay '
                '(numerals/judgement.md, "Kept for chunk sizes (F-67)"; sizes/judgement.md, "For the chunks that follow")')
if entry(now, 'F-74') and '(F-140; R-962)' in entry(now, 'F-74'):
    owed.append('F-74 (chunk numerals, not landed) cites F-140 for walk\'s reading of a size as a value, which F-20 now holds '
                'and F-140 points to: nothing to do now; the numerals chunk merges F-74 into F-341 and removes that sentence')
if not entry(now, 'F-40') and re.search(r'\bF-40\b', now):
    owed.append('a pointer to the retired F-40 remains in FACTS: ' + ', '.join(sorted(set(
        m.group(1) for m in re.finditer(r'^- (F-\d+) .*\bF-40\b.*$', now, re.M)))))
print('step 7: ' + ('nothing owed yet' if not owed else 'owed or noted:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/sizes/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/review-queue.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/sizes/ explorations/coordinator/overnight-2026-12-04/tests/sizes/'
