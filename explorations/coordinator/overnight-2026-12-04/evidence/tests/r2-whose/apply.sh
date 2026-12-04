#!/usr/bin/env bash
# Apply round 2's chunk "r2-whose" of the re-sort (runs/round2/r2-whose/, run from 6c2502b6a) to the record of the
# tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K
# check's reading (gate.md beside this file): the judge's final.apply (F-62, F-225, F-377, F-391, F-372, F-406, F-75,
# F-277), final-splits/F-375 (F-375 keeps the load check; a new entry takes walk's check of value types), the
# split's two repoints by hand in the review queue (items 517 and 578, final-splits/F-375/repoint.md), and step 7's
# cut of the giver F-379's load-check sentence (chunk integers, landed), which F-375's kept line states. Entries
# named in HOLD keep their lines as on ROOT; with F-375 held, the split, its repoints and F-379's cut are left out.
# The chunk has no final.add and no final.rewrite. No other chunk of round 2 writes an entry of this one, F-379 or
# the two review-queue items (their final files, read at fccd4f961). Tried by K on scratch worktrees of main at
# fccd4f961 and, after r2-integers landed, at 4fa42ffd3; the applier runs it on main.
#
#   usage: [HOLD='F-n ...'] apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry that it writes or splits, F-379, or a review-queue line that it
# edits is not as it stood at the run's start, if the new entry is in FACTS already, or if a pointer of the new
# lines names an entry, a decision or a row gone from ROOT's record: then adjust as A-apply.md, step 2, says. The
# split's files hold one line each (resort.md, "The writer's files"); its provenance is note.txt, passed as --note
# (R07, section 5, item 6). The new entry takes the next number on ROOT (F-431 on K's first scratch, F-432 after r2-integers); the script reads
# it from the split's dry run and writes it into the two review-queue items. It runs no check that needs a commit:
# the applier's chain runs record.py check --base <head before>, ledger.py landing-check <head before> and
# check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-whose
START=6c2502b6a
BY='the re-sort, chunk r2-whose'
WORK=$MAIN/tmp/overnight-12-04/apply-r2-whose.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD="${HOLD-}"   # K holds none (gate.md); a Fable ruling may add any of the nine entries

# 0. The apply file without the held entries, the split's one-line files, and the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
APPLIED = ['F-62', 'F-225', 'F-377', 'F-391', 'F-372', 'F-406', 'F-75', 'F-277']
HOLD = set(os.environ['HOLD'].split())
assert HOLD <= set(APPLIED) | {'F-375'}, HOLD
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
assert sorted(written) == sorted(set(APPLIED) - HOLD), written
assert not re.search(r'^(merge|remove|move) ', apply, re.M), 'the chunk merges, removes or moves no entry'
open(f'{work}/r2-whose.apply', 'w').write(apply + '\n')
# The split's files: one line each; the provenance is note.txt.
split = 'F-375' not in HOLD
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
if split:
    for f in ('kept.md', 'new-1.md'):
        ls = [l for l in open(f'{chunk}/final-splits/F-375/{f}').read().split('\n') if l.strip()]
        assert len(ls) == 1, f'{f}: {len(ls)} lines'
        open(f'{work}/{f}', 'w').write(ls[0] + '\n')
        lines.append(ls[0])
    note = open(f'{chunk}/final-splits/F-375/note.txt').read().strip()
    assert note and '\n' not in note
    open(f'{work}/split.note', 'w').write(note)
    assert not os.path.exists(f'{chunk}/final-splits/F-375/section.txt'), 'the new entry goes to F-375\'s section'
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
led_now = open(f'{root}/explorations/fortress-gap-ledger.md').read()
names = sorted(set(written) | ({'F-375', 'F-379'} if split else set()), key=lambda s: int(s[2:]))
bad = [n for n in names if entry(facts_then, n) != entry(facts_now, n)]
if split and "**Walk's check of value types refuses at load a trait or object" in facts_now:
    bad.append("the split's new entry (already in FACTS)")
GIVER = (" Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, "
         "and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), "
         "and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such "
         "as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697).")
if split and (entry(facts_now, 'F-379') or '').count(GIVER) != 1:
    bad.append("F-379 no longer holds, once, the load-check sentence that step 7 cuts")
RQ = 'explorations/coordinator/review-queue.md'
RQ_WORDS = ['(`b6fb208e23`; F-375)', 'R-997 and R-998; F-375.', 'F-372 to F-377 state what its rungs built']
if split:
    q = open(f'{root}/{RQ}').read()
    bad += [f'{RQ}: "{w}" is not there once' for w in RQ_WORDS if q.count(w) != 1]
cited = {p for l in lines for p in re.findall(r'\b[FP]-\d+\b', l)}
gone = sorted(p for p in cited if entry(facts_now if p[0] == 'F' else pos_now, p) is None)
bad += [f'{p} (cited by a new line, gone from the record: repoint it by the landed chunk\'s judge)' for p in gone]
rcited = {p for l in lines for p in re.findall(r'\bR-(\d+)\b', l)}
bad += [f'R-{p} (cited by a new line, not in the ledger)' for p in sorted(rcited, key=int) if row(led_now, p) is None]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: held {", ".join(sorted(HOLD)) or "none"}; {len(names)} entries as at the start '
      f'({", ".join(names)}); ' + ('the review-queue lines once each; ' if split else '') +
      f'{len(cited)} entry and decision pointers and {len(rcited)} row pointers resolve')
open(f'{work}/split', 'w').write('yes' if split else 'no')
PY

# 1. final.add: none. 2. final.rewrite: none.
# 3. final.apply: the eight entry lines rewritten, less any held entry.
python3 $T/record.py apply "$WORK/r2-whose.apply" --by "$BY" --root "$ROOT"

if [ "$(cat "$WORK/split")" = yes ]; then
# 4. final-splits/F-375: the dry run lists every citation of F-375 as kept (F-252's, F-257's and sources.md:1368's
#    are the load check's; the rest are finished texts); the split repoints nothing by number.
NOTE=$(cat "$WORK/split.note")
python3 $T/record.py split F-375 "$WORK/kept.md" "$WORK/new-1.md" --dry-run --by "$BY" --note "$NOTE" --root "$ROOT" \
    > "$WORK/repoint.txt"
NEW=$(python3 -I - "$WORK/repoint.txt" <<'PY'
import re, sys
text = open(sys.argv[1]).read()
new = re.search(r'^# record\.py split F-375: .*?; (F-\d+) new, from ', text, re.M).group(1)
judged = [l for l in text.split('\n') if l and not l.startswith('#')]
assert judged and all(re.search(r':\d+ keep 375$', l) for l in judged), [l for l in judged if not l.endswith(' keep 375')][:3]
print(new)
PY
)
echo "split: the new entry is $NEW; every citation of F-375 kept"
python3 $T/record.py split F-375 "$WORK/kept.md" "$WORK/new-1.md" --repoint "$WORK/repoint.txt" \
    --by "$BY" --note "$NOTE" --root "$ROOT"
# 5. The split's repoints by hand (final-splits/F-375/repoint.md): items 517 and 578 of the review queue cite F-375
#    for the value check too. final-repoint.md's part for the applier is step 7 below.
python3 -I - "$ROOT" "$NEW" <<'PY'
import sys
root, new = sys.argv[1:3]
f = f'{root}/explorations/coordinator/review-queue.md'
R = [('(`b6fb208e23`; F-375)', f'(`b6fb208e23`; F-375, {new})'),
     ('R-997 and R-998; F-375.', f'R-997 and R-998; F-375, {new}.'),
     ('F-372 to F-377 state what its rungs built', f'F-372 to F-377 and {new} state what its rungs built')]
t = open(f).read()
for old, rep in R:
    assert t.count(old) == 1, old
    t = t.replace(old, rep)
open(f, 'w').write(t)
print(f'review-queue.md: items 517 (twice) and 578 now name {new} beside F-375')
PY
fi
# 6. The check that needs no commit.
python3 $T/ledger.py check --root "$ROOT"
# 7. The judges' lines: F-379's load-check sentence (chunk integers, landed) is cut by its words, now that F-375's
#    kept line states it ("so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule
#    (R-697)"). No live line cites F-379 for that sentence. Every other line of the plan's head is done.
if [ "$(cat "$WORK/split")" = yes ]; then
python3 -I - "$ROOT" "$WORK" <<'PY'
import re, subprocess, sys
root, work = sys.argv[1:3]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(n):
    m = re.search(rf'^- {n} .*$', now, re.M)
    return m.group(0) if m else ''
GIVER = (" Walk's load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, "
         "and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), "
         "and two plain lists whose more specific one returns a type not below the other's, against the Subtype Rule, such "
         "as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697).")
TAKER = 'so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)'
assert TAKER in entry('F-375') and 'so a valid pair at `ZZ64` loads' in entry('F-375'), 'F-375 does not state the claim'
line = entry('F-379')
assert line.count(GIVER) == 1
open(f'{work}/F-379.md', 'w').write(line.replace(GIVER, '') + '\n')
r = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/record.py', 'set', 'F-379', f'{work}/F-379.md',
                    '--by', 'the re-sort, chunk r2-whose, step 7', '--note',
                    'claims 7 and 8 (walk\'s load check over the five number types read as objects; R-1044; R-697 with its '
                    'example) cut: F-375 states them since round 2\'s chunk r2-whose landed (runs/round2/r2-whose/judgement.md, '
                    '"For the chunks that follow"; runs/chunks/integers/judgement.md, "For the chunks that follow")',
                    '--root', root], capture_output=True, text=True)
if r.returncode:
    sys.exit(f'apply.sh, step 7: record.py set F-379 refused:\n{r.stdout}{r.stderr}')
print('step 7: ' + r.stdout.strip())
PY
else
echo "step 7: F-379 keeps its load-check sentence, F-375 being held"
fi
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-whose/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/review-queue.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-whose/ explorations/coordinator/overnight-2026-12-04/tests/r2-whose/'
