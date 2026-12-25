"""steps.py: the steps of the study of the coordinator's mistakes, for run.py: which come back, what stands behind them, which became rarer.

read        each share of the cut: a line for each mistake, and for each occasion without one its reason                (low)
judge       other sessions say of a sample whether it is a mistake and of which kind, without the first reader's word;
            a script compares                                                                                          (medium)
kind        one session for each kind with ten mistakes or more: its habits, what the coordinator was after, reminders   (medium)
think       the whole: what stands behind the kinds, what changed over the months, the clearest cases                    (high)
attack      another session looks for what is wrong in that                                                             (high)
report, cold, mend      the report, a reader who knows nothing, the mended report

The kinds are the twelve that the pilot of the failures had found (../../failures/, the lens failure-kinds).
"""
import collections
import json
import re

import cuts as C
import hand
from run import CHARS, IN, OUT, ask_text, ids_in, norm, spread, table

FOLDER = 'mistakes'
KINDS = {
    'A': ('States something wrong or unchecked as fact', 'It says something about the work, the code, the record, the tools or the curator that is untrue, out of date or not checked; also that a thing cannot be done when it can, or that it is complete when it is not.'),
    'B': ('Writes what the curator cannot follow', 'Codes, private names, unexplained terms or figures, packed text, wording that reads two ways, or pointing to things that the curator was never shown.'),
    'C': ('Leaves out a fact the curator needs', 'What it says is readable and not false, but it lacks or barely mentions something that the curator needs to judge the matter.'),
    'D': ('Does not do what was asked', 'The curator asked for something definite, and it gives another thing, does only a part, or goes against the request.'),
    'E': ('Acts before the curator has agreed', 'It launches, changes, records or queues something before the go, the review or the discussion that the curator had asked for or expected.'),
    'F': ('Holds up work that could go on', 'It pauses work, waits for a word that is not needed, or runs one after another what could run side by side.'),
    'G': ('Divides or instructs work badly', 'It does work itself that a worker should do, or writes briefs or skills that are wrong, too detailed or read like a program.'),
    'H': ('Skips the rules or records that already exist', 'It acts, answers or notes something without first using the skill, rule, report, list or history that already covers it.'),
    'I': ('Keeps the written record badly', 'It leaves a point only in the chat, records it without its context, puts it in the wrong file, or writes into the record what does not belong there.'),
    'J': ('Adds tests, checks or rules that serve no purpose', 'It orders, builds or prescribes a test, check, measurement or report by habit, without weighing what it is for.'),
    'K': ('Says more than is needed', 'Long replies, filler, praise, comfort or repeated messages where a short reply or none would do.'),
    'L': ('Fits nowhere else', 'None of the others.')}
GROUPS = (('what it says to the curator', 'ABCK'), ('what it does with the work', 'DEFGJ'), ('what it does with the rules and the record', 'HI'), ('fits nowhere', 'L'))
group = lambda kind: next(n for n, some in GROUPS if kind in some)
REASONS = ('wish', 'mind', 'other', 'same', 'little')


def plan(R):
    texts, _ = R.cut('cut', 'mistakes/mistakes.py')
    size, n = sum(map(len, texts.values())), len(texts)
    big = lambda chars, out: chars / CHARS * IN + out * OUT
    return [('read', n, 'low', big(size / n + 8000, 22000), 3.5), ('judge', 4, 'medium', big(20 * 5500, 4000), 1), ('kind', min(11, 3 * n), 'medium', big(150 * n / 25 * 330 + 50000, 7000), 1.5), ('think', 1, 'high', big(180000, 18000), 3), ('attack', 1, 'high', big(280000, 13000), 2.5),
            ('report', 1, 'high', big(300000, 16000), 3), ('cold', 1, 'medium', big(20000, 5000), 1), ('mend', 1, 'medium', big(80000, 9000), 1.5)]


estimate = lambda R: sum(n * d for _, n, _, d, _ in plan(R))
kinds_told = '\n'.join('- **%s. %s.** %s' % (k, a, b) for k, (a, b) in KINDS.items())


def reader(R, k, text, L):
    """The check of a share's answer. L: {number: message} of its occasions."""
    ids, plain = set(re.findall(r'\b[0-9a-f]{8}-[0-9a-f]{4}\b', text)), norm(text)

    def judge(v):
        if isinstance(v, list):
            return None if v[0] in L and v[1] in REASONS and (v[1] != 'same' or len(v) == 3) else 'no occasion here has this number, or no such reason'
        if v['n'] not in L and v['n'] != 0:
            return 'no occasion here has this number'
        if v['kind'] not in KINDS or v['sure'] not in (1, 2, 3) or not v['what']:
            return 'a value of kind or sure that was not offered, or what is empty'
        if v['id'] not in ids or v['id'] not in R.T.M.text or any(v.get(x) and v[x] not in ids for x in ('of', 'against')):
            return 'an ID that does not stand in the text'
        return None if norm(v['words']) in plain else 'the words do not stand here so'
    return R.lines('read %d' % k, judge, lambda got: ['occasion %d has no line' % n for n in sorted(set(L) - {v[0] if isinstance(v, list) else v['n'] for v in got})])


def run(R):
    texts, index = R.cut('cut', 'mistakes/mistakes.py')
    T, stamp = R.T, C.stamp
    of = {k: {int(n): i for n, i in re.findall(r'^\*\*(\d+)\*\* \S+ \S+ ([0-9a-f]{8}-[0-9a-f]{4})', text, re.M)} for k, text in texts.items()}
    got = R.ask('read', [(str(k), 'low', ask_text(FOLDER + '/read.md', text=texts[k], kinds=kinds_told), reader(R, k, texts[k], of[k])) for k in texts])
    missing, index, texts = [index[k] for k in index if str(k) not in got], {k: index[k] for k in index if str(k) in got}, {k: texts[k] for k in texts if str(k) in got}
    every, none = {n: i for k in texts for n, i in of[k].items()}, collections.Counter(v[1] for L in got.values() for v in L if isinstance(v, list))
    T.rows
    model = {r['id']: r.get('model') or '' for c in T.contexts for r in c if r['kind'] == 'answer'}
    letter = lambda m: next((a for n, a in T.names.items() if n in m), '?')

    def state(i):
        """How full the context was at a message or a piece of work, and the letter of the model that wrote it."""
        if i not in T.rows:
            return None, '?'
        row, full = T.rows[i][0][2:]
        return round(full / 1000), letter(model.get(row.get('answer'), ''))
    L = sorted((dict(v, ts=T.M.text[v['id']].ts) for some in got.values() for v in some if not isinstance(v, list)), key=lambda v: v['ts'])
    for n, v in enumerate(L, 1):
        v['no'] = n
        v['full'], v['model'] = state(v.get('of') or v['id'])
        if v['model'] == '?':           # the message is the curator's: the coordinator's text before it tells
            at = R.order[1][v['id']]
            before = next((t.id for t in reversed(R.order[0][max(0, at - 6):at + 1]) if t.who == 'coordinator'), None)
            v['full'], v['model'] = state(before) if before else (None, '?')
        v['again'] = every.get(v.get('again'))
        v['hand'] = hand.state(T, R.order, v)
    written = hand.record.Record(T)
    R.write('mistakes.jsonl', ''.join(json.dumps(v, ensure_ascii=False) + '\n' for v in L))
    print('%d mistakes; occasions without one: %s' % (len(L), dict(none)))
    R.lens([dict(id=v['id'], about=[x for x in (v.get('of'), v.get('against'), v['again']) if x and x in T.M.text], kind=KINDS[v['kind']][0], what=v['what'], sure=v['sure'], full=v['full'], made=v['hand']['at'], against=v['hand']['against'], calls=v['hand']['calls']) for v in L])
    numbers = R.write('counts.md', R.made(index, 'the places where something went wrong, by the curator\'s words or by the coordinator\'s admission', missing) + counts(T, L, none, len(every), model, letter) + '\n\n' + '\n\n'.join([hand.moved(T, L, [index[k]['of'] for k in index], KINDS, GROUPS), hand.beside(T, written, L, model, letter), hand.in_hand(L, KINDS, GROUPS, hand.every_text(T, R.order))]) + '\n')
    # a line names its occasion too, and those that a reader called the same: it may show the mistake by another message of the same exchange
    also = collections.defaultdict(list)
    for v in (v for some in got.values() for v in some if isinstance(v, list) and v[1] == 'same'):
        also[v[2]].append(every.get(v[0]))
    old = R.known('mistakes', [dict({k: v.get(k) for k in ('id', 'of', 'against')}, at=[every.get(v['n']), *also[v['n']]]) for v in L], set(every.values()))

    R.pause('join')

    # ---- how good the lines are: the same question to sessions that don't know the first answer ----
    free = [dict(no=-n, id=every[n], words='', kind=None, reason=v[1]) for some in got.values() for v in some if isinstance(v, list) and v[1] in ('wish', 'mind', 'other') for n in [v[0]]]
    drawn, judged = sorted(spread(L, 60) + spread(sorted(free, key=lambda v: -v['no']), 16), key=lambda v: R.order[1][v['id']]), []
    here, name = {k: v for k, v in enumerate(drawn, 1)}, {}
    for k in range(0, len(drawn), 19):
        some = list(here)[k:k + 19]
        text = '\n\n'.join('# %d\n\n%s%s' % (n, 'Meant are the words "%s".\n\n' % here[n]['words'] if here[n]['words'] else '', '\n'.join(filter(None, [R.around(here[n]['of'], more=0, before=500) if here[n].get('of') in T.M.text and here[n]['of'] != here[n]['id'] else '', R.around(here[n]['id'], more=2)]))) for n in some)
        judged.append((str(k // 19 + 1), 'medium', ask_text(FOLDER + '/judge.md', kinds=kinds_told, text=text), R.lines('judge', lambda v, some=some: None if v[0] in some and v[1] in ('yes', 'partly', 'no', 'open') and (v[2] is None or v[2] in KINDS) else 'no such place, verdict or kind', lambda got, some=some: ['place %d has no line' % n for n in some if n not in {v[0] for v in got}])))
    V = [v for some in R.ask('judge', judged).values() for v in some]
    judge = R.write('judge.md', compared(here, V) + '\n\nOf the mistakes that earlier studies had found by hand, "whole" and "named" are those that this one has too, "missing" those that it does not:\n%s\n' % old)

    # ---- one session for each kind ----
    ids = set(R.order[1])
    row = lambda v: '%d. %s %s %s%s%s | %sK full | %d' % (v['no'], stamp(v['ts']), v['id'], v['what'], ' | against %s' % v['against'] if v.get('against') else '', ' | again %s' % v['again'] if v['again'] else '', v['full'] if v['full'] is not None else '?', v['sure'])
    jobs = []
    for k, (name, told) in KINDS.items():
        some = [v for v in L if v['kind'] == k]
        if len(some) < 10 or k == 'L':
            continue
        here = {v['no'] for v in some}

        def deep(v, here=here):
            return ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ['habit "%s" names a mistake that is not in the list' % h['name'] for h in v['habits'] if not set(h['numbers']) <= here] + ([] if v['habits'] and v['causes'] and v['reminded'] and v['time'] else ['a field is empty'])
        shown = spread(some, 600)
        jobs.append((k, 'medium', ask_text(FOLDER + '/kind.md', kind='**%s.** %s' % (name, told), counts='%d mistakes of this kind%s.\n\n%s' % (len(some), '' if len(shown) == len(some) else '; %d of them stand below, evenly drawn' % len(shown), by_month(T, L, {k: name}) + '\n\n' + hand.in_hand(some, {k: (name, told)}, ())),
                     text='\n'.join(map(row, shown)), cases='\n\n'.join('### %d\n\n%s\n%s' % (v['no'], R.around(v['id'], before=700, after=500, own=900), hand.shown(T, written, v)) for v in spread([v for v in some if v['sure'] == 3] or some, 14))), R.whole('kind ' + k, deep)))
    if not jobs:
        jobs = [('all', 'medium', ask_text(FOLDER + '/kind.md', kind='**All kinds together,** since none has ten mistakes here.', counts=by_month(T, L, {k: a for k, (a, _) in KINDS.items()}), text='\n'.join(map(row, L)), cases=R.cases([v['id'] for v in spread(L, 14)], before=700, after=600, own=900)), R.whole('kind', lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids]))]
    deeper = R.ask('kind', jobs)
    single = '\n\n'.join('## %s\n\n%s' % (KINDS[k][0] if k in KINDS else 'All', json.dumps(v, ensure_ascii=False)) for k, v in sorted(deeper.items()))
    fine = lambda v: ['no message has the ID %s' % i for i in ids_in(v) if i not in ids] + ([] if 3 <= len(v['findings']) <= 7 and v['best'] and v['time'] else ['three to seven findings, what changed over the months and the best cases are asked for'])
    sure = [v for v in L if v['sure'] == 3]
    R.end(numbers, judge, ask_text(FOLDER + '/think.md', counts=numbers, judge=judge, kinds=single, text='\n'.join('%s | %s' % (row(v), KINDS[v['kind']][0]) for v in spread(sure, 220))), fine,
          lambda used: '\n'.join('%s | %s' % (row(v), KINDS[v['kind']][0]) for v in spread([v for v in L if v['id'] not in used], 200)), 3200, legend='\nThe models: ' + ', '.join('%s is %s' % (a, n) for n, a in sorted(T.names.items(), key=lambda x: x[1])))


def compared(here, V):
    """The first readers' lines beside those of sessions that didn't know them."""
    c = collections.Counter
    said, free = [(here[v[0]], v) for v in V if here[v[0]]['kind']], [(here[v[0]], v) for v in V if not here[v[0]]['kind']]
    kinds = [(a, b) for a, b in said if b[1] in ('yes', 'partly') and b[2]]
    out = ['%d lines that call something a mistake, drawn evenly over the time, were asked about a second time by sessions that saw the talk and not the line. Is it a mistake of the coordinator\'s? %s. Of %d occasions at which the first reader saw none, the second says: %s.' % (
        len(said), ', '.join('%s %d' % x for x in c(b[1] for _, b in said).most_common()), len(free), ', '.join('%s %d' % x for x in c(b[1] for _, b in free).most_common()) or '-')]
    out.append('Where both see a mistake (%d lines), the kind is the same in %d, and the group of kinds in %d.' % (len(kinds), sum(a['kind'] == b[2] for a, b in kinds), sum(group(a['kind']) == group(b[2]) for a, b in kinds)))
    out.append('Where they differ:\n' + '\n'.join('- %s, %s: %s; the second: %s, %s: %s' % (a['id'], KINDS[a['kind']][0], a.get('what'), b[1], KINDS[b[2]][0] if b[2] else 'no kind', b[3] if len(b) > 3 else '') for a, b in said if b[1] in ('no', 'open') or b[2] and group(a['kind']) != group(b[2])))
    return '\n\n'.join(out)


def talk(T):
    """The curator's messages by month, among the parts that were read."""
    return collections.Counter(t.ts[:7] for t in T.M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read)


def by_month(T, L, kinds):
    of = talk(T)
    months = [m for m in sorted(of) if of[m] >= 20]
    cell = lambda some, m: '%d, %.1f' % (len(some), 100 * len(some) / of[m])
    return 'How many, and for 100 messages of the curator\'s in that month (behind the comma):\n\n' + table(['kind', 'all', *months], ([['**%s**' % g, len(some)] + [cell([v for v in some if v['ts'][:7] == m], m) for m in months] for g, _ in GROUPS for some in [[v for v in L if group(v['kind']) == g]]] if len(kinds) > 1 else []) + [[name, len(some)] + [cell([v for v in some if v['ts'][:7] == m], m) for m in months] for k, name in kinds.items() for some in [[v for v in L if v['kind'] == k]]] + [['all kinds', len(L)] + [cell([v for v in L if v['ts'][:7] == m], m) for m in months], ['messages of the curator\'s', sum(of.values())] + [of[m] for m in months]])


def counts(T, L, none, occasions, model, letter):
    c = collections.Counter
    out = ['%d occasions were read. %d mistakes stand in them. Occasions without a mistake of the coordinator\'s: %s. ("same": the mistake stands at another occasion.)' % (occasions, len(L), ', '.join('%s %d' % x for x in none.most_common()) or 'none')]
    out.append('How sure the readers were: shown by the text %d, likely %d, a guess %d. %d go against an earlier word that is named; %d come again within some days by the reader\'s eye.' % (sum(v['sure'] == 3 for v in L), sum(v['sure'] == 2 for v in L), sum(v['sure'] == 1 for v in L), sum(bool(v.get('against')) for v in L), sum(bool(v['again']) for v in L)))
    out.append('## By month\n\n' + by_month(T, L, {k: a for k, (a, _) in KINDS.items()}))
    # by the model that had written the text: for each hundred of its own texts, and by its months, since the model changed with the time
    texts, months = c(), collections.defaultdict(c)
    bands = ((0, 200), (200, 300), (300, 400), (400, 500), (500, 700), (700, 1100))
    band, full = lambda n: next(('%d-%dK' % b for b in bands if b[0] <= n < b[1]), 'more'), c()
    for i, some in T.rows.items():
        r, f = some[0][2:]
        if r['kind'] == 'coordinator' and r['ts'][:10]:
            a = letter(model.get(r.get('answer'), ''))
            texts[a] += 1
            months[a][r['ts'][:7]] += 1
            full[band(f / 1000)] += 1
    A = [a for a in sorted(texts) if texts[a] >= 50]
    out.append('## By model\n\nHow many, and for 100 texts of the coordinator\'s with that model (behind the comma):\n\n' + table(['kind', *('model ' + a for a in A)], [['**%s**' % g] + ['%d, %.1f' % (n, 100 * n / texts[a]) for a in A for n in [sum(group(v['kind']) == g and v['model'] == a for v in L)]] for g, _ in GROUPS] + [[name] + ['%d, %.1f' % (n, 100 * n / texts[a]) for a in A for n in [sum(v['kind'] == k and v['model'] == a for v in L)]] for k, (name, _) in KINDS.items()] + [['all kinds'] + ['%d, %.1f' % (n, 100 * n / texts[a]) for a in A for n in [sum(v['model'] == a for v in L)]], ['its texts'] + [texts[a] for a in A], ['its months'] + [', '.join('%s %d' % x for x in sorted(months[a].items())) for a in A]]))
    out.append('## By how full the context was, in thousands of tokens\n\n' + table(['', *('%d-%dK' % b for b in bands)], [['mistakes'] + [sum(v['full'] is not None and band(v['full']) == '%d-%dK' % b for v in L) for b in bands], ['texts of the coordinator\'s'] + [full['%d-%dK' % b] for b in bands], ['for 100 texts'] + ['%.1f' % (100 * sum(v['full'] is not None and band(v['full']) == '%d-%dK' % b for v in L) / max(1, full['%d-%dK' % b])) for b in bands]]))
    return '\n\n'.join(out)
