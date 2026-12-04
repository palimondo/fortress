#!/usr/bin/env bash
# Apply the re-sort's chunk "integers" (runs/chunks/integers/, run from 832988d7c) to the record of the tree
# ROOT, as the clarity workflow's README says ("After a chunk of the re-sort"), with the K check's verdict
# (gate.md beside this file): the judge's final.add, final.rewrite and final-repoint.md as written, and its
# final.apply without F-305's line, which K holds (gate 5: its overflow region drops the fold of `k`); the
# judge's held group (F-124, F-125, F-132, F-261, F-263, F-331, F-172) keeps its old lines, as final.apply
# already leaves it out; the claims bound for the chunks inference (F-131's SUM sentence) and overloading
# (F-403's AplCore sentences, F-379's load-check sentence) stay in their givers, as final.apply already
# writes them. Tried by K on a scratch worktree of main at 835caab15; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood
# at the run's start commit 832988d7c: then adjust it to main as A-apply.md, step 2, says. It prints, last,
# each line of judgement.md's "For the chunks that follow" whose other chunk has landed by then (step 7 of
# the README), for the applier to act on. It runs no check that needs a commit: the applier's chain runs
# record.py check --base <head before>, ledger.py landing-check <head before> and check-index.sh after it.
# It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/integers
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-integers.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# 0. The apply file without the held entries; then the guard, before anything is written: each entry that
#    it writes or merges, each row of final.rewrite, the new row not yet added, each repointed line once.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
HOLD = {'F-305'}                      # K's hold (gate.md); a Fable ruling on the chunk overrides it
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
assert not [h for h in HOLD if re.search(rf'^(- {h} |merge {h} )', apply, re.M)], 'a held entry is still written'
open(f'{work}/held.apply', 'w').write(apply)
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^merge (F-\d+) into', apply, re.M)) \
      | set(re.findall(r'^merge F-\d+ into (F-\d+)', apply, re.M))
bad = [n for n in sorted(names, key=lambda s: int(s[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
if 'describes `OR`, "returns false if both arguments are false' in led_now:
    bad.append('the new row of final.add (already in the ledger)')
R = [('explorations/coordinator/PLAN.md', 'F-352, F-353, F-355, F-356, F-358, F-359, F-361)'),
     ('explorations/coordinator/review-queue.md', 'R-1003; F-379, F-361;')]
bad += [f'{f}: "{w}"' for f, w in R if open(f'{root}/{f}').read().count(w) != 1]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + ', '.join(bad))
# The new row's line and its section, from final.add.
add = open(f'{chunk}/final.add').read()
sec = re.search(r'^## (.+)$', add, re.M).group(1).strip()
line = [l for l in add.splitlines() if l.startswith('| ? |')]
assert len(line) == 1 and '<!-- R-?1 -->' in add, 'final.add: one row, labelled R-?1'
open(f'{work}/row-1.md', 'w').write(line[0] + '\n')
open(f'{work}/row-1.section', 'w').write(sec)
print(f'guard: {len(names)} entries and {len(rows)} rows as at {start}; 2 repoint lines once; one row to add in "{sec}"')
PY

# 1. final.add: the one new row; its label R-?1 becomes its number in the apply file (F-411's line).
OUT=$(python3 $T/ledger.py add "$WORK/row-1.md" --section "$(cat "$WORK/row-1.section")" --root "$ROOT")
echo "$OUT"
N=$(printf '%s\n' "$OUT" | grep -o 'row [0-9]\+' | head -1 | grep -o '[0-9]\+')
[ -n "$N" ] || { echo "apply.sh: no row number in ledger.py add's output" >&2; exit 1; }
if grep -q 'R-?1' "$CHUNK/final.rewrite" "$CHUNK/final-repoint.md"; then echo "apply.sh: R-?1 outside final.apply" >&2; exit 1; fi
sed "s/R-?1\b/R-$N/g" "$WORK/held.apply" > "$WORK/integers.apply"
if grep -q 'R-?1' "$WORK/integers.apply" || ! grep -q "(R-$N)" "$WORK/integers.apply"; then
    echo "apply.sh: the label R-?1 not replaced by R-$N" >&2; exit 1; fi
# 2. final.rewrite: the five rows R-1083, R-501, R-700, R-1115, R-908.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply without F-305: 16 entry lines, F-359 merged into F-388, F-361 merged into F-379.
python3 $T/record.py apply "$WORK/integers.apply" --by 'the re-sort, chunk integers' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md, in place, by their words.
python3 -I - "$ROOT" <<'PY'
import sys
root = sys.argv[1]
R = [('explorations/coordinator/PLAN.md', 'F-352, F-353, F-355, F-356, F-358, F-359, F-361)',
      'F-352, F-353, F-355, F-356, F-358, F-388, F-379)'),
     ('explorations/coordinator/review-queue.md', 'R-1003; F-379, F-361;', 'R-1003; F-379;')]
for f, old, new in R:
    t = open(f'{root}/{f}').read()
    assert t.count(old) == 1, (f, old)
    open(f'{root}/{f}', 'w').write(t.replace(old, new))
print(f'written: {len(R)} repoints in {len(R)} files')
PY
python3 $T/ledger.py check --root "$ROOT"
# 7. judgement.md's "For the chunks that follow": none can be acted on until the other chunk lands. Report
#    each whose other chunk has landed by now, read in the record (a receiver holding the claim, or the
#    giver's line changed since the start commit), for the applier to act on as the README's step 7 says.
python3 -I - "$ROOT" "$START" <<'PY'
import re, subprocess, sys
root, start = sys.argv[1:3]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
def elsewhere(words, giver):
    return [m.group(1) for m in re.finditer(r'^- (F-\d+) .*$', now, re.M) if m.group(1) != giver and words in m.group(0)]
owed = []
for words, giver, chunk in [('SUM <|1, 2, 3|>', 'F-131', 'inference'), ('AplCore', 'F-403', 'overloading'),
                            ('f(x: Number): ZZ32', 'F-379', 'overloading')]:
    if elsewhere(words, giver):
        owed.append(f'{giver}: the claim "{words}" now stands in {", ".join(elsewhere(words, giver))} (chunk {chunk}): '
                    f'cut it from {giver} by the words judgement.md gives, and repoint its citers')
for giver, chunk, what in [('F-90', 'arrays', "claim 8 (QQ's ceiling and truncate at +inf, -inf and 0/0), removed: P-54 and R-795 hold it"),
                           ('F-366', 'numerals', "claim 7 (Equality's =/=), which F-280 states")]:
    if entry(now, giver) != entry(then, giver):
        owed.append(f'{giver} changed since {start} (chunk {chunk} landed?): cut its {what}, as judgement.md says')
print('step 7: ' + ('nothing owed yet' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/integers/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/integers/ explorations/coordinator/overnight-2026-12-04/tests/integers/'
