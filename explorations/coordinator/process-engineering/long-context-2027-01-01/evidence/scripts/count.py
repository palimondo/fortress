"""count.py OUT: counts from OUT/data.json (data.py) what 04-the-answers.md rests on, and writes ../05-the-counts.md.
Ranges are 95 %, from drawing whole contexts (or days) again, since the turns of one context hang together."""
import collections, json, math, os, random, re, statistics as st, sys

D = json.load(open(os.path.join(sys.argv[1], 'data.json')))
HERE = os.path.dirname(os.path.abspath(__file__))
WRONG = collections.defaultdict(list)
for x in D['wrong']:
    WRONG[x['id']].append(x)
TEXT = {x['id']: x['text'] for x in D['his']}
ADMIN = re.compile(r'compact|context window|token spend|usage|reboot|/clear|boot\b|good night|see you|continue auto', re.I)
TURNS = [x for x in D['turns'] if x['full'] and x['nth'] > 1 and x['final']]
HIS = [x for x in D['his'] if x['marked'] and x['full'] and x['nth'] > 1]
BANDS = [0, 200, 300, 400, 500, 600, 700, 1000]
OUT = []
say = lambda *v: OUT.append(' '.join(str(x) for x in v))

def solve(X, Y):
    n = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) for j in range(n)] + [sum(r[i] * y for r, y in zip(X, Y))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[p] = A[p], A[i]
        for r in range(n):
            if r != i:
                f = A[r][i] / A[i][i]
                A[r] = [a - f * b for a, b in zip(A[r], A[i])]
    return [A[i][n] / A[i][i] for i in range(n)]

def within(rows, group, xs, y, draws=200):
    """The slopes of y on xs, compared only inside each group, with their ranges."""
    g = collections.defaultdict(list)
    for r in rows:
        g[group(r)].append(([f(r) for f in xs], y(r)))
    groups = []
    for v in g.values():
        if len(v) >= 3:
            m, my = [sum(c) / len(v) for c in zip(*[a for a, _ in v])], sum(b for _, b in v) / len(v)
            groups.append([([a - b for a, b in zip(r, m)], b - my) for r, b in v])
    fit = lambda gs: solve([r for v in gs for r, _ in v], [b for v in gs for _, b in v])
    rnd = random.Random(1)
    drawn = [sorted(c) for c in zip(*[fit(rnd.choices(groups, k=len(groups))) for _ in range(draws)])]
    return [(b, c[int(.025 * draws)], c[int(.975 * draws)]) for b, c in zip(fit(groups), drawn)]

size, ask, place = (lambda x: x['full'] / 1e5), (lambda x: math.log(x['ask'] + 1)), (lambda x: math.log(x['nth']))
ctx, day = (lambda x: x['ctx']), (lambda x: (x['ts'][:10], x['model']))
pct = lambda t: '%+.0f %% (%+.0f to %+.0f)' % tuple(100 * (math.exp(v) - 1) for v in t)
pts = lambda t: '%+.1f (%+.1f to %+.1f)' % tuple(100 * v for v in t)
name = lambda m: (lambda a: a[0].capitalize() + ' ' + '.'.join(a[1:]))(m.split('-'))
def table(rows, f, agg, head):
    say('| %s | %s |' % (head, ' | '.join('%s' % ('under 200K' if a == 0 else 'over 700K' if a == 700 else '%d to %dK' % (a, b)) for a, b in zip(BANDS, BANDS[1:]))))
    say('|' + '---|' * len(BANDS))
    for label, sel in [(m, lambda r, m=m: r['ts'].startswith(m)) for m in ('2026-08', '2026-09', '2026-10', '2026-11', '2026-12')] + [('all', lambda r: True)]:
        cells = []
        for a, b in zip(BANDS, BANDS[1:]):
            v = [f(r) for r in rows if sel(r) and a <= r['full'] / 1000 < b]
            cells.append('%.0f (%d)' % (agg(v), len(v)) if len(v) >= 10 else '-')
        say('| %s | %s |' % (label, ' | '.join(cells)))
    say('')
share = lambda v: 100 * sum(v) / len(v)
bad = lambda x: float(bool(WRONG[x['last']]))

say('## 1. What he found fault with\n\nOf 100 of his messages, how many hold a reproach by the readers\' marks (`negative`: a named fault). In brackets the messages. The first message after an opening is left out.\n')
table(HIS, lambda r: r['reproach'], share, 'Reproach')
say('For each further 100K, in points of 100:\n')
for label, k in (('a reproach', 'reproach'), ('"you misread me"', 'misread'), ('"I don\'t follow"', 'lost'), ('praise', 'liked')):
    say('- %s: %s in the same context, %s on the same day with the same model.' % (label, pts(within(HIS, ctx, [size, ask], lambda x: float(x[k]))[0]), pts(within(HIS, day, [size, ask], lambda x: float(x[k]))[0])))
say('\n## 2. Mistakes that somebody named, at the answer that holds them\n\nFrom the lens `mistakes` (2,605 over all months). Of 100 turns that answer him, how many end in a text with such a mistake.\n')
table(TURNS, bad, share, 'Named mistake')
for label, sel in (('any', lambda m: True), ('a rule or a word that stood in the context', lambda m: m['against'] == 'in the context'), ('something settled before the last compaction', lambda m: m['against'] == 'before the last cut')):
    say('- %s: %s points for each further 100K in the same context.' % (label, pts(within(TURNS, ctx, [size, ask], lambda x: float(any(sel(m) for m in WRONG[x['last']])))[0])))
say('\n## 3. What the yardstick can tell\n\n| Model of the coordinator | turns | named mistake in 100 | his reproach in 100 |\n|---|---|---|---|')
def wilson(k, n):
    p, z = k / n, 1.96
    c, h = (p + z * z / 2 / n) / (1 + z * z / n), z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return '%.0f (%.0f to %.0f)' % (100 * p, 100 * (c - h), 100 * (c + h))
for m in sorted({x['model'] for x in TURNS}, key=lambda m: min(x['ts'] for x in TURNS if x['model'] == m)):
    t, h = [x for x in TURNS if x['model'] == m], [x for x in HIS if x['model'] == m]
    if len(t) >= 20:
        say('| %s | %d | %s | %s |' % (name(m), len(t), wilson(sum(map(bad, t)), len(t)), wilson(sum(x['reproach'] for x in h), len(h))))
near = [x for x in TURNS if x['model'] == 'opus-5-5' and '2026-10-13' <= x['ts'][:10] <= '2026-10-23']
say('\nOpus 5.5 in the days around Haiku\'s three (13 to 23 October): %s of %d turns hold a named mistake.' % (wilson(sum(map(bad, near)), len(near)), len(near)))
say('\n## 4. Thinking, which nobody has to notice\n\nThinking tokens from his message to the end of the answer, the median.\n')
table(TURNS, lambda x: x['think'], st.median, 'Thinking')
PLAIN = [x for x in TURNS if x['ask'] >= 40 and not ADMIN.search(TEXT.get(x['id'], ''))]
whole, first = (lambda x: math.log(x['think'] + 20)), (lambda x: math.log((x['first'] or 0) + 20))
say('Without very short messages and without talk of compactions, boots and usage (%d turns), at equal length of his message:\n' % len(PLAIN))
say('- for each further 100K in the same context: %s over the whole answer, %s before the first step.' % (pct(within(PLAIN, ctx, [size, ask], whole)[0]), pct(within(PLAIN, ctx, [size, ask], first)[0])))
for m in ('fable-5-1', 'opus-5-5', 'fable-5-2', 'opus-5-6'):
    say('  - %s: %s over the whole answer.' % (name(m), pct(within([x for x in PLAIN if x['model'] == m], ctx, [size, ask], whole)[0])))
a, b = within(PLAIN, day, [size, ask, place], whole)[0], within(PLAIN, day, [size, ask, place], whole)[2]
say('- size and place in the talk side by side, on the same day with the same model: %s for each 100K; %s each time that the count of his messages since the opening grows 2.7-fold. So it goes with the place more than with the size.' % (pct(a), pct(b)))
v = sorted(TURNS, key=lambda x: x['think']); k = len(v) // 3
say('- does less thinking go with more named mistakes? No: %s in 100 in the third with the least thinking, %s in the middle, %s in the third with the most. Long answers to hard matters hold more that can be wrong.' % tuple('%.0f' % share([bad(x) for x in q]) for q in (v[:k], v[k:2 * k], v[2 * k:])))

say('\n## 5. Does his anger cut the bad contexts short?\n\nIf it did, those that reach 700K would be the good ones, and a level line would hide a rise. Share of his messages after which he ended the context within three more, by compaction or `/clear`:\n')
nxt = {a['id']: b for a, b in zip(D['contexts'], D['contexts'][1:]) if a['session'] == b['session']}
g = collections.defaultdict(list)
for x in HIS:
    g[x['ctx']].append(x)
say('| Context | after a reproach | after none |\n|---|---|---|')
for lo, hi in ((0, 250), (250, 400), (400, 550), (550, 700), (700, 1000)):
    s = {True: [], False: []}
    for c, v in g.items():
        if c in nxt and 'automatic' not in (nxt[c]['opened'] or ''):
            for i, x in enumerate(v):
                if lo <= x['full'] / 1000 < hi:
                    s[x['reproach']].append(len(v) - i <= 3)
    say('| %d to %dK | %.0f %% (%d) | %.0f %% (%d) |' % (lo, hi, share(s[True]), len(s[True]), share(s[False]), len(s[False])))
say('\nNo: he ends it no sooner after a reproach.')

say('\n## 6. After the compactions that he made in anger or worry\n')
path = os.path.join(HERE, 'occasions.py')
with open(path) as f:
    source = f.read().replace('\nmain()\n', '\n')        # its list alone
scope = {'__file__': path}
exec(compile(source, path, 'exec'), scope)
ids = [l.split()[0] for l in scope['OCC']]
cs = {x['id'][:8]: x for x in D['his']}
when = lambda s: __import__('datetime').datetime.fromisoformat(s.replace('Z', '+00:00'))
lost = collections.Counter(D['where'].get(m['id']) for m in D['wrong'] if m['against'] == 'before the last cut')
chosen = []
for i in ids:
    x = cs[i]
    b = nxt.get(x['ctx'])
    if b and b['opened'] == 'a compaction by the curator' and (when(b['start']) - when(x['ts'])).total_seconds() <= 3600 and x['ctx'] not in [c for c, _ in chosen]:
        chosen.append((x['ctx'], b['id']))
before, after = [x for c, _ in chosen for x in g[c][-10:]], [x for _, c in chosen for x in g[c][:10]]
say('- %d contexts ended so within an hour. His reproaches: %.0f in 100 of his last ten messages before (%d), %.0f of the first ten after the boot (%d).' % (len(chosen), share([x['reproach'] for x in before]), len(before), share([x['reproach'] for x in after]), len(after)))
new = {c for _, c in chosen}
per = collections.Counter(x['ctx'] for x in TURNS)
opened = {c['id']: c['opened'] for c in D['contexts']}
say('- In %d of the %d contexts that followed, something settled before the cut came back as a mistake, %d things in all.' % (sum(lost[c] > 0 for c in new), len(new), sum(lost[c] for c in new)))
for label, sel in (('after these', lambda c: c in new), ('after his other compactions since September', lambda c: c not in new and opened[c] == 'a compaction by the curator'), ('after automatic ones since September', lambda c: 'automatic' in (opened[c] or ''))):
    q = [c for c in per if sel(c) and min(x['ts'] for x in TURNS if x['ctx'] == c) >= '2026-09']
    say('- Such losses for 100 answers, %s: %.1f (%d contexts).' % (label, 100 * sum(lost[c] for c in q) / sum(per[c] for c in q), len(q)))

say('\n## 7. How full the contexts were when they ended\n\n| Month | his compactions, median | by itself, median |\n|---|---|---|')
for m in ('2026-08', '2026-09', '2026-10', '2026-11', '2026-12'):
    q = {k: [a['last'] / 1000 for a, b in zip(D['contexts'], D['contexts'][1:]) if a['session'] == b['session'] and b['start'].startswith(m) and k in (b['opened'] or '')] for k in ('by the curator', 'automatic')}
    say('| %s | %s | %s |' % (m, *['%.0fK (%d)' % (st.median(v), len(v)) if v else '-' for v in q.values()]))
with open(os.path.join(HERE, 'counts-head.md')) as f:
    head = f.read()
with open(os.path.join(HERE, '..', '05-the-counts.md'), 'w') as f:
    f.write(head + '\n'.join(OUT) + '\n')
print('\n'.join(OUT))
