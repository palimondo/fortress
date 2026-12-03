#!/usr/bin/env python3
"""The arguments files of the night of 2026-12-04's Workflow launches (PLAN.md beside this script).

    make-args.py scen                      the scenario authors: args/S01-a.json, S01-b.json, S01-c.json
    make-args.py plans                     the chunks' plans: args/P01-a.json, P01-b.json
    make-args.py test NAME P APPLY [--questions F,F] [--key F,F] [--readers N] [--openings]
                                           one chunk's test of decisions: args/T-NAME.json
    make-args.py final P Q                 the test of the whole: args/T-final.json, the twelve scenarios of
                                           2026-11-24, graded by Fable 5.1
    make-args.py fj CHUNK [CHUNK ...]      the Fable judgement of the chunks named: args/FJ-<first>.json

It reads the chunks from the sorting map, sorting-map-2026-12-02/MAP.md, section 6, and prints each file that it
writes with its counts. It writes nothing else. VALUE is the order of the chunks by how often the skills, the
briefs of climb batches 30 to 37b, PLAN and the review queue cite their entries (counted at 23:3x UTC on
2026-12-03, before the night): the most cited first.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
NIGHT = HERE + '/'
MAP = os.path.join(ROOT, 'explorations/coordinator/sorting-map-2026-12-02/MAP.md')
KIT = os.path.join(ROOT, 'explorations/coordinator/process-engineering/record-test/2026-11-24/')
VALUE = ['runtime', 'numerals', 'natives', 'integers', 'inference', 'overloading', 'classes',
         'export', 'comprises', 'sizes', 'arrays', 'harness']
PILOT = 'inference'   # the pilot's chunk (resort-pilot-2026-12-03/runs.json); its test is the prep's
OTHERS = [c for c in VALUE if c != PILOT]


def chunks():
    text = open(MAP).read()
    sec = text.split('## 6. The chunks for the batch mode')[1].split('### Order and the parts')[0]
    out = {}
    for blk in sec.split('\n### ')[1:]:
        name = blk.split(':')[0].strip()
        m = re.search(r'^Entries: (.*)$', blk, re.M)
        out[name] = ['F-' + n for n in re.findall(r'F-(\d+)', m.group(1))]
    if sorted(out) != sorted(VALUE):
        sys.exit('the map names other chunks than VALUE: %s' % sorted(out))
    return out


def write(name, obj, note):
    os.makedirs(NIGHT + 'args', exist_ok=True)
    path = NIGHT + 'args/' + name + '.json'
    with open(path, 'w') as f:
        json.dump(obj, f, indent=1)
        f.write('\n')
    print(path, note)


def fan(prefix, letters, name, brief, out):
    cs = chunks()
    runs = {r: [] for r in letters}
    for i, c in enumerate(OTHERS):
        runs[letters[i % len(letters)]].append(c)
    for r, names in runs.items():
        write(prefix + '-' + r, {
            'name': name + '-' + r,
            'brief': NIGHT + 'briefs/' + brief,
            'out': NIGHT + out,
            'model': 'opus', 'effort': 'high', 'ext': 'md',
            'chunks': [{'name': n, 'items': cs[n]} for n in names],
        }, '%d chunks: %s' % (len(names), ', '.join(names)))


def scen():
    fan('S01', 'abc', 'scen', 'S01-scenarios.md', 'tests/')


def plans():
    fan('P01', 'ab', 'plans', 'P01-chunk-plans.md', 'runs/chunks/')


def opt(argv, flag):
    if flag in argv:
        i = argv.index(flag)
        return argv[i + 1].split(',')
    return None


def test(argv):
    name, p, apply_dir = argv[:3]
    if not os.path.isdir(apply_dir):
        sys.exit('no such chunk folder: ' + apply_dir)
    obj = {'name': name, 'dir': NIGHT + 'tests/' + name + '/', 'p': p, 'apply': os.path.abspath(apply_dir) + '/'}
    r = opt(argv, '--readers')
    obj['readers'] = int(r[0]) if r else 2
    if '--openings' in argv:
        obj['openings'] = True
    q, k = opt(argv, '--questions'), opt(argv, '--key')
    if q:
        obj['questions'] = [os.path.abspath(x) for x in q]
    if k:
        obj['key'] = [os.path.abspath(x) for x in k]
    for f in obj.get('questions', [obj['dir'] + 'questions.md']) + obj.get('key', [obj['dir'] + 'key.md']):
        if not os.path.isfile(f):
            sys.exit('missing: ' + f)
    write('T-' + name, obj, 'p %s, apply %s' % (p, obj['apply']))


def final(argv):
    p, q = argv[:2]
    write('T-final', {'name': 'final', 'dir': NIGHT + 'tests/final/', 'p': p, 'q': q, 'readers': 2,
                      'questions': [KIT + 'questions.md'], 'key': [KIT + 'key.md'], 'grader': 'fable'},
          'p %s, q %s, the twelve scenarios of 2026-11-24' % (p, q))


def fj(argv):
    write('FJ-' + argv[0], {
        'name': 'fj-' + argv[0],
        'brief': NIGHT + 'briefs/FJ-fable-chunk-judge.md',
        'out': NIGHT + 'judge/',
        'model': 'fable', 'effort': 'medium', 'ext': 'md',
        'chunks': [{'name': 'FJ-' + c, 'items': [c]} for c in argv],
    }, '%d chunks: %s' % (len(argv), ', '.join(argv)))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    cmd, rest = sys.argv[1], sys.argv[2:]
    if cmd == 'scen':
        scen()
    elif cmd == 'plans':
        plans()
    elif cmd == 'test' and len(rest) >= 3:
        test(rest)
    elif cmd == 'final' and len(rest) == 2:
        final(rest)
    elif cmd == 'fj' and rest:
        fj(rest)
    else:
        sys.exit(__doc__)
