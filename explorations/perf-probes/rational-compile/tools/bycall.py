#!/usr/bin/env python3
"""bycall.py <counts.txt> [<n>]: the work of the body's check by the name of the call whose resolution was open:
nodes walked and CPU seconds, its arguments' own calls left out, the resolutions and the different questions among them."""
import re, sys
from collections import defaultdict
f, top = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 14
nodes, cpu, by = defaultdict(int), defaultdict(int), defaultdict(lambda: defaultdict(int)); ev = {}
for l in open(f, errors='replace'):
    p = l.rstrip('\n').split('\t')
    if len(p) > 2 and p[1].endswith('component/typecheck'):
        if p[0] == '@@CAUSE':
            c, _, n = p[2].partition(' @ '); n = n or '(no call open)'
            nodes[n] += int(p[4].split()[1]); cpu[n] += int(p[6].split()[1]); by[n][c.split(' ')[0]] += int(p[4].split()[1])
        elif p[0] == '@@EVENT' and p[2].startswith('application '): ev[p[2][12:]] = (int(p[3]), int(p[4].split()[1]))
print('%-18s %9s %7s %10s %10s   %s' % ('call', 'M nodes', 'CPU s', 'questions', 'different', 'M nodes by cause'))
def row(n, a, c, e, b): print('%-18s %9.2f %7.2f %10s %10s   %s' % (n, a / 1e6, c / 1e3, e[0], e[1], ', '.join('%s %.2f' % (k, v / 1e6) for k, v in sorted(b.items(), key=lambda x: -x[1]) if v > 5e3)))
for n in sorted(nodes, key=lambda n: -nodes[n])[:top]: row(n, nodes[n], cpu[n], ev.get(n, ('', '')), by[n])
row('all', sum(nodes.values()), sum(cpu.values()), (sum(e[0] for e in ev.values()), sum(e[1] for e in ev.values())), {})
