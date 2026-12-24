#!/usr/bin/env python3
"""mistakes.py: cuts out of the marked conversation what the study of the coordinator's mistakes needs, by script alone, and writes
context.md beside itself. Nothing is stored in the workbench.

  mistakes.py [--length N] [--from TIME] [--to TIME] [--sizes]        --sizes: what each block of the text takes, and the counts

A fault is one of these in the marks:
  of the curator's, `reject`, unless it only declines an offer, a listed way or a question
  of the curator's, the extras `negative` and `alloNegative` on whatever act
  of the coordinator's, `retract`: it takes back or admits something of its own
A case joins the faults that are tied to each other: the retract and the curator's point that it goes back to, the points of one message
that go back to the same words, a retract said again. Beside the cases stand two lists: `autoNegative` without a fault, where the curator
could not follow, and the curator's `restates` of what had got no answer until then. The admissions that nothing of the curator's led to stand in a list of their own.
The text is made shorter step by step, by the lengths at the end of this file, until it fits; the marks are read, never changed.
"""
import collections
import datetime
import functools
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('ANNOTATE') or '/home/user/fortress/.claude/skills/coordinator/scripts/annotate')
import blocks as B                # noqa: E402
import instruction as I           # noqa: E402
import marks as Q                 # noqa: E402

W, bare = B.W, B.bare
arg = lambda name, default: sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default
FROM, TO, LENGTH = arg('--from', '2026-12-15T23:02'), arg('--to', '2026-12-24T15:24'), int(arg('--length', 250000))
TAG = 'talk+extras-talk.small+claims-talk.small+again-talk.middle+topics-talk.large'
M = Q.Marks(TAG)
IN = [p for p in M.points.values() if FROM <= M.ts(p) < TO]
who, ts = lambda p: M.who(p['id']), M.ts
CURATOR, FAULT = 'curator', {'negative', 'alloNegative'}
CONDUCT = 'Curator and coordinator working together'

CONTEXTS = [c for c in W.load(FROM, TO[:16])]
# The names of models are told apart by a letter and not named. They come from the records of the answers and of the workers.
IDS = {str(r.get('model') or '') for c in CONTEXTS for r in c if r['kind'] == 'answer'} | {str(w.get('model') or '') for w in W.workers(FROM[:10], TO[:10])}
NAMES = {n: chr(65 + i) for i, n in enumerate(sorted({x for i in IDS for x in re.findall(r'[a-z]{4,}', i)} - {'claude', 'synthetic'}))}
MODELS = re.compile(r'(?<![a-z])(%s)(?![a-z])' % '|'.join(NAMES), re.I)


def clean(text):
    text = re.sub(r'\]\((?:[^()\s]|\([^()\s]*\))*\)', ']', text)                     # the address of a link
    text = ' '.join(re.sub(r'\*\*|^#+ |^> ?', '', text, flags=re.M).split())
    return MODELS.sub(lambda m: 'model ' + NAMES[m[1].lower()], text)


def cut(text, n):
    text = clean(text)
    if len(text) <= n:
        return text
    a, b = text[:n * 2 // 3], text[-(n // 3):]
    return a.rsplit(' ', 1)[0] + ' [...] ' + b.split(' ', 1)[-1]


stamp = lambda t: t[5:16].replace('T', ' ')


def words(p, n):
    """A point's words, from the start of their sentence if that is near."""
    text, (a, b) = M.text[bare(p['id'])].text, p['at']
    before = re.split(r'(?<=[.?!:;])\s|\n', text[max(0, a - 90):a])[-1]
    if before.strip() and len(before) < 85 and not any(q['id'] != p['id'] and q['at'][1] > a - len(before) and q['at'][0] < a for q in M.by[bare(p['id'])]):
        a -= len(before)
    return '"%s"' % cut(text[a:b].lstrip('-* '), n)


topic = lambda p: tuple(p.get('topic') or ('No topic', p['subject']))
rare = lambda text: {w for w in Q.rare(text)}

# ---- the rows of the contexts: what was in hand ----

ROW, WHERE = {}, {}
for c in CONTEXTS:
    for r, s in W.states(c):
        if r['kind'] != 'answer':
            ROW.setdefault(r['id'], []).append(r)
            WHERE.setdefault(r['id'], (c, dict(s)))
NUMBER = {c[0]['id']: 'K%d' % n for n, c in enumerate(CONTEXTS, 1)}


def span(seconds):
    return '%dh%02d' % (seconds // 3600, seconds % 3600 // 60) if seconds >= 3600 else '%d min' % (seconds // 60)


@functools.lru_cache(None)
def state(i):
    """(the context, how full it was, how long open) at a record."""
    if i not in WHERE:
        return None
    c, s = WHERE[i]
    r = ROW[i][0]
    full = s['full']
    if r['kind'] in ('coordinator', 'call'):          # a text belongs to the answer that holds it
        full = next((W.size(a) for a in c if a['kind'] == 'answer' and a['id'] == r.get('answer')), full)
    return c, full or 0, W.seconds(r['ts']) - W.seconds(c[0]['ts'])


@functools.lru_cache(None)
def hand(i, n=4):
    """What the coordinator did between the words or the report that set it off and the record i."""
    if i not in WHERE:
        return ''
    c, full, long_ = state(i)
    rows = [r for r in c if r['kind'] != 'answer' and r['ts'] <= ROW[i][0]['ts'] and r['id'] != i]
    calls, since = [], None
    for r in reversed(rows):
        if r['kind'] == 'curator' or r['kind'] == 'coordinator' and r.get('final') or r['kind'] == 'context':
            since = r
            break
        if r['kind'] == 'call':
            calls.insert(0, r)
    what = '' if since and since['kind'] == 'curator' else ' since its last text' if since and since['kind'] == 'coordinator' else ' since the context opened'
    head = '%s %dK %s, ' % (NUMBER[c[0]['id']], round(full / 1000), span(long_))
    if not calls:
        return head + 'no call' + what
    return head + '%d call%s%s: %s%s' % (len(calls), 's' * (len(calls) > 1), what, '... ' if len(calls) > n else '', ' / '.join(cut(r['text'], 75) for r in calls[-n:])) if n else head + '%d call%s%s' % (len(calls), 's' * (len(calls) > 1), what)


# ---- a place in words ----

M.sought, M_sought = (lambda p, seek: found[p['id'], seek] if (p['id'], seek) in found else found.setdefault((p['id'], seek), M_sought(p, seek))), M.sought
found = {}

def spot(p, t, n):
    """(ID, who, the words) of a place that a point leads to."""
    i = t.get('id')
    if i in M.points:
        return i, who(M.points[i]), words(M.points[i], n)
    if i and bare(i) in M.text:
        x = M.text[bare(i)]
        from marker import sentence
        return i, x.who, '"%s"' % cut(x.text[slice(*(sentence(x.text, t['at']) if t.get('at') else [0, 300]))], n)
    if i:
        rows = [r for r in ROW.get(i, ()) if r['kind'] in ('call', 'work')]
        text = next((r['text'] for r in rows if r['kind'] == 'call' and r.get('text')), '')
        return i, 'work', cut(text, n) if text else 'a tool call'
    if t.get('seek'):
        x = M.sought(p, t['seek'])
        if x and x[1]:
            from marker import sentence
            text = M.text[x[0]]
            return x[0], text.who, '"%s" (found by a search for "%s")' % (cut(text.text[slice(*sentence(text.text, x[1]))], n), t['seek'])
        return '', 'before', '"%s" (marker\'s words)' % t['seek']
    return '', '', ''


# ---- the faults and the cases ----

def is_fault(p):
    if who(p) != CURATOR:
        return p['act'] == 'retract'
    if FAULT & set(p['more']):
        return True
    if p['act'] != 'reject':
        return False
    to = M.leads(p)
    return not to or any(who(q) != CURATOR and q['act'] not in ('offer', 'suggest', 'question') for q in to)


faults = {p['id']: p for p in IN if is_fault(p)}
declined = [p for p in IN if who(p) == CURATOR and p['act'] == 'reject' and p['id'] not in faults]
up = {i: i for i in faults}


def root(i):
    while up[i] != i:
        i = up[i]
    return i


def join(a, b):
    a, b = root(a), root(b)
    if a != b:
        up[max(a, b)] = min(a, b)


ends = lambda p, link: {t.get('id') for t in p.get(link, ()) if t.get('id')}
for i, p in faults.items():
    if who(p) == CURATOR:
        for j, q in faults.items():
            if j > i and bare(i) == bare(j) and who(q) == CURATOR and (ends(p, 'to') & ends(q, 'to') or not (ends(p, 'to') and ends(q, 'to')) and topic(p) == topic(q)):
                join(i, j)
    else:
        for q in M.leads(p):
            if q['id'] in faults and (who(q) == CURATOR or abs(W.seconds(ts(q)) - W.seconds(ts(p))) < 3 * 3600):
                join(i, q['id'])
        for link in ('retracts', 'restates'):
            for j in ends(p, link):
                if j in faults:
                    join(i, j)
        for j, q in faults.items():
            if j != i and who(q) != CURATOR and (bare(i) == bare(j) and (ends(p, 'to') & ends(q, 'to') or topic(p) == topic(q) and {bare(x) for x in ends(p, 'to')} & {bare(x) for x in ends(q, 'to')}) or ends(p, 'retracts') & ends(q, 'retracts') & M.points.keys()):
                join(i, j)
cases = collections.defaultdict(list)
for i in faults:
    cases[root(i)].append(faults[i])
cases = sorted((sorted(L, key=lambda p: (ts(p), p['at'])) for L in cases.values()), key=lambda L: ts(L[0]))


def found_by(L):
    if any(who(p) == CURATOR for p in L):
        return 'the curator found fault'
    to = [q for p in L for q in M.leads(p)]
    if any(who(q) == CURATOR for q in to):
        return 'admitted in reply to the curator'
    return 'found by itself or by a worker'


def wrong(L):
    """The places of the words or the work that were faulted: what a retract takes back, else what the curator's words go back to."""
    out = {}
    for link, side in (('retracts', 'coordinator'), ('to', CURATOR)):
        for p in L:
            if (who(p) == CURATOR) == (side == CURATOR):
                for t in p.get(link, ()):
                    x = spot(p, t, 10 ** 5)
                    if x[2] and x[1] != CURATOR and (x[0] not in {q['id'] for q in L}):
                        out.setdefault(x[0] or x[2], (p, t, x))
        if any(x[0] and x[2] for _, _, x in out.values()):
            break
    return list(out.values())


def place_of(L):
    count = collections.Counter(topic(p) for p in L if who(p) == CURATOR) or collections.Counter(topic(p) for p in L)
    return count.most_common(1)[0][0]


BY = collections.defaultdict(list)
ALONE = []           # admissions that nothing of the curator's led to
for n, L in enumerate(cases, 1):
    if found_by(L).startswith('found by itself'):
        ALONE.append((n, L))
    else:
        BY[place_of(L)].append((n, L))
NO = {p['id']: n for n, L in enumerate(cases, 1) for p in L}
SIZE = dict(wrong=300, asked=100, curator=450, admit=330, then=130, calls=3, rule=200, places=2, most=1, short=110, short_fault=280, list=150, written=180, alone=200)


def once(text):
    """A case with each day named where it changes, and only the time after that."""
    day = ['']

    def short(m):
        old, day[0] = day[0], m[1]
        return m[2] if old == m[1] else m[0]
    return re.sub(r'(?<![\d-])(1[12]-\d\d) (\d\d:\d\d)(?![\d])', short, text)


S_MOST = 3        # points of one message in a case


def strength(L):
    """3: the curator found fault and the coordinator admitted it, told in full. 2: the curator alone, with a mark that names a fault
    or a misreading, told with one place and what followed. 1: a bare no, or an admission that no fault of the curator's led to, in short."""
    his, own = [p for p in L if who(p) == CURATOR], [p for p in L if who(p) != CURATOR]
    return 3 if his and own else 2 if any(FAULT & set(p['more']) for p in his) else 1


def fault_words(L, n, m, ids=True):
    out = []
    for i in dict.fromkeys(bare(p['id']) for p in L):
        P = [p for p in L if bare(p['id']) == i]
        his = who(P[0]) == CURATOR
        again = sorted({ts(r) for p in P for r in M.same(p) if ts(r) < ts(p) and r not in L}) if his else []
        out.append('%s %s%s: %s%s' % ('CURATOR' if his else 'ADMITTED', i + ' ' if his or who(L[0]) != CURATOR else '', stamp(ts(P[0])), ' / '.join(words(p, n if his else m) for p in P[:S_MOST]) + (' (and %d more)' % (len(P) - S_MOST) if len(P) > S_MOST else ''), ' (the curator had said it before, %s)' % ', '.join(map(stamp, again)) if again else ''))
    return out


def fault_place(x, n):
    """The faulted words or work, with what they are and when."""
    p, t, (i, by, _) = x
    text, q = spot(p, t, n)[2], M.points.get(i)
    at = M.text[bare(i)].ts if bare(i) in M.text else ROW[bare(i)][0]['ts'] if bare(i) in ROW else ''
    flags = ['said to be finished'] * bool(q and I.DONE in q['more']) + ['said to be unsure'] * bool(q and 'uncertain' in q['more']) + ['on somebody\'s word'] * bool(q and q.get('ground'))
    return ' '.join(filter(None, [bare(i), stamp(at) if at else '', 'work' if by == 'work' else ', '.join([q['act']] * (q['act'] != 'inform') + flags) if q else ''])) + ': ' + text


def case(n, L):
    if strength(L) == 1:
        return short_case(n, L)
    S, told, ids, both = SIZE, set(), {p['id'] for p in L}, strength(L) == 3
    out = []
    for x in wrong(L)[:S['places'] if both else 1]:
        i, q = bare(x[2][0]), M.points.get(x[2][0])
        out.append('- faulted ' + fault_place(x, S['wrong']))
        for u in M.leads(q)[:1] if q else ():
            if u['id'] not in ids and who(u) == CURATOR:
                out[-1] += ' | in reply to ' + words(u, S['asked'])
        if i and i not in told and hand(i, S['calls'] if both else 1):
            told.add(i)
            out[-1] += '\n  - in hand: ' + hand(i, S['calls'] if both else 1)
    out += ['- ' + x for x in fault_words(L, S['curator'], S['admit'])]
    after, seen = [], set(ids)
    for p in L:
        for link, q in M.came[p['id']]:
            if link == 'to' and q['id'] not in seen and ts(q) >= ts(p):
                seen.add(q['id'])
                after.append(q)
    for q in list(after):
        for link, r in M.came[q['id']]:
            if link == 'to' and who(q) != CURATOR and who(r) == CURATOR and r['id'] not in seen:
                seen.add(r['id'])
                after.append(r)
    weight = lambda q: (who(q) == CURATOR) * 3 + (I.DONE in q['more']) * 2 + ('standing' in q['more']) * 2 + (q['act'] in ('promise', 'decide', 'answer'))
    keep = {q['id'] for q in sorted(after, key=weight, reverse=True)[:S['most']]}
    for q in sorted(after, key=lambda q: (ts(q), q['at'])):
        if q['id'] in keep:
            more = [v for v in q['more'] if v in (I.DONE, 'standing', 'deferred')]
            out.append('- then %s %s, %s: %s%s' % (who(q), stamp(ts(q)), '+'.join([q['act'], *more]).replace(I.DONE, 'finished'), words(q, S['then']), ' (case %d)' % NO[q['id']] if q['id'] in NO else ''))
    return once('**%d** %s' % (n, '\n'.join(out)[2:]))


def short_case(n, L):
    S, ids = SIZE, {p['id'] for p in L}
    x = next(iter(wrong(L)), None)
    out = '**%d** %s' % (n, ' | '.join(fault_words(L, S['short_fault'], S['short_fault'])))
    asked = [q for p in L if who(p) != CURATOR for q in M.leads(p) if who(q) == CURATOR and q['id'] not in ids]
    if asked:
        out += ' | after the curator\'s %s' % words(asked[0], S['short'] * 2 // 3)
    if x:
        i = bare(x[2][0])
        out += ' | faulted ' + fault_place(x, S['short']) + (' [%s]' % hand(i, 0) if i and hand(i, 0) else '')
    return once(out)


# ---- what had been told ----

def rules(where):
    """The points that are to hold beyond the one time, in a topic: the curator's, and what the coordinator bound itself to."""
    L = [p for p in M.points.values() if 'standing' in p['more'] and p['id'] not in faults and ts(p) < TO and topic(p) == where and (who(p) == CURATOR or p['act'] in ('promise', 'decide', 'retract'))]
    out, seen = [], set()
    for p in L:
        if p['id'] not in seen:
            group = [q for q in M.same(p) if q in L]
            seen |= {q['id'] for q in group}
            out.append((ts(p), p, group[1:]))
    return out


def rule_line(p, again):
    return '- RULE %s%s, %s: %s%s' % (bare(p['id']) + ' ' if who(p) == CURATOR else '', stamp(ts(p)), who(p), words(p, SIZE['rule'] if who(p) == CURATOR else SIZE['rule'] * 2 // 3), ' (again: %s)' % ', '.join(stamp(ts(q)) for q in again) if again else '')


def by_topic():
    wide = collections.Counter(t[0] for t in BY for _ in BY[t])
    others = {}
    for p in IN:
        if 'standing' in p['more'] and topic(p)[0] == CONDUCT and topic(p) not in BY:
            others[topic(p)] = []
    out = []
    for w in sorted(wide, key=lambda w: (w != CONDUCT, -wide[w])):
        out.append('## %s (%d cases)' % (clean(w), wide[w]))
        narrow = {t: v for t, v in BY.items() if t[0] == w}
        if w == CONDUCT:
            narrow.update(others)
        for t, L in sorted(narrow.items(), key=lambda x: (-len(x[1]), x[0])):
            if not L and not rules(t):
                continue
            out.append('### %s%s' % (clean(t[1]), ' (%d)' % len(L) if L else ' (rules alone, no case)'))
            last = max((ts(C[0]) for _, C in L), default='')
            R = [x for x in rules(t) if who(x[1]) == CURATOR and (x[0] < last or w == CONDUCT) or x[0] < last and len(L) > 2 and w == CONDUCT]
            lines = [(ts(C[0]), 1, n, case(n, C)) for n, C in L] + [(at, 0, 0, rule_line(p, again)) for at, p, again in R]
            out += [x[3] for x in sorted(lines)]
    return '\n'.join(out)


# ---- the rules as written ----

SECTIONS = ('The standing goal', 'The curator\'s role and decisions', 'Talking to the curator', 'The record: what goes where')         # not the boot, the parts and the facts of the machine


def written():
    """The rules of the coordinator's skill, the start of each, as main held them when the span began, and what came to it later."""
    path = '.claude/skills/coordinator/SKILL.md'
    git = lambda *a: B.lenses.git('-C', B.ROOT, *a).stdout.decode()
    first = git('rev-list', '-1', '--before=' + FROM + 'Z', 'origin/main').strip()
    start = lambda x: cut(re.split(r'(?<=[.:]) ', x.lstrip(' -0123456789.'))[0], SIZE['written'])
    out, body = ['The core of the skill, which every context read at its opening. As it stood when the span began, the first sentence of each rule, without the sections on the boot, the parts and the machine:'], git('show', first + ':' + path).split('---', 2)[2]
    body = body[body.index('## The standing goal'):]
    on = True
    for x in body.split('\n'):
        if x.startswith('#'):
            on = x.strip('# ') in SECTIONS
            out += ['*%s*' % x.strip('# ')] * on
        elif on and not (x.rstrip().endswith(':') and len(x) < 60) and not re.match(r' *- its ', x) and re.match(r' *(-|\d+\.) ', x):
            out.append('- ' + start(x))
    known, new = set(re.split(r'(?<=[.:]) |\n', body)), []
    last = git('rev-list', '-1', '--before=' + TO + 'Z', 'origin/main').strip()
    held = git('show', last + ':' + path)
    done = set()
    for h in reversed(git('log', '--first-parent', '--format=%H %cI', first + '..' + last, '--', path).split('\n')):
        if not h:
            continue
        h, at = h.split()
        text = git('show', h + ':' + path)
        text = text[text.index('## The standing goal'):]
        for x in re.split(r'(?<=[.:]) |\n', text):
            y = x.strip(' -')
            if x not in known and y not in done and len(y) > 75 and not y.endswith((':', ';')) and x in held:
                done.add(y)
                new.append((at, y))
    known = {k.strip(' -') for k in known}
    new = [(at, y) for at, y in new if y not in known]
    when = collections.OrderedDict()
    for at, y in new:
        when.setdefault(datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).strftime('%m-%d %H:%M'), []).append(y)
    out.append('*Sentences that came into it in the span and were still there at its end, by the time when main got them:*')
    for at, L in when.items():
        out.append('- %s: %s' % (at, ' | '.join(cut(y, SIZE['written']) for y in L)))
    return '\n'.join(out)


# ---- the contexts, the counts, the lists ----

BANDS = ((0, 300), (300, 400), (400, 500), (500, 600), (600, 10 ** 6))


def band(full):
    return next('%d-%dK' % b if b[1] < 10 ** 6 else 'over %dK' % b[0] for b in BANDS if b[0] * 1000 <= full < b[1] * 1000)


def ts_of(c, clock_):
    """The first moment after a context's opening at which the clock shows this."""
    day = c[0]['ts'][:10]
    return day + 'T' + clock_ + ':59.000Z' if clock_ >= c[0]['ts'][11:16] else W.lenses.iso(W.seconds(day + 'T' + clock_ + ':59.000Z') + 86400)


def faulted_records():
    return {n: next((bare(x[0]) for _, _, x in wrong(L) if x[0] and bare(x[0]) in WHERE), None) for n, L in enumerate(cases, 1)}


AT = faulted_records()


@functools.lru_cache(None)
def contexts():
    per = collections.Counter(WHERE[i][0][0]['id'] for i in AT.values() if i)
    texts = collections.Counter(c[0]['id'] for c in CONTEXTS for r in c if r['kind'] == 'coordinator' and FROM <= r['ts'] < TO)
    out = []
    for c in CONTEXTS:
        k = c[0]['id']
        if not texts[k]:
            continue
        fulls = [W.size(a) for a in c if a['kind'] == 'answer' and a['ts'] < TO]
        last = max((r['ts'] for r in c if r['ts'] < TO), default=c[0]['ts'])
        loads = []
        part, following = W.part_named(c)
        path = B.lenses.lens_file(os.path.join(W.BACKUP, 'workbench'), 'files', part.name)
        clock = {r['id']: r['ts'] for r in c if r['kind'] == 'call'}
        for x in B.lenses.lines(path)[1:] if os.path.exists(path) else W.files_until(c, last):
            x = dict(x, timestamp=x.get('timestamp') or clock.get(x['id'], c[0]['ts']))
            if x['timestamp'] > last:
                continue
            f = x.get('file') or ''
            m = re.search(r'skills/([\w-]+)/(?:references/)?([\w.-]+?)(?:\.md)?$', f)
            r = re.search(r'coordinator/(BOOT|PLAN|HELD|POSITIONS|FACTS|INDEX|review-queue)\.md$', f)
            name = (m[1] if m[2] == 'SKILL' else m[1] + '/' + m[2]) if m else r[1] if r else ''
            if name and (name.isupper() or name.split('/')[0] == 'coordinator' or name == 'review-queue') and not name.endswith('sources') and '.py' not in name and '.sh' not in name and name not in {n for n, _ in loads}:
                loads.append((name, stamp(x['timestamp'])[6:]))
        opened = {'coordinator', 'coordinator/record', 'coordinator/delegating', 'FACTS', 'POSITIONS', 'PLAN', 'BOOT', 'HELD'}
        late = next((t for n, t in loads if n == 'coordinator' and W.seconds(ts_of(c, t)) - W.seconds(c[0]['ts']) > 1200), None)
        lacks, loads = opened - {n for n, _ in loads}, [x for x in loads if x[0] not in opened]
        out.append('- %s, %s to %s, after %s; %dK to %dK; %d texts, %d faulted; %s%s' % (
            NUMBER[k], stamp(c[0]['ts']), stamp(last), c[0]['text'], min(fulls, default=0) // 1000, max(fulls, default=0) // 1000, texts[k], per[k], ', '.join('%s %s' % x for x in loads) or 'nothing more', ('; the usual only from %s on' % late if late else '') + ('; no reading found of ' + ', '.join(sorted(lacks)) if lacks and texts[k] else '')))
    return '\n'.join(out)


@functools.lru_cache(None)
def counts():
    out = []
    day = collections.Counter(ts(L[0])[5:10] for L in cases)
    messages = collections.Counter(t.ts[5:10] for t in M.text.values() if t.who == CURATOR and FROM <= t.ts < TO)
    out.append('- by day, cases (messages of the curator\'s): ' + ', '.join('%s %d (%d)' % (d, day[d], messages[d]) for d in sorted(messages)))
    out.append('- by who found it: ' + ', '.join('%s %d' % x for x in collections.Counter(map(found_by, cases)).most_common()))
    fulls = collections.Counter(band(state(i)[1]) for i in AT.values() if i)
    all_ = collections.Counter(band(state(r['id'])[1]) for c in CONTEXTS for r in c if r['kind'] == 'coordinator' and FROM <= r['ts'] < TO)
    out.append('- how full the context was at the faulted words, cases of all the coordinator\'s texts there: ' + ', '.join('%s %d of %d (%d in 100)' % (b, fulls[b], all_[b], 100 * fulls[b] / max(1, all_[b])) for b in [band(x[0] * 1000) for x in BANDS]))
    none = sum(1 for i in AT.values() if i and ' no call' in hand(i))
    final = [r for c in CONTEXTS for r in c if r['kind'] == 'coordinator' and r.get('final') and FROM <= r['ts'] < TO]
    out.append('- no tool call stood between what set the coordinator off and the faulted words or work: %d of %d cases whose place is known; the same for %d of its %d texts that end a turn' % (
        none, sum(1 for i in AT.values() if i), sum(' no call' in hand(r['id']) for r in final), len(final)))
    acts = collections.Counter(M.points[x[0]]['act'] + ('+finished' if I.DONE in M.points[x[0]]['more'] else '') if x[0] in M.points else {'coordinator': 'words in no point', 'work': 'work', 'before': 'named only in the marker\'s words'}.get(x[1], x[1]) for L in cases for _, _, x in wrong(L)[:1])
    out.append('- what the faulted words were: ' + ', '.join('%s %d' % x for x in acts.most_common()) + ', no place named %d' % sum(not wrong(L) for L in cases))
    out.append('- a fault that says an earlier one of the curator\'s again: %d cases' % sum(any(ts(r) < ts(p) and r not in L for p in L if who(p) == CURATOR for r in M.same(p)) for L in cases))
    return '\n'.join(out)


def alone():
    out = []
    for n, L in ALONE:
        i = AT[n]
        out.append(once('**%d** %s %s: %s%s' % (n, bare(L[0]['id']), stamp(ts(L[0])), ' / '.join(words(p, SIZE['alone']) for p in L[:2]), ' [wrong: %s, %s]' % (stamp(ROW[i][0]['ts']), hand(i, 0)) if i else '')))
    return out


def not_followed():
    out = []
    for p in IN:
        if who(p) == CURATOR and 'autoNegative' in p['more'] and p['id'] not in faults and not any(q['id'] in faults for _, q in M.came[p['id']]):
            out.append('- %s %s: %s' % (bare(p['id']), stamp(ts(p)), words(p, SIZE['list'])))
    return out


def asked_again():
    out = []
    for p in IN:
        if who(p) != CURATOR or p['id'] in faults or not p.get('restates'):
            continue
        for q in M.leads(p, 'restates')[:1]:
            if who(q) != CURATOR or bare(q['id']) == bare(p['id']) or q['act'] not in ('question', 'request', 'suggest', 'decide', 'inform', 'reject'):
                continue
            came = [r for link, r in M.came[q['id']] if link == 'to' and who(r) != CURATOR and ts(r) < ts(p)]
            if W.seconds(ts(p)) - W.seconds(ts(q)) < 120:         # sent right after another, before the coordinator could answer
                continue
            out.append((len(came), '- %s %s: %s; first %s %s: %s' % (bare(p['id']), stamp(ts(p)), words(p, 170), bare(q['id']), stamp(ts(q)), words(q, 170))))
    return [x for n, x in out if not n], sum(1 for n, _ in out if n)


HEAD = '''# The coordinator's mistakes, %(a)s to %(b)s UTC: what the talk holds

**The question.** Where did the coordinator go wrong in these nine days, what kinds of mistakes are they, how often does each kind come back, had it been told before or did a rule stand against it, and what went before each: what did it have in hand?

**Who is who.** The curator is the person in charge of the revival of the programming language Fortress. The coordinator is an AI session that talks to the curator, briefs workers (AI agents) and keeps the record. Both write here in their own words; the curator often dictates, so a word may be misheard.

**How this was made.** Models had marked every point of the talk: what it does, what it goes back to, how it is meant. A script cut these passages by those marks, and nobody chose them by reading. Words in quotation marks are the talk's own; [...] is a cut of the script's, and "model A" to "model D" stand for names of models. Everything else is the script's.
- A **case** has at least one of: the curator's no to something that the coordinator said or did, except a no that only declines an offer, a listed way or a question; words of the curator's that name a fault or say that they were misread; the coordinator's own admission. What is tied to one another is one case. Whether it was a mistake at all, whose, and of which kind, is for you to judge: a no can also be a change of mind, and the coordinator can admit too much. Two cases can be the same mistake, and one message can hold several cases.
- **How a case reads.** Its number, then **faulted**: the words or the work that were wrong, by the admission or by what the curator's words go back to, with the kind of point where it says something (an offer, a promise, an answer; "said to be finished"; "on somebody's word", such as a worker's), and "in reply to" the curator's words that it answered. "(marker's words)" stands where the place is known only by a few words. **CURATOR** and **ADMITTED**: the fault in words, with what the curator's plain question was where that led to the admission. **then**: one of the points that go back to it, the curator's own words first, then finished work and lasting rules. The small cases stand in one line, with | between their parts.
- **in hand**, or the brackets at the end of a small case: the context (K1 and so on, listed near the end), how full it was in thousands of tokens, how long it had been open, and the tool calls between the curator's message, or what else set the coordinator off, and these words, the last one named.
- Cases stand under topics in order of time. Between them stand the **RULE** lines of the same topic: what the curator had said, or the coordinator had bound itself to, that is to hold beyond the one time. So a rule that stands above a case had been told before it. The topics go by the matter and not by the kind of mistake, so the kinds run across them, and so do the rules of the first section, on how the two work together, and the rules as the skill had them, near the end.
- Counts of cases per topic stand in brackets. Counts of kinds are yours to make.
- An ID such as c2622ea3-8415 names a message, so that a case can be cited and looked up. Times are UTC; within a case the day stands only where it changes.

**What is not in here:** see the last section.
'''


def left_out():
    loose = [x for x in M.loose() if FROM <= M.text[x[0]].ts < TO]
    places = sum(max(0, len(wrong(L)) - SIZE['places']) for L in cases)
    lasting = [p for p in IN if 'standing' in p['more'] and p['id'] not in faults]
    return '''- For length: long passages are cut in the middle ([...]); of a case only %d faulted place%s and one later point stand here (%d further places are left out); of a message at most three of its points.
- `reject` that only declines an offer, a listed way or a question, without a named fault: %d of the curator's no's.
- `standing`, the lasting points: %d in all. Left out are those of topics without a case, apart from the first section; the curator's that came after the last case of their topic; and the coordinator's outside the first section.
- `restates`: what the curator said again after some answer had come.
- `offer` without a yes, `deferred`, promises that were never kept: nobody named them as faults, so they are no cases here, though some may be mistakes.
- Faults that nobody named have no mark at all: neither the curator found them nor the coordinator admitted them.
- What was told before %s: that talk was not read by the markers beyond a few days. The skill's text above stands for it, and that is the skill's core alone, without its parts and without the other skills, the decisions and the facts of the record.
- What the coordinator knew: the calls and the files are known, not what it made of them. The words of the workers' reports and briefs are not here.
- %d runs of six or more of the curator's words that no point holds; a fault can stand in one.''' % (
        SIZE['places'], 's' * (SIZE['places'] > 1), places, len(declined), len(lasting), stamp(FROM), len(loose))


def build():
    lists, (again, more) = not_followed(), asked_again()
    blocks = collections.OrderedDict()
    blocks['head'] = HEAD % dict(a=FROM.replace('T', ' '), b=TO.replace('T', ' '))
    blocks['counts'] = '## Counts by script, %d cases\n' % len(cases) + counts()
    blocks['cases'] = '# The cases, by topic (%d)\n' % (len(cases) - len(ALONE)) + by_topic()
    blocks['alone'] = '# Mistakes that the coordinator told without a word of the curator\'s before (%d)\nIts own words alone; in brackets when the wrong words or work were, and the state then.\n' % len(ALONE) + '\n'.join(alone())
    blocks['not followed'] = '# Where the curator could not follow, and no fault was named (%d)\nThe curator\'s words alone (`autoNegative`).\n' % len(lists) + '\n'.join(lists)
    blocks['said again'] = '# What the curator said or asked again, since nothing had come back to it (%d)\nBy the marks no point of the coordinator\'s went back to the first until the second was said. %d more had got some answer before they were said again, and are left out.\n' % (len(again), more) + '\n'.join(again)
    blocks['written rules'] = '# The rules as the coordinator\'s skill had them\n' + written()
    blocks['contexts'] = '# The contexts\nA context opens after a compaction or a clear; what came before is then known only by a summary and by the files that are read. Each line: its time, how full it was in tokens, the coordinator\'s texts in it, how many cases have their faulted words or work there, and what of the coordinator\'s skill and the record it read, whole or in part, beside the usual (at the opening: the skill\'s core, its parts on the record and on delegating; parts of FACTS, POSITIONS and PLAN; the boot note; the held list), with the time of the first reading.\n' + contexts()
    blocks['left out'] = '# What is not in here\n' + left_out()
    return blocks


for step in (dict(), dict(wrong=260, admit=290, then=120, rule=170, short=100, short_fault=240, list=120, written=150, alone=180), dict(wrong=230, curator=380, admit=250, then=110, rule=160, asked=80, short_fault=210, calls=2, written=130, alone=160),
             dict(wrong=210, curator=350, admit=230, then=100, rule=150, asked=70, short_fault=190, list=100, written=120, alone=140), dict(wrong=200, curator=330, admit=215, then=95, rule=140, calls=1, places=1, list=80, short=90, short_fault=180, written=110, alone=130),
             dict(wrong=185, curator=310, admit=200, then=90, short_fault=170, short=85, asked=60), dict(wrong=175, curator=300, admit=190, short_fault=160), dict(wrong=165, curator=280, admit=180, short=80, short_fault=150, rule=130, alone=120)):
    SIZE.update(step)
    blocks = build()
    text = '\n\n'.join(blocks.values()) + '\n'
    if '--sizes' in sys.argv:
        print(len(text), SIZE, {k: len(v) for k, v in blocks.items()})
    if len(text) <= LENGTH:
        break
with open(HERE + '/context.md', 'w') as f:
    f.write(text)
print('%d characters, %d cases' % (len(text), len(cases)), collections.Counter(map(strength, cases)), collections.Counter(map(len, cases)).most_common(12))
