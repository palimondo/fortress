#!/usr/bin/env python3
"""Writes the arguments of the night's fan-out runs (fanout.js beside this file)
from the files that earlier steps left under tmp/overnight/, and prints each
arguments file's path with its counts. Read-only apart from tmp/overnight/args/.

usage: make-args.py find | split-first7 | split-rest | repoint-first7 | repoint-rest

  find            only the find's counts and its agreement with the sample
                  of 50 rows; writes nothing

  split-first7    the Opus split writer on the seven rows of the sample
  split-rest      the Opus split writers on every row that the find marked
                  several or unsure, but the seven; also prints the find's
                  counts and its agreement with the sample of 50 rows
  repoint-first7  the Sonnet repoint on the seven rows
  repoint-rest    the Sonnet repoint on every row whose split folder holds
                  WRITTEN and neither APPLIED nor REJECTED, but the seven
"""
import glob, json, os, sys

ROOT = '/home/user/fortress/'
NIGHT = ROOT + 'explorations/coordinator/overnight-2026-12-02/'
TMP = os.environ.get('OVERNIGHT_TMP', ROOT + 'tmp/overnight/')
FIRST7 = ['30', '343', '675', '854', '1036', '202', '529']
# The sample of 50 open rows of 2026-11-30, evenly spaced; an Opus worker found
# several defects in the seven above and one in each of the others.
SAMPLE = ['12', '93', '217', '1163', '392', '510', '675', '764', '854', '1036', '124', '343', '598',
          '841', '30', '172', '252', '697', '893', '1133', '538', '770', '1048', '1150', '525', '529',
          '1059', '47', '514', '52', '150', '729', '141', '931', '353', '953', '71', '368', '864',
          '941', '1080', '1119', '1169', '202', '223', '266', '285', '66', '745', '245']


def chunks(rows, size, prefix):
    return [{'name': '%s%02d' % (prefix, i // size + 1), 'items': rows[i:i + size]}
            for i in range(0, len(rows), size)]


def write(name, brief, out, model, ext, cs, effort=None):
    a = {'name': name, 'brief': NIGHT + 'briefs/' + brief, 'out': out, 'model': model,
         'ext': ext, 'chunks': cs}
    if effort:
        a['effort'] = effort
    os.makedirs(TMP + 'args', exist_ok=True)
    p = TMP + 'args/' + name + '.json'
    with open(p, 'w') as f:
        json.dump(a, f, indent=1)
    print('%s: %d chunks, %d rows' % (p, len(cs), sum(len(c['items']) for c in cs)))


def runs(name, brief, out, model, ext, cs, per_run, effort=None):
    if not cs:
        print(name + ': nothing to run')
        return
    parts = [cs[i:i + per_run] for i in range(0, len(cs), per_run)]
    for i, part in enumerate(parts):
        write(name + ('-' + 'abcdefgh'[i] if len(parts) > 1 else ''), brief, out, model, ext, part, effort)


def find():
    verdict = {}
    files = sorted(glob.glob(TMP + 'find/*.tsv'))
    unfinished = [f for f in files if not open(f).read().rstrip().endswith('DONE')]
    for f in files:
        for line in open(f):
            cells = line.rstrip('\n').split('\t')
            if len(cells) >= 2 and cells[0].strip().isdigit():
                verdict[cells[0].strip()] = cells[1].strip()
    counts = {}
    for v in verdict.values():
        counts[v] = counts.get(v, 0) + 1
    print('find: %d files, %d unfinished, %d rows judged: %s' % (
        len(files), len(unfinished), len(verdict), ', '.join('%s %d' % kv for kv in sorted(counts.items()))))
    if unfinished:
        print('unfinished: ' + ', '.join(os.path.basename(f) for f in unfinished))
    hit = [r for r in FIRST7 if verdict.get(r) == 'several']
    unsure7 = [r for r in FIRST7 if verdict.get(r) == 'unsure']
    neg = [r for r in SAMPLE if r not in FIRST7]
    fp = [r for r in neg if verdict.get(r) == 'several']
    fu = [r for r in neg if verdict.get(r) == 'unsure']
    print('sample: %d of the 7 marked several (%s), %d unsure (%s); of the other 43, %d marked several (%s), %d unsure (%s)' % (
        len(hit), ' '.join(hit), len(unsure7), ' '.join(unsure7), len(fp), ' '.join(fp), len(fu), ' '.join(fu)))
    return verdict


def split_folder_rows(marker):
    rows = []
    for d in glob.glob(TMP + 'splits/*/'):
        n = os.path.basename(d.rstrip('/'))
        if n.isdigit() and os.path.exists(d + marker):
            rows.append(n)
    return sorted(rows, key=int)


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    out = TMP + 'splits/runs/'
    if what == 'find':
        find()
    elif what == 'split-first7':
        write('split-first7', '14-split-texts.md', out, 'opus', 'md', [{'name': 's-first7', 'items': FIRST7}], 'high')
    elif what == 'split-rest':
        v = find()
        rows = sorted([r for r, x in v.items() if x in ('several', 'unsure') and r not in FIRST7], key=int)
        runs('split-rest', '14-split-texts.md', out, 'opus', 'md', chunks(rows, 10, 's'), 6, 'high')
    elif what == 'repoint-first7':
        write('repoint-first7', '18-repoint.md', out, 'sonnet', 'md', [{'name': 'r-first7', 'items': FIRST7}])
    elif what == 'repoint-rest':
        done = set(split_folder_rows('APPLIED')) | set(split_folder_rows('REJECTED'))
        rows = [r for r in split_folder_rows('WRITTEN') if r not in FIRST7 and r not in done]
        runs('repoint-rest', '18-repoint.md', out, 'sonnet', 'md', chunks(rows, 5, 'r'), 10)
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == '__main__':
    main()
