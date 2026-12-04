#!/usr/bin/env bash
# Apply the re-sort's chunk "harness" (runs/chunks/harness/, its run from 832988d7c) to the record of the
# tree ROOT, as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K
# check's reading (gate.md beside this file): the judge's final.add, final.rewrite, final.apply and
# final-repoint.md as written. F-283, which the judge holds (its new text cites the skill that cites it),
# keeps its old line, as final.apply already leaves it out; F-107 stands as it is, with no line. The claims
# that come in from the givers outside the chunk, F-9's claims 6 and 7 (chunk runtime) into F-7 and F-416's
# claim 8 (chunk classes) into the new entry, stay in their givers until those chunks land; the givers are not
# written here. HOLD below takes out the blocks of an entry that a later ruling holds (F-112 and F-162, by the
# Fable ruling, judge/FJ-harness.md, set by the applier; with both held, the five repoints are skipped); a held
# F-17 takes its new row out with it. Tried by K on a scratch worktree of main at f59dbae34 (the chunks
# integers and comprises landed); the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood
# at the run's start commit 832988d7c, if the new row is already in the ledger, or if a pointer of the new
# lines names an entry that is gone from ROOT's FACTS (a chunk landed since retired it): then adjust the
# judge's files to main as A-apply.md, step 2, and the README's step 0 say. It warns, and goes on, where a
# giver (F-9, F-416) changed since the start. It prints, last, step 7 of the README: each line of the
# judgement's "For the chunks that follow" whose other chunk has landed by then, read in the record. It runs
# no check that needs a commit: the applier's chain then runs record.py check --base <head before>,
# ledger.py landing-check <head before> and check-index.sh. It commits nothing; the paths to commit are
# printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/harness
START=832988d7c
HOLD='F-112 F-162'           # entries held by a ruling on this chunk: the Fable ruling's (judge/FJ-harness.md), set by the applier
WORK=$MAIN/tmp/overnight-12-04/apply-harness.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools

# The repoints of final-repoint.md, by their words (their line numbers may move); each must occur once.
S=.claude/skills/fortress-repo/references/sources.md
cat > "$WORK/repoints.tsv" <<TSV
$S	FACTS "The test corpora cite the specification by file and section, never by line"; renamed section rule	the one-time strip of \`.tex\` line numbers, commit \`dc0eee2fe\`; renamed section rule
$S	- apis/*.tex circular: FACTS "The test corpora cite the specification by file and section ..." (the generated-file note).	- apis/*.tex circular: \`Specification/library/default-libraries.tex:27,39\`; \`Specification/fortress/build.xml:42\`.
$S	- Citing: FACTS "The test corpora cite ..."; the manual "Shared prefix".	- Citing: the one-time strip of \`.tex\` line numbers, commit \`dc0eee2fe\`; the manual "Shared prefix".
$S	the test corpora cite by section, never by line (FACTS).	the test corpora cite by section, never by line (commit \`dc0eee2fe\`).
$S	so cite the \`.fsi\` file: FACTS "Citing \`Specification/library/apis/*.tex\` as an independent standard is circular."; \`Specification/library/default-libraries.tex:27,39\`	so cite the \`.fsi\` file: \`Specification/library/default-libraries.tex:27,39\`
TSV
# The five repoints serve only the removals of F-112 and F-162: with both held (judge/FJ-harness.md), none applies.
case " $HOLD " in *' F-112 '*) case " $HOLD " in *' F-162 '*) : > "$WORK/repoints.tsv" ;; esac ;; esac

# 0. The apply file without the held entries; then the guard, before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" "$HOLD" <<'PY'
import re, subprocess, sys
chunk, root, start, work, hold = sys.argv[1:6]
HOLD = set(hold.split())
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
    m = re.match(r'- (F-\??\d+) ', l)
    if m or re.match(r'(merge|remove|move|note) ', l):
        n = m.group(1) if m else l.split()[1]
        skip = n in HOLD
    elif l.startswith('<!--') or l.startswith('## '):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
assert not [h for h in HOLD if re.search(rf'^(- {re.escape(h)} |remove {re.escape(h)}$)', apply, re.M)], 'a held entry is still written'
ROW = 'F-17' not in HOLD                     # final.add's one row (R-?1) is F-17's
if not ROW:
    assert 'R-?1' not in apply, 'R-?1 left in the apply file while its row is held'
open(f'{work}/held.apply', 'w').write(apply)
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^remove (F-\d+)$', apply, re.M))
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
if ROW and 'leave the bytecode cache with no jar, though the analysis caches fill' in led_now:
    bad.append('the new row of final.add (already in the ledger)')
nrep = 0
for line in open(f'{work}/repoints.tsv'):
    f, old, new = line.rstrip('\n').split('\t')
    nrep += 1
    if at(f).count(old) != 1 or open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old[:60]}..." in {f}')
# Every pointer of the new lines must name an entry that ROOT's FACTS still holds, and none a removed one.
removed = set(re.findall(r'^remove (F-\d+)$', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l[l.index(' ', 2):])}
gone = sorted((p for p in cited if entry(facts_now, p) is None or p in removed), key=lambda x: int(x[2:]))
bad += [f'{p} (cited, gone from FACTS: repoint by the landed chunk\'s judge)' for p in gone]
# Nothing else in FACTS, POSITIONS or the ledger may point to a removed entry.
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
for r in sorted(removed):
    rest = re.sub(rf'^- {r} .*$', '', facts_now, flags=re.M)
    if re.search(rf'\b{r}\b', rest + pos_now + led_now):
        bad.append(f'{r} (removed, still cited in FACTS, POSITIONS or the ledger)')
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + '; '.join(bad))
warn = [n for n in ('F-9', 'F-416') if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print(f'apply.sh: warning: changed since {start} (their chunks landed?), see step 7 below: ' + ', '.join(warn))
print(f'guard: held {", ".join(sorted(HOLD)) or "nothing beyond the judge"}; {len(names)} entries, {len(rows)} rows '
      f'and {nrep} repoints as at {start}; {len(cited)} pointers resolve; '
      + ('one row to add' if ROW else 'no row to add (held with F-17)'))
PY

# 1. final.add: the one new row, F-17's, in "14. Contracts, tests and tools"; its label R-?1 becomes its number.
if grep -q 'R-?1' "$CHUNK/final.rewrite" "$CHUNK/final-repoint.md"; then echo "apply.sh: R-?1 outside final.apply" >&2; exit 1; fi
if grep -q 'R-?1' "$WORK/held.apply"; then
    python3 -I - "$CHUNK" "$WORK" <<'PY'
import re, sys
chunk, work = sys.argv[1:3]
add = open(f'{chunk}/final.add').read()
sec = re.search(r'^## (.+)$', add, re.M).group(1).strip()
line = [l for l in add.splitlines() if l.startswith('| ? |')]
assert len(line) == 1 and '<!-- R-?1 -->' in add, 'final.add: one row, labelled R-?1'
open(f'{work}/row-1.md', 'w').write(line[0] + '\n')
open(f'{work}/row-1.section', 'w').write(sec)
PY
    OUT=$(python3 $T/ledger.py add "$WORK/row-1.md" --section "$(cat "$WORK/row-1.section")" --root "$ROOT")
    echo "$OUT"
    N=$(printf '%s\n' "$OUT" | sed -n 's/^row \([0-9]\+\), in .*/\1/p' | head -1)
    [ -n "$N" ] || { echo "apply.sh: no row number in ledger.py add's output" >&2; exit 1; }
    sed "s/R-?1\b/R-$N/g" "$WORK/held.apply" > "$WORK/harness.apply"
    if grep -q 'R-?1' "$WORK/harness.apply" || ! grep -q "(R-$N, " "$WORK/harness.apply"; then
        echo "apply.sh: the label R-?1 not replaced by R-$N" >&2; exit 1; fi
else
    cp "$WORK/held.apply" "$WORK/harness.apply"
fi
# 2. final.rewrite: R-18, R-122, R-440 and R-746, each with its entry number cut.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply: 21 entry lines (F-107 has none, F-283 is held), F-112 and F-162 removed, and the new entry
#    F-?1 (F-416's claim 8, the parser's folder) added in "The harness and the gate".
OUT=$(python3 $T/record.py apply "$WORK/harness.apply" --by 'the re-sort, chunk harness' --root "$ROOT")
echo "$OUT"
NEW=$(printf '%s\n' "$OUT" | sed -n 's/^\(F-[0-9]\+\): added.*/\1/p' | head -1)
if [ -z "$NEW" ]; then echo "apply.sh: record.py apply added no entry for F-?1" >&2; exit 1; fi
echo "apply.sh: the new entry F-?1 is $NEW: in judgement.md's lines and the classes chunk's line for F-416's claim 8, F-?1 means $NEW"
# 4. final-splits: none. 5. final-repoint.md: five lines of the skill's sources.md, in place; its part for the
#    applier: none.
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
print(f'written: {sum(1 for _ in open(rp))} repoints in {len(texts)} file')
PY
# 6. The checks that need no commit.
python3 $T/ledger.py check --root "$ROOT"
# 7. judgement.md's "For the chunks that follow": report each line whose other chunk has landed by now, read
#    in the record, for the applier to act on as the README's step 7 says.
python3 -I - "$ROOT" "$START" "${NEW:-F-?1}" <<'PY'
import re, subprocess, sys
root, start, new = sys.argv[1:4]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
pos = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
owed = []
if entry(now, 'F-9') != entry(then, 'F-9'):
    owed.append('F-9 changed since ' + start + ' (chunk runtime landed?): cut from F-9 its sentence kept for F-7 '
                '(from "Walk cannot do so as it stands" or "and walk cannot do so as it stands" to "(R-833)."), '
                'and repoint P-12\'s "F-9 and F-290 say what walk and the library lack" to F-7 for walk\'s lack '
                '(F-7 and F-290), its number only' + ('' if 'CoercionInvocation' in entry(now, 'F-9') else
                '; F-9 no longer holds the sentence: check that F-7 does'))
if entry(now, 'F-416') != entry(then, 'F-416'):
    owed.append('F-416 changed since ' + start + f' (chunk classes landed?): cut from F-416 "`RatsUtil.getTempDir` deletes its '
                '`fortress<random>rats` folder by a shutdown hook, so only a JVM killed without its hooks, as by `timeout -k`, '
                'leaves one." and "; for the parser\'s folder, `syntax_abstractions/rats/RatsTempDirJUTest.java`", '
                f'which {new} now holds')
print('step 7: ' + ('nothing owed yet (runtime and classes have not landed)' if not owed else 'owed:\n  ' + '\n  '.join(owed)))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/harness/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/harness/ explorations/coordinator/overnight-2026-12-04/tests/harness/'
