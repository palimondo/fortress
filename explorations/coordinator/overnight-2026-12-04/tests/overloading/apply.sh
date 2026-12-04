#!/usr/bin/env bash
# Apply the re-sort's chunk "overloading" (runs/chunks/overloading/, run from 832988d7c) to the record of the tree
# ROOT, as the clarity workflow's README says ("After a chunk of the re-sort"), with the K check's verdict (gate.md
# beside this file) and the seven checks of judge/R07-pilot-2.md, section 5. The judge applied every group and held
# nothing; K holds the entries in HOLD below, whose old lines stay (gate.md, "The holds"). With F-375 held, F-379's
# claims 7 and 8 (chunk integers) stay in F-379. Everything else is the judge's: final.add (R-?1, R-?2),
# final.rewrite (R-416, R-539, R-936, R-499, R-572), final-splits/F-281 (the new imports entry), final.apply (F-245
# merged into F-281, F-292 into F-296, the new entry F-?1 in "Landed semantics") and final-repoint.md's five lines.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# Since the run started, integers, comprises, the pilot (inference), numerals, harness, classes, export and arrays
# landed. The script follows their judges' lines, not holds (R07 item 7). Before writing: in the apply file, F-253's pointer
# to F-248 becomes F-242's and F-296's to F-289 F-111's, as record.py merge made them on main (the pilot's and
# export's lines), and F-296's "(F-400)" for the checker's refusal of an override that overrides nothing becomes
# "(F-88)", which holds it since classes landed (classes' final-repoint.md, its line on F-292); the guard reads the
# start commit's lines with the same pointers. After the apply (step 7), by record.py set, each giver's sentence is
# cut by its words once its taker states the claim: F-76's on R-559 and R-487 (F-386, F-72: comprises), F-281's on
# `selfComprised` (F-251: comprises, with sources.md's line on it) and on the export check (F-282: export), F-403's
# three `AplCore` sentences (the imports entry: integers), F-416's chain operator with its test clause (F-?1:
# classes), F-403's pointer to F-416 for it made F-?1's, and F-379's load-check sentence only if F-375 is applied.
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood at the
# start commit with those pointers: then adjust it to main as A-apply.md, step 2, says. It prints, last, the line
# for arrays (owed or waiting) and the one for F-403's held line. It runs no check that needs a commit: the applier's chain runs record.py check --base
# <head before>, ledger.py landing-check <head before> and check-index.sh after it. It commits nothing; the paths
# to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/overloading
START=832988d7c
WORK=$MAIN/tmp/overnight-12-04/apply-overloading.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
BY='the re-sort, chunk overloading'
HOLD='F-277 F-375'          # K's holds (gate.md); a Fable ruling on the chunk overrides them

# 0. The apply file without K's holds, its pointers as main has them; the split's files; the guard.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" "$HOLD" <<'PY'
import re, subprocess, sys
chunk, root, start, work, hold = sys.argv[1:6]
HOLD = set(hold.split())
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    if m or re.match(r'(merge|remove|move|note) ', l) or l.startswith('## ') or re.match(r'- F-\?\d ', l):
        skip = bool(m and m.group(1) in HOLD)
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
lines = res
assert not [h for h in HOLD if any(re.match(rf'(- {h} |merge {h} |remove {h}$)', l) for l in lines)], 'a held entry is still written'
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def adjust(n, old, new, why):
    """In entry n's new line, old becomes new once; its note says why."""
    i = [k for k, l in enumerate(lines) if l.startswith(f'- {n} ')]
    assert len(i) == 1 and lines[i[0]].count(old) == 1, (n, old)
    lines[i[0]] = lines[i[0]].replace(old, new)
    assert lines[i[0] + 1].startswith('  by: '), n
    lines[i[0] + 1] += f'; at the apply, {why}'
# Pointers that the landed chunks' merges moved on main: the new lines follow them.
RENAMES = [('F-253', 'F-248', 'F-242', "the pilot's merge of F-248 into F-242"),
           ('F-296', 'F-289', 'F-111', "export's merge of F-289 into F-111")]
renamed = []
for n, old, new, how in RENAMES:
    if entry(facts_now, old) is None and entry(facts_now, new) is not None:
        adjust(n, f'({old})', f'({new})', f'"({old})" made "({new})", as {how} made it on main')
        renamed.append((n, old, new))
f88 = entry(facts_now, 'F-88') or ''
if 'has the modifier override and does not override any inh' in f88:
    adjust('F-296', 'which the checker refuses (F-400)', 'which the checker refuses (F-88)',
           '"(F-400)" for the checker\'s refusal of an override that overrides nothing made "(F-88)", which holds it '
           'since classes landed (runs/chunks/classes/final-repoint.md, its line on F-292)')
    renamed.append(('F-296', 'F-400', 'F-88'))
apply = '\n'.join(lines)
open(f'{work}/overloading.apply', 'w').write(apply + '\n')
open(f'{work}/facts.before', 'w').write(facts_now)      # step 7 reads which chunks had landed before this apply
# The split's files: one line each, as record.py split takes them; their provenance goes as --note.
for f in ('kept.md', 'new-1.md'):
    ls = [l for l in open(f'{chunk}/final-splits/F-281/{f}').read().split('\n') if l.strip()]
    assert len(ls) == 1, f'{f}: {len(ls)} lines'
    open(f'{work}/{f}', 'w').write(ls[0] + '\n')
# The guard: each entry that the apply or the split writes, merges or repoints, as at the start commit but for
# the pointers that a landed chunk's merge moved.
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | set(re.findall(r'^(?:merge|remove) (F-\d+)', apply, re.M)) \
      | set(re.findall(r'^merge F-\d+ into (F-\d+)', apply, re.M)) | {'F-281'}
def as_then(n):
    t = entry(facts_then, n)
    for m, old, new in renamed:
        if m == n and t and f'({old})' in t:
            t = t.replace(f'({old})', f'({new})')
    return t
bad = [n for n in sorted(names, key=lambda s: int(s[2:])) if as_then(n) != entry(facts_now, n)]
for opening in ('An import adds an api\'s declarations of a name to the importing unit\'s overload set',
                'Under walk, an operator that nothing declares, used in a chain such as'):
    if opening in facts_now:
        bad.append(f'the new entry "{opening[:40]}..." (already in FACTS)')
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
for words in ("a generic method that an object declares, called with an argument outside its written bound",
              "two generic overloads of one name whose static parameters agree in name, kind and bounds share"):
    if words in led_now:
        bad.append(f'the new row "{words[:40]}..." (already in the ledger)')
K, S = 'explorations/coordinator/tools/orientation/regression/key.md', '.claude/skills/fortress-repo/references/sources.md'
R = [(K, 'F-292; R-650 and R-653'), (K, 'in the library (F-81, F-245).'), (K, 'for the scope, F-281, F-81, F-245 and R-584'),
     (S, 'from batch 17\'s review, finding 5; FACTS F-26 and F-252.'), (S, 'unchecked at load, F-26, F-252 and ledger R-780'),
     (S, 'R-814, F-281, `process-engineering/record-landing-replay-24.md`')]
bad += [f'{f}: "{w}"' for f, w in R if open(f'{root}/{f}').read().count(w) != 1]
if bad:
    sys.exit(f'apply.sh: changed since {start}, adjust as A-apply.md step 2 says: ' + ', '.join(bad))
print(f'guard: {len(names)} entries and {len(rows)} rows as at {start}'
      + ''.join(f', {n} with {o} made {w}' for n, o, w in renamed)
      + f'; {len(R)} repointed lines once each; held: {", ".join(sorted(HOLD)) or "none"}')
PY

# 1. final.add: R-?1 and R-?2, in "4. Operators and overloading under walk"; their labels replaced in the apply file.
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
assert sorted(nums) == ['R-?1', 'R-?2'], nums
text = open(f'{work}/overloading.apply').read()
text = re.sub(r'R-\?(\d+)\b', lambda m: 'R-' + nums['R-?' + m.group(1)], text)
assert 'R-?' not in text
open(f'{work}/overloading.apply', 'w').write(text)
PY
if grep -q 'R-?' "$CHUNK/final.rewrite" "$CHUNK/final-repoint.md" "$CHUNK"/final-splits/F-281/*.md; then
    echo "apply.sh: a row label outside final.apply" >&2; exit 1; fi

# 2. final.rewrite: R-416, R-539, R-936, R-499 and R-572, each with its entry numbers cut.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"

# 4, before 3 (the judge's order): the split of F-281. The dry run lists every citation of F-281; sources.md's line
#    on R-814 takes the new imports entry's number, as the split's repoint.md says; every other keeps F-281.
NOTE='the re-sort, chunk overloading (runs/chunks/overloading/final-splits/F-281): F-281 keeps the operator check, the export check (for chunk export) and the selfComprised reading (for chunk comprises), both cut by step 7 once their takers state them; the new entry takes the imports: F-281 claims 5 to 7 with R-813 and R-814, F-155 claim 5 without its last sentence, F-403 claims 7 to 9 (chunk integers), and R-1147'
python3 $T/record.py split F-281 "$WORK/kept.md" "$WORK/new-1.md" --dry-run --by "$BY" --note "$NOTE" --root "$ROOT" \
    > "$WORK/repoint.txt"
python3 -I - "$WORK/repoint.txt" "$ROOT" <<'PY'
import re, sys
path, root = sys.argv[1:3]
text = open(path).read()
new = re.search(r'^# record\.py split F-281: .*?; (F-\d+) new, from ', text, re.M).group(1)
src = open(f'{root}/.claude/skills/fortress-repo/references/sources.md').read().split('\n')
out, done = [], 0
for l in text.split('\n'):
    m = re.match(r'(\.claude/skills/fortress-repo/references/sources\.md):(\d+) keep 281$', l)
    if m and 'R-814, F-281, `process-engineering/record-landing-replay-24.md`' in src[int(m.group(2)) - 1]:
        l = f'{m.group(1)}:{m.group(2)} {new[2:]}'; done += 1
    out.append(l)
assert done == 1, f"sources.md's line on R-814 found {done} times in the dry run"
open(path, 'w').write('\n'.join(out))
print(f'split repoint file: sources.md (R-814) -> {new}; '
      f'{sum(1 for l in out if l.endswith(" keep 281"))} citations of F-281 kept')
PY
python3 $T/record.py split F-281 "$WORK/kept.md" "$WORK/new-1.md" --repoint "$WORK/repoint.txt" \
    --by "$BY" --note "$NOTE" --root "$ROOT"

# 3. final.apply without the holds: the entry lines, F-245 merged into F-281 (its line the split's), F-292 into
#    F-296, and F-?1 added in "Landed semantics". record.py merge repoints F-81's, F-276's and F-278's "F-245".
python3 $T/record.py apply "$WORK/overloading.apply" --by "$BY" --root "$ROOT"

# 5. final-repoint.md, in place, by their words.
python3 -I - "$ROOT" <<'PY'
import sys
root = sys.argv[1]
K, S = 'explorations/coordinator/tools/orientation/regression/key.md', '.claude/skills/fortress-repo/references/sources.md'
R = [(K, 'F-292; R-650 and R-653', 'F-296; R-650 and R-653'),
     (K, 'in the library (F-81, F-245).', 'in the library (F-81).'),
     (K, 'for the scope, F-281, F-81, F-245 and R-584', 'for the scope, F-281, F-81 and R-584'),
     (S, 'from batch 17\'s review, finding 5; FACTS F-26 and F-252.', 'from batch 17\'s review, finding 5; FACTS F-26.'),
     (S, 'unchecked at load, F-26, F-252 and ledger R-780', 'unchecked at load, F-26 and ledger R-780')]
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

# 7. The lines "For the chunks that follow" of this chunk and of the chunks landed before it (R07 item 7): each cut
#    whose taker states the claim on this tree is done here by record.py set; each other line is printed.
python3 -I - "$ROOT" "$START" "$WORK" "$HOLD" <<'PY'
import re, subprocess, sys
root, start, work, hold = sys.argv[1:5]
HOLD = set(hold.split())
F = f'{root}/explorations/coordinator/FACTS.md'
def now():
    return open(F).read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
def number(opening):
    m = re.search(r'^- (F-\d+) \*\*' + re.escape(opening), now(), re.M)
    return m.group(1) if m else None
def cut(giver, pieces, taker, taker_words, note):
    """Each (old, new) piece of the giver's line replaced, once the taker states taker_words."""
    line = entry(now(), giver)
    if pieces[0][0] not in line:
        return f'{giver}: "{pieces[0][0][:50]}..." is not there; nothing done'
    if taker_words not in entry(now(), taker):
        return f'{giver}: waits, {taker} does not state "{taker_words[:50]}..." on this tree'
    new = line
    for old, rep in pieces:
        assert new.count(old) == 1, (giver, old)
        new = new.replace(old, rep)
    open(f'{work}/{giver}.md', 'w').write(new + '\n')
    r = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/record.py', 'set', giver, f'{work}/{giver}.md',
                        '--by', 'the re-sort, chunk overloading, step 7', '--note', note, '--root', root],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'apply.sh, step 7: record.py set {giver} refused:\n{r.stdout}{r.stderr}')
    return r.stdout.strip()
J = 'runs/chunks/overloading/judgement.md, "For the chunks that follow"'
done = []
# comprises: F-76's claims 6 and 7 (F-386, F-72); F-281's claim 8 (F-251), with sources.md's line on it.
done.append(cut('F-76', [(' On the compiled path, a generic declaration instantiated at an intersection type dies as it loads (R-559).', '')],
                'F-386', 'A generic declaration instantiated at an intersection type dies as it loads (R-559).',
                f'claim 6 (R-559) cut: F-386 states it, the chunk comprises having landed ({J})'))
done.append(cut('F-76', [(' The checker checks a `comprises` clause only at the closed trait\'s immediate subtypes, so a type in another component below a generic subtrait escapes it (R-487).', '')],
                'F-72', 'escapes it, the hole that P-44 leaves (R-487)',
                f'claim 7 (R-487) cut: F-72 states it, the chunk comprises having landed ({J})'))
done.append(cut('F-281', [(' Outside its trait, a self type whose `comprises` clause lists types at a `where`-clause variable is read as the trait type (`TypeAnalyzer.selfComprised`), so `AnyList`\'s `||` is checked.', '')],
                'F-251', '(`TypeAnalyzer.selfComprised`)',
                f'claim 8 (selfComprised) cut: F-251 states it, the chunk comprises having landed ({J})'))
S = f'{root}/.claude/skills/fortress-repo/references/sources.md'
s, w = open(S).read(), 'the self type read as the trait type outside the trait, F-281,'
if w in s and '(`TypeAnalyzer.selfComprised`)' in entry(now(), 'F-251') and 'selfComprised' not in entry(now(), 'F-281'):
    assert s.count(w) == 1
    open(S, 'w').write(s.replace(w, 'the self type read as the trait type outside the trait, F-251,'))
    done.append('sources.md: "the self type read as the trait type outside the trait", F-281 made F-251')
# export: F-281's claim 4 (F-282).
done.append(cut('F-281', [(' The export check reads every operator too, each under its declared name only (F-287).', '')],
                'F-282', 'It reads every top-level operator under its declared name (F-287).',
                f'claim 4 (the export check) cut: F-282 states it, the chunk export having landed ({J})'))
# integers: F-403's claims 7 to 9 (the imports entry); F-379's 7 and 8 (F-375), unless F-375 is held.
imports = number("An import adds an api's declarations of a name")
done.append(cut('F-403', [(' Under walk, a program that imports the APL experiments\' `AplCore` gets its infix `≡` and prefix `≢` over `RR64` and arrays in one overload set with the library\'s two: its own calls give the values that they gave without the library\'s two, and `t ≡ f` and `t ≢ f` of two booleans print `false` and `true`. No gated program and no line of microGPT imports `AplCore`. That one overload set is the one that P-181 asks: every visible declaration of the name.', '')],
                imports, 'a program that imports the APL experiments\' `AplCore` gets its infix',
                f'claims 7 to 9 (AplCore in one overload set) cut: {imports}, the imports entry, states them since the chunk overloading landed (runs/chunks/integers/judgement.md, "For the chunks that follow"); the tests and the detail stay'))
if 'F-375' not in HOLD:
    done.append(cut('F-379', [(' Walk\'s load check reads pairs over the five as over objects: a valid generic-beside-plain pair at `ZZ64` loads, and so do two kinds of invalid pair: a plain declaration with no written return type beside a generic one (R-1044), and two plain lists whose more specific one returns a type not below the other\'s, against the Subtype Rule, such as `f(x: Number): ZZ32` beside `f(x: ZZ64): String` (R-697).', '')],
                    'F-375', 'so `f(x: Number): ZZ32` beside `f(x: ZZ64): String` loads, against the Subtype Rule (R-697)',
                    'claims 7 and 8 (the load check over the five) cut: F-375 states them since the chunk overloading landed (runs/chunks/integers/judgement.md, "For the chunks that follow")'))
else:
    done.append('F-379: keeps its load-check sentence, F-375 being held')
# classes: F-416's claim 7 and its test clause (F-?1); F-403's pointer to F-416 for it.
approx = number('Under walk, an operator that nothing declares, used in a chain')
done.append(cut('F-416', [(' Under walk `x APPROX y` with no `APPROX` declared is refused at load, as the compiled path refuses it statically: \'Operator APPROX is not defined.\'', ''),
                          ('; for the chain operator, `tests/UndeclaredChainOperatorWalk.fss`.', '.')],
                approx, "'Operator APPROX is not defined.'",
                f'claim 7 (an undeclared chain operator refused at load) cut with its test: {approx} states it, the chunk overloading having landed (runs/chunks/classes/judgement.md, "For the chunks that follow")'))
done.append(cut('F-403', [('is refused at load under walk (F-416)', f'is refused at load under walk ({approx})')],
                approx, "'Operator APPROX is not defined.'",
                f'the pointer for the undeclared APPROX made {approx}, which holds the claim since the chunk overloading landed (runs/chunks/classes/judgement.md, "For the chunks that follow")'))
print('step 7, done:\n  ' + '\n  '.join(done))
# The lines that wait for a chunk not landed before this apply, or owed if it had.
t = open(f'{work}/facts.before').read()
waits = []
for other, chunk, landed_what, waiting_what in [
    ('F-81', 'arrays', 'nothing: the arrays apply wrote F-81, F-276 and F-278 without "F-245", and its line on F-245\'s pointer '
                       'to F-276 is moot with F-245 merged (runs/chunks/arrays/judgement.md, "For the chunks that follow")',
                       'record.py merge made the arrays entries\' "F-245" "F-281" (F-81, F-276, F-278); the arrays apply '
                       'replaces those three lines whole, with no such pointer; if it holds one, its applier cuts that pointer')]:
    landed = entry(t, other) != entry(then, other)
    waits.append(f'{other} ' + (f'changed since {start} (chunk {chunk} landed): owed: {landed_what}' if landed
                                else f'as at {start} (chunk {chunk} not landed): waits: {waiting_what}'))
waits.append('F-403: when integers\' hold on F-403 is released, its new line drops the three AplCore sentences and cites the '
             'chain operator\'s new entry, as its old line does after this step')
print('step 7, waiting or owed:\n  ' + '\n  '.join(waits))
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs) and tests/overloading/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/tools/orientation/regression/key.md .claude/skills/fortress-repo/references/sources.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/overloading/ explorations/coordinator/overnight-2026-12-04/tests/overloading/'
