#!/usr/bin/env python3
"""marks.py: asks the annotations of the conversation by script alone: what the coordinator owes the curator, what a yes covered, what a
worker has to know. The lens is in the workbench; blocks.py names the folder of SCHEME.md, whose section 7 says what the states mean.

One rule holds for what is owed, in the curator's words: "A line stays open until a commit or your own word closes it." So what the
coordinator says of a line, that it is done or answered, stands beside it with its words, and the line stays on the list.

  marks.py TAG --owed                      what the coordinator still owes, one entry for each thing, in this order: found wrong again;
                                           promised, and nobody says that it is done; asked for, and no word leads to it; put off; perhaps
                                           done; corrections and rules without a word on where they went; and what waits for the curator.
                                           What is left out stands below with its count and the word that prints it: --said, --answered,
                                           --refused, --steps, --pages, --alone, --passed, --loose, --closed, or --all. --commits adds
                                           the commits that may belong to a line. Over more than one context, or over sixty entries,
                                           it gives a line for each matter: --matter ID opens one, --whole prints every entry,
                                           --waits what waits for the curator alone
  marks.py TAG --yes [ID]                  each yes of the curator's in its whole message, the whole text that it answers, the offers that it
                                           covers, and every other offer of the ten texts before it: put off, refused, spoken to or
                                           untouched; what was launched in that turn, with the way to its brief and report; launches
                                           without a yes too
  marks.py TAG --offers                    every offer of the coordinator's, and what became of it
  marks.py TAG --context 'workbench'       what a worker needs of the talk on a matter: the curator's own words in order of time, each yes
                                           and no with the text that it answers, a later word marked that takes an earlier one's place;
                                           between them, marked as the coordinator's, its answers, decisions, promises, postponements and
                                           admissions; what is still open, and what waits for the curator. --length N, in characters
  marks.py TAG --kind request,suggest      points by their act or an extra; --about 'gate|test' by their words, sentence, subject or
                                           topic; --topic 'workbench' by the name of their topic; --topics lists the topics
  marks.py TAG --unanswered                the coordinator's offers, questions and suggestions that they never reacted to
  marks.py TAG --back ID                   from a point to where its matter began
  marks.py TAG --became ID|'WORDS'         what became of this: every time that the same was said, before and after; what had been agreed and what
                                           was shown as not kept; what took its place, or finished it; in order of time, each with its date
                                           and ID. Within a part it goes by the marks. Over the parts it goes by the lens "across"
                                           (across.py), which holds only the matters that were read; the answer says so where none was
  marks.py --figures 'conversation|transcript'          each number with a unit in a sentence that fits, in order of time; it needs no marks
  The last line of an answer says which talk no reader has marked yet, with the command that prints it: the newest, up to a stretch, is always
  among it (new_talk.py).
  Behind the words of a point stands "(gloss: ...)", the sentence of the reader that marked it, where the words say too little by
  themselves ("Can you cost it?") or are cut.
  Where: --in ID..ID or FROM [TO]; --who curator; --json gives a line for each point, with its words; --all shows the bare
         explanations too that a reader had marked against its instruction; --gloss the reader's sentences in place of the words
  TAG: none for the lens of the workbench; annotations-NAME for one on trial. While the steps of a
       reading still run, their own files: talk+extras-talk.READER+again-talk.READER+topics-talk.READER
"""
import collections
import datetime
import functools
import json
import os
import re
import signal
import sys

import annotations as A
import blocks as B
import instruction as I

W = B.W
CLOSED = ('closed', 'taken back')                                       # by a commit or a word of the curator's, and by nothing else
SAID = ('said to be done', 'answered', 'admitted', 'refused')           # so the coordinator says, and the line stays open
GROUPS = (                                                              # what the coordinator still owes, by what the curator can do with a line
    ('again', 'You found fault with what was said to be done'),
    ('promised', 'Promised or begun, and nobody says that it is done'),
    ('asked', 'You asked for it, and no word of the coordinator\'s leads to it'),
    ('later', 'Put off: it has to come back to you'),
    ('perhaps', 'Perhaps done: you got words where you wanted more, or a later word says that a part or the like of it is done'),
    ('record', 'You corrected or settled it, and nobody says where that went'))
FOLDED = (                                                              # left out, each with its count and the word that prints it
    ('said', 'the coordinator says are done'),
    ('answered', 'it answered'),
    ('refused', 'were refused, by either'),
    ('steps', 'small steps, said between two calls'),
    ('pages', 'of your yeses on a page, to words that stand there'),
    ('closed', 'are closed, by a commit or your own word'))
FIGURE = re.compile(r'(?<![\w.])(?:about |some |around |~)?\$?\d[\d.,]*\s?(?:%|[KM]\b|[KMG]B\b|(?:thousand |million )?(?:tokens|minutes?|hours?|seconds?|days?|characters|lines|parts|messages|programs|tests|points|dollars|megabytes|times|min|h|s|ms)\b)|\ban hour\b|\bhalf an hour\b', re.I)
POINT = re.compile(r'\b[0-9a-f]{8}-[0-9a-f]{4}\.\d+\b')
PROMISE = re.compile(r"\b(I['’]ll|I will|I shall|you['’]ll (?:get|have|see|hear|find)|you(?: will)? get\b|comes? back to you|come to you|waits? for your|needs? your|(?:your|with your) (?:go|yes|word)\b|next time|later today|from now on)", re.I)
LATER = re.compile(r"\b(?:you['’]ll|to you|bring you|tell you|send you|give you|show you|later|next|after|when|once|until|goes? into)\b", re.I)
LISTED = re.compile(r"\b(?:on|to|onto|in|into) (?:the|my|our|your|its) (?:\w+[ -])?(?:list|line|queue|ledger|plan|backlog|boot note|record)\b|\b(?:in|into|to|onto) PLAN\b|\bPLAN (?:now )?(?:lists|has|carries|holds|names)\b|\b(?:queue|held|ledger|plan) (?:items?|lines?|rows?|list)\b|\b(?:listed|lists|queued|filed|noted|parked|recorded|written down|on record)\b|\b(?:open(?:ed)?|added|wrote) (?:an? |the )?(?:\w+ )?(?:item|row|entry|line)\b", re.I)
TO_WRITE = re.compile(r'\b(?:record|write|note|list|file|add|put|log|queue|remember|keep|document|entry|rule|skill)\b', re.I)
LAUNCHED = re.compile(r"\b(?:launched|started|resumed|sent (?:a|the|out)|armed|(?:is|are) (?:now )?running)\b", re.I)
BACK = re.compile(r"\W*(?:it|its|that|this|they|their|these|those|both|he|his|she|then|the (?:first|second|third|other|latter|rest)|one|two|each)\b(?! of you)", re.I)
EMPTY = set("""that this with what when where which while have your will would could should there here then than them they these those some about just into from
    does done doing going make made need want like also very much more most such only been being were their well okay yeah sure please think know same other thing
    things right good gets getting give let's don't can't won't it's that's i'm i'll we're you're didn't isn't doesn't what's there's really already still again""".split())
POINTS = re.compile(r"\b(?:it|its|that|this|they|them|their|those|these|there|he|him|his|one|ones|both|same|so)\b", re.I)
OBJECT = re.compile(r"\b(?:say|tell me|shout) (?:so )?if\b|\bunless you\b|\bif you (?:object|disagree|read it|see it|mind|['’]d rather|would rather)\b", re.I)
GO = re.compile(r'\b(?:go|yes|launch\w*|start\w*)\b', re.I)
THING = re.compile(r'\b(?:batch|item|run|phase|rung|stage|step|part|wave)\s\d+[A-Za-z]?\b|\b[RPF]-\d+\b', re.I)
BEGUN = re.compile(r"\b(?:is|are|I['’]m|it['’]s|I am)\s+(?:now |still |already |just )?(?!going|coming|waiting|leaving|keeping)\w+ing\b|\b(?:I['’]ve|I have|have|it['’]s|has|is|are)\s+(?:now |just |already )?(?:started|launched|sent|asked|told)\b|\b(?:is|are) (?:out|on it|at work|under ?way)\b|\b(?:also|now) (?:runs|looks|writes|counts|checks|reads)\b", re.I)
NUMBERED = re.compile(r'\W{0,4}(?:options? )?\d{1,2}[.):]', re.I)
WITHDRAWN = re.compile(r"\bnever ?mind\b|\bforget (?:it|that|about|the)\b|\bscratch that\b|\bdrop (?:it|that|this|the)\b|\b(?:do not|don['’]t) (?:do|need|bother|want)\b|\bnot (?:needed|necessary)\b|\bno longer\b|\bcancel|\bwithdraw|\bI take (?:it|that) back\b|\bcall(?:ed)? off\b", re.I)
NOT_FIRM = {'conditional', 'uncertain', 'deferred', 'negative', 'alloNegative'}


def cut(text, n):
    text = ' '.join(text.split())
    return text if len(text) <= n else text[:n * 2 // 3] + ' [...] ' + text[-n // 3:]


def telling(text):
    """The words of a text that name something: "Do you want them there?" has none."""
    return {w for w in re.findall(r"[a-z0-9][\w'.-]*[a-z0-9]|\d", text.lower().replace('’', "'")) if (len(w) > 3 or w[0].isdigit()) and w not in EMPTY}


def rare(text):
    return {w for w, _, _ in B.words_of(text) if len(w) > 4}


@functools.lru_cache(None)
def commits():
    """[(commit, its time in UTC, its message)] of main, the oldest first."""
    log = B.lenses.git('log', 'origin/main', '--since=2026-08-01', '--format=%h%x09%cI%x09%B%x00').stdout.decode()
    L = [x.strip('\n').split('\t', 2) for x in log.split('\0') if x.strip()]
    return [(h, W.lenses.iso(datetime.datetime.fromisoformat(t).timestamp()), text) for h, t, text in reversed(L)]


@functools.lru_cache(None)
def interim():
    """The coordinator's texts between two calls: a promise there is mostly about the next minute, and the turn's last text says what came of it."""
    return {B.bare(r['id']) for part in W.everything()[0] for r in W.rows(part) if r['kind'] == 'coordinator' and not r.get('final', True)}


@functools.lru_cache(None)
def named():
    """{point: (commit, time)}: a commit closes the points that its own message names in a line "Closes: 776a5446-c482.1, ...". It can't
    be told from the talk which commit belongs to a line, so nothing else about a commit closes one."""
    return {i: (h, t) for h, t, text in commits() for line in re.findall(r'^closes:? (.*)$', text, re.M | re.I) for i in POINT.findall(line)}


def on_page(p):
    """A yes on a page that leads to no more than the words of the page."""
    return p['act'] == 'accept' and any(t.get('how') == 'page' for t in p.get('to', ())) and not any(t.get('id') for t in p['to'])


def finds_fault(M, p):
    """Whether a point's act says that something went wrong. By that a script tells, in the lens "across", what was not kept from what was
    finished: both stand under "to" there."""
    return p['act'] in ('reject', 'retract') or bool({'negative', 'alloNegative'} & set(p['more'])) or M.who(p['id']) == 'curator' and p['act'] in ('question', 'request')


def tied(lines):
    """{point: {"to" or "restates" or "replaces": [ties to points of earlier parts]}}, out of the lines of the lens "across". A tie is {"id",
    "judged", "by"}, as across.py says. Those that were judged wrong are left out."""
    return {'%s.%d' % (x['id'], y['n']): {k: [t for t in v if t.get('judged') != 'wrong'] for k, v in y.items() if k != 'n'} for x in lines for y in x['points']}


def became(M, p, ties):
    """[(the word for it, the other point, whether it is sure)] in order of time: all that a tie joins to a point, or to one that says the same,
    within its part and over the parts. The words are about the thing itself, not about the one point, since it may have been said a dozen times.
    Not sure is what only a tie leads to that was judged half right, or one of --rules that nobody has judged, and what hangs on such a thing."""
    sure = lambda t: t.get('judged') == 'right' or 'judged' not in t and 'by' not in t
    led, came = lambda q, link: [(M.points[t['id']], sure(t)) for t in ties.get(q['id'], {}).get(link, ()) if t['id'] in M.points], collections.defaultdict(list)
    for i, x in ties.items():
        for link, L in x.items():
            for t in L if i in M.points else ():
                came[t['id']].append((link, M.points[i], sure(t)))

    def said(most):
        """All that say the same as p; without `most`, those that only sure ties lead to."""
        out, todo = {}, [p]
        while todo:
            q = todo.pop()
            if q['id'] not in out:
                out[q['id']] = q
                near = M.leads(q, 'restates') + [x for link, x in M.came[q['id']] if link == 'restates']
                near += [x for x, ok in led(q, 'restates') if ok or most] + [x for link, x, ok in came[q['id']] if link == 'restates' and (ok or most)]
                todo += [x for x in near if M.who(x['id']) == M.who(p['id'])]
        return out
    firm, same, out = said(False), said(True), {}

    def say(word, q, ok):
        if q['id'] not in same and (q['id'] not in out or ok and not out[q['id']][2]):
            out[q['id']] = (word, q, ok)
    for q in same.values():
        here = q['id'] in firm
        for x, ok in [(x, True) for x in M.leads(q, 'replaces')] + led(q, 'replaces'):
            say('held before, and this took its place', x, here and ok)
        for link, x, ok in came[q['id']] + [(link, x, True) for link, x in M.came[q['id']] if link == 'replaces']:
            if link == 'replaces':
                say('took its place', x, here and ok)
            elif link == 'to':
                say('shows that it was not kept' if finds_fault(M, x) else 'says that it is finished', x, here and ok)
        for t, ok in led(q, 'to'):
            say('had been agreed, and was not kept' if finds_fault(M, q) else 'the wish or promise that this finishes', t, here and ok)
        for link, x in M.came[q['id']]:                     # what the other said to it at once
            if link == 'to' and M.who(x['id']) != M.who(q['id']):
                word = 'said to be done' if I.DONE in x['more'] else {'promise': 'taken on', 'accept': 'agreed to', 'decide': 'settled by the coordinator', 'retract': 'admitted', 'reject': 'refused'}.get(x['act'])
                if word and not (word == 'settled by the coordinator' and M.who(x['id']) == 'curator'):
                    say(word, x, here)
    out.update({i: ('this point' if i == p['id'] else 'the same, said before' if M.ts(q) < M.ts(p) else 'said again', q, i in firm) for i, q in same.items()})
    return sorted(out.values(), key=lambda x: (M.ts(x[1]), x[1].get('at') or [0]))


class Marks:
    """The points of one reading, for the whole conversation or some parts, with every place led to the point that stands there."""

    def __init__(self, tag, parts=None):
        self.text, self.points, self.episodes, self.names, self.read, self.parts = {t.id: t for t in B.texts()}, {}, {}, [], {}, parts or W.everything()[0]
        self.tag, self.said = tag, {}
        for part in self.parts:
            points, episodes, names, read = A.steps(tag, part) if A.name_of(tag) is None else A.load(A.name_of(tag), part)
            self.points.update(points)
            self.episodes.update(episodes)
            self.names += names
            for i, act in read.items():
                self.read.setdefault(i, act)
        when = lambda x: (self.text[B.bare(x['id'])].ts, x.get('at') or [0], A.number(x['id']))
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

    def clear(self, p):
        """The words of a point, and in brackets the sentence before if they go back to it: "They get replaced on Monday" says nothing."""
        text, a = self.text[B.bare(p['id'])].text, p['at'][0]
        head = text[:a].rstrip()
        if len(self.words(p)) > 160 or not head or not BACK.match(self.words(p)):
            return self.words(p)
        start = max([m.end() for m in re.finditer(r'[.?!:]["*)”]*\s+|\n+(?:[-•*]|\d+\.)?\s*', head[:-1])], default=0)
        return '[%s] %s' % (cut(head[start:], 140), self.words(p))

    def gloss(self, p):
        """The reader's sentence on a point, out of the file that holds the glosses alone, or "" where they aren't kept."""
        if 'says' in p:
            return p['says']
        part = self.text[B.bare(p['id'])].part
        if part not in self.said:
            self.said[part] = {} if A.name_of(self.tag) is None else A.glosses(A.name_of(self.tag), W.everything()[0][part])
        return self.said[part].get(p['id'], '')

    def meant(self, p, n=10 ** 6):
        """The gloss in brackets, where the words of a point say too little by themselves or don't fit into n characters; else nothing.
        In a worker's context the room is short, and a line that is cut there gives more of its own words instead."""
        words = ' '.join(self.clear(p).split())
        known = len(telling(words))
        gloss = self.gloss(p) if len(words) > n or known < 2 or known < 3 and POINTS.search(words) else ''
        return ' (gloss: %s)' % gloss if gloss else ''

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

    @functools.cached_property
    def across(self):
        """({point: its ties to earlier parts}, {matter that was read: its topics, what holds, ...}) out of the lens "across"; two empty ones without it."""
        path = A.home() + '/across/matters.json'
        if A.name_of(self.tag) is None or not os.path.exists(path):
            return {}, {}
        with open(path) as f:
            return tied(x for part in W.everything()[0] for x in A.stored('across', part) or ()), json.load(f)

    # ---- what waits ----

    def waits(self, p):
        """Whether something is still owed once this was said."""
        act, more, to = p['act'], p['more'], self.leads(p)
        if self.who(p['id']) == 'coordinator':
            return act == 'promise' or act == 'accept' and any(self.who(q['id']) == 'curator' and q['act'] in ('request', 'suggest', 'accept', 'decide') for q in to)
        if act in ('question', 'request', 'suggest', 'decide') or 'standing' in more or 'autoNegative' in more:
            return True
        theirs = [dict(q, act='question') if self.asks_made(q) else q for q in to if self.who(q['id']) == 'coordinator']
        if act == 'accept':             # a yes to work that is done, or to a sentence, asks for nothing more; what a script made a point of may have been an offer
            return not theirs or any((q['act'] in ('offer', 'suggest', 'question') or q.get('made') and 'alloPositive' not in more) and I.DONE not in q['more'] for q in theirs)
        if act == 'reject':             # a no to an offer closes it. What they correct else has to reach the record, also where the coordinator has admitted it
            return not theirs or any(q['act'] not in ('offer', 'suggest', 'question') for q in theirs)
        return False

    def asks_made(self, q):
        """An ask of the coordinator's that no reader had marked: a script made the point, since the curator speaks to it."""
        return bool(q.get('made')) and self.words(q).rstrip(' *"').endswith('?')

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
            if his and r['act'] == 'retract':           # mostly a slip of the tongue that they put right, and then the thing is wanted still
                said += [(self.ts(r), 'taken back', r['id'])] * bool(WITHDRAWN.search(self.words(r)))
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

    def only_listed(self, q, p):
        """Whether finished work was no more than putting the thing on a list. For a correction, a rule or a wish to write it down that is all."""
        wanted = ' '.join(self.words(x) for x in [p] + (self.leads(p) if p['act'] == 'accept' else []))
        return bool(LISTED.search(self.words(q))) and not (p['act'] in ('reject', 'decide') or 'standing' in p['more'] or LISTED.search(wanted) or TO_WRITE.search(wanted))

    def claim(self, p):
        """(state, the ID that shows it) of what isn't closed: the last word that leads to this very point, or for a yes to the offer that it
        takes. What leads to a point that says the same thing again is a hint, since a later go took the two for one."""
        his, now = self.who(p['id']) == 'curator', ('open', '')
        came = {q['id']: q for link, q in self.came[p['id']] if link == 'to'}
        if his and p['act'] == 'accept':
            came.update({q['id']: q for on in self.leads(p) if on['act'] in ('offer', 'suggest') for link, q in self.came[on['id']] if link == 'to' and self.ts(q) > self.ts(p)})
        for q in sorted(came.values(), key=self.ts):
            if q['id'] == p['id']:
                continue
            if self.who(q['id']) == 'curator':
                now = ('put off', q['id']) if 'deferred' in q['more'] else ('refused', q['id']) if q['act'] == 'reject' and not his else now
                continue
            if I.DONE in q['more']:
                now = ('written down' if self.only_listed(q, p) else 'said to be done', q['id'])
            elif q['act'] == 'retract' and p['act'] == 'reject':
                now = ('admitted', q['id'])
            elif q['act'] == 'answer' or q['act'] == 'retract' and p['act'] == 'question' or p['act'] == 'question' and q['act'] in ('suggest', 'offer', 'decide', 'inform'):
                now = ('answered' if self.wants_words(p) else 'words only', q['id'])
            elif q['act'] == 'reject':              # the other half of an answer that takes a part on
                now = now if now[0] == 'taken on' and B.bare(now[1]) == B.bare(q['id']) else ('refused', q['id'])
            elif 'deferred' in q['more']:           # a part that is put off, in the text that takes on or answers the rest, puts off that part alone
                now = now if now[0] in ('taken on', *SAID) and B.bare(now[1]) == B.bare(q['id']) else ('put off', q['id'])
            elif q['act'] in ('accept', 'promise') and (now[0] not in SAID or now[0] == 'refused' and B.bare(now[1]) == B.bare(q['id'])):
                now = ('taken on', q['id'])
            if now[1] == q['id'] and now[0] in SAID:
                again = [r['id'] for r in self.by_curator(q) if 'alloNegative' in r['more'] or now[0] != 'answered' and (r['act'] == 'reject' or 'negative' in r['more'])]          # what they find wrong in an answer waits by itself
                now = ('open again', again[-1]) if again else now
        return now

    def state(self, p):
        return self.closing(p) or self.claim(p)

    def owed(self):
        """[(state, what shows it, the point, the points that say it again)] of all that waits, oldest first. Of points that say the same
        thing again the earliest stands for all; but one that is closed or said to be done stands for itself, since that they are the same
        is a later go's find. Only a question counts as answered with its repetition: there no more than words are at stake."""
        out, done = [], set()
        for i, p in self.points.items():
            if i in done or not self.waits(p):
                continue
            group = [(*self.state(q), q) for q in self.same(p) if self.waits(q)]
            done |= {q['id'] for _, _, q in group}
            answered = [x for x in group if x[0] == 'answered']
            kinds = [[x for x in group if x[0] in CLOSED], answered + [x for x in group if x[0] in ('open', 'taken on') and self.wants_words(x[2])] if answered else []]
            kinds.append([x for x in group if x[0] in SAID and not any(x is y for k in kinds for y in k)])
            for some in kinds + [[x for x in group if not any(x is y for k in kinds for y in k)]]:
                if some:
                    first = some[0]
                    if some[0][0] not in CLOSED + SAID:     # what the last of them came to, with the words of the first
                        first = (*max(some, key=lambda x: (x[0] != 'open', self.ts(x[2])))[:2], min((x[2] for x in some), key=self.ts))
                    out.append((*first, [q['id'] for _, _, q in some if q is not first[2]]))
        return sorted(out, key=lambda x: (self.ts(x[2]), x[2].get('at') or [0]))

    def small(self, p):
        """A step of the coordinator's own, said between two calls while it worked, and later a text that ended the turn; or a bare yes."""
        i = B.bare(p['id'])
        if self.who(p['id']) == 'coordinator' and len(self.words(p).split()) < 4 and self.leads(p):         # "Agreed", "Noted"
            return True
        return self.who(p['id']) == 'coordinator' and i in interim() and 'deferred' not in p['more'] and not LATER.search(self.words(p)) and self.ts(p) < self.last_said

    @functools.cached_property
    def last_said(self):
        return max((t.ts for t in self.text.values() if t.who == 'coordinator' and t.id not in interim()), default='')

    def entries(self):
        """[(group, the line of owed(), the lines that hang on it)], oldest first: what the curator reads as one thing. A promise hangs on
        the wish or the earlier promise that it takes on. The group says what can be done with it: GROUPS are shown, FOLDED are counted."""
        L = self.owed()
        node, home = {x[2]['id']: x for x in L}, {i: x[2]['id'] for x in L for i in (x[2]['id'], *x[3])}
        above, below = {}, collections.defaultdict(list)
        place = lambda p: (self.ts(p), p.get('at') or [0])
        for s, by, p, again in L:
            if self.who(p['id']) == 'coordinator' and s not in CLOSED:
                up = [q for i in (p['id'], *again) for q in self.leads(self.points[i])]
                up += [r for q in up if q['act'] in ('offer', 'suggest') for r in self.by_curator(q) if r['act'] == 'accept']          # a promise that takes up an offer keeps the yes to it
                up = [node[home[q['id']]] for q in up if q['id'] in home]
                up = [x for x in up if x[0] not in CLOSED and place(x[2]) < place(p)]
                if up:
                    above[p['id']] = min(up, key=lambda x: x[0] in SAID)[2]['id']          # rather the one that is still open
        for i in node:
            top = i
            while top in above:
                top = above[top]
            if top != i:
                below[top].append(node[i])
        out = [(self.group(x, below[i]), x, below[i]) for i, x in node.items() if i not in above]
        fault = {x[1] for g, x, under in out if g == 'again'} | {y[1] for g, x, under in out if g == 'again' for y in under if y[0] == 'open again'}
        return [x for x in out if not (x[1][2]['id'] in fault and x[0] == 'record' and not x[2])]          # the fault stands with what it found wrong

    @functools.cached_property
    def finished(self):
        """{subject: the coordinator's points of finished work}, by the readers' words for it"""
        out = collections.defaultdict(list)
        for q in self.points.values():
            if I.DONE in q['more'] and self.who(q['id']) == 'coordinator':
                out[q['subject'].lower()].append(q)
        return out

    def reported(self, p):
        """The finished work on the same subject within a day after a thing that was under way ("the scout is out"), or None. It is a guess, so
        it moves the line down the list and never off it. What is only planned ("goes into the next batch") isn't guessed at."""
        if self.who(p['id']) != 'coordinator' or 'deferred' in p['more'] or not BEGUN.search(self.words(p)):
            return None
        return next((q for q in self.finished.get(p['subject'].lower(), ()) if 0 < W.seconds(self.ts(q)) - W.seconds(self.ts(p)) < 86400), None)

    def left(self, x, below):
        """(the promises on an entry that nobody says are done, those of them that are still to come by the order of the talk). What was promised
        before the word that the wish is done may be meant by it, and so may something under way on whose subject there was finished work."""
        state, by, p, _ = x
        left = [y for y in below if y[0] not in CLOSED + SAID and not self.small(y[2])]
        return left, [y for y in left if not self.reported(y[2]) and not (state in SAID and by in self.points and self.ts(y[2]) < self.ts(self.points[by]))]

    def group(self, x, below):
        state, by, p, _ = x
        left, later = self.left(x, below)
        his = self.who(p['id']) == 'curator'
        if state in CLOSED:
            return 'closed'
        if state == 'open again' or any(y[0] == 'open again' for y in left):
            return 'again'
        if state == 'open' and not his and self.reported(p) and not later:
            return 'perhaps'
        if left and not later:
            return 'perhaps'
        if left and state != 'open':
            return 'later' if all(y[0] == 'put off' or 'deferred' in y[2]['more'] for y in left) and state != 'taken on' else 'promised'
        if state in SAID:
            return 'record' if state == 'admitted' else 'refused' if state == 'refused' else 'answered' if state == 'answered' else 'said'
        if state == 'put off' or not his and 'deferred' in p['more']:
            return 'later'
        if not his:
            return 'steps' if self.small(p) else 'promised'
        if state == 'open' and on_page(p):
            return 'pages'
        if state == 'words only' or state == 'taken on' and below and all(y[0] in CLOSED + SAID for y in below):
            return 'perhaps'
        if state in ('taken on', 'written down'):
            return 'promised'
        return 'record' if p['act'] in ('reject', 'decide', 'inform') and 'autoNegative' not in p['more'] else 'asked'

    def hints(self, p):
        """What may bear on an open point and is no proof: [(what, ID)]. A person or an agent looks at it; no state comes from it."""
        out = [('perhaps taken back', r['id']) for r in self.by_curator(p, 'retracts') + self.by_curator(p) if r['act'] == 'retract' and self.who(p['id']) == 'curator' and not self.closing(p)]
        out += [('perhaps replaced', q['id']) for g in self.same(p) for link, q in self.came[g['id']] if link == 'replaces' and self.who(q['id']) == 'curator']
        for g in self.same(p):
            s, by = self.claim(g) if g is not p else ('', '')
            if s in SAID:
                out.append(('%s, if %s says the same' % (s, g['id']), by))
        if self.reported(p):
            out.append(('later there was said to be done, on the same subject', self.reported(p)['id']))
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
        """(what became of an offer, the ID that shows it), up to a moment. What the curator said last to this very offer counts. A yes to
        other words of the same text, and what they said later to an offer that says the same, are told with a "perhaps" and an "if"."""
        def word(r):
            return 'put off' if 'deferred' in r['more'] else ('covered, on a condition' if 'conditional' in r['more'] else 'covered') if r['act'] == 'accept' else 'refused' if r['act'] == 'reject' else ''
        said = [r for x in self.twins(q) for r in self.by_curator(x) if self.ts(r) <= until]
        for r in reversed(said):
            if word(r):
                return word(r), r['id']
        if said:            # an order leads to what set it off, which may be the offer that it takes up, or no more than words of it
            order = [r['id'] for r in said if r['act'] == 'request']
            return ('perhaps covered, by an order that goes back to it', order[-1]) if order else ('spoken to, without a yes or a no', said[-1]['id'])
        beside = [r for r in self.yes_to[B.bare(q['id'])] if self.ts(r) <= until and not any(B.bare(x['id']) == B.bare(q['id']) and x['act'] in ('offer', 'suggest') for x in self.leads(r))]
        if beside:
            return 'perhaps covered, the yes leads to other words of this text', beside[0]['id']
        same = sorted(((self.ts(r), word(r), x['id'], r['id']) for x in self.same(q) if x is not q for r in self.by_curator(x) if word(r) and self.ts(r) <= until), reverse=True)
        for ts, what, x, r in same:
            return ('no word on it; %s, if it is the same offer as %s' if ts > self.ts(q) else 'put again after it was %s, if it is the same offer as %s') % (what, x), r
        return 'untouched', ''

    def twins(self, q):
        """An offer, and the question beside it in the same text that asks for the word on it: "I could stop it. Do you want me to?\""""
        return [q] + [x for x in self.by[B.bare(q['id'])] if x is not q and x['subject'] == q['subject'] and self.asks_made(x)]

    @functools.cached_property
    def yes_to(self):
        """{text of the coordinator's: the curator's yeses that lead to words of it}"""
        out = collections.defaultdict(list)
        for p in self.points.values():
            if p['act'] == 'accept' and self.who(p['id']) == 'curator':
                for i in dict.fromkeys(B.bare(t['id']) for t in p.get('to', ()) if t.get('id')):
                    out[i].append(p)
        return out

    def yes(self, p):
        """The offers and listed ways that a yes leads to, and every other offer that stands in the text that it answers or in the ten texts
        before it, each with its fate at that moment."""
        covered = [t for t in self.leads(p) if t['act'] in ('offer', 'suggest', 'question')]
        near = {t.id for t in [t for t in self.text.values() if t.who == 'coordinator' and t.ts < self.ts(p)][-10:]} | {B.bare(t['id']) for t in p.get('to', ()) if t.get('id')}
        return covered, [(*self.fate(q, self.ts(p)), q) for i, q in self.points.items() if B.bare(i) in near and q['act'] == 'offer' and q not in covered]

    def way(self, p):
        """The listed way that a yes, or the words that it answers, name by a number alone ("Recommendation: 2."): (text, range) of the
        latest item of that number in the text that is answered or in the six before it, or None."""
        for words, texts in [(self.words(p), None)] + [(self.words(q), q) for q in self.leads(p)]:
            m = re.search(r'\b(?:options?|ways?|number|variant)\s*#?(\d{1,2})\b', words, re.I) or re.search(r'recommend\w*[^\w\n]*(?:is |to take |to go with )?[^\w\n]*(\d{1,2})\b', words, re.I) or re.fullmatch(r'\W*(\d{1,2})\W*', words)
            if not m or len(words) > 400:
                continue
            for t in reversed([t for t in self.text.values() if t.who == 'coordinator' and t.ts < self.ts(p)][-6:]):
                items = list(re.finditer(r'^[ \t]*(?:[-*] )?\W{0,3}(?:options? )?%s(?:[.):]|\*\*)[^\n]*(?:\n[ \t]+[^\n]+)*' % m[1], t.text, re.M | re.I))
                if items and not any(B.bare(q['id']) == t.id and B.over(q['at'], items[-1].span()) > 40 for q in self.leads(p)):
                    return t.id, list(items[-1].span())
        return None

    def got(self, p):
        """Whether the curator has said something to it, or later to one that says the same."""
        return any(self.by_curator(x) for x in self.twins(p)) or any(self.ts(r) > self.ts(p) for x in self.same(p) for r in self.by_curator(x))

    def unanswered(self):
        """The coordinator's offers, questions and suggestions that nothing of the curator's leads to. One that was put again counts as
        spoken to if they said something later to any of the same. Of listed ways none waits once one is chosen."""
        got = self.got
        ways = collections.defaultdict(set)         # {text: the subjects of the ways that they chose or refused there}
        for r in self.points.values():
            for q in self.leads(r) if r['act'] in ('accept', 'reject') and self.who(r['id']) == 'curator' else ():
                if q['act'] in ('offer', 'suggest'):
                    ways[B.bare(q['id'])] |= {q['subject'], r['subject'], *(['a number'] * bool(NUMBERED.match(self.words(q)))), *(['a way'] * (q['act'] == 'suggest'))} if r['act'] == 'accept' else set()

        def settled(p):
            """A listed way beside the chosen one, or the question above the ways, if the text asks but one."""
            text = B.bare(p['id'])
            if p['act'] == 'suggest':
                return p['subject'] in ways[text] or 'a number' in ways[text] and bool(NUMBERED.match(self.words(p)))
            return p['act'] == 'question' and 'a way' in ways[text] and sum(x['act'] == 'question' for x in self.by[text]) == 1
        return [p for i, p in self.points.items() if self.who(i) == 'coordinator' and p['act'] in ('offer', 'question', 'suggest') and not got(p) and not settled(p)]

    def for_curator(self):
        """What waits for a word of the curator's: put off, settled alone, offered, asked or suggested, and they have said nothing to it, or
        nothing to an offer that is a yes or a no."""
        spoken = [p for p in self.points.values() if p['act'] == 'offer' and self.who(p['id']) == 'coordinator' and self.fate(p)[0].startswith(('put off', 'spoken to', 'perhaps covered, by an order'))]
        alone = [p for p in self.points.values() if self.who(p['id']) == 'coordinator' and (p['act'] == 'decide' or 'deferred' in p['more']) and p['act'] != 'promise' and not self.got(p)]
        return sorted({p['id']: p for p in alone + spoken + self.unanswered()}.values(), key=self.ts)

    def invites(self, p):
        """Whether the sentence of what the coordinator settled, or the one beside it in the same paragraph, asks for an objection."""
        text, (a, b) = self.text[B.bare(p['id'])].text, p['at']
        a, b = max(text.rfind('\n', 0, a) + 1, a - 300), min([x for x in (text.find('\n', b), b + 300) if x >= 0] + [len(text)])
        return bool(OBJECT.search(text[a:b]))

    def asks(self, fits=lambda p: True):
        """for_curator() for the eye: [(the kind, the latest of those that say the same, the others)], the latest first within a kind, since an
        ask of an hour ago is likelier to wait still than one of the morning. "passed over": a way or a step out of a text that they spoke to."""
        kinds, done, out = {'offer': 'offered', 'question': 'asked', 'suggest': 'suggested', 'decide': 'settled alone'}, set(), []
        for p in reversed([p for p in self.for_curator() if fits(p)]):
            if p['id'] not in done:
                group = [q for q in self.same(p) if q['id'] != p['id']]
                done |= {q['id'] for q in group}
                since = [q for link, q in self.came[p['id']] if link == 'to' and self.who(q['id']) == 'coordinator' and (q['act'] in ('decide', 'answer', 'inform') or I.DONE in q['more']) and self.ts(q) > self.ts(p)]
                if self.by_curator(p) and any(I.DONE in q['more'] for q in since):          # they spoke to it, and it was carried out
                    continue
                kind = 'settled, if you don\'t object' if p['act'] == 'decide' and 'deferred' not in p['more'] and self.invites(p) else 'settled alone' if since and p['act'] in ('offer', 'question', 'suggest') and not self.by_curator(p) else 'put off' if 'deferred' in p['more'] and p['act'] != 'offer' else kinds.get(p['act'], p['act'])
                out.append(('passed over' if kind == 'suggested' and B.bare(p['id']) in self.spoken_to else kind, p, [q['id'] for q in group]))
        choice = collections.defaultdict(list)          # ways of one text on one subject, and none is chosen: one thing to decide
        for x in out:
            if x[0] == 'suggested':
                choice[B.bare(x[1]['id']), x[1]['subject']].append(x)
        for (text, _), some in choice.items():
            if len(some) > 1:
                some = sorted((x[1] for x in some), key=lambda p: p['at'])
                out = [x for x in out if x[0] != 'suggested' or not any(x[1] is p for p in some)] + [('a choice, %d ways' % len(some), some[0], [p['id'] for p in some[1:]])]
        out = [('offered, and you put it off' if kind == 'offered' and self.fate(p)[0] == 'put off' else kind, p, again) for kind, p, again in out]
        order = ('offered', 'asked', "settled, if you don't object", 'suggested', 'settled alone', 'offered, and you put it off', 'put off', 'passed over')
        return sorted(out, key=lambda x: order.index(x[0]) if x[0] in order else 1)

    @functools.cached_property
    def spoken_to(self):
        """The coordinator's texts that a point of the curator's leads to."""
        return {B.bare(t['id']) for p in self.points.values() if self.who(p['id']) == 'curator' for t in p.get('to', ()) if t.get('id')}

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


@functools.lru_cache(None)
def started():
    """({a message of the curator's: [the calls until their next one that started a worker or set one to work again]}, {call: [its workers]})"""
    calls, by = collections.defaultdict(list), collections.defaultdict(list)
    for part in W.everything()[0]:
        on = None
        for r in W.rows(part):
            if r['kind'] == 'curator':
                on = B.bare(r['id'])
            elif on and r['kind'] == 'call' and r['tool'] in ('Agent', 'Task', 'Workflow', 'SendMessage'):
                calls[on].append((r['id'], r['text']))
    for w in W.workers('2000-01-01', '2999-12-31'):
        by[w.get('id')].append(w)
    return calls, by


def launches(i):
    """The workers and runs that were started between a message of the curator's and their next one: (ID, what it says, [the workers' IDs])."""
    calls, by = started()
    return [(c, text if not by.get(c) or text not in ('Workflow', '') else 'workflow %s: %s' % (by[c][0].get('runId', ''), ' / '.join(dict.fromkeys(w.get('description') or '' for w in by[c]))), [w['agentId'] for w in by.get(c, ()) if w.get('agentId')]) for c, text in calls.get(i, ())]


# ---- what is printed ----

def near(M, p, until):
    """The commits between a point and a moment, or three days, that share two rare words with it: to look at, no proof."""
    mine, end = rare(' '.join([M.words(p), M.gloss(p), p['subject']])), until or W.lenses.iso(W.seconds(M.ts(p)) + 3 * 86400)
    found = [(len(rare(text.split('\n')[0]) & mine), h, t, text.split('\n')[0]) for h, t, text in commits() if M.ts(p) < t < end]
    return [x[1:] for x in sorted(found, key=lambda x: -x[0]) if x[0] > 1][:2]


class Print:
    def __init__(self, M, n=300, gloss=False):
        self.M, self.n, self.by_gloss = M, n, gloss

    def stamp(self, p):
        return self.M.ts(p)[5:16].replace('T', ' ')

    def words(self, p, n=None):
        n = n or self.n
        return self.M.gloss(p) or cut(self.M.words(p), n) if self.by_gloss else '"%s"%s' % (cut(self.M.clear(p), n), self.M.meant(p, n))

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


LONG = 60           # entries: more than that is some forty screens of a phone


def show_map(M, S, of, waits):
    """What is owed over more than one context, or on a day with very many entries, as a line for each matter: a list of hundreds is read by
    nobody. One step leads down."""
    short = dict(again='found wrong again', promised='promised', asked='asked for, no word on it', later='put off', perhaps='perhaps done', record='corrected or settled')
    rows = collections.OrderedDict()
    for g, _ in GROUPS:
        for x in of[g]:
            rows.setdefault(x[1][2].get('episode') or x[1][2]['id'], []).append(x)
    day = ''
    for i, L in sorted(rows.items(), key=lambda x: max(M.ts(y[1][2]) for y in x[1]), reverse=True):
        ts = max(M.ts(x[1][2]) for x in L)
        if ts[:10] != day:
            day = ts[:10]
            print('\n== %s' % day)
        n = collections.Counter(x[0] for x in L)
        print('%s %s: %s' % (i, M.episodes.get(i, {}).get('subject') or L[0][1][2]['subject'], ', '.join('%d %s' % (n[g], short[g]) for g, _ in GROUPS if n[g])))
    print('\n%d matters, the latest first. --owed --matter ID opens one, --owed --in FROM TO a stretch, --owed --whole prints all. It waits for you: %d, by --owed --waits. Left out: %s' % (len(rows), waits, ', '.join('%d %s' % (len(of[g]), title) for g, title in FOLDED if of[g])))


def show_owed(M, S, fits, o):
    """What the coordinator still owes, an entry for each matter. A line stays open until a commit or the curator's word closes it, so what is
    only counted here is open too, unless it says "closed"."""
    E = [(g, x, below) for g, x, below in M.entries() if any(fits(y[2]) for y in (x, *below))]
    if 'json' in o:
        for g, x, below in E:
            for (s, by, p, again), top in [(x, '')] + [(y, x[2]['id']) for y in below]:
                if s not in CLOSED or 'closed' in o or 'all' in o:
                    print(json.dumps(dict(p, state=s, by=by, group=g, under=top, by_words=M.words(M.points[by]) if by in M.points else '', again=again, hints=M.hints(p), who=M.who(p['id']), ts=M.ts(p), words=M.words(p)), ensure_ascii=False))
        return
    of = collections.defaultdict(list)
    for x in E:
        of[x[0]].append(x)
    here = [M.ts(x[2]) for _, x, _ in E]
    print('What the coordinator still owes%s: %d entries in %d groups. "You" is the curator.' % (', %s to %s' % (min(here)[:16].replace('T', ' '), max(here)[:16].replace('T', ' ')) if here else '', sum(len(of[g]) for g, _ in GROUPS), sum(bool(of[g]) for g, _ in GROUPS)))

    asks = collections.defaultdict(list)
    shown = {j for g, x, below in E if g in dict(GROUPS) for y in (x, *below) for j in (y[2]['id'], *y[3], y[1] if y[0] == 'put off' else '')}
    for x in M.asks(fits):
        if shown & {x[1]['id'], *x[2]}:         # it stands above as a promise
            continue
        asks[{'put off': 'later', 'passed over': 'passed', 'settled alone': 'alone', 'suggested': 'alone'}.get(x[0], 'waits')].append(x)
    if (len({M.text[B.bare(x[2]['id'])].part for g, x, _ in E if g in dict(GROUPS)}) > 1 or sum(len(of[g]) for g, _ in GROUPS) > LONG) and not any(k in o for k in ('whole', 'waits', 'about', 'topic', 'matter')):
        return show_map(M, S, of, len(asks['waits']))

    def hang(x, pad):
        """What hangs on an entry: the promises that nobody says are done. The others are counted."""
        s, by, p, again = x
        print('%s%s, %s%s: %s' % (pad, 'promised ' + p['id'] if p['act'] in ('promise', 'accept') else p['id'], S.stamp(p), '' if s in ('open', 'taken on') else ', ' + s, S.words(p)))

    def entry(g, x, below):
        s, by, p, again = x
        mine, (left_, open_) = M.who(p['id']) == 'coordinator', M.left(x, below)
        open_ = open_ or left_
        told = s in SAID and open_              # what is owed is the promise: that the rest was answered or done takes a word, not a line
        print('%s %s %s, %s%s: %s' % (p['id'], S.stamp(p), 'the coordinator' if mine else 'you', '+'.join([p['act'], *p['more']]), '' if s == 'open' else ', %s%s' % (s, ' by ' + by if told else ''), S.words(p)))
        if again:
            print('     said %d times: %s' % (len(again) + 1, ', '.join(again)))
        for line in S.answers(p, 160):
            print(line)
        if mine and not p.get('restates'):
            for q in M.leads(p)[:1]:
                print('     to %s: %s' % ('you, ' + q['id'] if M.who(q['id']) == 'curator' else q['id'], S.words(q, 140)))
        if by and not told and by not in {y[2]['id'] for y in open_}:
            print('     %s by %s' % (s, S.short(by)))
        if s == 'open again':
            for q in [q for q in M.leads(M.points[by]) if M.who(q['id']) == 'coordinator'][:2]:
                print('     which goes back to %s' % S.short(q['id']))
        for y in open_:
            hang(y, '     ')
        rest = collections.Counter('promise%s ' + y[0] if y[0] in SAID + CLOSED else 'earlier promise%s' if any(y is z for z in left_) else 'small step%s' for y in below if not any(y is z for z in open_))
        if rest:
            print('     and %s' % ', '.join('%d %s' % (n, k % ('s' * (n > 1))) for k, n in rest.items()))
        for what, i in M.hints(p) if g in dict(GROUPS) and not open_ else ():
            print('     %s: %s' % (what, S.short(i, 140)))
        for h, t, text in near(M, p, None) if 'commits' in o and s not in CLOSED else ():
            print('     a commit with like words: %s %s %s' % (h, t[5:16].replace('T', ' '), text[:140]))

    def ask(some):
        """What waits for the curator, those of one text below its line."""
        for i, L in by_text(some, lambda x: x[1], lambda x: True):
            if len(L) > 1:
                print('%s %s the coordinator, %d things:' % (i, S.stamp(L[0][1]), len(L)))
            for kind, p, again in L:
                fate, by = M.fate(p) if p['act'] == 'offer' else ('', '')
                if kind.startswith('a choice'):
                    print('%s %s: %s' % ('  .' + p['id'].partition('.')[2] if len(L) > 1 else '%s %s the coordinator,' % (p['id'], S.stamp(p)), kind, ' / '.join(S.words(M.points[j], 120) for j in (p['id'], *again))))
                    continue
                print('%s %s: %s%s%s' % ('  .' + p['id'].partition('.')[2] if len(L) > 1 else '%s %s the coordinator,' % (p['id'], S.stamp(p)), kind, S.words(p), ' (put %d times: %s)' % (len(again) + 1, ', '.join(again)) if again else '', '\n     %s by %s' % (fate, S.short(by, 140)) if by else ''))

    def by_text(L, point, simple):
        """[(text, [x, ...])]: those of one text together, unless one has more to show."""
        out = collections.OrderedDict()
        for x in L:
            i = point(x)['id']
            out.setdefault(B.bare(i) if simple(x) else i, []).append(x)
        return out.items()

    def group(g, title):
        """The entries of a group. Several things of one message that wait alike stand below its line, so that a long dictation is one thing to look at."""
        more = asks['later'] if g == 'later' else ()
        if of[g] or more:
            print('\n== %s (%d)' % (title, len(of[g]) + len(more)))
        for title, L in matters(of[g]) if g == 'promised' else [('', of[g])]:
            if title:
                print('-- %s (%d)' % (title, len(L)))
            things(g, L)
        ask(more)

    def matters(L):
        """[(the matter, its entries)]: the episodes of the talk, so that a long list falls into a few things to think about. Those that have
        one entry alone come last, together."""
        of = collections.OrderedDict()
        for x in L:
            of.setdefault(x[1][2].get('episode'), []).append(x)
        many = [(M.episodes.get(i, {}).get('subject') or some[0][1][2]['subject'], some) for i, some in of.items() if len(some) > 1]
        one = [x for some in of.values() if len(some) == 1 for x in some]
        return many + [('one thing each', one)] * bool(one) if many and len(L) > 7 else [('', L)]

    def things(g, L):
        for i, some in by_text(L, lambda x: x[1][2], lambda x: g in ('asked', 'record') or x[1][0] == 'open' and not x[2]):
            if len(some) == 1:
                entry(*some[0])
                continue
            his = M.who(i) == 'curator'
            print('%s %s %s, %d things%s' % (i, S.stamp(some[0][1][2]), 'you' if his else 'the coordinator', len(some), others(i, some) if his else ':'))
            for _, (s, by, p, again), below in some:
                print('  .%s %s%s: %s%s' % (p['id'].partition('.')[2], '+'.join([p['act'], *p['more']]), '' if s == 'open' else ', %s by %s' % (s, by), S.words(p), ' (said %d times: %s)' % (len(again) + 1, ', '.join(again)) if again else ''))
                for line in S.answers(p, 160) if his else ():
                    print(line)
                for what, j in M.hints(p):
                    print('     %s: %s' % (what, S.short(j, 140)))

    states = {i: s for s, _, p, again in M.owed() for i in (p['id'], *again)}

    def others(i, some):
        """What became of the rest of a message: a thing that nobody took up stands out beside four that were."""
        rest = collections.Counter(states[p['id']] for p in M.by[i] if p['id'] in states and p['id'] not in {x[1][2]['id'] for x in some})
        return '; of the others in this message: %s' % ', '.join('%d %s' % (n, s) for s, n in rest.most_common()) if rest else ''
    for g, title in GROUPS if 'waits' not in o else ():
        group(g, title)
    if asks['waits']:
        print('\n== It waits for you (%d)' % len(asks['waits']))
    ask(asks['waits'])
    if 'waits' in o:
        return
    loose = [(i, at) for i, at in M.loose() if fits(dict(id=i, at=at, act='', more=[], subject=''))]
    sounds = [(i, at) for i, at in M.unheld() if fits(dict(id=i, at=at, act='promise', more=[], subject=''))]
    left = [(g, '%d %s' % (len(of[g]), title)) for g, title in FOLDED if of[g] and g not in o and 'all' not in o]
    left += [('loose', '%d pieces of your words and %d sentences of the coordinator\'s that sound like a promise stand in no mark' % (len(loose), len(sounds)))] * bool((loose or sounds) and 'loose' not in o and 'all' not in o)
    for g, title in (('alone', 'settled by the coordinator, or suggested, without a word of yours'), ('passed', 'ways or steps that it suggested, in texts that you spoke to otherwise')):
        if asks[g] and (g in o or 'all' in o):
            print('\n== %s (%d)' % (title[0].upper() + title[1:], len(asks[g])))
            ask(asks[g])
        elif asks[g]:
            left.append((g, '%d %s' % (len(asks[g]), title)))
    for g, title in FOLDED:
        if g in o or 'all' in o:
            group(g, title[0].upper() + title[1:])
    if (loose or sounds) and ('loose' in o or 'all' in o):
        print('\n== In no mark, for one look (%d)' % (len(loose) + len(sounds)))
        for i, at in sorted(loose + sounds, key=lambda x: (M.text[x[0]].ts, x[1])):
            print('%s %s %s: "%s"' % (i, M.text[i].ts[5:16].replace('T', ' '), 'you' if M.who(i) == 'curator' else 'the coordinator', cut(M.text[i].text[slice(*at)], 300)))
    if left:
        print('\n== Left out here; a line is closed only by a commit or your own word')
        for g, text in left:
            print('%s: --%s' % (text, g))


def quoted(text, pad):
    return '\n'.join(pad + x for x in text.strip().split('\n'))


def show_yes(M, S, fits, which):
    """Each yes with all that a judge of it needs: the whole message, since a doubt or a condition stands beside the yes, and the whole
    text that it answers, since what was agreed stands there and not in the few words that a tie names."""
    turns, told = collections.defaultdict(list), set()
    for p in M.points.values():
        if M.who(p['id']) == 'curator' and fits(p) and (not which or p['id'].startswith(which[0])):
            turns[B.bare(p['id'])].append(p)
    for i, L in turns.items():
        yes, started = [p for p in L if p['act'] == 'accept' or p['act'] == 'request' and any(q['act'] == 'offer' for q in M.leads(p))], launches(i)
        if yes:
            print('=== %s %s, the curator, whole:\n%s' % (i, S.stamp(L[0]), quoted(M.text[i].text, '  ')))
        for p in yes:
            covered = M.yes(p)[0]
            print(' - the %s .%s%s: %s' % ('yes' if p['act'] == 'accept' else 'order, which goes back to an offer,', p['id'].partition('.')[2], ''.join(', ' + x for x in p['more']), S.words(p)))
            for q in covered:
                state, by = M.state(dict(p, act='accept', to=[dict(id=q['id'])]))
                print('   covers: ' + S.line(q, 700))
                if len(covered) > 1:
                    print('      since then, %s%s' % (state, ' by ' + S.short(by) if by else ''))
            way = M.way(p)
            if way:
                print('   the way of that number, %s: "%s"' % (way[0], cut(M.text[way[0]].text[slice(*way[1])], 700)))
            state, by = M.state(p)
            print('   since then: %s%s' % (state, ', by ' + S.short(by) if by else ''))
            for t in p.get('to', ()):
                if t.get('id') not in {q['id'] for q in covered} and M.place(p, t):
                    print('   to: ' + M.place(p, t, 700))
        beside, mine = {}, {q['id'] for p in yes for q in M.yes(p)[0]}
        for p in yes:
            beside.update({q['id']: (fate, by, q) for fate, by, q in M.yes(p)[1] if q['id'] not in mine})
        for fate, by, q in beside.values():
            print(' - beside it, %s%s: %s' % (fate, ' by %s' % S.short(by, 120) if by else '', S.line(q)))
        for t in dict.fromkeys(B.bare(t['id']) for p in yes for t in p.get('to', ()) if t.get('id') and B.bare(t['id']) in M.text):
            if t in told:
                print(' - the text that it answers, %s: above' % t)
            else:
                told.add(t)
                print(' - the text that it answers, %s %s, whole:\n%s' % (t, M.text[t].ts[5:16].replace('T', ' '), quoted(M.text[t].text, '   | ')))
        if started and not yes:
            print('=== no yes in %s %s: %s' % (i, S.stamp(L[0]), ' / '.join(S.words(p, 160) for p in L)[:600]))
        for x, text, agents in started:
            print('   launched: %s %s%s' % (x, text[:200], '; what it was told and what came back: workbench.py --brief %s, --report %s' % (agents[0], agents[0]) if agents else ''))
        if yes or started:
            print()


def on_matter(M, fits):
    """(the curator's points on a matter, the coordinator's): those that fit, and those that a tie joins to one that fits. A bare "yes" names
    no matter, but the offer does; an answer may name none, but its question does."""
    said = lambda p: p['act'] in ('answer', 'promise', 'decide', 'retract', 'offer') or 'deferred' in p['more'] or I.DONE in p['more'] or p['act'] == 'inform' and not p.get('made') and not M.spare(p)
    his = {i: p for i, p in M.points.items() if M.who(i) == 'curator' and fits(p)}
    his.update({p['id']: p for q in list(his.values()) for p in M.by[B.bare(q['id'])] if q.get('episode') and p.get('episode') == q['episode'] and (p['act'] != 'inform' or p['more'])})          # what they say in the same breath
    other = {i: p for i, p in M.points.items() if M.who(i) == 'coordinator' and fits(p) and (said(p) or p['act'] in ('question', 'suggest'))}
    his.update({p['id']: p for q in list(other.values()) for p in M.by_curator(q) if p['act'] in ('accept', 'reject', 'answer') or set(p['more']) & {'alloPositive', 'alloNegative', 'deferred', 'negative'}})
    other.update({q['id']: q for p in his.values() for link, q in M.came[p['id']] if link == 'to' and M.who(q['id']) == 'coordinator' and said(q)})
    return list(his.values()), [q for q in other.values() if not q.get('made')]


def show_context(M, S, fits, length, inside=lambda t: True):
    """The curator's words on a matter in order of time, cut out of the talk and not retold, at a length that is given; between them, as the
    coordinator's, what it answered, found, settled, promised, put off and took back. A worker who gets the one side alone takes a question
    for open that was answered, and an open one for settled. What the coordinator settled, put off and still has to do weighs more than its
    answers, and what is over (an offer that got its yes, a promise that was kept) stands with what ended it and not by itself."""
    from marker import sentence
    his, other = on_matter(M, fits)
    his += [p for i, at in M.loose() for p in [dict(id=i, at=at, act='inform', more=[], subject='')] if fits(p)]
    asked = {i: (s, by) for s, by, p, again in M.owed() for i in (p['id'], *again)}
    state = lambda p: asked.get(p['id'], ('',))[0]
    waiting = {p['id'] for _, p, _ in M.asks()}
    number = lambda i: '.' + i.partition('.')[2]

    def weight(p):
        """2 what a worker has to go by, 1 what helps to understand it, 0 what is over."""
        if p['act'] in ('decide', 'retract') or 'deferred' in p['more'] or p['id'] in waiting and p['act'] != 'suggest':
            return 2
        if p['act'] in ('promise', 'accept'):
            return 2 if state(p) not in CLOSED + SAID and not M.small(p) and not M.reported(p) else 0
        if p['act'] in ('offer', 'question', 'suggest'):
            return 0
        if I.DONE in p['more']:
            return 0 if LAUNCHED.search(M.words(p)) else 2          # that something was launched is over once it has come back
        return 1
    other = [p for p in other if weight(p)]

    def passage(i, L, n, m, c):
        """A message: its words on the matter, ranges that touch joined, and below them what a yes or a no answers and what became of it."""
        if M.who(i) == 'coordinator':
            return coordinators(i, L, c)
        text, runs = M.text[i].text, []
        for a, b in sorted(around(text, p['at']) if p['act'] == 'accept' else p['at'] for p in L):
            if runs and a - runs[-1][1] < 40:
                runs[-1][1] = max(b, runs[-1][1])
            else:
                runs.append([a, b])
        out = ['%s %s, the curator' % (i, S.stamp(L[0])), '  "%s"' % ' [...] '.join(cut(text[a:b], n) for a, b in runs)]
        for p in L:
            out += ['  %s%s' % (number(p['id']), x) for x in [M.meant(p)] if x]
            name = p['id'].partition('.')[2] and '%s %s' % (number(p['id']), '+'.join([p['act'], *(x for x in p['more'] if x in NOT_FIRM | {'standing'})]))
            out += ['  %s%s' % (name, x.strip().replace('to ', ' to ', 1)) for x in S.answers(p, m)]
            way = M.way(p) if p['act'] == 'accept' else None
            out += ['  %s names this way, %s: "%s"' % (name, way[0], cut(M.text[way[0]].text[slice(*way[1])], m))] if way else []
            out += ['  %s: perhaps no longer so, %s' % (number(p['id']), S.short(j, 160)) for what, j in M.hints(p) if what == 'perhaps replaced']
        still = ['%s %s' % (number(p['id']), state(p)) for p in L if p['id'] in asked and state(p) not in CLOSED + SAID and not on_page(p)]
        return '\n'.join(out + ['  still open: ' + ', '.join(still)] * bool(still))

    def coordinators(i, L, c):
        """A text of the coordinator's: the lines of it that hold a point on the matter, whole where they are short enough, each with what the
        coordinator does there. A few words cut out of a line leave open what "it" and "that" are."""
        text, lines = M.text[i].text, collections.OrderedDict()
        for p in L:
            a, b = text.rfind('\n', 0, p['at'][0]) + 1, text.find('\n', p['at'][1])
            b = b if b >= 0 else len(text)
            lines.setdefault((a, b) if b - a <= max(c.values()) else p['id'], []).append(p)
        out = ['%s %s, the coordinator, its own words and not the curator\'s' % (i, S.stamp(L[0]))]
        for k, some in lines.items():
            what = '; '.join(does(p) for p in some)
            out.append('  "%s" %s' % (cut(text[slice(*k)], 10 ** 6) if isinstance(k, tuple) else cut(M.clear(some[0]), c[weight(some[0])]), what) + ('' if isinstance(k, tuple) else M.meant(some[0])))
        return '\n'.join(out)

    def does(p):
        to = [q for q in M.leads(p) if M.who(q['id']) == 'curator']
        name = 'put off' if 'deferred' in p['more'] else 'says it is done' if I.DONE in p['more'] else {'decide': 'settled it alone', 'answer': 'answers', 'promise': 'promises', 'accept': 'agrees', 'retract': 'takes back', 'inform': 'says', 'offer': 'offers', 'question': 'asks'}.get(p['act'], p['act'])
        note = 'no word of the curator\'s on it' if p['id'] in waiting else 'nobody says that it is done' if state(p) in ('open', 'taken on', 'written down') else state(p) if state(p) in ('refused', 'open again') + CLOSED else ''
        newer = next((q['id'] for link, q in M.came[p['id']] if link == 'replaces'), '')
        note = '; '.join(filter(None, [note, 'perhaps no longer so, ' + newer if newer else '']))
        return '%s %s%s%s' % (number(p['id']), name, ' ' + to[0]['id'] if to and p['act'] == 'answer' else '', ' (%s)' % note if note else '')

    def around(text, at, n=250):
        """A yes with the sentences beside it, since the doubt or the condition stands there and often in no point."""
        a, b = max(text.rfind('\n\n', 0, at[0]) + 1, at[0] - n, 0), min([x for x in (text.find('\n\n', at[1]), at[1] + n) if x >= 0] + [len(text)])
        whole = sentence(text, [min(a, at[0]), max(b, at[1])])
        return [min(whole[0], at[0]), max(whole[1], at[1])]

    # what waits for the curator on the matter, and the go for a thing that is named in what was promised or settled on it, such as the batch that it goes into
    things = lambda text: {' '.join(x.lower().split()) for x in THING.findall(text)}
    on = {x for p in other if weight(p) == 2 for x in things(M.words(p))}

    def names(p):
        text = M.text[B.bare(p['id'])].text
        a, b = text.rfind('\n\n', 0, p['at'][0]) + 1, text.find('\n\n', p['at'][1])
        return things(text[max(a, 0):b if b > 0 else len(text)])
    shown = {p['id'] for p in on_matter(M, fits)[1]}
    rests = [(kind, p) for kind, p, _ in M.asks(lambda p: inside(M.text[B.bare(p['id'])])) if kind in ('offered', 'asked') and (p['id'] in shown or GO.search(M.words(p)) and on & names(p))]
    end = '\n'.join(['== It waits for the curator'] + ['  %s %s %s: %s' % (p['id'], S.stamp(p), kind, S.words(p, 240)) for kind, p in sorted(rests, key=lambda x: M.ts(x[1]))]) if rests else ''
    room = length - len(end) - 2

    def layout(least, n, m, c):
        """The text of all messages whose points weigh enough. least: of the coordinator's points of weight 1, how many of the latest stay."""
        light = [p['id'] for p in sorted(other, key=M.ts) if weight(p) == 1]
        keep = set(light[len(light) - least:]) if least < len(light) else set(light)
        turns = collections.OrderedDict()
        for p in sorted(his + [p for p in other if p['id'] not in {q['id'] for _, q in rests} and (weight(p) == 2 or p['id'] in keep)], key=lambda p: (M.ts(p), p['at'])):
            turns.setdefault(B.bare(p['id']), []).append(p)
        return turns, [passage(i, L, n, m, c) for i, L in turns.items()], len(light) - len(keep)
    size = lambda out: sum(map(len, out)) + 2 * len(out)
    # with room to spare a line of the coordinator's comes whole, however long; then the answers get shorter, then the older ones go, then the rest of the coordinator's words, and at last the curator's
    for step in ((999, 10 ** 6, 3000, {1: 3000, 2: 3000}), (999, 10 ** 6, 1200, {1: 1200, 2: 1200}), (999, 10 ** 6, 700, {1: 500, 2: 600}), (999, 10 ** 6, 400, {1: 300, 2: 450}), (999, 10 ** 6, 300, {1: 200, 2: 350}), (12, 10 ** 6, 250, {1: 200, 2: 300}), (6, 1200, 200, {1: 160, 2: 240}), (3, 900, 160, {1: 140, 2: 200}), (0, 500, 140, {1: 0, 2: 150}), (0, 300, 100, {1: 0, 2: 110}), (0, 160, 70, {1: 0, 2: 80})):
        turns, out, gone = layout(*step)
        if size(out) <= room:
            break
    left, firm = 0, lambda p: weight(p) == 2 if M.who(p['id']) == 'coordinator' else 'standing' in p['more'] or p['act'] != 'question'
    while out and size(out) > room:         # then the oldest texts go, first those that hold no more than a question
        k = next((k for k, L in enumerate(turns.values()) if not any(map(firm, L))), 0)
        i = list(turns)[k]
        del turns[i], out[k]
        left += 1
    mine = [L for i, L in turns.items() if M.who(i) == 'curator']
    print('%d messages of the curator\'s with %d points, %d texts of the coordinator\'s%s%s\n' % (len(mine), sum(map(len, mine)), len(turns) - len(mine), '; %d older answers of the coordinator\'s left out' % gone if gone else '', '; %d more texts did not fit into %d characters' % (left, length) if left else ''))
    print('\n\n'.join(out + [end] * bool(end)))


def show_became(M, S, which, fits):
    """What became of a point, of each point of a message, or of all that fits some words, as far as a tie leads anywhere."""
    ties, read = M.across
    some = [p for i, p in M.points.items() if i.startswith(which)] if re.match(r'[0-9a-f]{8}\b', which) else [p for p in M.points.values() if fits(p) and not M.spare(p)]
    if not some:
        sys.exit('no point fits ' + which)
    seen, bare, over, topics = set(), 0, 0, {t for x in read.values() for t in x['topics']}
    alone = [p['id'] for p in some if (p.get('topic') or ['', ''])[1] not in topics]
    for p in some:
        L = became(M, p, ties)
        if p['id'] in seen:             # it stood in the course of one before
            continue
        if len(L) < 2:
            bare += 1
            continue
        seen |= {q['id'] for word, q, _ in L if word in ('this point', 'said again', 'the same, said before')}
        print('\n%s' % S.line(p))
        for word, q, ok in L:
            print('  %s %s, %s%s: %s, %s' % (S.stamp(q), q['id'], word.upper() if q is p else word, '' if ok else ' (not sure)', M.who(q['id']), S.words(q, 160) if q is not p else 'above'))
        for m, x in read.items():
            if {x[1]['id'] for x in L} & set(x['holds']):
                print('  what holds on "%s", by its reading up to %s: %s' % (m, x['until'], ', '.join(sorted({x[1]['id'] for x in L} & set(x['holds'])))))
        over += len({M.text[B.bare(q['id'])].part for _, q, _ in L}) > 1
    if bare:
        print('\n%d more point%s without a tie to anything said later or before' % (bare, 's' * (bare > 1)))
    if over:
        print('\nA reader made the ties over the parts from one sentence on each point, and another judged them by the words. What it called wrong is left out, and "(not sure)" is what it called half right. Read the words of both sides before you rest on one')
    if alone:
        print('\nTies within one part alone, since no matter with this topic was read over all parts%s: %s. across.py reads one, for some 36 cents' % ('' if read else ' (the lens "across" is not there)', ', '.join(alone[:6]) + ' and others' * (len(alone) > 6)))


UNMARKED = 'Not in this answer, since no reader has marked it yet: '


def unmarked(M, inside):
    """A line on the talk that the answer can't know, as far as it lies where was asked; '' if there is none."""
    L = [(part, some) for part, rows, *_ in A.unread(A.name_of(M.tag)) for some in [[r for r in rows if inside(M.text[B.bare(r['id'])])]] if any(r['kind'] == 'curator' for r in some)] if A.name_of(M.tag) is not None else []
    new = [x for x in L if W.seconds(L[-1][0].end) - W.seconds(x[0].end) < 3 * 86400]
    said = ['the talk of %s to %s, %d messages of the curator\'s: workbench.py %s..%s --who both' % (max(some[0]['ts'], part.start)[:16].replace('T', ' '), some[-1]['ts'][:16].replace('T', ' '), sum(r['kind'] == 'curator' for r in some), some[0]['id'], some[-1]['id']) for part, some in new]
    old = [some for x, some in L if not any(x is y for y, _ in new)]
    if old:
        said.append('%d older parts, %s to %s' % (len(old), old[0][0]['ts'][:10], old[-1][-1]['ts'][:10]))
    from new_talk import worry
    return UNMARKED + '; '.join(said) + ('. TROUBLE with the marking of new talk: %s. new_talk.py --state says more' % worry() if new and worry() else '') if said else ''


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
    if 'help' in o:
        return print(__doc__)
    for x in ('topic', 'about', 'kind', 'who', 'matter', 'back', 'length'):       # a time behind another option was passed over without a word
        if len(o.get(x, ())) > 1:
            sys.exit('--%s takes one value, and "%s" is a second; a stretch of time is --in FROM TO' % (x, o[x][1]))
    inside = lambda t: True
    if o.get('in'):
        _, inside = B.parts_of(o['in'])
    if 'figures' in o:
        for t in B.texts():
            for m in re.finditer(r'[^.?!\n]*(?:[.?!](?=\S)[^.?!\n]*)*', t.text):
                if inside(t) and re.search(o['figures'][0], m[0], re.I) and FIGURE.search(m[0]):
                    print('%s %s %s [%s] %s' % (t.id, t.ts[5:16].replace('T', ' '), t.who, '; '.join(x[0].strip() for x in FIGURE.finditer(m[0])), ' '.join(m[0].split())[:240]))
        return
    tag = tag or A.lens()
    M = Marks(tag)
    if not M.points:
        sys.exit('no marks by the name ' + tag)
    S = Print(M, gloss='gloss' in o)
    about = o.get('about') or [x for x in o.get('context') or o.get('became') or () if x and not re.match(r'[0-9a-f]{8}\b', x)]
    fits = lambda p: inside(M.text[B.bare(p['id'])]) and (not o.get('who') or M.who(p['id']) == o['who'][0]) and (not about or re.search(about[0], ' '.join([M.gloss(p), p['subject'], M.words(p), *p.get('topic', ())]), re.I)) and (not o.get('matter') or (p.get('episode') or '').startswith(o['matter'][0])) and (not o.get('topic') or re.search(o['topic'][0], ' / '.join(p.get('topic', ())), re.I)) and (
        not o.get('kind') or {p['act'], *p['more']} & set(o['kind'][0].split(',')))
    if 'topics' in o:
        for (wide, narrow), n in sorted(collections.Counter(tuple(p['topic']) for p in M.points.values() if p.get('topic') and fits(p)).items()):
            print('%3d  %s / %s' % (n, wide, narrow))
    elif 'owed' in o:
        show_owed(M, Print(M, int((o.get('words') or ['220'])[0]), 'gloss' in o), fits, o)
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
    elif 'became' in o:
        show_became(M, S, (o['became'] or [''])[0], fits)
    elif 'context' in o:
        show_context(M, S, fits, int((o.get('length') or ['16000'])[0]), inside)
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
    if not any(x in o for x in ('json', 'topics', 'back')) and unmarked(M, inside):
        print('\n' + unmarked(M, inside))


if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
