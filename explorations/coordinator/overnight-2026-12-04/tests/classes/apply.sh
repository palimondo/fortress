#!/usr/bin/env bash
# Apply the re-sort's chunk "classes" (runs/chunks/classes/, run from 832988d7c) to the record of the tree ROOT,
# as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K check's
# reading (gate.md beside this file): the judge's final.add, final.rewrite, final-splits/ and final-repoint.md
# as written, and its final.apply without F-372 and F-406, which K holds (gates 1 and 2 by R07's section 5,
# item 5: each new text drops the few words that say whose the decision is, F-372's "the curator has not
# decided them", which review-queue item 559 and PLAN's "Climb batch 31, listed for his review" hold open,
# and F-406's "The curator has decided neither"); F-23 keeps its old line, as final.apply already leaves it
# out (the judge's hold). The claims kept for chunks not yet landed stay in their givers: F-414's local tuple
# var (runtime, F-117), F-416's APPROX and rats-folder sentences (overloading and harness, their new entries),
# F-181's array comprehension (runtime). Step 7: the chunk comprises has landed and its F-225 states F-406's
# claim 7, so this script cuts that sentence from F-406's line as it stands, the old one while F-406 is held
# (record.py set). A Fable ruling that lifts a hold empties it from HOLD below. Tried by K on a scratch
# worktree of main at 84ced7dff, after the pilot landed; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood
# at the run's start commit 832988d7c, if a new row is in the ledger already, or if a pointer of the new
# lines names an entry gone from ROOT's FACTS: then adjust as A-apply.md, step 2, says. It warns, and goes
# on, where a giver or a receiver outside the chunk changed since the start, and prints last each line of
# judgement.md's "For the chunks that follow" that a landed chunk now makes owed. It runs no check that
# needs a commit: the applier's chain runs record.py check --base <head before>, ledger.py landing-check
# <head before> and check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/classes
START=832988d7c
BY='the re-sort, chunk classes'
WORK=$MAIN/tmp/overnight-12-04/apply-classes.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# The repoints of final-repoint.md ("Lines to change"), by their words (line numbers move); each once.
cat > "$WORK/repoints.tsv" <<'TSV'
.claude/skills/fortress-repo/references/sources.md	`x[5]^2` compiles, walk still fails (F-387; R-1005, fixed, and 1)	`x[5]^2` compiles, walk still fails (F-363; R-1005, fixed, and 1)
.claude/skills/fortress-repo/references/sources.md	The type assumption's fourth refused form (R-1088) and the trait's body over an object's override (F-391).	The type assumption's fourth refused form (R-1088) and the trait's body over an object's override (F-325).
.claude/skills/fortress-repo/references/sources.md	the "Two departures" sentence is deleted; "under walk" added. F-400; ledger R-650 and R-653	the "Two departures" sentence is deleted; "under walk" added. F-400, F-88; ledger R-650 and R-653
explorations/coordinator/review-queue.md	F-381, F-382 and F-384 to F-387 state what its rungs built.	F-381, F-382, F-384 to F-386 and F-363 state what its rungs built.
explorations/coordinator/review-queue.md	R.reserved.1 and R.reserved.3 now do what the specification and walk do (F-391)	R.reserved.1 and R.reserved.3 now do what the specification and walk do (F-325)
explorations/coordinator/tools/orientation/regression/key.md	Both rows are fixed (F-400), so a reader who carries the old text	Both rows are fixed (F-400, F-88), so a reader who carries the old text
explorations/coordinator/tools/orientation/regression/key.md	does not override any inherited declaration.' (F-400; climb batch 35's probe, against the compiler's prelude)	does not override any inherited declaration.' (F-88; climb batch 35's probe, against the compiler's prelude)
explorations/coordinator/tools/orientation/regression/key.md	here `Shape`'s (F-400; `OverloadingChecker.scala:763-789`)	here `Shape`'s (F-88; `OverloadingChecker.scala:763-789`)
explorations/coordinator/tools/orientation/regression/key.md	The walls that remain do not touch `Square` (F-400):	The walls that remain do not touch `Square` (F-400, F-88):
explorations/coordinator/tools/orientation/regression/key.md	since both rows are fixed (F-400); name that old text	since both rows are fixed (F-400, F-88); name that old text
explorations/coordinator/tools/orientation/regression/key.md	**Evidence.** F-145, F-147, F-400, F-292;	**Evidence.** F-145, F-147, F-400, F-88, F-292;
explorations/coordinator/tools/orientation/regression/key.md	Rung O of climb batch 35 fixed both (F-400).	Rung O of climb batch 35 fixed both (F-400, F-88).
TSV

# 0. The apply file without the held entries; then the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
HOLD = {'F-372', 'F-406'}   # K's holds (gate.md); a Fable ruling overrides them. F-23 is out of final.apply.
CUT7 = (" The checker accepts a comprised object's functional method at a narrower return type than its trait's,"   # new line
        " since the signatures read `self` at the trait (F-408; `compiler_tests/ComprisesFunctionalMethodNarrowedReturn`;"
        " `compile-ladder/rung-checker-most-specific/REPORT.md`, \"What changed and why\", item 1).",
        " A comprised object's functional method at a narrower return type than its trait's type checks, since the"   # old line
        " signatures read `self` at the trait (F-408).")
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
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
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) \
      | {a for pair in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pair} | {'F-362', 'F-416', 'F-406'}
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
for l in open(f'{chunk}/final.add'):
    if l.startswith('| ? |') and l.split(' | ')[1] in led_now:
        bad.append('a new row of final.add is in the ledger already: ' + l.split(' | ')[1][:60])
nrep = 0
for line in open(f'{work}/repoints.tsv'):
    f, old, new = line.rstrip('\n').split('\t')
    nrep += 1
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old}" in {f}')
merged = set(re.findall(r'^merge (F-\d+) into', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
for s in ('F-362', 'F-416'):
    lines += [open(f'{chunk}/final-splits/{s}/{p}').read().strip() for p in ('kept.md', 'new-1.md')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index('**'):])}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
f406 = [l for l in lines if l.startswith('- F-406 ')] or [entry(facts_now, 'F-406') or '']
if sum(f406[0].count(c) for c in CUT7) != 1:
    bad.append("F-406's claim 7 sentence, to cut at step 7, is not once in the line that will stand")
if "A comprised object's functional method at a narrower return type than its trait's type checks" not in (entry(facts_now, 'F-225') or ''):
    bad.append("F-225 does not state F-406's claim 7, which step 7 cuts from F-406 (comprises' landing)")
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
warn = [n for n in ('F-352', 'F-182', 'F-100', 'F-419', 'F-117', 'F-34', 'F-292', 'F-403', 'F-408')
        if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print('apply.sh: warning: changed since ' + start + ' (a giver, a receiver or a pointer of the chunk; see '
          'gate.md, "For the applier"): ' + ', '.join(warn))
print(f'guard: held {", ".join(sorted(HOLD))} (and F-23 by the judge); {len(names)} entries, {len(rows)} rows '
      f'and {nrep} repoints as at {start}; 3 new rows not in the ledger; {len(cited)} pointers resolve')
PY

# 1. final.add: the three new rows, each in its section; their labels R-?1 to R-?3 replaced by their numbers.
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
assert len(nums) == 3, nums
text = open(f'{work}/held.apply').read()
text = re.sub(r'R-\?(\d+)\b', lambda m: 'R-' + nums['R-?' + m.group(1)], text)
assert 'R-?' not in text
for k, n in nums.items():
    assert f'R-{n}' in text, (k, n)
open(f'{work}/classes.apply', 'w').write(text)
PY

# 2. final.rewrite: R-701, R-1089 and R-1171, each without the entry numbers it named.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply without F-372 and F-406, its labels numbered: 21 entry lines, F-387 merged into F-363, F-398 into F-369.
python3 $T/record.py apply "$WORK/classes.apply" --by "$BY" --root "$ROOT"
# 4. final-splits: F-362 (its new entry in "The harness and the gate") and F-416 (its new entry beside it).
#    Each split's repoint.md lists no citation for the new part, so every line of the dry run stays `keep`.
split () {   # split F-N NOTE: each file's first line is the entry; a second line, if any, is added to the note
    local n=$1 note=$2 dir="$CHUNK/final-splits/$1" sec=() f
    [ -f "$dir/section.txt" ] && sec=(--section "$(cat "$dir/section.txt")")
    for f in kept new-1; do
        head -1 "$dir/$f.md" > "$WORK/$n-$f.md"
        [ -n "$(sed -n 2p "$dir/$f.md")" ] && note="$note; $(sed -n 2p "$dir/$f.md")"
    done
    python3 $T/record.py split "$n" "$WORK/$n-kept.md" "$WORK/$n-new-1.md" "${sec[@]}" --root "$ROOT" --dry-run > "$WORK/rp-$n.txt"
    if grep -v '^#' "$WORK/rp-$n.txt" | grep -v '^\s*$' | grep -v " keep ${n#F-}\$" | grep -q .; then
        echo "apply.sh: the dry run of $n's split judges a line other than keep" >&2; exit 1; fi
    python3 $T/record.py split "$n" "$WORK/$n-kept.md" "$WORK/$n-new-1.md" "${sec[@]}" --root "$ROOT" \
        --repoint "$WORK/rp-$n.txt" --by "$BY" --note "$note"
}
split F-362 "the re-sort; claim 6, the tracked parsers regenerated after a grammar edit and committed with it, split off to a new entry in The harness and the gate, against the map, since no entry owns it and no opening would lead a reader to it (proposals.md, F-362); the kept line's opening one claim, the model's line numbers cut"
split F-416 "the re-sort; claims 1 and 2, a dim without its default clause and R-26, split off to a new entry beside it, not into F-182 as the map gives, since walk loads dim Length and only the compiled checker refuses a dim (assessment, settlement 9); claims 7 and 8 kept until the chunks overloading and harness land"
# 5. final-repoint.md, its lines to change, in place, by their words; its part for the applier (F-292, chunk
#    harness) waits for that chunk's landing (step 7).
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
# 7. The judges' lines "For the chunks that follow": comprises has landed, and its F-225 states F-406's claim 7
#    ("A comprised object's functional method at a narrower return type than its trait's type checks ... (F-408)"),
#    so the sentence is cut from F-406's line as it stands now; no live file cites F-406 for it. Then each other line is reported
#    where its other chunk has landed by now.
python3 -I - "$ROOT" "$START" "$WORK" <<'PY'
import re, subprocess, sys
root, start, work = sys.argv[1:4]
CUT7 = (" The checker accepts a comprised object's functional method at a narrower return type than its trait's,"   # new line
        " since the signatures read `self` at the trait (F-408; `compiler_tests/ComprisesFunctionalMethodNarrowedReturn`;"
        " `compile-ladder/rung-checker-most-specific/REPORT.md`, \"What changed and why\", item 1).",
        " A comprised object's functional method at a narrower return type than its trait's type checks, since the"   # old line
        " signatures read `self` at the trait (F-408).")
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
assert "A comprised object's functional method at a narrower return type than its trait's type checks" in entry(now, 'F-225'), \
    "F-225 does not hold F-406's claim 7: comprises' landing changed; leave the sentence in F-406"
l406 = entry(now, 'F-406')
cut = [c for c in CUT7 if l406.count(c) == 1]
assert len(cut) == 1, "F-406's claim 7 not once in its line"
open(f'{work}/f406.md', 'w').write(l406.replace(cut[0], '') + '\n')
r = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/record.py', 'set', 'F-406', f'{work}/f406.md',
                    '--by', 'the re-sort, chunk classes', '--note',
                    "the re-sort, step 7 of the chunk's landing: claim 7 (a comprised object's functional method at a "
                    "narrower return type checks, F-408) cut, since the chunk comprises landed it in F-225, whose "
                    "pointer to F-408 names its test and report", '--root', root], capture_output=True, text=True)
if r.returncode:
    sys.exit(f'apply.sh: record.py set F-406 refused:\n{r.stdout}{r.stderr}')
print(r.stdout.strip())
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
def elsewhere(words, giver):
    return [m.group(1) for m in re.finditer(r'^- (F-\d+) .*$', now, re.M) if m.group(1) != giver and words in m.group(0)]
owed = []
for words, giver, chunk in [('`var m: (Wide, ZZ32)` holds an assigned tuple', 'F-414', 'runtime'),
                            ('with no `APPROX` declared is refused at load', 'F-416', 'overloading'),
                            ('deletes its `fortress<random>rats` folder by a shutdown hook', 'F-416', 'harness'),
                            ('An array comprehension has no case either', 'F-181', 'runtime')]:
    if elsewhere(words, giver):
        owed.append(f'{giver}: the claim "{words}" now stands in {", ".join(elsewhere(words, giver))} (chunk {chunk}): '
                    f'cut it from {giver} by the words of judgement.md, "For the chunks that follow", and repoint its citers')
if entry(now, 'F-352') != entry(then, 'F-352'):
    owed.append('F-352 changed since the start (chunk runtime landed?): its claim 8 (the trait table\'s search stays) '
                'stands in F-391; F-372 takes nothing; see judgement.md')
if entry(now, 'F-292') != entry(then, 'F-292') and '(F-400)' in entry(now, 'F-292'):
    owed.append('F-292 changed since the start (chunk harness landed?): its pointer "(F-400)" for the checker\'s refusal '
                'of an override that overrides nothing becomes F-88 (final-repoint.md, for the applier)')
print('step 7: F-406\'s claim 7 cut; ' + ('nothing else owed yet' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/classes/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/review-queue.md explorations/coordinator/tools/orientation/regression/key.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/classes/ explorations/coordinator/overnight-2026-12-04/tests/classes/'
