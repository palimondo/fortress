#!/usr/bin/env python3
"""parts.py <jfr-dir> <label>...: section 7's table of REPORT.md (perf-probes/unboxing-sliceH): for each program, each
recording's time by part (jfr-breakdown.py's "time by part", % of the worker's execution samples by the leaf frame) and
the inclusive shares of the named operations, one column a label, from jfr-<prog>-<label>.breakdown."""
import os, re, sys
d = sys.argv[1]; labels = sys.argv[2:]
PARTS = ['lookup', 'stm', 'cell', 'store', 'box', 'types', 'forkjoin', 'numbers', 'mulrec', 'nops', 'libclos', 'libobj', 'program', 'jdk', 'other']
NAMED = [('the library matrix product', 'product'), ('Adam', 'Adam'), ('the row lift', 'row lift'), ('a subarray assignment', 'subarray'),
         ('the loader of the weights', 'loader')]
for prog in ['c4', 'c5']:
    tab = {}
    for l in labels:
        p = os.path.join(d, f'jfr-{prog}-{l}.breakdown')
        if not os.path.exists(p): continue
        sec = ''; t = {}
        for line in open(p):
            if line.startswith('#'): sec = line; continue
            if sec.startswith('## time by part'):
                m = re.match(r'(\w+)\s+([\d.]+)%', line)
                if m: t[m.group(1)] = float(m.group(2))
            elif sec.startswith('## inclusive shares'):
                m = re.match(r'\s*([\d.]+)%\s+(.*)', line)
                if m:
                    for k, short in NAMED:
                        if m.group(2).startswith(k): t[short + ', inclusive'] = float(m.group(1))
        tab[l] = t
    ls = [l for l in labels if l in tab]
    print(f'\n{prog.upper()}: % of the worker\'s execution samples, one thread')
    print('| part | ' + ' | '.join(ls) + ' |'); print('|---|' + '---|' * len(ls))
    for k in PARTS + [s + ', inclusive' for _, s in NAMED]:
        if any(tab[l].get(k) for l in ls):
            print(f'| {k} | ' + ' | '.join(f'{tab[l].get(k, 0):.1f}' for l in ls) + ' |')
