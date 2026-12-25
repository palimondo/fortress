"""steps.py: the steps of the study of the curator's way of working, for run.py: in which situations they ask which question.

read        each share of the cut: a line for each matter and for each move of the curator's, also those that led nowhere    (low)
situations  two sessions find the situations that come back, each over a third of the moves; the last third is kept for the test (high)
sort        each move goes to a situation, or to none; the list stays that leaves fewer moves over                              (low)
judge       a sample of the lines is held against the talk; and how many messages of the known episodes have a line            (medium)
blind       another session says for 100 moves what they brought, without the reader's word; a script compares                 (medium)
forward     sessions see texts of the coordinator's as they stood before the curator read them, and say what they would question (low)
same        whether they asked what the curator asked                                                                          (medium)
situation   one session for each situation: how one recognizes it, what the good questions have and the vain ones lack         (medium)
think       the whole: the small set of situations, what holds across them, whole matters                                      (high)
attack      another session looks for what is wrong in that, with moves that the claims don't rest on                          (high)
known       how it compares with the nine moves that an earlier study had found                                                (low)
report, cold, mend      the report, a reader who knows nothing, the mended report
"""
import collections
import glob
import json
import os
import re
import statistics

import cuts as C
import forward
from run import CHARS, HERE, IN, OUT, ask_text, ids_in, norm, spread, table

FOLDER = 'way-of-working'
YIELD = {3: 'turned the matter', 2: 'brought something to light that was used', 1: 'answered, nothing changed', 0: 'led nowhere', None: 'not shown'}
NEXT = ('pressed', 'went on', 'turned', 'decided', 'let go', 'back', 'none')
WORKBENCH = 'explorations/coordinator/process-engineering/workbench/'


def plan(R):
    """[(step, sessions, effort, dollars for each, minutes for each)]"""
    texts, _ = R.cut('cut', 'way-of-working/way.py')
    size, n = sum(map(len, texts.values())), len(texts)
    moves = size / 6.9e6 * 3900                      # so many moves, by the share that was tried
    big = lambda chars, out: chars / CHARS * IN + out * OUT
    return [('read', n, 'low', big(size / n + 8000, 27000), 4), ('situations', 2, 'high', big(min(moves / 3, 1200) * 330, 12000), 2), ('sort', max(1, round(moves / 220)) + 3, 'low', big(220 * 330 + 5000, 2500), 1), ('judge', 2, 'medium', big(20 * 5500, 6000), 1),
            ('blind', 5, 'medium', big(20 * 9000, 5000), 1.2), ('forward', round(1.5 * (forward.DRAWN + forward.QUIET) * min(1, n / 10)), 'low', big(9000, 700), .3), ('same', 5, 'medium', big(30000, 3000), .7),
            ('situation', min(12, max(3, n)), 'medium', big(moves / 12 * 650 + 60000, 7000), 1.5), ('think', 1, 'high', big(380000, 25000), 4), ('attack', 1, 'high', big(280000, 15000), 2.5), ('known', 1, 'low', big(50000, 2000), .5),
            ('report', 1, 'high', big(330000, 20000), 3.5), ('cold', 1, 'medium', big(20000, 5000), 1), ('mend', 1, 'medium', big(80000, 9000), 1.5)]


estimate = lambda R: sum(n * d for _, n, _, d, _ in plan(R))


def reader(R, k, text, matters):
    """The check of a share's answer."""
    ids, plain = set(re.findall(r'\b[0-9a-f]{8}-[0-9a-f]{4}\b', text)), norm(text)
    his = {i for m in matters for i in m['messages']}
    numbers = {m['n'] for m in matters}

    def judge(v):
        if v['matter'] not in numbers:
            return 'no matter of this share has the number %s' % v['matter']
        if 'stake' in v:
            if v['kind'] not in ('design', 'fault', 'both', 'other'):
                return 'no such kind'
            return 'no message of the curator\'s here has the ID in "turn"' if v.get('turn') and v['turn'] not in his else None
        if v['id'] not in his:
            return 'no message of the curator\'s here has this ID'
        if norm(v['words']) not in plain:
            return 'the words do not stand in the message so'
        if v['yield'] not in (0, 1, 2, 3, None) or v['self'] not in ('yes', 'part', 'no') or v['next'] not in NEXT or not isinstance(v['said'], bool):
            return 'a value of yield, self, next or said that was not offered'
        if not v['before'] or not v['asks'] or not v['saw']:
            return 'before, saw or asks is empty'
        return 'an ID that does not stand in the text' if any(v.get(x) and v[x] not in ids for x in ('at', 'shown')) else None

    def needs(L):
        there = {v['matter'] for v in L if 'stake' in v}
        return ['matter %d has no line of its own' % n for n in sorted(numbers - there)]
    return R.lines('read %d' % k, judge, needs)


def told(R, v, most=False):
    """A move in one line."""
    head = '%d. %s %s, %s. %s | saw%s: %s' % (v['no'], C.stamp(v['ts']), v['id'], v['kind'], v['before'], '' if v['said'] else '?', v['saw'])
    if not most:
        return head + ' | asks: ' + v['asks']
    return head + ' | "%s" | asks: %s | yield %s: %s | itself: %s | next: %s' % (v['words'], v['asks'], '-' if v['yield'] is None else v['yield'], v.get('found') or '', v['self'], v['next'])


def rates(L):
    """What came of some moves, as cells of a table."""
    seen = [v for v in L if v['yield'] is not None]
    part = lambda f, X: '%d' % round(100 * sum(map(f, X)) / len(X)) if X else '-'
    return [len(L), part(lambda v: v['yield'] == 3, seen), part(lambda v: v['yield'] == 2, seen), part(lambda v: v['yield'] == 1, seen), part(lambda v: v['yield'] == 0, seen), len(L) - len(seen), part(lambda v: v['self'] == 'yes', L), part(lambda v: v['self'] == 'no', L)]


HEAD = ['moves', 'of 100 whose end is shown: turned the matter', 'brought something to light', 'answered, nothing changed', 'led nowhere', 'end not shown (number)', 'of 100: the coordinator could have asked itself', 'only the curator could']


def proof(R, moves):
    """What a script can hold against the readers' yields: whether a message later than the direct reply shows it, and what the marks say that
    the coordinator did in its reply to the very point: took something back, decided, promised."""
    M, rows = R.T.M, []
    for y in (3, 2, 1, 0, None):
        L = [v for v in moves if v['yield'] == y]
        if L:
            part = lambda n: '%d' % round(100 * n / len(L))
            rows.append(['%s: %s' % ('-' if y is None else y, YIELD[y]), len(L), part(sum(v['later'] for v in L)), *(part(sum(a in v['reply'] for v in L)) for a in ('retract', 'decide', 'promise')), part(sum(not v['reply'] for v in L))])
    return '## What a script finds for the yields\n\nOf 100 moves of each yield. The marks were made by other readers, who knew nothing of yields. A yield that means something shows more taken back and more decided than one that means nothing.\n\n' + table(['the reader\'s yield', 'moves', 'a message later than the direct reply is named that shows it', 'the coordinator took something back in its reply', 'it decided something', 'it promised something', 'no point of its reply is tied to the message'], rows)


def compared(moves, V):
    """The yields of the readers beside those of a session that didn't know them."""
    of, name = {v['no']: v['yield'] for v in moves}, ('3', '2', '1', '0', 'open')
    seen = [(of[v[0]], v[1]) for v in V]
    c, both = collections.Counter(('open' if a is None else str(a), str(b)) for a, b in seen), [(a, b) for a, b in seen if a is not None and b != 'open']
    high = lambda x: x >= 2
    return '## The yields, given a second time by sessions that did not know the first\n\n' + table(['the reader said', *('blind: ' + x for x in name)], [[a] + [c[a, b] for b in name] for a in name]) + '\n\nOf %d moves on which both say something, %d have the same yield, and %d lie on the same side of the line between 2 and 1, that is whether it brought anything. Of %d that the reader calls a turn (3), the second one calls %d a turn too and %d a 1 or a 0.' % (
        len(both), sum(a == b for a, b in both), sum(high(a) == high(b) for a, b in both), sum(a == 3 for a, b in both), sum(a == b == 3 for a, b in both), sum(a == 3 and b < 2 for a, b in both))


def counts(R, S, moves, matters, messages, other):
    name = {s['n']: s['name'] for s in S}
    of = lambda k: [v for v in moves if v['situation'] == k]
    out = ['%d matters (%s) with %d messages of the curator\'s. %d of these hold a move, %d moves in all. In %d of the matters one message turned the matter. What a move brought is the reader\'s judgement.' % (
        len(matters), ', '.join('%s %d' % x for x in collections.Counter(m['kind'] for m in matters).most_common()), messages, len({v['id'] for v in moves}), len(moves), sum(bool(m.get('turn')) for m in matters))]
    rows = [[k, name[k]] + rates(of(k)) for k in sorted(name, key=lambda k: -len(of(k)))] + [['0', 'fits none of them'] + rates(of(0)), ['', 'all'] + rates(moves)]
    out.append('## By situation\n\n' + table(['no', 'situation'] + HEAD, rows))
    out.append(other)
    out.append(proof(R, moves))
    after = lambda L: [len(L), *('%d' % statistics.median(v[x] for v in L) for x in ('minutes', 'calls', 'length')), *('%d' % round(100 * sum(bool(v[x]) for v in L) / len(L)) for x in ('launches', 'commits', 'first'))]
    known = [v for v in moves if v.get('minutes') is not None]
    out.append('## The moment before it, by script\n\nHalf of the moves had more than this, half less.\n\n' + table(['situation', 'moves', 'minutes since the curator\'s last message', 'tool calls since then', 'characters of the coordinator\'s last text', 'of 100: a worker launched since', 'a commit since', 'the context opened since'], [[name.get(k, 'none')] + after(L) for k in [*name, 0] for L in [[v for v in known if v['situation'] == k]] if L] + [['all'] + after(known)] if known else []))
    out.append('## By the kind of matter\n\n' + table(['kind'] + HEAD, [[k] + rates([v for v in moves if v['kind'] == k]) for k in ('design', 'fault', 'both', 'other')]))
    months = sorted({v['ts'][:7] for v in moves})
    out.append('## Moves by month\n\n' + table(['situation'] + months, [[name[k]] + [sum(v['ts'][:7] == m for v in of(k)) for m in months] for k in name] + [['all, and of 100 that turned the matter'] + ['%d, %s' % (len(L), rates(L)[1]) for m in months for L in [[v for v in moves if v['ts'][:7] == m]]]]))
    runs = collections.defaultdict(list)
    for v in moves:
        runs[v['matter']].append(v)
    place = lambda L: ('first' if L[0] == 0 else 'early' if L[0] < L[1] / 3 else 'middle' if L[0] < 2 * L[1] / 3 else 'late')
    where = collections.Counter((v['situation'], place((k, len(L)))) for L in runs.values() if len(L) > 3 for k, v in enumerate(L))
    turn = collections.Counter(place((k, len(L))) for L in runs.values() if len(L) > 3 for k, v in enumerate(L) if v['yield'] == 3)
    out.append('## Where in a matter it comes, in matters with more than three moves\n\n' + table(['situation', 'first move', 'early', 'middle', 'late'], [[name[k]] + [where[k, p] for p in ('first', 'early', 'middle', 'late')] for k in name] + [['moves that turned the matter'] + [turn[p] for p in ('first', 'early', 'middle', 'late')]]))
    out.append('## What the curator did next, by what the move had brought\n\n' + table(['yield'] + list(NEXT), [['%s: %s' % ('-' if y is None else y, t)] + [sum(v['yield'] == y and v['next'] == x for v in moves) for x in NEXT] for y, t in YIELD.items()]))
    pairs = collections.Counter((a['situation'], b['situation']) for L in runs.values() for a, b in zip(L, L[1:]) if a['id'] != b['id'])
    size = collections.Counter(v['situation'] for v in moves)
    odd = sorted(((n / max(1, size[a] * size[b] / len(moves)), n, a, b) for (a, b), n in pairs.items() if n >= 5 and a and b and a != b), reverse=True)[:12]
    out.append('## What follows on what more often than by chance (at least five times)\n\n' + '\n'.join('- after "%s" comes "%s": %d times, %.1f times as often as by chance' % (name[a], name[b], n, x) for x, n, a, b in odd))
    said = sum(v['said'] for v in moves)
    out.append('In %d of the %d moves the curator\'s own words say what made them ask; in the others the reader inferred it.' % (said, len(moves)))
    return '\n\n'.join(out)


def known_episodes(moves, held):
    """Of the messages of the episodes that earlier studies had read, how many have a line."""
    named, out = {v['id'][:8] for v in moves}, []
    for f in sorted(glob.glob(HERE + '/keys/way-*.json')):
        for c in json.load(open(f)):
            ids = {p['id'][:8] for p in c.get('places', ())} & held
            if ids:
                out.append((c['case'], len(ids), len(ids & named)))
    return out


def run(R):
    texts, index = R.cut('cut', 'way-of-working/way.py')
    got = R.ask('read', [(str(k), 'low', ask_text(FOLDER + '/read.md', text=texts[k]), reader(R, k, texts[k], index[k]['matters'])) for k in texts])
    missing, index, texts = [index[k] for k in index if str(k) not in got], {k: index[k] for k in index if str(k) in got}, {k: texts[k] for k in texts if str(k) in got}
    ts = {i: R.order[0][n].ts for i, n in R.order[1].items()}
    matters = sorted((dict(v, share=int(k)) for k, L in got.items() for v in L if 'stake' in v), key=lambda m: m['matter'])
    kind = {m['matter']: m['kind'] for m in matters}
    moves = sorted((dict(v, ts=ts[v['id']], kind=kind.get(v['matter'], 'other'), share=int(k)) for k, L in got.items() for v in L if 'stake' not in v), key=lambda v: (v['ts'], v['matter']))
    for n, v in enumerate(moves, 1):
        v['no'] = n
    held = {i for k in index for m in index[k]['matters'] for i in m['messages']}
    commits = sorted(t for _, t, _ in C.Q.commits())
    R.moments = {i: forward.moment(R.T, i, commits) for i in held}
    M, L, at = R.T.M, *R.order
    for v in moves:
        v.update(R.moments[v['id']])
        reply = next((t for t in L[at[v['id']] + 1:at[v['id']] + 12] if t.who == 'coordinator'), None)
        v['later'] = bool(v.get('shown') and v['shown'] in ts and reply and ts[v['shown']] > reply.ts)
        v['reply'] = sorted({q['act'] for p in M.by[v['id']] for link, q in M.came[p['id']] if link == 'to' and M.who(q['id']) == 'coordinator'})
    R.write('moves.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in moves))
    R.write('matters.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in matters))
    print('%d matters, %d moves' % (len(matters), len(moves)))

    # ---- the situations: two lists, each out of a third of the messages; the last third is kept for the test forwards ----
    order = list(dict.fromkeys(v['id'] for v in moves))
    third = {i: n % 3 for n, i in enumerate(order)}

    def fine(v):
        L = v['situations']
        return (['no more than twelve situations'] if len(L) > 12 else []) + ['situation %s: a field is missing' % s.get('n') for s in L if not all(s.get(x) for x in ('n', 'name', 'sign', 'question', 'for'))] + (['the numbers must run from 1'] if [s['n'] for s in L] != list(range(1, len(L) + 1)) else [])
    lists = R.ask('situations', [(name, 'high', ask_text(FOLDER + '/situations.md', text='\n'.join(told(R, v) for v in spread([v for v in moves if third[v['id']] == k], 1200)), most=12), R.whole('situations ' + name, fine)) for k, name in enumerate(('one', 'two'))])
    lists = {k: v['situations'] for k, v in lists.items()}
    said = lambda S: '\n'.join('%d. **%s** Sign: %s Question: %s For: %s%s' % (s['n'], s['name'], s['sign'], s['question'], s['for'], ' Apart: ' + s['apart'] if s.get('apart') else '') for s in S)

    def sorting(which, k, L):
        here, numbers = {v['no'] for v in L}, {s['n'] for s in lists[which]} | {0}
        return '%s-%s' % (which, k), 'low', ask_text(FOLDER + '/sort.md', situations=said(lists[which]), text='\n'.join(told(R, v) for v in L)), R.lines('sort %s %s' % (which, k), lambda v: None if v[0] in here and set(v[1:]) <= numbers and 2 <= len(v) <= 3 else 'no such move here, or no such situation', lambda got: ['move %d has no line' % n for n in sorted(here - {v[0] for v in got})], .97)
    pieces = lambda L: [L[k:k + 220] for k in range(0, len(L), 220)]
    both = spread(moves, 660)
    got = R.ask('sort', [sorting(w, 'both%d' % k, L) for w in lists for k, L in enumerate(pieces(both), 1)])
    of = {w: {v[0]: v[1:] for name, L in got.items() if name.startswith(w + '-') for v in L} for w in lists}
    over = {w: sum(x[0] == 0 for x in of[w].values()) for w in lists}
    best = min(sorted(lists), key=lambda w: over[w])
    rest, S, second = [v for v in moves if v['no'] not in of[best]], lists[best], next(w for w in lists if w != best)
    got = R.ask('sort', [sorting(best, k, L) for k, L in enumerate(pieces(rest), 1)]) if rest else {}
    sure = {**of[best], **{v[0]: v[1:] for L in got.values() for v in L}}
    for v in moves:
        v['situation'], v['second'] = (list(sure.get(v['no'], [0])) + [None])[:2]
    name, other = {s['n']: s['name'] for s in S}, {s['n']: s['name'] for s in lists[second]}
    pairs = collections.Counter((of[best][n][0], of[second][n][0]) for n in of[best] if n in of[second])
    rows = []
    for k in name:
        mine = {b: n for (a, b), n in pairs.items() if a == k}
        near = max((b for b in mine if b), key=mine.get, default=None)
        rows.append([k, name[k], other.get(near, 'none'), '%d of %d' % (mine.get(near, 0), sum(mine.values()))])
    again = '## Is a situation there, or did one session see it?\n\nTwo sessions looked for the situations, each in another third of the messages, without knowing of each other. %d moves were sorted by both lists. The list that is used left %d of them without a situation, the other one %d. Beside each situation stands the one of the other list that holds most of its moves. Where that is few, the situation is one session\'s view.\n\n%s' % (len(both), over[best], over[second], table(['no', 'situation', 'the nearest in the other list', 'it holds so many of its moves'], rows))
    R.write('situations-other.json', json.dumps(lists[second], indent=1, ensure_ascii=False))
    R.write('situations.json', json.dumps(S, indent=1, ensure_ascii=False))
    R.write('moves.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in moves))
    lens = [dict(id=v['id'], words=v['words'] if v['words'] in R.T.M.text[v['id']].text else None, about=[x for x in (v.get('at'), v.get('shown')) if x], matter=v['matter'], kind=v['kind'], situation=name.get(v['situation'], 'none'), before=v['before'], saw=v['saw'], said=v['said'], asks=v['asks'],
                 found=v.get('found'), self=v['self'], next=v['next'], stood=v.get('stood'), **{x: v.get(x) for x in ('minutes', 'calls', 'launches', 'commits', 'full')}, **{'yield': v['yield']}) for v in moves]
    R.lens(lens)
    R.write('lens-to-read-first.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in forward.private(lens)))
    numbers = R.made(index, 'the matters of design and of troubleshooting, each with all that the curator said in it', missing) + counts(R, S, moves, matters, len(held), again)

    # ---- how good the lines are ----
    drawn = spread(moves, 40)
    judged = []
    for k in range(0, len(drawn), 20):
        some = drawn[k:k + 20]
        text = '\n\n'.join('# %d\n\n%s\n\nThe reader: before: %s | saw%s: %s | "%s" asks: %s' % (v['no'], R.around(v['id'], more=1), v['before'], '' if v['said'] else ' (inferred)', v['saw'], v['words'], v['asks']) for v in some)
        here = {v['no'] for v in some}
        judged.append((str(k // 20 + 1), 'medium', ask_text(FOLDER + '/judge.md', text=text), R.lines('judge', lambda v, here=here: None if v[0] in here and {v[1], v[2]} <= {'right', 'half', 'wrong'} else 'no such place or verdict', lambda got, here=here: ['place %d has no line' % n for n in sorted(here - {v[0] for v in got})])))
    V = [v for L in R.ask('judge', judged).values() for v in L]
    share = lambda k: ', '.join('%s %d' % x for x in collections.Counter(v[k] for v in V).most_common())
    with open(HERE + '/' + FOLDER + '/read.md') as f:
        scale = re.search(r'  - 3: .*?(?=\n  - null)', f.read(), re.S)[0]
    drawn, blind = spread(moves, 100), []
    for k in range(0, len(drawn), 20):
        some, here = drawn[k:k + 20], {v['no'] for v in drawn[k:k + 20]}
        blind.append((str(k // 20 + 1), 'medium', ask_text(FOLDER + '/blind.md', scale=scale, text='\n\n'.join('# %d\n\nMeant are the words "%s".\n\n%s' % (v['no'], v['words'], R.around(v['id'], before=900, after=1000, own=1300, more=4)) for v in some)),
                      R.lines('blind', lambda v, here=here: None if v[0] in here and v[1] in (0, 1, 2, 3, 'open') else 'no such place or yield', lambda got, here=here: ['place %d has no line' % n for n in sorted(here - {v[0] for v in got})])))
    B = [v for L in R.ask('blind', blind).values() for v in L]
    numbers = R.write('counts.md', numbers + '\n\n' + compared(moves, B) + '\n\n' + forward.run(R, moves, S, held, {i for i in order if third[i] == 2}, commits) + '\n')
    # ---- the known episodes ----
    old = known_episodes(moves, {i[:8] for i in held})
    judge = R.write('judge.md', '%d moves drawn evenly over the time were held against the talk by a session that had not read them. The situation and what the curator saw: %s. What the words ask: %s. How far the yields hold stands in the counts, where other sessions gave them a second time without knowing the first.\nWhat it found wrong:\n%s\n%s' % (
        len(V), share(1), share(2), '\n'.join('- move %d: %s' % (v[0], v[3]) for v in V if len(v) > 3 and v[3]) or '- nothing', 'Of the %d messages in %d episodes that earlier studies had read, %d have a move; the rest are orders, a yes and the like.\n' % (sum(x[1] for x in old), len(old), sum(x[2] for x in old)) if old else ''))

    # ---- one session for each situation ----
    blocks = {}
    for text in texts.values():
        for b in re.split(r'^(?=\*\*CURATOR |## \d)', text, flags=re.M):
            m = re.match(r'\*\*CURATOR [^*]*\*\* ([0-9a-f]{8}-[0-9a-f]{4})', b)
            if m:
                blocks.setdefault(m[1], b.strip())

    def cases(L, n):
        good, vain = [v for v in L if v['yield'] in (2, 3)], [v for v in L if v['yield'] in (0, 1)]
        some = sorted({v['id'] for v in spread(good, n * 2 // 3) + spread(vain, n - n * 2 // 3)}, key=ts.get)
        return '\n\n'.join(C.cut(blocks.get(i, ''), 5000) for i in some)

    ids = set(R.order[1])

    def deep(v):
        bad = [c['id'] for c in v['cases'] if c['id'] not in ids]
        return ['no message has the ID %s' % i for i in bad] + ([] if all(v.get(x) for x in ('holds', 'sign', 'questions', 'yields_when', 'nowhere_when', 'after', 'self')) else ['a field is empty'])
    jobs = []
    for s in S:
        L = [v for v in moves if v['situation'] == s['n']]
        if len(L) >= 4:
            shown = L if len(L) <= 260 else sorted([v for v in L if v['yield'] in (3, 0)] + spread([v for v in L if v['yield'] not in (3, 0)], max(20, 260 - sum(v['yield'] in (3, 0) for v in L))), key=lambda v: v['no'])
            jobs.append((str(s['n']), 'medium', ask_text(FOLDER + '/situation.md', situation='**%s** Sign: %s Question: %s For: %s' % (s['name'], s['sign'], s['question'], s['for']),
                         counts=table(['']+HEAD, [['this situation'] + rates(L), ['all moves'] + rates(moves)]) + ('' if len(shown) == len(L) else '\n\n%d of its %d moves stand below: all that turned the matter or led nowhere, and some of the others.' % (len(shown), len(L))),
                         text='\n'.join(told(R, v, True) for v in shown), cases=cases(L, 12)), R.whole('situation %d' % s['n'], deep)))
    deeper = R.ask('situation', jobs)

    # ---- the whole ----
    rows = collections.defaultdict(list)
    for v in moves:
        rows[v['matter']].append(v)
    turns = {m['matter']: m.get('turn') for m in matters}
    course = lambda n: ' '.join('%s%s:%s%s' % ('*' if v['id'] == turns[n] else '', v['situation'], '-' if v['yield'] is None else v['yield'], '' if v['next'] in ('none', 'went on') else '>' + v['next']) for v in rows[n])
    start = {m['n']: m for k in index for m in index[k]['matters']}
    ways = '\n'.join('- %d, %s to %s, %s%s. %s %s [%s]' % (m['matter'], C.stamp(start[m['matter']]['start']), C.stamp(start[m['matter']]['end'])[:5], m['kind'], ', carries on %d' % m['on'] if m.get('on') else '', m['stake'], m['course'], course(m['matter'])) for m in matters if m['kind'] != 'other' or len(rows[m['matter']]) > 4)
    single = '\n\n'.join('## %s. %s\n\n%s' % (k, name[int(k)], json.dumps(v, ensure_ascii=False)) for k, v in sorted(deeper.items(), key=lambda x: int(x[0])))
    # six matters whole: those with a turn and the most moves that brought something, of different months, and not longer than an agent can take in
    heads = {int(m[1]): b for text in texts.values() for b in re.split(r'^(?=## \d+\. )', text, flags=re.M) for m in [re.match(r'## (\d+)\. ', b)] if m}
    best, whole = {}, []
    for m in sorted(matters, key=lambda m: -sum(v['yield'] in (2, 3) for v in rows[m['matter']])):
        k = start[m['matter']]['start'][:7]
        if m.get('turn') and m['kind'] != 'other' and len(heads[m['matter']]) < 80000 and sum(map(len, whole)) + len(heads[m['matter']]) < 210000 and sum(x == k for x in best.values()) < 2 and len(best) < 6:
            best[m['matter']] = k
            whole.append(heads[m['matter']])
    claims = R.ask('think', [('whole', 'high', ask_text(FOLDER + '/think.md', counts=numbers, situations=single, matters=ways, whole='\n\n'.join(whole) or 'None.'), R.whole('think', lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if 3 <= len(v['situations']) <= 9 and v['across'] and all(x.get('each') for x in v['situations'] if len(x.get('from') or ()) > 1) else ['between three and nine situations and claims across them are asked for, and for situations that were put together what is special to each, in "each"'])))])['whole']
    R.write('claims.json', json.dumps(claims, indent=1, ensure_ascii=False))
    text = json.dumps(claims, indent=1, ensure_ascii=False)
    used = ids_in(claims)
    rest = spread([v for v in moves if v['id'] not in used], 220)
    attack = R.ask('attack', [('whole', 'high', ask_text(FOLDER + '/attack.md', claims=text, counts=numbers, text='\n'.join(told(R, v, True) for v in rest), cases=R.cases(used, before=1000, after=900, own=1200)), R.whole('attack', lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if v['verdicts'] else ['no verdicts'])))])['whole']
    top = os.path.abspath(HERE + '/../../../../../..')
    with open('%s/%sevidence/index-2026-12-24/WAY.md' % (top, WORKBENCH)) as f:
        first = f.read()
    known = R.ask('known', [('nine', 'low', ask_text(FOLDER + '/known.md', known=first[:60000], claims=text), R.whole('known', lambda v: [] if v['moves'] else ['no moves']))])['nine']
    judge += '\nAn earlier study had read a few episodes and named the curator\'s moves; this one did not know it. ' + json.dumps(known, ensure_ascii=False)
    used = ids_in(claims) + [i for v in attack['verdicts'] for i in v.get('ids') or ()]
    R.report(3200, claims=text, attack=json.dumps(attack, indent=1, ensure_ascii=False), judge=judge, counts=numbers, cases=R.cases(used, before=900, after=900, own=1200))
