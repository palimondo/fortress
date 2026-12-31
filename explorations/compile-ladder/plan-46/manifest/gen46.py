# Writes the MANIFEST block of climb batch 46 for explorations/coordinator/climb-batch-workflow.js from the record,
# explorations/coordinator/CLIMB-BATCH-46.md (section 2: the table and the text for every agent; section 4: each rung's
# section, its code spans' backticks dropped), and lists46.py (blurbs, briefings, and which rungs the flags choose).
# check46.js checks the block and splices it. Made from plan-45/manifest/gen45.py.
# All rungs are finished patches that stand one on another, and stack46.py makes the stack first, by the same flags. From
# tmp/stack46.json each rung gets its start and the pieces beneath it (stackedOn), and the record's texts the commits that
# they name in braces: {commit E}, {start J}, {last}, and {stack} for the list of all.
#   python3 -B gen46.py [--only E,J,P] [--without F] [--open]    writes $OUT46/manifest46.js ($OUT46 is tmp/ by default)
# An open place of the record stands between two @@ signs. One in the text for every agent or in a section of the run stops
# this script, but with --open, for a trial of the block: it tells them and goes on, and check46.js splices no such block.
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from lists46 import R, CHECK, chosen
ROOT = os.environ.get('FORTRESS_HOME') or os.path.abspath(os.path.join(HERE, '../../../..'))
argv = sys.argv[1:]
OPEN = '--open' in argv
IDS = chosen(argv)
BATCH = '46'
RECORD = 'explorations/coordinator/CLIMB-BATCH-46.md'
LISTS = 'explorations/compile-ladder/plan-46/manifest/lists46.py'
rec = open(os.path.join(ROOT, RECORD), encoding='utf-8').read()
wrong, places = [], []
stack = json.load(open(os.path.join(os.environ.get('OUT46', os.path.join(ROOT, 'tmp')), 'stack46.json')))
if list(stack['rungs']) != [r for r in IDS if R[r].get('finished')]:
    sys.exit('stack46.json holds other rungs than this run: %s, %s. Run stack46.py with the same flags' % (list(stack['rungs']), IDS))
wrong.extend('the stack: ' + b for b in stack['bad'])


def named(where, m):
    kind, r = m.group(1), m.group(2)
    if kind == 'stack':
        return ', '.join('%s %s' % (x, v['commit']) for x, v in stack['rungs'].items())
    c = stack['last'] if kind == 'last' else stack['rungs'].get(r, {}).get(kind)
    if c is None:
        wrong.append('%s: %s names no commit of the stack' % (where, m.group(0)))
    return c or m.group(0)


def plain(where, t):
    t = re.sub(r'\{(stack|commit|start|last)(?: ([A-Z]))?\}', lambda m: named(where, m), t.replace('`', ''))
    wrong.extend('%s: not ASCII: %r' % (where, t[max(0, i - 30):i + 10]) for i, c in enumerate(t) if ord(c) > 127)
    if t.count('@@') % 2:
        wrong.append('%s: an @@ sign without its second' % where)
    places.extend('%s: %s' % (where, ' '.join(p.split())) for p in t.split('@@')[1::2])
    return t


table = {}
for m in re.finditer(r'^\| ([A-Z]) \| `([a-z0-9-]+)` \| (.*?) \| ([0-9]) \| ([0-9]+) \|$', rec, flags=re.M):
    table[m.group(1)] = dict(slug=m.group(2), title=m.group(3).replace('`', ''), phase=m.group(4), minutes=int(m.group(5)))
if list(table) != list(R) or any(table[r]['title'] != R[r]['title'] for r in R):
    sys.exit('the table of the record and lists46.py name other rungs or titles, or in another order: %s, %s' % (list(table), list(R)))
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
i = rec.index('\n### What every agent reads first\n')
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
     '// Generated by explorations/compile-ladder/plan-46/manifest/gen46.py from',
     '// CLIMB-BATCH-46.md and lists46.py; check46.js checks it.',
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
          *(['    expectedCounts: %s,' % js(f['counts'])] if f.get('counts') else []),
          *(['    stackedOn: { start: %s, rungs: %s },' % (js(stack['rungs'][r]['start']), js(stack['rungs'][r]['beneath']))] if stack['rungs'].get(r, {}).get('beneath') else []),
          '    title: ' + js(t['title']) + ',', '    blurb: ' + js(f['blurb']) + ',', '    section: %s_SECTION,' % r,
          '    pointsToReport: ['] + ['      ' + js(p) + ',' for p in points[r]] + ['    ],',
          '    briefing: ['] + ['      ' + js(b[0]) + ',' for b in f['briefing']] + ['    ],',
          '    reasons: ['] + ['      ' + js(b[1]) + ',' for b in f['briefing']] + ['    ],',
          '    checks: ['] + ['      ' + js(b[0]) + ',' for b in f['briefing'] if CHECK in b] + ['    ] }', '']
L += ['const RUNGS = [' + ', '.join(r + '_ENTRY' for r in IDS) + ']', 'const BATCH_INTRO = ' + js(intro)]
out = os.path.join(os.environ.get('OUT46', os.path.join(ROOT, 'tmp')), 'manifest%s.js' % BATCH)
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write('\n'.join(L) + '\n')
print('batch', BATCH, 'rungs', ', '.join(IDS), 'wrote', out, len(L), 'lines; the intro', len(intro), 'characters; sections', ', '.join('%s %d' % (r, len(sections[r])) for r in IDS))
