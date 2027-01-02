#!/usr/bin/env python3
# The passages that a model needs to judge a sentence of an episode or an arc, drawn by script from the annotations. A trial of 2 January 2027 for ../DESIGN.md, "The annotations
# bring each model its context", and no tool yet. Two widths:
#   python3 context-by-marks.py 5713c0ea-260e.4           narrow: the point with its role, his whole message where it has up to 1,500 characters, what the point answers, and the
#                                                         last word on it, where a mark leads there
#   python3 context-by-marks.py --wide 5713c0ea-260e.4    wide: also the other points of its message, what it goes back to, what later takes it up, the rest of its chain, and
#                                                         his later words on the same topic that carry weight
#   python3 context-by-marks.py --count                   over all episodes, in half a minute: how large both widths are, how often a cited point has a later word that the episode
#                                                         does not name, how often a sentence like "the curator refused" has a point of that role, and how many of his points of
#                                                         weight stand in no field. --names prints them
# The roles are the values of ../../reading-blocks/SCHEME.md. What was marked wrongly or not at all is missing here, so a model is told that this is a selection.
import collections, glob, os, re, sys, yaml
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = HERE + '/../../'
SHORT = 1500
sys.path.insert(0, HERE.split('/explorations/')[0] + '/.claude/skills/coordinator/scripts/annotate'); import marks
M = marks.Marks('annotations'); TIES, MATTERS = M.across
ROLE = dict(question='asks', request='orders', suggest='suggests', offer='offers', promise='promises', accept='says yes', reject='says no', answer='answers', inform='states', retract='takes back',
            decide='decides', standing='to hold from now on', conditional='under a condition', uncertain='not sure', negative='finds a fault', deferred='puts it off', autoNegative='did not understand',
            alloNegative='was misunderstood', alloPositive='was understood', autoPositive='says it back', executionPositive='is finished', quotative="somebody else's claim", feedbackElicitation='asks whether it got across')
WEIGHT = {'standing', 'negative', 'alloNegative', 'alloPositive', 'deferred'}
bare = lambda i: i.split('.')[0]
def role(p): return ', '.join(ROLE.get(x, x) for x in [p['act']] + list(p['more']))
def line(p, n=None):
    w = ' '.join(M.words(p).split()); w = w if n is None or len(w) <= n else w[:n].rsplit(' ', 1)[0] + ' …'
    return '%s %s, %s: "%s"%s' % (M.ts(p)[5:16].replace('T', ' '), p['id'], M.who(p['id']) + ' ' + role(p), w, M.meant(p, n or 10 ** 6))
CHAIN, TOPIC = collections.defaultdict(list), collections.defaultdict(list)
def topic(p): t = p.get('topic'); return ', '.join(t) if isinstance(t, list) else t
for q in M.points.values(): CHAIN[q.get('episode')].append(q); TOPIC[topic(q)].append(q)
CAME = collections.defaultdict(list)     # the ties of the lens "across" to a point, the other way round
for i, x in TIES.items():
    for link in ('replaces', 'restates'): [CAME[t['id']].append((link, M.points[i])) for t in x.get(link, ()) if t.get('judged') == 'right' and i in M.points]
def far(p, link): return [M.points[t['id']] for t in TIES.get(p['id'], {}).get(link, ()) if t['id'] in M.points and t.get('judged') != 'wrong']
def later(p):                            # what takes the place of a point, takes it back, or says it again, by the same speaker; each with its word
    out = {}
    for link, q in M.came[p['id']]:
        if link in ('replaces', 'retracts') or link == 'restates' and M.who(q['id']) == M.who(p['id']): out[q['id']] = ({'replaces': 'took its place', 'retracts': 'took it back', 'restates': 'said again'}[link], q)
    for link, q in CAME[p['id']]: out.setdefault(q['id'], ('took its place' if link == 'replaces' else 'said again', q))
    return sorted(out.values(), key=lambda x: (M.ts(x[1]), x[1]['at']))
def narrow(p, until='9'):
    b = bare(p['id']); out = [('the passage', p)]
    if M.who(p['id']) == 'curator' and len(M.text[b].text) <= SHORT: out += [('the same message', q) for q in M.by[b] if q is not p]
    out += [('goes back to', q) for q in M.leads(p) + far(p, 'to')][:1]
    L = [x for x in later(p) if M.ts(x[1]) <= until]
    strong = [x for x in L if x[0] != 'said again']
    return out + [x for x in strong[-1:] or L[-1:] if x[1]['id'] not in [q['id'] for _, q in out]]
def wide(p, until='9', most=12):
    out, seen = [], set()
    def add(word, qs):
        for q in qs:
            if q['id'] not in seen and M.ts(q) <= until: seen.add(q['id']); out.append((word, q))
    add('the passage', [p]); add('goes back to', M.leads(p) + far(p, 'to'))
    add('the same message', M.by[bare(p['id'])] if M.who(p['id']) == 'curator' else [q for q in M.by[bare(p['id'])] if abs(M.by[bare(p['id'])].index(q) - M.by[bare(p['id'])].index(p)) <= 2])
    add('what it replaces or takes back', M.leads(p, 'replaces') + M.leads(p, 'retracts') + far(p, 'replaces'))
    for word, q in later(p): add(word, [q])
    add('came back to it', [q for link, q in M.came[p['id']] if link == 'to'])
    chain = [q for q in CHAIN[p.get('episode')] if (M.who(q['id']) == 'curator' or q['act'] in ('retract', 'decide', 'promise'))]
    add('the rest of its chain', sorted(chain, key=lambda q: abs(seconds(q) - seconds(p)))[:most])
    t = topic(p); add('his later word on "%s"' % t, [q for q in TOPIC[t] if t and M.ts(q) > M.ts(p) and M.who(q['id']) == 'curator'
        and (q['act'] in ('reject', 'decide', 'retract') or WEIGHT & set(q['more']))][-most:])
    return out
def seconds(p): import datetime; return datetime.datetime.fromisoformat(M.ts(p).replace('Z', '+00:00')).timestamp()
size = lambda rows: sum(len(M.words(q)) + 60 for _, q in rows)
def show(rows):
    last = None
    for word, q in rows:
        if word != last: print('\n' + word.upper() if last else word.upper())
        last = word; print('  ' + line(q))
    print('\n%d passages, %d characters' % (len(rows), size(rows)))
def pointers(s): return [i for m in re.finditer(r'\b([0-9a-f]{8}-[0-9a-f]{4})\.(\d+(?:,\d+)*)', s) for i in ('%s.%s' % (m[1], n) for n in m[2].split(',')) if i in M.points]
SAYS = {'the curator refused or objected': ('curator', r'\bcurator[^.;:]{0,60}\b(refused|refuses|rejected|said no|forbade|objected)\b', {'reject', 'negative', 'alloNegative'}),
        'the coordinator promised': ('coordinator', r'\bcoordinator[^.;:]{0,60}\bpromised\b', {'promise', 'accept', 'offer'}),
        'the coordinator took back or admitted': ('coordinator', r'\bcoordinator[^.;:]{0,80}\b(took (?:it|this|that|them)? ?back|admitted|withdrew)\b', {'retract'})}
NO_TEXT = ('episode', 'when', 'from', 'commits', 'workers', 'docs', 'phases', 'kind')
def weighs(q): return M.who(q['id']) == 'curator' and (q['act'] in ('reject', 'decide', 'retract') or bool({'standing', 'negative', 'alloNegative'} & set(q['more'])))
def count(names):
    mid, near, far_, cited, moved, lost, said, left = lambda l: sorted(l)[len(l) // 2], [], [], 0, 0, [], {k: [0, []] for k in SAYS}, [0, []]
    for path in sorted(glob.glob(BENCH + 'accounts/episodes/*.yaml')):
        name, text = os.path.basename(path)[:-5], open(path).read(); d = yaml.load(text, Loader=yaml.BaseLoader); ps = list(dict.fromkeys(pointers(text))); S = set(ps); cited += len(ps)
        end = re.findall(r'\d{4}-\d\d-\d\d', d['when'])[-1] + 'T24'
        near.append(size([x for x in {q['id']: (w, q) for i in ps for w, q in narrow(M.points[i], end)}.values()])); far_ += [size(wide(M.points[i], end)) for i in ps[::9]]
        for i in ps:
            L = [q for w, q in later(M.points[i]) if w != 'said again' and M.ts(q) <= end]; moved += bool(L)
            if L and not any(q['id'] in S for q in L): lost.append((name, M.points[i], L[-1]))
        for k, v in d.items():
            own = [M.points[i] for i in pointers(str(d['from'].get(k, '')))] if k not in NO_TEXT and isinstance(v, str) else []
            for sentence in re.split(r'(?<=[.?!])\s+', v) if own else ():
                for what, (who, rx, roles) in SAYS.items():
                    if re.search(rx, sentence):
                        said[what][0] += 1
                        if not any(M.who(q['id']) == who and roles & {q['act'], *q['more']} for q in own): said[what][1].append((name, k, sentence))
        chains = {c for c, n in collections.Counter(M.points[i].get('episode') for i in ps).items() if n >= 3}; heavy = [q for c in chains for q in CHAIN[c] if weighs(q)]; left[0] += len(heavy)
        left[1] += [(name, q) for q in heavy if not any(x['id'] in S for x in M.same(q) + M.by[bare(q['id'])])]
    print('%d points cited. The narrow context of a whole episode, each passage once, in the middle: %d characters. The wide one of one point: %d, the largest %d' % (cited, mid(near), mid(far_), max(far_)))
    print('%d of the points were replaced or taken back later in the days of the episode; for %d it does not name the later word' % (moved, len(lost)))
    for what, (n, L) in said.items(): print('"%s": %d sentences, %d of them with no point of that role' % (what, n, len(L))); [print('   ', *x, sep=' | ') for x in L if names]
    print('his points of weight in the chains of the episodes: %d; %d stand in no field, nor does their message' % (left[0], len(left[1])))
    if names: [print('   ', e, line(a, 200), 'LATER', line(b, 200), sep=' | ') for e, a, b in lost]; [print('   ', e, line(q, 200), sep=' | ') for e, q in left[1]]
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--count' in a: count('--names' in a)
    elif a: [show((wide if '--wide' in a else narrow)(M.points[i])) for i in a if i in M.points]
    else: print('say which point: python3 context-by-marks.py [--wide] ID.n, or --count [--names]')
