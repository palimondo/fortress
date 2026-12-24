#!/usr/bin/env python3
"""marks.py: asks the marks that marker.py left, by script alone. SCHEME.md, section 7, says what the states mean.

One rule holds for what is owed, in the curator's words: "A line stays open until a commit or your own word closes it." So what the
coordinator says of a line, that it is done or answered, stands beside it with its words, and the line stays on the list.

  marks.py TAG --owed                      what waits: first what nobody says is done, then what the coordinator says is done or
                                           answered, with the words that say so; then what waits for a word of the curator's;
                                           last, words that no point holds.
                                           --closed shows what is closed, and by what; --commits the commits that may belong to a line
  marks.py TAG --yes [ID]                  each yes of the curator's with the offers that it covers, whole, and every other offer of the
                                           ten texts before it: put off, refused, spoken to or untouched; what was launched in that turn,
                                           with the way to its brief and report; launches without a yes too
  marks.py TAG --offers                    every offer of the coordinator's, and what became of it
  marks.py TAG --context 'workbench'       what a worker needs of the talk on a matter: the curator's own words in order of time, each yes
                                           and no with the text that it answers, a later word marked that takes an earlier one's place,
                                           what is still open. --length N, in characters
  marks.py TAG --kind request,suggest      points by their act or an extra; --about 'gate|test' by their words, sentence, subject or
                                           topic; --topic 'workbench' by the name of their topic; --topics lists the topics
  marks.py TAG --unanswered                the coordinator's offers, questions and suggestions that they never reacted to
  marks.py TAG --back ID                   from a point to where its matter began
  marks.py --figures 'conversation|transcript'          each number with a unit in a sentence that fits, in order of time; it needs no marks
  Where: --in ID..ID or FROM [TO]; --who curator; --json gives a line for each point, with its words; --all shows the bare
         explanations too that a reader had marked against its instruction; --says the reader's sentence in place of the words
  With more: TAG+extras-TAG.READER+again-TAG.READER+topics-TAG.READER joins the lenses of the later goes to the points
"""
import collections
import datetime
import functools
import json
import re
import signal
import sys

import blocks as B
import instruction as I

W = B.W
CLOSED = ('closed', 'taken back')                                       # by a commit or a word of the curator's, and by nothing else
SAID = ('said to be done', 'answered', 'admitted', 'refused')           # so the coordinator says, and the line stays open
FIGURE = re.compile(r'(?<![\w.])(?:about |some |around |~)?\$?\d[\d.,]*\s?(?:%|[KM]\b|[KMG]B\b|(?:thousand |million )?(?:tokens|minutes?|hours?|seconds?|days?|characters|lines|parts|messages|programs|tests|points|dollars|megabytes|times|min|h|s|ms)\b)|\ban hour\b|\bhalf an hour\b', re.I)
POINT = re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}\.\d+\b')
PROMISE = re.compile(r"\b(I['’]ll|I will|I shall|you['’]ll (?:get|have|see|hear|find)|you(?: will)? get\b|comes? back to you|come to you|waits? for your|needs? your|(?:your|with your) (?:go|yes|word)\b|next time|later today|from now on)", re.I)
NOT_FIRM = {'conditional', 'uncertain', 'deferred', 'negative', 'alloNegative'}


def cut(text, n):
    text = ' '.join(text.split())
    return text if len(text) <= n else text[:n * 2 // 3] + ' [...] ' + text[-n // 3:]


def rare(text):
    return {w for w, _, _ in B.words_of(text) if len(w) > 4}


@functools.lru_cache(None)
def commits():
    """[(commit, its time in UTC, its message)] of main, the oldest first."""
    log = B.lenses.git('log', 'origin/main', '--since=2026-08-01', '--format=%h%x09%cI%x09%B%x00').stdout.decode()
    L = [x.strip('\n').split('\t', 2) for x in log.split('\0') if x.strip()]
    return [(h, W.lenses.iso(datetime.datetime.fromisoformat(t).timestamp()), text) for h, t, text in reversed(L)]


@functools.lru_cache(None)
def named():
    """{point: (commit, time)}: a commit closes the points that its own message names in a line "Closes: 776a5446-c482.1, ...". It can't
    be told from the talk which commit belongs to a line, so nothing else about a commit closes one."""
    return {i: (h, t) for h, t, text in commits() for line in re.findall(r'^closes:? (.*)$', text, re.M | re.I) for i in POINT.findall(line)}


class Marks:
    """The points of one reading, for the whole conversation or some parts, with every place led to the point that stands there."""

    def __init__(self, tag, parts=None):
        tag, *more = tag.split('+')
        self.text, self.points, self.episodes, self.names, self.read, self.parts = {t.id: t for t in B.texts()}, {}, {}, [], {}, parts or W.everything()[0]
        for p in self.parts:
            for x in B.stored('marks-' + tag, p) or ():
                self.read.setdefault(B.bare(x['id']), x['act'])          # "none" for a message that a reader found empty
                if x['act'] not in ('none', 'unread', 'gone'):
                    self.points[x['id']] = dict(x, more=list(x.get('more', ())))
            for x in B.stored('episodes-' + tag, p) or ():
                self.episodes[x['id']] = x
            self.names += B.stored('names-' + tag, p) or ()
            for lens in more:
                for x in B.stored(lens, p) or ():
                    if x['id'] in self.points:
                        self.points[x['id']]['more'] += [y for y in x.get('more', ()) if y not in self.points[x['id']]['more']]
                        self.points[x['id']].update({k: [{'id': i} for i in x[k]] for k in ('restates', 'replaces') if k in x})
                        self.points[x['id']].update({k: x[k] for k in ('ground', 'asked', 'topic') if k in x})
        when = lambda x: (self.text[B.bare(x['id'])].ts, x.get('at') or [0])
        self.points = {p['id']: p for p in sorted(self.points.values(), key=when)}
        by = collections.defaultdict(list)
        for p in self.points.values():
            by[B.bare(p['id'])].append(p)
        self.by = by
        self.came = collections.defaultdict(list)       # what leads to a point: [(link, point)]
        from marker import lead
        for p in self.points.values():
            for link in I.LINKS:
                if link in p:
                    led = []
                    for t in p[link]:
                        L = lead(dict(about=[t['id']], about_at=t.get('at'), id=p['id']), by) if t.get('id') and '.' not in t['id'] and B.bare(t['id']) in self.text else []
                        led += [dict(t, id=x['id']) for x in L] or [t]
                    p[link] = led
                    for i in dict.fromkeys(t['id'] for t in led if t.get('id')):
                        self.came[i].append((link, p))
        for p in self.points.values():
            self.by_rule(p)

    def by_rule(self, p):
        """What the rules leave no choice in, a script says, since readers differ on it. The coordinator's finished work is an answer if a
        question had set it off, else an inform. A fault is found only by the curator, and a reject says it already."""
        mine = self.who(p['id']) == 'coordinator'
        if mine and I.DONE in p['more'] and p['act'] in ('accept', 'promise', 'inform', 'answer'):
            p['act'] = 'answer' if any(q['act'] == 'question' and self.who(q['id']) == 'curator' for q in self.leads(p)) else 'inform'
        if 'negative' in p['more'] and (mine or p['act'] == 'reject'):
            p['more'] = [x for x in p['more'] if x != 'negative']
        if p.get('ground') not in I.HELD:
            p.pop('ground', None)

    def who(self, i):
        return self.text[B.bare(i)].who if B.bare(i) in self.text else 'work'

    def ts(self, p):
        return self.text[B.bare(p['id'])].ts

    def words(self, p):
        return self.text[B.bare(p['id'])].text[slice(*p['at'])]

    def leads(self, p, link='to'):
        """The points that a point leads to."""
        return [self.points[t['id']] for t in p.get(link, ()) if t.get('id') in self.points]

    def by_curator(self, p, link='to'):
        """The curator's points that lead to a point, in order of time."""
        return sorted((q for x, q in self.came[p['id']] if x == link and self.who(q['id']) == 'curator'), key=self.ts)

    def same(self, p):
        """The points of one speaker that say the same thing again, this one among them, the earliest first."""
        seen, todo = {}, [p]
        while todo:
            q = todo.pop()
            if q['id'] not in seen:
                seen[q['id']] = q
                todo += [x for x in self.leads(q, 'restates') + [x for link, x in self.came[q['id']] if link == 'restates'] if self.who(x['id']) == self.who(p['id'])]
        return sorted(seen.values(), key=self.ts)

    # ---- what waits ----

    def waits(self, p):
        """Whether something is still owed once this was said."""
        act, more, to = p['act'], p['more'], self.leads(p)
        if self.who(p['id']) == 'coordinator':
            return act == 'promise' or act == 'accept' and any(self.who(q['id']) == 'curator' and q['act'] in ('request', 'suggest', 'accept', 'decide') for q in to)
        if act in ('question', 'request', 'suggest', 'decide') or 'standing' in more or 'autoNegative' in more:
            return True
        theirs = [q for q in to if self.who(q['id']) == 'coordinator']
        if act == 'accept':             # a yes to work that is done, or to a sentence, asks for nothing more; what a script made a point of may have been an offer
            return not theirs or any((q['act'] in ('offer', 'suggest', 'question') or q.get('made')) and I.DONE not in q['more'] for q in theirs)
        if act == 'reject':             # a no to an offer closes it. What they correct else has to reach the record, also where the coordinator has admitted it
            return not theirs or any(q['act'] not in ('offer', 'suggest', 'question') for q in theirs)
        return False

    def wants_words(self, p):
        """Whether words are all that a point asks for. A request that got only words is still to be carried out."""
        return p['act'] in ('question', 'suggest') or 'autoNegative' in p['more']

    def closing(self, p):
        """("closed" or "taken back", the commit or the curator's word that does it), or None. Every step of the way there is a tie that a
        reader has read in the talk, to this very point: the curator's yes to what says that the point is done, or answered if it asked
        for words. Nothing closes over a repetition, a topic or other work for the same message. The last word counts."""
        his, said = self.who(p['id']) == 'curator', []
        if p['id'] in named():
            said.append((named()[p['id']][1], 'closed', named()[p['id']][0]))
        for r in self.by_curator(p) + self.by_curator(p, 'retracts'):
            if his and r['act'] == 'retract':
                said.append((self.ts(r), 'taken back', r['id']))
            elif I.DONE in r['more'] and not NOT_FIRM & set(r['more']):
                said.append((self.ts(r), 'closed', r['id']))
            elif r['act'] == 'reject' or 'alloNegative' in r['more']:
                said.append((self.ts(r), None, r['id']))
        for on in [p] + [q for q in self.leads(p) if p['act'] == 'accept' and q['act'] in ('offer', 'suggest')]:         # what is done about the offer is done about the yes to it
            for link, q in self.came[on['id']]:
                if link == 'to' and self.who(q['id']) == 'coordinator' and (I.DONE in q['more'] or q['act'] == 'answer' and self.wants_words(p)):
                    for r in self.by_curator(q):
                        if (r['act'] == 'accept' or 'alloPositive' in r['more']) and not NOT_FIRM & set(r['more']):
                            said.append((self.ts(r), 'closed', r['id']))
                        elif r['act'] == 'reject' or {'negative', 'alloNegative'} & set(r['more']):
                            said.append((self.ts(r), None, r['id']))
        last = max(said, key=lambda x: (x[0], x[1] is None), default=(None, None, None))          # in one message a fault weighs more than a yes
        return last[1:] if last[1] else None

    def claim(self, p):
        """(state, the ID that shows it) of what isn't closed: the last word on the point, or on one that says it again."""
        his = self.who(p['id']) == 'curator'
        ids = {q['id'] for q in self.same(p)} | ({q['id'] for q in self.leads(p) if q['act'] in ('offer', 'suggest')} if his and p['act'] == 'accept' else set())
        now = ('open', '')
        for q in sorted({q['id']: q for i in ids for link, q in self.came[i] if link == 'to' and q['id'] not in ids}.values(), key=self.ts):
            if self.who(q['id']) == 'curator':
                now = ('put off', q['id']) if 'deferred' in q['more'] else ('refused', q['id']) if q['act'] == 'reject' and not his else now
                continue
            if I.DONE in q['more']:
                now = ('said to be done', q['id'])
            elif q['act'] == 'retract' and p['act'] == 'reject':
                now = ('admitted', q['id'])
            elif q['act'] == 'answer' or q['act'] == 'retract' and p['act'] == 'question' or p['act'] == 'question' and q['act'] in ('suggest', 'offer', 'decide', 'inform'):
                now = ('answered' if self.wants_words(p) else 'words only', q['id'])
            elif q['act'] == 'reject':
                now = ('refused', q['id'])
            elif 'deferred' in q['more']:
                now = ('put off', q['id'])
            elif q['act'] in ('accept', 'promise') and now[0] not in SAID:
                now = ('taken on', q['id'])
            if now[1] == q['id'] and now[0] in SAID:
                again = [r['id'] for r in self.by_curator(q) if r['act'] == 'reject' or {'negative', 'alloNegative'} & set(r['more'])]
                now = ('open again', again[-1]) if again else now
        return now

    def state(self, p):
        return self.closing(p) or self.claim(p)

    def owed(self):
        """[(state, what shows it, the point, the points that say it again)] of all that waits, oldest first. Of points that say the same
        thing again the earliest that isn't closed stands for all, since a repetition is a later go's find and closes nothing."""
        out, done = [], set()
        for i, p in self.points.items():
            if i not in done and self.waits(p):
                group = [q for q in self.same(p) if self.waits(q)]
                done |= {q['id'] for q in group}
                first = next((q for q in group if not self.closing(q)), p)
                out.append((*self.state(first), first, [q['id'] for q in group if q is not first]))
        return out

    def hints(self, p):
        """What may bear on an open point and is no proof: [(what, ID)]. A person or an agent looks at it; no state comes from it."""
        out = [('perhaps replaced', q['id']) for g in self.same(p) for link, q in self.came[g['id']] if link == 'replaces' and self.who(q['id']) == 'curator']
        if self.who(p['id']) == 'coordinator':          # other work for the same wish
            for q in self.leads(p):
                s, by = self.claim(q)
                if s == 'said to be done' and by in self.points and self.ts(self.points[by]) > self.ts(p) and p['id'] not in {x['id'] for x in self.leads(self.points[by])}:
                    out.append(('for the same wish there was said to be done', by))
        return out + [('perhaps, by a search for its words', q['id']) for q in self.searched[p['id']]]

    # ---- places ----

    @functools.cached_property
    def holds(self):
        """{word: the texts that hold it}"""
        out = collections.defaultdict(set)
        for t in self.text.values():
            for w, _, _ in B.words_of(t.text):
                out[w].add(t.id)
        return out

    def sought(self, p, seek):
        """Where words lie that a reader named and couldn't see: (ID, range), the latest text before the point that holds them in their
        order, or (ID, None), the latest that holds them all; else None. A search and no reading: it closes nothing."""
        words = [w for w, _, _ in B.words_of(seek)]
        if len({w for w in words if len(w) > 3}) < 2:
            return None
        found = sorted((i for i in set.intersection(*[self.holds.get(w, set()) for w in words]) if self.text[i].ts < self.ts(p)), key=lambda i: self.text[i].ts, reverse=True)
        for i in found[:40]:
            at = B.place(self.text[i].text, seek)
            if at:
                return i, at
        return (found[0], None) if found else None

    @functools.cached_property
    def searched(self):
        """{point: the coordinator's points of finished work, or answers, whose place had to be searched, and that the search leads to it}"""
        from marker import lead
        out = collections.defaultdict(list)
        for q in self.points.values():
            if self.who(q['id']) == 'coordinator' and (I.DONE in q['more'] or q['act'] == 'answer'):
                for t in q.get('to', ()):
                    x = self.sought(q, t['seek']) if t.get('seek') and not t.get('id') else None
                    for p in lead(dict(about=[x[0]], about_at=x[1], id=q['id']), self.by) if x and x[1] else ():
                        out[p['id']].append(q)
        return out

    def place(self, p, t, n=400):
        """The words that a place names, with their ID; '' if it names none."""
        i = t.get('id')
        if i in self.points:
            return '%s: "%s"' % (i, cut(self.words(self.points[i]), n))
        if i and B.bare(i) in self.text:
            from marker import sentence
            return '%s: "%s"' % (i, cut(self.text[B.bare(i)].text[slice(*(sentence(self.text[B.bare(i)].text, t['at']) if t.get('at') else [0, 200]))], n))
        if i:
            return i + ', work'
        x = self.sought(p, t['seek']) if t.get('seek') else None
        if x:
            text = self.text[x[0]].text
            a = max(0, x[1][0] - 100) if x[1] else 0
            return '%s, by a search for "%s": "%s"' % (x[0], t['seek'], cut(text[a:a + n], n))
        return 'something before, "%s"' % t['seek'] if t.get('seek') else ''

    # ---- offers ----

    def fate(self, q, until='9'):
        """(what became of an offer, the ID that shows it), up to a moment. What the curator said last to this very offer counts. What
        they said to another one that says the same thing is told with an "if", since that is a later go's find."""
        said = [r for r in self.by_curator(q) if self.ts(r) <= until]
        for r in reversed(said):
            if 'deferred' in r['more']:
                return 'put off', r['id']
            if r['act'] == 'accept':
                return ('covered, on a condition' if 'conditional' in r['more'] else 'covered'), r['id']
            if r['act'] == 'reject':
                return 'refused', r['id']
        if not said:
            for x in self.same(q):
                for r in self.by_curator(x) if x is not q else ():
                    what = 'put off' if 'deferred' in r['more'] else {'accept': 'covered', 'reject': 'refused'}.get(r['act'])
                    if what and self.ts(r) <= until:
                        return '%s, if it is the same offer as %s' % (what, x['id']), r['id']
        if said:
            return 'spoken to, without a yes or a no', said[-1]['id']
        return 'untouched', ''

    def yes(self, p):
        """The offers and listed ways that a yes leads to, and every other offer that stands in the ten texts before it, each with its fate
        at that moment."""
        covered = [t for t in self.leads(p) if t['act'] in ('offer', 'suggest', 'question')]
        near = {t.id for t in [t for t in self.text.values() if t.who == 'coordinator' and t.ts < self.ts(p)][-10:]}
        return covered, [(*self.fate(q, self.ts(p)), q) for i, q in self.points.items() if B.bare(i) in near and q['act'] == 'offer' and q not in covered]

    def unanswered(self):
        """The coordinator's offers, questions and suggestions that nothing of the curator's leads to. Of listed ways none waits once one is
        chosen."""
        got = lambda p: any(self.by_curator(x) for x in self.same(p))
        chosen = {(B.bare(q['id']), p['subject']) for p in self.points.values() if p['act'] == 'accept' for q in self.leads(p)}
        return [p for i, p in self.points.items() if self.who(i) == 'coordinator' and p['act'] in ('offer', 'question', 'suggest') and not got(p) and not (p['act'] == 'suggest' and any(q in chosen for q in {(B.bare(i), x['subject']) for x in self.by[B.bare(i)] if x['act'] == 'suggest'}))]

    def for_curator(self):
        """What waits for a word of the curator's: put off, settled alone, offered, asked or suggested, and they have said nothing to it, or
        nothing to an offer that is a yes or a no."""
        spoken = [p for p in self.points.values() if p['act'] == 'offer' and self.who(p['id']) == 'coordinator' and self.fate(p)[0].startswith(('put off', 'spoken to'))]
        alone = [p for p in self.points.values() if self.who(p['id']) == 'coordinator' and (p['act'] == 'decide' or 'deferred' in p['more']) and p['act'] != 'promise' and not self.by_curator(p)]
        return sorted({p['id']: p for p in alone + spoken + self.unanswered()}.values(), key=self.ts)

    def loose(self, least=6):
        """The curator's words that no point holds, a run of six or more, apart from what they quote or read out: [(ID, range)]. A reader
        passes a sentence over now and then; so it can't get lost without a trace."""
        out, quoted = [], collections.defaultdict(list)
        for p in self.parts:
            for q in B.stored('quotes', p) or ():
                if q['about'] or q['how'] == 'marked':
                    quoted[q['id']].append(q['at'])
        for i, act in self.read.items():
            if self.who(i) != 'curator' or act == 'none':
                continue
            held, run = [p['at'] for p in self.by.get(i, ())] + quoted[i], []
            for w, a, b in B.words_of(B.own(self.text[i].text)) + [('', None, None)]:
                if a is not None and not any(x <= a < y for x, y in held):
                    run.append((a, b))
                    continue
                if len(run) >= least:
                    out.append((i, [run[0][0], run[-1][1]]))
                run = []
        return sorted(out, key=lambda x: (self.text[x[0]].ts, x[1]))

    def unheld(self):
        """The coordinator's sentences that sound like a promise or an ask, and that no point holds: [(ID, range)]. The readers pass over one
        of ten of its small promises, mostly in the last line of a text."""
        out, last, first = [], {}, {}
        for t in self.text.values():
            if t.who == 'curator':
                last[t.part] = t.id
                first.setdefault(t.part, t.id)
        turn, spoken = {}, {}
        for t in self.text.values():
            if t.who == 'curator':
                turn[t.part] = t.id
            elif turn.get(t.part, first.get(t.part)) in self.read:              # the texts after a message that was read
                spoken[t.id] = t
        for i, t in spoken.items():
            for m in re.finditer(r'[^.?!\n]*(?:[.?!](?=\S)[^.?!\n]*)*[.?!]?', t.text):
                if PROMISE.search(m[0]):
                    a, b = m.start() + len(m[0]) - len(m[0].lstrip()), m.start() + len(m[0].rstrip())
                    if not any(B.over(p['at'], [a, b]) >= 0.4 * min(b - a, p['at'][1] - p['at'][0]) for p in self.by.get(i, ())):
                        out.append((i, [a, b]))
        return out

    def spare(self, p):
        """A bare explanation of the coordinator's that a reader has marked all the same: nothing leads to it, and it holds no figure."""
        return self.who(p['id']) == 'coordinator' and p['act'] == 'inform' and not p['more'] and not p.get('made') and not self.came[p['id']] and not FIGURE.search(self.words(p))

    def back(self, p):
        """The way from a point to where its matter began, [point], and the place where it ends. Where a reader could only name words from
        before, a search for them leads on; such a step is marked in the point as "searched"."""
        from marker import lead
        out, seen = [p], {p['id']}
        while True:
            places = [t for t in out[-1].get('to', ()) if t.get('id') not in seen]
            t = next((t for t in places if t.get('id')), None) or next(iter(places), None)
            next_ = self.points.get(t['id']) if t and t.get('id') else None
            if t and not t.get('id') and t.get('seek'):
                x = self.sought(out[-1], t['seek'])
                L = lead(dict(about=[x[0]], about_at=x[1], id=out[-1]['id']), self.by) if x else []
                next_ = dict(L[0], searched=t['seek']) if L and L[0]['id'] not in seen else None
                t = dict(t, id=x[0]) if x else t
            if not next_:
                return out, t
            seen.add(next_['id'])
            out.append(next_)


def launches(M, i):
    """The workers and runs that were started between a message of the curator's and their next one: (ID, what it says, [the workers' IDs])."""
    part = W.everything()[0][M.text[i].part]
    rows, on, out = W.rows(part), False, []
    for r in rows:
        if r['kind'] == 'curator':
            on = B.bare(r['id']) == i
        elif on and r['kind'] == 'call' and r['tool'] in ('Agent', 'Task', 'Workflow'):
            out.append((r['id'], r['text'], r['ts']))
    if not out:
        return []
    made = collections.defaultdict(list)
    for w in W.workers(out[0][2][:19], out[-1][2][:10]):
        if w.get('id') in {x[0] for x in out}:
            made[w['id']].append(w)
    return [(i, text if not made[i] or text not in ('Workflow', '') else 'workflow %s: %s' % (made[i][0].get('runId', ''), ' / '.join(dict.fromkeys(w.get('description') or '' for w in made[i]))), [w['agentId'] for w in made[i] if w.get('agentId')]) for i, text, _ in out]


# ---- what is printed ----

def near(M, p, until):
    """The commits between a point and a moment, or three days, that share two rare words with it: to look at, no proof."""
    mine, end = rare(' '.join([M.words(p), p.get('says', ''), p['subject']])), until or W.lenses.iso(W.seconds(M.ts(p)) + 3 * 86400)
    found = [(len(rare(text.split('\n')[0]) & mine), h, t, text.split('\n')[0]) for h, t, text in commits() if M.ts(p) < t < end]
    return [x[1:] for x in sorted(found, key=lambda x: -x[0]) if x[0] > 1][:2]


class Print:
    def __init__(self, M, n=300, says=False):
        self.M, self.n, self.by_says = M, n, says

    def stamp(self, p):
        return self.M.ts(p)[5:16].replace('T', ' ')

    def words(self, p, n=None):
        return p.get('says') or cut(self.M.words(p), n or self.n) if self.by_says else '"%s"' % cut(self.M.words(p), n or self.n)

    def line(self, p, n=None):
        return '%s %s %s, %s: %s' % (p['id'], self.stamp(p), self.M.who(p['id']), '+'.join([p['act'], *p['more']]), self.words(p, n))

    def short(self, i, n=200):
        """What an ID stands for: a point with its words, or a commit."""
        M = self.M
        return '%s %s, %s' % (i, self.stamp(M.points[i]), self.words(M.points[i], n)) if i in M.points else 'commit %s %s' % (i, next((t[5:16].replace('T', ' ') + ', ' + x.split('\n')[0] for h, t, x in commits() if h == i), ''))

    def answers(self, p, n=300):
        """The text that a yes, a no or an answer of the curator's goes back to: without it nobody can say what was agreed."""
        if self.M.who(p['id']) == 'curator' and (p['act'] in ('accept', 'reject', 'answer') or 'alloPositive' in p['more'] or len(self.M.words(p).split()) < 4):
            for t in p.get('to', ()):
                if self.M.place(p, t):
                    yield '     to ' + self.M.place(p, t, n)

    def show(self, p, n=None):
        print(self.line(p, n))
        for x in self.answers(p):
            print(x)


def show_owed(M, S, fits, o):
    L = [x for x in M.owed() if fits(x[2])]
    if 'json' in o:
        for s, by, p, again in L:
            if s not in CLOSED or 'closed' in o:
                print(json.dumps(dict(p, state=s, by=by, by_words=M.words(M.points[by]) if by in M.points else '', again=again, hints=M.hints(p), who=M.who(p['id']), ts=M.ts(p), words=M.words(p)), ensure_ascii=False))
        return
    listed = {p['id'] for s, _, p, _ in L if s not in CLOSED and M.who(p['id']) == 'curator'}
    under = collections.defaultdict(list)           # a promise stands below the wish that it takes on, and not a second time by itself
    for s, by, p, again in L:
        for q in M.leads(p)[:1] if M.who(p['id']) == 'coordinator' and s not in CLOSED else ():
            home = next((g['id'] for g in M.same(q) if g['id'] in listed), None)
            if home:
                under[home].append((s, by, p, again))
    placed = {x[2]['id'] for v in under.values() for x in v}
    groups = (('Nobody has said that it is done', lambda s: s not in CLOSED + SAID), ('The coordinator says that it is done or answered: open until a commit or a word of the curator\'s', lambda s: s in SAID), ('Closed', lambda s: s in CLOSED and 'closed' in o))
    counts = collections.Counter(s for s, *_ in L)
    print('%d things that can wait: %s' % (len(L), ', '.join('%d %s' % (n, s) for s, n in counts.most_common())))

    def show(s, by, p, again, pad=''):
        print('%s%s | %s%s' % (pad, s, S.line(p), ' (said %d times: %s)' % (len(again) + 1, ', '.join(again)) if again else ''))
        for x in S.answers(p) if p['act'] == 'accept' else ():
            print(pad + x)
        if by:
            print('%s     by %s' % (pad, S.short(by)))
        for what, i in M.hints(p) if s not in CLOSED else ():
            print('%s     %s: %s' % (pad, what, S.short(i, 140)))
        for h, t, text in near(M, p, None) if 'commits' in o and s not in CLOSED else ():
            print('%s     a commit with like words: %s %s %s' % (pad, h, t[5:16].replace('T', ' '), text[:140]))
        for x in under[p['id']]:
            show(*x, pad + '   ')
    for title, mine in groups:
        some = [x for x in L if mine(x[0]) and x[2]['id'] not in placed]
        if some:
            print('\n== %s (%d)' % (title, len(some)))
            for x in some:
                show(*x)
    some = [(i, at) for i, at in M.loose() if fits(dict(id=i, at=at, act='', more=[], subject=''))]
    print('\n== Words of the curator\'s that no point holds, for one look (%d)' % len(some))
    for i, at in some:
        print('%s %s "%s"' % (i, M.text[i].ts[5:16].replace('T', ' '), cut(M.text[i].text[slice(*at)], 300)))
    some = [p for p in M.for_curator() if fits(p)]
    print('\n== It waits for a word of the curator\'s (%d)' % len(some))
    for p in some:
        fate, by = M.fate(p) if p['act'] == 'offer' else ('', '')
        print('%s | %s' % ('put off' if 'deferred' in p['more'] else 'settled alone' if p['act'] == 'decide' else {'offer': 'offered', 'question': 'asked'}.get(p['act'], 'suggested'), S.line(p)))
        if by:
            print('     %s by %s' % (fate, S.short(by, 160)))
    some = [(i, at) for i, at in M.unheld() if fits(dict(id=i, at=at, act='promise', more=[], subject=''))]
    print('\n== Sentences of the coordinator\'s that sound like a promise or an ask, and that no point holds, for one look (%d)' % len(some))
    for i, at in some:
        print('%s %s "%s"' % (i, M.text[i].ts[5:16].replace('T', ' '), cut(M.text[i].text[slice(*at)], 300)))


def show_yes(M, S, fits, which):
    turns = collections.defaultdict(list)
    for p in M.points.values():
        if M.who(p['id']) == 'curator' and fits(p) and (not which or p['id'].startswith(which[0])):
            turns[B.bare(p['id'])].append(p)
    for i, L in turns.items():
        yes, started = [p for p in L if p['act'] == 'accept'], launches(M, i)
        for p in yes:
            covered, others = M.yes(p)
            print(S.line(p))
            for q in covered:
                print('   covers: ' + S.line(q, 700))
            state, by = M.state(p)
            print('   since then: %s%s' % (state, ', by ' + S.short(by) if by else ''))
            for t in p.get('to', ()):
                if t.get('id') not in {q['id'] for q in covered} and M.place(p, t):
                    print('   to: ' + M.place(p, t, 700))
            for fate, by, q in others:
                print('   beside it, %s%s: %s' % (fate, ' by %s' % S.short(by, 120) if by else '', S.line(q)))
        if started and not yes:
            print('no yes in %s %s: %s' % (i, S.stamp(L[0]), ' / '.join(S.words(p, 160) for p in L)[:600]))
        for x, text, agents in started:
            print('   launched: %s %s%s' % (x, text[:200], '; what it was told and what came back: workbench.py --brief %s, --report %s' % (agents[0], agents[0]) if agents else ''))


def show_context(M, S, fits, length):
    """The curator's words on a matter in order of time, cut out of the talk and not retold, at a length that is given."""
    P = [p for p in M.points.values() if M.who(p['id']) == 'curator' and fits(p)]
    P = sorted(P + [p for i, at in M.loose() for p in [dict(id=i, at=at, act='inform', more=[], subject='')] if fits(p)], key=lambda p: (M.ts(p), p['at']))
    asked = {p['id']: (s, by) for s, by, p, _ in M.owed()}
    turns = collections.OrderedDict()
    for p in P:
        turns.setdefault(B.bare(p['id']), []).append(p)

    def passage(i, L, n, m):
        """A message: its words on the matter, ranges that touch joined, and below them what a yes or a no answers and what became of it."""
        text, runs = M.text[i].text, []
        for a, b in sorted(p['at'] for p in L):
            if runs and a - runs[-1][1] < 40:
                runs[-1][1] = max(b, runs[-1][1])
            else:
                runs.append([a, b])
        out = ['%s %s' % (i, S.stamp(L[0])), '  "%s"' % ' [...] '.join(cut(text[a:b], n) for a, b in runs)]
        for p in L:
            out += ['  %s%s' % (p['id'].partition('.')[2] and '.' + p['id'].partition('.')[2] + ' ' + p['act'], x.strip().replace('to ', ' to ', 1)) for x in S.answers(p, m)]
            out += ['  .%s: perhaps no longer so, %s' % (p['id'].partition('.')[2], S.short(j, 160)) for what, j in M.hints(p) if what == 'perhaps replaced']
        still = ['.%s %s' % (p['id'].partition('.')[2], asked[p['id']][0]) for p in L if p['id'] in asked and asked[p['id']][0] not in CLOSED + SAID]
        return '\n'.join(out + ['  still open: ' + ', '.join(still)] * bool(still))
    for n, m in ((10 ** 6, 700), (10 ** 6, 300), (900, 200), (500, 140), (300, 100), (160, 70)):          # first the coordinator's words get shorter, then theirs
        out = [passage(i, L, n, m) for i, L in turns.items()]
        if sum(map(len, out)) + 2 * len(out) <= length:
            break
    left = 0
    while out and sum(map(len, out)) + 2 * len(out) > length:         # then bare questions go, the oldest first, and at last the oldest messages
        k = next((k for k, L in enumerate(turns.values()) if all(p['act'] == 'question' and 'standing' not in p['more'] for p in L)), 0)
        i = list(turns)[k]
        del turns[i], out[k]
        left += 1
    print('%d messages, %d points of the curator\'s%s\n' % (len(turns), sum(map(len, turns.values())), '; %d more did not fit into %d characters' % (left, length) if left else ''))
    print('\n\n'.join(out))


def main(*what):
    o, name, tag = collections.defaultdict(list), None, None
    for x in what:
        if x.startswith('--'):
            name = x[2:]
            o[name]
        elif name:
            o[name].append(x)
        else:
            tag = x
    inside = lambda t: True
    if o.get('in'):
        import points
        _, inside = points.parts_of(o['in'])
    if 'figures' in o:
        for t in B.texts():
            for m in re.finditer(r'[^.?!\n]*(?:[.?!](?=\S)[^.?!\n]*)*', t.text):
                if inside(t) and re.search(o['figures'][0], m[0], re.I) and FIGURE.search(m[0]):
                    print('%s %s %s [%s] %s' % (t.id, t.ts[5:16].replace('T', ' '), t.who, '; '.join(x[0].strip() for x in FIGURE.finditer(m[0])), ' '.join(m[0].split())[:240]))
        return
    M = Marks(tag)
    S = Print(M, says='says' in o)
    about = o.get('about') or [x for x in o.get('context', ()) if x]
    fits = lambda p: inside(M.text[B.bare(p['id'])]) and (not o.get('who') or M.who(p['id']) == o['who'][0]) and (not about or re.search(about[0], ' '.join([p.get('says', ''), p['subject'], M.words(p), *p.get('topic', ())]), re.I)) and (not o.get('topic') or re.search(o['topic'][0], ' / '.join(p.get('topic', ())), re.I)) and (
        not o.get('kind') or {p['act'], *p['more']} & set(o['kind'][0].split(',')))
    if 'topics' in o:
        for (wide, narrow), n in sorted(collections.Counter(tuple(p['topic']) for p in M.points.values() if p.get('topic') and fits(p)).items()):
            print('%3d  %s / %s' % (n, wide, narrow))
    elif 'owed' in o:
        show_owed(M, S, fits, o)
    elif 'unanswered' in o:
        for p in filter(fits, M.unanswered()):
            print(S.line(p))
    elif 'yes' in o:
        show_yes(M, S, fits, o['yes'])
    elif 'offers' in o:
        for p in M.points.values():
            if p['act'] == 'offer' and M.who(p['id']) == 'coordinator' and fits(p):
                fate, by = M.fate(p)
                print('%s%s | %s' % (fate, ' by ' + S.short(by, 120) if by else '', S.line(p)))
    elif 'context' in o:
        show_context(M, S, fits, int((o.get('length') or ['12000'])[0]))
    elif 'back' in o:
        chain, end = M.back(next(p for i, p in M.points.items() if i.startswith(o['back'][0])))
        for p in chain:
            print(('   by a search for "%s": ' % p['searched'] if p.get('searched') else '') + S.line(p))
        print('then: %s' % (M.place(chain[-1], end) or json.dumps(end, ensure_ascii=False)) if end else 'there it began')
    else:
        for p in M.points.values():
            if fits(p) and ('all' in o or not M.spare(p)):
                if 'json' in o:
                    print(json.dumps(dict(p, who=M.who(p['id']), ts=M.ts(p), words=M.words(p)), ensure_ascii=False))
                else:
                    S.show(p)


if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
