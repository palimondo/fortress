# The generator of climb batch 40's manifest block, made from plan-39/manifest/gen39.py. Its record,
# CLIMB-BATCH-40.md, holds two runs (section 6, "The generator"): run 1, climb batch 40, the rungs F, R, Y and M; run
# 2, climb batch 40b, D, C, N, W1 and W2, written on run 1's landed tree, and the optional Z. --run 1|2 chooses the
# block: its BATCH (40 or 40b, so the script's BATCH_DIR is compile-ladder/climb-batch-40/ or -40b/), its rungs from
# lists40.RUNS in the manifest's order, and its part of the intro. --with <rung> adds an optional rung of that run
# (lists40.OPTIONAL: Z in run 2) after them, and only then; --without <rung> leaves a rung of that run out of the block.
# The intro's line of a rung that the block does not hold, "- <id>, ...", is left out of it. A rung's id is a capital
# letter, or a capital and a digit (W1, W2). A rung's section runs from its heading to the next ### heading, as
# check40.js reads it.
# Changed from gen39.py for this record: two runs and their rungs (lists40.py); the table's run column takes 1 or 2;
# the common fields are of the eight rungs; the intro's parts are two, one a run. Section 4 keeps no character outside
# ASCII (the record's section 6, "The generator"), so KEPT is empty. Run 1's block is written to $OUT40/manifest40.js,
# run 2's to manifest40b.js. No block is kept beside this file: the block is generated and spliced before each run's
# launch, run 2's after its sections are read again against run 1's landed tree (the record's section 6, "Before the
# launch").
# Generates the MANIFEST block for the batch workflow (explorations/coordinator/climb-batch-workflow.js; its manual,
# explorations/coordinator/climb-batch-workflow.md, "The manifest and the scatter") from the record, read at run
# time, and the briefings of lists40.py; check40.js checks it and splices it. Each rung's section of the record's
# section 4 goes into the block word for word as the rung's section, which every role on the rung reads (the
# worker, the skeptic, a judge and a repair round), its code-span backticks dropped, any ellipsis character written
# as three full stops and any minus sign as a hyphen-minus; the briefing's reasons go beside the keys, and the
# script renders them at the end of the worker's brief. No value is set at launch: the gather numbers the batch's
# new rows through ledger.py, so the block has no LEDGER_FROM.
#   python3 -B gen40.py --run 1|2 [--with <rung>]... [--without <rung>]... [RECORD]   RECORD defaults to
#   explorations/coordinator/CLIMB-BATCH-40.md
import json, re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists40 import lists, IDS as ALL_IDS, RUNS, OPTIONAL

ROOT = os.environ.get('FORTRESS_HOME', os.path.abspath(os.path.join(HERE, '../../../..')))
argv = sys.argv[1:]
USAGE = 'usage: gen40.py --run 1|2 [--with <rung>]... [--without <rung>]... [RECORD]'
assert '--run' in argv and argv[argv.index('--run') + 1] in RUNS, USAGE
RUN = argv[argv.index('--run') + 1]
del argv[argv.index('--run'):argv.index('--run') + 2]
WITH = []
while '--with' in argv:
    WITH.append(argv[argv.index('--with') + 1])
    del argv[argv.index('--with'):argv.index('--with') + 2]
assert all(w in OPTIONAL[RUN] for w in WITH), ('--with names no optional rung of the run', WITH, OPTIONAL[RUN])
RUN_IDS = RUNS[RUN] + tuple(r for r in OPTIONAL[RUN] if r in WITH)
WITHOUT = []
while '--without' in argv:
    WITHOUT.append(argv[argv.index('--without') + 1])
    del argv[argv.index('--without'):argv.index('--without') + 2]
args = [a for a in argv if not a.startswith('--')]
assert all(w in RUN_IDS for w in WITHOUT), ('--without names a rung not in the run', WITHOUT)
IDS = tuple(r for r in RUN_IDS if r not in WITHOUT)
LISTS, REASONS = lists(IDS)
BATCH = {'1': '40', '2': '40b'}[RUN]
BATCH_RECORD = 'explorations/coordinator/CLIMB-BATCH-40.md'
BRIEFING_LISTS = 'explorations/compile-ladder/plan-40/manifest/lists40.py'
REC = args[0] if args else os.path.join(ROOT, BATCH_RECORD)
OUTDIR = os.environ.get('OUT40', os.path.join(ROOT, 'tmp'))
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


# Section 4: one block per rung, from its heading to the next ### heading, each opening with "The mission.".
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

# Section 1: the table, the fields common to the ten rungs, and each rung's block.
s1 = between(rec, '\n## 1. The manifest, rung by rung\n', '\n## 2. ')
table = {}
for line in s1.split('\n'):
    m = re.match(r'^\| ([1-2]) \| ([A-Z][0-9]?) \| `([a-z0-9-]+)` \| (.*) \| ([0-9]+) \|$', line)
    if m:
        table[m.group(2)] = {'run': m.group(1), 'slug': m.group(3), 'title': ascii_text(m.group(4)), 'minutes': int(m.group(5))}
assert list(table) == list(ALL_IDS), list(table)
assert all(r in RUNS[table[r]['run']] + OPTIONAL[table[r]['run']] for r in ALL_IDS), ('the table\'s run column and lists40.RUNS and OPTIONAL differ', {r: table[r]['run'] for r in ALL_IDS})
common_text = between(s1, '\nFields common to the ten rungs:\n', '\n### ')
COMMON = {}
for m in re.finditer(r'\*\*([a-z ]+):\*\* ([^.;:]*)', common_text):
    COMMON[m.group(1)] = ascii_text(m.group(2).strip())
# Every new or promoted test is in a gated folder: no rung brings a gate step (gateJoins names one such as
# testSpecData).
assert re.search(r"\*\*joins the gate:\*\* none: every new or promoted test is in a gated folder\.", common_text), ('common field', 'joins the gate', COMMON.get('joins the gate'))
want_common = {'writes state': 'no', 'its test is the stage': 'no', 'expected moves': 'none', 'lands only with': 'none',
               'expected checker count': 'none declared', 'expected checker crash': 'none'}
for k, v in want_common.items():
    assert COMMON.get(k) == v, ('common field', k, COMMON.get(k))


def rung_names(text):
    """'N, C, W1 and S' -> ['N', 'C', 'W1', 'S']."""
    names = [x.strip() for x in re.split(r',\s*|\s+and\s+', text.strip().rstrip('.')) if x.strip()]
    assert all(re.fullmatch(r'[A-Z][0-9]?', x) for x in names), ('not a list of rungs', text)
    return names


# The common lands-only-with field: "none. In each run every rung lands on its own." No rung's block has one.
assert re.search(r'^- \*\*lands only with:\*\* none\. In each run every rung lands on its own\.', common_text, flags=re.M), 'the common lands-only-with field'
COMMON_LOW = {}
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
    for k in ('slug', 'worktree', 'section', 'blurb'):
        assert k in f, (rid, k)
    assert points, (rid, 'no points to report')
    assert f['slug'] == table[rid]['slug'], (rid, 'slug differs from the table')
    assert f['worktree'] == '/home/user/fortress-' + re.sub(r'^rung-', '', f['slug']), (rid, 'worktree', f['worktree'])
    assert f['section'] == headings[rid], (rid, 'section field differs from the section 4 heading', f['section'], headings[rid])
    f['expected minutes'] = table[rid]['minutes']
    assert not any(k.startswith('waits on') for k in f), (rid, 'a waits-on line, which no rung of this batch has')
    # A rung's own "lands only with" field, which the common field must give alike; none where neither names it.
    own = rung_names(re.sub(r'\s*\(.*?\)\.?$', '', f['lands only with'])) if 'lands only with' in f else []
    assert own == COMMON_LOW.get(rid, []), (rid, 'its lands-only-with field and the common one differ', own, COMMON_LOW.get(rid))
    f['lands only with'] = own
    assert all(x in RUN_IDS and x != rid for x in own), (rid, own)
    FIELDS[rid] = f
s6 = rec[rec.index('\n## 6. How it is run\n'):]
intros = between(s6, '\n### What every agent reads first\n', '\n### Before the launch\n').strip()
# The run's part: from its lead, "**Run 1.**" or "**Run 2.**", to the next run's lead or the end, without the lead.
leads = {r: intros.index('**Run %s.** ' % r) for r in RUNS}
assert leads['1'] == 0 and leads['1'] < leads['2'], 'the intro opens with Run 1. and holds Run 2. after it'
nxt = {'1': leads['2'], '2': len(intros)}[RUN]
intro = intros[leads[RUN]:nxt][len('**Run %s.** ' % RUN):].strip()
assert intro.startswith('This run is climb batch %s, ' % BATCH), intro[:80]
# The intro's rung lines, "- <id>, ...": each rung of the block has one, and a rung that the block does not hold, an
# optional one not asked for or one left out by --without, has its line left out.
listed = re.findall(r'^- ([A-Z][0-9]?), ', intro, flags=re.M)
assert all(r in listed for r in IDS), ('the intro lists no line for', [r for r in IDS if r not in listed])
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
A('// Generated by explorations/compile-ladder/plan-40/manifest/gen40.py --run %s from' % RUN)
A('// CLIMB-BATCH-40.md (section 4, each rung\'s section word for word; section 1, the')
A('// manifest fields; section 6, the intro of run %s) and the briefings of lists40.py; check40.js checks it.' % RUN)
A('// The record holds two runs: climb batch 40 (rungs F, R, Y, M) and 40b (D, C, N, W1, W2, and the optional Z).')
A('// Climb batch ' + BATCH + ': rungs ' + ', '.join(IDS) + ', the manifest\'s order; ' + ('; '.join('%s lands only with %s' % (r, ', '.join(FIELDS[r]['lands only with'])) for r in IDS if FIELDS[r]['lands only with']) or 'none lands only with another') + '.' + (' This block leaves out ' + ', '.join(WITHOUT) + '.' if WITHOUT else '') + (' It holds the optional ' + ', '.join(WITH) + ', asked by --with.' if WITH else (' It holds no optional rung (' + ', '.join(OPTIONAL[RUN]) + ', each only with --with).' if OPTIONAL[RUN] else '')))
A('// Per rung: id, slug, path, branch, expectedMinutes (the scatter\'s start order only),')
A('// writesState, testIsStage, gateJoins (a gate step the rung brings), blurb (one line')
A('// for the batch table), section (the rung\'s section of the record, read by every role')
A('// on the rung), pointsToReport, briefing and reasons (the facts-extract.sh keys the')
A('// worker reads first, each with its reason; of section 3\'s forks, the record\'s one')
A('// key, "Forks the batch takes" whole, for every rung), checks (the sub-list the')
A('// skeptic, a judge and a repair round read), expectedMoves (programs declared to leave')
A('// the gate\'s compiled list, none here), and the optional landsOnlyWith, expectedCheckerCount and')
A('// expectedCheckerCrash: no rung lands only with another (section 1\'s common fields),')
A('// and none declares a checker count or a crash (the count is reported).')
A('// No rung brings a gate step: every new or promoted test is in a gated folder.')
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
    A("const %s_ENTRY = { id: '%s', slug: '%s', path: '%s', branch: 'wip/%s', expectedMinutes: %d," % (rid, rid, slug, path, slug, f['expected minutes']))
    # The common fields (asserted above): writes state no, its test not the stage, no gate step, no ladder move,
    # no checker count or crash declared; the rungs it lands only with, from its own block and the common field.
    lw = f['lands only with']
    assert all(x in IDS for x in lw), (rid, 'lands only with a rung this block leaves out', lw)
    A('    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],%s' % ('' if not lw else ' landsOnlyWith: %s,' % js(lw)))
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
print('run', RUN, 'batch', BATCH, 'rungs', ', '.join(IDS), 'wrote', OUT, len(L), 'lines')
for rid in IDS:
    kept = sorted(set(c for c in sections[rid] if ord(c) > 127))
    print(rid, FIELDS[rid]['slug'], FIELDS[rid]['worktree'], FIELDS[rid]['expected minutes'], 'minutes; section', len(sections[rid]), 'chars' + (', kept as escapes: ' + ' '.join('U+%04X' % ord(c) for c in kept) if kept else '') + ';', len(FIELDS[rid]['points']), 'points;', len(LISTS[rid][0]), 'briefing keys,', len(LISTS[rid][1]), 'checks; lands only with ' + (', '.join(FIELDS[rid]['lands only with']) or 'none') + '; forks', ', '.join(k.split('#')[-1] for k in LISTS[rid][0] if k.endswith('#Forks the batch takes')) + ' (whole)')
