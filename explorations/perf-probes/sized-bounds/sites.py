#!/usr/bin/env python3
"""sites.py <short-run> <long-run> <steps-between>: the calls of the library's offset a step, by the source line
that indexes.  Each run is a driver's output under a variant <v>cnt (run.sh: -Dfortress.sb.count=true), which
prints the count of the calls and, for one call in 97, the callers' frames.  A site is the first frame after
the subscript operator's own (opr[] and opr[]:= in the library's array traits): its component and line.
The figures are the long run's less the short run's, over the steps between them, so the start-up's calls
(the weights read, the documents made) cancel; a sampled count is times 97."""
import re, sys, collections

def read(path):
    total = 0; every = 97; sites = collections.Counter()
    for line in open(path, errors='replace'):
        m = re.match(r'\[sb\] offset: (\d+) calls; sampled 1 in (\d+)', line)
        if m: total = int(m.group(1)); every = int(m.group(2)); continue
        m = re.match(r'\[sb\] site (\d+) (.*)', line)
        if not m: continue
        n = int(m.group(1)); frames = m.group(2).split(' <- ')
        rank = '?'
        mm = re.search(r'ReadableArray(\d)|Array(\d)', frames[0])
        if mm: rank = mm.group(1) or mm.group(2)
        site = '?'
        for f in frames[1:]:
            if r'\=_\{_\}' in f or 'DefaultTraitMethods' in f and ':-1' in f: continue
            mm = re.match(r'(?:FL|FortressLibrary|fortress\.)?\$?\\?=?([A-Za-z0-9]*)\$?.*?:(-?\d+)\s*$', f.strip())
            comp = 'FortressLibrary' if f.startswith(('FL', 'FortressLibrary')) else f.split('$')[0]
            ln = re.search(r':(-?\d+)\s*$', f.strip())
            if ln and ln.group(1) != '-1': site = '%s:%s' % (comp, ln.group(1)); break
        write = any(r'\=_\{_\}\!=' in f for f in frames[1:3])
        sites[(site, 'write' if write else 'read', rank)] += n * every
    return total, sites

a_total, a = read(sys.argv[1]); b_total, b = read(sys.argv[2]); steps = int(sys.argv[3])
print('offset: %.0f calls a step (%d and %d calls in the two runs, %d steps between)' % ((b_total - a_total) / steps, a_total, b_total, steps))
rows = sorted(((b[k] - a.get(k, 0)) / steps, k) for k in b)
for per, (site, rw, rank) in reversed(rows):
    if per < 200: continue
    print('%8.0f  %5.1f %%  %-28s %-5s rank %s' % (per, 100 * per * steps / (b_total - a_total), site, rw, rank))
