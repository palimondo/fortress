#!/usr/bin/env bash
# Apply the re-sort's chunk "comprises" (night of 2026-12-04, its run from 832988d7c) to the record of the
# tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 6), with the
# K check's reading (gate.md beside this file): every block of the judge's files applies; nothing is held.
# F-94 keeps only its claim 3 (the memo on the trait table) for the chunk export, which writes it into
# F-65; the givers outside the chunk (F-76, F-281, F-406, F-421) and the receiver F-65 are not written here.
# Tried by K on a scratch worktree of main at 835caab15; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it
# stood at the run's start commit 832988d7c, or if a pointer of the new lines names an entry that is gone
# from ROOT's FACTS (a chunk landed since retired it): then adjust the judge's files to main as A-apply.md,
# step 2, and the README's step 0 say. It warns, and goes on, where a giver or the receiver changed since.
# It runs no check that needs a commit: the applier's chain then runs record.py check --base <head before>,
# ledger.py landing-check <head before> and check-index.sh. Step 7 of the README (the judges' lines "For
# the chunks that follow") is the applier's: with no other chunk landed, every line of this chunk waits.
# If the chunk export has landed before this one, retire F-94 after this script, by the judgement's line.
# It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/comprises
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-comprises.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# The repoints of final-repoint.md, by their words (their line numbers may move); each must occur once.
cat > "$WORK/repoints.tsv" <<'TSV'
explorations/coordinator/PLAN.md	(`Library/FortressLibrary.fsi:444`; F-121; review-queue item 284)	(`Library/FortressLibrary.fsi:444`; F-62; review-queue item 284)
explorations/coordinator/review-queue.md	(`e15da7608`: R-831, notes on R-804 and R-487, F-121)	(`e15da7608`: R-831, notes on R-804 and R-487, F-62)
explorations/coordinator/review-queue.md	R-487, R-804 and R-831; F-121	R-487, R-804 and R-831; F-62
.claude/skills/fortress-repo/references/sources.md	F-92, F-145, F-147, F-175, F-225, F-255;	F-92, F-145, F-147, F-171, F-225, F-255;
TSV

# 0. The guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK/repoints.tsv" <<'PY'
import re, subprocess, sys
chunk, root, start, rp = sys.argv[1:5]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
apply = open(f'{chunk}/final.apply').read()
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) \
      | {a for pair in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pair}
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
for line in open(rp):
    f, old, new = line.rstrip('\n').split('\t')
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old}" in {f}')
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds.
merged = {m for m in re.findall(r'^merge (F-\d+) into', apply, re.M)}
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index(' ', 2):])}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
warn = [n for n in ('F-65', 'F-76', 'F-281', 'F-406', 'F-421') if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print('apply.sh: warning: changed since ' + start + ', check the claims copied from them (gate.md, "For the applier"): ' + ', '.join(warn))
print(f'guard: {len(names)} entries, {len(rows)} rows and 4 repoints as at {start}; {len(cited)} pointers resolve')
PY

# 1. final.add: the five new rows, each in its section; their labels R-?1 to R-?5 replaced by their numbers.
python3 -I - "$CHUNK" "$ROOT" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, work = sys.argv[1:4]
section, label, nums = None, None, {}
for line in open(f'{chunk}/final.add'):
    line = line.rstrip('\n')
    if line.startswith('## '):
        section = line[3:]
    elif re.match(r'<!-- R-\?\d+ -->', line):
        label = re.search(r'R-\?\d+', line).group(0)
    elif line.startswith('| ? |'):
        f = f'{work}/{label[3:]}.row'
        open(f, 'w').write(line + '\n')
        r = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/ledger.py', 'add', f, '--section', section,
                            '--root', root], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f'apply.sh: ledger.py add refused {label}:\n{r.stdout}{r.stderr}')
        nums[label] = re.search(r'^row (\d+), in ', r.stdout, re.M).group(1)
        print(r.stdout.strip().splitlines()[0], f'({label})')
assert len(nums) == 5, nums
text = open(f'{chunk}/final.apply').read()
text = re.sub(r'R-\?(\d+)\b', lambda m: 'R-' + nums['R-?' + m.group(1)], text)
assert 'R-?' not in text
open(f'{work}/comprises.apply', 'w').write(text)
PY

# 2. final.rewrite: R-406, R-407, R-470, R-682 and R-1173, each with its entry numbers cut.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply, its labels numbered: 23 lines (F-94's with its claim 3 alone) and three merges,
#    F-121 into F-62, F-244 into F-250 and F-175 into F-171.
python3 $T/record.py apply "$WORK/comprises.apply" --by 'the re-sort, chunk comprises' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md, its live files, in place; its part for the applier waits (step 7).
python3 -I - "$ROOT" "$WORK/repoints.tsv" <<'PY'
import sys
root, rp = sys.argv[1:3]
texts = {}
for line in open(rp):
    f, old, new = line.rstrip('\n').split('\t')
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    assert t.count(old) == 1, (f, old)
    texts[f] = t.replace(old, new)
for f, t in texts.items():
    open(f'{root}/{f}', 'w').write(t)
print(f'written: 4 repoints in {len(texts)} files')
PY
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/comprises/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/comprises/ explorations/coordinator/overnight-2026-12-04/tests/comprises/'
