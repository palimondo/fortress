#!/usr/bin/env python3
"""What scripts alone can say on why the ledger grows (../PLAN.md, section 4): factors.py   writes ../evidence/factors.txt and
../evidence/neighbours.json, and prints the first. It counts rows, not gaps, and judges nothing.

mending as we go   for each climb batch: the open rows that cite a file of code which its rungs edited, by the ledger as it stood at the landing
                   before, and how many of them the batch closed. Rows marked CONTESTED are left out, since they wait for an answer. A row
                   cites a file also where its fault is in another method of it, and some rows need a decision, so nobody could close them all.
left lying         rows that somebody else than a rung's worker, skeptic or gate opened, and that were open three landings later
rows for a repair  fixed rows, against the repairs that closed them: rows that name each other as siblings and that one commit closed are one
neighbours         rows that, as filed, name as a sibling a row that was closed at the same landing or at one of the five before. A sibling is
                   related, and need not have the same cause: a judge says so for the rows that he gets (origin.md, `leftover`)
"""
import collections, csv, gzip, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import flow
EV = here + '/../evidence/'
NAME = re.compile(r'([\w/.$-]+\.(?:java|scala|rats|ast|fss|fsi))\b')
EDIT = ('ProjectFortress/src/', 'ProjectFortress/src-one/', 'ProjectFortress/astgen/', 'Library/', 'ProjectFortress/LibraryBuiltin/')
GENERATED = ('parser/Fortress.java', 'templateparser/TemplateParser.java')
cells = lambda l: [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]

def edited(commits):
    out = set()
    for c in commits:
        for p in flow.git('show', '--name-only', '--format=', '--no-renames', c).split('\n'):
            if p.startswith(EDIT) and NAME.fullmatch(p) and 'JUTest' not in p and not p.endswith(GENERATED): out.add(p)
    return out
def siblings(c):
    m = re.match(r'siblings?:\s*([^.;]*)', c[7]) if len(c) > 7 else None
    return {int(x) for x in re.findall(r'\d+', m[1])} if m else set()

def main():
    L = list(flow.landings()); order = [b for b, _, _ in L]
    E = {r['row']: r for r in map(json.loads, gzip.open(EV + 'rows-evidence.jsonl.gz', 'rt'))}
    rungs = collections.defaultdict(list); out = []; say = out.append
    for r in csv.DictReader(open(EV + 'rungs.tsv'), delimiter='\t'): rungs[r['batch']] += r['commit'].split()
    opened, closed, finder = {}, {}, {}
    for i, (b, h, cur) in enumerate(L):
        for n, c in cur.items():
            if n not in opened: opened[n], finder[n] = i, flow.finder(c)
            if c[2] == 'FIXED': closed.setdefault(n, i)

    say('Mending as we go. Open rows that cite a file which the batch edited, and those of them that it closed')
    table = []
    for i, (b, h, cur) in enumerate(L):
        if not i or b not in rungs: continue
        by = collections.defaultdict(set); [by[p.split('/')[-1]].add(p) for p in edited(rungs[b])]
        was = {n: c for n, c in L[i - 1][2].items() if c[2] in ('NEGATIVE-VERIFIED', 'NEGATIVE-BOUNDED') and flow.defect(c)}
        cites = lambda c: any(p.endswith(m) for m in set(NAME.findall(' | '.join(c))) for p in by.get(m.split('/')[-1], ()))
        hit = [n for n, c in was.items() if cites(c)]; done = [n for n in hit if cur.get(n, [''] * 3)[2] == 'FIXED']
        table.append((b, len(was), len(hit), len(done))); say(f'  climb batch {b:4} open {len(was):3}  cite such a file {len(hit):3}  closed {len(done):3}')
    stretch = lambda a, z: [t for t in table if order.index(a) <= order.index(t[0]) <= order.index(z)]
    for name, a, z in (('before the order (P-180, 23 November): batches 11 to 36', '11', '36'), ('the batch records asked each rung for it: 36b to 42d', '36b', '42d'), ('since the role files of 23 December, which do not: 43 to 46', '43', '46')):
        t = stretch(a, z); k, d = sum(x[2] for x in t), sum(x[3] for x in t); say(f'  {name}: {d} of {k}, {100 * d / k:.0f} %; a batch {d / len(t):.0f} of {k / len(t):.0f}')

    say('\nLeft lying. Rows opened by probes, reviews and others, and still open three landings later')
    for who in (('probe', 'review', 'other'), ('worker', 'skeptic', 'gate')):
        k = [n for n in opened if 0 < opened[n] <= len(L) - 4 and finder[n] in who and flow.defect(L[opened[n]][2][n])]
        d = [n for n in k if L[opened[n] + 3][2].get(n, [''] * 3)[2] in flow.OPEN]; say(f"  {', '.join(who)}: {len(d)} of {len(k)}, {100 * len(d) / len(k):.0f} %")

    S = {n: siblings(cells(e['line'])) | (siblings(L[-1][2][n]) if n in L[-1][2] else set()) for n, e in E.items()}
    fix = {n: e['fix']['commit'] for n, e in E.items() if 'fix' in e}; par = {n: n for n in fix}
    def root(x):
        while par[x] != x: x = par[x]
        return x
    for n in fix:
        for x in S[n]:
            if fix.get(x) == fix[n]: par[root(n)] = root(x)
    k = len({root(n) for n in fix}); say(f'\nRows for a repair. {len(fix)} fixed rows, {k} repairs if siblings that one commit closed are one: {len(fix) / k:.2f} rows for each. The commits are {len(set(fix.values()))}, but a commit often holds several repairs')
    near = {n: sorted(x for x in siblings(cells(e['line'])) if x < n and x in closed and n in opened and 0 <= opened[n] - closed[x] <= 5) for n, e in E.items()}
    near = {n: v for n, v in near.items() if v}
    say(f'\nNeighbours. {len(near)} of {len(E)} rows, {100 * len(near) / len(E):.0f} %, name as a sibling a row that was closed at the same landing or one of the five before')
    json.dump({str(n): v for n, v in sorted(near.items())}, open(EV + 'neighbours.json', 'w'))
    open(EV + 'factors.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

if __name__ == '__main__': main()
