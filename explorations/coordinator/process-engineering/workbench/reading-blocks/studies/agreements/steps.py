"""steps.py: the steps of the study of the agreements, for run.py: where what the two had agreed gets lost on its way into the work.

pair        each share of the cut: which departure breaks which agreement; "elsewhere" where the words lie in no part of the share    (low)
elsewhere   for these a script searches the whole talk, and a session picks from the fifteen likeliest places of each                  (low)
case        what hangs on one agreement stands together, cut by script, with what the record held at the time; each case gets a line:
            the first step at which it was lost                                                                                        (medium)
putoff      things that were put off, from the held list's history and from the talk: were they ever taken up again?                    (medium)
judge       other sessions say of a sample what became of it, without the first reader's word; a script compares                       (medium)
think       the whole: findings, causes, the clearest cases                                                                             (high)
attack      another session looks for what is wrong in them                                                                             (high)
report, cold, mend      the report, a reader who knows nothing, the mended report
"""
import collections
import json
import os
import re
import subprocess
import sys

import cuts as C
from run import CHARS, HERE, IN, OUT, ask_text, ids_in, norm, spread, table

FOLDER = 'agreements'
STEPS = ('reply', 'record', 'list', 'plan', 'brief', 'launch', 'worker', 'landing', 'own work', 'cut', 'none', 'unclear')
BECAME = ('lost', 'partly', 'late', 'kept', 'changed', 'wrong', 'unclear')
BROKEN = ('lost', 'partly', 'late')
GROUPS = (('before the work: the reply, the record, the list, the plan', ('reply', 'record', 'list', 'plan')), ('into the work: the brief, the launch, the worker, the landing', ('brief', 'launch', 'worker', 'landing')), ('the coordinator\'s own work, or a cut of its context', ('own work', 'cut')), ('not to tell', ('unclear', 'none')))
group = lambda step: next(k for k, (_, some) in enumerate(GROUPS) if step in some)
FATES = ('done', 'partly', 'waiting', 'dropped', 'forgotten', 'unclear')
MOST = 420                  # so many broken agreements are read as cases, evenly drawn over the time


def plan(R):
    texts, _ = R.cut('cut', 'agreements/agreements.py')
    size, n = sum(map(len, texts.values())), len(texts)
    big = lambda chars, out: chars / CHARS * IN + out * OUT
    part = n / 34
    return [('pair', n, 'low', big(size / n + 5000, 6000), 1.2), ('elsewhere', max(1, round(12 * part)), 'low', big(25 * 5500, 3000), .7), ('case', max(1, round(min(MOST, 950 * part) / 21)), 'medium', big(230000, 15000), 2.3), ('putoff', max(1, round(5 * part)), 'medium', big(175000, 8000), 1.7), ('judge', 6, 'medium', big(130000, 5000), 1.2),
            ('think', 1, 'high', big(min(620, 600 * part + 30) * 450 + 90000, 18000), 3.5), ('attack', 1, 'high', big(300000, 13000), 2.5), ('report', 1, 'high', big(300000, 18000), 3), ('cold', 1, 'medium', big(20000, 5000), 1), ('mend', 1, 'medium', big(80000, 9000), 1.5)]


estimate = lambda R: sum(n * d for _, n, _, d, _ in plan(R))


def search(T, i, words, n=15):
    """The places of the whole talk before a message at which something was agreed that is nearest to a reader's words: [(score, message, points)].
    The reader's words count twice, those of the message itself once, a rule of the curator's a little more than a wish."""
    T.agreed
    sought = frozenset(w for w, _, _ in C.B.words_of(words) if len(w) > 3 and T.idf(w) > 2.5)
    mine = frozenset().union(*[T.bag(p['id']) for p in T.M.by[i]]) - sought
    topics, at, found = {T.topic(p) for p in T.M.by[i]}, T.M.text[i].ts, {}
    for p in T.agreed:
        if T.ts(p) >= at:
            continue
        near = T.basis(p['id']) | {w for w, _, _ in C.B.words_of(T.said(p)) if w in sought}
        s = 2 * T.over(sought, near) + T.over(mine, near) / 2 + C.KIND.get(T.holds(p), 0) + 2 * (T.topic(p) in topics)
        if T.over(sought, near):
            x = found.setdefault(C.bare(p['id']), [0, C.bare(p['id']), []])
            x[0] = max(x[0], s)
            x[2].append((s, p))
    return [(s, m, [p for _, p in sorted(L, key=lambda y: -y[0])[:2]]) for s, m, L in sorted(found.values(), key=lambda x: -x[0])[:n]]


def pairer(R, k, text, L):
    """The check of a share's answer. L: {number: message} of its departures."""
    ids, ts = set(re.findall(r'\b[0-9a-f]{8}-[0-9a-f]{4}\b', text)), lambda i: R.T.M.text[i].ts

    def judge(v):
        if v[0] not in L:
            return 'no departure here has this number'
        if v[1] == 'none' and len(v) == 2 or v[1] == 'elsewhere' and len(v) == 3 and len(v[2].split()) > 1:
            return None
        if not isinstance(v[1], list) or not v[1] or not all(isinstance(i, str) for i in v[1]):
            return 'neither a list of IDs nor "elsewhere" with words nor "none"'
        gone = [i for i in v[1] if i not in ids or i not in R.T.M.text]
        late = [i for i in v[1] if i not in gone and ts(i) >= ts(L[v[0]])]
        return 'no message here has the ID %s' % gone[0] if gone else 'said not before the departure: %s' % late[0] if late else None
    return R.lines('pair %d' % k, judge, lambda got: ['departure %d has no line' % n for n in sorted(set(L) - {v[0] for v in got})])


def left_out(R):
    path = R.out + '/left-out.txt'
    return set(open(path).read().split()) if os.path.exists(path) else set()


def find_pairs(R, T, texts):
    """The first two steps: which departure breaks what, also where that was said in another share. They end in OUT/pairs.jsonl."""
    stamp = C.stamp
    of = {k: {int(n): i for n, i in re.findall(r'^\*\*(\d+)\*\* \S+ \S+ ([0-9a-f]{8}-[0-9a-f]{4})', text, re.M)} for k, text in texts.items()}
    got = R.ask('pair', [(str(k), 'low', ask_text(FOLDER + '/pair.md', text=texts[k]), pairer(R, k, texts[k], of[k])) for k in texts])
    said = {of[int(k)][v[0]]: (v[0], v[1], v[2] if len(v) > 2 else '') for k, L in got.items() for v in L}

    # ---- what lies in another share ----
    blocks = {int(m[1]): b.strip() for text in texts.values() for b in re.split(r'^(?=\*\*\d+\*\* |\u00b7 )', text, flags=re.M) for m in [re.match(r'\*\*(\d+)\*\* ', b)] if m}
    away, jobs = sorted((n, i, w) for i, (n, x, w) in said.items() if x == 'elsewhere'), []
    for k in range(0, len(away), 25):
        some, text, held = away[k:k + 25], [], {}
        for n, i, w in some:
            places = search(T, i, w)
            held[n] = {m for _, m, _ in places}
            text.append('%s\n\nIt seems to break: %s\n\n%s' % (C.cut(re.sub(r'\n- may break.*', '', blocks[n]), 1800), w, '\n'.join('- %s %s %s, %s: %s' % (stamp(T.M.text[m].ts), m, T.M.text[m].who, '/'.join(dict.fromkeys(C.FOUND[T.holds(p)] for p in L)), ' '.join(C.cut(T.clean(T.M.gloss(p) or T.M.words(p)), 200) for p in L)) for _, m, L in places) or '- no place was found'))
        fine = lambda v, held=held: None if v[0] in held and (v[1] == 'none' or isinstance(v[1], list) and v[1] and set(v[1]) <= held[v[0]]) else 'no such departure, or an ID that does not stand under it'
        jobs.append((str(k // 25 + 1), 'low', ask_text(FOLDER + '/elsewhere.md', text='\n\n'.join('# Departure ' + x.lstrip('*').replace('**', '', 1) for x in text)), R.lines('elsewhere', fine, lambda got, held=held: ['departure %d has no line' % n for n in sorted(set(held) - {v[0] for v in got})])))
    found = {v[0]: v[1] for L in (R.ask('elsewhere', jobs) if jobs else {}).values() for v in L if v[1] != 'none'}
    pairs = [dict(id=i, breaks=x if isinstance(x, list) else found.get(n, []), said=x if isinstance(x, str) else 'here', words=w) for i, (n, x, w) in said.items()]
    R.write('pairs.jsonl', ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in pairs))
    broken = [r for r in pairs if r['breaks']]
    print('%d departures: %d break something agreed, %d of these said in another share; for %d nobody found the words' % (len(pairs), len(broken), sum(r['said'] == 'elsewhere' for r in broken), sum(r['said'] == 'elsewhere' and not r['breaks'] for r in pairs)))


def run(R):
    texts, index = R.cut('cut', 'agreements/agreements.py')
    T, stamp = R.T, C.stamp
    missing = [index[k] for k in index if 'pair:%s' % k in left_out(R)]
    index, texts = ({k: v for k, v in x.items() if 'pair:%s' % k not in left_out(R)} for x in (index, texts))
    if not os.path.exists(R.out + '/pairs.jsonl'):          # once settled they stay, though the marks that the search goes by are added to
        find_pairs(R, T, texts)
    with open(R.out + '/pairs.jsonl') as f:
        pairs = [json.loads(x) for x in f]
    old = R.known('agreements', [dict(id=r['id'], breaks=r['breaks']) for r in pairs if r['breaks']], {r['id'] for r in pairs})
    R.pause('pairs')

    # ---- the cases ----
    if not os.path.exists(R.out + '/briefs.json'):
        subprocess.run([sys.executable, HERE + '/briefs.py', R.out + '/briefs.json', *[x for k in ('from', 'to') if R.o[k] for x in ('--' + k, R.o[k])]], check=True)
    cases, _ = R.cut('cases', 'agreements/agreements.py', '--answers', R.out + '/pairs.jsonl', '--briefs', R.out + '/briefs.json', '--held', str(max(4, round(40 * len(texts) / 34))), '--most', str(MOST))
    whole = {int(m[1]): (k, b.strip()) for k, text in cases.items() for b in re.split(r'^(?=## \d+\. )', text, flags=re.M) for m in [re.match(r'## (\d+)\. ', b)] if m}

    def liner(k, text):
        number = dict(re.findall(r'^\*\*(\d+)\*\* \S+ \S+ ([0-9a-f]{8}-[0-9a-f]{4})', text, re.M))
        here, ids, plain = {n for n, (j, _) in whole.items() if j == k}, set(re.findall(r'\b[0-9a-f]{8}-[0-9a-f]{4}\b', text)), norm(text)

        def judge(v):
            if v['case'] not in here:
                return 'no case here has this number'
            if v['became'] not in BECAME or v['step'] not in STEPS or v['sure'] not in (1, 2, 3):
                return 'a value of became, step or sure that was not offered'
            v['shown'] = [number.get(str(i), i) for i in v['shown']]
            if not v['ids'] or not set(v['ids']) | set(v['shown']) <= ids:
                return 'an ID that does not stand in the text, or none'
            if v['became'] in BROKEN and v['step'] == 'none':
                return 'it was lost, but at no step'
            return 'the quoted words do not stand here so' if v.get('quote') and norm(v['quote']) not in plain else None
        return R.lines('case %d' % k, judge, lambda got: ['case %d has no line' % n for n in sorted(here - {v['case'] for v in got})])
    got = R.ask('case', [(str(k), 'medium', ask_text(FOLDER + '/case.md', text=text), liner(k, text)) for k, text in cases.items()])
    when = lambda v: min(T.M.text[i].ts for i in v['ids'] if i in T.M.text) if any(i in T.M.text for i in v['ids']) else ''
    L = sorted((dict(v, ts=when(v), held='No departure from this was put to it' in whole[v['case']][1]) for some in got.values() for v in some), key=lambda v: v['ts'])
    L = [v for v in L if v['ts']]
    for n, v in enumerate(L, 1):
        v['no'] = n
        shown = [T.M.text[i].ts for i in v['shown'] if i in T.M.text]
        v['days'] = round(T.since(v['ts'], min(shown)) / 86400, 1) if shown else None
        v['said'], v['said_half'] = said_before(R, v['ids'], min(shown) if shown else None)
        v['cuts'] = sum(v['ts'] < c[0]['ts'] <= min(shown) for c in T.contexts) if shown else None
    P, late, pool = putoff(R, texts)
    R.write('agreements.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in L))
    R.lens([dict(id=v['ids'][0], about=[i for i in v['ids'][1:] + v['shown'] if i in T.M.text], **{k: v[k] for k in ('agreed', 'became', 'step', 'evidence', 'fell', 'why', 'sure', 'said')}) for v in L if v['became'] != 'wrong' and v['ids'][0] in T.M.text] + [dict(id=v['id'], agreed=v['agreed'], became=v['became'], step='put off', evidence=v.get('again'), taken_up_by=v.get('by'), why=v['how'], sure=v['sure']) for v in P if v['asks'] != 'none'])
    numbers = R.write('counts.md', R.made(index, 'the places where something went wrong, with what had been agreed before', missing) + counts(T, pairs, L, texts) + '\n\n' + forgotten(T, P, late, pool) + '\n')

    # ---- how good the lines are: the same questions to sessions that don't know the first answer ----
    drawn, judged = spread([v for v in L if v['became'] in BROKEN], 60), []
    with open(HERE + '/' + FOLDER + '/case.md') as f:
        steps = re.search(r'  - "reply".*?(?=\n- `evidence`)', f.read(), re.S)[0]

    def ground(v):
        """What was agreed, the messages of the case as they stand in the talk, and what the script had gathered, of a long case the blocks near these."""
        named = list(dict.fromkeys(v['ids'][:2] + v['shown'][:2]))
        B = whole[v['case']][1].split('\n\n')[2:]
        near, at = [], [k for k, b in enumerate(B) if any(i in b for i in named)]
        for k in sorted(range(len(B)), key=lambda k: min((abs(k - j) for j in at), default=k)):
            if sum(len(B[j]) for j in near) + len(B[k]) < 9000:
                near.append(k)
        return 'Agreed: %s (%s)\n\n%s\n\nWhat a script had gathered:\n\n%s' % (v['agreed'], ', '.join(v['ids'][:3]), R.cases(named, before=500, after=600, own=1200, more=0), '\n\n'.join(B[k] for k in sorted(near)))
    for k in range(0, len(drawn), 12):
        here = {v['no'] for v in drawn[k:k + 12]}
        judged.append(('case%d' % (k // 12 + 1), 'medium', ask_text(FOLDER + '/judge.md', steps=steps, text='\n\n'.join('# Place %d\n\n%s' % (v['no'], ground(v)) for v in drawn[k:k + 12])),
                       R.lines('judge', lambda v, here=here: None if v[0] in here and v[1] in BECAME and v[2] in STEPS else 'no such place, fate or step', lambda got, here=here: ['place %d has no line' % n for n in sorted(here - {v[0] for v in got})])))
    some = spread(sorted(late), 24)
    judged.append(('putoff', 'medium', ask_text(FOLDER + '/judge-putoff.md', cases='\n\n'.join(late[n] for n in some)), R.lines('judge putoff', lambda v: None if v[0] in some and v[1] in FATES + ('none',) else 'no such case or fate', lambda got: ['case %d has no line' % n for n in some if n not in {v[0] for v in got}])))
    got = R.ask('judge', judged)
    judge = R.write('judge.md', compared(L, [v for k, some in got.items() if k != 'putoff' for v in some], P, got.get('putoff', [])) + '\n\nOf the agreements that earlier studies had found by hand, "whole" are those whose pair this one found, "named" those whose break it found and tied to another message, "missing" those that it did not:\n%s\n' % old)

    # ---- the whole ----
    ids, row = set(R.order[1]), lambda v: '%d. %s %s %s%s | %s | %s | fell away: %s | in the way: %s | %s | %d' % (v['no'], stamp(v['ts']), v['ids'][0], v['agreed'], ' (said %d times before it was lost)' % v['said'] if v.get('said', 0) > 1 else '', v['became'], v['step'], v.get('fell') or '-', v.get('why') or '-', v.get('evidence') or '-', v['sure'])
    real = [v for v in L if v['became'] != 'wrong']
    clear, seen = [], collections.Counter()
    for v in sorted((v for v in L if v['became'] in BROKEN and v['sure'] == 3 and v.get('quote')), key=lambda v: len(whole[v['case']][1])):
        if seen[v['step'], v['ts'][:7]] < 1 and seen[v['step']] < 3 and 1500 < len(whole[v['case']][1]) < 12000 and len(clear) < 10:
            seen[v['step'], v['ts'][:7]] += 1
            seen[v['step']] += 1
            clear.append(v)
    shown = spread(real, 520)
    off = '\n'.join('%d. %s %s %s | %s | %s | taken up by: %s %s | %s | %d' % (v['case'], stamp(T.M.text[v['id']].ts), v['id'], v['agreed'], v['asks'], v['became'], v.get('by') or 'nobody', v.get('again') or '', v['how'], v['sure']) for v in P if v['asks'] != 'none')
    lost = [late[n] for n in spread(sorted({v['case'] for v in P if v['became'] == 'forgotten' and v['sure'] >= 2}), 6)]
    fine = lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if 3 <= len(v['findings']) <= 7 and v['best'] else ['three to seven findings and the best cases are asked for'])
    R.end(numbers, judge, ask_text(FOLDER + '/think.md', counts=numbers, judge=judge, text='\n'.join(map(row, shown)), putoff=off, cases='\n\n'.join([whole[v['case']][1] for v in sorted(clear, key=lambda v: v['ts'])] + lost)), fine, lambda used: '\n'.join(map(row, spread([v for v in real if v['ids'][0] not in used], 150))) + '\n\nThings that were put off:\n\n' + '\n'.join(spread(off.split('\n'), 70)), 2800)


def said_before(R, ids, until):
    """In how many messages the curator had said a thing before it was lost, by the ties that say so: (at least, with the doubtful ties too). Two
    ties far at most, since one wrong tie joins two wishes."""
    T, out = R.T, []
    first = [p['id'] for i in ids if i in T.M.by for p in T.M.by[i] if T.holds(p)]
    for doubt in (False, True):
        seen, front = set(first), list(first)
        for _ in range(2):
            front = [j for i in front for j, sure in T.again.get(i, ()) if (sure or doubt) and j not in seen]
            seen |= set(front)
        out.append(len({C.bare(i) for i in seen if T.M.who(i) == 'curator' and (not until or T.M.ts(T.M.points[i]) < until)}))
    return out


def putoff(R, texts):
    """The readings of what was put off: the lines, {number: case as it stands}, and what the script had to draw from."""
    n = len(texts) / 34
    cuts, index = R.cut('putoff', 'agreements/putoff.py', '--answers', R.out + '/pairs.jsonl', '--lines', str(max(8, round(130 * n))), '--points', str(max(4, round(50 * n))))
    with open(R.out + '/putoff/putoff.json') as f:
        pool = json.load(f)
    late = {int(m[1]): b.strip() for text in cuts.values() for b in re.split(r'^(?=## \d+\. )', text, flags=re.M) for m in [re.match(r'## (\d+)\. ', b)] if m}
    of = {c['n']: c for s in pool['shares'] for c in s['cases']}

    def reader(k, text):
        here = {c['n'] for c in index[k]['cases']}

        def judge(v):
            if v['case'] not in here:
                return 'no case here has this number'
            if v['became'] not in FATES or v['asks'] not in ('act', 'decide', 'keep', 'none') or v['sure'] not in (1, 2, 3) or v.get('by') not in ('curator', 'coordinator', None):
                return 'a value of became, asks, by or sure that was not offered'
            if v['id'] not in late[v['case']] or v['id'] not in R.T.M.text:
                return 'the ID does not stand in this case'
            return 'what is named under "again" does not stand in this case' if v.get('again') and str(v['again'])[:9] not in late[v['case']] else None
        return R.lines('putoff %d' % k, judge, lambda got: ['case %d has no line' % n for n in sorted(here - {v['case'] for v in got})])
    got = R.ask('putoff', [(str(k), 'medium', ask_text(FOLDER + '/putoff.md', text=text), reader(k, text)) for k, text in cuts.items()])
    P = sorted((dict(v, kind=of[v['case']]['kind'], came=of[v['case']]['came'], went=of[v['case']]['went']) for some in got.values() for v in some), key=lambda v: v['case'])
    R.write('putoff.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in P))
    return P, late, pool


def forgotten(T, P, late, pool):
    """What became of the things that were put off, as text for the counts."""
    c, real = collections.Counter, [v for v in P if v['asks'] != 'none']
    out = ['## What was put off: did it come back?', 'Nobody complains of a thing that they have forgotten too, so these were drawn apart from the faults. The held list is the coordinator\'s file of points that the curator raised, to be taken up later. By git, %d lines have stood on it since 20 September; %d could be tied to a message of the curator\'s. Of these %d left the list after a day or more, and %d still stood there after five days. In the talk, %d points put something off that nothing later goes back to, by the marks. From the list and the talk %d cases were drawn, evenly over the time. They hold %d things to be done, decided or kept; the other lines are remarks that ask for nothing.' % (
        pool['lines'], pool['with_message'], pool['gone'], pool['still_there'], pool['quiet'], pool['drawn'], len(real))]
    where = (('off the held list', lambda v: v['kind'] == 'held list' and v['went']), ('still on the held list', lambda v: v['kind'] == 'held list' and not v['went']), ('put off in the talk alone', lambda v: v['kind'] == 'talk'))
    row = lambda name, L: [name, len(L)] + ['%d (%d)' % (len(some), sum(v['sure'] == 3 for v in some)) for f in FATES for some in [[v for v in L if v['became'] == f]]]
    out.append('What became of them; in brackets how many of these the text shows plainly.\n\n' + table(['', 'things', *FATES], [row(n, [v for v in real if f(v)]) for n, f in where] + [row('all', real)]))
    out.append(table(['what it asked for', 'things', *FATES], [row({'act': 'something to be done', 'decide': 'something to be decided', 'keep': 'a rule or a wish to be kept'}[k], [v for v in real if v['asks'] == k]) for k in ('act', 'decide', 'keep')]))
    back = [v for v in real if v['became'] in ('done', 'partly', 'dropped') and v.get('by')]
    out.append('Of %d that came back, the curator took up %d first and the coordinator %d.' % (len(back), sum(v['by'] == 'curator' for v in back), sum(v['by'] == 'coordinator' for v in back)))
    months = sorted({v['came'][:7] for v in real})
    out.append(table(['put off in', 'things', *FATES], [row(m, [v for v in real if v['came'][:7] == m]) for m in months]))
    out.append('"forgotten" means that a script\'s search by words found nothing later, and a reader neither. So it is an upper bound for these cases: some may have been done under other words.')
    return '\n\n'.join(out)


def compared(L, V, P, W):
    """The first readers' lines beside those of sessions that didn't know them."""
    of, broken = {v['no']: v for v in L}, lambda x: x in BROKEN
    both = [(of[v[0]], v) for v in V]
    told = [(a, b) for a, b in both if b[1] != 'unclear' and group(b[2]) != 3 and group(a['step']) != 3]
    out = ['%d lines on something lost, drawn evenly over the time, were asked about a second time by sessions that knew only what had been agreed, and not what the first reader said. They too call it broken in %d, and in %d not (%s).' % (
        len(both), sum(broken(b[1]) for _, b in both), sum(not broken(b[1]) for _, b in both), ', '.join('%s %d' % x for x in collections.Counter(b[1] for _, b in both if not broken(b[1])).most_common()) or 'none')]
    out.append('Where both name a step (%d lines), it is the same in %d. In three groups, before the work, into the work, own work or a cut, it is the same in %d.' % (len(told), sum(a['step'] == b[2] for a, b in told), sum(group(a['step']) == group(b[2]) for a, b in told)))
    out.append('Where they differ:\n' + '\n'.join('- line %d: %s, %s; the second: %s, %s: %s' % (a['no'], a['became'], a['step'], b[1], b[2], b[4] if len(b) > 4 else '') for a, b in both if not broken(b[1]) or group(a['step']) != group(b[2])))
    first = collections.defaultdict(set)
    for v in P:
        first[v['case']].add('none' if v['asks'] == 'none' else v['became'])
    gone = [v for v in W if 'forgotten' in first[v[0]]]
    out.append('%d cases of things put off were asked about a second time in the same way. The fate is the same in %d. Of %d that the first reader calls forgotten, the second one calls %s.' % (len(W), sum(v[1] in first[v[0]] for v in W), len(gone), ', '.join('%s %d' % x for x in collections.Counter(v[1] for v in gone).most_common()) or '-'))
    return '\n\n'.join(out)


def counts(T, pairs, L, texts):
    broken, held = [v for v in L if v['became'] in BROKEN], [v for v in L if v['held']]
    c = collections.Counter
    out = ['%d places where something went wrong were read. %d of them break something that had been agreed; for %d of these it had been said in another part of the talk. %d break nothing agreed. For %d the reader was sure that something had been agreed, and nobody found the words.' % (
        len(pairs), sum(bool(r['breaks']) for r in pairs), sum(bool(r['breaks']) and r['said'] == 'elsewhere' for r in pairs), sum(r['said'] == 'none' for r in pairs), sum(r['said'] == 'elsewhere' and not r['breaks'] for r in pairs))]
    out.append('What became of the %d things agreed, by the readers: %s. "wrong" is a case that put together what does not belong together.' % (len(L), ', '.join('%s %d' % x for x in c(v['became'] for v in L).most_common())))
    out.append('Of them, %d stand there for comparison, since no fault was found with them: %s.' % (len(held), ', '.join('%s %d' % x for x in c(v['became'] for v in held).most_common())))
    months = sorted({v['ts'][:7] for v in broken})
    talk = c(t.ts[:7] for t in T.M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read)
    of_group = lambda k, L: [v for v in L if group(v['step']) == k]
    out.append('## Where it was lost, by the month of the agreement\n\nThe first step at which something of it was missing, in three groups, since the single step is right in two of three lines only.\n\n' + table(['first lost', 'all', 'of 100', *months], [[name, len(some), round(100 * len(some) / len(broken))] + [sum(v['ts'][:7] == m for v in some) for m in months] for k, (name, _) in enumerate(GROUPS) for some in [of_group(k, broken)]] + [['all', len(broken), 100] + [sum(v['ts'][:7] == m for v in broken) for m in months], ['for 100 messages of the curator\'s', '', ''] + ['%.1f' % (100 * sum(v['ts'][:7] == m for v in broken) / max(1, talk[m])) for m in months]]))
    plain = [v for v in broken if v['sure'] == 3]
    out.append('The single steps, only for the %d lines where the reader says that the text shows it: %s.' % (len(plain), ', '.join('%s %d' % x for x in c(v['step'] for v in plain).most_common())))
    often = lambda f, some: '%d of %d' % (sum(map(f, some)), len(some))
    out.append('## How often the curator had said it before it was lost\n\nBy the ties that say that two messages hold the same wish, so "at least". The third column takes the doubtful ties too.\n\n' + table(['first lost', 'said in two messages or more', 'the same, with doubtful ties', 'in four or more'], [[name, often(lambda v: v['said'] > 1, some), often(lambda v: v['said_half'] > 1, some), often(lambda v: v['said'] > 3, some)] for name, some in [(n, of_group(k, broken)) for k, (n, _) in enumerate(GROUPS)] + [('all that was lost', broken), ('what nobody found broken', held)] if some]))
    span = lambda v: 'the same day' if v['days'] < 1 else '1 to 3 days' if v['days'] < 3 else '3 to 14 days' if v['days'] < 14 else 'longer'
    timed = [v for v in broken if v['days'] is not None]
    out.append('## How long after the agreement the loss showed\n\n' + table(['first lost', 'the same day', '1 to 3 days', '3 to 14 days', 'longer', 'at least one cut of the context between'], [[name] + [sum(span(v) == x for v in some) for x in ('the same day', '1 to 3 days', '3 to 14 days', 'longer')] + [sum(v['cuts'] > 0 for v in some)] for k, (name, _) in enumerate(GROUPS) for some in [of_group(k, timed)] if some]))
    how = lambda v: next((T.holds(p) for p in T.M.by[v['ids'][0]] if T.holds(p)), 'other') if v['ids'][0] in T.M.text else 'other'
    kinds = c(map(how, broken))
    out.append('## What had been agreed how\n\n' + table(['the first words were', 'lost', 'before the work', 'into the work', 'own work or a cut', 'not to tell'], [[C.FOUND.get(k, k), n] + [sum(how(v) == k and group(v['step']) == g for v in broken) for g in range(4)] for k, n in kinds.most_common()]))
    return '\n\n'.join(out)
