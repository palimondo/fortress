#!/usr/bin/env python3
"""agreements.py: cuts, from the marked talk of nine days, each thing that the curator and the coordinator agreed on and that went
wrong later, for a reader who judges at which step it was lost. By marks, ties, topics, times and the lenses alone.

  agreements.py > context.md        --length N in characters (250000)      --why: the links with their scores, for a look

An agreement: the curator's accept or alloPositive that leads to an offer, a suggestion, a plan or a meaning said back; or the
curator's request, suggest, decide or standing rule that the coordinator took on (promise, accept, autoPositive, decide, finished work
lead to it). A departure: the curator's reject, negative or alloNegative; a wish of theirs that they had to say again ten minutes or
more later (restates); an admission of the coordinator's (retract) that no fault of the curator's had set off.
A departure belongs to an agreement by a score: a tie of one, two or three steps, the same narrow topic, the same episode, rare
words in common. Pairs under BAR are left out; of several the strongest counts. A case is an agreement with
all that was held against it; agreements on one narrow topic within an hour are one case.
"""
import collections
import functools
import json
import math
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path.insert(0, os.environ.get('ANNOTATE') or '/home/user/fortress/.claude/skills/coordinator/scripts/annotate')
import blocks as B          # noqa: E402
import marks as Q           # noqa: E402
from marker import sentence  # noqa: E402

W = B.W
TAG = 'talk+extras-talk.small+claims-talk.small+again-talk.middle+topics-talk.large'
A0, Z0 = '2026-12-15T23:02', '2026-12-24T15:25'
BAR = 9
LENGTH = int(sys.argv[sys.argv.index('--length') + 1]) if '--length' in sys.argv else 250000
M = Q.Marks(TAG)
P = [p for p in M.points.values() if A0 <= M.ts(p) < Z0]
PID = {p['id'] for p in P}
ORDER = {p['id']: n for n, p in enumerate(P)}
cur = lambda p: M.who(p['id']) == 'curator'
has = lambda p, *k: bool({p['act'], *p['more']} & set(k))
topic = lambda p: tuple(p.get('topic', ()))
said = lambda p: ' '.join([M.words(p), p.get('says', ''), p['subject']])
msg = lambda p: B.bare(p['id'])
DONE = 'executionPositive'

# ---- rare words ----
DF = collections.Counter(w for p in P for w in {w for w, _, _ in B.words_of(said(p))})
idf = lambda w: math.log(len(P) / DF[w]) if DF.get(w) else 6.0
@functools.lru_cache(None)
def bag(text):
    return {w for w, _, _ in B.words_of(text) if len(w) > 3 and DF.get(w, 9) > 1 and idf(w) > 3.4 and w not in ('curator', 'coordinator')}
over = lambda a, b: sum(idf(w) for w in a & b)


def up(p, his):
    """What leads to a point, of the one or of the other speaker."""
    return [q for link, q in M.came[p['id']] if link == 'to' and cur(q) == his and q['id'] in PID]


# ---- the work: workers with briefs and reports, commits ----
def of_a_copy(name):
    """What a copy of the coordinator was told: its transcript opens with the call that made it, which workbench.py --brief passes over."""
    for files in W.transcripts_of(name).values():
        for line in open(files[0]):
            r = json.loads(line)
            for b in (r.get('message') or {}).get('content') or [] if r.get('type') == 'assistant' else ():
                if isinstance(b, dict) and b.get('name') == 'Agent':
                    if (b['input'].get('description') or '') == FORKS.get(name):
                        return b['input'].get('prompt') or ''
    return ''


def told():
    """{agentId: [brief, report]}, kept beside this script, since the transcripts are long."""
    path, held = HERE + '/briefs.json', {}
    if os.path.exists(path):
        held = json.load(open(path))
    new = False
    for w in WORKERS:
        a = w.get('agentId')
        if a and a not in held:
            try:
                held[a] = next(([re.sub(r'^\[Workflow harness.*?(?=\n  )', '', b, flags=re.S), r] for _, b, r in W.brief_and_report(a)), ['', ''])
                if a in FORKS and not held[a][0]:
                    held[a][0] = of_a_copy(a)
            except (SystemExit, Exception):
                held[a] = ['', '']
            new = True
    if new:
        json.dump(held, open(path, 'w'))
    return held


WORKERS = [w for w in W.workers(A0, Z0) if w['start'] >= A0]
FORKS = {w['agentId']: w.get('description') or '' for w in WORKERS if w.get('agentType') == 'fork' and w.get('agentId')}
TOLD = told()
RUN = re.compile(r'[^\W_]+')
@functools.lru_cache(None)
def grams(text, n=6):
    w = [x.group().lower() for x in RUN.finditer(text)]
    return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}
for w in WORKERS:
    w['at'] = w['start']            # the lens takes a worker's start from its first record, which can be older than its launch
CALLS = {}          # id of the call that launched -> workers
for w in WORKERS:
    CALLS.setdefault(w.get('id'), []).append(w)
TURN, FULL, OPENED = collections.defaultdict(list), {}, []        # what was launched after a message of the curator's; how full the context was
for c in W.load(A0, Z0):
    OPENED.append((c[0]['ts'], c[0].get('text') or ''))
    now = None
    for r, s in W.states(c):
        if r['kind'] in ('curator', 'coordinator'):
            FULL[B.bare(r['id'])] = s['full']
        if r['kind'] == 'curator':
            now = B.bare(r['id'])
        elif r['kind'] == 'call' and r['tool'] in ('Agent', 'Task', 'Workflow') and now:
            for w in CALLS.get(r['id'], []):
                w['at'] = max(r['ts'], w['start'])
                TURN[now].append(w)
NAMES = collections.defaultdict(list)
for block in subprocess.run(['git', '-C', '/home/user/fortress', 'log', 'origin/main', '--since=2026-12-15', '--name-only', '--format=%x00%h'], capture_output=True, text=True).stdout.split('\0'):
    L = [x for x in block.split('\n') if x]
    if L:
        NAMES[L[0]] = L[1:]
COMMITS = [(h, t, x, bag(x[:400])) for h, t, x in Q.commits() if A0 <= t < Z0]

# ---- agreements and departures ----
TAKES = ('promise', 'accept', 'autoPositive', DONE, 'decide')
AG = {}
for p in P:
    if not cur(p):
        continue
    basis = [q for q in M.leads(p) if not cur(q) and q['id'] in PID]
    took = [q for q in up(p, False) if has(q, *TAKES)]
    if has(p, 'accept', 'alloPositive') and any(has(q, 'offer', 'suggest', 'decide', 'promise', 'autoPositive', 'question') for q in basis):
        AG[p['id']] = dict(p=p, kind='yes', basis=basis, took=took)
    elif has(p, 'request', 'suggest', 'decide', 'standing', 'accept') and p['act'] not in ('question', 'reject', 'retract') and took:
        AG[p['id']] = dict(p=p, kind='wish', basis=[], took=took)
member = collections.defaultdict(set)
for k, a in AG.items():
    a['later'] = [r for q in a['took'] for r in up(q, False) if has(r, 'promise', DONE, 'decide', 'retract')]
    for q in [a['p'], *a['basis'], *a['took'], *a['later']]:
        member[q['id']].add(k)
    a['bag'] = bag(' '.join(map(said, [a['p'], *a['basis']])))
    a['grams'] = grams(M.words(a['p']))
    a['work'] = list({w['agentId']: w for w in TURN[msg(a['p'])] if w.get('agentId')}.values())
fault = lambda p: cur(p) and has(p, 'reject', 'negative', 'alloNegative')
hours = lambda p, q: (W.seconds(M.ts(q)) - W.seconds(M.ts(p))) / 3600
DE = []
for p in P:
    if fault(p):
        DE.append((p, 'fault'))
    elif cur(p) and any(q['id'] in AG and hours(q, p) > .15 for q in M.leads(p, 'restates')):
        DE.append((p, 'said again'))
    elif not cur(p) and p['act'] == 'retract' and not any(fault(q) for q in M.leads(p)):
        DE.append((p, 'admitted'))


def ties(d):
    """{agreement: the steps from a departure back to it}, three at most."""
    seen, front, out = {d['id']}, [d], {}
    for n in (1, 2, 3):
        after = []
        for q in (q for p in front for link in ('retracts', 'restates', 'replaces', 'to') for q in M.leads(p, link)):
            if q['id'] not in seen:
                seen.add(q['id'])
                after.append(q)
                for k in member.get(q['id'], ()):
                    out.setdefault(k, n)
        front = after
    return out


by_topic = collections.defaultdict(list)
for k, a in AG.items():
    by_topic[topic(a['p'])].append(k)


def links(d):
    tie, out = ties(d), []
    mine = bag(' '.join(map(said, [d] + [q for link in ('retracts', 'to') for q in M.leads(d, link)])))
    for k in {*tie, *by_topic[topic(d)]}:
        a = AG[k]
        p = a['p']
        if M.ts(p) >= M.ts(d) or msg(p) == msg(d) or len(B.words_of(M.words(p))) < 3 and not a['basis']:
            continue
        before = [q for q in a['took'] if M.ts(q) < M.ts(d) and msg(q) != msg(d)]
        if a['kind'] == 'wish' and not before:
            continue
        acted = bool(a['work']) or any(has(q, DONE, 'decide') and M.ts(q) < M.ts(d) for q in a['took'] + a['later'])
        s = {1: 9, 2: 7, 3: 3}.get(tie.get(k), 0) + 3 * (topic(p) == topic(d)) + 2 * (p.get('episode') == d.get('episode')) + min(6, over(mine, a['bag']) / 3)
        built = hours(p, d) > 2 or acted and hours(p, d) > .25 or any(w['at'] < M.ts(d) for w in a['work']) and hours(p, d) > .25
        s += has(p, 'standing') + (a['kind'] == 'yes') + acted + 2 * built - 3 * (hours(p, d) < .1 and not acted)
        out.append((round(s, 1), M.ts(p), k, tie.get(k), built))
    return sorted(out, reverse=True)


PAIRS, HOLDS = [], collections.defaultdict(list)          # HOLDS: {departure: [(agreement, steps of the tie, whether work lay between)]}
for d, how in DE:
    L = [x for x in links(d) if x[0] >= BAR]
    for x in L[:1]:                 # the strongest alone: so a departure stands in one case
        if x:
            PAIRS.append((x[0], d, how, x[2]))
            HOLDS[d['id']].append((x[2], x[3], x[4]))

# ---- cases ----
root = {}
def find(x):
    while root.setdefault(x, x) != x:
        x = root[x]
    return x
def seconds(i):
    return W.seconds(M.text[i].ts)
HELD = sorted({msg(AG[k]['p']): topic(AG[k]['p']) for _, _, _, k in PAIRS}.items(), key=lambda x: seconds(x[0]))
for n, (i, t) in enumerate(HELD):           # agreements on one narrow topic within an hour are one, and so are a rule and its repetition
    for j, u in HELD[n + 1:]:
        if t == u and seconds(j) - seconds(i) < 3600:
            root[find(j)] = find(i)
for s, d, how, k in PAIRS:
    for q in M.leads(d, 'restates'):
        if msg(d) in dict(HELD) and msg(q) in dict(HELD):
            root[find(msg(d))] = find(msg(q))
CASES = collections.defaultdict(lambda: dict(A={}, D={}, score=0))
for s, d, how, k in PAIRS:
    c = CASES[find(msg(AG[k]['p']))]
    c['A'][k] = AG[k]
    c['D'][d['id']] = (d, how)
    c['score'] = max(c['score'], s)
    c['built'] = c.get('built') or any(x[2] for x in HOLDS[d['id']] if x[0] == k)
kept = {i for c in CASES.values() for i in c['D']}

# ---- printing ----
def cut(text, n):
    text = ' '.join(text.split())
    if len(text) <= n:
        return text
    a, b = text[:n * 2 // 3].rsplit(' ', 1)[0], text[-n // 3:].split(' ', 1)[-1]
    return a + ' [...] ' + b


def when(ts):
    return '%d Dec %s' % (int(ts[8:10]), ts[11:16])


def words(i, L, n, whole=0):
    """The words of points of one text, in whole sentences; of a short message of the curator's, all of it."""
    text = M.text[i].text
    if whole and len(text) <= whole:
        return ' '.join(text.split())
    runs = []
    for a, b in sorted(sentence(text, p['at']) for p in L):
        if runs and a - runs[-1][1] < 60:
            runs[-1][1] = max(b, runs[-1][1])
        else:
            runs.append([a, b])
    return cut(' [...] '.join(' '.join(text[a:b].split()) for a, b in runs), n)


def sentences(text):
    return [x.strip() for x in re.split(r'(?<=[.?!:])["*)”]*\s+|\n+', text) if len(x.split()) > 3]


def nearest(text, about, n, most, least):
    """The sentences of a brief or a report that share the most rare words with a passage, in their own order."""
    S = sentences(text)
    best = sorted(((over(bag(x), about) / (1 + len(x) / 600), -j) for j, x in enumerate(S)), reverse=True)[:most]
    return ' [...] '.join(cut(S[-j], n) for v, j in sorted(best, key=lambda x: -x[1]) if v >= least)


HOW = dict(request='wants', suggest='suggests', accept='says yes', reject='rejects', question='asks', inform='says', answer='answers', decide='decides', promise='promises', offer='offers', retract='takes back')
def label(L):
    out = []
    for p in L:
        x = HOW[p['act']]
        if DONE in p['more']:
            x = 'reports it done'
        out += [x] + [y for k, y in (('autoPositive', 'says the meaning back'), ('alloPositive', '"you got me right"'), ('alloNegative', '"you misread me"'), ('negative', 'finds a fault'), ('standing', 'to hold from then on'), ('deferred', 'puts off'), ('conditional', 'on a condition'), ('uncertain', 'unsure')) if k in p['more']]
    return ', '.join(dict.fromkeys(out))


def case(c, n, tight):
    """One case as text: its passages in order of time, what was launched and committed between them, and the cuts of the context."""
    ev = collections.defaultdict(dict)          # message -> {point id: point}
    role = collections.defaultdict(set)
    def put(p, r):
        ev[msg(p)][p['id']] = p
        role[msg(p)].add(r)
    A, D = sorted(c['A'].values(), key=lambda a: M.ts(a['p'])), sorted((x for x in c['D'].values()), key=lambda x: M.ts(x[0]))
    first, last = A[0]['p'], D[-1][0]
    for a in A:
        put(a['p'], 'AGREED')
        for q in a['basis']:
            put(q, 'PUT FORWARD')
        for q in a['took'][:4]:
            put(q, 'TAKEN ON')
        for q in [q for q in a['later'] if M.ts(q) < M.ts(last)][:2 if tight else 4]:
            put(q, 'CARRIED ON')
    about = set().union(*(a['bag'] for a in A))
    for d, how in D:
        put(d, {'fault': 'DEPARTED', 'said again': 'SAID AGAIN', 'admitted': 'ADMITTED'}[how])
        for link in ('retracts', 'restates', 'to'):
            for q in M.leads(d, link)[:2]:
                if q['id'] in PID:
                    put(q, 'BEFORE IT')
        after = [q for q in up(d, not cur(d) and False)][:3]
        for q in after:
            put(q, 'REPLY')
            for r in [r for r in up(q, True)][:1 if tight else 2]:
                put(r, 'NEXT WORD')
    # what the coordinator said on the same narrow topic in between and that settles or finishes something
    T = {topic(d) for d, _ in D} & {topic(a['p']) for a in A}
    between = [q for q in P if not cur(q) and topic(q) in T and M.ts(first) < M.ts(q) < M.ts(last) and has(q, 'decide', DONE, 'deferred') and q['id'] not in ev[msg(q)]] if T else []
    for i in [i for i in ev if not ev[i]]:
        del ev[i]
    for q in sorted(between, key=lambda q: -over(bag(said(q)), about))[:1 if tight else 3]:
        if over(bag(said(q)), about) >= 8:
            put(q, 'IN BETWEEN')
    lines = []
    for i, L in ev.items():
        L = sorted(L.values(), key=lambda p: p['at'])
        R = role[i]
        main = [x for x in ('AGREED', 'DEPARTED', 'SAID AGAIN', 'ADMITTED', 'PUT FORWARD', 'TAKEN ON', 'CARRIED ON', 'IN BETWEEN', 'BEFORE IT', 'REPLY', 'NEXT WORD') if x in R][:2]
        t = M.text[i]
        his = t.who == 'curator'
        full = FULL.get(i)
        out = ['%s | %s | %s %s | %s%s' % (when(t.ts), ' + '.join(main), t.who, i[:8], label(L), ' | context %dK' % (full // 1000) if full and ({'AGREED', 'DEPARTED', 'ADMITTED', 'SAID AGAIN'} & R) else ''),
               '"%s"' % words(i, L, (900 if his else 600) if not tight else (600 if his else 360), 700 if his and not tight else 420 if his else 0)]
        for p in L:
            for k, n_, built in HOLDS.get(p['id'], ()) if {'DEPARTED', 'SAID AGAIN', 'ADMITTED'} & R else ():
                if k in c['A']:
                    out.append('   held against what was agreed %s (%s): %s' % (when(M.ts(AG[k]['p'])), msg(AG[k]['p'])[:8], 'a tie of %d step%s' % (n_, 's' * (n_ > 1)) if n_ else 'by topic and words, no tie'))
        for p in L:         # what it answers, if that stands nowhere in the case
            if {'AGREED', 'DEPARTED', 'SAID AGAIN', 'ADMITTED'} & R:
                for x in p.get('to', ())[:1]:
                    if x.get('id') and B.bare(x['id']) not in ev and B.bare(x['id']) in M.text:
                        out.append('   goes back to: ' + re.sub(r'^([0-9a-f]{8})\S*:', r'\1:', M.place(p, x, 260)))
        lines.append((t.ts, '\n'.join(dict.fromkeys(out))))
    # workers
    seen, W_ = set(), []
    for w in WORKERS:
        a_ = w.get('agentId')
        if not a_ or not M.ts(first) <= w['at'] < M.ts(last):
            continue
        brief, report = TOLD.get(a_, ['', ''])
        b = brief[:60000]
        best = None
        for a in A:
            if w['at'] < M.ts(a['p']):
                continue
            launched = any(w['agentId'] == x['agentId'] for x in a['work'])
            share = bag(b) & a['bag']
            v = over(share, a['bag'])
            quote = a['grams'] & grams(b)
            ok = v >= 8 and (launched and len(share) >= .3 * len(a['bag']) or quote or w['agentId'] in FORKS and launched) or v >= 30 and len(share) >= .7 * len(a['bag']) and len(b) < 12000
            if ok and (best is None or (bool(quote), launched, v) > best[0]):
                best = ((bool(quote), launched, v), a, share)
        if best:
            W_.append((best, w, brief, report))
    W_.sort(key=lambda x: x[0][0], reverse=True)
    runs = set()
    for (rank, a, share), w, brief, report in W_:
        key = w.get('runId') or w['agentId']
        if key in runs or len(runs) >= (2 if tight else 3):
            continue
        runs.add(key)
        dbag = set().union(*(bag(said(d)) for d, _ in D))
        told_ = nearest(brief, a['bag'], 330 if tight else 420, 2, 5)
        back = nearest(report, dbag | a['bag'], 300, 1 if tight else 2, 7)
        out = '%s | WORKER %s, "%s"%s | launched %s; its brief %s, and holds %d of the %d rare words of the agreement of %s' % (
            when(w['at']), w['agentId'][:9], w.get('description') or '', ' of run ' + w['runId'] if w.get('runId') else '', 'in the turn of the agreement' if rank[1] else 'later',
            'quotes the curator there' if rank[0] else "does not quote the curator's words", len(share), len(a['bag']), when(M.ts(a['p'])))
        if w['agentId'] in FORKS:
            out = out.split('; its brief')[0].replace('WORKER', 'COPY of the coordinator') + '; it has the whole talk of the context in hand, beside this brief'
        if told_:
            out += '\n   told: "%s"' % told_
        if back:
            out += '\n   gave back: "%s"' % back
        lines.append((w['at'], out))
    # commits
    near = sorted(((over(b, about), h, t, x) for h, t, x, b in COMMITS if M.ts(first) < t < M.ts(last)), reverse=True)[:1 if tight else 2]
    for v, h, t, x in near:
        if v >= 15:
            files = [re.sub(r'^explorations/(coordinator/)?', '', f) for f in NAMES.get(h, ())]
            lines.append((t, '%s | COMMIT %s | %s | %s' % (when(t), h, cut(x.split('\n')[0], 160), ', '.join(files[:4]) + (' and %d more' % (len(files) - 4) if len(files) > 4 else ''))))
    lines.sort()
    lines = [(t, x.replace('**', '')) for t, x in lines]
    # the cuts of the context between two passages
    out = []
    cuts = [(t, x) for t, x in OPENED if lines[0][0] < t < lines[-1][0]]
    for j, (t, text) in enumerate(lines):
        if j:
            here = [x for x in cuts if lines[j - 1][0] < x[0] <= t]
            if here:
                out.append('-- the context was cut here, at %s --' % when(here[0][0]) if len(here) == 1 else '-- the context was cut here %d times, from %s to %s --' % (len(here), when(here[0][0]), when(here[-1][0])))
        out.append(text)
    names = collections.Counter(topic(p)[1] for p in [a['p'] for a in A] + [d for d, _ in D] if topic(p))
    title = '; '.join(x for x, _ in names.most_common(2))
    kinds = collections.Counter(how for _, how in D)
    span = hours(first, last)
    count = lambda x, one, many: ['%d %s' % (kinds[x], one if kinds[x] == 1 else many)] if kinds[x] else []
    headline = '## %%d. %s\n%s to %s: %d agreed; then %s. %s from the first to the last, the context was %s in between' % (
        title, when(M.ts(first)), when(M.ts(last)), len({msg(a['p']) for a in A}), ', '.join(count('fault', 'fault', 'faults') + count('admitted', 'admission', 'admissions') + count('said again', 'wish said again', 'wishes said again')),
        '%d minutes' % (span * 60) if span < 2 else '%d hours' % span, 'cut once' if len(cuts) == 1 else 'cut %d times' % len(cuts) if cuts else 'never cut')
    return headline + '\n\n' + '\n'.join(out)


def one_line(k):
    a = AG[k]
    p = a['p']
    q = (a['basis'] or a['took'])[0]
    return '- %s %s, %s: "%s" / %s "%s"' % (when(M.ts(p)), msg(p)[:8], 'yes' if a['kind'] == 'yes' else 'wish', cut(M.words(p), 130), 'to the offer' if a['basis'] else 'taken on:', cut(M.words(q), 130))


def share(L, f):
    L = [f(x) for x in L]
    return '%d of %d (%d%%)' % (sum(L), len(L), round(100 * sum(L) / max(1, len(L))))


def median(L):
    L = sorted(x for x in L if x)
    return '%dK' % (L[len(L) // 2] // 1000) if L else '-'


HEAD = """# What was agreed and what became of it: the talk of the curator and the coordinator, %s to %s December

The question: the curator says "you are giving me perfectly aligned answers in the chat" and then "it falls completely apart". Take each thing that the two agreed on in these nine days and that was then built, planned or briefed. Where did the result depart from what was agreed, at which step was it lost (the brief, the plan, the worker, a compaction), and what do these cases share?

This page was cut by a script, agreements.py beside it, out of the talk, the workers' briefs and reports and the commits. Nobody chose the passages by reading, and no sentence in quotation marks was changed; "[...]" is a gap. The curator dictates, so some of the curator's words are misheard.

## How to read it

The curator directs the revival of the programming language Fortress. The coordinator is an AI session that talks with them, briefs workers (other AI sessions) and lands their work. When its context is full, it is cut (a compaction or a clear) and goes on from a summary and its files.

A case holds one agreement or several that hang together, and what later was found not to fit, in order of time (UTC). The word after the time says why it stands there:

- PUT FORWARD: the coordinator's offer or plan that the curator said yes to. AGREED: the curator's yes, or a wish or rule of theirs that the coordinator took on. TAKEN ON: the words with which it did. CARRIED ON, IN BETWEEN: what it then promised, settled or called done on the matter.
- WORKER: a session launched after the agreement, whose brief shares its words. The script says whether the brief holds six words in a row of the curator's, and how many of the agreement's rare words. "Told" and "gave back" are the sentences nearest to the agreement and to the fault, not the whole. COPY: a clone of the coordinator that has the whole talk in hand. COMMIT: the commit nearest in words, with its files.
- DEPARTED: the curator refuses something, finds a fault or says that they were misread. SAID AGAIN: they had to repeat a wish. ADMITTED: the coordinator takes something back that no fault of the curator's had called for just then. BEFORE IT: what that goes back to. REPLY, NEXT WORD: what followed.
- "Held against": the agreement that the script put a departure to. "A tie of 1 step" means that a reader of the talk had linked the two; three steps are a thin link. "By topic and words" is only a likeness: judge for yourself whether the two belong together. Some won't.
- "Context 410K" is how full the coordinator's context was, in tokens, of a million at most. A line with dashes marks each cut of the context.

The eight digits after a name are the ID of the message.

"""

if __name__ == '__main__':
    if '--why' in sys.argv:
        for s, d, how, k in sorted(PAIRS, key=lambda x: x[0]):
            print(s, how, topic(d)[1:], '\n  D', cut(M.words(d), 160), '\n  A', AG[k]['kind'], cut(M.words(AG[k]['p']), 160))
        sys.exit()
    every = sorted(CASES.values(), key=lambda c: -c['score'])
    C, talk = [c for c in every if c['built']], [c for c in every if not c['built']]
    inside = {k for c in C for k in c['A']}
    worked = lambda a: bool(a['work']) or any(has(q, DONE, 'decide') for q in a['took'] + a['later'])
    real = lambda a: len(B.words_of(M.words(a['p']))) > 2 or a['basis']
    quiet = [k for k, a in AG.items() if k not in {k for c in every for k in c['A']} and worked(a) and real(a)]
    quiet.sort(key=lambda k: (-(AG[k]['kind'] == 'yes'), -has(AG[k]['p'], 'standing'), -bool(AG[k]['work']), M.ts(AG[k]['p'])))
    quoted = lambda a: any(a['grams'] & grams(TOLD.get(w['agentId'], [''])[0][:60000]) for w in a['work'])
    briefed = lambda L: [AG[k] for k in L if [w for w in AG[k]['work'] if w['agentId'] not in FORKS] and AG[k]['grams']]
    full = lambda L: median(FULL.get(msg(AG[k]['p'])) for k in L)
    found = [d for d, _ in DE]
    lost = [d for d in found if d['id'] not in {i for c in every for i in c['D']}]
    head = HEAD % (int(A0[8:10]), int(Z0[8:10]))
    numbers = """## The numbers behind the cut

- %d things were agreed: %d times a yes of the curator's, %d wishes or rules that the coordinator took on. %d faults, %d admissions and %d wishes said again were marked in the same days.
- The script put %d of these %d to an agreement. Where work, a decision or two hours lay between, the case stands below: %d cases with %d agreements. %d more, where the fault came at once, have a line each at the end.
- %d faults and admissions were put to no agreement: nothing agreed on the same matter was near enough in ties and words. They are left out. Most of them are about: %s.
- %d agreements were followed by work, and no departure was put to them. The end of the page lists %s of them, to hold the cases against. That nobody found a fault doesn't prove that there is none.
- The curator's words held in the brief of a worker launched in the same turn: %s of the agreements in the cases, %s of those without a departure.
- The median of the context at the moment of agreeing: %s in the cases, %s without a departure. Meant to hold from then on: %s in the cases, %s without.

"""
    def page(loose, shown, listed):
        out = [case(c, 0, j >= loose) for j, c in enumerate(C[:shown])]
        order = sorted(range(len(out)), key=lambda j: min(M.ts(a['p']) for a in C[j]['A'].values()))
        body = '\n\n'.join(out[j].replace('%d', str(n), 1) for n, j in enumerate(order, 1))
        cut_ = C[shown:]
        mild = lambda less: '\n'.join('- %s: agreed %s "%s" / %s "%s"' % (topic(d)[1] if topic(d) else '', msg(a['p'])[:8], cut(M.words(a['p']), 110), msg(d)[:8], cut(M.words(d), 130))
                         for c in sorted(less, key=lambda c: min(M.ts(a['p']) for a in c['A'].values())) for d, _ in [min(c['D'].values(), key=lambda x: M.ts(x[0]))] for a in [AG[HOLDS[d['id']][0][0]]])
        yeses, rules = [k for k in quiet if AG[k]['kind'] == 'yes'], [k for k in quiet if AG[k]['kind'] != 'yes' and has(AG[k]['p'], 'standing')]
        few = yeses[:listed // 2] + rules[:listed - listed // 2]
        n = numbers % (len(AG), sum(a['kind'] == 'yes' for a in AG.values()), sum(a['kind'] == 'wish' for a in AG.values()), sum(h == 'fault' for _, h in DE), sum(h == 'admitted' for _, h in DE), sum(h == 'said again' for _, h in DE),
                       len(found) - len(lost), len(found), len(C), len(inside), len(talk), len(lost), ', '.join(t for t, _ in collections.Counter(topic(d)[1] for d in lost if topic(d)).most_common(8)), len(quiet), len(few), share(briefed(inside), quoted), share(briefed(quiet), quoted), full(inside), full(quiet), share(inside, lambda k: has(AG[k]['p'], 'standing')), share(quiet, lambda k: has(AG[k]['p'], 'standing')))
        return head + n + '# The cases\n\n' + body + ('\n\n# Cases left out for the length of the page, the loosest links first to go: the agreement and the first fault\n\n' + mild(cut_) if cut_ else '') + '\n\n# Cases in which the fault came at once, before any work: the agreement and the first fault\n\n' + mild(talk) + '\n\n# Agreements that were followed by work and that no departure was put to\n\nHalf of them are yeses, the earliest first, half are rules that were to hold from then on.\n\n' + '\n'.join(map(one_line, sorted(few, key=lambda k: M.ts(AG[k]['p'])))) + '\n'
    loose, shown, listed = len(C), len(C), 90
    text = page(loose, shown, listed)
    while len(text) > LENGTH and loose > len(C) // 3:        # first the weaker cases get shorter, then the last list, then the weakest cases go
        loose -= 3
        text = page(loose, shown, listed)
    while len(text) > LENGTH and listed > 40:
        listed -= 10
        text = page(loose, shown, listed)
    while len(text) > LENGTH:
        shown -= 1
        text = page(loose, shown, listed)
    print(text, end='')
    print(json.dumps(dict(length=len(text), cases=len(C), loose=loose, shown=shown, listed=listed, talk=len(talk), quiet=len(quiet), lost=len(lost), lost_topics=collections.Counter(topic(d)[1] for d in lost if topic(d)).most_common(12))), file=sys.stderr)
