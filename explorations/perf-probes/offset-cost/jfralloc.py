#!/usr/bin/env python3
"""jfralloc.py <short.jfr> <long.jfr> <steps between> [top]: the offset-cost probe's allocation per step by class,
from JFR's jdk.ObjectAllocationSample events of two runs of one variant that differ only in their step count:
the sum of the samples' weights (the bytes that each sample stands for) by the allocated class, the long run's
less the short run's, over the steps between.  The weights are JFR's estimate; the difference cancels the start."""
import json, subprocess, sys, collections, re
def load(f):
    out = subprocess.run(['jfr', 'print', '--json', '--events', 'jdk.ObjectAllocationSample', f],
                         capture_output=True, text=True, check=True).stdout
    by = collections.Counter()
    for e in json.loads(out)['recording']['events']:
        v = e['values']
        name = v['objectClass']['name'] if v.get('objectClass') else '?'
        by[name] += v['weight']
    return by
def short(s):
    s = s.replace('com\\|sun\\|fortress\\|compiler\\|runtimeValues\\|', '').replace('fortress\\|FortressLibrary\\%', '')
    s = s.replace('com/sun/fortress/compiler/runtimeValues/', '').replace('fortress/FortressLibrary$', 'FL$')
    return re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m.group(1), 16)), s)
a, b, n = load(sys.argv[1]), load(sys.argv[2]), int(sys.argv[3]); top = int(sys.argv[4]) if len(sys.argv) > 4 else 12
d = {k: (b[k] - a[k]) / n for k in set(a) | set(b)}
tot = sum(d.values())
print(f'total {tot/1e6:.2f} MB a step')
for k, v in sorted(d.items(), key=lambda x: -x[1])[:top]:
    print(f'{v/1e6:8.3f} MB a step  {100*v/tot:5.1f} %  {short(k)[:150]}')
