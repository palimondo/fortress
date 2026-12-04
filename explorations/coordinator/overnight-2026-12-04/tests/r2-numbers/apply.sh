#!/usr/bin/env bash
# Apply round 2's chunk "r2-numbers" of the FACTS re-sort (runs/round2/r2-numbers/, run from 6c2502b6a) to the
# record of the tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7),
# with the K check's reading (gate.md beside this file): the judge's final.apply (F-79, F-342, F-345, F-67, F-140,
# F-268, F-322, F-332, each rewritten in place), the split of F-315 (final-splits/F-315/: F-315 keeps its `forbid`
# clause, a new entry takes the `test` and `override` modifiers) and final-repoint.md (five lines of
# .claude/skills/fortress-repo/references/sources.md), without the entries named in HOLD. The chunk has no
# final.rewrite and no final.add: it writes no row. Step 7: no line of a judge is owed at this apply (gate.md,
# gate 7).
# Tried by K on a scratch worktree of main at 5549ddbcd, and again at a86a51944, after r2-tree landed; the applier
# runs it on main.
#
#   usage: [HOLD='F-n ...'] apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# The groups land whole, so a hold is refused where it would leave a moved claim in no entry: F-342 held needs
# F-79 held (F-79's claim 4 is in F-342's new line only); F-67 held needs F-342 and F-140 held (F-342's claim 6 is
# in F-67's new line only, and F-140's new line cites F-67 for it); F-268 and F-315 (the split) are held together.
# The sources.md repoints go with their group. K holds nothing; a Fable ruling may set HOLD.
#
# It stops before writing anything if an entry that it writes or splits is not as it stood at the run's start, if
# a repointed line of sources.md is not there once by its words, if F-20, F-48 or F-129 no longer holds the claim
# that a new line points to it for, if the split's new entry is already in FACTS, or if a pointer of the new lines
# names an entry, a decision or a row gone from ROOT's record: then adjust as A-apply.md, step 2, says. It runs no
# check that needs a commit: the applier's chain runs record.py check --base <head before>, ledger.py
# landing-check <head before> and check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/round2/r2-numbers
START=6c2502b6a
BY='the re-sort, chunk r2-numbers'
WORK=$MAIN/tmp/overnight-12-04/apply-r2-numbers.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD="${HOLD-}"

# 0. The apply file without the held entries, the split's one-line files, and the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import json, os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
ENTRIES = ['F-79', 'F-342', 'F-345', 'F-67', 'F-140', 'F-268', 'F-322', 'F-332']
HOLD = set(os.environ['HOLD'].split())
assert HOLD <= set(ENTRIES) | {'F-315'}, f'HOLD names an entry outside the chunk: {sorted(HOLD)}'
if 'F-268' in HOLD or 'F-315' in HOLD:
    HOLD |= {'F-268', 'F-315'}          # G5 lands whole: F-315's claim 6 goes to F-268
NEEDS = {'F-342': ['F-79'],             # F-79's claim 4 stands only in F-342's new line
         'F-67': ['F-342', 'F-140']}    # F-342's claim 6 stands only in F-67's new line; F-140 cites F-67 for it
bad = [f'{a} held needs {b} held' for a, bs in NEEDS.items() if a in HOLD for b in bs if b not in HOLD]
if bad:
    sys.exit('apply.sh: ' + '; '.join(bad))
open(f'{work}/hold', 'w').write(' '.join(sorted(HOLD)))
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
    if m:
        skip = m.group(1) in HOLD
    elif l.startswith('<!--') or re.match(r'(merge|remove|move|note) ', l):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
written = re.findall(r'^- (F-\d+) ', apply, re.M)
assert sorted(written) == sorted(set(ENTRIES) - HOLD), written
assert not re.search(r'^(merge|remove|move) ', apply, re.M), 'the chunk merges, removes or moves no entry'
open(f'{work}/r2-numbers.apply', 'w').write(apply)
# The split's files: the entry line alone (the first line of each file), and its note for --note.
split = 'F-315' not in HOLD
if split:
    d = f'{chunk}/final-splits/F-315'
    for f in ('kept.md', 'new-1.md'):
        lines = [l for l in open(f'{d}/{f}').read().split('\n') if l.strip()]
        open(f'{work}/{f}', 'w').write(lines[0] + '\n')
    note = open(f'{d}/note.txt').read().strip()
    assert note and '\n' not in note
    open(f'{work}/split.note', 'w').write(note)
    assert not os.path.exists(f'{d}/section.txt'), 'the new entry stays in F-315\'s section'
# The guard.
facts_then = at('explorations/coordinator/FACTS.md')
facts_now = open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
led_now = open(f'{root}/explorations/fortress-gap-ledger.md').read()
check = [n for n in ENTRIES + ['F-315'] if n not in HOLD]
bad = [n for n in check if entry(facts_then, n) is None or entry(facts_then, n) != entry(facts_now, n)]
# The receivers that already hold what the new lines point to them for.
HELD_BY = {'F-20': ['a `ZZ64` above', '(R-527)', '(R-387)'],      # F-140's claims 4, 8 and 11
           'F-129': ['java.lang.Error', 'R-962'],                    # the read of a large size, compiled
           'F-48': ['(R-406)']}                                      # F-67's bool exclusion, its example
for n, words in HELD_BY.items():
    e = entry(facts_now, n) or ''
    bad += [f'{n} no longer holds "{w}"' for w in words if w not in e]
# The repointed lines of sources.md, each once by its words.
SRC = '.claude/skills/fortress-repo/references/sources.md'
src = open(f'{root}/{SRC}').read()
R = []
if split:
    R += [("`test` among the admitted modifiers, F-315, `CodeGen.java:2947-2949`; `override` still refused, R-650; "
           "a generic trait extended at `Any`, and not at `Bottom`, `Self` or an abbreviated type, F-315;", None),
          ("`rung-codegen-walls/REPORT.md:13`, F-315; the crash at a tuple that holds `Any`, F-268, R-889;",
           "`rung-codegen-walls/REPORT.md:13`, F-315, F-268; the crash at a tuple that holds `Any`, F-268, R-889;")]
if 'F-342' not in HOLD:   # with it F-67, by NEEDS
    R += [('is a `ZZ32`". P-173, P-40; F-342.', 'is a `ZZ32`". P-173, P-40; F-67.'),
          ('reads its four numbers as `ZZ`. P-173, P-174, P-40; F-342.', 'reads its four numbers as `ZZ`. P-173, P-174, P-40; F-67, F-342.'),
          ('in place of "that is a size". P-173, P-40; F-342 (`scala_src', 'in place of "that is a size". P-173, P-40; F-67, F-342 (`scala_src')]
for old, new in R:
    if src.count(old) != 1:
        bad.append(f'{SRC}: found {src.count(old)} times: {old[:70]}')
open(f'{work}/repoints', 'w').write(json.dumps(R))
if split:
    title = re.match(r'- \*\*(.+?)\*\*', open(f'{work}/new-1.md').read()).group(1)
    if f'**{title}**' in facts_now:
        bad.append("the split's new entry (already in FACTS)")
# Every pointer of the new lines resolves in ROOT's record.
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
if split:
    lines += [open(f'{work}/{f}').read().strip() for f in ('kept.md', 'new-1.md')]
cited = {p for l in lines for p in re.findall(r'\b[FP]-\d+\b', l)}
gone = sorted(p for p in cited if entry(facts_now if p[0] == 'F' else pos_now, p) is None)
bad += [f'{p} (cited by a new line, gone from the record: repoint it by the landed chunk\'s judge)' for p in gone]
rcited = {p for l in lines for p in re.findall(r'\bR-(\d+)\b', l)}
bad += [f'R-{p} (cited by a new line, not in the ledger)' for p in sorted(rcited, key=int) if row(led_now, p) is None]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: held {", ".join(sorted(HOLD)) or "none"}; {len(check)} entries as at {start}; F-20, F-129, F-48 hold '
      f'their claims; {len(R)} sources.md lines found once; {len(cited)} entry and decision pointers and '
      f'{len(rcited)} row pointers resolve')
PY
HOLD=$(cat "$WORK/hold")

# 1. final.add: none. 2. final.rewrite: none.
# 3. final.apply: the entry lines, each with its own provenance line, less any held entry.
python3 $T/record.py apply "$WORK/r2-numbers.apply" --by "$BY" --root "$ROOT"
# 4. final-splits/F-315: the dry run lists every citation of F-315 as kept; sources.md's line that cites it for
#    the `test` modifier, found by its words, takes the new entry's number; then the split itself.
if [[ " $HOLD " != *" F-315 "* ]]; then
  NOTE=$(cat "$WORK/split.note")
  python3 $T/record.py split F-315 "$WORK/kept.md" "$WORK/new-1.md" --dry-run \
      --by "$BY" --note "$NOTE" --root "$ROOT" > "$WORK/repoint.txt"
  python3 -I - "$WORK/repoint.txt" "$ROOT" <<'PY'
import re, sys
path, root = sys.argv[1:3]
text = open(path).read()
new = re.search(r'^# record\.py split F-315: .*?; (F-\d+) new, from ', text, re.M).group(1)
out, done = [], 0
for l in text.split('\n'):
    m = re.match(r'(\.claude/skills/fortress-repo/references/sources\.md):(\d+) keep 315$', l)
    if m:
        cited = open(f'{root}/{m.group(1)}').read().split('\n')[int(m.group(2)) - 1]
        if '`test` among the admitted modifiers, F-315' in cited:
            l = f'{m.group(1)}:{m.group(2)} {new[2:]}'; done += 1
    out.append(l)
assert done == 1, f"sources.md's line for the `test` modifier found {done} times in the dry run"
open(path, 'w').write('\n'.join(out))
kept = sum(1 for l in out if re.search(r' keep 315$', l))
print(f'split repoint file: sources.md (the `test` modifier) -> {new}; {kept} citations of F-315 kept')
open(path + '.new', 'w').write(new)
PY
  python3 $T/record.py split F-315 "$WORK/kept.md" "$WORK/new-1.md" --repoint "$WORK/repoint.txt" \
      --by "$BY" --note "$NOTE" --root "$ROOT"
fi
# 5. final-repoint.md, in place, by their words. The split repointed sources.md's whole line for the `test`
#    modifier, so the line's second pointer, for the refusal at `Bottom`, `Self` or an abbreviated type, goes back
#    to F-268 here; `:1023` cites F-268 beside F-315; `:1205`, `:1247` and `:1259` cite F-67 for a size read as a
#    value.
python3 -I - "$ROOT" "$WORK" <<'PY'
import json, sys
root, work = sys.argv[1:3]
SRC = '.claude/skills/fortress-repo/references/sources.md'
R = json.load(open(f'{work}/repoints'))
t = open(f'{root}/{SRC}').read()
n = 0
for old, new in R:
    if new is None:   # the split's line: its second pointer, now the new entry's number, goes to F-268
        num = open(f'{work}/repoint.txt.new').read().strip()
        old = old.replace('F-315', num)
        new = old.replace(f'an abbreviated type, {num};', 'an abbreviated type, F-268;')
        assert new != old
    assert t.count(old) == 1, (SRC, old)
    t = t.replace(old, new); n += 1
open(f'{root}/{SRC}', 'w').write(t)
print(f'written: {n} repoints in {SRC}')
PY
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
python3 -I - "$ROOT" "$WORK" <<'PY'
import re, sys
root, work = sys.argv[1:3]
facts = open(f'{root}/explorations/coordinator/FACTS.md').read()
n = 0
for l in open(f'{work}/r2-numbers.apply').read().split('\n'):
    if l.startswith('- F-'):
        k = l.split(' ')[1]
        m = re.search(rf'^- {k} .*$', facts, re.M)
        assert m and m.group(0) == l, f'{k} does not stand as final.apply writes it'
        n += 1
print(f'apply.sh: {n} entries stand as final.apply writes them')
PY
# 7. The judges' lines: none owed at this apply. Every chunk of round 1 has landed, the chunk keeps no claim for a
#    receiver, and its two crossings (F-79's claim 4 to F-342, F-342's claim 6 to F-67) land inside it. For the
#    next pass, not this apply: F-20 and F-129 say "contested (R-962)" without F-140's "not decided by the curator"
#    (judgement.md, "For the chunks that follow").
echo "step 7: none owed"
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/r2-numbers/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/round2/r2-numbers/ explorations/coordinator/overnight-2026-12-04/tests/r2-numbers/'
