#!/usr/bin/env python3
"""The numbers of the study (../PLAN.md), from what the judges wrote: numbers.py [FOLDER]   prints them, and writes ../evidence/numbers.json

FOLDER is judged/ unless named. It reads there: whole-MODEL-*.jsonl, the judges of the whole run; pilot-sonnet-* and pilot-opus-*, which count
where the two say the same; settled.jsonl, the answer of whoever read the rows on which they differ, a line {n, whose, seen} each; and faults-*.
All numbers count rows, not gaps: one gap can have several rows. How many rows a repair closes, and how much of the open rows each batch closed,
are factors.py's and need no judge.

A share is [percent, low, high] at 95 %, for the whole population: the rows whose test passes on the original code were all judged, so they count
as they are; the rest stands on the random sample, with Wilson's interval. In `rows` a share says how many rows of the population that is.
OURS       all but the rows whose bug is in the team's original code: "We wrote it, it has a bug in it, it's ours." "Theirs is only bug in the original code."
age        four quarters by the batch that the row's finder names, else by the landing at which it first stood: a row made by a split has a late
           number and an old finder
faults     our own, from faults-*.jsonl, climb batches 11 to 46. For most batches they come from the review's list of misses, which can leave some
           out. For climb batches 13, 24 and 35 the skeptics' reports were read as well, and what the list lacked is marked `extra`. The share
           of the faults that the list had there, `the lists hold`, raises the count of every batch known by its list alone
caught     those faults that a check found before the landing, raised in the same way
escaped    rows of ours filed from climb batch 11 on that a check could have shown before the landing: all but those whose `check` is `found`, known
           by then and put off as a row, or `none`
leftover   rows whose case an earlier repair, closed at most five landings before, left out though one rule governs both
"""
import collections, glob, json, math, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import draw, flow
J = sys.argv[1] if len(sys.argv) > 1 else here + '/../judged'
bad = []
def read(kind):
    out = []
    for f in sorted(glob.glob(f'{J}/{kind}-*.jsonl') + glob.glob(f'{J}/{kind}.jsonl')):
        for i, l in enumerate(open(f), 1):
            if l.strip():
                try: out.append(json.loads(l))
                except ValueError: bad.append(f'{os.path.basename(f)}:{i}')
    return out
whole, settled = read('whole'), {r['n']: r for r in read('settled')}
model = next((m for m in ('opus', 'sonnet') if glob.glob(f'{J}/whole-{m}-*.jsonl')), 'sonnet')
two = [{r['n']: r for r in read('pilot-' + m)} for m in (model, 'opus' if model == 'sonnet' else 'sonnet')]
V = {r['n']: r for r in whole}; apart = []
for n, r in two[0].items():
    if n in settled: V[n] = {**r, **settled[n]}
    elif n in two[1] and two[1][n]['whose'] == r['whose']: V[n] = r
    else: apart.append(n)
faults = read('faults')
pop, sample, sus, _, _ = draw.draw(); S = set(sus); D = [n for n in sample if n in V and n not in S]; J_S = [n for n in sus if n in V]

# The ledger over the landings: where each row first stood, who found it and in which batch.
opened, who, order, age = {}, {}, [], {}; now = {}
for i, (b, h, cur) in enumerate(flow.landings()):
    order.append(b)
    for n, c in cur.items():
        if n not in opened:
            opened[n] = i; who[n] = flow.finder(c); m = re.search(r'climb batch (\d+)(\w?)', c[6]); k = m and m[1] + m[2]
            age[n] = order.index(k) if k in order else -1 if m and int(m[1]) < 10 else i
    now = cur
size = flow.sizes(); is_open = lambda n: n in now and now[n][2] in flow.OPEN
CUTS = {'all': lambda n: True, 'open': is_open, 'fixed': lambda n: not is_open(n)}

def share(test, sub=lambda n: True):
    P = [n for n in pop if sub(n)]; s = [n for n in J_S if sub(n)]; d = [n for n in D if sub(n)]; Ns = sum(n in S for n in P); Nr = len(P) - Ns
    if not d or not P or (Ns and not s): return None
    ks = Ns * sum(map(test, s)) / len(s) if s else 0; k = sum(map(test, d)); n = len(d); z = 1.96; p = k / n; q = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / q; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / q
    f = lambda x: round(100 * (ks + Nr * x) / len(P), 1)
    return [f(p), f(max(0, mid - h)), f(min(1, mid + h))]
rows = lambda s, sub=lambda n: True: s and [round(x * sum(map(sub, pop)) / 100) for x in s]
cuts = lambda test: {k: share(test, f) for k, f in CUTS.items()}
field = lambda k, x: lambda n: V[n].get(k) in x
ours, theirs = field('whose', ('ours',)), field('whose', ('theirs',))
area = lambda n: (re.search(r'\((.+?)\)', now[n][3]) or [0, 'none named'])[1] if n in now else 'none named'; tally = lambda xs: dict(collections.Counter(map(str, xs)).most_common())
O = {}
O['read'] = {'rows judged': len(V), 'of the random sample': sum(n in V for n in sample), 'whose test passes on the original code': f'{len(J_S)} of {len(sus)}', 'population': len(pop),
    'pilot: judged by both': sum(n in two[1] for n in two[0]), 'pilot: the two differ, and nobody has settled it': sorted(apart), 'faults': len(faults), 'lines that are no JSON': bad}
O['OURS'] = cuts(ours); O["THEIRS: the bug is in the team's original code"] = cuts(theirs)
O['ours in the sample, by the row\'s area'] = {a: f'{sum(ours(n) for n in x)} of {len(x)}' for a, x in sorted(((a, [n for n in sample if n in V and area(n) == a]) for a in {area(n) for n in sample if n in V}), key=lambda t: -len(t[1]))}
by_age = sorted(pop, key=lambda n: (age.get(n, 0), n)); q = -(-len(pop) // 4); name = lambda i: 'before 11' if i < 0 else order[i]
O['ours, by age'] = {f'found from batch {name(age.get(c[0], 0))} to {name(age.get(c[-1], 0))}': share(ours, set(c).__contains__) for c in (by_age[i:i + q] for i in range(0, len(pop), q))}

# Our own faults, and the checks.
B = [b for b in order if b in size]; third = lambda i: B[i * len(B) // 3:(i + 1) * len(B) // 3]
SAMPLED = ('13', '24', '35'); WHOLE = ('17', '42c', '42d', '43', '44', '44b', '45', '46')
g = [x for x in faults if x['batch'] in SAMPLED]; extra = sum(bool(x.get('extra')) for x in g); hold = 1 - extra / len(g) if g and extra < len(g) else 1
count = lambda f: sum(1 if x['batch'] in SAMPLED + WHOLE else 1 / hold for x in f)
O['the lists hold'] = f'{len(g) - extra} of {len(g)} faults of climb batches {", ".join(SAMPLED)}'
rate = {}
for i in range(3):
    t = third(i); f = [x for x in faults if x['batch'] in t]; k = count(f); r, l = (sum(size[b][j] for b in t) for j in (0, 1))
    rate[f'batches {t[0]} to {t[-1]}'] = {'faults': len(f), 'raised to': round(k), 'rungs': r, 'a rung': round(k / r, 2), 'a 1,000 lines': round(1000 * k / l, 2)}
O['our own faults, by thirds of the batches'] = rate
O['found by'] = tally(x['found_by'] for x in faults); O['weight of our own faults'] = tally(x.get('weight') for x in faults)
late = lambda n: opened.get(n, 0) >= 1; slipped = lambda n: ours(n) and V[n].get('check') not in ('found', 'none')
e = rows(share(slipped, late), late); caught = round(count([x for x in faults if x['found_by'] in ('skeptic', 'judge', 'gather', 'gate', 'merged-review')]))
before = e and [round(100 * caught / (caught + x), 1) if caught + x else None for x in (e[0], e[2], e[1])]
O['caught before the landing'] = {'caught': caught, 'escaped, rows': e, 'share': before}
O['the check that would have shown it'] = tally(V[n].get('check') for n in V if ours(n))

# The other factors.
old = {}
for i in range(3):
    t = {order.index(b) for b in third(i)}; r = sum(size[b][0] for b in third(i)); inn = lambda n: opened.get(n) in t
    s = share(lambda n: theirs(n) and who.get(n) == 'skeptic', inn); old[f'batches {third(i)[0]} to {third(i)[-1]}'] = s and [round(x / r, 2) for x in rows(s, inn)]
O['bugs of the original code that a skeptic finds, a rung'] = old
O['leftover of a repair shortly before'] = share(lambda n: V[n].get('leftover') is True)
O['open, and nobody has planned the repair'] = share(field('open_because', ('unplanned',)), is_open)
O['why open rows are open'] = tally(V[n].get('open_because') for n in sample if n in V and is_open(n))
O['TO CLOSE: gone on main, by the judge\'s run'] = sorted(n for n in V if V[n].get('open_because') == 'done')
fac = open(here + '/../evidence/factors.txt').read(); O['by script, factors.py'] = [l.strip() for l in fac.split('\n') if re.search(r' of \d+, \d+ %|Rows for a repair', l)]
repair = float(re.search(r'([\d.]+) rows for each', fac)[1])

# The readings that section 4 of the plan fixed before the run.
def between(s, no, yes): x = s[0] if isinstance(s, list) else s; return 'no data' if x is None else 'shown' if x >= yes else 'not shown' if x < no else 'mixed'
a, _, z = rate.values()
rises = bool(faults) and a['a rung'] and z['a rung'] >= 1.25 * a['a rung'] and z['a 1,000 lines'] >= 1.25 * a['a 1,000 lines']
sk = [x and x[0] for x in old.values()]
O['readings'] = {
    '1 the new code is poor': 'shown' if rises else between(share(ours), 15, 100 / 3),
    '2 our checks are poor': 'no data' if not before or not faults else {'shown': 'not shown', 'not shown': 'shown'}.get(between(before, 80, 90), 'mixed'),
    '3 we look harder, and find what was in the original code': 'no data' if None in (sk[0], sk[2]) or not sk[0] else 'shown' if sk[2] >= .75 * sk[0] else 'not shown' if sk[2] < .5 * sk[0] else 'mixed',
    '4 we count more finely (rows, not gaps)': between(repair, 1.15, 1.5),
    '5 we repair narrowly': between(O['leftover of a repair shortly before'], 5, 15),
    '6 we do not mend as we go': between(O['open, and nobody has planned the repair'], 10, 100 / 3)}
json.dump(O, open(here + '/../evidence/numbers.json' if len(sys.argv) < 2 else J + '/numbers.json', 'w'), indent=1, ensure_ascii=False)
for k, v in O.items():
    if isinstance(v, dict): print(k + ':'); [print(f'    {a}: {b}') for a, b in v.items()]
    elif isinstance(v, list) and v and isinstance(v[0], str): print(k + ':'); [print('    ' + x) for x in v]
    else: print(f'{k}: {v}')
