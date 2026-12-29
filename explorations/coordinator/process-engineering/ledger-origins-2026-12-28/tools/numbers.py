#!/usr/bin/env python3
"""The numbers of the study (../PLAN.md), from what the judges wrote: numbers.py [FOLDER]   prints them, and writes ../evidence/numbers.json

FOLDER is judged/ unless named. It reads there: whole-MODEL-*.jsonl, the judges of the whole run; pilot-sonnet-* and pilot-opus-*, which count
where the two give the same verdict; settled.jsonl, the answer of whoever read the rows on which they differ, one row a line, as a judge
writes it; and faults-*. All numbers count rows, not gaps: one gap can have several rows. How many rows a repair closes, and how much of the
open rows each batch closed, are factors.py's and need no judge.

A share is [percent, low, high]. Every open row is judged, so a share of the open rows is a count, and its three numbers are the same. The closed
ones stand on a random sample, with Wilson's interval at 95 %. `all` is both together: the open rows of the day of the draw (evidence/drawn.json)
and the closed ones from R-310 on.
verdict    a bug, by whose line it is; a missing thing, which is nobody's bug; or aside, a wrong test, tool or text, by its writer
left       a commit of ours that worked in the affected method while the row was open, and left the gap: `kept`, knowing it, or `missed`. Missed
           with the row in its briefing is the worker's, without it the planner's. The candidates are touched.py's
age        four quarters by the batch that the row's finder names, else by the landing at which it first stood
faults     our own, from faults-*.jsonl, climb batches 11 to 46. For most batches they come from the review's list of misses, which can leave some
           out. For climb batches 13, 24 and 35 the skeptics' reports were read as well, and what the list lacked is marked `extra`. The share
           of the faults that the list had there, `the lists hold`, raises the count of every batch known by its list alone
caught     those faults that a check found before the landing, raised in the same way
escaped    bugs of ours filed from climb batch 11 on that a check could have shown before the landing: all but those whose `check` is `found`,
           known by then and put off as a row, or `none`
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
verdict = lambda r: r['kind'] if r['kind'] == 'missing' else r['kind'] + ' of ' + r.get('whose', '?')
beside = lambda r: sorted((x['commit'][:7], x['how']) for x in r.get('left', []))
V = {r['n']: r for r in whole}; apart, apart_left = [], []
for n, r in two[0].items():
    if n in settled: V[n] = {**r, **settled[n]}
    elif n in two[1] and verdict(two[1][n]) == verdict(r):
        V[n] = r
        if beside(two[1][n]) != beside(r): apart_left.append(n)
    else: apart.append(n)
faults = read('faults')
drawn = draw.drawn(); OPEN, CLOSED, SAMPLE = drawn['open'], drawn['closed'], drawn['closed_sample']; pop = OPEN + CLOSED; opens = set(OPEN)

# The ledger over the landings: where each row first stood, who found it and in which batch.
opened, who, order, age = {}, {}, [], {}; now = {}
for i, (b, h, cur) in enumerate(flow.landings()):
    order.append(b)
    for n, c in cur.items():
        if n not in opened:
            opened[n] = i; who[n] = flow.finder(c); m = re.search(r'climb batch (\d+)(\w?)', c[6]); k = m and m[1] + m[2]
            age[n] = order.index(k) if k in order else -1 if m and int(m[1]) < 10 else i
    now = cur
size = flow.sizes(); is_open = opens.__contains__
CUTS = {'open': is_open, 'closed': lambda n: not is_open(n), 'all': lambda n: True}

def share(test, sub=lambda n: True):
    No, Nc = sum(map(sub, OPEN)), sum(map(sub, CLOSED)); o, d = ([n for n in x if n in V and sub(n)] for x in (OPEN, SAMPLE))
    if not No + Nc or (No and not o) or (Nc and not d): return None
    ko = No * sum(map(test, o)) / len(o) if o else 0; lo = p = hi = 0
    if d:
        k = sum(map(test, d)); n = len(d); z = 1.96; p = k / n; q = 1 + z * z / n
        mid = (p + z * z / (2 * n)) / q; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / q; lo, hi = max(0, mid - h), min(1, mid + h)
    return [round(100 * (ko + Nc * x) / (No + Nc), 1) for x in (p, lo, hi)]
rows = lambda s, sub=lambda n: True: s and [round(x * sum(map(sub, pop)) / 100) for x in s]
cuts = lambda test: {k: share(test, f) for k, f in CUTS.items()}
field = lambda k, x: lambda n: V[n].get(k) in x
kind = lambda k, w=None: lambda n: V[n]['kind'] == k and (w is None or V[n].get('whose') == w)
ours, theirs = kind('bug', 'ours'), kind('bug', 'theirs')
area = lambda n: (re.search(r'\((.+?)\)', now[n][3]) or [0, 'none named'])[1] if n in now else 'none named'; tally = lambda xs: dict(collections.Counter(map(str, xs)).most_common())
O = {}
O['read'] = {'open rows judged': f'{sum(n in V for n in OPEN)} of {len(OPEN)}', 'closed rows judged': f'{sum(n in V for n in SAMPLE)}, drawn from {len(CLOSED)}', 'pilot: judged by both': sum(n in two[1] for n in two[0]),
    'pilot: the verdicts differ, and nobody has settled it': sorted(apart), 'pilot: who left it differs, and nobody has settled it': sorted(apart_left), 'faults': len(faults), 'lines that are no JSON': bad}
O['BUGS OF OURS'] = cuts(ours); O["BUGS OF THE TEAM'S"] = cuts(theirs); O['MISSING: specified, and not built'] = cuts(kind('missing'))
O['a wrong test, tool or text of ours'] = cuts(kind('aside', 'ours')); O["a wrong test, tool or text of the team's"] = cuts(kind('aside', 'theirs'))
judged = [n for n in OPEN + SAMPLE if n in V]
O['the judged rows, by area'] = {a: tally(verdict(V[n]) for n in judged if area(n) == a) for a, _ in collections.Counter(map(area, judged)).most_common()}
by_age = sorted(pop, key=lambda n: (age.get(n, 0), n)); q = -(-len(pop) // 4); name = lambda i: 'before 11' if i < 0 else order[i]
O['bugs of ours, by age'] = {f'found from batch {name(age.get(c[0], 0))} to {name(age.get(c[-1], 0))}': share(ours, set(c).__contains__) for c in (by_age[i:i + q] for i in range(0, len(pop), q))}

# The rows that somebody of ours worked beside and left.
W = {int(k): v for k, v in json.load(open(here + '/../evidence/worked-beside.json')).items()}
how = lambda h: lambda n: any(x['how'] == h for x in V[n].get('left', []))
entry = lambda n, c: next((x for x in W.get(n, []) if x['commit'][:7] == c[:7]), {})
times = [(n, x, entry(n, x['commit'])) for n in judged for x in V[n].get('left', [])]
O['WORKED BESIDE IT AND LEFT IT: rows'] = {'kept, knowing it': cuts(how('kept')), 'missed': cuts(how('missed')), 'open rows with a candidate, by script': f'{sum(n in W for n in OPEN)} of {len(OPEN)}'}
O['  missed, the times'] = {'in all': sum(x['how'] == 'missed' for _, x, _ in times), "the briefing named the row: the worker's": sum(x['how'] == 'missed' and x['briefed'] for _, x, _ in times),
    "it did not: the planner's": sum(x['how'] == 'missed' and not x['briefed'] and 'batch' in e for _, x, e in times), 'by no rung of a batch': sum(x['how'] == 'missed' and not x['briefed'] and 'batch' not in e for _, x, e in times)}
when = lambda d: 'before P-180 (23 November)' if d < '2026-11-24' else 'while the batch records asked for it' if d < '2026-12-23' else 'since 23 December'
O['  kept and missed, over time'] = {t: tally(x['how'] for _, x, e in times if e and when(e['date']) == t) for t in ('before P-180 (23 November)', 'while the batch records asked for it', 'since 23 December')}
O['  what was missed: verdicts'] = tally(verdict(V[n]) for n in judged if how('missed')(n))
O['  MISSED'] = [f"R-{n} ({verdict(V[n])}, {'open' if is_open(n) else 'closed'}): {x['commit'][:10]}, " + (f"climb batch {e['batch']} rung {e['rung']}" if 'batch' in e else 'no rung') + (', briefed' if x['briefed'] else '') + f": {x['why']}" for n, x, e in times if x['how'] == 'missed']
O['  KEPT'] = [f"R-{n} ({verdict(V[n])}, {'open' if is_open(n) else 'closed'}): {x['commit'][:10]}, " + (f"climb batch {e['batch']} rung {e['rung']}" if 'batch' in e else 'no rung') + f": {x['why']}" for n, x, e in times if x['how'] == 'kept']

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
O['why open rows are open'] = tally(V[n].get('open_because') for n in OPEN if n in V)
O['TO CLOSE: gone on main, by the judge\'s run'] = sorted(n for n in V if V[n].get('open_because') == 'done' and is_open(n))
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
