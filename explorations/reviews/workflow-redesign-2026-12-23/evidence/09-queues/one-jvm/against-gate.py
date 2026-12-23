"""against-gate.py <compiled out>: exit codes and messages of a compile stage against the gate's own files. A program
that the gate linked has there the link's; it is compared by its code alone."""
import os, sys, glob
G = '/home/user/fortress/tmp/gate-batch-43/suite-compiled/one/'; d = sys.argv[1]
t = lambda p: [l for l in open(p, encoding='utf-8', errors='replace') if not l.startswith('Picked up _JAVA')]
g = {r[0] + '/' + r[1]: r for r in (l.rstrip('\n').split('\t') for l in open(G + 'results.tsv'))}
r = {l.split('\t')[0]: l.split('\t')[1:] for f in glob.glob(d + '/results*') for l in open(f) if l[0] != '#'}
linked = [p for p in g if os.path.exists(G + 'raw/' + p + '.unlinked.run')]
print(len(r), 'programs,', sum(v[0] == '0' for v in r.values()), 'compiled; linked at the gate', len(linked))
print('exit code differs:', [(p, g[p][3], r[p][0]) for p in g if p not in r or g[p][3] != r[p][0]])
print('message differs:', [p for p in g if p not in linked and t(G + 'raw/' + p + '.compile') != t(d + '/raw/' + p + '.compile')])
ms = sorted((int(v[1].strip()), p) for p, v in r.items()); n = len(ms)
print('compile seconds: sum %.1f, median %.2f, 90 %% under %.2f, largest %s' % (sum(m for m, _ in ms) / 1e3, ms[n // 2][0] / 1e3, ms[int(n * .9)][0] / 1e3, ', '.join('%s %.1f' % (p.split('/')[1], m / 1e3) for m, p in ms[:-9:-1])))
print('gate: compile seconds sum', sum(int(v[5]) for v in g.values()), 'run seconds sum', sum(int(v[6] or 0) for v in g.values()))
