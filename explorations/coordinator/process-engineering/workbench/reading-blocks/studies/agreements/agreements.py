#!/usr/bin/env python3
"""agreements.py: cuts out of the marked conversation what the study of the agreements needs, by script alone: what the curator and the
coordinator agreed on, and where the later work departed from it. In two steps, since no mark says which agreement a fault breaks:

  agreements.py --out DIR [--from TIME] [--to TIME] [--share 240000]        the pairs: DIR/pairs-01.md and so on, and pairs.json
  briefs.py FILE                                                            once, before the cases: the workers' briefs and reports
  agreements.py --out DIR --answers LINES.jsonl --briefs FILE [...]         the cases: DIR/cases-01.md and so on, and cases.json

The pairs. A departure is an occasion of cuts.py: a fault that the curator finds, a wish that they had to say again, an admission. Below each
stand the likeliest agreements that it may break, by ties, topic, words and time. Between the departures stands all the rest of the talk, in one
line for each message, so whatever was agreed in the days of a share is in it. A reader says for each departure what it breaks, or "none".

The cases. LINES has a line for each departure that breaks something: {"id": its message, "breaks": [the messages where that was agreed]}.
What hangs together by one agreement is a case: the words that were agreed, whole, with what they answered; what the coordinator then promised
and launched on the matter, with the passages of the briefs; the commits, the cuts of the context; the departures, whole. --held N adds N
agreements in the same form, spread over the time, to which a worker was launched and no departure was put. Without them nobody can say what the
broken ones have that others lack.
"""
import collections
import functools
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuts as C                 # noqa: E402
import record                    # noqa: E402

W, bare, stamp, cut = C.W, C.bare, C.stamp, C.cut

WHO = '''**Who is who.** The curator directs the revival of the programming language Fortress. The coordinator is an AI session that talks with them, briefs workers (other AI sessions) and lands their work. When its context is full, it is cut (a compaction or a clear) and goes on from a summary and its files. The curator often dictates, so a word may be misheard.

**How this was made.** Models had marked every point of the talk: what it does, what it goes back to, how it is meant. A script cut these passages by the marks, and nobody chose them by reading. Words in quotation marks are the talk's own; [...] is a cut of the script's. Text without quotation marks, and what stands after "in short", are a marking model's words. "Model A" and so on stand for names of models.
'''

PAIRS = '''# What was agreed, and what departs from it: the talk of %(a)s to %(z)s UTC (share %(n)d of %(of)d)

''' + WHO + '''
**A departure** starts with its number, the time and the ID of the message that shows it; after the bar stands what the marks say: the curator *finds fault* or *says no*, they *had to say it again*, it *led to an admission* of the coordinator's, or *the coordinator tells of it unasked*. Many of these break no agreement: a wrong number, a text that couldn't be followed, a new wish.
- **faulted**: the words or the work that this goes back to. **CURATOR**: the message, or the sentences on this matter and, after "else in it", what the rest is about. **ADMITTED**: the coordinator's words.
- **may break**: the likeliest agreements by the script's reckoning: a yes, a wish, a rule, a correction or mere words of the curator's; a promise or a decision of the coordinator's. Where only an ID stands, the message is in this share, above. Most of them won't be it, and the right one can be missing: then it is among the lines above.

**The lines with a dot** between the departures are the rest of the talk, one line for each message: all that the curator said, and of the coordinator what it promised, settled or offered, what it launched, and where its context was cut.
'''

CASES = '''# What was agreed and what became of it (share %(n)d of %(of)d)

''' + WHO + '''
**A case** holds what hangs together by one agreement, in order of time. A reader of the talk had put the departures to the agreements.
- **AGREED**: the curator's yes, wish, rule or correction, or a promise of the coordinator's, whole, with **in answer to**, the words that it takes up. "Context 410K" is how full the coordinator's context was.
- Lines with a dot: what the coordinator promised, settled or called finished on the same matter in between, and where its context was cut.
- **worker**: a session launched in between whose brief shares the most words with the matter. "Told" are the passages of its brief nearest to the matter, "gave back" those of its report; a short brief stands whole. "Quotes the curator": six words in a row of theirs stand in the brief. A copy is a clone of the coordinator that has the whole talk in hand.
- **commit**: the commits nearest in words.
- **the record**: what the coordinator's own files held at that moment, out of git: the held list (points to be taken up later), the plan, the decisions, the review queue, the boot note and its skill. The lines nearest in words; some won't belong, and one may be missing.
- A case without a departure stands there for comparison: work followed, and nobody found a fault. That doesn't prove that there is none.
- **Departures** are numbered in bold: what was faulted, with the state at that moment, the curator's words, the admission, and what followed. After the fourth each stands in one line: "a departure again".
'''


class Workers:
    def __init__(self, T, path):
        self.T, self.told = T, json.load(open(path)) if path else {}
        self.all = sorted((w for w in W.workers(T.a, T.z) if w.get('id') and w.get('agentId') in self.told), key=lambda w: w['start'])

    @functools.lru_cache(None)
    def bag(self, a):
        T = self.T
        return frozenset(w for w in {w for w, _, _ in C.B.words_of(self.told[a][0])} if len(w) > 3 and T.df[w] > 1 and T.idf(w) > 3.6)

    @functools.lru_cache(None)
    def six(self, a):
        """The runs of six words of a brief."""
        run = [x.lower() for x in re.findall(r'[^\W_]+', self.told[a][0])]
        return frozenset(tuple(run[k:k + 6]) for k in range(len(run) - 5))

    def nearest(self, text, about, n, most, least=6):
        """The sentences of a brief or a report that share the most rare words with a matter, in their own order."""
        S = [x.strip() for x in re.split(r'(?<=[.?!:])["*)\\u201d]*\\s+|\\n+', text) if len(x.split()) > 3][:1500]
        score = lambda x: self.T.over({w for w, _, _ in C.B.words_of(x)}, about) / (1 + len(x) / 600)
        best = sorted(((score(x), -j) for j, x in enumerate(S)), reverse=True)[:most]
        return ' [...] '.join(cut(self.T.clean(S[-j]), n) for v, j in sorted(best, key=lambda x: -x[1]) if v >= least)

    def near(self, first, last, about, words, said=(), most=4):
        """The workers launched between two moments whose briefs share the most rare words with a matter, as text: [(time, text)]. A brief written
        within three hours of the words that were agreed (their times: said), or that quotes them, counts for more."""
        T, L = self.T, []
        for w in self.all:
            if first <= w['start'] < last:
                v = T.over(self.bag(w['agentId']), about) / (1 + math.log(max(1, len(self.told[w['agentId']][0]) / 4000))) * (1.6 if any(0 <= T.since(t, w['start']) < 10800 for t in said) else 1)
                v *= 1.6 if v >= 12 and words & self.six(w['agentId']) else 1
                if v >= 20:
                    L.append((v, w))
        out, seen = [], set()
        for v, w in sorted(L, key=lambda x: -x[0]):
            if (w.get('runId') or w['agentId']) in seen or len(seen) >= most:
                continue
            brief, report = self.told[w['agentId']]
            told, gave = T.clean(brief) if len(brief) < 1800 else self.nearest(brief, about, 420, 5), self.nearest(report, about, 320, 3)
            if told:
                seen.add(w.get('runId') or w['agentId'])
                quotes = bool(words & self.six(w['agentId']))
                out.append((w['start'], '- %s %s, launched %s, "%s"%s%s\n  told: "%s"%s' % ('copy' if w.get('agentType') == 'fork' else 'worker', w['agentId'][:9], stamp(w['start']), T.clean(w.get('description') or ''), ' of run ' + w['runId'] if w.get('runId') else '',
                                         ', quotes the curator' if quotes else '', told, '\n  gave back: "%s"' % gave if gave else '')))
        return out


def pairs(T, o):
    blocks, lines = [], []
    for x in T.occasions:
        kinds = {w for L in x.why.values() for w in L}
        if kinds <= {'lost', 'no to an offer'}:
            continue
        found = T.before(x, 8, 7)
        if kinds <= {'told', 'admitted', 'lost', 'no to an offer'} and (not found or found[0][0] < 10):          # an admission that touches nothing agreed has one line
            for p in x.points:
                for q in [p] if not T.his(p) else [q for link, q in T.M.came[p['id']] if link == 'to' and q['act'] == 'retract']:
                    lines.append((T.ts(q), '\u00b7 %s %s coordinator admits: %s' % (stamp(T.ts(q)), bare(q['id']), cut(T.clean(T.M.gloss(q) or T.M.words(q)), 200))))
            continue
        blocks.append((x, C.block(T, x, full=False, most=900, admit=350), found))
    big = {x.i for x, _, _ in blocks}
    lines = sorted(dict.fromkeys(lines + list(T.log(big)) + list(T.deeds(big, done=False, most=5))))

    def text(x, words, found, near):
        said = lambda i, L: '%s %s %s%s' % (stamp(T.M.text[i].ts), i, '' if T.his(L[0]) else 'coordinator, ', '/'.join(dict.fromkeys(C.FOUND[T.holds(p)] for p in L[:2])))
        old = ['%s: %s' % (said(i, L), ' '.join(cut(T.clean(T.M.gloss(p) or T.M.words(p)), 120) for p in L[:2])) for s, i, L, how in found if T.M.text[i].ts < near]
        new = [said(i, L) for s, i, L, how in found if T.M.text[i].ts >= near]
        return words + ('\n- may break: ' + '; '.join(new) if new else '') + ''.join('\n- may break, from before: ' + y for y in old)
    every = lambda near: sorted([(T.M.text[x.i].ts, text(x, words, found, near(T.M.text[x.i].ts)), x) for x, words, found in blocks] + [(ts, y, None) for ts, y in lines], key=lambda b: b[0])
    # where the shares end is settled with what the older ones need from the start; then each block gets the glosses that its own share lacks
    first = C.shares(every(lambda ts: ts[:10]), int(o['share']) - 25000)
    starts = [some[0][0] for some in first]
    parts, texts = [[] for _ in first], []
    for b in every(lambda ts: max([x for x in starts if x <= ts], default=starts[0])):
        parts[max(k for k, x in enumerate(starts) if x <= b[0])].append(b)
    for n, some in enumerate(parts, 1):
        texts.append('\n\n'.join([PAIRS % dict(a=stamp(some[0][0]), z=stamp(some[-1][0]), n=n, of=len(parts)), '# The talk, with %d departures' % sum(bool(b[2]) for b in some), C.together(some)]) + '\n')
    C.lay(o['out'], 'pairs', texts, dict(departures=len(blocks), lines=len(lines), shares=[dict(share=n, of=[some[0][0], some[-1][0]], departures=[b[2].i for b in some if b[2]]) for n, some in enumerate(parts, 1)]))


def cases(T, o):
    M, O = T.M, {x.i: x for x in T.occasions}
    work = Workers(T, o['briefs'])
    # one case for each message that departures name first, the plainest one: by all of their messages the whole talk would hang together
    groups = collections.defaultdict(lambda: (set(), []))
    with open(o['answers']) as f:
        for r in map(json.loads, filter(str.strip, f)):
            L = [i for i in r.get('breaks') or () if i in M.text and r['id'] in O and M.text[i].ts <= M.text[r['id']].ts]
            if L:
                groups[L[0]][0].update(L)
                groups[L[0]][1].append(r['id'])
    if int(o['most']) and len(groups) > int(o['most']):         # evenly drawn over the time: where they are lost shows in a part as well
        order = sorted(groups, key=lambda i: (M.text[i].ts, i))
        groups = {i: groups[i] for i in (order[int((k + .5) * len(order) / int(o['most']))] for k in range(int(o['most'])))}
    written = record.Record(T)
    COMMITS = [(h, t, x, {w for w, _, _ in C.B.words_of(x[:500])}) for h, t, x in C.Q.commits()]
    # agreements with work and without a departure, to hold the others against: a yes, a wish or a rule after which a brief on the same words was written
    taken, some = {i for a, _ in groups.values() for i in a}, []
    for i in dict.fromkeys(bare(p['id']) for p in T.points if T.his(p) and T.holds(p) in ('yes', 'wish', 'rule')) if int(o['held']) else ():
        if i not in taken:
            t, words = M.text[i].ts, frozenset().union(*[T.basis(p['id']) for p in M.by[i] if T.holds(p) in ('yes', 'wish', 'rule')])
            if any(0 <= T.since(t, w['start']) < 3600 and T.over(work.bag(w['agentId']), words) >= 22 for w in work.all):
                some.append(i)
    step = max(1, len(some) / max(1, int(o['held'])))
    held = [({some[int(k * step)]}, []) for k in range(min(len(some), int(o['held'])))]
    blocks = []
    for agreed, gone in [*groups.values(), *held]:
        A, D = sorted(agreed, key=lambda i: M.text[i].ts), sorted(gone, key=lambda i: M.text[i].ts)
        first, last, ev = M.text[A[0]].ts, M.text[D[-1]].ts if D else W.lenses.iso(W.seconds(M.text[A[0]].ts) + 2 * 86400), []
        near = [p for i in D for p in O[i].points] or [p for i in A for p in M.by[i] if T.holds(p)]
        about = frozenset().union(*[T.basis(p['id']) for i in A for p in M.by[i]], *[T.bag(p['id']) for p in near])
        topics = {T.topic(p) for p in near} | {T.topic(p) for i in A for p in M.by[i]}
        core = frozenset(w for w in about if sum(w in T.basis(p['id']) for i in A for p in M.by[i])) & frozenset().union(*[T.bag(p['id']) | T.basis(p['id']) for p in near]) or about
        for i in A:
            L = M.by[i]
            fits = [p for p in L if T.over(T.basis(p['id']), about) >= 6 and T.holds(p)] or L
            full = T.rows[i][0][3] if i in T.rows else 0
            to = list({x[3]: x for p in fits for t in p.get('to', ()) for x in [T.place(p, t, 700)] if x and x[1] != 'curator' and x[3]}.values())[:3]
            ev.append((M.text[i].ts, '**AGREED** %s %s %s | %s | context %dK\n%s%s' % (stamp(M.text[i].ts), i, M.text[i].who, '; '.join(dict.fromkeys(C.label(p) for p in fits[:4])), full // 1000,
                                       T.message(i, fits, C.WHOLE) if M.text[i].who == 'curator' else T.words(fits, 900), ''.join('\n- in answer to %s: %s' % (bare(x[0]) or 'words from before', x[3]) for x in to))))
        for k, i in enumerate(D):           # the first four stand whole, since the question is where it was lost first; the others say that it came again
            ev.append((M.text[i].ts, C.block(T, O[i], before=0, then=2) if k < 4 else '- a departure again, %s %s %s: %s' % (stamp(M.text[i].ts), i, M.text[i].who, ' '.join(cut(T.clean(M.gloss(p) or M.words(p)), 200) for p in O[i].points[:3]))))
        for ts, y in T.deeds(set(A) | set(D)):
            i = y.split()[3]
            if first < ts < last and ('context was cut' in y or i in M.by and any(T.topic(p) in topics and T.over(T.bag(p['id']), core) >= 9 for p in M.by[i])):
                ev.append((ts, y))
        # what the coordinator had written down: half a day after it was agreed, or before the loss showed, and as it stood when it showed
        half = W.lenses.iso(W.seconds(M.text[A[0]].ts) + 43200)
        for ts in dict.fromkeys([min(half, last)] + [M.text[D[0]].ts] * bool(D and M.text[D[0]].ts > half)):
            ev.append((ts, '- **the record** as it stood on %s, nearest in words:\n%s' % (stamp(ts), written.shown(ts, core))))
        words = {tuple(x[k:k + 6]) for i in A if M.text[i].who == 'curator' for x in [[w.lower() for w in re.findall(r'[^\W_]+', M.text[i].text)]] for k in range(len(x) - 5)}
        ev += work.near(first, last, core, words, [M.text[i].ts for i in A])
        ev += [(t, '- commit %s, %s: %s' % (h, stamp(t), cut(' '.join(x.split('Co-Authored-By')[0].split()), 260))) for v, h, t, x in sorted(((T.over(w & core, core), h, t, x) for h, t, x, w in COMMITS if first < t < last), reverse=True)[:3] if v >= 14]
        ev.sort(key=lambda x: x[0])
        cuts_ = [k for k, x in enumerate(ev) if 'the context was cut here' in x[1]]
        for k in reversed(cuts_):               # one line for the cuts that follow on one another
            if k + 1 in cuts_:
                n, to = (ev[k + 1][2:] + (1, stamp(ev[k + 1][0])))[:2]
                ev[k:k + 2] = [(ev[k][0], '\u00b7 %s to %s the context was cut %d times' % (stamp(ev[k][0]), to, n + 1), n + 1, to)]
        while len(ev) > 40:         # of a long one the lines in the middle go
            k = next((k for k in range(len(ev) // 2, len(ev)) if ev[k][1][0] == '\u00b7'), None)
            if k is None:
                break
            del ev[k]
        name = collections.Counter(T.topic(p) for p in near).most_common(1)[0][0]
        span = T.since(first, last)
        blocks.append((name, first, '%s\n\n%s to %s, %s from the first to the last; %d agreed, %d departures.\n\n' % (T.clean(name[-1]), stamp(first), stamp(last), C.ago(span), len(A), len(D)) + '\n\n'.join(x[1] for x in ev) + ('' if D else '\n\nNo departure from this was put to it; what stands here ends two days later.'), D))
    # cases on one wide topic stand together, so that one share sees what comes back
    order = collections.Counter(b[0][0] for b in blocks)
    blocks.sort(key=lambda b: (-order[b[0][0]], b[0][0], b[1]))
    parts = C.shares([(b[1], '## %d. ' % n + b[2], b) for n, b in enumerate(blocks, 1)], int(o['share']) - 5000)
    texts = [CASES % dict(n=n, of=len(parts)) + '\n' + C.together(some) + '\n' for n, some in enumerate(parts, 1)]
    C.lay(o['out'], 'cases', texts, dict(cases=len(groups), held=len(held), departures=sum(len(b[3]) for b in blocks), shares=[dict(share=n, cases=[b[2][3] for b in some]) for n, some in enumerate(parts, 1)]))


def main(*argv):
    o = C.options(list(argv), out='', share='240000', briefs='', answers='', held='0', most='0', to=None, **{'from': None})
    if not o['out']:
        sys.exit(__doc__)
    T = C.Talk(o['from'], o['to'])
    (cases if o['answers'] else pairs)(T, o)


if __name__ == '__main__':
    main(*sys.argv[1:])
