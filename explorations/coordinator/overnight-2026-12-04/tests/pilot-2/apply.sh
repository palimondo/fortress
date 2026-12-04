#!/usr/bin/env bash
# Apply the re-sort pilot's second run, chunk "inference" (runs/pilot-2/inference/, run from 832988d7c), to the
# record of the tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort"), with the K
# check's verdict (gate.md beside this file): the judge's final.rewrite, final-splits/F-144 and final-repoint.md
# as written, and its final.apply without F-60's line, which K holds (gate 5: its added example states a
# conversion that its source measured on the compiled path only). The applier holds F-141 as well, by R07's ruling
# (judge/R07-pilot-2.md, gate 1: its new end drops R-589's "the curator's to decide"), its old line staying. The judge's holds keep their old lines, as
# final.apply, final.rewrite and final-repoint.md already leave them out: F-51, F-55, F-73, F-78, F-137 with
# R-510 and sources.md:795 (G1), F-85 and F-285 (G4), F-271, and the rows R-717 and R-1008. The claims bound for
# the chunks export (F-365's memo sentence; F-73's ranking, held) and comprises (F-243's one line) stay in their
# givers, as final.apply writes them. Tried by K on a scratch worktree of main at 58a8739b9; the applier runs it
# on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood at
# the run's start commit 832988d7c: then adjust it to main as A-apply.md, step 2, says. The split of F-144 takes
# the first line of kept.md and new-1.md (record.py split takes one line; the second is their provenance, passed
# as --note), and gives F-85's pointer to F-144 the new entry's number, as the split's repoint.md says; every
# other citation of F-144 keeps it. It prints, last, each line of judgement.md's "For the chunks that follow"
# whose other chunk has landed by then (step 7 of the README), for the applier to act on. It runs no check that
# needs a commit: the applier's chain runs record.py check --base <head before>, ledger.py landing-check
# <head before> and check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/pilot-2/inference
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-pilot-2.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
BY='the re-sort, chunk inference'

# 0. The apply file without K's hold, the split's one-line files, and the guard, before anything is written:
#    each entry that the apply or the split writes, merges, removes or repoints, each row of final.rewrite, and
#    each repointed line once, as at the start commit.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
HOLD = {'F-60', 'F-141'}             # K's hold F-60 (gate.md) and R07's F-141 (judge/R07-pilot-2.md, gate 1), the applier's adjustment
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
assert not [h for h in HOLD if re.search(rf'^(- {h} |merge {h} |remove {h}$)', apply, re.M)], 'a held entry is still written'
for g in ('F-51', 'F-55', 'F-73', 'F-78', 'F-137', 'F-85', 'F-285', 'F-271'):
    assert not re.search(rf'^(- {g} |merge {g} |remove {g}$)', apply, re.M), f'the judge held {g}, final.apply writes it'
open(f'{work}/pilot-2.apply', 'w').write(apply + '\n')
# The split's files: the entry line alone, and the provenance notes for --note.
notes = []
for f in ('kept.md', 'new-1.md'):
    lines = [l for l in open(f'{chunk}/final-splits/F-144/{f}').read().split('\n') if l.strip()]
    assert len(lines) == 2 and lines[1].startswith('  by: '), f
    open(f'{work}/{f}', 'w').write(lines[0] + '\n')
    notes.append(lines[1].split('note: ', 1)[1])
open(f'{work}/split.note', 'w').write(notes[0] + '; the new entry: ' + notes[1])
section = open(f'{chunk}/final-splits/F-144/section.txt').read().strip()
open(f'{work}/split.section', 'w').write(section)
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^(?:merge|remove) (F-\d+)', apply, re.M)) \
      | set(re.findall(r'^merge F-\d+ into (F-\d+)', apply, re.M)) \
      | {'F-253',                 # its pointer to F-248 moves to F-242 by the merge
         'F-144', 'F-85'}          # the split, and F-85's pointer to F-144, which the split gives the new entry
bad = [n for n in sorted(names, key=lambda s: int(s[2:])) if entry(facts_then, n) != entry(facts_now, n)]
if 'and their `simpleJoin` and every `lift` take `R`.**' in facts_now:
    bad.append("the split's new entry (already in FACTS)")
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
R = [('.claude/skills/fortress-repo/references/sources.md', 'the `Any` method removed, F-248 (flags'),
     ('explorations/coordinator/tools/orientation/regression/key.md', 'P-48, F-141, F-143, F-78, F-56, R-510'),
     ('explorations/coordinator/review-queue.md', '**255, Does F-248 take'),
     ('explorations/coordinator/review-queue.md', '(`2b1cd8e63`; F-243, F-250)'),
     ('explorations/coordinator/FACTS.md', 'F-144 how the reductions without an identity are typed at their element type (R-628)')]
bad += [f'{f}: "{w}"' for f, w in R if open(f'{root}/{f}').read().count(w) != 1]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + ', '.join(bad))
print(f'guard: {len(names)} entries and {len(rows)} rows as at {start}; {len(R)} repointed lines once each; '
      f'held: {", ".join(sorted(HOLD))}; the split\'s new entry goes to "{section}"')
PY

# 1. final.add: none (the chunk adds no row).
# 2. final.rewrite: the six rows R-592, R-825, R-589, R-1175, R-663, R-716, each its entry numbers cut.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply without F-60: 16 entry lines, F-56 merged into F-87, F-220 into F-228, F-248 into F-242
#    (F-253's pointer moves with it), F-300 removed.
python3 $T/record.py apply "$WORK/pilot-2.apply" --by "$BY" --root "$ROOT"
# 4. final-splits/F-144: the dry run lists every citation of F-144 as kept; F-85's line, found by its words,
#    takes the new entry's number; then the split itself.
NOTE=$(cat "$WORK/split.note"); SECTION=$(cat "$WORK/split.section")
python3 $T/record.py split F-144 "$WORK/kept.md" "$WORK/new-1.md" --section "$SECTION" --dry-run \
    --by "$BY" --note "$NOTE" --root "$ROOT" > "$WORK/repoint.txt"
python3 -I - "$WORK/repoint.txt" "$ROOT" <<'PY'
import re, sys
path, root = sys.argv[1:3]
text = open(path).read()
new = re.search(r'^# record\.py split F-144: .*?; (F-\d+) new, from ', text, re.M).group(1)
facts = open(f'{root}/explorations/coordinator/FACTS.md').read().split('\n')
out, done = [], 0
for l in text.split('\n'):
    m = re.match(r'(explorations/coordinator/FACTS\.md):(\d+) keep 144$', l)
    if m and facts[int(m.group(2)) - 1].startswith('- F-85 ') \
          and 'F-144 how the reductions without an identity are typed' in facts[int(m.group(2)) - 1]:
        l = f'{m.group(1)}:{m.group(2)} {new[2:]}'; done += 1
    out.append(l)
assert done == 1, f"F-85's pointer to F-144 found {done} times in the dry run"
open(path, 'w').write('\n'.join(out))
kept = sum(1 for l in out if re.search(r' keep 144$', l))
print(f'split repoint file: F-85 -> {new}; {kept} citations of F-144 kept')
PY
python3 $T/record.py split F-144 "$WORK/kept.md" "$WORK/new-1.md" --section "$SECTION" --repoint "$WORK/repoint.txt" \
    --by "$BY" --note "$NOTE" --root "$ROOT"
# 5. final-repoint.md, in place, by their words.
python3 -I - "$ROOT" <<'PY'
import sys
root = sys.argv[1]
R = [('.claude/skills/fortress-repo/references/sources.md', 'the `Any` method removed, F-248 (flags', 'the `Any` method removed, F-242 (flags'),
     ('explorations/coordinator/tools/orientation/regression/key.md', 'P-48, F-141, F-143, F-78, F-56, R-510', 'P-48, F-141, F-143, F-78, F-87, R-510'),
     ('explorations/coordinator/review-queue.md', '**255, Does F-248 take', '**255, Does F-242 take'),
     ('explorations/coordinator/review-queue.md', '(`2b1cd8e63`; F-243, F-250)', '(`2b1cd8e63`; F-59, F-250)')]
texts = {}
for f, old, new in R:
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    assert t.count(old) == 1, (f, old)
    texts[f] = t.replace(old, new)
for f, t in texts.items():
    open(f'{root}/{f}', 'w').write(t)
print(f'written: {len(R)} repoints in {len(texts)} files')
PY
python3 $T/ledger.py check --root "$ROOT"
# 7. judgement.md's "For the chunks that follow": none can be acted on until the other chunk lands. Report each
#    whose other chunk has landed by now, read in the record (the receiver's or the giver's line changed since
#    the start commit), for the applier to act on as the README's step 7 says.
python3 -I - "$ROOT" "$START" <<'PY'
import re, subprocess, sys
root, start = sys.argv[1:3]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
owed = []
for other, chunk, what in [
    ('F-65', 'export', 'cut from F-365 its sentence "The memo of normalized arrow types keys an arrow type by its static '
                       'parameters too, ..." (judgement.md gives it whole), and repoint each line that cites F-365 for it to F-65'),
    ('F-408', 'export', "cut from F-73 (held, its old line) the ranking of coerced declarations and the refusal of their tie, "
                        "with XXXInferAmbiguousCoercion, F-408's now"),
    ('F-342', 'numerals', "cut from F-73 (held, its old line) the reading of a numeral where tied declarations differ only at "
                          "numerals (P-173), F-342's now; repoint review-queue item 209's \"Home: ... F-73\" and sources.md's "
                          "\"folded in: F-57, F-73, ...\" to F-342 for it"),
    ('F-251', 'comprises', "retire F-243 as merged into F-242 (its one line is F-251's R-799 claim); repoint review-queue item 188: "
                           "cut F-243 from \"F-243 and F-251\" (two lines) and cite F-251 for \"FACTS F-243\"; and in F-250 cite F-59, "
                           "not F-85, for the casts at the identities' fallbacks"),
    ('F-131', 'integers', "cut from F-131 its sentence \"Under walk `SUM <|1, 2, 3|>`, with no static argument, is 6, ... dies (R-436)\", "
                          "which F-59 now states, and repoint each line that cites F-131 for it to F-59")]:
    if entry(now, other) != entry(then, other):
        owed.append(f'{other} changed since {start} (chunk {chunk} landed?): {what}')
print('step 7: ' + ('nothing owed yet' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/pilot-2/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/pilot-2/inference/ explorations/coordinator/overnight-2026-12-04/tests/pilot-2/'
