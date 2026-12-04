#!/usr/bin/env bash
# Apply the re-sort's chunk "numerals" (runs/chunks/numerals/, run from 832988d7c) to the record of the tree
# ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K
# check's verdict (gate.md beside this file): the judge's final-repoint.md as written, its final.rewrite
# without the rows in HOLD_ROWS and its final.apply without the entries in HOLD (gate.md, "The holds"); the
# judge's held group G1 (F-79, F-342) keeps its old lines, as final.apply already leaves it out, and with it
# F-342's claim 6 bound for chunk sizes. The claims bound for chunks not landed stay in their givers: F-259's
# two `||` sentences (arrays). Step 7, by the judges' lines "For the chunks that follow", for the chunks
# landed before this one: integers (F-366's claim 7, `Equality`'s own `=/=`, cut: F-280 states it; review-
# queue item 470 names F-280 beside F-366) and the pilot, chunk inference (F-73's claim 5, the tied numeral,
# cut: F-366 states it; item 209 and sources.md's three lines that cite F-73 for it cite F-366;
# `compiler_tests/InferNumeralTie`, which gates it, joins F-366's tests). Comprises owes nothing here.
# A Fable ruling that lifts a hold of K's empties it from HOLD or HOLD_ROWS. Tried by K on scratch worktrees of
# main, the last at 84ced7dff (integers, comprises and the pilot landed); the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it
# stood at the run's start commit 832988d7c, if a pointer of the new lines names an entry gone from ROOT's
# FACTS, or if a step-7 line does not find its words (F-280 holding `=/=`, F-73 its sentence, each citing
# line once): then adjust the judge's files to main as the README's step 0 says. It prints, last, the lines
# of judgement.md's "For the chunks that follow" whose other chunk has landed by then beyond those it acts
# on. It runs no check that needs a commit: the applier's chain runs record.py check --base <head before>,
# ledger.py landing-check <head before> and check-index.sh after it. It commits nothing; the paths to commit
# are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/numerals
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-numerals.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD='F-345'    # K's holds, space-separated (gate.md); F-79 and F-342 (the judge's G1) are not in final.apply
export HOLD_ROWS='327' # K's held rows (gate.md): final.rewrite's R-327, its compiled sentence against F-366 and F-342

# The repoints of final-repoint.md, by their words (their line numbers may move); each must occur once,
# at the start commit and in ROOT.
cat > "$WORK/repoints.tsv" <<'TSV'
.claude/skills/fortress-repo/references/sources.md	R-962 (F-74, F-140)	R-962 (F-140)
.claude/skills/fortress-repo/references/sources.md	'Type mismatch binding' at a top-level binding. F-341, F-57; P-173; R-967	'Type mismatch binding' at a top-level binding. F-341; P-173; R-967
explorations/coordinator/tools/orientation/regression/key.md	as the checker does (F-341, F-57;	as the checker does (F-341, F-342;
explorations/coordinator/tools/orientation/regression/key.md	coercion generic over the four numbers (F-79, F-57;	coercion generic over the four numbers (F-79, F-342;
explorations/coordinator/tools/orientation/regression/key.md	**Evidence.** P-173, P-174, P-37, F-341, F-342, F-79, F-57, P-76;	**Evidence.** P-173, P-174, P-37, F-341, F-342, F-79, P-76;
explorations/coordinator/tools/orientation/regression/key.md	is refused (P-173, F-341, F-342, F-57).	is refused (P-173, F-341, F-342).
explorations/coordinator/tools/orientation/regression/key.md	walk when the place runs (F-57).	walk when the place runs (F-342, F-341).
explorations/coordinator/tools/orientation/regression/key.md	**Evidence.** P-173, F-341, F-342, F-57; R-967	**Evidence.** P-173, F-341, F-342; R-967
TSV
# Step 7's repoints, by their words in ROOT: item 470 (integers' line), then item 209 and the three lines of
# sources.md that cite F-73 for the tied numeral (the pilot's line and this chunk's judge's, home F-366).
# Adjusted by the applier to the Fable ruling (judge/FJ-numerals.md, section 3): sources.md:795 takes F-366
# beside F-73, not in its place, and :1190 ("folded in: F-57, F-73, ...", a provenance list) stays as written.
cat > "$WORK/step7.tsv" <<'TSV'
explorations/coordinator/review-queue.md	T.worker.1; R-966 and R-973; F-366.	T.worker.1; R-966 and R-973; F-366; F-280 for `Equality`'s own `=/=`.
explorations/coordinator/review-queue.md	the line on rung I's reading of the default; F-73.	the line on rung I's reading of the default; F-366.
.claude/skills/fortress-repo/references/sources.md	P-153; F-55, F-73, F-128, F-131, F-229, F-262, F-263;	P-153; F-55, F-73, F-366, F-128, F-131, F-229, F-262, F-263;
.claude/skills/fortress-repo/references/sources.md	the numeral tie, F-73 (R14)	the numeral tie, F-366 (R14)
TSV

# 0. The apply file without the held entries, F-366's and F-73's step-7 lines; then the guard, before
#    anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
HOLD = set(os.environ['HOLD'].split())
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
assert not [h for h in HOLD | {'F-79', 'F-342'} if re.search(rf'^(- {h} |merge {h} )', apply, re.M)], 'a held entry is written'
open(f'{work}/numerals.apply', 'w').write(apply)
facts_then = at('explorations/coordinator/FACTS.md')
facts_now = open(f'{root}/explorations/coordinator/FACTS.md').read()
bad = []
# Step 7, integers: F-366's claim 7 is F-280's; the pilot (inference): F-73's claim 5 is F-366's, with its test.
CUT366 = (" `Equality[\\T\\]` declares `opr =/=(self, other:T)` as the negation of the type's `=` "
          "(`Library/FortressLibrary.fss`), which a type that extends `Equality` reaches before the `=/=` over `Any`.")
TESTS = "`compiler_tests/NumeralTieDefaultCompiled`, "
CUT73 = (" When the tied declarations differ only at positions where the call passes a numeral, the checker reads the "
         "numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value does not fit; that reading builds P-173's rule for a "
         "tied integer numeral.")
f366 = entry(apply, 'F-366') or ''
f73 = entry(facts_now, 'F-73') or ''
if f366.count(CUT366) != 1 or f366.count(TESTS) != 1:
    bad.append("F-366's claim 7 or its tests not found once in final.apply")
if f73.count(CUT73) != 1:
    bad.append("F-73's claim 5 not found once in ROOT's F-73 (step 7)")
if "reaches `Equality`'s own `=/=`" not in (entry(facts_now, 'F-280') or ''):
    bad.append("F-280 does not hold Equality's own =/= (step 7)")
open(f'{work}/F-366.md', 'w').write(
    f366.replace(CUT366, '').replace(TESTS, TESTS + "`compiler_tests/InferNumeralTie`, ") + '\n')
open(f'{work}/F-73.md', 'w').write(f73.replace(CUT73, '') + '\n')
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) \
      | {a for pair in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pair}
bad += [n for n in sorted(names, key=lambda s: int(s[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
held_rows = set(os.environ['HOLD_ROWS'].split())
kept = [l for l in open(f'{chunk}/final.rewrite') if not (re.match(r'\| *(\d+) *\|', l) and re.match(r'\| *(\d+) *\|', l).group(1) in held_rows)]
os.makedirs(f'{work}/rewrite', exist_ok=True)
open(f'{work}/rewrite/final.rewrite', 'w').write(''.join(kept))
rows = re.findall(r'^\| *(\d+) *\|', ''.join(kept), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
for line in open(f'{work}/repoints.tsv'):
    f, old, new = line.rstrip('\n').split('\t')
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old}" in {f}')
for line in open(f'{work}/step7.tsv'):
    f, old, new = line.rstrip('\n').split('\t')
    if open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'step 7\'s repoint "{old}" in {f}')
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds.
merged = set(re.findall(r'^merge (F-\d+) into', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index(' ', 2):])}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as the README\'s step 0 says: ' + '; '.join(bad))
# The held entries keep their old lines, which the applied lines rely on (F-57's, F-262's, F-340's pointers).
warn = [n for n in sorted(HOLD | {'F-79', 'F-342'}) if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print('apply.sh: warning: a held entry changed since ' + start + ', check what the applied lines take from it: ' + ', '.join(warn))
print(f'guard: held {", ".join(sorted(HOLD)) or "none of K"} (and G1: F-79, F-342) and rows {", ".join("R-" + r for r in sorted(held_rows)) or "none"}; '
      f'{len(names)} entries and {len(rows)} rows as at '
      f'{start}; 8 repoint lines once; {len(cited)} pointers resolve; step 7: F-280 holds F-366\'s claim 7, F-73 holds '
      f'its claim 5, 5 citing lines once')
PY

# 1. final.add: none. 2. final.rewrite without HOLD_ROWS (R-327, which only cuts "(F-118)", is held: none left).
python3 $T/ledger-clarity/apply.py "$WORK/rewrite" --root "$ROOT"
# 3. final.apply without HOLD: F-74 merged into F-341 and F-304 into F-340 (record.py merge repoints F-263's
#    and P-76's "(F-74)" to F-341).
python3 $T/record.py apply "$WORK/numerals.apply" --by 'the re-sort, chunk numerals' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md, in place, by its words; its part for the applier is the merge's.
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
print(f'written: 8 repoints in {len(texts)} files')
PY
# 7. The judges' lines "For the chunks that follow" whose two chunks have now both landed.
python3 $T/record.py set F-366 "$WORK/F-366.md" --by 'the re-sort, chunk numerals, step 7' \
  --note "the claim kept for chunk integers (Equality's own =/=) cut, F-280 stating it; compiler_tests/InferNumeralTie, the test of F-73's claim 5 (the tied numeral read at its default), which this entry now states, added (judgement.md of integers, of the pilot's inference and of numerals, \"For the chunks that follow\")" \
  --root "$ROOT"
python3 $T/record.py set F-73 "$WORK/F-73.md" --by 'the re-sort, chunk numerals, step 7' \
  --note "claim 5 (the tied numeral read as ZZ32, or ZZ64 or ZZ by its value) cut: F-366 states it, with the decision it builds, since chunk numerals landed (judgement.md of the pilot's inference and of numerals, \"For the chunks that follow\")" \
  --root "$ROOT"
python3 -I - "$ROOT" "$WORK/step7.tsv" <<'PY'
import sys
root, rp = sys.argv[1:3]
n = 0
for line in open(rp):
    f, old, new = line.rstrip('\n').split('\t')
    t = open(f'{root}/{f}').read()
    assert t.count(old) == 1, (f, old)
    open(f'{root}/{f}', 'w').write(t.replace(old, new)); n += 1
print(f'written: {n} step-7 repoints (review-queue items 470 and 209, sources.md two lines)')
PY
python3 $T/ledger.py check --root "$ROOT"
# The other lines of judgement.md's "For the chunks that follow" wait for chunks not landed: sizes (F-342's
# claim 6, held), arrays (F-259's two `||` sentences), natives (F-328's claims 3 and 4, now in F-123 too).
# Report each whose other chunk has landed by now, read in the record, for the applier to act on.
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
for giver, chunk, what in [('F-67', 'sizes', "F-342's claim 6 (a nat or int parameter read as a value is a ZZ32)"),
                           ('F-276', 'arrays', "F-259's two `||` sentences"),
                           ('F-328', 'natives', "F-328's claims 3 and 4 (Object.asString, walk's ilk), now F-123's")]:
    if entry(now, giver) != entry(then, giver):
        owed.append(f'{giver} changed since {start} (chunk {chunk} landed?): act on {what} as judgement.md says')
print('step 7, the rest: ' + ('nothing owed yet' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/numerals/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/POSITIONS.md (P-76: the merge repoints it; POSITIONS-history.md is not written)'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md (only where HOLD_ROWS is lifted)'
echo '  explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/numerals/ explorations/coordinator/overnight-2026-12-04/tests/numerals/'
