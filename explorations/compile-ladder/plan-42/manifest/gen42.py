# The generator of climb batch 42's manifest blocks, made from plan-41/manifest/gen41.py. Its record,
# CLIMB-BATCH-42.md, holds runs (its section 2, "The runs"; section 6, "The generator"): run 1, climb batch 42, the
# rungs H, A, C, Z, F, D, L, T, E, U and W1; run 2, climb batch 42b, K1, Q, G, S, B, W2, Z2, M1 and M2 since its amendment; run 3, climb batch
# 42c, I, D2, D3, K2, K4, W3, Z3, G2, Q2, A2 and P since its amendment; run 4, climb batch 42d, V, I2, N, Z4, K3, C6,
# D4, W4, G3, A3 and J since its amendment of 2026-12-20 and its addendum, which added C6 (lists42.RUNS). --run N (1 by default) writes run N's block;
# --without <rung> leaves a rung of the run out of the block, given alike to check42.js; the intro's line of a rung
# that the block does not hold, "- <id>, ...", is left out of it. A rung's id is a capital letter, with a digit where
# the record gives one. A rung's section runs from its heading to the next ### heading, as check42.js reads it.
# Changed from gen41.py for this record: runs again, so --run, and section 1's table has a run column and a phase
# column; each entry carries its phase, a field that the script does not read and the record-landing does (section 1's
# common fields); the common fields are "Fields common to the rungs"; no rung writes state, so writesState is false
# for every rung; the intro is section 6's "What every agent of run N reads first", up to the next ### heading; run
# 3's intro was written at its amendment. Section 4 keeps no character outside
# ASCII (the record's section 6, "The generator"), so KEPT is empty. The block is written to
# $OUT42/manifest<BATCH>.js. No block is kept beside this file: the block is generated and spliced before each run's
# launch (the record's section 6, "Before the launch" and "Before each later run").
# Generates the MANIFEST block for the batch workflow (explorations/coordinator/climb-batch-workflow.js; its manual,
# explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter") from the record, read at run
# time, and the briefings of lists42.py; check42.js checks it and splices it. Each rung's section of the record's
# section 4 goes into the block word for word as the rung's section, which every role on the rung reads (the
# worker, the skeptic, a judge and a repair round), its code-span backticks dropped, any ellipsis character written
# as three full stops and any minus sign as a hyphen-minus; the briefing's reasons go beside the keys, and the
# script renders them at the end of the worker's brief. No value is set at launch: the gather numbers the batch's
# new rows through ledger.py, so the block has no LEDGER_FROM.
#   python3 -B gen42.py [--run N] [--without <rung>]... [RECORD]   RECORD defaults to explorations/coordinator/CLIMB-BATCH-42.md
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists42 import lists, IDS as ALL_IDS, RUNS

ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(HERE, '../../../..')))
argv = sys.argv[1:]
USAGE = 'usage: gen42.py [--run N] [--without <rung>]... [RECORD]'
assert '--with' not in argv, USAGE
RUN = '1'
if '--run' in argv:
    RUN = argv[argv.index('--run') + 1]
    del argv[argv.index('--run'):argv.index('--run') + 2]
assert RUN in RUNS, ('no such run', RUN, USAGE)
RUN_IDS = RUNS[RUN]
WITHOUT = []
while '--without' in argv:
    WITHOUT.append(argv[argv.index('--without') + 1])
    del argv[argv.index('--without'):argv.index('--without') + 2]
args = [a for a in argv if not a.startswith('--')]
assert all(w in RUN_IDS for w in WITHOUT), ('--without names a rung not in the run', WITHOUT)
IDS = tuple(r for r in RUN_IDS if r not in WITHOUT)
LISTS, REASONS = lists(IDS)
BATCH = {'1': '42', '2': '42b', '3': '42c', '4': '42d'}[RUN]
ORDINAL = {'1': 'first', '2': 'second', '3': 'third', '4': 'fourth'}[RUN]
BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-42.md'
BRIEFING_LISTS = 'explorations/compile-ladder/plan-42/manifest/lists42.py'
REC = args[0] if args else os.path.join(ROOT, BATCH_RECORD)
OUTDIR = os.environ.get('OUT42', os.path.join(ROOT, 'tmp'))
OUT = os.path.join(OUTDIR, 'manifest%s.js' % BATCH)
os.makedirs(OUTDIR, exist_ok=True)
rec = open(REC, encoding='utf-8').read()

# The characters outside ASCII that a section may keep, each written as a \u escape by js(): none, as the record's
# section 6, "The generator", gives section 4 as ASCII only.
KEPT = ''


def ascii_text(t, keep=''):
    t = t.replace('`', '').replace('…', '...').replace('−', '-')
    bad = [c for c in t if ord(c) > 127 and c not in keep]
    assert not bad, ('non-ASCII left', bad, t[:120])
    return t


def between(text, start, end):
    i = text.index(start)
    j = text.index(end, i + len(start))
    return text[i + len(start):j]


# Section 4: one block per rung, from its heading to the next ### heading, each opening with "The mission.". The
# section's other ### headings (a run's opening line, and "The rule the rungs keep, and how they meet") hold no rung.
s4 = between(rec, '\n## 4. The rungs\n', '\n## 5. ')
heads = list(re.finditer(r'^### ([A-Z][0-9]?)\. (.*)$', s4, flags=re.M))
assert [h.group(1) for h in heads] == list(ALL_IDS), [h.group(1) for h in heads]
sections, titles, headings = {}, {}, {}
for i, h in enumerate(heads):
    rid = h.group(1)
    nxt = re.search(r'^### ', s4[h.end():], flags=re.M)
    end = h.end() + nxt.start() if nxt else len(s4)
    body = s4[h.end():end].strip('\n')
    paras = body.split('\n\n')
    assert paras[0].startswith('**The mission.**'), (rid, 'the section does not open with The mission.')
    headings[rid] = ascii_text(rid + '. ' + h.group(2))
    if rid not in IDS:
        continue
    sections[rid] = ascii_text(body, KEPT)
    titles[rid] = ascii_text(h.group(2))

# Section 1: the table, the fields common to the rungs, and each rung's block.
s1 = between(rec, '\n## 1. The manifest, rung by rung\n', '\n## 2. ')
table = {}
for line in s1.split('\n'):
    m = re.match(r'^\| ([0-9]) \| ([A-Z][0-9]?) \| `([a-z0-9-]+)` \| (.*) \| ([0-9]|2b|process) \| ([0-9]+) \|$', line)
    if m:
        table[m.group(2)] = {'run': m.group(1), 'slug': m.group(3), 'title': ascii_text(m.group(4)), 'phase': m.group(5), 'minutes': int(m.group(6))}
assert list(table) == list(ALL_IDS), list(table)
assert all(table[r]['run'] == n for n, rs in RUNS.items() for r in rs), ('the table\'s run column and lists42.RUNS differ', {r: table[r]['run'] for r in table})
common_text = between(s1, '\nFields common to the rungs:\n', '\n### ')
COMMON = {}
for m in re.finditer(r'\*\*([a-z ]+):\*\* ([^.;:]*)', common_text):
    COMMON[m.group(1)] = ascii_text(m.group(2).strip())
# Every new or moved test is in a gated folder: no rung brings a gate step (gateJoins names one such as testSpecData).
assert re.search(r"\*\*joins the gate:\*\* none: every new or moved test is in a gated folder", common_text), ('common field', 'joins the gate', COMMON.get('joins the gate'))
want_common = {'writes state': 'none', 'its test is the stage': 'no', 'expected moves': 'none', 'lands only with': 'none',
               'expected checker count': 'none declared', 'expected checker crash': 'none'}
for k, v in want_common.items():
    assert COMMON.get(k) == v, ('common field', k, COMMON.get(k))
assert re.search(r'^- \*\*phase:\*\* the column above, a field of its own in each manifest entry', common_text, flags=re.M), 'the common phase field'


def rung_names(text):
    """'N, C, W1 and S' -> ['N', 'C', 'W1', 'S']."""
    names = [x.strip() for x in re.split(r',\s*|\s+and\s+', text.strip().rstrip('.')) if x.strip()]
    assert all(re.fullmatch(r'[A-Z][0-9]?', x) for x in names), ('not a list of rungs', text)
    return names


# The common lands-only-with field: "none. Every rung lands on its own." No rung's block has one.
assert re.search(r'^- \*\*lands only with:\*\* none\. Every rung lands on its own', common_text, flags=re.M), 'the common lands-only-with field'
# No rung writes state: "writes state: none: no rung changes how a program reads or writes mutable state."
assert re.search(r'\*\*writes state:\*\* none: no rung changes how a program reads or writes mutable state\.', common_text), 'the common writes-state field'
WRITES = []
blocks = list(re.finditer(r'^### ([A-Z][0-9]?)$', s1, flags=re.M))
assert [b.group(1) for b in blocks] == list(ALL_IDS), [b.group(1) for b in blocks]
FIELDS = {}
for i, b in enumerate(blocks):
    rid = b.group(1)
    if rid not in IDS:
        continue
    text = s1[b.end():blocks[i + 1].start() if i + 1 < len(blocks) else len(s1)]
    f, points, in_points = {}, [], False
    for line in text.split('\n'):
        m = re.match(r'^- \*\*([a-z ]+):\*\*\s*(.*)$', line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            in_points = (key == 'points to report')
            if not in_points:
                f[key] = ascii_text(val)
            continue
        if line.startswith('- **briefing**'):
            in_points = False
            continue
        m = re.match(r'^  - (.*)$', line)
        if m and in_points:
            points.append(ascii_text(m.group(1).strip()))
    f['points'] = points
    for k in ('slug', 'worktree', 'run', 'phase', 'section', 'blurb'):
        assert k in f, (rid, k)
    assert points, (rid, 'no points to report')
    assert f['slug'] == table[rid]['slug'], (rid, 'slug differs from the table')
    assert f['run'] == table[rid]['run'] == RUN, (rid, 'run differs from the table or from --run', f['run'], table[rid]['run'], RUN)
    assert f['phase'] == table[rid]['phase'], (rid, 'phase differs from the table', f['phase'], table[rid]['phase'])
    assert f['worktree'] == '/home/user/fortress-' + re.sub(r'^rung-', '', f['slug']), (rid, 'worktree', f['worktree'])
    assert f['section'] == headings[rid], (rid, 'section field differs from the section 4 heading', f['section'], headings[rid])
    f['expected minutes'] = table[rid]['minutes']
    assert not any(k.startswith('waits on') for k in f), (rid, 'a waits-on line, which no rung of this batch has')
    assert 'lands only with' not in f, (rid, 'a lands-only-with field of its own, which the common field gives as none')
    f['lands only with'] = []
    FIELDS[rid] = f
s6 = rec[rec.index('\n## 6. How it is run\n'):]
head = '\n### What every agent of run %s reads first\n' % RUN
assert head in s6, ('the intro of run %s is not written yet: it is written at the run\'s amendment' % RUN)
rest = s6[s6.index(head) + len(head):]
intro = rest[:re.search(r'^### ', rest, flags=re.M).start()].strip()
assert intro.startswith('This run is climb batch %s, the %s run of the record CLIMB-BATCH-42.md' % (BATCH, ORDINAL)), intro[:120]
# The intro's rung lines, "- <id>, ...": each rung of the block has one, and a rung that the block does not hold, one
# left out by --without, has its line left out.
listed = re.findall(r'^- ([A-Z][0-9]?), ', intro, flags=re.M)
assert all(r in listed for r in IDS), ('the intro lists no line for', [r for r in IDS if r not in listed])
assert all(r in RUN_IDS for r in listed), ('the intro lists a rung of another run', [r for r in listed if r not in RUN_IDS])
intro = '\n'.join(l for l in intro.split('\n') if not (re.match(r'^- ([A-Z][0-9]?), ', l) and re.match(r'^- ([A-Z][0-9]?), ', l).group(1) not in IDS))
INTRO = ascii_text(intro)


def js(x):
    return json.dumps(x, ensure_ascii=True)


def js_list(keys, indent='      '):
    out, cur = [], ''
    for k in keys:
        piece = js(k)
        if cur and len(cur) + len(piece) + 2 > 150:
            out.append(indent + cur.rstrip())
            cur = ''
        cur += piece + ', '
    if cur:
        out.append(indent + cur.rstrip().rstrip(','))
    return '\n'.join(out)


L = []
A = L.append
A('// ===========================================================================')
A('// MANIFEST - the coordinator replaces everything between this line and the')
A('// "END MANIFEST" line, and changes nothing else in this file.')
A('//')
A('// Generated by explorations/compile-ladder/plan-42/manifest/gen42.py --run ' + RUN + ' from')
A('// CLIMB-BATCH-42.md (section 4, each rung\'s section word for word; section 1, the')
A('// manifest fields; section 6, the intro of run ' + RUN + ') and the briefings of lists42.py;')
A('// check42.js checks it.')
A('// The record holds runs: run 1, climb batch 42 (' + ', '.join(RUNS['1']) + '); run 2, climb batch 42b')
A('// (' + ', '.join(RUNS['2']) + '); run 3, climb batch 42c (' + ', '.join(RUNS['3']) + '); run 4, climb batch 42d')
A('// (' + ', '.join(RUNS['4']) + ', since its amendment).')
A('// Climb batch ' + BATCH + ': rungs ' + ', '.join(IDS) + ', the manifest\'s order; none lands only with another.' + (' This block leaves out ' + ', '.join(WITHOUT) + '.' if WITHOUT else ''))
A('// Per rung: id, slug, path, branch, expectedMinutes (the scatter\'s start order only),')
A('// phase (the phase that the rung counts to, read by the record-landing, not by this')
A('// script), writesState, testIsStage, gateJoins (a gate step the rung brings), blurb (one')
A('// line for the batch table), section (the rung\'s section of the record, read by every')
A('// role on the rung), pointsToReport, briefing and reasons (the facts-extract.sh keys the')
A('// worker reads first, each with its reason; of section 3, the record\'s keys "The drift')
A('// check, for every skeptic" and "Forks the batch takes" whole, for every rung), checks')
A('// (the sub-list the skeptic, a judge and a repair round read), expectedMoves (programs')
A('// declared to leave the gate\'s compiled list, none here), and the optional landsOnlyWith,')
A('// expectedCheckerCount and expectedCheckerCrash: no rung lands only with another and none')
A('// writes state (section 1\'s common fields), and none declares a checker count or a crash')
A('// (the count is reported).')
A('// No rung brings a gate step: every new or moved test is in a gated folder.')
KEPT_HERE = sorted(set(c for rid in IDS for c in sections[rid] if ord(c) > 127))
A('// Every string here is ASCII: the record\'s sections hold no other character.' if not KEPT_HERE else
  '// Every string here is ASCII but a section\'s ' + ', '.join('U+%04X' % ord(c) for c in KEPT_HERE) + ', kept from the record as \\u escapes.')
A('// No value is set at launch. The base and the base build are args.base and')
A('// args.baseBuild. At most two agents run at once on this box, FIFO (FACTS.md, "The')
A('// Workflow harness runs two agents at once on this box"); the scatter starts the')
A('// longest expected worker first.')
A('// ===========================================================================')
A('')
A("const BATCH = '%s'" % BATCH)
A("const BATCH_RECORD = '%s'" % BATCH_RECORD)
A("const BRIEFING_LISTS = '%s'" % BRIEFING_LISTS)
A('')
for rid in IDS:
    A('const %s_SECTION = [' % rid)
    for l in sections[rid].split('\n'):
        A(js(l) + ',')
    A("].join('\\n')")
    A('')
for rid in IDS:
    f = FIELDS[rid]
    b, c = LISTS[rid]
    slug = f['slug']
    assert re.fullmatch(r'[a-z0-9-]+', slug), slug
    path = f['worktree']
    assert re.fullmatch(r'/home/user/fortress-[a-z0-9-]+', path), path
    A("const %s_ENTRY = { id: '%s', slug: '%s', path: '%s', branch: 'wip/%s', expectedMinutes: %d, phase: '%s'," % (rid, rid, slug, path, slug, f['expected minutes'], f['phase']))
    # The common fields (asserted above): writes state no, its test not the stage, no gate step, no ladder move,
    # no checker count or crash declared, no rung that it lands only with.
    A('    writesState: %s, testIsStage: false, gateJoins: [], expectedMoves: [],' % ('true' if rid in WRITES else 'false'))
    A('    title: ' + js(titles[rid]) + ',')
    A('    blurb: ' + js(f['blurb']) + ',')
    A('    section: %s_SECTION,' % rid)
    A('    pointsToReport: [')
    for p in f['points']:
        A('      ' + js(p) + ',')
    A('    ],')
    A('    briefing: [')
    A(js_list(b) + '],')
    A('    reasons: [')
    for k, r in REASONS[rid]:
        A('      ' + js(ascii_text(r)) + ',')
    A('    ],')
    A('    checks: [')
    A(js_list(c) + '] }')
    A('')
A('const RUNGS = [' + ', '.join('%s_ENTRY' % r for r in IDS) + ']')
A('const BATCH_INTRO = ' + js(INTRO))
BLOCK = '\n'.join(L) + '\n'
for line in L:
    assert all(ord(c) < 128 for c in line) and '`' not in line, line[:120]
open(OUT, 'w').write(BLOCK)
print('batch', BATCH, '(run %s)' % RUN, 'rungs', ', '.join(IDS), 'wrote', OUT, len(L), 'lines')
for rid in IDS:
    kept = sorted(set(c for c in sections[rid] if ord(c) > 127))
    print(rid, FIELDS[rid]['slug'], FIELDS[rid]['worktree'], FIELDS[rid]['expected minutes'], 'minutes, phase', FIELDS[rid]['phase'] + '; section', len(sections[rid]), 'chars' + (', kept as escapes: ' + ' '.join('U+%04X' % ord(c) for c in kept) if kept else '') + ';', len(FIELDS[rid]['points']), 'points;', len(LISTS[rid][0]), 'briefing keys,', len(LISTS[rid][1]), 'checks; forks', ', '.join(k.split('#')[-1] for k in LISTS[rid][0] if k.endswith('#Forks the batch takes')) + ' (whole)')
