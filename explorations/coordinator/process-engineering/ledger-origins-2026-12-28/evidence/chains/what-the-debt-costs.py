#!/usr/bin/env python3
"""The counts of what-the-debt-costs.md, from the gap ledger as it stands and the study's judged answers. Run from the repository's root. The three lists are one reader's choice, by the claims of the open rows of the code generator, the run time, the checker and the library: valid programs whose compiled answer is wrong with no error."""
import re, json, glob, subprocess, collections
B = 'explorations/coordinator/process-engineering/ledger-origins-2026-12-28/judged/'
J = {}
for f in sorted(glob.glob(B + 'whole-sonnet-*.jsonl')) + [B + x + '.jsonl' for x in ('pilot-opus-1', 'pilot-opus-2', 'second-opus-1', 'second-opus-2', 'settled')]:
    for l in open(f, encoding='utf-8'):
        d = json.loads(l); J.setdefault(d['n'], {}).update({k: v for k, v in d.items() if v is not None})
R = {}
for l in open('explorations/fortress-gap-ledger.md', encoding='utf-8'):
    if re.match(r'\| *\d+ *\|', l):
        c = [x.strip() for x in re.split(r'(?<!\\)\|', l.strip().strip('|'))]; R[int(c[0])] = c
OPEN = sorted(n for n, c in R.items() if c[2] in ('NEGATIVE-VERIFIED', 'NEGATIVE-BOUNDED', 'CONTESTED') and n in J)
area = lambda n: (re.search(r'\((.*?)\)', R[n][3]) or ['', '?'])[1]
left = lambda n: [b for b in J[n].get('beside', []) if b['how'] in ('kept', 'missed')]
files = subprocess.run(['git', 'ls-files', 'ProjectFortress'], capture_output=True, text=True).stdout.split('\n')
suite = {re.sub(r'\.(fss|test|fsi)$', '', f.split('/')[-1]) for f in files if re.search(r'tests/', f)}
held = lambda n: any(x in suite for x in re.findall(r'\w+', R[n][5]))
CHOICE = [400, 480, 538, 694, 851, 1257, 1308, 1310, 1390, 1437, 1510, 1568, 1587, 1622, 1705, 1726, 1809, 1810, 1821, 1831, 1843, 1853]
MEMORY = [313, 466, 948, 984, 1011, 1344, 1345, 1533, 1751]
VALUE = [700, 781, 880, 904, 912, 913, 956, 1152, 1541, 1808]
core = [n for n in OPEN if area(n) in ('codegen', 'runtime')]
print('open and judged', len(OPEN), collections.Counter(area(n) for n in OPEN))
print('code generator and run time', len(core), collections.Counter((J[n].get('whose'), J[n]['kind']) for n in core), 'left beside a change', sum(bool(left(n)) for n in core))
print('left beside a change: rows', sum(bool(left(n)) for n in OPEN), 'times', sum(len(left(n)) for n in OPEN), 'three times or more', sum(len(left(n)) > 2 for n in OPEN))
print('what an earlier repair left out', sum(bool(J[n].get('leftover')) for n in OPEN), collections.Counter(J[n].get('whose') for n in OPEN if J[n].get('leftover')))
for k, l in (('wrong declaration', CHOICE), ('memory and order', MEMORY), ('wrong value or text', VALUE)):
    l = [n for n in l if n in OPEN]
    print(k, len(l), collections.Counter(J[n].get('whose') for n in l), 'no test in a suite', [n for n in l if not held(n)], 'left beside', sum(bool(left(n)) for n in l))
table = set(re.findall(r'\bR-(\d+)\b', open('explorations/representation-design/00-rungs.md', encoding='utf-8').read()))
print('rows that the rung table names', sorted(map(int, table)), 'open', [n for n in OPEN if str(n) in table])
