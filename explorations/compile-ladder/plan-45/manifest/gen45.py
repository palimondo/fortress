# Writes the MANIFEST block of climb batch 45 for explorations/coordinator/climb-batch-workflow.js from the record,
# explorations/coordinator/CLIMB-BATCH-45.md (section 2: the table and the run's intro; section 4: each rung's section,
# its code spans' backticks dropped), and lists45.py (blurbs, briefings, the fields of a finished patch, and which rungs
# the flags choose). check45.js checks the block and splices it. Made from plan-44/manifest/gen44.py. This is run 2, whose
# rungs are the table's "run 2" ones and those that --with adds, less those that --without takes out.
# Its finished patches are a stack, which stack45.py makes first, by the same flags. From tmp/stack45.json each rung gets its
# start and the pieces beneath it (stackedOn), and the record's texts the commits that they name in braces: {commit E},
# {start J}, {last}, {without E}, and {stack} for the list of all.
#   python3 -B gen45.py [--with K] [--without M,A] [--open]    writes $OUT45/manifest45b.js ($OUT45 is tmp/ by default)
# An open place of the record stands between two @@ signs. One in the run's intro or in a section of the run stops this
# script, but with --open, which is for a trial of the block: it tells them and goes on, and check45.js splices no such block.
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists45 import R, WHEN, CHECK, chosen
ROOT = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(HERE, '../../../..'))
argv = sys.argv[1:]
OPEN = '--open' in argv
IDS = chosen(argv)
BATCH = '45b'
RUN = '2'
RECORD = 'explorations/coordinator/CLIMB-BATCH-45.md'
LISTS = 'explorations/compile-ladder/plan-45/manifest/lists45.py'
rec = open(os.path.join(ROOT, RECORD), encoding='utf-8').read()
wrong, places = [], []
stack = json.load(open(os.path.join(os.environ.get('OUT45', os.path.join(ROOT, 'tmp')), 'stack45.json')))
if list(stack['rungs']) != [r for r in IDS if R[r].get('finished')]:
    sys.exit('stack45.json holds other rungs than this run: %s, %s. Run stack45.py with the same flags' % (list(stack['rungs']), IDS))
wrong.extend('the stack: ' + b for b in stack['bad'])


def named(where, m):
    kind, r = m.group(1), m.group(2)
    if kind == 'stack':
        return ', '.join('%s %s' % (x, v['commit']) for x, v in stack['rungs'].items())
    c = stack['last'] if kind == 'last' else stack['without'].get(r) if kind == 'without' else stack['rungs'].get(r, {}).get(kind)
    if c is None and kind != 'without':
        wrong.append('%s: %s names no commit of the stack' % (where, m.group(0)))
    return c or '@@' + m.group(0)[1:-1] + ': stack45.tsv holds no such line yet@@'


def plain(where, t):
    t = re.sub(r'\{(stack|commit|start|last|without)(?: ([A-Z]))?\}', lambda m: named(where, m), t.replace('`', ''))
    wrong.extend('%s: not ASCII: %r' % (where, t[max(0, i - 30):i + 10]) for i, c in enumerate(t) if ord(c) > 127)
    if t.count('@@') % 2:
        wrong.append('%s: an @@ sign without its second' % where)
    places.extend('%s: %s' % (where, ' '.join(p.split())) for p in t.split('@@')[1::2])
    return t


table = {}
for m in re.finditer(r'^\| (run 1|run 2|reserve) \| ([A-Z]) \| `([a-z0-9-]+)` \| (.*?) \| ([0-9]) \| ([0-9]+) \|$', rec, flags=re.M):
    table[m.group(2)] = dict(when=m.group(1), slug=m.group(3), title=m.group(4).replace('`', ''), phase=m.group(5), minutes=int(m.group(6)))
if list(table) != list(R) or any(table[r]['when'] != WHEN[r] for r in R):
    sys.exit('the table of the record and lists45.py name other rungs, or in another order: %s, %s' % (list(table), list(R)))
s3 = rec[rec.index('\n## 4. The rungs\n') + 5:]
s3 = s3[:s3.index('\n## ')] if '\n## ' in s3 else s3
heads = list(re.finditer(r'^### ([A-Z])\. (.*)$', s3, flags=re.M))
if [h.group(1) for h in heads] != list(R):
    sys.exit('section 4 of the record has other rungs than the table: %s' % [h.group(1) for h in heads])
sections, points = {}, {}
for i, h in enumerate(heads):
    r = h.group(1)
    if r not in IDS:
        continue
    if h.group(2).replace('`', '') != table[r]['title']:
        wrong.append('%s: the heading and the table differ' % r)
    text = plain(r, s3[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(s3)].strip('\n'))
    for part in ('**Wrong today', '**Right after', '**Rows.**'):
        if part not in text:
            wrong.append('%s: no paragraph %s' % (r, part))
    found = re.findall(r'^\*\*Points to report\.\*\* (.+)\n?\n?', text, flags=re.M)
    if len(found) != 1:
        wrong.append('%s: not one paragraph **Points to report.**' % r)
        continue
    points[r] = re.split(r'(?<=\.) (?=[A-Z])', found[0].strip())
    sections[r] = re.sub(r'^\*\*Points to report\.\*\* .+\n?\n?', '', text, flags=re.M)
    if R[r].get('finished') and not all(re.search(p, text) for p in (r'\.patch\b', r'REPORT\.md', r'\*\*Checks left\.\*\*')):
        wrong.append('%s: a finished patch, and its section lacks the patches, the REPORT.md or **Checks left.**' % r)
    if any(o not in IDS for o in R[r].get('lands_only_with', [])):
        wrong.append('%s: lands only with a rung that is not in this run' % r)
i = rec.index('\n### What every agent of run %s reads first\n' % RUN)
intro = plain('the intro', rec[rec.index('\n', i + 1):rec.index('\n### ', i + 5)].strip())
print('open places: %d' % len(places))
for p in places:
    print('  ' + p)
if places and not OPEN:
    wrong.append('%d open places' % len(places))
if wrong:
    sys.exit('nothing written:\n  ' + '\n  '.join(wrong))

js = lambda x: json.dumps(x, ensure_ascii=True)
L = ['// ===========================================================================',
     '// MANIFEST - the coordinator replaces everything between this line and the',
     '// "END MANIFEST" line, and changes nothing else in this file.',
     '//',
     '// Generated by explorations/compile-ladder/plan-45/manifest/gen45.py from',
     '// CLIMB-BATCH-45.md and lists45.py; check45.js checks it.',
     '// Climb batch %s: rungs %s, the manifest\'s order, in which the finished patches were merged.' % (BATCH, ', '.join(IDS)),
     '// Per rung: phase is read by the record-landing, not by this script; expectedMinutes',
     '// orders the start only.']
L += ['// NOT FOR A LAUNCH: written with --open, over %d open places.' % len(places)] if places else []
L += ['// ===========================================================================', '',
      "const BATCH = '%s'" % BATCH, "const BATCH_RECORD = '%s'" % RECORD, "const BRIEFING_LISTS = '%s'" % LISTS, '']
for r in IDS:
    L += ['const %s_SECTION = [' % r] + [js(l) + ',' for l in sections[r].strip('\n').split('\n')] + ["].join('\\n')", '']
for r in IDS:
    t, f = table[r], R[r]
    L += ["const %s_ENTRY = { id: '%s', slug: '%s', path: '/home/user/fortress-%s', branch: 'wip/%s', expectedMinutes: %d, phase: '%s'," % (r, r, t['slug'], t['slug'][5:], t['slug'], t['minutes'], t['phase']),
          '    writesState: false, testIsStage: false, gateJoins: [], expectedMoves: [],'
          + (' finishedPatch: true,' if f.get('finished') else '')
          + (' landsOnlyWith: %s,' % js(f['lands_only_with']) if f.get('lands_only_with') else ''),
          *(['    stackedOn: { start: %s, rungs: %s },' % (js(stack['rungs'][r]['start']), js(stack['rungs'][r]['beneath']))] if stack['rungs'].get(r, {}).get('beneath') else []),
          '    title: ' + js(t['title']) + ',', '    blurb: ' + js(f['blurb']) + ',', '    section: %s_SECTION,' % r,
          '    pointsToReport: ['] + ['      ' + js(p) + ',' for p in points[r]] + ['    ],',
          '    briefing: ['] + ['      ' + js(b[0]) + ',' for b in f['briefing']] + ['    ],',
          '    reasons: ['] + ['      ' + js(b[1]) + ',' for b in f['briefing']] + ['    ],',
          '    checks: ['] + ['      ' + js(b[0]) + ',' for b in f['briefing'] if CHECK in b] + ['    ] }', '']
L += ['const RUNGS = [' + ', '.join(r + '_ENTRY' for r in IDS) + ']', 'const BATCH_INTRO = ' + js(intro)]
out = os.path.join(os.environ.get('OUT45', os.path.join(ROOT, 'tmp')), 'manifest%s.js' % BATCH)
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write('\n'.join(L) + '\n')
print('batch', BATCH, 'rungs', ', '.join(IDS), 'wrote', out, len(L), 'lines; the intro', len(intro), 'characters; sections', ', '.join('%s %d' % (r, len(sections[r])) for r in IDS))
