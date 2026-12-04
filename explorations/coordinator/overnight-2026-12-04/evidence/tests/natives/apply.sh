#!/usr/bin/env bash
# Apply the re-sort's chunk "natives" (runs/chunks/natives/, its run from 832988d7c) to the record of the
# tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the
# K check's verdict (gate.md beside this file): the judge's final.rewrite, final-splits/ and
# final-repoint.md, and its final.apply, with K's hold of the group G3: F-330 is not merged into F-332, and
# both keep their old lines (gate 1: the test's two lost points, scenario 4, traced to the merge), with
# their repoints (PLAN.md:71, review-queue.md:863, :876) left out, F-32's pointer for `println` kept at
# F-330, and F-332's old "F-299 counts the bindings." repointed to F-32 as F-331's is. A Fable ruling that
# lifts the hold sets HOLD_G3=0 below, which applies the judge's files whole, with K's one added repoint,
# sources.md's F-330. The judge's own hold, F-322, keeps its old line (final.apply leaves it out). The
# claims kept for unapplied chunks stay in their givers: F-301's two sentences for F-11 (runtime), F-328's
# for F-123 (numerals), F-333's for F-351 (runtime), F-421's for F-92 (arrays); F-421's sentence on
# `isNothing` has no taker and stays. Tried by K on scratch worktrees of main at f59dbae34, both ways, and,
# held, at 1d80e0170 (the pilot landed) and 8d84e9994 (numerals, harness, classes); the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a line that it changes is not as it stood at the
# run's start commit 832988d7c, or if a pointer of the new lines names an entry that is gone from ROOT's
# FACTS (a chunk landed since retired it): then adjust the judge's files to main as A-apply.md, step 2,
# and the README's step 0 say. It warns, and goes on, where a receiver changed since. Step 7: it acts on
# F-331's pointer (chunk integers has landed) and, once chunk numerals has landed, cuts F-328's claims 3
# and 4, which F-123 then holds, by the judge's words; it prints each other line of judgement.md's "For
# the chunks that follow" whose other chunk has landed by then. It runs no check that needs a commit: the
# applier's chain runs record.py check --base <head before>, ledger.py landing-check <head before> and
# check-index.sh after it. It commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/natives
START=832988d7c
HOLD_G3=0    # K's hold of F-330's merge into F-332 (gate.md, gate 1), lifted by the Fable ruling (judge/FJ-natives.md, LAND), set by the applier; 1 holds it
WORK=$MAIN/tmp/overnight-12-04/apply-natives.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
BY='the re-sort, chunk natives'

# The lines outside FACTS that the chunk changes, by their words (their line numbers may move); each word
# string must occur once in its file. split299 and split308: the citations that mean the split's new entry
# (final-splits/F-N/repoint.md); the split tool repoints them. text: final-repoint.md's lines, in place.
# g3: the lines that G3 repoints (F-330 to F-332), written only where G3 applies.
cat > "$WORK/lines.tsv" <<'TSV'
split299	explorations/coordinator/POSITIONS.md	five pairs over `FlatString` (F-299) are this pattern
split299	explorations/coordinator/PLAN.md	the string family's 18 with climb batch 26's rung T (F-299)
split299	explorations/coordinator/review-queue.md	F-299 states it (the five natives over `FlatString`
split299	explorations/coordinator/review-queue.md	and F-299 the string family's helpers
split299	explorations/coordinator/review-queue.md	`compile-ladder/rung-string-natives/REPORT.md:207`; F-299.
split299	explorations/coordinator/review-queue.md	and it can be undone; F-299 states it, and R-916
split308	explorations/coordinator/PLAN.md	93 in all (F-308;
split308	explorations/coordinator/review-queue.md	finding 3; F-308; R-861
split308	explorations/coordinator/tools/plan-consolidate/brief-A.md	The 76 and the 5 moved stand in F-308, F-313 and F-311.
text	.claude/skills/fortress-repo/references/interpreter.md	F-299 counts both kinds	F-32 counts both kinds
text	explorations/coordinator/PLAN.md	still name glue classes (F-299, F-32)	still name glue classes (F-32)
text	explorations/coordinator/PLAN.md	those moved are in F-299, F-303 and F-305 to F-307	those moved are in F-32, F-303 and F-305 to F-307
text	explorations/coordinator/review-queue.md	and F-299 holds the current one (373 of	and F-32 holds the current one (373 of
text	explorations/coordinator/tools/plan-consolidate/brief-A.md	What moved stands in F-299, F-303 and F-305 to F-307.	What moved stands in F-32, F-303 and F-305 to F-307.
text	explorations/coordinator/tools/plan-consolidate/brief-common.md	(F-299; review-queue items 327 and 310)	(F-32; review-queue items 327 and 310)
g3	explorations/coordinator/PLAN.md	the writer rung in climb batch 27 (F-330)	the writer rung in climb batch 27 (F-332)
g3	explorations/coordinator/review-queue.md	F-330 states it.	F-332 states it.
g3	explorations/coordinator/review-queue.md	F-330 states them	F-332 states them
g3	.claude/skills/fortress-repo/references/sources.md	`FortressBufferedWriter`. F-330;	`FortressBufferedWriter`. F-332;
text	explorations/coordinator/tools/revival-page/README.md	`explorations/coordinator/tools/facts-extract.sh 'F-299'`, the entry's headline sentence: "... and N of the one library's T live bindings name one."	`explorations/coordinator/tools/facts-extract.sh 'F-32'`, the count in the entry's body: "... N of the one library's T live bindings name a helper."
text	explorations/coordinator/tools/revival-page/update.py	batch's gate summary, FACTS' F-299, POSITIONS' P-33)	batch's gate summary, FACTS' F-32, POSITIONS' P-33)
text	explorations/coordinator/tools/revival-page/update.py	    # the native bindings: F-299's headline sentence	    # the native bindings: F-32's count, in its body
text	explorations/coordinator/tools/revival-page/update.py	r = subprocess.run([FACTS_TOOL, 'F-299'], cwd=ROOT	r = subprocess.run([FACTS_TOOL, 'F-32'], cwd=ROOT
text	explorations/coordinator/tools/revival-page/update.py	stop('facts-extract.sh F-299 failed: '	stop('facts-extract.sh F-32 failed: '
text	explorations/coordinator/tools/revival-page/update.py	entry = one(r'^- F-299 \*\*(.*?)\*\*(.*)$', r.stdout, 'FACTS F-299, its entry', re.M)	entry = one(r'^- F-32 \*\*(.*?)\*\*(.*)$', r.stdout, 'FACTS F-32, its entry', re.M)
text	explorations/coordinator/tools/revival-page/update.py	m = one(r'\band (\d+) of the one library\'s (\d+) live bindings name one\.$', entry.group(1), 'FACTS F-299, its headline sentence')	m = one(r'\b(\d+) of the one library\'s (\d+) live bindings name a helper\.', entry.group(2), 'FACTS F-32, its count of the bindings')
text	explorations/coordinator/tools/revival-page/update.py	'FACTS F-299, its glue classes'	'FACTS F-32, its glue classes'
text	explorations/coordinator/tools/revival-page/update.py	stop('F-299: %d helpers	stop('F-32: %d helpers
text	explorations/coordinator/tools/revival-page/update.py	(FACTS F-299, its headline sentence)	(FACTS F-32, its count of the bindings)
TSV

# 0. The apply file: final.apply, where G3 is held without its two blocks (the merge of F-330 into F-332,
#    and F-332's line) and with F-32's pointer for `println` kept at F-330. Then the guard, before anything
#    is written.
python3 -I - "$CHUNK" "$WORK" "$HOLD_G3" <<'PY'
import re, sys
chunk, work, hold = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
text = open(f'{chunk}/final.apply').read()
if hold:
    out, skip = [], False
    for l in text.split('\n'):
        if re.match(r'(- F-\d+ |merge |remove |move |note )', l):
            skip = l.startswith('merge F-330 into F-332') or l.startswith('- F-332 ')
        if not skip:
            out.append(l)
    text = '\n'.join(out)
    old = 'whose natives name `fileOps` helpers (F-332).'
    assert text.count(old) == 1 and text.count("F-330's pointer now F-332") == 1, 'F-32 in final.apply'
    text = text.replace(old, 'whose natives name `fileOps` helpers (F-330).')
    text = text.replace("F-330's pointer now F-332", "F-330's pointer kept (K holds F-330's merge, gate 1)")
    assert not re.search(r'^(merge F-330|- F-332 )', text, re.M)
open(f'{work}/natives.apply', 'w').write(text)
PY
python3 -I - "$ROOT" "$START" "$WORK/lines.tsv" "$WORK/natives.apply" "$CHUNK" "$HOLD_G3" <<'PY'
import re, subprocess, sys
root, start, tsv, applyfile, chunk = sys.argv[1:6]
hold = sys.argv[6] == '1'
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
apply = open(applyfile).read()
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) \
      | {a for pair in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pair} \
      | {'F-299', 'F-308', 'F-331', 'F-330', 'F-332'}
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
pos_then, pos_now = at('explorations/coordinator/POSITIONS.md'), open(f'{root}/explorations/coordinator/POSITIONS.md').read()
bad += [n for n in ('P-162', 'P-164') if entry(pos_then, n) != entry(pos_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
n_lines = 0
for line in open(tsv):
    kind, f, old = line.rstrip('\n').split('\t')[:3]
    if kind == 'g3' and hold:
        continue
    n_lines += 1
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the line "{old}" in {f}')
for n in (('F-331', 'F-332') if hold else ('F-331',)):
    if (entry(facts_now, n) or '').count('F-299 counts the bindings.') != 1:
        bad.append(f'{n}\'s "F-299 counts the bindings."')
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds.
merged = set(re.findall(r'^merge (F-\d+) into', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
for d in ('F-299', 'F-308'):
    lines += [l for f in ('kept.md', 'new-1.md') for l in open(f'{chunk}/final-splits/{d}/{f}').read().split('\n') if l.startswith('- ')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[2:])}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
if '`Object.asString` is `self.ilkName`' in (entry(facts_now, 'F-123') or ''):   # numerals landed: step 7 cuts F-328
    for f, old in [('explorations/coordinator/PLAN.md', "prints by `ilkName` (R-321; F-328)"),
                   ('.claude/skills/fortress-repo/references/sources.md', "say `Int`. F-328, P-167,")]:
        if open(f'{root}/{f}').read().count(old) != 1:
            bad.append(f'the line "{old}" in {f} (step 7, F-328)')
    if bad:
        sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
warn = [n for n in ('F-11', 'F-123', 'F-351', 'F-92', 'F-21') if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print('apply.sh: warning: receivers changed since ' + start + ' (a chunk landed; see step 7 below): ' + ', '.join(warn))
print(('guard: G3 held, F-330 and F-332 keep their lines; ' if hold else 'guard: G3 applied; ')
      + f'{len(names)} entries, P-162, P-164, {len(rows)} rows and {n_lines} lines as at {start}; {len(cited)} pointers resolve')
PY

# 1. final.add: none (no new row).
# 2. final.rewrite: R-845 and R-885, their entry numbers cut.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. The apply file: with G3 held, 25 entry lines (F-322 is the judge's hold, F-330 and F-332 K's); with G3
#    applied, 26 entry lines and the merge of F-330 into F-332, which repoints P-164.
python3 $T/record.py apply "$WORK/natives.apply" --by "$BY" --root "$ROOT"
# 5 (before 4, so that PLAN.md:66's first F-299 is the count's and its second the split's). final-repoint.md's
#    live lines, in place, by their words: the count from F-299 to F-32 (the revival page's tool reads it
#    from F-32's body now); where G3 applies, F-330 to F-332, with sources.md's F-330 (K's addition).
python3 -I - "$ROOT" "$WORK/lines.tsv" "$HOLD_G3" <<'PY'
import sys
root, tsv, hold = sys.argv[1], sys.argv[2], sys.argv[3] == '1'
texts, n = {}, 0
for line in open(tsv):
    parts = line.rstrip('\n').split('\t')
    if not (parts[0] == 'text' or (parts[0] == 'g3' and not hold)):
        continue
    _, f, old, new = parts
    t = texts.setdefault(f, open(f'{root}/{f}').read())
    assert t.count(old) == 1, (f, old)
    texts[f] = t.replace(old, new); n += 1
for f, t in texts.items():
    open(f'{root}/{f}', 'w').write(t)
print(f'written: {n} repoints in {len(texts)} files')
PY
# 4. final-splits: F-299 (the string natives' new entry), then F-308 (NN32's, NN64's and Char's bindings).
#    The dry run lists every citation as "keep"; the lines of the folder's repoint.md, found by their
#    words, are given the new number; then the split with that repoint file. The split's files hold one
#    line each, passed as they are; the provenance goes in --note.
for N in 299 308; do
    S=$CHUNK/final-splits/F-$N
    python3 $T/record.py split F-$N "$S/kept.md" "$S/new-1.md" --dry-run --root "$ROOT" > "$WORK/dry$N.txt"
    python3 -I - "$ROOT" "$WORK/lines.tsv" "$N" "$WORK/dry$N.txt" "$WORK/repoint$N.txt" <<'PY'
import re, sys
root, tsv, n, dry, out = sys.argv[1:6]
text = open(dry).read()
new = re.search(rf'^# record\.py split F-{n}: .*?; F-(\d+) new, ', text, re.M).group(1)
want = []
for line in open(tsv):
    kind, f, words = line.rstrip('\n').split('\t')[:3]
    if kind != f'split{n}':
        continue
    hits = [i + 1 for i, l in enumerate(open(f'{root}/{f}').read().split('\n')) if words in l]
    assert len(hits) == 1, (f, words, hits)
    want.append(f'{f}:{hits[0]}')
for w in want:
    pat = rf'^{re.escape(w)} keep {n}$'
    assert len(re.findall(pat, text, re.M)) == 1, ('not in the dry run once', w)
    text = re.sub(pat, f'{w} {new}', text, flags=re.M)
open(out, 'w').write(text)
print(f'F-{n}: the new entry is F-{new}; {len(want)} citations repointed to it, every other kept')
PY
    if [ $N = 299 ]; then NOTE="the re-sort, chunk natives: claim 9's string family to a new entry, the string natives"
    else NOTE="the re-sort, chunk natives: claims 2, 5 and 7 and the first half of 6 to a new entry, the bindings of NN32, NN64 and Char"; fi
    python3 $T/record.py split F-$N "$S/kept.md" "$S/new-1.md" --repoint "$WORK/repoint$N.txt" --by "$BY" --note "$NOTE" --root "$ROOT"
done
# 6. Where G3 is held: F-332's old line keeps "F-299 counts the bindings.", which the split leaves pointing
#    at an entry without the count; the pointer becomes F-32, nothing else, as F-331's below. Where G3
#    applies: the judge's tidy of P-164 after the merge, "(F-332, F-332)" made "(F-332)", nothing else.
if [ "$HOLD_G3" = 1 ]; then E=F-332; OLD='F-299 counts the bindings.'; NEW='F-32 counts the bindings.'
    NOTE6='held at its old line (K, gate 1); the count of the bindings moved from F-299 to F-32 (the chunk natives): the pointer repointed, nothing else'
else E=P-164; OLD='(F-332, F-332)'; NEW='(F-332)'
    NOTE6='the merge of F-330 into F-332 left "(F-332, F-332)"; one pointer kept'; fi
python3 -I - "$ROOT" "$WORK" "$E" "$OLD" "$NEW" <<'PY'
import re, sys
root, work, e, old, new = sys.argv[1:6]
f = 'POSITIONS.md' if e.startswith('P-') else 'FACTS.md'
line = re.search(rf'^- {e} .*$', open(f'{root}/explorations/coordinator/{f}').read(), re.M).group(0)
assert line.count(old) == 1, (e, old)
open(f'{work}/step6.md', 'w').write(line.replace(old, new) + '\n')
PY
python3 $T/record.py set $E "$WORK/step6.md" --by "$BY" --note "$NOTE6" --root "$ROOT"
# 7. The judges' lines "For the chunks that follow". Chunk integers has landed with F-331 at its base text:
#    its pointer "F-299 counts the bindings" becomes F-32, the count's entry now; nothing else in its line.
python3 -I - "$ROOT" "$WORK" <<'PY'
import re, sys
root, work = sys.argv[1:3]
t = open(f'{root}/explorations/coordinator/FACTS.md').read()
line = re.search(r'^- F-331 .*$', t, re.M).group(0)
assert line.count('F-299 counts the bindings.') == 1
open(f'{work}/f331.md', 'w').write(line.replace('F-299 counts the bindings.', 'F-32 counts the bindings.') + '\n')
PY
python3 $T/record.py set F-331 "$WORK/f331.md" --by "$BY" --note 'the count of the bindings moved from F-299 to F-32 (the chunk natives); the pointer repointed, nothing else' --root "$ROOT"
#    Where chunk numerals has landed and F-123 holds F-328's claims 3 and 4 (numerals' judgement, G7, and this
#    chunk's judgement, "For the chunks that follow"): cut claim 3's sentence and claim 4's words from F-328,
#    keep claim 5 in the frame that this chunk's judge gives, and repoint the two live lines that cite F-328
#    for them (PLAN.md:85, the one library's Object printing by ilkName; sources.md:1089, walk's ilk naming).
python3 -I - "$ROOT" "$WORK" <<'PY'
import re, sys
root, work = sys.argv[1:3]
facts = open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(n):
    m = re.search(rf'^- {n} .*$', facts, re.M)
    return m.group(0) if m else ''
if not ('`Object.asString` is `self.ilkName`' in entry('F-123') and 'ilk names each type by its own name' in entry('F-123')):
    open(f'{work}/f328.wait', 'w').write('numerals')
    sys.exit(0)
old3 = '`Object.asString` is `self.ilkName`. '
old4 = ("Walk's ilk names each type by its own name, also inside static arguments, tuples and arrows "
        "(`interpreter/glue/prim/ObjectPrims.java`): `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64` are objects of those names "
        "(F-379), and a string object keeps its own name, though walk instantiates a generic at its trait (F-344).")
new5 = ("Walk's ilk gives `ZZ32`, `ZZ64`, `ZZ`, `NN64` and `RR64`, objects of those names (F-379), their own names, "
        "and a string object its own name, though walk instantiates a generic at its trait (F-344).")
line = entry('F-328')
assert line.count(old3) == 1 and line.count(old4) == 1, 'F-328 is not as final.apply writes it'
open(f'{work}/f328.md', 'w').write(line.replace(old3, '').replace(old4, new5) + '\n')
for f, old, new in [('explorations/coordinator/PLAN.md', "prints by `ilkName` (R-321; F-328)", "prints by `ilkName` (R-321; F-123)"),
                    ('.claude/skills/fortress-repo/references/sources.md', "say `Int`. F-328, P-167,", "say `Int`. F-123, P-167,")]:
    t = open(f'{root}/{f}').read()
    assert t.count(old) == 1, (f, old)
    open(f'{root}/{f}', 'w').write(t.replace(old, new))
print('step 7: F-328\'s claims 3 and 4 cut (F-123 holds them), claim 5 kept; PLAN.md:85 and sources.md:1089 repointed to F-123')
PY
if [ ! -f "$WORK/f328.wait" ]; then
    python3 $T/record.py set F-328 "$WORK/f328.md" --by "$BY" --note 'claims 3 and 4 (Object.asString is self.ilkName; the ilk names each type by its own name) cut, since F-123 holds them (the chunk numerals); claim 5 kept in the frame of natives judgement.md' --root "$ROOT"
fi
#    Every other line waits for its other chunk: report each whose receiver now holds the claim.
python3 -I - "$ROOT" <<'PY'
import re, sys
root = sys.argv[1]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(n):
    m = re.search(rf'^- {n} .*$', now, re.M)
    return m.group(0) if m else ''
owed = []
for words, giver, recv, chunk in [('Escape analysis then removes every temporary box', 'F-301', 'F-11', 'runtime'),
                                  ('`Object.asString` is `self.ilkName`', 'F-328', 'F-123', 'numerals'),
                                  ('The compiled transaction keys an element of `FortressArrayStore`', 'F-333', 'F-351', 'runtime'),
                                  ('`LEXICO` at `Unordered` follows the specification', 'F-421', 'F-92', 'arrays')]:
    if words in entry(recv) and words in entry(giver):
        owed.append(f'{giver}: "{words} ..." now stands in {recv} (chunk {chunk}): cut it from {giver} by judgement.md\'s '
                    f'words, "For the chunks that follow" (for F-328, keep claim 5 as its own sentence), and repoint its citers')
print('step 7: F-331 repointed; ' + ('nothing else owed yet' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
python3 $T/ledger.py check --root "$ROOT"
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/natives/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md'
echo '  explorations/coordinator/tools/plan-consolidate/brief-A.md explorations/coordinator/tools/plan-consolidate/brief-common.md'
echo '  explorations/coordinator/tools/revival-page/update.py explorations/coordinator/tools/revival-page/README.md'
echo '  .claude/skills/fortress-repo/references/interpreter.md'
if [ "$HOLD_G3" != 1 ] || [ ! -f "$WORK/f328.wait" ]; then echo '  .claude/skills/fortress-repo/references/sources.md'; fi
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/natives/ explorations/coordinator/overnight-2026-12-04/tests/natives/'
