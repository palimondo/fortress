#!/usr/bin/env python3
"""The gap ledger's flow, landing by landing: rows opened, closed and open, and who found the new ones. Run from anywhere; prints text.
Rows that hold no defect are left out: those that record what works, the limits of the design, and what is so on purpose."""
import collections, csv, re, subprocess
R = '/home/user/fortress'; L = 'explorations/fortress-gap-ledger.md'
OPEN = {'NEGATIVE-VERIFIED', 'NEGATIVE-BOUNDED', 'CONTESTED'}
git = lambda *a: subprocess.run(['git', '-C', R, *a], capture_output=True, text=True, check=True).stdout
def at(commit):
    d = {}
    for line in git('show', f'{commit}:{L}').split('\n'):
        if re.match(r'\| \d+ \|', line):
            c = [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:-1]]
            if len(c) >= 8: d[int(c[0])] = c
    return d
defect = lambda c: c[3].split('(')[0].strip() not in ('design limit', 'deliberate', '—')
def finder(c):
    f = c[6].lower()
    for w, n in (('skeptic', 'skeptic'), ('probe', 'probe'), ('review', 'review'), ('audit', 'review'), ('gather', 'gate'), ('gate', 'gate'), ('judge', 'gate')):
        if w in f: return n
    return 'worker' if re.search(r'batch', f) else 'other'
last = None
for r in csv.DictReader(open(R + '/explorations/coordinator/process-engineering/record-growth/landings.csv')):
    h = r['landing_commit'].split()[0]; m = re.match(r'batch (\d+)', r['batch'])
    if not m or int(m.group(1)) < 10: continue
    cur = at(h)
    if last:
        new = [n for n in cur if n not in last and defect(cur[n])]
        gone = [n for n in cur if cur[n][2] == 'FIXED' and not (n in last and last[n][2] == 'FIXED')]
        print(f"{r['batch']:10} {git('log', '-1', '--format=%ad', '--date=short', h).strip()}  opened {len(new):3}  fixed {len(gone):3}  open {sum(c[2] in OPEN and defect(c) for c in cur.values()):3}  "
              + ', '.join(f'{k} {v}' for k, v in collections.Counter(finder(cur[n]) for n in new).most_common()))
    last = cur
