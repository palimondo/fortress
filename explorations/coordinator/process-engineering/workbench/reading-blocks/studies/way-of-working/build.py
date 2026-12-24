#!/usr/bin/env python3
"""build.py: cuts the context for the study "how the curator works" out of the marked conversation, by marks alone.

  build.py [--length 250000] [--out context.md] [--rank]      --rank prints the matters with their numbers, and which are taken

1. Matters. Episodes are joined to one matter where the ties between them (to, restates, replaces, retracts) weigh 6 or more: a tie of
   the curator's counts 3, one of the coordinator's 1. So a design that went on over hours or days is one stretch.
2. Which are design or troubleshooting. Per matter, the curator's messages that hold a designing mark (suggest, decide, standing,
   autoPositive) or a troubleshooting one (reject, negative, alloNegative, a question for a cause), and the coordinator's retract. The mark for
   what a question is after has not been made, so words for a cause stand in for it (WHY).
3. The matters go in by turns over the wide topics, the ones with most such messages first, as long as they fit; then in order of time.
4. All other matters are one line each. Counts over all episodes stand before them.
"""
import collections, json, os, re, sys
R = os.environ.get('ANNOTATE') or '/home/user/fortress/.claude/skills/coordinator/scripts/annotate'
sys.path.insert(0, R)
sys.dont_write_bytecode = True
import blocks as B          # noqa: E402
import marks as Q           # noqa: E402
W, C = B.W, collections.Counter
HERE = os.path.dirname(os.path.abspath(__file__))
MOST = 16             # messages of the curator's in one matter; a longer one falls apart at its weaker ties
LENS = 'talk+extras-talk.small+claims-talk.small+again-talk.middle+topics-talk.large'
FROM, END = '2026-12-15T23:02', '2026-12-24T15:24'
WHY = re.compile(r"\bwhy\b|\bhow come\b|\bwhat(?:'s| is| are| was| were|'re| did| has)?\b[^.?!]{0,40}\b(?:caus|reason|wrong|happen|prevent|mak(?:es|ing))|\bhow (?:did|can|could|do) (?:it|they|that|this|we|you)\b[^.?!]{0,30}\b(?:happen|drift|miss|end up|get there)|\bmotivation\b|\broot cause\b", re.I)
KEY = re.compile(r'Understudy|script that builds contexts for the study|study trial on known cases')            # talk about this very study
DESIGN, FAULT = {'suggest', 'decide', 'standing', 'autoPositive'}, {'reject', 'negative', 'alloNegative'}
SAY = dict(autoNegative='not understood', autoPositive='says back what they understood', alloPositive='"you understood"', alloNegative='"you misunderstood"', feedbackElicitation='asks whether understood', executionPositive='finished', negative='finds fault', standing='to hold from now on', deferred='put off', conditional='on a condition', uncertain='unsure', retract='admits a fault', inform='tells', suggest='suggests', request='wants done', question='asks', reject='says no', accept='says yes', decide='settles', offer='offers', promise='takes on', answer='answers')

ids = set('9090a440-648d 6359723c-6400 27561e72-11c7 6dca5e7f-acee 12bcb268-300d 86e5b6fa-5b32 5692e81d-f40e 5c2115d6-e650 7c04c386-d766 b1f397f9-1f8a 300fdeb0-b623 a2704bfd-2109 eec9065b-2c97 622de34d-9b5e edf40bc0-2925 3e89c5fa-9af9 0bd9ea2d-ca80 98a3548e-69fb 687938c3-cb40 70f2904e-56d6 55ea0639-459b a6f443ae-69db 8aca910d-8636 67449c43-8c10 34ca020e-f590 4f9385bd-0ebb'.split())           # the parts from 15 to 24 December that readers had marked
parts = [p for p in W.everything()[0] if W.rows(p) and W.rows(p)[0]['id'] in ids]
M = Q.Marks(LENS, parts)
cu = lambda p: M.who(p['id']) == 'curator'
msg = lambda p: B.bare(p['id'])
marks = lambda p: {p['act'], *p['more']}
P = [p for p in M.points.values() if FROM <= M.ts(p) < END and not KEY.search(' '.join(p.get('topic', ())))]
mins = lambda a, b: (W.seconds(b) - W.seconds(a)) / 60
subject = lambda e: M.episodes[e]['subject'] if e in M.episodes else ''
EP = collections.defaultdict(list)
for p in P:
    if p.get('episode'):
        EP[p['episode']].append(p)


def why(p):
    return p['act'] == 'question' and bool(WHY.search(M.words(p)) or WHY.search(p.get('says', '')))


def matters():
    tie, up = collections.defaultdict(C), {}
    for p in P:
        for link in ('to', 'restates', 'replaces', 'retracts'):
            for q in M.leads(p, link):
                a, b = p.get('episode'), q.get('episode')
                if a in EP and b in EP and a != b:
                    tie[a][b] += 3 if cu(p) else 1

    def joined(eps, least):
        up = {}

        def top(x):
            while up.get(x, x) != x:
                x = up[x]
            return x
        for a in eps:
            for b, n in tie[a].items():
                if b in eps and n >= least and top(a) != top(b):
                    up[top(a)] = top(b)
        out = collections.defaultdict(list)
        for e in eps:
            out[top(e)].append(e)
        for L in out.values():
            if len(L) > 1 and len({msg(p) for e in L for p in EP[e] if cu(p)}) > MOST:
                yield from joined(L, least * 1.5)
            else:
                yield sorted(L, key=lambda e: M.ts(EP[e][0]))
    return sorted(joined(list(EP), 6), key=lambda L: M.ts(EP[L[0]][0]))


class Matter:
    def __init__(self, eps):
        self.eps = eps
        self.points = sorted((p for e in eps for p in EP[e]), key=lambda p: (M.ts(p), msg(p), p['at']))
        self.his = [p for p in self.points if cu(p)]
        self.n = len({msg(p) for p in self.his})
        got = lambda f: len({msg(p) for p in self.his if f(p)})
        self.design, self.fault, self.why = got(lambda p: marks(p) & DESIGN), got(lambda p: marks(p) & FAULT), got(why)
        self.back = sum(p['act'] == 'retract' for p in self.points if not cu(p))
        self.rank = got(lambda p: marks(p) & (DESIGN | FAULT) or why(p)) + min(self.back, 4) / 2
        self.kind = '%d designing, %d fault, %d why, %d admitted' % (self.design, self.fault, self.why, self.back)
        self.topic = C(p['topic'][0] for p in self.his if p.get('topic')).most_common(1)[0][0] if any(p.get('topic') for p in self.his) else ''
        self.name = ' / '.join(dict.fromkeys(subject(e) for e in sorted(eps, key=lambda e: -len({msg(p) for p in EP[e] if cu(p)}))[:4] if subject(e)))
        self.start, self.end = M.ts(self.points[0]), M.ts(self.points[-1])

    def moves(self):
        out = []
        for i in dict.fromkeys(msg(p) for p in self.his):
            L = [p for p in self.his if msg(p) == i]
            out.append('+'.join(dict.fromkeys(('asks why' if why(p) else SAY[p['act']]) + (' (fault)' if 'negative' in p['more'] else '') + (' (rule)' if 'standing' in p['more'] else '') + (' (lost)' if 'autoNegative' in p['more'] else '') for p in L)))
        return ' > '.join(out)


ROWS = [r for p in parts for r in W.rows(p)]


def between(a, b):
    """What work lay between two moments: its calls, the workers launched, the commits."""
    calls = [r for r in ROWS if r['kind'] == 'call' and a < r['ts'] < b]
    made = [re.sub(r'\s+', ' ', r['text'])[:90] for r in calls if r['tool'] in ('Agent', 'Task', 'Workflow') and r['text'] not in ('Agent', 'Workflow', '')]
    done = [re.sub(r'\s+', ' ', r['text'])[:90] for r in calls if r['tool'] == 'Bash' and re.match(r'(?:\S+ and )?commit', r['text'], re.I)]
    out = ['%d calls' % len(calls)] * bool(calls) + ['launched: ' + '; '.join(made[:3]) + (' and %d more' % (len(made) - 3) if len(made) > 3 else '')] * bool(made) + ['commits: ' + '; '.join(done[:2]) + (' and %d more' % (len(done) - 2) if len(done) > 2 else '')] * bool(done)
    return ', '.join(out)


def note(p):
    x = ['asks why' if why(p) else SAY[p['act']]] + [SAY[m] for m in p['more'] if m in SAY]
    return ', '.join(x)


def whole(p, n):
    """The words of a point, from the start of their sentence, cut to n."""
    return Q.cut(M.words(p), n)


def render(m, n=170, far=230):
    """A matter from its first point to its last, in order of time. The curator's words whole; the coordinator's cut to n characters a point."""
    here, num = {p['id'] for p in m.points}, {}
    out, last, seen_ep = [], None, None
    by = collections.OrderedDict()
    for p in m.points:
        by.setdefault(msg(p), []).append(p)
    # of the coordinator's, what bears on the curator's words, or is a move of its own
    keep = lambda p: cu(p) or p['act'] in ('retract', 'offer', 'question', 'decide', 'reject', 'suggest', 'accept') or 'autoPositive' in p['more'] or any(cu(q) for q in M.leads(p)) or any(cu(q) for _, q in M.came[p['id']])
    k = 0
    for i, L in by.items():
        for p in L:
            if keep(p):
                k += 1
                num[p['id']] = k

    said = {}

    def goes(p, mine):
        s = []
        for link, w in (('to', ''), ('restates', 'says again '), ('replaces', 'in place of '), ('retracts', 'takes back ')):
            for t in p.get(link, ()):
                q = M.points.get(t.get('id'))
                if q and q['id'] in num:
                    ago = ', %d min before' % mins(M.ts(q), M.ts(p)) if link != 'to' else ''
                    s.append('%s[%d]%s' % (w or 'on ', num[q['id']], ago))
                elif q and (mine or link != 'to'):
                    s.append('%s%s %s: "%s"' % (w or 'on ', M.who(q['id']), M.ts(q)[5:16].replace('T', ' '), Q.cut(M.words(q), far if link == 'to' else 150)))
                elif mine and link == 'to':
                    x = M.place(p, t, far)
                    if x and not x.endswith(', work'):
                        s.append('on ' + re.sub(r'^\S+: ', '', x))
        for x in list(s):              # a passage quoted once for a message is not quoted again
            if len(x) > 80 and (msg(p), x) in said:
                s[s.index(x)] = 'on the same as [%d]' % said[msg(p), x]
            else:
                said.setdefault((msg(p), x), num[p['id']])
        return '; '.join(dict.fromkeys(s))
    lastcur = None
    for i, L in by.items():
        L = [p for p in L if p['id'] in num]
        if not L:
            continue
        ts, text, mine = M.ts(L[0]), M.text[i].text, cu(L[0])
        if mine:
            gap = '' if last is None else ', %s later' % ('%d min' % mins(last, ts) if mins(last, ts) < 120 else '%.0f hours' % (mins(last, ts) / 60))
            work = between(lastcur or ts, ts)
            out.append('\n**CURATOR %s** (%s)%s%s' % (ts[5:16].replace('T', ' '), i[:8], gap, '; between: ' + work if work else ''))
            lastcur = ts
            body, at = B.own(text), 0
            others = [p for p in M.by[i] if p['id'] not in num]
            for p in sorted(L, key=lambda p: p['at']):
                a, b = p['at']
                loose = [at, a]
                if a > at and not any(B.over(loose, q['at']) for q in others) and len(B.words_of(body[at:a])) > 2:
                    out.append('- "%s"' % ' '.join(body[at:a].split()))
                elif a > at and any(B.over(loose, q['at']) for q in others):
                    out.append('- [here words on another matter]')
                w = ' '.join(body[a:b].split()) or whole(p, 300)
                g = goes(p, True)
                out.append('- [%d] "%s" (%s%s)' % (num[p['id']], w if len(w) < 1500 else Q.cut(w, 1500), note(p), '; ' + g if g else ''))
                at = max(at, b)
            if len(B.words_of(body[at:])) > 2:
                out.append('- [here words on another matter]' if any(B.over([at, len(text)], q['at']) for q in others) else '- "%s"' % ' '.join(body[at:].split()))
        else:
            out.append('coordinator %s' % ts[5:16].replace('T', ' ')[6:] + (' (%s)' % i[:8]))
            for p in L:
                g = goes(p, False)
                out.append('  [%d] "%s" (%s%s)' % (num[p['id']], whole(p, n if p['act'] in ('answer', 'retract', 'offer', 'suggest', 'question', 'reject') else n * 3 // 5), note(p), '; ' + g if g else ''))
        last = ts
    open_ = [(s, p) for s, _, p, _ in OWED if p['id'] in num and cu(p) and s in ('open', 'put off', 'open again', 'words only')]
    end = '\nWhat each stretch came to, in the marking reader\'s words, not the talk\'s:\n' + '\n'.join('- %s %s: wanted: %s Came: %s' % (M.ts(EP[e][0])[5:16].replace('T', ' '), subject(e), M.episodes[e]['wanted'], M.episodes[e]['came']) for e in m.eps if e in M.episodes)
    if open_:
        end += '\nOf the curator\'s points nothing had yet met: ' + ', '.join('[%d] %s' % (num[p['id']], s) for s, p in open_)
    return '\n'.join(out) + '\n' + end


OWED = M.owed()


def brief(m, n=150):
    """A matter with one line for each message of the curator's: what set it off, the point that weighs most in their words, all its marks, what the
    coordinator then admitted."""
    weight = lambda p: (3 * why(p) + 2 * bool(marks(p) & FAULT) + 2 * bool(marks(p) & {'suggest', 'decide', 'standing'}) + ('autoNegative' in p['more']) + (p['act'] in ('request', 'accept')), len(M.words(p)))
    out, last = [], None
    for i in dict.fromkeys(msg(p) for p in m.his):
        L = [p for p in m.his if msg(p) == i]
        p = max(L, key=weight)
        ts = M.ts(p)
        gap = '' if last is None else ' +%d min' % mins(last, ts) if mins(last, ts) < 120 else ' +%.0f h' % (mins(last, ts) / 60)
        last = ts
        sins = [q for x in L for link, q in M.came[x['id']] if link == 'to' and q['act'] == 'retract' and not cu(q)]
        more = C(('asks why' if why(q) else SAY[q['act']]) for q in L if q is not p)
        out.append('- %s%s "%s" (%s%s)%s' % (ts[5:16].replace('T', ' ') if last is None or not out else ts[11:16], gap, Q.cut(M.words(p), n), note(p), '; also ' + ', '.join('%s%s' % (k, ' %d' % v if v > 1 else '') for k, v in more.items()) if more else '', ' -> coordinator admits: "%s"' % Q.cut(M.words(sins[0]), 100) if sins else ''))
    return '\n'.join(out)


def counts(big):
    """What sets a move off and what follows it, counted over the episodes of three messages or more."""
    set_off, first, second, last, resp, share = collections.defaultdict(C), C(), C(), C(), collections.defaultdict(C), collections.defaultdict(C)
    label = lambda p: 'asks why' if why(p) else 'says no or finds fault' if marks(p) & FAULT else 'did not understand' if 'autoNegative' in p['more'] else 'sets a rule or measure' if 'standing' in p['more'] else 'suggests or settles' if p['act'] in ('suggest', 'decide') else SAY[p['act']]
    then, all_n, every = collections.defaultdict(C), C(), 0
    eps = 0
    for m in big:
        for e in m.eps:
            his = [p for p in EP[e] if cu(p)]
            order = list(dict.fromkeys(msg(p) for p in his))
            if len(order) < 3:
                continue
            eps += 1
            of = lambda i: {label(p) for p in his if msg(p) == i}
            first.update(of(order[0])), second.update(of(order[1])), last.update(of(order[-1]))
            for i, j in zip(order, order[1:]):
                every += 1
                all_n.update(of(j))
                for x in of(i):
                    then[x]['n'] += 1
                    then[x].update(of(j))
            for k, i in enumerate(order):
                share[min(2, 3 * k // len(order))].update(of(i)); share[min(2, 3 * k // len(order))]['n'] += 1
            for p in his:
                T = [('the coordinator %s' % ('says that work is finished' if Q.I.DONE in q['more'] else SAY[q['act']])) if not cu(q) else 'their own earlier words' for q in M.leads(p)] or ['nothing marked, or work']
                set_off[label(p)][T[0]] += 1
                R_ = {'admits a fault' if q['act'] == 'retract' else 'finished' if Q.I.DONE in q['more'] else SAY[q['act']] for link, q in M.came[p['id']] if link == 'to' and not cu(q)} or {'nothing'}
                resp[label(p)].update(R_); resp[label(p)]['n'] += 1
    out = ['Counted over %d episodes with three or more messages of the curator\'s. A message with several points counts for each kind.' % eps, '', '| The curator | points | in the first message of an episode | in the second | in the last | first third / middle / last third of the messages, in 100 | set off most by | what the coordinator did with it, in 100 |', '|---|---|---|---|---|---|---|---|']
    for k in sorted(resp, key=lambda k: -resp[k]['n']):
        n = resp[k]['n']
        out.append('| %s | %d | %d | %d | %d | %s | %s | %s |' % (k, n, first[k], second[k], last[k], ' / '.join('%d' % (100 * share[t][k] / share[t]['n']) for t in range(3)), ', '.join('%s %d' % x for x in set_off[k].most_common(4)), ', '.join('%s %d' % (a, 100 * b / n) for a, b in resp[k].most_common(6) if a != 'n')))
    out += ['', 'What the curator\'s next message in the same episode holds, in 100 messages after one that holds the kind at the left. In brackets, for how many of 100 messages it holds after any. Shown is what stands out by a fifth or more, for kinds with 20 cases or more.', '']
    for k in sorted(then, key=lambda k: -then[k]['n']):
        n = then[k]['n']
        L = [(100 * then[k][x] / n, 100 * all_n[x] / every, x) for x in all_n if all_n[x] >= 20]
        far = sorted((x for x in L if abs(x[0] - x[1]) >= x[1] / 5 and abs(x[0] - x[1]) >= 4), key=lambda x: -(x[0] - x[1]))
        if n >= 20:
            out.append('- After "%s" (%d): %s' % (k, n, '; '.join('%s %d (%d)' % (x, a, b) for a, b, x in far) or 'nothing stands out'))
    return '\n'.join(out)


TERMS = 'worker clone record PLAN batch rung brief gate walk'.split() + ['review queue', 'held list', 'boot note', 'compiled path', 'model program']        # from the skills' glossaries
NAMES = ['skeptic', 'invokedynamic', 'frames', 'kind', 'narrow', 'widen', 'ZZ32', 'rung S', 'lens', 'workbench', 'hook', 'P-208', 'batch 42', 'Rung F']        # from the talk, by the lens of explained names


def glossary():
    """The words of the project that the talk takes as known: the skills' own definitions, then the places where the talk explains a name."""
    out = {}
    for f in ('coordinator', 'fortress-repo'):
        for name, text in re.findall(r'^\*\*(.+?)\*\*\n: (.+)$', open(B.ROOT + '/.claude/skills/%s/SKILL.md' % f).read(), re.M):
            if name in TERMS:
                out.setdefault(name, '- **%s**: %s' % (name, re.match(r'.{1,260}?[.](?= |$)|.{1,260}', text)[0]))
    for name in NAMES:
        for x in M.names:
            t = M.text.get(B.bare(x['id']))
            if t and t.ts < END and x['name'].strip().lower() == name.lower() and name not in out:
                out[name] = '- **%s**: "%s" (%s)' % (name, Q.cut(t.text[slice(*x['at'])], 260), t.ts[5:16].replace('T', ' '))
    return '\n'.join(out[k] for k in sorted(out, key=str.lower))


HEAD = open(HERE + '/head.txt').read()


def main(*what):
    o = dict(zip(what[::2], what[1::2])) if '--rank' not in what else {}
    limit = int(o.get('--length', 250000))
    all_ = [Matter(L) for L in matters()]
    all_ = [m for m in all_ if m.his]
    big = [m for m in all_ if m.n >= 3]
    line = lambda m, t='': '- %s to %s, %s; %d messages (%s): %s' % (m.start[5:16].replace('T', ' '), m.end[5:16].replace('T', ' ') if m.end[5:10] != m.start[5:10] else m.end[11:16], m.name, m.n, m.kind, m.moves())
    table = counts(all_)
    # one matter for its designing marks, one for its troubleshooting ones, and so on; of each side by turns over the wide topics
    able = [m for m in big if m.n >= 5 and m.rank >= 5]

    def turns(worth):
        lots = collections.defaultdict(list)
        for m in sorted(able, key=lambda m: -worth(m)):
            lots[m.topic].append(m)
        return [m for k in range(9) for m in sorted((L[k] for L in lots.values() if len(L) > k), key=lambda m: -worth(m))]
    order = [m for two in zip(turns(lambda m: m.design - m.fault / 4), turns(lambda m: m.fault / 2 + 2 * m.why + min(m.back, 6) / 2)) for m in two]
    order = list({id(m): m for m in order}.values())
    text = {id(m): render(m) for m in order}
    head = lambda m: '**%s**, %s to %s; %d messages (%s)\n' % (m.name, m.start[5:16].replace('T', ' '), m.end[5:16].replace('T', ' '), m.n, m.kind)
    second = {id(m): head(m) + brief(m) + '\n' for m in able}
    low = lambda m: len(second[id(m)]) + 1 if id(m) in second else len(line(m)) + 1
    base = len(HEAD) + len(table) + sum(low(m) for m in big) + len(glossary()) + 1500
    taken, size = [], base
    for m in order:
        more = len(text[id(m)]) + 300 - low(m)
        if size + more <= limit and len(text[id(m)]) <= limit / 8:            # none takes more than an eighth
            taken.append(m)
            size += more
    if '--rank' in what:
        for m in order:
            print('%s %5.1f %6d n%2d d%d f%d w%d x%d %s | %s | %s' % ('*' if m in taken else ' ', m.rank, len(text[id(m)]), m.n, m.design, m.fault, m.why, m.back, m.start[5:16], m.topic, m.name))
        print(base, size, len(big), len(all_))
        return
    taken.sort(key=lambda m: m.start)
    rest = [m for m in big if m not in taken]
    doc = [HEAD.replace('{TAKEN}', str(len(taken))).replace('{REST}', str(len(rest))).replace('{MSGS}', str(sum(m.n for m in taken))).replace('{SMALL}', str(len(all_) - len(big))).replace('{MID}', str(sum(id(m) in second for m in rest))).replace('{LOW}', str(sum(id(m) not in second for m in rest))).replace('{LENGTH}', '{:,}'.format(limit))]
    doc += ['## 1. The %d matters, whole\n' % len(taken)]
    for k, m in enumerate(taken, 1):
        doc.append('### 1.%d %s\n\n%s to %s. %d messages of the curator\'s: %d with a designing mark, %d finding fault, %d asking for a cause; the coordinator admitted %d faults.\n%s\n' % (k, m.name, m.start[5:16].replace('T', ' '), m.end[5:16].replace('T', ' '), m.n, m.design, m.fault, m.why, m.back, text[id(m)]))
    doc += ['## 2. Counts over all episodes\n\n' + table + '\n']
    doc += ['## 3. %d more matters of design or troubleshooting, one line for each message\n' % sum(id(m) in second for m in rest)] + [second[id(m)] for m in rest if id(m) in second]
    doc += ['## 4. The other %d matters of three messages or more, only the order of the moves\n\nEach ">" is the curator\'s next message.\n' % sum(id(m) not in second for m in rest), '\n'.join(line(m) for m in rest if id(m) not in second) + '\n']
    s = '\n'.join(doc)
    s = s.replace('{NAMES}', glossary())
    open(o.get('--out', HERE + '/context.md'), 'w').write(s)
    print(len(s), 'characters', len(taken), 'matters', sum(m.n for m in taken), 'messages')


main(*sys.argv[1:])
