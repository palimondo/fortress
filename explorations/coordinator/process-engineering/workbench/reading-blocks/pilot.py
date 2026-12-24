#!/usr/bin/env python3
"""pilot.py: the pilot of PILOT-PLAN.md, step by step. marker.py reads, this file picks the sample, makes the key and counts.

  pilot.py ARGS.json --step 1       the sample; readings 1 and 2; the key; the later goes over it, by two readers; the report
  pilot.py ARGS.json --step 2       after a mending of instruction.py by hand: readings 1m and 2m, by the readers of 1 and 2 with the
                                    mended text; the key brought to it, as marks-NAMEkeym; the later goes over that
  pilot.py ARGS.json --step 3       the other readings side by side, then 8, as far as the cap allows with the proof still to come;
                                    with numbers, such as 6, those
  pilot.py ARGS.json --step 4 N     the reader of reading N marks the stretches of the proof; and topics over them; the
                                    queries are then marks.py's
  Each step goes on where a stopped one stood.

  pilot.py ARGS.json --report       all numbers again, without a session; also in OUT/report.txt
  pilot.py ARGS.json --agree A B    two readings held side by side, value by value; --cases VALUE lists where they differ
  pilot.py ARGS.json --price        tokens and dollars of each reading, and what the whole conversation would cost

The key is a lens, marks-NAMEkey. All points of readings 1 and 2, and those marked by hand, go into one list without their origin; a
judge holds it against the text; where it differs from a reading, or found a point that neither had, another reader decides by the
rules of instruction.py. "cap" in ARGS is the most that all sessions together may cost, in dollars at list price, "plan" what a reading
should; no step starts what would go beyond the cap. "limit" ends a reading by itself, in tokens.
"""
import collections
import glob
import hashlib
import json
import math
import os
import re
import sys

import blocks as B
import instruction as I
import marker as K
import marks as Q
import reader as R
from sessions import Job, Sessions

W = B.W
SAMPLE = {      # words that a rare value tends to hold; four passages for each, not all of which will hold it
    'restates': (None, r"\b(as I said|I (?:already |just )?(?:told|asked) you|like I said|I said (?:it )?(?:before|earlier)|still waits? for your|my question from)\b"),
    'replaces': (None, r'\b(instead of what|from now on|no longer holds|takes? the place of|changes (?:the|my|your|our) (?:default|rule|position|decision)|forget (?:what|that|about))\b'),
    'autoNegative': (None, r"\b(I (?:don't|do not|can't|cannot) (?:understand|follow)|I'm lost|I am lost|what does (?:it|that) (?:even )?mean|makes no sense)\b"),
    'alloPositive': (None, r"\b(that's (?:it|right|correct)|you(?:'ve| have) (?:got it|understood|it right)|correct understanding|we(?:'re| are) aligned|exactly what I)\b"),
    'alloNegative': (None, r"\b(not what I (?:meant|said|asked)|you (?:don't|do not|didn't|did not) (?:get|understand)|misunderst\w+|misread|you missed my)\b"),
    'feedbackElicitation': (None, r"\b(do you (?:understand|see what|get what|follow|know what I)|are we aligned|is that clear|does that make sense)\b"),
    'definition': ('coordinator', r'\b(stands for|is (?:our|the|my) (?:name|word|short name) for|is what (?:we|I|the \w+) calls?|in plain words)\b'),
    'memory': ('coordinator', r"\b(from memory|I (?:didn't|did not|haven't|have not) (?:check|look|verif|measure)\w*|my guess|as far as I (?:know|remember))\b")}
CHOICE = re.compile(r'\W*((?:option )?(?:\d|[a-d])\b[^\n]{0,40})', re.I)       # five answers by a bare number; the listed ways stand before them, and are marked too
FAMILY = ({'question', 'request', 'suggest'}, {'promise', 'accept'}, {'offer', 'suggest'})        # the queries take these for one another
CLOSING = ('answer', I.DONE, 'accept')
BARS = {**{x: (.85, .95) for x in CLOSING}, 'to': (.80, .90), **{x: (.80, .85) for x in I.ACTS if x not in CLOSING}, **{x: (.70, .80) for x in (*I.MEANT, *I.ACROSS, *I.LINKS[1:], 'name')}, **{x: (.80, .85) for x in I.CLAIMS + I.ASKED}}


def tag(a, n):
    return a.get('name', 'p') + n


def used(a, column=10):
    """Dollars; or tokens, new input and output."""
    n = 0
    for path in glob.glob(a['out'] + '/*/log.tsv'):
        with open(path) as f:
            n += sum(float(x.rstrip('\n').split('\t')[10]) if column == 10 else int(x.split('\t')[5]) + int(x.split('\t')[7]) for x in f)
    return n + (a.get('unlogged', 0) if column == 10 else 0)          # what sessions had cost that were stopped before they told it


def fits(a, need, spare=0):
    return used(a) + need + spare <= a['cap']


def room(a, need):
    if not fits(a, need):
        sys.exit('stopped: $%.2f are spent, and $%.2f more would go over the cap of $%.2f' % (used(a), need, a['cap']))


def read(a, *ns):
    room(a, sum(a['readings'][n]['plan'] for n in ns))
    K.main(a['file'], *ns)


def records(a, whole=False):
    """The records of the pilot's three stretches; whole: and of the sample."""
    ids = {B.bare(r['id']) for what in a['stretches'] for r in W.stretch(what)[1] if r['kind'] in ('curator', 'coordinator')}
    if whole and os.path.exists(a['out'] + '/passages.json'):
        with open(a['out'] + '/passages.json') as f:
            ids |= {p['id'] for p in json.load(f)}
    return ids


# ---- step 1: the sample and the key ----

def sample(a):
    path = a['out'] + '/passages.json'
    if os.path.exists(path):
        return
    out_of = {B.bare(r['id']) for what in a['stretches'] + a['proof'] for r in W.stretch(what)[1]} | set(a.get('tried', ()))         # tried: the small try had these
    texts, picks, taken = [t for t in B.texts() if t.id not in out_of and t.text not in ('.', '')], [], set()
    before, last = {}, {}
    for t in texts:
        before[t.id] = last.get('coordinator' if t.who == 'curator' else 'curator')
        if t.text not in ('.', ''):
            last[t.who] = t

    def pick(value, hits, each):
        """Another day each time, by chance; both speakers alike, where both can say it."""
        days, n = set(), collections.Counter()
        for t, m in sorted(hits, key=lambda x: hashlib.sha1((value + x[0].id).encode()).hexdigest()):
            if len(days) < each and t.ts[:10] not in days and t.id not in taken and n[t.who] < math.ceil(each / len({u.who for u, _ in hits})):
                days.add(t.ts[:10])
                n[t.who] += 1
                taken.add(t.id)
                picks.append(dict(id=t.id, before=before[t.id].id if before[t.id] else None, around=list(m.span(1)), picked_for=value))
    for value, (who, words) in SAMPLE.items():
        pick(value, [(t, m) for t in texts for m in [re.search(words, B.own(t.text), re.I)] if m and who in (None, t.who)], a.get('each', 4))
    pick('choice', [(t, m) for t in texts for m in [CHOICE.match(B.own(t.text))] if m and t.who == 'curator' and len(t.text) < 60 and before[t.id] and len(re.findall(r'^\s*(?:\d|\(?[a-d]\)?)[.)] ', before[t.id].text, re.M)) > 1], a.get('choices', 5))
    with open(path, 'w') as f:
        json.dump(picks, f)
    print('%d passages: %s' % (len(picks), dict(collections.Counter(p['picked_for'] for p in picks))))


def pairs(P, O):
    """The points of two readings that stand for the same words: [(p, o)]."""
    by, out = collections.defaultdict(list), []
    for o in O:
        by[B.bare(o['id'])].append(o)
    good = sorted(((B.over(p['at'], o['at']) / (max(p['at'][1], o['at'][1]) - min(p['at'][0], o['at'][0])), n, o['id']) for n, p in enumerate(P) for o in by[B.bare(p['id'])] if B.over(p['at'], o['at'])), key=lambda x: (-x[0], x[1:]))
    left, right, old = set(range(len(P))), {o['id'] for o in O}, {o['id']: o for o in O}
    for share, n, i in good:
        if share >= 0.3 and n in left and i in right:
            left.discard(n)
            right.discard(i)
            out.append((P[n], old[i]))
    return out


def by_hand(a):
    """The points that the scheme's author marked by hand: the first and the last words of each stand in a file outside the repository."""
    out = []
    for line in open(a['by_hand']) if a.get('by_hand') and os.path.exists(a['by_hand']) else ():
        f = line.rstrip('\n').split('\t')
        t = R.records().get(f[0])
        at = t and len(f) > 3 and B.place(t.text, f[3].strip('"').replace('\\"', '"'))
        if at and f[1] in I.ACTS:
            out.append(dict(id=f[0] + '.0', at=at, act=f[1], more=[I.DONE] * (' done' in ' ' + ' '.join(f[5:])), says=' '.join(t.text[slice(*at)].split())[:160], subject='by hand'))
    return out


def pool(a):
    """One list of what readings 1 and 2 and the hand found, stored as the lens marks-NAMEpool, for the judge."""
    ids, found = records(a, True), []
    for L in ([p for i, p in Q.Marks(tag(a, n)).points.items() if B.bare(i) in ids and not p.get('made')] for n in ('1', '2')):
        both = pairs(L, found)
        for p, o in both:
            o['or'] = sorted({*o['or'], p['act']} - {o['act']})
            o['more'] = [x for x in o['more'] if x in p['more']]
        have = {id(p) for p, _ in both}
        found += [dict(id=p['id'], at=p['at'], act=p['act'], more=[x for x in p['more'] if x == I.DONE], says=p['says'], subject=p['subject'], **{'or': []}) for p in L if id(p) not in have]
    hand = [p for p in by_hand(a) if B.bare(p['id']) in ids]
    have = {id(p) for p, _ in pairs(hand, [dict(o, id='%s~%d' % (o['id'], n)) for n, o in enumerate(found)])}
    found += [dict(p, **{'or': []}) for p in hand if id(p) not in have]
    n = collections.Counter()
    for p in sorted(found, key=lambda p: (p['id'][:13], p['at'])):
        n[B.bare(p['id'])] += 1
        p['id'] = '%s.%d' % (B.bare(p['id']), n[B.bare(p['id'])])
    K.keep('marks-' + tag(a, 'pool'), found, 'pilot.py, the points of readings 1 and 2 and those by hand', 'conversation', ids)
    print('%d points in the pool, %d of them by hand alone' % (len(found), len(hand) - len(have)))


def rules(which):
    if which == 'act':
        a = I.TASK.index('**The act.**')
        return I.TASK[a:I.TASK.index('%(more)s')]
    if which in ('claims', 'asked'):
        return I.ASKS[which].rpartition('\n')[0]
    return I.TO.replace('%', '%%') if which == 'to' else I.EXTRAS if which == 'extras' else I.TASK[I.TASK.index('**What gets a line.**'):I.TASK.index('**The line of a point:**')]


def disputes(a, which, items, role, run=''):
    """items: [(key, point, said a, said b)]. Another reader takes a or b. {key: True for a}. run: the second time has a folder of its own"""
    S = Sessions('%s/disputes-%s%s' % (a['out'], which, run), a.get('lanes', 8), os.path.abspath(a['out']) + '/disputes-%s%s/claude.sh' % (which, run))
    K.wrapped(S, 16000, 'You decide between two readings, exactly in the form that is asked for.')

    def show(n, p, x, y):
        t = R.records()[B.bare(p['id'])]
        a0, b0 = max(0, p['at'][0] - 500), min(len(t.text), p['at'][1] + 300)
        return '%d. %s, in this text: "%s"\n   The words: "%s"\n   a) %s\n   b) %s' % (n, t.who, ' '.join(t.text[a0:b0].split()), K.cut(t.text[slice(*p['at'])], 600), x, y)

    def checker(some):
        def check(text):
            got = {R.number(x[0]): x[1] == 'a' for x in K.lines_any(text) if len(x) == 2 and x[1] in ('a', 'b')}
            left = [n for n in range(1, len(some) + 1) if n not in got]
            return got, ['no line for ' + ', '.join(map(str, left))] * bool(left)
        return check
    groups = [items[k:k + 25] for k in range(0, len(items), 25)]
    room(a, 0.08 * len(groups))
    got = S.ask([Job('disputes:%d' % k, (K.names(a).get(role[0], role[0]), role[1]), I.DISPUTES % (rules(which), '\n'.join(show(n, *x[1:]) for n, x in enumerate(g, 1))), checker(g)) for k, g in enumerate(groups)])
    return {g[n - 1][0]: v for g, x in zip(groups, got) if x for n, v in x.items() if n <= len(g)}


def side(p, swap):
    """The two said things change places by chance, so that "a" is nobody's."""
    return int(hashlib.sha1((p['id'] + swap).encode()).hexdigest(), 16) % 2


def key(a):
    """The judge's reading of the pool, with the other reader's word where they differ, as marks-NAMEkey."""
    J, one, two = (Q.Marks(tag(a, n)) for n in ('judge', '1', '2'))
    ids = records(a, True)
    P = [dict(p) for i, p in J.points.items() if B.bare(i) in ids and not p.get('made')]
    readings = [{j['id']: (p, M) for p, j in pairs([p for i, p in M.points.items() if B.bare(i) in ids], P)} for M in (one, two)]
    act = lambda p: '+'.join([p['act'], *[x for x in p['more'] if x == I.DONE]])
    place = lambda p, M: sorted({B.bare(t['id']) for t in p.get('to', ()) if t.get('id')}) if 'to' in p else None
    words = lambda p, M: '; '.join('"%s" (%s, %s)' % (K.cut(M.text[B.bare(t['id'])].text[slice(*(t.get('at') or [0, 200]))], 200), M.who(t['id']), t['id'][:8]) if t.get('id') and B.bare(t['id']) in M.text else 'something done' if t.get('id') else 'something from before' for t in p['to']) or 'nothing before it'
    acts, tos, new = [], [], []
    for p in P:
        others = [r[p['id']] for r in readings if p['id'] in r]
        if not others:
            new.append((p['id'], p, 'It is a point.', 'It is none.'))
        for said, items, differ in ((lambda q, M: act(q), acts, lambda q, M: act(q) != act(p)), (words, tos, lambda q, M: 'to' in p and 'to' in q and not set(place(q, M)) & set(place(p, J)) and (place(q, M) or place(p, J)))):
            other = next(((q, M) for q, M in others if differ(q, M)), None)
            if other:
                x, y = said(p, J), said(*other)
                items.append((p['id'], p, x, y, other) if side(p, 'x') else (p['id'], p, y, x, other))
    both = [(q, one) for q, _ in pairs([p for i, p in one.points.items() if B.bare(i) in ids and not p.get('made')], [p for i, p in two.points.items() if B.bare(i) in ids])]
    known = {id(q) for q, _ in pairs([q for q, _ in both], P)}
    left_out = [('+' + q['id'], q, 'It is a point: ' + q['says'], 'It is none.') for q, _ in both if id(q) not in known]          # both readers had it, and the judge not
    by = {p['id']: p for p in P}
    role = a.get('second judge', ['middle', 'medium'])
    for which, items in (('act', acts), ('to', tos)):
        for i, first in disputes(a, which, [x[:4] for x in items], role).items():
            other = next(x[4] for x in items if x[0] == i)[0]
            if first != bool(side(by[i], 'x')):
                by[i].update({'act': other['act'], 'more': [x for x in other['more'] if x == I.DONE]} if which == 'act' else {'to': other['to']})
    gone, extra = set(), []
    for i, yes in disputes(a, 'points', new + left_out, role).items():
        if i[0] != '+' and not yes:
            gone.add(i)
        elif i[0] == '+' and yes:
            extra.append(next(dict(x[1]) for x in left_out if x[0] == i))
    top = collections.Counter()
    for p in P:
        top[B.bare(p['id'])] = max(top[B.bare(p['id'])], int(p['id'].partition('.')[2]))
    for p in extra:
        top[B.bare(p['id'])] += 1
        p['id'] = '%s.%d' % (B.bare(p['id']), top[B.bare(p['id'])])
    out = [{k: v for k, v in p.items() if k != 'ground'} for p in P if p['id'] not in gone] + extra
    K.keep('marks-' + tag(a, 'key'), out, 'pilot.py, the judge and the second judge', 'conversation', ids)
    print('the key: %d points; in dispute were %d acts, %d places, %d points' % (len(out), len(acts), len(tos), len(new) + len(left_out)))


FIELD = {'extras': 'more', 'claims': 'ground', 'asked': 'asked'}


def said_by(a, go, key, r):
    """What a reader said in a later go: {point: [values]}. What the script would strike is left out."""
    M, out = Q.Marks(tag(a, key)), {}
    for p in W.everything()[0]:
        for x in B.stored('%s-%s.%s' % (go, tag(a, key), r), p) or ():
            if x['id'] in M.points:
                L = x.get(FIELD[go])
                out[x['id']] = [v for v in (L if isinstance(L, list) else [L]) if not (v == 'negative' and (M.who(x['id']) == 'coordinator' or M.points[x['id']]['act'] == 'reject'))]
    return out


def settled(a, go, one, two, judge, key='key'):
    """The key's extras or claims: what two readers both say, and where they differ, what a third says of each value."""
    name = lambda r: '%s-%s.%s' % (go, tag(a, key), r)
    said = {r: said_by(a, go, key, r) for r in (one, two)}
    M = Q.Marks(tag(a, key))
    items = [((i, v), M.points[i], '"%s" holds of it.' % v, 'It does not.') for i in said[one] if i in said[two] and i in M.points for v in {*said[one][i]} ^ {*said[two][i]} if v != '-']
    yes = disputes(a, go, items, judge, '' if key == 'key' else 'm')
    lines = []
    for i in said[one]:
        if i in said[two] and i in M.points:
            L = [v for v in said[one][i] if v in said[two][i] and v != '-'] + [v for (j, v), x in yes.items() if j == i and x]
            lines.append({'id': i, FIELD[go]: L if go == 'extras' else (L or ['-'])[0]})
    K.keep(name('settled'), lines, 'pilot.py, two readers and a judge', 'marks-' + tag(a, key))


def rekey(a, x='1m', y='2m'):
    """The key after a mending: what two readings by the mended text say otherwise than the key, or than each other, is decided again by
    the mended rules. Points that both have and the key lacks, or that only the key has, are put to the same reader."""
    T, new, ids = Q.Marks(tag(a, 'key')), [Q.Marks(tag(a, n)) for n in (x, y)], records(a)
    mine = lambda M: [dict(p) for i, p in M.points.items() if B.bare(i) in ids and not p.get('made')]
    P, role = mine(T), a.get('second judge', ['middle', 'medium'])
    L = [mine(M) for M in new]
    at = [{o['id']: p for p, o in pairs(l, P)} for l in L]
    act = lambda p: '+'.join([p['act'], *[v for v in p['more'] if v == I.DONE]])
    place = lambda p: {B.bare(t['id']) for t in p.get('to', ()) if t.get('id')}
    words = lambda p, M: '; '.join('"%s" (%s, %s)' % (K.cut(M.text[B.bare(t['id'])].text[slice(*(t.get('at') or [0, 200]))], 200), M.who(t['id']), t['id'][:8]) if t.get('id') and B.bare(t['id']) in M.text else 'something done' if t.get('id') else 'something from before' for t in p['to']) or 'nothing before it'
    acts, tos, points = [], [], []
    for p in P:
        q = [r[p['id']] for r in at if p['id'] in r]
        said = [act(o) for o in q]
        if not q:
            points.append((p['id'], p, 'It is a point.', 'It is none.'))
        elif len({act(p), *said}) > 1:
            one, two = (p, q[0]) if len(set(said)) == 1 else q
            acts.append((p['id'], p, act(one), act(two), one, two) if side(p, 'y') else (p['id'], p, act(two), act(one), two, one))
        if len(q) == 2 and all('to' in o for o in q) and 'to' in p and place(q[0]) & place(q[1]) and not place(p) & place(q[0]):
            one, two = (p, T), (q[0], new[0])
            tos.append((p['id'], p, words(*one), words(*two), p, q[0]) if side(p, 'z') else (p['id'], p, words(*two), words(*one), q[0], p))
    known = {id(p) for p, _ in pairs(L[0], P)}
    points += [('+' + p['id'], p, 'It is a point: ' + p['says'], 'It is none.') for p, _ in pairs(*L) if id(p) not in known]
    by = {p['id']: p for p in P}
    for which, items in (('act', acts), ('to', tos)):
        for i, first in disputes(a, which, [z[:4] for z in items], role, 'm').items():
            won = next(z[4 if first else 5] for z in items if z[0] == i)
            by[i].update({'act': won['act'], 'more': [v for v in won['more'] if v == I.DONE]} if which == 'act' else {'to': won['to']})
    yes = disputes(a, 'points', points, role, 'm')
    top = collections.Counter()
    for p in P:
        top[B.bare(p['id'])] = max(top[B.bare(p['id'])], int(p['id'].partition('.')[2]))
    out = [p for p in P if yes.get(p['id'], True)]
    for i, p, *_ in points:
        if i[0] == '+' and yes.get(i):
            top[B.bare(p['id'])] += 1
            out.append(dict(p, id='%s.%d' % (B.bare(p['id']), top[B.bare(p['id'])])))
            for q in P:             # what answers a point answers the pieces that it was cut into; else each piece would seem open
                if B.bare(q['id']) == B.bare(p['id']) and B.over(q['at'], p['at']) >= 0.8 * (p['at'][1] - p['at'][0]):
                    for o in out:
                        for link in I.LINKS:
                            if any(t.get('id') == q['id'] for t in o.get(link, ())):
                                o[link] = o[link] + [{'id': out[-1]['id']}]
    K.keep('marks-' + tag(a, 'keym'), [{k: v for k, v in p.items() if k != 'ground'} for p in out], 'pilot.py, the key by the mended rules', 'conversation', ids)
    print('the mended key: %d points, before %d; decided again were %d acts, %d places, %d points' % (len(out), len(P), len(acts), len(tos), len(points)))


# ---- the numbers ----

def dice(both, either):
    return '%.2f' % (2 * both / either) if either else '-'


def agree(a, x, y, ids=None, cases=None):
    """Two readings: the points in common, and for each value the share of its uses that both made."""
    M, N = Q.Marks(tag(a, x)), Q.Marks(tag(a, y))
    ids = ids or records(a, True)
    P, O = ([p for i, p in Z.points.items() if B.bare(i) in ids and not p.get('made')] for Z in (M, N))
    both = pairs(P, O)
    out = ['%s and %s: %d and %d points, %d of them in common, %.2f of the smaller reading; of both %s, curator %s, coordinator %s' % (x, y, len(P), len(O), len(both), len(both) / max(1, min(len(P), len(O))), dice(len(both), len(P) + len(O)), *[dice(sum(M.who(p['id']) == w for p, _ in both), sum(M.who(p['id']) == w for p in P) + sum(N.who(p['id']) == w for p in O)) for w in ('curator', 'coordinator')])]
    same = sum(p['act'] == o['act'] for p, o in both)
    near = sum(p['act'] == o['act'] or any({p['act'], o['act']} <= f for f in FAMILY) for p, o in both)
    c, d = collections.Counter(p['act'] for p, _ in both), collections.Counter(o['act'] for _, o in both)
    chance = sum(c[v] * d[v] for v in c) / max(1, len(both)) ** 2
    out.append('acts alike: %d of %d, and %d more inside a family; kappa %.2f' % (same, len(both), near - same, (same / max(1, len(both)) - chance) / (1 - chance) if chance < 1 else 1))
    places = [(p, o, {B.bare(t['id']) for t in p['to'] if t.get('id')}, {B.bare(t['id']) for t in o['to'] if t.get('id')}, {t['id'] for t in p['to'] if t.get('id')}, {t['id'] for t in o['to'] if t.get('id')}) for p, o in both if 'to' in p and 'to' in o]
    partner = {p['id']: o['id'] for p, o in both}
    hit = [bool(u & v) or not u and not v for _, _, u, v, _, _ in places]
    if places:
        out.append('to: the same text %.2f; the same point or no point there %.2f' % (sum(hit) / len(hit), sum(bool({partner.get(i, i) for i in s} & t) or not s and not t for *_, s, t in places) / len(hit)))
    has = lambda p, v: p['act'] == v or v in p['more'] or v in I.LINKS[1:] and bool(p.get(v))
    rows = []
    for w in ('curator', 'coordinator'):            # to accept is another thing for each: theirs closes, the coordinator's bare yes closes nothing
        m, n, k = [sum(f(p, o) for p, o in both if M.who(p['id']) == w) for f in (lambda p, o: has(p, 'accept'), lambda p, o: has(o, 'accept'), lambda p, o: has(p, 'accept') and has(o, 'accept'))]
        rows.append('  %-20s %3d and %3d, both %3d: %s' % ('accept, ' + w, m, n, k, dice(k, m + n)))
    for v in I.LINKS[1:]:
        L = [(p, o) for p, o in both if p.get(v) and o.get(v)]
        if L:
            rows.append('  %-20s where both set it, the same text for %d of %d' % (v, sum(bool({B.bare(t['id']) if t.get('id') else '?' for t in p[v]} & {B.bare(t['id']) if t.get('id') else '?' for t in o[v]}) for p, o in L), len(L)))
    for v in (*I.ACTS, I.DONE, *I.LINKS[1:], *I.MEANT, *I.ACROSS):
        m, n, k = sum(has(p, v) for p, _ in both), sum(has(o, v) for _, o in both), sum(has(p, v) and has(o, v) for p, o in both)
        if m + n:
            rows.append('  %-20s %3d and %3d, both %3d: %s%s%s' % (v, m, n, k, dice(k, m + n), '' if m + n == 0 or 2 * k >= BARS[v][0] * (m + n) else '  under its bar of %.2f' % BARS[v][0], '  too few to judge' if m + n < 20 else ''))
        if cases == v:
            rows += ['      %s %s | %s | %s' % (p['id'], '+'.join([p['act'], *p['more']]), '+'.join([o['act'], *o['more']]), K.cut(M.words(p), 160)) for p, o in both if has(p, v) != has(o, v)]
    D, E = ({(d['id'], frozenset(w for w, _, _ in B.words_of(d['name']))) for d in Z.names if d['id'] in ids} for Z in (M, N))
    alike = sum(any(i == j and u & v for j, v in E) for i, u in D)
    rows.append('  %-20s %3d and %3d, both %3d: %s' % ('names explained', len(D), len(E), alike, dice(alike, len(D) + len(E))))
    return '\n'.join(out + rows)


def later(a, go, x, y, key='key'):
    """Two readers of a later go over the same points."""
    said = [said_by(a, go, key, r) for r in (x, y)]
    both, out = [i for i in said[0] if i in said[1]], ['%s by %s and %s, over %d points' % (go, x, y, len(set(said[0]) & set(said[1])))]
    for v in {'extras': I.MEANT + I.ACROSS, 'claims': I.CLAIMS, 'asked': I.ASKED}[go]:
        m, n, k = sum(v in said[0][i] for i in both), sum(v in said[1][i] for i in both), sum(v in said[0][i] and v in said[1][i] for i in both)
        bar = '' if m + n == 0 or y == 'settled' and 2 * k >= BARS[v][1] * (m + n) or y != 'settled' and 2 * k >= BARS[v][0] * (m + n) else '  under its bar'
        out.append('  %-20s %3d and %3d, both %3d: %s%s%s' % (v, m, n, k, dice(k, m + n), bar, '  too few to judge' if m + n < 20 else ''))
    return '\n'.join(out)


def one_to_one(P, O):
    """The points of O that get a point of P for themselves, by the largest matching: two of them that lie in one point of P get one between
    them. pairs() asks for ranges that are nearly the same, which counts a finer cut as a loss."""
    by, took = collections.defaultdict(list), {}
    for n, p in enumerate(P):
        by[B.bare(p['id'])].append(n)
    size = lambda x: x['at'][1] - x['at'][0]
    fit = [[n for n in by[B.bare(o['id'])] if B.over(P[n]['at'], o['at']) >= 0.5 * min(size(P[n]), size(o))] for o in O]

    def go(k, seen):
        for n in fit[k]:
            if n not in seen:
                seen.add(n)
                if n not in took or go(took[n], seen):
                    took[n] = k
                    return True
        return False
    return [o for k, o in enumerate(O) if go(k, set())]


def score(a, n, on=None):
    """A reading held against the key, on the stretches that it has read; what was read after the mending, against the mended key."""
    key = 'keym' if n not in ('1', '2') and there(a, 'keym') else 'key'
    ids = on or records(dict(a, stretches=[x for x in a['readings'].get(n, {}).get('stretches', a['stretches']) if isinstance(x, str)]))
    X, T = Q.Marks(tag(a, n)), Q.Marks(tag(a, key))
    P, O = ([p for i, p in Z.points.items() if B.bare(i) in ids and not p.get('made')] for Z in (X, T))
    both = pairs(P, O)
    to_key, held = {p['id']: o for p, o in both}, collections.defaultdict(list)
    for p in P:
        held[B.bare(p['id'])].append(p['at'])
    found = lambda o: sum(B.over(o['at'], at) for at in held[B.bare(o['id'])]) >= 0.5 * (o['at'][1] - o['at'][0])
    spare = [p for p in P if p['id'] not in to_key and not (p['act'] == 'inform' and not p['more'])]
    share = lambda k, m: '%d of %d (%d %%)' % (k, m, round(100 * k / m)) if m else 'none'
    mine = lambda w: [o for o in O if T.who(o['id']) == w]
    act = lambda p: (p['act'], I.DONE in p['more'])
    places = [(p, o) for p, o in both if 'to' in p and 'to' in o and o['to']]
    same = lambda p, o: {B.bare(t['id']) for t in p['to'] if t.get('id')} & {B.bare(t['id']) for t in o['to'] if t.get('id')} or not any(t.get('id') for t in o['to']) and not any(t.get('id') for t in p['to'])
    state = {p['id']: s for s, _, p, _ in T.owed() if B.bare(p['id']) in ids}
    waits = [p for p, o in both if o['id'] in state]
    finished = lambda s: s in Q.SAID + Q.CLOSED
    wrong = [p for p in waits if 'to' in p and X.waits(p) and finished(X.state(p)[0]) and not finished(state[to_key[p['id']]['id']])] if any('to' in p for p in P) else []
    lost = [o for o in O if o['id'] in state and not found(o)]
    own = {o['id'] for o in to_key.values()}
    lines = ['%s: %s of the curator\'s points found, %s of the coordinator\'s; as a point of its own %s and %s, one to one %s and %s; %d points that the key has not' % (n, *[share(sum(map(found, mine(w))), len(mine(w))) for w in ('curator', 'coordinator')], *[share(sum(o['id'] in own for o in mine(w)), len(mine(w))) for w in ('curator', 'coordinator')],
                 *[share(len(one_to_one([p for p in P if X.who(p['id']) == w], mine(w))), len(mine(w))) for w in ('curator', 'coordinator')], len(spare)),
             '   act right %s; leads to the right text %s' % (share(sum(act(p) == act(o) for p, o in both), len(both)), share(sum(bool(same(p, o)) for p, o in places), len(places))),
             '   of %d things that wait: %d not found, %d without a point of their own, ' % (len(state), len(lost), sum(i not in own for i in state)) + ('%d shown as done or answered that are not (%.1f in 100)%s' % (len(wrong), 100 * len(wrong) / max(1, len(waits)), ': ' + ', '.join(p['id'] for p in wrong[:8]) if wrong else '') if places else 'nothing says what closes them')]
    for v in (*I.ACTS, I.DONE):
        has = lambda p: p['act'] == v or v in p['more']
        m, k = sum(map(has, (p for p, _ in both))), sum(has(p) and has(o) for p, o in both)
        if m and k < BARS[v][1] * m:
            lines.append('   %s: right %s, its bar is %.2f' % (v, share(k, m), BARS[v][1]))
    if a['readings'].get(n, {}).get('all'):         # the extras in the same question, against those of a go of their own
        E = Q.Marks('%s+extras-%s.settled' % (tag(a, key), tag(a, key))).points
        for v in I.MEANT + I.ACROSS:
            m, t, k = sum(v in p['more'] for p, _ in both), sum(v in E[o['id']]['more'] for _, o in both), sum(v in p['more'] and v in E[o['id']]['more'] for p, o in both)
            lines.append('   %-20s %3d, in the key %3d, both %3d: %s' % (v, m, t, k, dice(k, m + t)))
    return '\n'.join(lines)


def queries(a, n, on=None):
    """What some queries give from a reading's marks and from the key's: found, missed, too many. The extras come from the key for both,
    so that only the first go is measured."""
    key = 'keym' if n not in ('1', '2') and there(a, 'keym') else 'key'
    ids = on or records(dict(a, stretches=[x for x in a['readings'].get(n, {}).get('stretches', a['stretches']) if isinstance(x, str)]))
    T = Q.Marks('%s+extras-%s.settled' % (tag(a, key), tag(a, key)))
    X = Q.Marks(tag(a, n))
    mine = lambda M: [p for i, p in M.points.items() if B.bare(i) in ids and not p.get('made')]
    partner = {p['id']: o['id'] for p, o in pairs(mine(X), mine(T))}
    for i, j in partner.items():
        X.points[i]['more'] = [v for v in X.points[i]['more'] if v == I.DONE] + [v for v in T.points[j]['more'] if v != I.DONE]
    ends = lambda M, p: {B.bare(t['id']) for t in p.get('to', ()) if t.get('id')}
    of = lambda who, *acts: lambda M: {p['id'] for p in mine(M) if M.who(p['id']) == who and p['act'] in acts}
    asks = {'1 open or put off': lambda M: {p['id'] for s, _, p, _ in M.owed() if B.bare(p['id']) in ids and s not in Q.SAID + Q.CLOSED},
            '1 all that can wait': lambda M: {p['id'] for s, _, p, _ in M.owed() if B.bare(p['id']) in ids},
            '2 settled alone': of('coordinator', 'decide'),
            '4 a yes with its offers': lambda M: {(p['id'], j) for p in mine(M) if M.who(p['id']) == 'curator' and p['act'] == 'accept' for j in {q['id'] for q in M.leads(p) if q['act'] in ('offer', 'suggest', 'question') and not q.get('made')}},
            '6 found wrong by the curator': of('curator', 'reject'), '6 admitted': of('coordinator', 'retract'),
            '9 offers and questions without a word of theirs': lambda M: {p['id'] for p in M.unanswered() if B.bare(p['id']) in ids},
            '14 what the curator settled or wanted': of('curator', 'accept', 'reject', 'decide', 'request')}
    out = []
    for name, ask in asks.items():
        if not any('to' in p for p in mine(X)) and name[0] in '149' and name[:2] != '14' and name != '1 all that can wait':
            continue
        have = {tuple(partner.get(i, i) for i in x) if isinstance(x, tuple) else partner.get(x, x) for x in ask(X)}
        want = ask(T)
        out.append('   %-48s in the key %3d, found %3d, missed %3d, too many %3d' % (name, len(want), len(have & want), len(want - have), len(have - want)))
    return '\n'.join(out)


def price(a):
    size = lambda n: sum(len(R.Share(what).text) for what in a['readings'][n].get('stretches', a['stretches']) if isinstance(what, str))
    out = []
    for path in sorted(glob.glob(a['out'] + '/*/log.tsv')):
        n = path.split('/')[-2]
        with open(path) as f:
            L = [x.rstrip('\n').split('\t') for x in f]
        tokens, dollars = sum(int(x[5]) + int(x[7]) for x in L), sum(float(x[10]) for x in L)
        line = '%-24s %3d calls, %7d tokens, $%.2f' % (n, len(L), tokens, dollars)
        if n in a['readings'] and n not in ('judge', 'proof'):
            on = [x for x in L if ':passages-' not in x[1]]
            line += '; the whole conversation $%.0f' % (sum(float(x[10]) for x in on) * a['whole'] / size(n))
        out.append(line)
    return '\n'.join(out + ['together $%.2f of $%.2f, %d tokens' % (used(a), a['cap'], used(a, 5))])


def again(a, key='keym', *readers):
    """Two readers of the go "again" over the same points: the finds that they share, and those of one alone."""
    M, out = Q.Marks(tag(a, key)), []
    said = {r: {(x['id'], v, j) for p in W.everything()[0] for x in B.stored('again-%s.%s' % (tag(a, key), r), p) or () for v in ('restates', 'replaces') for j in x[v] if x['id'] in M.points and j in M.points} for r in readers}
    for v in ('restates', 'replaces'):
        for x, y in [(x, y) for n, x in enumerate(readers) for y in readers[n + 1:]]:
            A, B_ = ({(i, j) for i, w, j in said[r] if w == v} for r in (x, y))
            out.append('  %-10s %s %d, %s %d: the same point and place %d, %s; the same point %s' % (v, x, len(A), y, len(B_), len(A & B_), dice(len(A & B_), len(A) + len(B_)), dice(len({i for i, _ in A} & {i for i, _ in B_}), len({i for i, _ in A}) + len({i for i, _ in B_}))))
        for i, j in sorted({(i, j) for r in readers for i, w, j in said[r] if w == v}):
            out.append('      %s | %s %s: %s | %s %s: %s' % ('+'.join(r for r in readers if (i, v, j) in said[r]), i, M.points[i]['act'], M.points[i]['says'][:110], j, M.points[j]['act'], M.points[j]['says'][:110]))
    return '\n'.join(out)


def join(a, x, y, name):
    """Two readings in one: a point stands if either has it, an extra if both have it; other places are all kept."""
    M, N = Q.Marks(tag(a, x)), Q.Marks(tag(a, y))
    P, O = list(M.points.values()), list(N.points.values())
    both = {o['id']: p for p, o in pairs(P, O)}
    out, n = [dict(p) for p in P], collections.Counter()
    by = {p['id']: p for p in out}
    for p in P:
        n[B.bare(p['id'])] = max(n[B.bare(p['id'])], int(p['id'].partition('.')[2]))
    new = {o['id']: both[o['id']]['id'] if o['id'] in both else None for o in O}
    for o in O:
        if not new[o['id']]:
            n[B.bare(o['id'])] += 1
            new[o['id']] = '%s.%d' % (B.bare(o['id']), n[B.bare(o['id'])])
    for o in O:
        led = {k: [dict(t, **({'id': new.get(t['id'], t['id'])} if t.get('id') else {})) for t in o[k]] for k in I.LINKS if k in o}
        if o['id'] in both:
            p = by[both[o['id']]['id']]
            p['more'] = [v for v in p['more'] if v in o['more']]
            for k, L in led.items():
                p[k] = p.get(k, []) + [t for t in L if t.get('id') not in {u.get('id') for u in p.get(k, ())}]
        else:
            out.append(dict(o, id=new[o['id']], **led))
    K.keep('marks-' + tag(a, name), [{k: v for k, v in p.items() if k != 'ground'} for p in out], 'pilot.py, readings %s and %s joined' % (x, y), 'conversation', {B.bare(i) for i in (*M.points, *N.points)})


# ---- the steps ----

def there(a, n):
    return any(B.stored('marks-' + tag(a, n), p) for p in W.everything()[0])


def report(a):
    out = []
    if there(a, '1') and there(a, '2'):
        out += ['READINGS 1 AND 2', agree(a, '1', '2')]
        for what in a['stretches']:
            ids = {B.bare(r['id']) for r in W.stretch(what)[1]}
            out.append('  %s: %s' % (what[:8], agree(a, '1', '2', ids).split('\n')[0]))
    if there(a, '1m') and there(a, '2m'):
        out += ['\nREADINGS 1 AND 2 BY THE MENDED TEXT', agree(a, '1m', '2m', records(a))]
        for what in a['stretches']:
            out.append('  %s: %s' % (what[:8], agree(a, '1m', '2m', {B.bare(r['id']) for r in W.stretch(what)[1]}).split('\n')[0]))
    if there(a, 'key'):
        out.append('\nAGAINST THE KEY')
        for n in ('1', '2', '1m', '2m'):
            if there(a, n):
                out.append(score(a, n))
        if there(a, 'keym') and there(a, '7'):
            on = records(dict(a, stretches=a['readings']['7']['stretches']))
            out.append('\nALL READINGS BY THE MENDED TEXT, on the two stretches that each has read')
            for n in [*a['readings'], '1mand4', '7and9']:
                if n not in ('1', '2', 'judge', 'proof') and there(a, n):
                    out += [score(a, n, on), queries(a, n, on)]
        out.append('\nTHE LATER GOES')
        for key in ('key', 'keym'):
            for go in ('extras', 'claims', 'asked'):
                for x, y in (('small', 'middle'), ('middle', 'settled'), ('small', 'settled')):
                    if all(any(B.stored('%s-%s.%s' % (go, tag(a, key), r), p) for p in W.everything()[0]) for r in (x, y)):
                        out.append('after the mending, ' * (key == 'keym') + later(a, go, x, y, key))
    text = '\n'.join(out + ['\nPRICE', price(a)])
    with open(a['out'] + '/report.txt', 'w') as f:
        f.write(text + '\n')
    print(text)


def step(a, n, *more):
    os.makedirs(a['out'], exist_ok=True)
    key_tag = tag(a, 'key')
    if n == '1':
        sample(a)
        read(a, '1', '2')
        pool(a)
        read(a, 'judge')
        key(a)
        room(a, 0.12 * math.ceil(len(Q.Marks(key_tag).points) / 50))
        for go in ('extras', 'claims'):
            K.over(a, go, key_tag, 'middle', 'medium')
            K.over(a, go, key_tag, 'small', 'medium')
            settled(a, go, 'middle', 'small', ['large', 'medium'])
    elif n == '2':
        read(a, '1m', '2m')
        rekey(a)
        for go in ('extras', 'claims', 'asked'):
            for r in ('small', 'middle'):
                room(a, 0.6 if go == 'extras' and r == 'middle' else 0.15)
                K.over(a, go, tag(a, 'keym'), r, 'medium')
            settled(a, go, 'middle', 'small', ['large', 'medium'], 'keym')
    elif n == '3':
        chosen = list(more)
        for x in () if more else ('7', '9', '8', '3', '4', '5', '6'):         # by their worth; what the proof takes stays free
            if fits(a, sum(a['readings'][y]['plan'] for y in (*chosen, x) if not there(a, y)), a['proof_plan']):
                chosen.append(x)
            else:
                print('reading %s is left out: the proof needs what is left' % x)
        first = [x for x in chosen if not a['readings'][x].get('checks')]
        read(a, *first)
        for x in chosen:
            if x not in first:
                read(a, x)
        for x, y in (('1m', '4'), ('7', '9')):
            if y in chosen:
                join(a, x, y, x + 'and' + y)
    elif n == '4':
        r = a['readings'][more[0]]
        if r.get('checks'):
            sys.exit('reading %s checks another one: add that one to ARGS for the stretches of the proof, and run it first' % more[0])
        a['readings']['proof'] = dict(r, stretches=a['proof'], limit=a['proof_limit'], plan=a['proof_first'])
        a['file'] = a['out'] + '/proof.json'
        with open(a['file'], 'w') as f:
            json.dump(a, f)
        if not there(a, 'proof'):
            read(a, 'proof')
        t = tag(a, 'proof')
        for go, over, reader, effort, need in (('extras', t, 'small', 'medium', 0.15), ('again', t, 'middle', 'medium', 0.15), ('topics', '+'.join([t, tag(a, '1m'), tag(a, '2m')]), 'large', 'low', 0.45)):
            room(a, need)
            some = records(dict(a, stretches=a['proof_again'])) if go == 'again' else ()            # the cap left no more than the part that a query needs
            K.over(a, go, over, reader, effort, {i for i in Q.Marks(t).points if B.bare(i) in some})
        topics_met(a)
        return print('now: marks.py %s+extras-%s.small+again-%s.middle+topics-%s.large --owed (or --yes, --context, --topics)' % (t, t, t, t))
    report(a)


def topics_met(a):
    """Whether two readers' words for one point end in one topic, and whether two messages on one matter meet."""
    with open(a['out'] + '/topics.json') as f:
        T = json.load(f)
    topic = lambda p: tuple(T.get(p['subject'].strip().lower(), ('?', p['subject'])))
    ids = records(a)
    one, two = ([p for i, p in Q.Marks(tag(a, n)).points.items() if B.bare(i) in ids and not p.get('made')] for n in ('1m', '2m'))
    both = pairs(one, two)
    print('topics: the same narrow one for %d of %d points, the same wide one for %d' % (sum(topic(p) == topic(o) for p, o in both), len(both), sum(topic(p)[0] == topic(o)[0] for p, o in both)))
    M = Q.Marks(tag(a, 'proof'))
    for x, y in a.get('meet', ()):
        L = [{topic(p) for i, p in M.points.items() if i.startswith(z)} for z in (x, y)]
        print('%s and %s: %s' % (x, y, 'meet in ' + '; '.join(' / '.join(t) for t in L[0] & L[1]) if L[0] & L[1] else 'do not meet: %s | %s' % tuple(sorted(' / '.join(t) for t in s) for s in L)))


def main(file, *what):
    with open(file) as f:
        a = dict(json.load(f), file=file)
    if what[0] == '--step':
        return step(a, *what[1:])
    if what[0] == '--agree':
        return print(agree(a, what[1], what[2], cases=what[4] if '--cases' in what else None))
    print(price(a)) if what[0] == '--price' else report(a)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
