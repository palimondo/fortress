#!/usr/bin/env python3
"""Copy the verdicts of the ledger splits of 2026-12-02 from the gitignored
scratch tmp/overnight/ into this folder, so that a restart cannot lose them.

Run from the repository root: python3 -I <this file>. It reads
  tmp/overnight/find/f*.tsv           the find's verdicts (S01, its second run)
  tmp/overnight/splits/runs/s*.md     the split writers' output files (S14)
  tmp/overnight/splits/recheck/k*.md  the recheck's output files (S14b)
  tmp/overnight/splits/<row>/         each candidate's markers, REJECTED and halves.md
and writes, beside itself, find/, writers/, recheck/ (copies), rejections.tsv
and splits.tsv (generated). It changes nothing under tmp/.
"""
import glob, os, shutil, sys

SRC = 'tmp/overnight'
OUT = os.path.dirname(os.path.abspath(__file__))

def copy(pattern, sub):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)
    names = sorted(glob.glob(os.path.join(SRC, pattern)))
    for p in names:
        shutil.copyfile(p, os.path.join(OUT, sub, os.path.basename(p)))
    return names

def one_line(text):
    return ' '.join(text.split()).replace('\t', ' ')

find = copy('find/f*.tsv', 'find')
writers = copy('splits/runs/s*.md', 'writers')
recheck = copy('splits/recheck/k*.md', 'recheck')

judged = {}
for p in find:
    for line in open(p, encoding='utf-8'):
        cells = line.rstrip('\n').split('\t')
        if cells and cells[0].isdigit():
            judged[int(cells[0])] = cells[1]

rows = sorted(int(d) for d in os.listdir(os.path.join(SRC, 'splits')) if d.isdigit())
rej, spl = [], []
for n in rows:
    d = os.path.join(SRC, 'splits', str(n))
    has = lambda m: os.path.exists(os.path.join(d, m))
    if has('REJECTED'):
        step = 'S14b recheck' if has('WRITTEN') else 'S14 writer'
        rej.append((n, step, one_line(open(os.path.join(d, 'REJECTED'), encoding='utf-8').read())))
    elif has('APPLIED'):
        halves = open(os.path.join(d, 'halves.md'), encoding='utf-8').read() if has('halves.md') else ''
        parts = [one_line(l.lstrip('- ')) for l in halves.splitlines() if l.startswith('- ')]
        spl.append((n, 'applied', ' || '.join(parts)))
    else:
        sys.exit('row %d: neither REJECTED nor APPLIED' % n)

with open(os.path.join(OUT, 'rejections.tsv'), 'w', encoding='utf-8') as f:
    f.write('row\tstep\tfind\treason\n')
    for n, step, why in rej:
        f.write('%d\t%s\t%s\t%s\n' % (n, step, judged.get(n, 'not in the find'), why))
with open(os.path.join(OUT, 'splits.tsv'), 'w', encoding='utf-8') as f:
    f.write('row\tverdict\tfind\thalves\n')
    for n, v, h in spl:
        f.write('%d\t%s\t%s\t%s\n' % (n, v, judged.get(n, 'not in the find'), h))
print('find files %d (rows judged %d); writers %d; recheck %d; candidates %d: rejected %d (S14 %d, S14b %d), applied %d'
      % (len(find), len(judged), len(writers), len(recheck), len(rows), len(rej),
         sum(1 for r in rej if r[1] == 'S14 writer'), sum(1 for r in rej if r[1] == 'S14b recheck'), len(spl)))
