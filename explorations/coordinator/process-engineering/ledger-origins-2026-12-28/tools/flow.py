#!/usr/bin/env python3
"""The gap ledger's flow, landing by landing: rows opened, closed and open, and who found the new ones. Run from anywhere; prints text.
A second table sets it against the work: by six stretches of landings, the rungs, their changed lines (../evidence/rungs.tsv), the rows for each
rung and for each 1,000 lines, the rows made by a split (by the message of the filing commit), and those found and fixed within one landing.

Rows that hold no defect are left out: those that record what works, the limits of the design, and what is so on purpose."""
import collections, csv, gzip, json, os, re, subprocess
R = '/home/user/fortress'; L = 'explorations/fortress-gap-ledger.md'
HERE = os.path.dirname(os.path.abspath(__file__)) + '/../evidence/'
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
def landings():
    """(batch, commit, ledger as it stood) for each landing from climb batch 10 on; the first is only the start of the count."""
    for r in csv.DictReader(open(R + '/explorations/coordinator/process-engineering/record-growth/landings.csv')):
        m = re.match(r'batch (\d+)(\w*)', r['batch'])
        if m and int(m.group(1)) >= 10: h = r['landing_commit'].split()[0]; yield m.group(1) + m.group(2), h, at(h)
def sizes():
    s = collections.defaultdict(lambda: [0, 0, 0])
    for r in csv.DictReader(open(HERE + 'rungs.tsv'), delimiter='\t'):
        x = s[r['batch']]; x[0] += 1; x[1] += int(r['java_scala_lines']) + int(r['fortress_lines']); x[2] += int(r['patch'])
    return s

def main():
    size = sizes()
    filing = {r['row']: r['filing'] for r in map(json.loads, gzip.open(HERE + 'rows-evidence.jsonl.gz', 'rt'))}
    subject = [l.split(' ', 1) for l in git('log', '--full-history', '--format=%H %s', '--', L).split('\n') if ' ' in l]
    split = lambda n: n in filing and bool(re.search(r'\bsplit R-\d', next((v for k, v in subject if k.startswith(filing[n])), '')))
    last = None; table = []
    for b, h, cur in landings():
        if last:
            new = [n for n in cur if n not in last and defect(cur[n])]
            gone = [n for n in cur if cur[n][2] == 'FIXED' and defect(cur[n]) and not (n in last and last[n][2] == 'FIXED')]
            who = collections.Counter(finder(cur[n]) for n in new)
            print(f"{'batch ' + b:10} {git('log', '-1', '--format=%ad', '--date=short', h).strip()}  opened {len(new):3}  fixed {len(gone):3}  open {sum(c[2] in OPEN and defect(c) for c in cur.values()):3}  "
                  + ', '.join(f'{k} {v}' for k, v in who.most_common()))
            table.append((b, len(new), len(gone), sum(cur[n][2] == 'FIXED' for n in new), sum(map(split, new)), who))
        last = cur
    print('\nAgainst the work done, in six stretches of landings (rung lines: Java, Scala and Fortress, added and deleted, no tests; a moved line counts twice)')
    k = -(-len(table) // 6)
    for i in range(0, len(table), k):
        t = table[i:i + k]; o = sum(x[1] for x in t); rungs, lines, patched = (sum(size[x[0]][j] for x in t) for j in (0, 1, 2)); w = sum((x[5] for x in t), collections.Counter())
        print(f"batches {t[0][0]:>3} to {t[-1][0]:4} rungs {rungs:3} (patched {patched:2})  lines {lines:6}  opened {o:3}  fixed {sum(x[2] for x in t):3}  a rung {o / rungs:4.1f}  a 1,000 lines {1000 * o / lines:5.1f}  by a split {sum(x[4] for x in t):3}  "
              f"found and fixed in one landing {sum(x[3] for x in t):3}  a rung by workers {w['worker'] / rungs:.1f}, skeptics {w['skeptic'] / rungs:.1f}; by probes {w['probe']}, reviews {w['review']}")
if __name__ == '__main__': main()
