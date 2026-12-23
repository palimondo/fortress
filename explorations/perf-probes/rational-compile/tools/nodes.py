#!/usr/bin/env python3
"""nodes.py <counts.txt> ...: of count.sh's outputs with the "nodes" classes: millions of nodes and CPU seconds of the
check of the component's body, of the checker's other stages, of the whole checker, and CPU seconds of the code generator."""
import sys, os
print('%-34s %9s %9s %9s | %7s %7s %7s %7s' % ('', 'body M', 'other M', 'checker M', 's body', 's other', 's check', 's gen'))
for f in sys.argv[1:]:
    n = {}; s = {}
    for l in open(f, errors='replace'):
        p = l.rstrip('\n').split('\t')
        if p[0] == '@@CAUSE' and '/component/' in p[1]: k = p[1].split('/')[-1]; n[k] = n.get(k, 0) + int(p[4].split()[1])
        elif p[0] == '@@PHASE': s[p[2].split('/')[-1] if '/component/' in p[2] or p[1] == 'phase' else 'api'] = int(p[3].split()[1]) / 1000
    body = n.get('typecheck', 0); oth = sum(n.values()) - body; tc = s.get('TypeCheckPhase', 0)
    print('%-34s %9.2f %9.2f %9.2f | %7.2f %7.2f %7.2f %7.2f' % ('/'.join(f.split('/')[-2:])[:-4], body / 1e6, oth / 1e6, (body + oth) / 1e6, s.get('typecheck', 0), tc - s.get('typecheck', 0), tc, s.get('CodeGenerationPhase', 0)))
