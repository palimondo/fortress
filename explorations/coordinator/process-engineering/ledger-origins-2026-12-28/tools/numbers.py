#!/usr/bin/env python3
"""The numbers of the study (../PLAN.md), from what the judges wrote: numbers.py [FOLDER]   prints them, and writes ../evidence/numbers.json

FOLDER is judged/ unless named. It reads first-*, second-*, ruling-* and faults-*.jsonl there, with or without `trial-` before the name, and no folder below.
A row's letter is the ruling's where there is one, else the first judge's.

A share is [percent, low, high] at 95 %, for the whole population: the rows whose test passes on the team's code were all judged, so they count
as they are; the rest stands on the random sample, with Wilson's interval. In `rows` a share says how many rows of the population that is.
faults     our own, from faults-*.jsonl, climb batches 11 to 46. For most batches they come from the review's list of misses, which can leave some
           out. For climb batches 13, 24 and 35 the skeptics' reports were read as well, and what the list lacked is marked `extra`. The share
           of the faults that the list had there, `the lists hold`, raises the count of every batch known by its list alone
caught     those faults that a check found before the landing, raised in the same way
escaped    rows N and B filed from climb batch 11 on, but those whose `check` is `found` (caught, and recorded as a row) or `planned` (no fault)
narrow     a row whose `cause` names an older row that was closed at the same landing or at one of the five before it
rows_a_cause   one over the mean of 1/(1 + the other rows of the same cause): 1 if each row has a cause of its own
"""
import collections, glob, json, math, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here); sys.dont_write_bytecode = True
import draw, flow
J = sys.argv[1] if len(sys.argv) > 1 else here + '/../judged'
bad = []
def read(kind):
    out = []
    for f in sorted(glob.glob(f'{J}/{kind}-*.jsonl') + glob.glob(f'{J}/trial-{kind}-*.jsonl')):
        for i, l in enumerate(open(f), 1):
            if l.strip():
                try: out.append(json.loads(l))
                except ValueError: bad.append(f'{os.path.basename(f)}:{i}')
    return out
first, second, ruling = ({r['n']: r for r in read(k)} for k in ('first', 'second', 'ruling'))
V = {n: ruling.get(n, r) for n, r in first.items()}
faults = read('faults')
pop, sample, sus, _, sort = draw.draw(); S = set(sus); D = [n for n in sample if n in V and n not in S]; J_S = [n for n in sus if n in V]

# The ledger over the landings: where each row was opened, closed, and by whom.
opened, closed, who, order = {}, {}, {}, []; last = None; now = {}
for i, (b, h, cur) in enumerate(flow.landings()):
    order.append(b)
    for n, c in cur.items():
        if n not in opened: opened[n] = i; who[n] = flow.finder(c)
        if c[2] == 'FIXED': closed.setdefault(n, i)
    now = cur
size = flow.sizes(); is_open = lambda n: n in now and now[n][2] in flow.OPEN

def share(test, sub=lambda n: True):
    P = [n for n in pop if sub(n)]; s = [n for n in J_S if sub(n)]; d = [n for n in D if sub(n)]; Ns = sum(n in S for n in P); Nr = len(P) - Ns
    if not d or not P or (Ns and not s): return None
    ks = Ns * sum(map(test, s)) / len(s) if s else 0; k = sum(map(test, d)); n = len(d); z = 1.96; p = k / n; q = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / q; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / q
    f = lambda x: round(100 * (ks + Nr * x) / len(P), 1)
    return [f(p), f(max(0, mid - h)), f(min(1, mid + h))]
rows = lambda s, sub=lambda n: True: s and [round(x * sum(map(sub, pop)) / 100) for x in s]
L = lambda x: lambda n: V[n]['letter'] in x
field = lambda k, x: lambda n: V[n].get(k) in x
ours = L('NB'); slipped = lambda n: ours(n) and V[n].get('check') not in ('found', 'planned')
tally = lambda xs: dict(collections.Counter(map(str, xs)).most_common())
O = {}
O['read'] = {'rows judged': len(V), 'of the random sample': sum(n in V for n in sample), 'whose test passes on the team\'s code': f'{len(J_S)} of {len(sus)}', 'population': len(pop), 'looked at twice': len(second), 'ruled': len(ruling), 'faults': len(faults), 'lines that are no JSON': bad}
O['letters'] = {x: share(L(x)) for x in 'THNBMX?'}
O['ours by what the program does (N and B)'] = share(ours)
O['the lines of the fault are the revival\'s, or of both'] = {x: share(field('lines', (x,))) for x in ('team', 'revival', 'both', 'none')}
O['team\'s gap by behaviour, but in lines of ours'] = share(lambda n: L('TH')(n) and V[n].get('lines') in ('revival', 'both'))
q = -(-len(pop) // 4)
O['ours, by age'] = {f'R-{c[0]} to R-{c[-1]}': {'N and B': share(ours, set(c).__contains__), 'lines of ours': share(field('lines', ('revival', 'both')), set(c).__contains__)} for c in (pop[i:i + q] for i in range(0, len(pop), q))}
O['ours, among the open rows'] = share(ours, is_open)
O['B, all that were found'] = sorted(n for n in V if V[n]['letter'] == 'B')
O['weight of the rows that are ours'] = tally(V[n]['weight'] for n in V if ours(n)); O['weight of the sample'] = tally(V[n]['weight'] for n in sample if n in V)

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
late = lambda n: opened.get(n, 0) >= 1
esc = share(slipped, late); e = rows(esc, late); caught = round(count([x for x in faults if x['found_by'] in ('skeptic', 'judge', 'gather', 'gate', 'merged-review')]))
before = e and [round(100 * caught / (caught + x), 1) if caught + x else None for x in (e[0], e[2], e[1])]
O['caught before the landing'] = {'caught': caught, 'escaped, rows': e, 'share': before}
O['the check that would have shown it'] = tally(V[n].get('check') for n in V if ours(n))

# The other factors.
O['H'] = share(L('H'))
old = {}
for i in range(3):
    t = {order.index(b) for b in third(i)}; r = sum(size[b][0] for b in third(i)); inn = lambda n: opened.get(n) in t
    s = share(lambda n: L('TH')(n) and who.get(n) == 'skeptic', inn); old[f'batches {third(i)[0]} to {third(i)[-1]}'] = s and [round(x / r, 2) for x in rows(s, inn)]
O['old gaps that a skeptic finds, a rung'] = old
size_of = lambda n: 1 + len(set(V[n].get('cause') or []) - {n}); base = [n for n in sample if n in V]
O['rows a cause'] = base and round(len(base) / sum(1 / size_of(n) for n in base), 2)
narrow = lambda n: any(c < n and c in closed and n in opened and 0 <= opened[n] - closed[c] <= 5 for c in V[n].get('cause') or [])
O['narrow'] = share(narrow); O['M'] = share(L('M'))
O['open rows that a plain program meets'] = share(field('reach', ('plain',)), is_open)
O['why open rows are open'] = tally(V[n].get('open_because') for n in base if is_open(n))
quiet = lambda n: V[n]['reach'] == 'corner' and V[n]['weight'] != 'wrong'
O['corner rows without a wrong answer'] = {'all': share(quiet), 'open': share(quiet, is_open), 'open rows now': sum(map(is_open, pop)), 'open rows left if none of these were filed': (lambda s: s and sum(map(is_open, pop)) - rows(s, is_open)[0])(share(quiet, is_open))}

# The readings that section 4 of the plan fixed before the run.
def between(x, no, yes): return 'no data' if x is None else 'shown' if x >= yes else 'not shown' if x < no else 'mixed'
R1 = O['ours by what the program does (N and B)']; a, _, z = rate.values()
rises = bool(faults) and a['a rung'] and z['a rung'] >= 1.25 * a['a rung'] and z['a 1,000 lines'] >= 1.25 * a['a 1,000 lines']
sk = [x and x[0] for x in old.values()]
O['readings'] = {
    '1 the new code is poor': 'shown' if rises else between(R1 and R1[0], 15, 100 / 3),
    '2 our checks are poor': 'no data' if not before or not faults else {'shown': 'not shown', 'not shown': 'shown'}.get(between(before[0], 80, 90), 'mixed'),
    '3 we uncover what the team left': between(O['H'] and O['H'][0], 10, 20),
    '4 we look harder, and the store of old gaps is large': 'no data' if None in (sk[0], sk[2]) or not sk[0] else 'shown' if sk[2] >= .75 * sk[0] else 'not shown' if sk[2] < .5 * sk[0] else 'mixed',
    '5 we count more finely': between(O['rows a cause'] or None, 1.15, 1.5),
    '6 the standard moved': between(O['M'] and O['M'][0], 5, 10),
    '7 we repair narrowly': between(O['narrow'] and O['narrow'][0], 5, 15),
    '8 few open rows are worth closing': 'no data' if not O['open rows that a plain program meets'] else {'shown': 'not shown', 'not shown': 'shown'}.get(between(O['open rows that a plain program meets'][0], 25, 50), 'mixed'),
    '9 every find becomes a row': between((O['corner rows without a wrong answer']['all'] or [None])[0], 25, 50)}
json.dump(O, open(here + '/../evidence/numbers.json' if len(sys.argv) < 2 else J + '/numbers.json', 'w'), indent=1, ensure_ascii=False)
for k, v in O.items():
    print(f'{k}:' + (f' {v}' if not isinstance(v, dict) else '')); [print(f'  {a}: {b}') for a, b in v.items()] if isinstance(v, dict) else None
