#!/usr/bin/env python3
# The counts behind ../DESIGN.md, made on 2 January 2027 by script alone, from the episodes, the topics of the annotated points, the matters that join topics
# (reading-blocks/across-matters.json) and the blind reader's chains (subjects/answer.md). It prints:
#   1 what joins what: topics, matters, episodes
#   2 when a matter came up again, would its earlier episodes have been found from the curator's first message alone?
#   3 a later episode of a chain: is its tie to an earlier one on file already?
#   4 how many links the arcs on the record would have, and how large they would be at the length of the links in sample-boot.yaml
#   python3 counts.py          takes some twenty seconds
import collections, glob, json, math, os, re, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = HERE + '/../..'; W = '/home/user/fortress-transcripts-blinded/workbench/'
CHAINS_END = ('Subjects that touch', 'Came up once', 'What the short form did not let you judge')
topic, text, when, his, across = {}, {}, {}, set(), collections.defaultdict(set)
for path in glob.glob(W + 'annotations/*.jsonl'):
    for d in map(json.loads, open(path)):
        if 'points' in d: topic.setdefault(d['id'][:13], {}).update({str(p['n']): p.get('topic') or d.get('topic') for p in d['points']})
for path in glob.glob(W + 'conversation/*.jsonl'):
    for d in map(json.loads, open(path)):
        i, c = d.get('uuid', '')[:13], d.get('message', {}).get('content'); when[i] = d.get('timestamp', '')
        text[i] = c if isinstance(c, str) else ' '.join(b.get('text', '') for b in c or [] if b.get('type') == 'text')
        if d['type'] == 'user' and text[i].strip() and not text[i].startswith('<command'): his.add(i)
for path in glob.glob(W + 'across/*.jsonl'):
    for d in map(json.loads, open(path)):
        for p in d.get('points', []):
            for kind in ('to', 'restates', 'replaces'):
                for x in p.get(kind) or []:
                    if isinstance(x, dict) and x.get('judged') != 'wrong': across[d['id'][:13]].add(x['id'][:13])
raw = {os.path.basename(p)[:-5]: open(p).read() for p in sorted(glob.glob(BENCH + '/accounts/episodes/*.yaml'))}
episode = {e: yaml.load(s, Loader=yaml.BaseLoader) for e, s in raw.items()}
later = yaml.load(open(BENCH + '/accounts/later.yaml'), Loader=yaml.BaseLoader)
start = lambda e: episode[e]['when'][:10]
points = lambda s: [(m[1], m[2].split(',')) for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)', s)]
topics = {e: collections.Counter(t for m, ns in points(s) for n in ns if (t := topic.get(m, {}).get(n))) for e, s in raw.items()}
SMALL = set('the a an of to and in that it is was were for on with by as at from be had has have not which its they them their this one each before after than then no but or so into could would when what who how only all also more out up first he his him curator coordinator'.split())
def words(s): return collections.Counter(w for w in re.findall(r'[a-z][a-z-]{2,}', s.lower()) if w not in SMALL)
told = {e: words(re.split(r'\nfrom:', s)[0]) for e, s in raw.items()}
chains = {}
for part in re.split(r'(?m)^## ', open(HERE + '/subjects/answer.md').read())[1:]:
    name = part.split('\n')[0]
    if name not in CHAINS_END: chains[name] = sorted((e for e in re.findall(r'(?m)^- `(\d\d-\d\d-[a-z0-9-]+)`', part) if e in raw), key=start)
matters = {k: set(v['topics']) for k, v in json.load(open(BENCH + '/reading-blocks/across-matters.json')).items()}

print('1. WHAT JOINS WHAT')
known = set().union(*matters.values()); every = collections.Counter(t for ns in topic.values() for t in ns.values() if t)
print('   %d points with %d topics; %d matters join %d of the topics and %d of the points; %d topics have come since' % (sum(every.values()), len(every), len(matters), len(known & set(every)), sum(n for t, n in every.items() if t in known), len(set(every) - known)))
inside = {m: {e for e, c in topics.items() if sum(n for t, n in c.items() if t in v) >= 3} for m, v in matters.items()}
print('   with three points or more on a matter as the measure: %d of %d episodes lie in one, and %d matters join two episodes or more' % (len(set().union(*inside.values())), len(raw), sum(len(v) > 1 for v in inside.values())))
print('   the blind reader: %d chains with %d links; %d episodes stand in one chain or more, %d in two or more' % (len(chains), sum(map(len, chains.values())), len({e for v in chains.values() for e in v}), sum(n > 1 for n in collections.Counter(e for v in chains.values() for e in v).values())))
best = {c: max((len(set(es) & v) / len(es), m) for m, v in inside.items()) for c, es in chains.items()}
print('   how much of a chain one matter holds: FACTS %.2f, the boot %.2f; lowest: %s' % (best[[c for c in chains if c.startswith('FACTS')][0]][0], best[[c for c in chains if c.startswith('What the coordinator reads')][0]][0], '; '.join('%s %.2f' % (c[:60], v) for c, (v, _) in sorted(best.items(), key=lambda x: x[1][0])[:4])))

print('2. FROM HIS MESSAGE TO THE EARLIER EPISODES')
def frequency(cs): return collections.Counter(t for c in cs for t in c)
of_topics, of_words, N = frequency(topics.values()), frequency(told.values()), len(raw)
def weigh(cs, of):
    v = collections.Counter()
    for c in cs:
        for t, n in c.items(): v[t] += (1 + math.log(n)) * math.log((N + 1) / (of.get(t, 0) + 1))
    return v
def near(a, b):
    s = sum(x * b[t] for t, x in a.items() if t in b); return s and s / math.sqrt(sum(x * x for x in a.values()) * sum(x * x for x in b.values()))
ranks = []
for chain, es in chains.items():
    for e in es[2:]:
        m = next((i for i, _ in points(raw[e].split('\nfrom:')[1]) if i in his), None)
        if not m: continue
        a, b = weigh([collections.Counter(topic.get(m, {}).values())], of_topics), weigh([words(text[m])], of_words); order = []
        for other, xs in chains.items():
            earlier = [x for x in xs if start(x) < start(e)]
            if earlier: order.append((near(a, weigh([topics[x] for x in earlier], of_topics)) + near(b, weigh([told[x] for x in earlier], of_words)), other))
        order = [c for v, c in sorted(order, reverse=True) if v > 0]; right = [order.index(c) + 1 for c, xs in chains.items() if e in xs and c in order]; ranks.append(min(right or [99]))
print('   %d times; a right chain stands first in %s, among the first three in %s, five in %s, ten in %s' % ((len(ranks),) + tuple('%.0f %%' % (100 * sum(r <= k for r in ranks) / len(ranks)) for k in (1, 3, 5, 10))))

print('3. TIES THAT ARE ON FILE')
says, commits = {e: {m for m, _ in points(s)} for e, s in raw.items()}, {e: set(re.findall(r'\b[0-9a-f]{10}\b', s)) for e, s in raw.items()}
found = {e: str(later.get(e, '')) for e in raw}; n = collections.Counter()
for es in chains.values():
    for k, b in enumerate(es[1:], 1):
        t = set()
        for a in es[:k]:
            if says[a] & says[b]: t.add('a message in both')
            if commits[a] & commits[b]: t.add('a commit in both')
            if b in found[a] or set(re.findall(r'[0-9a-f]{8}-[0-9a-f]{4}', found[a])) & says[b]: t.add('a find about later days')
            if any(across[m] & says[a] for m in says[b]): t.add('a tie of the lens across')
        n.update(t); n['links'] += 1; n['with a tie'] += bool(t)
print('   ' + ', '.join('%s %d' % x for x in n.most_common()))

print('4. HOW LARGE')
link = [len(x['told']) + len(x['how']) + len(k) for k, x in yaml.safe_load(open(HERE + '/sample-boot.yaml'))['chain'].items()]; mean = sum(link) / len(link)
RECORD = {'FACTS': r'\bFACTS\b', 'POSITIONS': r'\bPOSITIONS\b', 'the gap ledger': r'\bledger\b', 'PLAN': r'\bPLAN\b', 'INDEX, reports and reviews': r'\bINDEX\b|\breports?\b|\breviews?\b', 'the boot': r'\bboot\b', 'the boot note and the summary': r'boot note|BOOT\.md|summary',
          'the held list': r'[Hh]eld list', 'the review queue': r'review queue|review-queue', 'the skills': r'\bskills?\b', 'briefs, role files, prompts': r'\bbriefs?\b|role file|prompt', 'the record landing': r'record[ -]landing', 'the talk, its backup, the workbench': r'transcript|backup|workbench|annotation', 'pages for the curator': r'\bpages?\b'}
total, seen = 0, set()
for name, w in RECORD.items():
    es = [e for e in raw if re.search(w, episode[e]['episode'])]; total += len(es); seen |= set(es); print('   %-38s %3d episodes name it in their first line' % (name, len(es)))
print('   together %d links out of %d episodes; at %d characters a link, as in the sample of %d, %dK characters' % (total, len(seen), mean, len(link), total * mean / 1000))
print('   all %d links of the blind reader\'s chains: %dK characters' % (sum(map(len, chains.values())), sum(map(len, chains.values())) * mean / 1000))
