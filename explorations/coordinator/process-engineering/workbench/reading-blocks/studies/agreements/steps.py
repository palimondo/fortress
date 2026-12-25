"""steps.py: the steps of the study of the agreements, for run.py: where what the two had agreed gets lost on its way into the work.

pair        each share of the cut: which departure breaks which agreement; "elsewhere" where the words lie in no part of the share    (low)
elsewhere   for these a script searches the whole talk, and a session picks from the fifteen likeliest places of each                  (low)
case        what hangs on one agreement stands together, cut by script; each case gets a line: the first step at which it was lost     (medium)
judge       a sample of the lines is held against all that was gathered on them                                                        (medium)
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
STEPS = ('reply', 'record', 'plan', 'brief', 'launch', 'worker', 'landing', 'own work', 'cut', 'none', 'unclear')
BECAME = ('lost', 'partly', 'late', 'kept', 'changed', 'wrong', 'unclear')
BROKEN = ('lost', 'partly', 'late')
MOST = 420                  # so many broken agreements are read as cases, evenly drawn over the time


def plan(R):
    texts, _ = R.cut('cut', 'agreements/agreements.py')
    size, n = sum(map(len, texts.values())), len(texts)
    big = lambda chars, out: chars / CHARS * IN + out * OUT
    part = n / 34
    return [('pair', n, 'low', big(size / n + 5000, 6000), 1.2), ('elsewhere', max(1, round(12 * part)), 'low', big(25 * 5500, 3000), .7), ('case', max(1, round(min(MOST, 950 * part) / 21)), 'medium', big(230000, 15000), 2.3), ('judge', 2, 'medium', big(15 * 9000, 5000), 1),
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


def run(R):
    texts, index = R.cut('cut', 'agreements/agreements.py')
    T, stamp = R.T, C.stamp
    of = {k: {int(n): i for n, i in re.findall(r'^\*\*(\d+)\*\* \S+ \S+ ([0-9a-f]{8}-[0-9a-f]{4})', text, re.M)} for k, text in texts.items()}
    got = R.ask('pair', [(str(k), 'low', ask_text(FOLDER + '/pair.md', text=texts[k]), pairer(R, k, texts[k], of[k])) for k in texts])
    missing, index, texts = [index[k] for k in index if str(k) not in got], {k: index[k] for k in index if str(k) in got}, {k: texts[k] for k in texts if str(k) in got}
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
    lines = R.write('pairs.jsonl', ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in pairs))
    broken = [r for r in pairs if r['breaks']]
    print('%d departures: %d break something agreed, %d of these said in another share; for %d nobody found the words' % (len(pairs), len(broken), sum(r['said'] == 'elsewhere' for r in broken), sum(r['said'] == 'elsewhere' and not r['breaks'] for r in pairs)))
    old = R.known('agreements', [dict(id=r['id'], breaks=r['breaks']) for r in broken], set(said))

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
        v['cuts'] = sum(v['ts'] < c[0]['ts'] <= min(shown) for c in T.contexts) if shown else None
    R.write('agreements.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in L))
    R.lens([dict(id=v['ids'][0], about=[i for i in v['ids'][1:] + v['shown'] if i in T.M.text], **{k: v[k] for k in ('agreed', 'became', 'step', 'evidence', 'fell', 'why', 'sure')}) for v in L if v['became'] != 'wrong' and v['ids'][0] in T.M.text])
    numbers = R.write('counts.md', R.made(index, 'the places where something went wrong, with what had been agreed before', missing) + counts(T, pairs, L, texts) + '\n')

    # ---- how good the lines are ----
    drawn, judged = spread([v for v in L if v['became'] in BROKEN], 30), []
    show = lambda v: '%d. agreed: %s (%s) | became: %s | step: %s, shown by %s "%s" | fell away: %s | in the way: %s | sure %d' % (v['no'], v['agreed'], ', '.join(v['ids']), v['became'], v['step'], v.get('evidence') or '-', v.get('quote') or '', v.get('fell') or '-', v.get('why') or '-', v['sure'])

    def ground(v):
        """What a line rests on: the messages that it names, as they stand in the talk, and the blocks of its case that name them."""
        named = [i for i in dict.fromkeys(v['ids'][:2] + ids_in(v.get('evidence')) + v['shown'][:2])]
        parts = [b for b in whole[v['case']][1].split('\n\n')[1:] if any(x and str(x)[:9] in b for x in [v.get('evidence'), *named]) or v.get('quote') and norm(v['quote']) in norm(b)]
        return '%s\n\nWhat a script had gathered on it:\n\n%s' % (R.cases(named, before=500, after=600, own=1200, more=0), C.cut('\n\n'.join(parts), 9000))
    for k in range(0, len(drawn), 15):
        here = {v['no'] for v in drawn[k:k + 15]}
        judged.append((str(k // 15 + 1), 'medium', ask_text(FOLDER + '/judge.md', text='\n\n'.join('# Line %d\n\n%s\n\nTHE READER: %s' % (v['no'], ground(v), show(v)) for v in drawn[k:k + 15])),
                       R.lines('judge', lambda v, here=here: None if v[0] in here and {v[1], v[2]} <= {'right', 'half', 'wrong', 'not to tell'} else 'no such line or verdict', lambda got, here=here: ['line %d has no answer' % n for n in sorted(here - {v[0] for v in got})])))
    V = [v for some in R.ask('judge', judged).values() for v in some]
    share = lambda k: ', '.join('%s %d' % x for x in collections.Counter(v[k] for v in V).most_common())
    judge = R.write('judge.md', '%d lines, drawn evenly over the time, were held against all that had been gathered on them. That it was agreed so and was broken: %s. That the step is right: %s.\nWhat was wrong:\n%s\nOf the agreements that earlier studies had found by hand, "whole" are those whose pair this one found, "missing" those that it did not:\n%s\n' % (len(V), share(1), share(2), '\n'.join('- line %d: %s' % (v[0], v[3]) for v in V if len(v) > 3 and v[3]) or '- nothing', old))

    # ---- the whole ----
    ids, row = set(R.order[1]), lambda v: '%d. %s %s %s | %s | %s | fell away: %s | in the way: %s | %s | %d' % (v['no'], stamp(v['ts']), v['ids'][0], v['agreed'], v['became'], v['step'], v.get('fell') or '-', v.get('why') or '-', v.get('evidence') or '-', v['sure'])
    real = [v for v in L if v['became'] != 'wrong']
    clear, seen = [], collections.Counter()
    for v in sorted((v for v in L if v['became'] in BROKEN and v['sure'] == 3 and v.get('quote')), key=lambda v: len(whole[v['case']][1])):
        if seen[v['step'], v['ts'][:7]] < 1 and seen[v['step']] < 3 and 1500 < len(whole[v['case']][1]) < 12000 and len(clear) < 12:
            seen[v['step'], v['ts'][:7]] += 1
            seen[v['step']] += 1
            clear.append(v)
    shown = spread(real, 620)
    fine = lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if 3 <= len(v['findings']) <= 7 and v['best'] else ['three to seven findings and the best cases are asked for'])
    R.end(numbers, judge, ask_text(FOLDER + '/think.md', counts=numbers, judge=judge, text='\n'.join(map(row, shown)), cases='\n\n'.join(whole[v['case']][1] for v in sorted(clear, key=lambda v: v['ts']))), fine, lambda used: '\n'.join(map(row, spread([v for v in real if v['ids'][0] not in used], 200))), 2400)


def counts(T, pairs, L, texts):
    broken, held = [v for v in L if v['became'] in BROKEN], [v for v in L if v['held']]
    c = collections.Counter
    out = ['%d places where something went wrong were read. %d of them break something that had been agreed; for %d of these it had been said in another part of the talk. %d break nothing agreed. For %d the reader was sure that something had been agreed, and nobody found the words.' % (
        len(pairs), sum(bool(r['breaks']) for r in pairs), sum(bool(r['breaks']) and r['said'] == 'elsewhere' for r in pairs), sum(r['said'] == 'none' for r in pairs), sum(r['said'] == 'elsewhere' and not r['breaks'] for r in pairs))]
    out.append('What became of the %d things agreed, by the readers: %s. "wrong" is a case that put together what does not belong together.' % (len(L), ', '.join('%s %d' % x for x in c(v['became'] for v in L).most_common())))
    out.append('Of them, %d stand there for comparison, since no fault was found with them: %s.' % (len(held), ', '.join('%s %d' % x for x in c(v['became'] for v in held).most_common())))
    months = sorted({v['ts'][:7] for v in broken})
    talk = c(t.ts[:7] for t in T.M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read)
    out.append('## The first step at which it was lost, by the month of the agreement\n\n' + table(['step', 'all', 'of 100', 'shown by the text (3)'] + months, [[s, len(some), round(100 * len(some) / len(broken)), sum(v['sure'] == 3 for v in some)] + [sum(v['ts'][:7] == m for v in some) for m in months] for s in STEPS for some in [[v for v in broken if v['step'] == s]] if some] + [['all', len(broken), 100, sum(v['sure'] == 3 for v in broken)] + [sum(v['ts'][:7] == m for v in broken) for m in months], ['for 100 messages of the curator\'s', '', '', ''] + ['%.1f' % (100 * sum(v['ts'][:7] == m for v in broken) / max(1, talk[m])) for m in months]]))
    span = lambda v: 'the same day' if v['days'] < 1 else '1 to 3 days' if v['days'] < 3 else '3 to 14 days' if v['days'] < 14 else 'longer'
    timed = [v for v in broken if v['days'] is not None]
    out.append('## How long after the agreement the loss showed\n\n' + table(['step', 'the same day', '1 to 3 days', '3 to 14 days', 'longer', 'at least one cut of the context between'], [[s] + [sum(span(v) == x for v in some) for x in ('the same day', '1 to 3 days', '3 to 14 days', 'longer')] + [sum(v['cuts'] > 0 for v in some)] for s in STEPS for some in [[v for v in timed if v['step'] == s]] if some]))
    how = lambda v: next((T.holds(p) for p in T.M.by[v['ids'][0]] if T.holds(p)), 'other') if v['ids'][0] in T.M.text else 'other'
    kinds = c(map(how, broken))
    out.append('## What had been agreed how\n\n' + table(['the first words were', 'lost', 'of these at the most frequent step'], [[C.FOUND.get(k, k), n, '%s %d' % c(v['step'] for v in broken if how(v) == k).most_common(1)[0]] for k, n in kinds.most_common()]))
    return '\n\n'.join(out)
