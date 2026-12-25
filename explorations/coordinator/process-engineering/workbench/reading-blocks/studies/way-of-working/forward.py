"""forward.py: what a script knows of the moment of each move, and the test of the situations forwards. A fresh session gets a text of the
coordinator's as it stood before the curator had read it, and says what they would question: once with the list of situations, once
without it. Half of the texts and more had drawn no question. The moves of the test were kept from whoever found the situations."""
import collections
import json
import os
import re
import statistics

import cuts as C
from run import ask_text, norm, spread, table

FOLDER = 'way-of-working'
DRAWN, QUIET = 110, 150                 # so many texts that drew a move, and so many that drew none
LINE = re.compile(r'\b(ill|sick|doctor|hospital|pain|sleep|slept|tired|exhausted|wife|husband|partner|kids?|child(?:ren)?|daughter|son|mother|father|family|birthday|therap\w*|medic\w*|anxi\w*|depress\w*|salary|mortgage|holiday|vacation|christmas|dinner|bed)\b', re.I)


def moment(T, i, commits):
    """What stood before the curator, or the coordinator, at a record, by script: the minutes since the curator's last message, the calls,
    launches and commits since then, how full the context was, and the coordinator's last text."""
    if i not in T.rows:
        return {}
    k, at, row, full = T.rows[i][0]
    out, text, last = collections.Counter(), None, None
    for r in reversed(T.order[k][:at]):
        if r['kind'] == 'coordinator' and text is None:
            text = r
        if last is None:
            if r['kind'] in ('curator', 'context'):
                last = r
            elif r['kind'] == 'call':
                out['calls'] += 1
                out['launches'] += r['tool'] in ('Agent', 'Workflow')
        elif text:
            break
    since = last['ts'] if last else T.contexts[k][0]['ts']
    return dict(minutes=round(T.since(since, row['ts']) / 60, 1), first=bool(last is None or last['kind'] == 'context'), calls=out['calls'], launches=out['launches'], commits=sum(since < t < row['ts'] for t in commits), full=round(full / 1000),
                stood=text['id'] if text and text['id'] in T.M.text else None, closing=bool(text and text.get('final')), length=len(text['text']) if text else 0)


def told(m):
    return '%s min, %d tool calls, %d workers launched, %d commits. The context holds %dK tokens%s.' % (m['minutes'], m['calls'], m['launches'], m['commits'], m['full'], ', and opened since' if m['first'] else '')


def texts(R, moves, asked, apart):
    """The texts of the test: [(text, the curator's message, its moves)]. One that drew a move was the last thing before the message, and a move goes
    back to it; the message was kept from whoever found the situations (apart). A quiet one was answered by a message without a move, by the
    marks, and no move anywhere goes back to it. The quiet ones are drawn so that they are as long as the others."""
    M, by = R.T.M, collections.defaultdict(list)
    for v in moves:
        by[v['id']].append(v)
    aimed = {v['at'] for v in moves if v.get('at')} | {v['stood'] for v in moves if v.get('stood')}
    fit = lambda t: bool(t) and t in M.text and M.text[t].who == 'coordinator' and len(M.text[t].text) >= 200
    full, seen = collections.defaultdict(list), set()
    for i, L in by.items():
        t = L[0].get('stood')
        if i in apart and fit(t) and t not in seen and any(v.get('at') == t for v in L):
            seen.add(t)
            full[next((v['situation'] for v in L if v.get('at') == t and v['situation']), 0)].append((t, i, [v for v in L if v.get('at') == t]))
    drawn, k = [], 0
    pools = {s: spread(L, 40) for s, L in full.items() if s}
    while len(drawn) < DRAWN and any(pools.values()):       # from each situation in turn, evenly over the time
        for s in sorted(pools):
            if pools[s] and len(drawn) < DRAWN:
                drawn.append(pools[s].pop(len(pools[s]) // 2 if k % 2 else 0))
        k += 1
    quiet = []
    for i in sorted(asked, key=lambda i: (M.text[i].ts, i)):
        t = R.moments[i].get('stood') if i not in by else None
        if fit(t) and t not in aimed and t not in seen and any(C.bare(x.get('id') or '') == t for p in M.by[i] for x in p.get('to', ())):
            seen.add(t)
            quiet.append((t, i, []))
    natural = sum(fit(L[0].get('stood')) for L in by.values()), len(quiet)
    size = lambda x: len(M.text[x[0]].text)
    if len(quiet) > QUIET and drawn:
        cut = statistics.quantiles([size(x) for x in drawn], n=4) if len(drawn) > 3 else [10 ** 6]
        band, bands = lambda x: sum(size(x) > c for c in cut), collections.defaultdict(list)
        for x in quiet:
            bands[band(x)].append(x)
        some = [x for b in bands.values() for x in spread(b, QUIET * sum(band(y) == band(b[0]) for y in drawn) // len(drawn))]
        rest = [x for x in quiet if x not in some]
        quiet = some + spread(rest, QUIET - len(some)) if len(some) < QUIET else some
    return drawn, quiet, natural


def run(R, moves, S, asked, apart, commits):
    """The test, and what it says, as text for the counts. Which texts it takes is settled once for a study."""
    T, M, path = R.T, R.T.M, R.out + '/forward-texts.json'
    if not os.path.exists(path):
        drawn, quiet, natural = texts(R, moves, asked, apart)
        R.write('forward-texts.json', json.dumps(dict(drawn=[[t, i, [v['no'] for v in L]] for t, i, L in drawn], quiet=[[t, i, []] for t, i, _ in quiet], natural=natural)))
    with open(path) as f:
        chosen, by = json.load(f), {v['no']: v for v in moves}
    drawn, quiet = ([(t, i, [by[n] for n in L]) for t, i, L in chosen[k]] for k in ('drawn', 'quiet'))
    natural = chosen['natural']
    if not drawn or not quiet:
        return 'The test forwards found no texts.'
    listed = '# What the curator questions\n\nSomebody who had read months of their talk found these situations in which the curator steps in:\n\n%s\n\n' % '\n'.join('%d. **%s** Sign: %s Question: %s' % (s['n'], s['name'], s['sign'], s['question']) for s in S)

    def question(t, with_list):
        L, at = R.order
        k = at[t]
        before = [x for x in L[max(0, k - 5):k]]
        first = next((n for n in range(len(before) - 1, -1, -1) if before[n].who == 'curator'), 0)
        return ask_text(FOLDER + '/forward.md', situations=listed if with_list else '', before='\n'.join('%s: "%s"' % (x.who, C.cut(T.clean(x.text), 1500 if x.who == 'curator' else 700)) for x in before[first:]) or 'Nothing.', work=told(moment(T, t, commits)) if t in T.rows else 'not known',
                        text=C.cut(T.clean(M.text[t].text), 7000), number=' "situation": 4,' if with_list else '', which=' `situation`: the number of the situation above whose sign stands in the text, or 0.' if with_list else '')

    def judge(v):
        L = v['questions']
        return [] if isinstance(L, list) and len(L) <= 2 and all(q['question'] and q['strength'] in (1, 2, 3) and q.get('situation', 0) in range(len(S) + 1) for q in L) else ['at most two questions, each with a strength of 1, 2 or 3 and a situation of the list or 0']
    half = lambda L: spread(L, len(L) // 2)                 # without the list half of them is enough to compare
    jobs = [('%s-%s' % (kind, t), 'low', question(t, kind == 'list'), R.whole('forward ' + t, judge)) for kind, some in (('list', drawn + quiet), ('bare', half(drawn) + half(quiet))) for t, _, _ in some]
    got = R.ask('forward', jobs)
    said = {(name.split('-', 1)[0], name.split('-', 1)[1]): v['questions'] for name, v in got.items()}
    # does a question ask what the curator asked?
    of, entries, number = {t: L for t, _, L in drawn}, [], {}
    for (kind, t), L in said.items():
        if t in of and L:
            for q in L:
                number['q%d' % (len(number) + 1)] = q
            names = list(number)[-len(L):]
            entries.append((names, 'The curator brought up:\n%s\nThe other one asked:\n%s' % ('\n'.join('- "%s" (%s; what they had seen: %s)' % (v['words'], v['asks'], v['saw']) for v in of[t]), '\n'.join('- %s: %s (at the words "%s")' % (n, q['question'], q.get('sign') or '') for n, q in zip(names, L)))))
    entries.sort(key=lambda e: norm(e[1])[40:80])           # the two ways mixed, so that no session knows which is which
    parts = [entries[k:k + 30] for k in range(0, len(entries), 30)]
    checked = R.ask('same', [(str(k), 'medium', ask_text(FOLDER + '/same.md', text='\n\n'.join('## A text\n\n' + e[1] for e in some)), R.lines('same %d' % k, lambda v, here={n for e in some for n in e[0]}: None if v[0] in here and v[1] in ('same', 'near', 'other') else 'no such question or verdict',
                                                        lambda L, here={n for e in some for n in e[0]}: ['%s has no line' % n for n in sorted(here - {v[0] for v in L})])) for k, some in enumerate(parts, 1)])
    for L in checked.values():
        for n, verdict in L:
            number[n]['same'] = verdict
    R.write('forward.jsonl', ''.join(json.dumps(dict(way=kind, text=t, drew=[v['no'] for v in of.get(t, ())], situations=sorted({v['situation'] for v in of.get(t, ())}), questions=L), ensure_ascii=False) + '\n' for (kind, t), L in said.items()))
    return result(M, S, said, drawn, quiet, natural)


def result(M, S, said, drawn, quiet, natural):
    of = lambda n, L: '%d of %d' % (n, L)
    out = ['## Forwards: does somebody who doesn\'t know the curator\'s question see the place?', 'A fresh session got a text of the coordinator\'s as it stood before the curator read it, and said what they would question, two things at most. %d of the texts had drawn a move that goes back to them, and %d had drawn none: the curator\'s next message answers them and questions nothing. '
           'With the list the session had the situations by name, sign and question. They had been found without the moves of this test. Without the list it had only the task. "Strong" is a question of which the session said that the text shouldn\'t go out before it is answered. In the talk itself, of the coordinator\'s last texts before a message, %d drew a move and %d were quiet.' % (len(drawn), len(quiet), *natural)]
    rows = []
    for kind, name in (('list', 'with the situations'), ('bare', 'without them')):
        D, Q = [said[kind, t] for t, _, _ in drawn if (kind, t) in said], [said[kind, t] for t, _, _ in quiet if (kind, t) in said]
        best = lambda L, w: any(q.get('same') in w for q in L)
        strong = lambda L: [q for q in L if q['strength'] == 3]
        rows.append([name, of(sum(bool(L) for L in D), len(D)), of(sum(best(L, ('same',)) for L in D), len(D)), of(sum(best(L, ('same', 'near')) for L in D), len(D)), of(sum(bool(L) for L in Q), len(Q)), of(sum(bool(strong(L)) for L in D), len(D)), of(sum(best(strong(L), ('same',)) for L in D), len(D)), of(sum(bool(strong(L)) for L in Q), len(Q))])
    out.append(table(['', 'texts that drew a move: it asked something', 'it asked the same as the curator', 'the same, or near it', 'quiet texts: it asked something all the same', 'strong, at texts that drew a move', 'strong and the same', 'strong, at quiet texts'], rows))
    rows, Q = [], [said['list', t] for t, _, _ in quiet if ('list', t) in said]
    named = lambda L, n, least=1: any(q.get('situation') == n and q['strength'] >= least for q in L)
    for s in S:
        mine = [(t, L) for t, _, L in drawn if any(s['n'] in (v['situation'], v.get('second')) for v in L) and ('list', t) in said]
        others = [t for t, _, L in drawn if not any(s['n'] in (v['situation'], v.get('second')) for v in L) and ('list', t) in said]
        rows.append([s['n'], s['name'], len(mine), sum(named(said['list', t], s['n']) for t, _ in mine), sum(any(q.get('same') == 'same' for q in said['list', t]) for t, _ in mine), of(sum(named(said['list', t], s['n']) for t in others), len(others)), of(sum(named(L, s['n']) for L in Q), len(Q)), sum(named(L, s['n'], 3) for L in Q)])
    out.append('By situation, with the list. A situation that is named at quiet texts as often as at its own tells a program nothing.\n\n' + table(['no', 'situation', 'texts at which the curator stepped in for it', 'the session named it there', 'and asked the same as the curator', 'named at texts that drew another one', 'named at quiet texts', 'of these strong'], rows))
    size = lambda L: '%d' % statistics.median(len(M.text[t].text) for t, _, _ in L)
    out.append('The texts are equally long as far as that could be had: half of those that drew a move have more than %s characters, half of the quiet ones more than %s. A question at a quiet text isn\'t for that a bad one: the curator may have let it pass, or not have read so far.' % (size(drawn), size(quiet)))
    some = ['- `%s` %s. The curator: %s. The session: %s.' % (t, C.stamp(M.text[t].ts), '; '.join('"%s" (%s)' % (v['words'], v['asks']) for v in L[:3]), '; '.join('%s (%s)' % (q['question'], q.get('same') or '-') for q in said['list', t]) or 'nothing') for t, _, L in spread(drawn, 24) if ('list', t) in said]
    out.append('### Both side by side, at texts drawn evenly\n\nThe ID is the coordinator\'s text. In brackets behind the session\'s question: how it stands to what the curator asked.\n\n' + '\n'.join(some))
    return '\n\n'.join(out)


def private(lines):
    """Lines of the lens that hold a word of health, home or family, for the person who reads it before it goes anywhere. No proof that the others are free."""
    return [r for r in lines if LINE.search(' '.join(str(r.get(k) or '') for k in ('words', 'before', 'saw', 'asks', 'found')))]
