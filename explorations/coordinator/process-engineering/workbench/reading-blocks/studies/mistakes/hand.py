"""hand.py: what stood in the coordinator's hands when it made a mistake, by script, and what else went on in each month: for the study of the
mistakes, since hooks are to be built on it. A hook can only bring what was not in the context, or point to what was."""
import collections
import math
import os
import statistics
import sys

import cuts as C
from run import HERE, table

sys.path.insert(0, HERE + '/agreements')
import record                    # noqa: E402

WHERE = ('in the context', 'before the last cut', 'not named')


def state(T, order, v):
    """What a script knows of the moment at which the wrong words or the wrong work came: {"against": where the earlier word stood that had asked for
    it otherwise, "calls": how many calls lay between what set the coordinator off and it, "skill": whether the coordinator's skill was loaded in
    this context, "open": the minutes since the context opened}. The record is that of the wrong words, or the coordinator's last before the message."""
    i = v.get('of')
    if i not in T.rows or T.rows[i][0][2]['kind'] not in ('coordinator', 'call'):
        L, at = order
        i = next((t.id for t in reversed(L[max(0, at[v['id']] - 8):at[v['id']] + (v['id'] in T.rows and T.rows[v['id']][0][2]['kind'] == 'coordinator')]) if t.who == 'coordinator' and t.id in T.rows), None)
    if i is None:
        return dict(at=None, against='not named', calls=None, skill=None, open=None)
    k, at, row, _ = T.rows[i][0]
    calls, skill = 0, False
    for r in reversed(T.order[k][:at]):
        if r['kind'] in ('curator', 'context') or r['kind'] == 'coordinator' and r.get('final'):
            break
        calls += r['kind'] == 'call'
    for r in T.order[k][:at]:
        skill = skill or r['kind'] == 'call' and ('Skill coordinator' in r['text'] or 'coordinator/SKILL' in str(r.get('input')))
    a = v.get('against')
    where = 'not named' if not a or a not in T.M.text else 'in the context' if any(x[0] == k and x[1] < at for x in T.rows.get(a, ())) else 'before the last cut'
    return dict(at=i, against=where, calls=calls, skill=skill, open=round(T.since(T.contexts[k][0]['ts'], row['ts']) / 60))


def every_text(T, order):
    """The same for all texts of the coordinator's, to hold the mistakes against."""
    return [dict(hand=state(T, order, dict(id=i, of=i)), full=round(some[0][3] / 1000)) for i, some in T.rows.items() if some[0][2]['kind'] == 'coordinator' and T.inside(some[0][2]['ts'])]


def in_hand(L, kinds, groups, base=()):
    """For each kind, what stood in the context at its mistakes, as a table."""
    part = lambda f, some: '%d' % round(100 * sum(map(f, some)) / len(some)) if some else '-'

    def row(name, some):
        said, known = [v for v in some if v['hand']['against'] != 'not named'], [v for v in some if v['hand']['calls'] is not None]
        return [name, len(some), len(said), part(lambda v: v['hand']['against'] == 'in the context', said), part(lambda v: v['hand']['calls'] == 0, known), part(lambda v: v['hand']['skill'], known), '%d' % statistics.median(v['full'] for v in some if v['full'] is not None) if any(v['full'] is not None for v in some) else '-', part(lambda v: bool(v['again']), some)]
    rows = [row('**%s**' % g, [v for v in L if v['kind'] in some]) for g, some in groups] + [row(name, [v for v in L if v['kind'] == k]) for k, (name, _) in kinds.items()] + [row('all', L)]
    if base:
        rows.append(['every text of the coordinator\'s, to compare', len(base), '-', '-', part(lambda v: v['hand']['calls'] == 0, base), part(lambda v: v['hand']['skill'], base), '%d' % statistics.median(v['full'] for v in base), '-'])
    return ('## What the coordinator had in hand at the mistake\n\nBy script, at the wrong words or the wrong work. An earlier word that had asked for it otherwise is one that the reader named; it can stand in the same context, so that the coordinator had it before it, '
            'or lie before the last cut of the context, so that it had to be in a file to be known. "No call" means that nothing was looked up between what set the coordinator off and the mistake.\n\n' + table(['kind', 'mistakes', 'with an earlier word named', 'of 100 of these: it stood in the same context', 'of 100: no call before it', 'of 100: the coordinator\'s skill was loaded in this context', 'half of them above so many thousand tokens', 'of 100: a reader calls it the same as one some days before'], rows))


def shown(T, R, v):
    """The state at a mistake as text, for a case, with what the record held then that is nearest in words."""
    h, i = v['hand'], v['hand']['at']
    if not i:
        return ''
    about = R.words(v['what']) | frozenset().union(*[T.bag(p['id']) for p in T.M.by.get(v.get('against') or '', ())])
    a = v.get('against')
    said = 'The earlier word, %s %s: "%s". It stood %s.' % (C.stamp(T.M.text[a].ts), a, C.cut(' '.join(T.clean(T.M.text[a].text).split()), 400), h['against']) if a and a in T.M.text else 'No earlier word is named.'
    return 'AT THE MISTAKE (%s): %s. The coordinator\'s skill was %sloaded in this context. %s\nThe record then held, nearest in words:\n%s' % (i, T.hand(i), '' if h['skill'] else 'not ', said, R.shown(T.ts_of(i) if hasattr(T, 'ts_of') else T.rows[i][0][2]['ts'], about, 2))


def moved(T, L, shares, kinds, groups):
    """Which kinds moved between August to October and November to December: the rate for 100 messages of the curator's, how it changed, and the
    range that the unevenness between the shares leaves open. shares: [(from, to)]. Each was read by another session, so the readers' eyes count too."""
    his = sorted(t.ts for t in T.M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read)
    early = lambda ts: ts < '2026-11'
    A, B = sum(map(early, his)), sum(not early(t) for t in his)
    size = [sum(a <= t <= b for t in his) for a, b in shares]
    rows = []
    for name, some in [('**%s**' % g, [v for v in L if v['kind'] in x]) for g, x in groups] + [(n, [v for v in L if v['kind'] == k]) for k, (n, _) in kinds.items()] + [('all', L)]:
        a, b = sum(early(v['ts']) for v in some), sum(not early(v['ts']) for v in some)
        if a < 5 or b < 5:
            rows.append([name, a, b, '-', '-', 'too few'])
            continue
        rate = [a / A, b / B]
        chi = sum((sum(x <= v['ts'] <= y for v in some) - n * rate[not early(x)]) ** 2 / (n * rate[not early(x)]) for (x, y), n in zip(shares, size) if n)
        wide = math.sqrt(max(1, chi / max(1, len(shares) - 2)) * (1 / a + 1 / b))
        r = rate[1] / rate[0]
        low, high = r * math.exp(-1.96 * wide), r * math.exp(1.96 * wide)
        rows.append([name, '%.1f' % (100 * rate[0]), '%.1f' % (100 * rate[1]), '%.2f' % r, '%.2f to %.2f' % (low, high), 'more' if low > 1 else 'fewer' if high < 1 else 'not to tell'])
    return ('## Which kinds moved\n\nFor 100 messages of the curator\'s, August to October against November and December. The range takes in how unevenly the mistakes lie over the %d shares, each read by another session. It is meant to hold in 95 of 100 such cases. With so many kinds, one may look moved by chance.\n\n' % len(shares)
            + table(['kind', 'August to October', 'November and December', 'the second for each of the first', 'could be', 'so'], rows))


def beside(T, R, L, model, letter):
    """What else went on in each month: how much was said and done, by which model, and how much the rules had grown."""
    c, M = collections.Counter, T.M
    his = [t for t in M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read]
    months = [m for m in sorted({t.ts[:7] for t in his}) if sum(t.ts[:7] == m for t in his) >= 20]
    rows = {i: some[0][2] for i, some in T.rows.items()}
    kind = lambda k, m, f=lambda r: True: sum(r['kind'] == k and r['ts'][:7] == m and f(r) for r in rows.values())
    calls = c(t[:7] for t, _, _, _ in T.calls)
    launched = c(t[:7] for t, _, tool, _ in T.calls if tool in ('Agent', 'Workflow'))
    end = lambda m: m + '-31T23:59:59Z'

    def size(name, m):
        v = R.version(name, end(m))
        return '%d' % round(len(v[2]) / 1000) if v else '-'
    fixes = c(x[:7] for x in record.git('log', 'origin/main', '--format=%cI', '--', '.claude/skills/coordinator').decode().split())
    texts = {m: [r for r in rows.values() if r['kind'] == 'coordinator' and r['ts'][:7] == m] for m in months}
    who = lambda m: ', '.join('%s %d' % (a, round(100 * n / max(1, len(texts[m])))) for a, n in sorted(c(letter(model.get(r.get('answer'), '')) for r in texts[m]).items()) if n * 100 >= len(texts[m]))
    out = [['messages of the curator\'s'] + [sum(t.ts[:7] == m for t in his) for m in months],
           ['characters in half of them, at least'] + ['%d' % statistics.median(len(t.text) for t in his if t.ts[:7] == m) for m in months],
           ['texts of the coordinator\'s'] + [len(texts[m]) for m in months], ['its tool calls'] + [calls[m] for m in months], ['workers and workflows that it launched'] + [launched[m] for m in months],
           ['contexts opened'] + [sum(x[0]['ts'][:7] == m for x in T.contexts) for m in months], ['of 100 of its texts, by model'] + [who(m) for m in months],
           ['mistakes for 100 texts of the coordinator\'s'] + ['%.1f' % (100 * sum(v['ts'][:7] == m for v in L) / max(1, len(texts[m]))) for m in months],
           ['mistakes for 1000 tool calls'] + ['%.0f' % (1000 * sum(v['ts'][:7] == m for v in L) / max(1, calls[m])) for m in months],
           ['commits to the coordinator\'s skill'] + [fixes[m] for m in months], ['its first file at the end of the month, thousand characters'] + [size('skill', m) for m in months], ['the decisions on file then, thousand characters'] + [size('decisions', m) for m in months]]
    return '## What else went on in each month\n\n' + table(['', *months], out)
