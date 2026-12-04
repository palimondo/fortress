#!/usr/bin/env bash
# Apply the re-sort's chunk "arrays" (runs/chunks/arrays/, run from 832988d7c) to the record of the tree ROOT,
# as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K check's
# reading (gate.md beside this file): the judge's final.apply (25 lines and F-159 merged into F-229) and
# final-splits/F-84 (F-84 keeps its result-only parameters; MatchFailure becomes a new entry in F-84's section),
# all applied; its final.rewrite without R-1079, which K holds (gate 5: its last sentence says that Arr and Dot
# stop at R-994 and R-1091, both fixed by 3a0bae976 with one_library_tests/OneLibraryArr.test and
# OneLibraryDot.test), so R-729 alone is rewritten. Step 7 with integers, comprises and the pilot landed: F-90's
# sentence on QQ's ceiling and truncate, kept for F-131 (chunk integers), is cut from F-90's new line, as the
# integers judge rules it removed (P-54 and R-795 hold it); F-421's claim 1, now F-92's, is cut from F-421 if the
# chunk natives landed first (else natives' applier cuts it); final-repoint.md's one line, F-245's "(F-276)" for
# the known fixes, is its part for the applier and waits for the chunk overloading, whose merge of F-245 into
# F-281 cuts that breakdown (README steps 5 and 7); the pilot's line (F-51's claim 2) is held with its G1, and
# comprises' (F-151's pointer to F-227) stands, F-151 being outside the run. R-416 is the chunk overloading's.
# A Fable ruling that lifts or adds a hold edits HOLD or HOLD_ROWS below. Tried by K on scratch worktrees of
# main at f59dbae34 (integers and comprises landed), also with natives' F-421 and overloading's merge of F-245
# simulated; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or the split's new entry that it writes is not as it
# stood at the run's start commit 832988d7c (save the chunk overloading's merge of F-245 into F-281, which only
# renames a pointer in lines that this chunk replaces whole), or if a pointer of the new lines names an entry
# that is gone from ROOT's FACTS: then adjust it to main as A-apply.md, step 2, says. It runs no check that
# needs a commit: the applier's chain runs record.py check --base <head before>, ledger.py landing-check
# <head before> and check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/arrays
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-arrays.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
BY='the re-sort, chunk arrays'

# 0. The apply file without the held entries and with step 7's cut of F-90; then the guard, before anything
#    is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
HOLD = set()      # K's holds of entries (gate.md); a Fable ruling on the chunk overrides them
HOLD_ROWS = {'1079'}   # K's holds of rows: R-1079 keeps a sentence that R-1091's fix contradicts (gate.md, gate 5)
# A hold takes its group: a merge or a move is applied whole or held whole (resort.md, "The judge's part").
GROUPS = [{'F-159', 'F-229'}, {'F-82', 'F-90', 'F-133', 'F-83'}]
for g in GROUPS:
    if HOLD & g:
        HOLD |= g
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    mm = re.match(r'merge (F-\d+) into (F-\d+)', l)
    if m:
        skip = m.group(1) in HOLD
    elif mm:
        skip = bool(HOLD & {mm.group(1), mm.group(2)})
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
# Step 7, F-90's claim 8: kept for F-131 until the chunk integers lands; the integers judge rules it removed.
Q = (" `QQ`'s `ceiling` and `truncate` raise `DivisionByZero` at +∞, −∞ and 0/0, P-54's rule until the "
     "switch-over (P-54 gives the rule after it); `tests/NumberOrderListDeclarations.fss` checks it.")
integers_landed = entry(facts_then, 'F-131') != entry(facts_now, 'F-131')
cut90 = False
if 'F-90' not in HOLD and integers_landed:
    assert apply.count(Q) == 1, 'F-90: the QQ sentence is not in its new line once'
    apply = apply.replace(Q, '')
    lines = apply.split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith('- F-90 '))
    assert lines[i + 1].startswith('  by: '), 'F-90: no provenance line'
    lines[i + 1] += ('; at this landing, both chunks landed, its QQ sentence kept for F-131 cut as the chunk '
                     'integers\' judge rules it removed (integers/judgement.md, G5: P-54 and R-795 hold it)')
    apply = '\n'.join(lines)
    cut90 = True
assert not [h for h in HOLD if re.search(rf'^(- {h} |merge {h} )', apply, re.M)], 'a held entry is still written'
open(f'{work}/arrays.apply', 'w').write(apply)
if 'F-84' not in HOLD:
    open(f'{work}/split.do', 'w').write('F-84\n')
# The guard: each entry written or merged, F-84 (split) and the rows as at the start commit.
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | {a for p in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in p}
if 'F-84' not in HOLD:
    names.add('F-84')
def same(n):
    a, b = entry(facts_then, n), entry(facts_now, n)
    if a == b:
        return True
    # The chunk overloading's record.py merge F-245 into F-281 renames the pointer only; this chunk's lines
    # for F-81, F-276 and F-278 cite no F-245 and replace those lines whole (judgement.md).
    return a is not None and b is not None and re.sub(r'\bF-245\b', 'F-281', a) == b
bad = [n for n in sorted(names, key=lambda s: int(s[2:])) if not same(n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
rewrite = [l for l in open(f'{chunk}/final.rewrite') if re.match(r'\| *\d+ *\|', l)]
rewrite = [l for l in rewrite if re.match(r'\| *(\d+) *\|', l).group(1) not in HOLD_ROWS]
import os
os.makedirs(f'{work}/rows', exist_ok=True)
open(f'{work}/rows/final.rewrite', 'w').write(''.join(rewrite))
rows = [re.match(r'\| *(\d+) *\|', l).group(1) for l in rewrite]
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
if 'F-84' not in HOLD and 'which a `typecase` with no matching clause raises, is an unchecked exception' in facts_now:
    bad.append('the split of F-84 (its new entry is already in FACTS)')
# Every pointer of the new lines names an entry that ROOT's FACTS holds.
merged = set(re.findall(r'^merge (F-\d+) into', apply, re.M))
new = [l for l in apply.split('\n') if l.startswith('- F-')]
if 'F-84' not in HOLD:
    new += [open(f'{chunk}/final-splits/F-84/{f}').read().strip() for f in ('kept.md', 'new-1.md')]
cited = {p for l in new for p in re.findall(r'\bF-\d+\b', l[4:])}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda s: int(s[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint it by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: held {", ".join(sorted(HOLD)) or "no entry"} and {", ".join("R-" + r for r in sorted(HOLD_ROWS)) or "no row"}; '
      f'{len(names)} entries and {len(rows)} rows as at {start}; '
      f'{len(cited)} pointers resolve; F-90\'s QQ sentence ' + ('cut (integers landed)' if cut90 else 'kept (integers not landed, or F-90 held)'))
PY

# 1. final.add: none.
# 2. final.rewrite without the held rows: R-729, its entry number cut and its line citations pinned.
python3 $T/ledger-clarity/apply.py "$WORK/rows" --root "$ROOT"
# 3. final.apply: 25 lines (F-90's without its QQ sentence where integers landed) and F-159 merged into F-229.
python3 $T/record.py apply "$WORK/arrays.apply" --by "$BY" --root "$ROOT"
# 4. final-splits/F-84: every citation of F-84 keeps it (splits/F-84/repoint.md: none cites it for MatchFailure;
#    the one live citer, F-265, cites it for the result-only parameters), so the dry run's file is the repoint file.
if [ -f "$WORK/split.do" ]; then
    S=$CHUNK/final-splits/F-84
    python3 $T/record.py split F-84 "$S/kept.md" "$S/new-1.md" --dry-run --root "$ROOT" > "$WORK/repoint.txt"
    if grep -v '^#' "$WORK/repoint.txt" | grep -v '^$' | grep -qv ' keep 84$'; then
        echo "apply.sh: the dry run of the split names a citation that is not 'keep 84'" >&2; exit 1; fi
    grep -m1 '^# record.py split F-84' "$WORK/repoint.txt" | cut -c1-60
    python3 $T/record.py split F-84 "$S/kept.md" "$S/new-1.md" --repoint "$WORK/repoint.txt" --by "$BY" \
        --note 'the re-sort: MatchFailure, unchecked, is the library exceptions'"'"' subject, which no entry owns; it leaves F-84 for an entry of its own (judgement.md, G2)' \
        --root "$ROOT"
fi
# 5. final-repoint.md: no line of a skill, a test, a tool, PLAN or the review queue; its part for the applier
#    (F-245's pointer) waits, step 7.
python3 $T/ledger.py check --root "$ROOT"
# 7. judgement.md's "For the chunks that follow" (README step 7), with integers, comprises and the pilot landed:
#    F-90's line is done in step 0. F-421's claim 1, now F-92's, is cut from F-421 here where the chunk natives
#    landed first (its new F-421 keeps the sentence until this chunk lands; natives/judgement.md); else natives'
#    applier cuts it. F-245's "(F-276)" waits for the chunk overloading, whose merge of F-245 makes it moot. The
#    pilot's line for this chunk (F-51's claim 2 to F-119 and F-151) is held with its G1, and comprises' (F-151's
#    pointer to F-227) is this chunk's judge's to rule: it stands, F-151 being outside the run. Nothing else owes.
python3 -I - "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
root, start, work = sys.argv[1:4]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
S421 = ("The one library's `CMP` agrees with `<`, and `LEXICO` at `Unordered` follows the specification's table: "
        "a total comparison gives itself, and `EqualTo` gives `Unordered`.")
e421 = entry(now, 'F-421')
took92 = 'tests/LexicoUnorderedWalk.fss' in entry(now, 'F-92')    # F-92 applied, not held
if e421 != entry(then, 'F-421') and e421.count(S421) == 1 and took92:
    cut = e421.replace(' ' + S421, '') if (' ' + S421) in e421 else e421.replace(S421 + ' ', '')
    assert S421 not in cut
    open(f'{work}/f421.md', 'w').write(cut + '\n')
    print("step 7: F-421 (chunk natives landed): its claim 1, now F-92's, is cut by its words")
else:
    print('step 7: F-421 owes nothing now (natives not landed, or F-92 held)')
e245 = entry(now, 'F-245')
if e245 and "the library's known fixes clear 54 (F-276)" in e245 and entry(then, 'F-245') != e245:
    print('step 7: owed: F-245 changed since the start but still cites F-276 for the known fixes, which F-276 no '
          'longer names: cut "(F-276)" there with record.py set (final-repoint.md)')
PY
if [ -f "$WORK/f421.md" ]; then
    python3 $T/record.py set F-421 "$WORK/f421.md" --by "$BY" \
        --note 'its claim 1 (CMP and LEXICO at Unordered) cut, kept here for F-92 until the chunk arrays landed (natives/judgement.md, "For the chunks that follow")' \
        --root "$ROOT"
fi
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/arrays/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/arrays/ explorations/coordinator/overnight-2026-12-04/tests/arrays/'
