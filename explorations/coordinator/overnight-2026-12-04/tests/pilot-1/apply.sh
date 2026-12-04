#!/usr/bin/env bash
# Apply the re-sort pilot's first run, chunk "inference", to the record of the tree ROOT, as the clarity
# workflow's README says ("After a chunk of the re-sort"), with the K check's adjustments (gate.md beside
# this file): F-73 keeps its claims 3 and 5 and F-365 its claim 7 until the chunks export and numerals,
# which hold their receivers F-408, F-342 and F-65, land; those three receivers are not written here.
# Tried by K on a scratch worktree of main at e4aedbdbd; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it
# stood at the run's start commit 5efc43139: then adjust it to main as A-apply.md, step 2, says.
# It runs no check that needs a commit: the applier's chain runs record.py check --base, ledger.py
# landing-check and check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/resort-pilot-2026-12-03/evidence/inference
START=5efc43139
WORK=$MAIN/tmp/overnight-12-04/apply-inference.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# 1. The adjusted apply file, from the judge's final.apply, and the guard against a moved record.
python3 -I - "$CHUNK/final.apply" "$WORK/inference.apply" "$ROOT" "$START" <<'PY'
import re, subprocess, sys
src, out, root, start = sys.argv[1:5]
lines = open(src).read().split('\n')
DROP = {'F-408', 'F-342', 'F-65'}      # receivers in the chunks export and numerals: their chunks write them
res, skip = [], False
for l in lines:
    m = re.match(r'- (F-\d+) ', l)
    if m or re.match(r'(merge|remove|move|note) ', l):
        skip = bool(m and m.group(1) in DROP)
    elif l.startswith('<!--'):
        skip = False
        if 'The receivers:' in l or 'gives claim 7 to the receiver' in l:
            continue
    if skip:
        continue
    res.append(l)
text = '\n'.join(res)

def once(t, old, new):
    assert t.count(old) == 1, ('not once', old[:80])
    return t.replace(old, new)

# F-73 keeps claim 3 (to F-408, chunk export) and claim 5 (to F-342, chunk numerals), in its old words.
text = once(text, "Walk also infers static arguments with coercion, from the arguments' run-time types (F-137). ",
    "Walk also infers static arguments with coercion, from the arguments' run-time types (F-137). "
    "A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, "
    "\"Ambiguous coercion\", outside three narrow cases (the report's section 3.2). ")
text = once(text, "takes the narrowest default that holds them all (F-342). The coercion attempt refuses",
    "takes the narrowest default that holds them all (F-342). When the tied declarations differ only at positions "
    "where the call passes a numeral, the checker reads the numeral as `ZZ32`, or as `ZZ64` or `ZZ` when its value "
    "does not fit; that reading builds P-173's rule for a tied integer numeral. The coercion attempt refuses")
text = once(text, "Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`. ",
    "Gated by `compiler_tests/NatLitArgChecker`, `CoercionGenericFnCompiledRungC` and `InferCoercionShapes`, "
    "and the refusal of a tie by `XXXInferAmbiguousCoercion`. ")
text = once(text, "moved out: the ranking of coerced declarations and the refusal of their tie, with XXXInferAmbiguousCoercion, "
    "to F-408; the reading of a numeral where tied declarations differ only at numerals (P-173), to F-342;",
    "kept until their receivers' chunks land: the ranking of coerced declarations and the refusal of their tie, "
    "with XXXInferAmbiguousCoercion (F-408, chunk export), and the reading of a numeral where tied declarations "
    "differ only at numerals, P-173 (F-342, chunk numerals);")
# F-365 keeps claim 7 (to F-65, chunk export), in its old words.
text = once(text, "(`carriesOwnStaticParams`, `TypeAnalyzer.scala`). A test passes",
    "(`carriesOwnStaticParams`, `TypeAnalyzer.scala`). The memo of normalized arrow types keys an arrow type by "
    "its static parameters too, so that a generic function's type and an instance written alike are not taken "
    "for each other. A test passes")
text = once(text, "moved out: the arrow memo's key, to F-65", "kept until the chunk export lands: the arrow memo's key (F-65)")
open(out, 'w').write(text)

# The guard: each entry that the file writes, merges or removes, and each row of final.rewrite, stands as at START.
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
names = set(re.findall(r'^- (F-\d+) ', text, re.M)) | set(re.findall(r'^(?:merge|remove) (F-\d+)', text, re.M)) \
      | set(re.findall(r'^merge F-\d+ into (F-\d+)', text, re.M)) | {'F-253'}   # F-253: its pointer to F-248 moves
bad = [n for n in sorted(names) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(sys.argv[1].replace('final.apply', 'final.rewrite')).read(), re.M)
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + ', '.join(bad))
print(f'apply file: {out}; guard: {len(names)} entries and {len(rows)} rows as at {start}')
PY

# The repoints of final-repoint.md, by their words (their line numbers may move); each must occur once.
python3 -I - "$ROOT" --dry <<'PY'
import sys
root = sys.argv[1]
R = [
 ('explorations/coordinator/review-queue.md', 'and F-243 holds climb batch 17', 'and F-251 holds climb batch 17'),
 ('explorations/coordinator/review-queue.md', '`AnyListElementTypeWalk`, F-243 and F-251;', '`AnyListElementTypeWalk` and F-251;'),
 ('explorations/coordinator/review-queue.md', 'Home: POSITIONS, P-151; FACTS F-243;', 'Home: POSITIONS, P-151; FACTS F-251;'),
 ('explorations/coordinator/tools/orientation/regression/key.md', 'P-48, F-141, F-143, F-78, F-56, R-510', 'P-48, F-141, F-78, F-87, R-510'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the `Any` method removed, F-248 (flags', 'the `Any` method removed, F-242 (flags'),
 ('.claude/skills/fortress-repo/references/sources.md', 'F-78, F-129, F-141, F-143, F-176', 'F-78, F-129, F-141, F-176'),
 ('.claude/skills/fortress-repo/references/sources.md', 'P-153; F-55, F-73,', 'P-153; F-73,'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the overload comparison at `Bottom`, F-143 (R11)', 'the overload comparison at `Bottom`, F-141 (R11)'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the call `pick((1, 2))` and R-663 (F-143)', 'the call `pick((1, 2))` and R-663 (F-141)'),
]
dry = '--dry' in sys.argv
texts = {}
for f, old, new in R:
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    if t.count(old) != 1:
        sys.exit(f'apply.sh: the repoint "{old}" is not once in {f}; adjust as A-apply.md step 2 says')
    texts[f] = t.replace(old, new)
if not dry:
    for f, t in texts.items():
        open(f'{root}/{f}', 'w').write(t)
print(('checked' if dry else 'written') + f': {len(R)} repoints in {len(texts)} files')
PY

# 2. final.add: none. 3. final.rewrite: the nine rows, each only its entry numbers cut (R-589 reworded).
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 4. The adjusted final.apply (7 merges, F-300 removed, 22 chunk entries, F-250 and F-251 outside the chunk).
python3 $T/record.py apply "$WORK/inference.apply" --by 'the re-sort, chunk inference' --root "$ROOT"
# 5. final-splits: none. 6. final-repoint.md, in place.
python3 -I - "$ROOT" <<'PY'
import sys
root = sys.argv[1]
R = [
 ('explorations/coordinator/review-queue.md', 'and F-243 holds climb batch 17', 'and F-251 holds climb batch 17'),
 ('explorations/coordinator/review-queue.md', '`AnyListElementTypeWalk`, F-243 and F-251;', '`AnyListElementTypeWalk` and F-251;'),
 ('explorations/coordinator/review-queue.md', 'Home: POSITIONS, P-151; FACTS F-243;', 'Home: POSITIONS, P-151; FACTS F-251;'),
 ('explorations/coordinator/tools/orientation/regression/key.md', 'P-48, F-141, F-143, F-78, F-56, R-510', 'P-48, F-141, F-78, F-87, R-510'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the `Any` method removed, F-248 (flags', 'the `Any` method removed, F-242 (flags'),
 ('.claude/skills/fortress-repo/references/sources.md', 'F-78, F-129, F-141, F-143, F-176', 'F-78, F-129, F-141, F-176'),
 ('.claude/skills/fortress-repo/references/sources.md', 'P-153; F-55, F-73,', 'P-153; F-73,'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the overload comparison at `Bottom`, F-143 (R11)', 'the overload comparison at `Bottom`, F-141 (R11)'),
 ('.claude/skills/fortress-repo/references/sources.md', 'the call `pick((1, 2))` and R-663 (F-143)', 'the call `pick((1, 2))` and R-663 (F-141)'),
]
texts = {}
for f, old, new in R:
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    assert t.count(old) == 1, (f, old)
    texts[f] = t.replace(old, new)
for f, t in texts.items():
    open(f'{root}/{f}', 'w').write(t)
print(f'written: {len(R)} repoints in {len(texts)} files')
PY
# 7. The checks that need no commit; the applier's chain then runs record.py check --base <head before>,
#    ledger.py landing-check <head before> and check-index.sh.
python3 $T/ledger.py check --root "$ROOT"
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/pilot-1/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/resort-pilot-2026-12-03/evidence/inference/ explorations/coordinator/overnight-2026-12-04/tests/pilot-1/'
