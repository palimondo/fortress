#!/usr/bin/env bash
# Apply the re-sort's chunk "runtime" (runs/chunks/runtime/, run from 832988d7c) to the record of the tree ROOT,
# as the clarity workflow's README says ("After a chunk of the re-sort", steps 0 to 7), with the K check's
# reading (gate.md beside this file): the judge's final.add, final.rewrite and final-repoint.md as written, and
# its final.apply without F-352's block. K holds no entry. F-373 and F-374, whose new texts drop "the curator
# has not decided" (R07's section 5, items 1 and 5), apply: the test of decisions shows their readers unaffected
# (gate.md, gate 1). F-352's new line, its claim 8 alone, is not written: the chunk classes has landed, F-391
# states that claim (with the search's four apis, where F-352's new line names three, gate 5), and step 7 retires
# F-352 now, from its old line, as merged into F-396 with F-396's line unchanged, as the judge's line says.
# Step 7, by the judges' lines, now that harness, classes and export have landed (R07's section 5, item 7): F-9's
# sentence for F-7 is cut from F-9 and P-12's "F-9 and F-290" cites F-7; F-352 is retired into F-396 (the merge
# repoints P-33); F-396's QQ sentence, F-408's, is cut; F-414's tuple-typed var and its test, F-117's now, and
# F-181's array comprehension, the new row's, are cut from those givers. Natives has not landed: F-301's and
# F-333's claims, now in F-11 and F-351, stay in them and the script reports their lines last.
# A Fable ruling that holds F-373 or F-374 after all adds it to HOLD below; F-374's four repoints stay out with it.
# Adjusted to main at 728f85df4 (integers, comprises, the pilot, numerals, harness, classes, export and arrays
# landed since the start): PLAN.md:12 reads "F-358, F-388, F-379)" (integers), so its repoint keeps those;
# review-queue item 512 cites F-353, which this apply retires, so it is repointed (repoint.md missed it);
# PLAN.md:9 is the judge's repoint that repoint.md missed. Nothing is owed to integers, comprises, the pilot,
# numerals or arrays: none of their judges wrote a line for this chunk. Tried by K on scratch worktrees of main
# at 76dc3dead and, in this form, at 728f85df4; the applier runs it on main.
#
#   usage: apply.sh [ROOT]     ROOT: the checkout to write, default /home/user/fortress (main)
#
# It stops before writing anything if an entry, a row or a repointed line that it changes is not as it stood
# at the run's start (a repointed line: as main stood at 728f85df4), if the new row is in the ledger already, if
# a pointer of the new lines names an entry gone from ROOT's FACTS, or if a sentence that step 7 cuts is not
# once in its giver or its receiver does not hold it: then adjust as A-apply.md, step 2, says. It prints last
# the judges' lines that still wait on natives. It runs no check that needs a commit: the applier's chain runs
# record.py check --base <head before>, ledger.py landing-check <head before> and check-index.sh after it. It
# commits nothing; the paths to commit are printed last.
set -euo pipefail
ROOT=$(cd "${1:-/home/user/fortress}" && pwd)
MAIN=/home/user/fortress
CHUNK=$MAIN/explorations/coordinator/overnight-2026-12-04/runs/chunks/runtime
START=832988d7c
BY='the re-sort, chunk runtime'
WORK=$MAIN/tmp/overnight-12-04/apply-runtime.$$
mkdir -p "$WORK"; trap 'rm -rf "$WORK"' EXIT
cd "$ROOT"
T=explorations/coordinator/tools
export HOLD=''   # K holds none (gate.md); a ruling may add F-373 or F-374, nothing else

# 0. The apply file without the held entries, the repoints that go with what is applied, and the guard,
#    before anything is written.
python3 -I - "$CHUNK" "$ROOT" "$START" "$WORK" <<'PY'
import os, re, subprocess, sys
chunk, root, start, work = sys.argv[1:5]
HOLD = set(os.environ['HOLD'].split())
assert HOLD <= {'F-373', 'F-374'}, HOLD
SKIP = HOLD | {'F-352'}   # F-352's new line is not written: step 7 retires it from its old line (classes landed)
def at(path):
    return subprocess.run(['git', '-C', root, 'show', f'{start}:{path}'], capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else None
def row(t, n):
    m = re.search(rf'^\| {n} \|.*$', t, re.M)
    return m.group(0) if m else None
# Step 7's cuts, by the judges' lines (harness, classes and export landed): the entry, the words cut, what
# replaces them, the note. F-9 and F-396 are cut in their new lines, F-414 and F-181 in their lines on main.
STEP7 = [
    ('F-9', ' Walk cannot do so as it stands: it runs with type checking and the Scala checker off, the Java checker is gone'
            ' (`compiler/StaticChecker.java:228-229`), and it has no case for the `CoercionInvocation` nodes that the checker'
            ' inserts, by reading (R-833).', '',
     "the re-sort, chunk runtime, step 7: the sentence on why walk cannot run the checker as it stands (R-833) cut, "
     "since the chunk harness landed it in F-7; F-9 keeps its pointer to P-12"),
    ('F-396', " A call on `self` in `QQ comprises { Ratio }` takes `Ratio`'s declaration in every JVM (F-408).", '',
     "the re-sort, chunk runtime, step 7: the sentence on calls on self in QQ comprises { Ratio } cut, since the chunk "
     "export landed it in F-408"),
    ('F-414', ' The compiled path runs a local `var` of a tuple type: `var m: (Wide, ZZ32)` holds an assigned tuple and reads'
              ' it back. Tests: `compiler_tests/DuplicateExtendsEntry`, `TupleLocalVarCompiled`.',
     ' Test: `compiler_tests/DuplicateExtendsEntry`.',
     "the re-sort, chunk runtime, step 7: claim 3, a local var of a tuple type, cut with its test TupleLocalVarCompiled, "
     "since the chunk runtime landed both in F-117 (the classes judge's line)"),
    ('F-181', ' An array comprehension has no case either.', '',
     "the re-sort, chunk runtime, step 7: claim 8, the code generator's missing case for an array comprehension, cut, "
     "since the chunk runtime filed it as a new row beside R-50; no bare verdict kept (the runtime judge's line)")]
with open(f'{work}/step7.tsv', 'w') as f:
    for s in STEP7:
        f.write('\t'.join(s) + '\n')
HOLDS = [('F-7', 'and walk has no case for the `CoercionInvocation` nodes that the checker inserts, by reading (R-833)'),
         ('F-391', "The trait table's search of the prelude's four components for a bare name"),
         ('F-408', "the one library's calls on `self` in `QQ` take `Ratio`'s declarations")]
res, skip = [], False
for l in open(f'{chunk}/final.apply').read().split('\n'):
    m = re.match(r'- (F-\d+) ', l)
    if m or re.match(r'(merge|remove|move|note) ', l):
        skip = bool(m and m.group(1) in SKIP)
    elif l.startswith('<!--'):
        skip = False
    if not skip:
        res.append(l)
apply = '\n'.join(res)
assert not [h for h in SKIP if re.search(rf'^(- {h} |merge {h} |remove {h}$)', apply, re.M)], 'a skipped entry is still written'
open(f'{work}/held.apply', 'w').write(apply)
# The repoints, each by its words, once (final-repoint.md, "Lines to change", adjusted to main; the judge's
# PLAN.md:9; review-queue item 512, which cites F-353 and F-352, both retired here). P-33's "(F-352)" is
# repointed to F-396 by step 7's merge. Those of a held entry stay out with it.
S, K = '.claude/skills/fortress-repo/references/sources.md', 'explorations/coordinator/tools/orientation/regression/key.md'
P, Q = 'explorations/coordinator/PLAN.md', 'explorations/coordinator/review-queue.md'
R = [(S, 'class of both edited in both. F-396; F-353; `ProjectFortress/src-one', 'class of both edited in both. F-396; `ProjectFortress/src-one'),
     (P, 'about 200 s a gate, F-353)', 'about 200 s a gate, `compile-ladder/plan-31/probes/probe-y.md`, "Questions for the curator")'),
     (P, 'F-352, F-353, F-355, F-356, F-358, F-388, F-379)', 'F-396, F-355, F-356, F-358, F-388, F-379)'),
     (Q, 'Probe Y worked (F-353)', 'Probe Y worked (F-396)'),
     (Q, '; F-352, F-353; item 521.', '; F-396; item 521.'),
     (P, 'and no microGPT (F-352).', 'and no microGPT (F-358).'),
     (P, 'no other line of this phase holds (F-352; `compile-ladder/plan-31/probes/switch-rehearsal.md`, section 6)',
         'no other line of this phase holds (F-396; `compile-ladder/plan-31/probes/switch-rehearsal.md`, section 6)')]
if 'F-374' not in HOLD:
    R += [(S, '`spawn` stays. F-373, F-374; `compiler/codegen/CodeGen.java`', '`spawn` stays. F-373, F-351; `compiler/codegen/CodeGen.java`'),
          (S, 'as a later argument (R-322; F-373, F-374)', 'as a later argument (R-322; F-373, F-351)'),
          (K, 'compiling the block that holds `e` (F-374; R-875 fixed', 'compiling the block that holds `e` (F-351; R-875 fixed'),
          (K, 'for the scope, F-374 and R-875 (`compiler_tests/AtomicExprCompiled`)', 'for the scope, F-351 and R-875 (`compiler_tests/AtomicExprCompiled`)')]
with open(f'{work}/repoints.tsv', 'w') as f:
    for r in R:
        f.write('\t'.join(r) + '\n')
# The guard.
facts_then, facts_now = at('explorations/coordinator/FACTS.md'), open(f'{root}/explorations/coordinator/FACTS.md').read()
pos_now = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
names = set(re.findall(r'^- (F-\d+) ', apply, re.M)) | {a for pr in re.findall(r'^merge (F-\d+) into (F-\d+)', apply, re.M) for a in pr} \
      | {'F-352'}   # retired into F-396 at step 7, from its line at the start
bad = [n for n in sorted(names, key=lambda x: int(x[2:])) if entry(facts_then, n) != entry(facts_now, n)]
# Adjusted by the applier: the chunk sizes landed first and cut F-12's pointer to F-40 (merged into F-129), the
# cut that this chunk's F-12 line also makes (sizes' gate.md, "For the applier"); F-12 so changed passes.
F12CUT = ' (F-40, what a size costs at run time, whose sized loop pays the same check)'
if 'F-12' in bad and entry(facts_now, 'F-12') == entry(facts_then, 'F-12').replace(F12CUT, ''):
    bad.remove('F-12')
led_then, led_now = at('explorations/fortress-gap-ledger.md'), open(f'{root}/explorations/fortress-gap-ledger.md').read()
rows = re.findall(r'^\| *(\d+) *\|', open(f'{chunk}/final.rewrite').read(), re.M)
bad += [f'R-{n}' for n in rows if row(led_then, n) != row(led_now, n)]
if 'the code generator has no case for an array comprehension' in led_now:
    bad.append('the new row of final.add is in the ledger already')
for f, old, new in R:
    if open(f'{root}/{f}').read().count(old) != 1:
        bad.append(f'the repoint "{old}" in {f}')
if pos_now.count('those walls stand one behind another (F-352)') != 1:
    bad.append("P-33's pointer \"those walls stand one behind another (F-352)\"")
# Step 7's cuts and the receivers that hold them (harness, classes and export landed).
for n, words, new, note in STEP7:
    line = entry(apply, n) if n in ('F-9', 'F-396') else entry(facts_now, n)
    if (line or '').count(words) != 1:
        bad.append(f'{n} does not hold once the words that step 7 cuts: "{words[:60]}..."')
for n, words in HOLDS:
    if words not in (entry(facts_now, n) or ''):
        bad.append(f'{n} does not state what step 7 cuts from its giver: "{words[:60]}..."')
if '`var m: (Wide, ZZ32)`' not in (entry(apply, 'F-117') or '') or 'TupleLocalVarCompiled' not in (entry(apply, 'F-117') or ''):
    bad.append("F-117's new line does not hold F-414's claim 3 and its test")
if 'array comprehension' not in open(f'{chunk}/final.add').read():
    bad.append("final.add's row does not hold F-181's claim 8")
if pos_now.count('F-9 and F-290 say what walk and the library lack for that step') != 1:
    bad.append("P-12's \"F-9 and F-290 say what walk and the library lack for that step\"")
merged = set(re.findall(r'^merge (F-\d+) into', apply, re.M))
lines = [l for l in apply.split('\n') if l.startswith('- F-')]
cited = {p for l in lines for p in re.findall(r'\bF-\d+\b', l)}
gone = sorted((p for p in cited if p not in merged and entry(facts_now, p) is None), key=lambda x: int(x[2:]))
bad += [f'{p} (cited by a new line, gone from FACTS: repoint it by the landed chunk\'s judge)' for p in gone]
if bad:
    sys.exit('apply.sh: changed since ' + start + ', adjust as A-apply.md step 2 says: ' + '; '.join(bad))
warn = [n for n in ('F-301', 'F-333', 'F-40') if entry(facts_then, n) != entry(facts_now, n)]
if warn:
    print('apply.sh: warning: changed since ' + start + ' (natives landed? its lines are owed at step 7; see '
          'gate.md): ' + ', '.join(warn))
print(f'guard: held {", ".join(sorted(HOLD)) or "none"}; {len(names)} entries, {len(rows)} rows and {len(R)} repoints '
      f'as at the start; the new row not in the ledger; {len(cited)} pointers resolve; step 7\'s {len(STEP7)} cuts found, '
      f'their receivers hold them')
PY

# 1. final.add: the new row, the code generator's half of array comprehensions, in section 12; its label R-?1
#    (in F-34's note only) replaced by its number.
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
assert list(nums) == ['R-?1'], nums
text = open(f'{work}/held.apply').read()
text = re.sub(r'R-\?(\d+)\b', lambda m: 'R-' + nums['R-?' + m.group(1)], text)
assert 'R-?' not in text
open(f'{work}/runtime.apply', 'w').write(text)
PY

# 2. final.rewrite: R-604, R-1017 and R-1076, each without the entry and decision numbers it named.
python3 $T/ledger-clarity/apply.py "$CHUNK" --root "$ROOT"
# 3. final.apply without F-352's block: 26 entry lines rewritten, and F-353 merged into F-396 with F-396's new line.
python3 $T/record.py apply "$WORK/runtime.apply" --by "$BY" --root "$ROOT"
# 4. final-splits: none.
# 5. final-repoint.md, its lines to change, in place, by their words, with PLAN.md:9 and review-queue item 512.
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
# 6. Step 7, the judges' lines "For the chunks that follow" whose two chunks have now both landed.
#    Classes: F-352 retired as merged into F-396, F-396's line unchanged (record.py merge repoints P-33's "(F-352)").
python3 $T/record.py merge F-352 --into F-396 --by "$BY" --root "$ROOT" --note "the re-sort, chunk runtime, step 7 (the chunk classes landed): F-352 was the switch-over rehearsal's scratch tree (switch-rehearsal.md); retired as merged into F-396, its line unchanged. Where its claims went: 8, the trait table's search by the prelude's names, which stays and no compiled test reaches, to F-391 (chunk classes, with the search's four apis); 7, R-995's carried types, and the walls met one behind another (P-33's ground), with switch-rehearsal.md sections 2 and 6, to F-396; 12's section 5, the timed loop, to F-358; 2, the selection, a repeat of F-381; 9, the types over payload classes, a repeat of F-396; 1, 3 to 6, 10 and 11 (the scratch tree's hacks, its three programs, the 200 s, what was not run, the sixteen walls and their rows, the verifier off) removed as the probe's history (runs/chunks/runtime/proposals.md, F-352)"
#    Harness, export, classes: the sentences that F-7, F-408, F-117 and the new row now hold, cut from their givers
#    by their words; P-12's pointer for walk's lack moves from F-9 to F-7 (the harness judge's line).
python3 -I - "$ROOT" "$WORK" "$BY" <<'PY'
import re, subprocess, sys
root, work, by = sys.argv[1:4]
def run(args):
    r = subprocess.run(['python3', f'{root}/explorations/coordinator/tools/record.py'] + args + ['--by', by, '--root', root],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'apply.sh: record.py {args[0]} {args[1]} refused:\n{r.stdout}{r.stderr}')
    print(r.stdout.strip())
for l in open(f'{work}/step7.tsv'):
    n, old, new, note = l.rstrip('\n').split('\t')
    text = open(f'{root}/explorations/coordinator/FACTS.md').read()
    line = re.search(rf'^- {n} .*$', text, re.M).group(0)
    assert line.count(old) == 1, (n, old)
    open(f'{work}/{n}.md', 'w').write(line.replace(old, new) + '\n')
    run(['set', n, f'{work}/{n}.md', '--note', note])
pos = open(f'{root}/explorations/coordinator/POSITIONS.md').read()
line = re.search(r'^- P-12 .*$', pos, re.M).group(0)
old = 'F-9 and F-290 say what walk and the library lack for that step'
assert line.count(old) == 1
open(f'{work}/P-12.md', 'w').write(line.replace(old, 'F-7 and F-290 say what walk and the library lack for that step') + '\n')
run(['set', 'P-12', f'{work}/P-12.md', '--note', "the re-sort, chunk runtime, step 7 (the harness judge's line): the pointer "
     "for what walk lacks to run the checker names F-7, which now states it, in place of F-9; a change of the number only"])
PY
# 7. The checks that need no commit, and the lines that still wait: natives has not landed.
python3 $T/ledger.py check --root "$ROOT"
python3 -I - "$ROOT" "$START" <<'PY'
import re, subprocess, sys
root, start = sys.argv[1:3]
now = open(f'{root}/explorations/coordinator/FACTS.md').read()
then = subprocess.run(['git', '-C', root, 'show', f'{start}:explorations/coordinator/FACTS.md'],
                      capture_output=True, text=True, check=True).stdout
def entry(t, n):
    m = re.search(rf'^- {n} .*$', t, re.M)
    return m.group(0) if m else ''
lines = [('F-301', "cut F-301's claims 6 and 7 (escape analysis removes the temporary boxes; one box stays per assignment, "
                   "16 and 24 bytes; the library's form and the prelude's allocate the same), F-11's now, which copies "
                   "claim 8; F-40's \"(F-301)\" for the boxes of its mutable variables then cites F-11"),
         ('F-333', "cut F-333's claim 4 (the compiled FortressArrayStore's elements keyed by array and index, TXReadSlot, "
                   "TXWriteSlot), F-351's now; sources.md:1147 and :1158 then cite F-351 for it")]
for n, what in lines:
    state = 'owed now (chunk natives landed?)' if entry(now, n) != entry(then, n) else 'waits for the chunk natives'
    print(f'step 7, {n}: {state}: {what}')
PY
echo 'apply.sh: done. Paths to commit, with the chunk folder (no logs, no *.done) and tests/runtime/:'
echo '  explorations/coordinator/FACTS.md explorations/coordinator/FACTS-history.md'
echo '  explorations/coordinator/POSITIONS.md explorations/coordinator/POSITIONS-history.md'
echo '  explorations/fortress-gap-ledger.md explorations/fortress-gap-ledger-history.md'
echo '  explorations/coordinator/PLAN.md explorations/coordinator/review-queue.md'
echo '  .claude/skills/fortress-repo/references/sources.md explorations/coordinator/tools/orientation/regression/key.md'
echo '  explorations/coordinator/overnight-2026-12-04/runs/chunks/runtime/ explorations/coordinator/overnight-2026-12-04/tests/runtime/'
