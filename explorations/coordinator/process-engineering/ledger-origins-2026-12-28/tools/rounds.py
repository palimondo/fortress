#!/usr/bin/env python3
"""The judges' answers as they lie in ../judged/, and the two rounds of the pilot side by side: rounds.py      prints the table

A judge writes a line for each row: pilot-MODEL-* in the first round, second-MODEL-* in the second, whole-MODEL-* in the whole run. A line without
`kind` belongs to a row that has its verdict already: it answers for commits that the first answer had left out (`-again-`). settled.jsonl
has a line for each row on which the coordinator said who is right. It goes over the answer of Opus, which counts for every other row
of the pilot on which the two models gave the same verdict.
"""
import collections, glob, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); JUDGED = HERE + '/../judged'
ROUNDS = {'pilot': 'first round', 'second': 'second round'}
verdict = lambda r: 'missing' if r['kind'] == 'missing' else r['kind'] + ' of ' + r.get('whose', '?')
left = lambda r: sorted((x['commit'][:7], x['how']) for x in r['beside'] if x['how'] != 'elsewhere')
LISTED = {int(n): [x['commit'] for x in v] for n, v in json.load(open(HERE + '/../evidence/worked-beside.json')).items()}
lacking = lambda n, r: [c for c in LISTED.get(n, []) if c[:7] not in {x['commit'][:7] for x in r['beside']}]
bad = []
def lines(kind, J=JUDGED):
    out = []
    for f in sorted(glob.glob(f'{J}/{kind}-*.jsonl') + glob.glob(f'{J}/{kind}.jsonl')):
        for i, l in enumerate(open(f), 1):
            if l.strip():
                try: out.append(json.loads(l))
                except ValueError: bad.append(f'{os.path.basename(f)}:{i}')
    return out
def rows(kind, J=JUDGED, again=True):
    """{row: answer}; the first round still called `beside` `left`"""
    got, more = {}, []
    for r in lines(kind, J):
        r = {**r, 'beside': r.get('beside', r.get('left', []))}
        if 'kind' in r: got[r['n']] = r
        else: more.append(r)
    for r in more if again else []:
        if r['n'] in got: got[r['n']]['beside'] = got[r['n']]['beside'] + [x for x in r['beside'] if x['commit'][:7] not in {y['commit'][:7] for y in got[r['n']]['beside']}]
    return got
def settled(J=JUDGED): return {r['n']: r for r in lines('settled', J)}
def table(kind, J=JUDGED):
    s, o = (rows(f'{kind}-{m}', J, again=False) for m in ('sonnet', 'opus')); two = [n for n in s if n in o]; S = settled(J); at = [n for n in two if n in S]
    tally = lambda m: dict(sorted(collections.Counter(verdict(m[n]) for n in two).items())); listed = sum(len(LISTED.get(n, [])) for n in two)
    answered = lambda m: f'{listed - sum(len(lacking(n, m[n])) for n in two)} of {listed}'
    same = sum(verdict(s[n]) == verdict(o[n]) for n in two); wrong = lambda m: sum(verdict(m[n]) != verdict({**o[n], **S[n]}) for n in at)
    return two and {'judged by both': len(two), 'the same verdict': same, 'the same on who left it': sum(left(s[n]) == left(o[n]) for n in two), 'Sonnet said': tally(s), 'Opus said': tally(o),
        'listed commits that Sonnet answered for at once': answered(s), 'listed commits that Opus answered for at once': answered(o),
        'wrong by the coordinator\'s reading': f'Sonnet {wrong(s)}, Opus {wrong(o)}, on the {len(at)} rows read' + (f'; {len(two) - same} differ' if at else '')}
if __name__ == '__main__':
    J = sys.argv[1] if len(sys.argv) > 1 else JUDGED; t = {v: table(k, J) for k, v in ROUNDS.items()}
    for k in next(filter(None, t.values()), {}): print(k + ':', *(f'\n    {v}: {x[k] if x else "not judged yet"}' for v, x in t.items()), sep='')
