#!/usr/bin/env python3
"""Merge the reviewers' verdict files with S16's decisions into one verdict file for revert-citations.py.

usage: merge-verdicts.py VERDICT_DIR DECISIONS.tsv OUT_DIR
Every reviewer verdict, then S16's decisions over them (a decision wins). Writes OUT_DIR/final.tsv, ending DONE.
Refuses an id that two reviewer files mark differently, and an unsure place left unsettled.
"""
import glob, os, sys
vdir, dec, outd = sys.argv[1:4]
V, where = {}, {}
for f in sorted(glob.glob(os.path.join(vdir, '*.tsv'))):
    for n, l in enumerate(open(f, encoding='utf-8'), 1):
        p = l.rstrip('\n').split('\t')
        if len(p) < 2: continue
        if p[0] in V and V[p[0]][0] != p[1]:
            raise SystemExit('merge: %s is %s in %s and %s in %s' % (p[0], V[p[0]][0], where[p[0]], p[1], f))
        V[p[0]] = (p[1], p[2] if len(p) > 2 else '', os.path.basename(f)); where[p[0]] = f
n_over = 0
for l in open(dec, encoding='utf-8'):
    i, v, why, src = l.rstrip('\n').split('\t')
    if i in V and V[i][0] != v: n_over += 1
    V[i] = (v, why, 's16-' + src)
left = [i for i, x in V.items() if x[0] == 'unsure']
if left: raise SystemExit('merge: unsure left: %s' % ', '.join(sorted(left)[:20]))
os.makedirs(outd, exist_ok=True)
with open(os.path.join(outd, 'final.tsv'), 'w', encoding='utf-8') as fh:
    for i in sorted(V): fh.write('%s\t%s\t%s\n' % (i, V[i][0], V[i][1]))
    fh.write('DONE\n')
c = {}
for x in V.values(): c[x[0]] = c.get(x[0], 0) + 1
print('merge: %d ids, %s; %d reviewer verdicts changed by S16' % (len(V), c, n_over))
