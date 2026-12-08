#!/usr/bin/env python3
"""sites.py <run.txt>: the distinct error sites of the model-closure driver's output
(explorations/compile-ladder/plan-31/probes/model-closure/run.sh), as F-58 counts them: one site per
file, line and column, however many stages report it. Prints each file's count, then each site with
the first line of its message, the stages that reported it, and the message's head with the site's
sizes and names folded to a cause key (the text before the first ' - ' or the first 90 characters)."""
import re, sys, collections

sites = collections.OrderedDict()
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    if not line.startswith('@@SC ERR'):
        continue
    parts = line.rstrip('\n').split('\t')
    stage = parts[2] if len(parts) > 2 else '?'
    rest = '\t'.join(parts[3:])
    m = re.match(r'\s*(\S+?\.fs[si]):(\d+):(\d+)(?:-\d+(?::\d+)?)?:\s*(.*)', rest)
    if not m:
        continue
    path, ln, col, msg = m.groups()
    f = path.rsplit('/', 1)[-1]
    key = (f, int(ln), int(col))
    if key not in sites:
        sites[key] = [msg.strip(), set()]
    sites[key][1].add(stage)

per_file = collections.Counter(k[0] for k in sites)
for f, n in per_file.items():
    print(f'{f}\t{n}')
print(f'total\t{len(sites)}')
print()
for (f, ln, col), (msg, stages) in sorted(sites.items()):
    msg = re.sub(r'\s+', ' ', msg)
    print(f'{f}:{ln}:{col}\t{",".join(sorted(stages))}\t{msg[:260]}')
