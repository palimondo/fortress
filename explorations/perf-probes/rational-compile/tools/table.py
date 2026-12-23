#!/usr/bin/env python3
"""table.py <counts.txt> ...: one line a program, from count.sh's outputs: nodes walked in the check of the
component's body, by cause, the questions asked, and the CPU seconds of the main phases."""
import re, sys, os
C = [('targets', 'C3c'), ('coercion', 'C3b'), ('applic', 'C4'), ('ofType', 'C3 '), ('ranking', 'C2'), ('refType', 'C1'), ('rest', '(rest)')]
print('%-22s %8s' % ('million nodes:', 'body') + ''.join(' %8s' % c for c, _ in C) + ' | %7s %7s %6s %6s %6s | %6s %6s %6s %6s %6s' %
      ('build', 'tgts', 'calls', 'checks', 'exprs', 's body', 's othr', 's ovld', 's gen', 's all'))
for f in sys.argv[1:]:
    t = open(f, errors='replace').read().split('\n')
    n = {c: 0 for c, _ in C}; ev = {}; ph = {}; chk = exprs = 0; rc = [l for l in t if l.startswith('rc=')][-1]
    for l in t:
        p = l.split('\t')
        if p[0] == '@@CAUSE' and p[1].endswith('component/typecheck'):
            for c, k in C:
                if p[2].startswith(k): n[c] += int(p[4].split()[1])
        elif p[0] == '@@EVENT' and p[1].endswith('component/typecheck'): ev[p[2]] = int(p[3])
        elif p[0] == '@@CHECKS' and p[1].endswith('component/typecheck') and p[2].startswith('expressions'):
            exprs = int(p[2].split()[1]); chk = int(p[3].split()[1])
        elif p[0] == '@@PHASE': ph[p[2].split('/')[-1]] = int(p[3].split()[1]) / 1000
    al = sum(v for k, v in ph.items() if k.endswith('Phase'))
    print('%-22s %8.2f' % (os.path.basename(f)[:-4], sum(n.values()) / 1e6) + ''.join(' %8.2f' % (n[c] / 1e6) for c, _ in C) +
          ' | %7d %7d %6d %6d %6d | %6.1f %6.1f %6.1f %6.1f %6.1f %s' % (ev.get('buildCoercion', 0), ev.get('getCoercionTargetsFrom', 0), ev.get('calls', 0), chk, exprs,
          ph.get('typecheck', 0), ph.get('TypeCheckPhase', 0) - ph.get('typecheck', 0) - ph.get('overloading', 0), ph.get('overloading', 0), ph.get('CodeGenerationPhase', 0), al, '' if rc.startswith('rc=0') else rc))
