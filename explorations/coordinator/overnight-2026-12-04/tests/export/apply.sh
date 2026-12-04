#!/usr/bin/env bash
# Apply the re-sort's chunk "export" (night of 2026-12-04, its run from 832988d7c, output runs/chunks/export/)
# to the record of the tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort",
# steps 0 to 7), with the K check's holds (gate.md beside this file):
# - F-235 keeps its old line (gate 5: its new line says that no test gates the arrow memo's key, which
#   `compiler_tests/GenericFunctionAsValueSameNameCompiled` was written for); so F-365's claim 7 is not
#   taken, and stays in F-365;
# - R-308 keeps its old line (gate 5: "Under the compile command's bound `Object`" contradicts F-111 and
#   F-296, which own that setting), with its pointer to F-289, which this chunk merges, made F-111.
# Every other block of the judge's files applies: 24 entry lines, F-54 into F-53, F-254 into F-370, F-289
# into F-111, F-66 removed once P-39 cites F-53; R-430, R-399 and R-1113 rewritten; the judge's held rows
# R-833 and R-1172 keep their lines. Step 7: comprises has landed, so F-94, whose one claim F-65 now holds,
# retires by `merge F-94 into F-227`, F-227's line unchanged, as comprises' judgement says; where the pilot
# (chunk inference) has landed, F-73's claim 3, which F-408 now holds, is cut from F-73 with its test, as
# the pilot's judgement says. Tried by K on a scratch worktree of main at 76dc3dead (integers, comprises and
# the pilot applied); the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row, P-39 or a repointed line that it changes is not as
# it stood at the run's start commit 832988d7c, or if a pointer of the new lines names an entry that is gone
# from ROOT's FACTS: then adjust it to main as A-apply.md, step 2, and the README's step 0 say. It runs no
# check that needs a commit: the applier's chain then runs record.py check --base <head before>,
# ledger.py landing-check <head before> and check-index.sh. It commits nothing; the paths to commit are
# printed last.
set -euo pipefail
HOLD_ENTRIES='F-235'    # K's entry holds (gate.md); a Fable ruling on the chunk overrides them
HOLD_ROWS='308'         # K's row holds: each keeps its old line, a pointer to a retired number repointed
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/export
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-export.$$
mkdir -p "$WORK/chunk"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# The repoints of final-repoint.md, by their words (their line numbers may move); each must occur once.
# Its line for fortress-repo's sources.md:1101 (F-240 and compiler.md's range) changes nothing now: the
# skill writer replaces the range (concepts.md, "For the skill writer"), and the line keeps F-240.
cat > "$WORK/repoints.tsv" <<'TSV'
.claude/skills/coordinator/references/sources.md	P-39 (cited), P-110, F-66's clause, F-111's clause, P-134	P-39 (cited), P-110, F-53's clause, F-111's clause, P-134
.claude/skills/fortress-repo/references/sources.md	several declarations, F-254 (flags 39 to 41)	several declarations, F-370 (flags 39 to 41)
.claude/skills/fortress-repo/references/sources.md	P-12; F-239, F-254, F-266; R-405	P-12; F-239, F-266, F-370; R-405
.claude/skills/fortress-repo/references/sources.md	the api's members and `abstract` (F-282)	the api's members and `abstract` (F-282, F-286)
.claude/skills/fortress-repo/references/sources.md	where the api's type is the contract, F-282;	where the api's type is the contract, F-286;
.claude/skills/fortress-repo/references/sources.md	the forks 3, 10 and 11, and F-282;	the forks 3, 10 and 11, and F-286;
explorations/coordinator/PLAN.md	(`b81d86b75`; F-53, F-288, F-289)	(`b81d86b75`; F-53, F-288, F-111)
explorations/coordinator/climb-batch-workflow.md	whose implicit bound is `Any` since climb batch 22c (F-289, P-42)	whose implicit bound is `Any` since climb batch 22c (F-111, P-42)
explorations/coordinator/climb-batch-workflow.md	(F-111, "The checker-count and distance stages read only the compiler's phases ..."; `STAGE_BLIND`)	(F-111, "The checker-count and distance stages run the compiler's phases up to the type check ..."; `STAGE_BLIND`)
explorations/coordinator/tools/distance/run.sh	580 on the bound Object (F-289).	580 on the bound Object (F-111).
explorations/coordinator/review-queue.md	so the zero did not cover `Char`'s body (R-929; F-54).	so the zero did not cover `Char`'s body (R-929; F-334).
explorations/coordinator/review-queue.md	is red in the distance as in the count (F-66):	is red in the distance as in the count (F-53):
explorations/coordinator/review-queue.md	POSITIONS P-39; F-54; F-66; R-929;	POSITIONS P-39; F-53; R-929;
TSV
P39_OLD='The count'"'"'s stage can still turn the gate red on the faults that F-66 names.'
P39_NEW='The count'"'"'s stage can still turn the gate red on the faults that F-53 names.'

# 0. The apply and rewrite files without the holds; then the guard, before anything is written.
python3 -I - "$CHUNK" "$WORK" "$HOLD_ENTRIES" "$HOLD_ROWS" <<'PY'
import re, sys
chunk, work, he, hr = sys.argv[1:5]
HOLD, ROWS = set(he.split()), set(hr.split())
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
assert not [h for h in HOLD if re.search(rf'^(- {h} |merge {h} |merge F-\d+ into {h}$)', apply, re.M)], 'a held entry is still written'
open(f'{work}/export.apply', 'w').write(apply)
def num(l):
    m = re.match(r'\| *(\d+) *\|', l)
    return m.group(1) if m else None
open(f'{work}/chunk/final.rewrite', 'w').write(''.join(l for l in open(f'{chunk}/final.rewrite') if num(l) not in ROWS))
PY
python3 -I - "$ROOT" "$START" "$WORK" "$P39_OLD" "$HOLD_ROWS" <<'PY'
import re, subprocess, sys
root, start, work, p39old, hr = sys.argv[1:6]
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
apply = open(f'{work}/export.apply').read()
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^remove (F-\d+)', apply, re.M)) \
      | {a for pair in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pair}
assert len(names) == 28, sorted(names)
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{work}/chunk/final.rewrite').read(), re.M)
assert rows == ['430', '399', '1113'], rows
bad += [f'R-{n}' for n in rows + hr.split() if row(led_then, n) != row(led_now, n)]
if (row(led_now, '308') or '').count('(R-412, F-289)') != 1:
    bad.append('R-308 (its pointer to F-289)')
pos_then, pos_now = at('explorations/coordinator/POSITIONS.md'), open(f'{root}/explorations/coordinator/POSITIONS.md').read()
p39 = entry(pos_now, 'P-39')
if entry(pos_then, 'P-39') != p39 or p39 is None or p39.count(p39old) != 1:
    bad.append('P-39 (its pointer to F-66)')
for line in open(f'{work}/repoints.tsv'):
    f, old, new = line.rstrip('\n').split('\t')
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old}" in {f}')
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds, and none merged here.
gone_here = set(re.findall(r'^merge (F-\d+) into', apply, re.M)) | set(re.findall(r'^remove (F-\d+)', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index(' ', 2):])}
bad += [f'{p} (cited, gone from FACTS)' for p in sorted(cited, key=lambda x: int(x[2:]))
        if p in gone_here or entry(facts_now, p) is None]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
print(f'guard: {len(names)} entries, {len(rows)} rows and R-{hr}, P-39 and 13 repoints as at {start}; '
      f'{len(cited)} pointers resolve')
PY

# 1. final.add: none. 2. final.rewrite without R-308: R-430, R-399, R-1113, each with its entry numbers cut;
#    then R-308, held: its old line with "(R-412, F-289)" made "(R-412, F-111)", since F-289 merges into F-111.
python3 $T/ledger-clarity/apply.py "$WORK/chunk" --root "$ROOT"
python3 -I - "$ROOT" "$WORK/r308.row" <<'PY'
import re, sys
root, out = sys.argv[1:3]
line = re.search(r'^\| 308 \|.*$', open(f'{root}/explorations/fortress-gap-ledger.md').read(), re.M).group(0)
assert line.count('(R-412, F-289)') == 1
open(out, 'w').write(line.replace('(R-412, F-289)', '(R-412, F-111)') + '\n')
PY
python3 $T/ledger.py rewrite 308 "$WORK/r308.row" --root "$ROOT"
# 3. P-39's pointer first (record.py refuses `remove F-66` while it points there), then the apply file:
#    24 entry lines (F-235 held), F-54 into F-53, F-66 removed, F-254 into F-370, F-289 into F-111.
python3 -I - "$ROOT" "$WORK/p39.md" "$P39_OLD" "$P39_NEW" <<'PY'
import re, sys
root, out, old, new = sys.argv[1:5]
line = re.search(r'^- P-39 .*$', open(f'{root}/explorations/coordinator/POSITIONS.md').read(), re.M).group(0)
assert line.count(old) == 1
open(out, 'w').write(line.replace(old, new) + '\n')
PY
python3 $T/record.py set P-39 "$WORK/p39.md" --by 'the re-sort, chunk export' \
    --note 'pointer only: F-66 is removed and F-53 now names the three faults that turn the gate red' --root "$ROOT"
python3 $T/record.py apply "$WORK/export.apply" --by 'the re-sort, chunk export' --root "$ROOT"
# 4. final-splits: none. 5. final-repoint.md, its live files, in place.
python3 -I - "$ROOT" "$WORK/repoints.tsv" <<'PY'
import sys
root, rp = sys.argv[1:3]
texts, n = {}, 0
for line in open(rp):
    f, old, new = line.rstrip('\n').split('\t')
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    assert t.count(old) == 1, (f, old)
    texts[f] = t.replace(old, new); n += 1
for f, t in texts.items():
    open(f'{root}/{f}', 'w').write(t)
print(f'written: {n} repoints in {len(texts)} files')
PY
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
# 7. The judges' lines "For the chunks that follow" whose two chunks have both landed.
#    Comprises: F-94, kept there only for F-65's claim, retires into F-227, F-227's line unchanged.
#    The pilot (chunk inference), where it has landed (F-365 changed since the start): F-73's claim 3,
#    which F-408 now holds, is cut from F-73 (held there, its old line) with its test, as the pilot's
#    judgement says; F-365's memo sentence stays, since F-235 is held (neither F-65 nor F-235 holds it).
python3 -I - "$ROOT" "$START" <<'PY'
import re, subprocess, sys, tempfile
root, start = sys.argv[1:3]
R = f'{root}/explorations/coordinator/tools/record.py'
def run(cmd):
    r = subprocess.run(['python3', R] + cmd + ['--root', root], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'apply.sh: record.py {cmd[0]} {cmd[1]} refused:\n{r.stdout}{r.stderr}')
    print(r.stdout.strip())
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
f94 = entry(now, 'F-94')
if f94.startswith("- F-94 **A memo on the trait table keeps the compiled checker's count stage within its 900-second limit (R-688).**"):
    run(['merge', 'F-94', '--into', 'F-227', '--by', 'the re-sort, chunk export',
         '--note', 'the chunks comprises and export landed: claims 4 and 5 in F-227, claim 3 in F-65, claims 1 and 2 removed'])
elif f94:
    print('step 7: F-94 still holds more than claim 3 (comprises not landed?): left; retire it into F-227 when comprises lands')
else:
    print('step 7: F-94 gone already')
if entry(now, 'F-365') != entry(then, 'F-365'):
    f73 = entry(now, 'F-73')
    cut = [('A coerced declaration ranks below one that needs no coercion. A tie among coerced declarations is refused, '
            '"Ambiguous coercion", outside three narrow cases (the report\'s section 3.2). ', ''),
           (', and the refusal of a tie by `XXXInferAmbiguousCoercion`.', '.')]
    if all(f73.count(o) == 1 for o, _ in cut):
        for o, n in cut:
            f73 = f73.replace(o, n)
        with tempfile.NamedTemporaryFile('w', suffix='.md', delete=False) as f:
            f.write(f73 + '\n')
        run(['set', 'F-73', f.name, '--by', 'the re-sort, chunk export',
             '--note', 'the chunks inference and export landed: claim 3 (the rank and the refused tie of coerced declarations) '
                       'and its test XXXInferAmbiguousCoercion are F-408\'s now'])
    elif 'Ambiguous coercion' not in f73:
        print('step 7: F-73 holds no claim 3 already')
    else:
        sys.exit('apply.sh: F-73 holds claim 3 in other words: cut it by the pilot\'s judgement line by hand')
    print('step 7: F-365 keeps its memo sentence: F-235 is held, so no entry of this chunk took it; '
          'the pilot\'s own step-7 line ("cut it from F-365 ... to F-65") does not apply')
else:
    print('step 7: the pilot has not landed: when it lands, its applier cuts F-73\'s claim 3 (F-408 holds it), '
          'and leaves F-365\'s memo sentence (F-235 held), against its step-7 line for F-65')
print('step 7, waiting for their chunks: F-281\'s claim 4 (chunk overloading; F-282 holds it), '
      'F-396\'s claim 14 (chunk runtime; F-408 holds it)')
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/export/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md explorations/coordinator/climb-batch-workflow.md'
echo '  explorations/coordinator/tools/distance/run.sh'
echo '  .claude/skills/coordinator/references/sources.md .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/export/ explorations/coordinator/overnight-2026-12-04/tests/export/'
