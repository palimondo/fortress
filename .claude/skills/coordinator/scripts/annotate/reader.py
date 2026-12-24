#!/usr/bin/env python3
"""reader.py: the one reading. A session without tools gets one part of the conversation, or a stretch of it, and answers with a
line for each point and each episode. This script checks every line and writes the lenses points, ties and episodes. READING.md
beside it says what they are. The lens quotes comes first (quotes.py --write): the readers are told where a quote comes from.

  reader.py ARGS.json                  the whole run; for ARGS with shares, one of them: --lot N. It goes on where a stopped one
                                       stood. The lenses of a part are written as soon as it is read
  reader.py ARGS.json --state          what is read, what is left, the tokens, and the parts whose reading is doubtful
  reader.py ARGS.json --write          the lenses again, from the answers that are there, also those to an earlier form of the
                                       question; no session is started
  reader.py ARGS.json --join           after all shares: a tie that ends at a whole text, because its part was read by somebody
                                       else, leads to the point that stands there
  reader.py ARGS.json --prompt ID      the prompt of a stretch, as a reader gets it
  reader.py ARGS.json --cut N [K]      N shares of equal length, into ARGS: every part that has ended and holds a word of the
                                       curator's, the newest talk first. With K, each K shares cover the same time

ARGS: {"out": the run's folder, outside the repository, "stretches": [ID of a part, or ID..ID], "lanes": 5, "most": 64000, "limit": 1200000,
       "readers": [{"tag": "", "model": "sonnet", "effort": "medium", "stretches": [...]?}]}
  In place of "stretches": "shares": [[ID, ...], ...]. Share N then works in the folder OUT/read-N.
  most: the tokens of one answer. limit: once a run has spent so many, new input and output, it starts no new session.
  tag: the lenses of a reader are points-TAG, ties-TAG and episodes-TAG; with "" they are points, ties and episodes.

An answer is lines, each a JSON list. Its numbers are those of this one text; the lenses hold the transcript's own IDs:
  ["P", line, kind, words, says, subject, tie, to, passage]    a point; "kind+kind" if it does two things at once
  ["N", line]                                                  a message of the curator's without one
  ["E", line, subject, wanted, done, came]                     an episode, from this line to the next one's
  ["Z"]                                                        the end; without it the answer was cut off
A point whose tie is wrong is kept without the tie. A line that is wrong otherwise is dropped. Both are in OUT/faults.jsonl. The
reader is asked again only if much is wrong: that costs its whole answer once more. A text longer than CUT is read in pieces.
"""
import collections
import concurrent.futures
import datetime
import glob
import hashlib
import json
import math
import os
import re
import sys
import threading
import time
import traceback
import uuid

import blocks as B
sys.path.insert(1, B.STUDIES + '/reading')
from sessions import Job, Sessions, spent      # noqa: E402

KINDS = ('question', 'request', 'proposal', 'decision', 'correction', 'criterion', 'promise', 'report', 'statement')
TIES = ('answers', 'accepts', 'rejects', 'takes up', 'repeats', 'opens')
CUT = 100000        # characters of a text; a longer one is read in pieces, since a reader takes less from the end of a long one
LEAD = 12000        # characters of the piece before that are shown again
RUN = 15            # so many words of the curator's in a row that no point holds are a fault
FAULTS = 15         # with more faults than this the reader is asked again: that took 22,000 tokens in the trial
FREE = 3 << 30      # bytes of memory that stay free
W = B.W

# ---- the text ----


class Share:
    """A stretch of the conversation for a reader: numbered lines, no ID, no date, no model, no size. first: the number of the
    first line to be marked; the lines before it only show what was said."""

    def __init__(self, what, whole=None, a=0, b=None, lead=0, late=None):
        """late: (ID of a text, IDs of messages) puts these messages behind that text: they reached the talk after it was read."""
        if whole:
            self.what, self.context, self.part, rows = whole.what, whole.context, whole.part, [dict(r) for r in whole.rows[lead:b]]
        else:
            self.what = what
            self.context, rows = W.stretch(what)
            self.part = W.part_named(self.context)[0]
            rows = [dict(r) for r in rows if r['kind'] != 'context' and (r['kind'] == 'work' or r['text'] not in ('.', ''))]
            if late and late[1]:
                moved = [r for r in rows if r['kind'] != 'work' and r['id'] in late[1]]
                rows = [r for r in rows if not any(r is x for x in moved)]
                k = next(n for n, r in enumerate(rows) if r['kind'] != 'work' and r['id'] == late[0]) + 1
                rows[k:k] = moved
        self.rows, self.first = rows, a - lead + 1
        self.own = rows[a - lead:]
        everything = len(self.own) == len([r for r in self.context if r['kind'] not in W.ROWS and r['kind'] != 'context' and (r['kind'] == 'work' or r['text'] not in ('.', ''))])
        self.name = self.context[0]['id'] + ('' if everything or not self.own else '-' + self.own[0]['id'][:8])
        self.records = records()
        self.quotes = collections.defaultdict(list)
        for q in B.stored('quotes', self.part) or ():
            self.quotes[q['id']].append(q)
        number, self.before, self.at = {}, [], []
        for n, r in enumerate(self.rows, 1):
            r['n'] = n
            number.setdefault(B.bare(r['id']) if r['kind'] in ('curator', 'coordinator') else r['id'], n)
        out, self.calls, begun = [], collections.defaultdict(list), self.context[0]['ts']
        for r in self.context:
            if r['kind'] == 'call':
                self.calls[r['block']].append(r)
        for r in self.rows:
            head = W.work(r, self.calls[r['id']], None, begun) if r['kind'] == 'work' else W.head(r, begun)
            self.at.append(sum(map(len, out)) + len(out))
            out += [''] * (r['kind'] == 'curator') + ['§%d %s' % (r['n'], re.sub(r'^§ (\w+) \S+', r'\1', head).replace(' typed', '', r['kind'] == 'curator'))]
            out += [re.sub(r'^§', ' §', r['text'], flags=re.M)] if r['kind'] != 'work' else []
            for q in self.of(r):
                source = q['about'][0] if q['about'] else None
                if source and source not in number:
                    self.before.append((source, q['about_at']))
                where = 'come from ' + ('§%d' % number[source] if source in number else 'B%d, a text from before' % len(self.before)) if source else 'stand in no text of this conversation'
                out.append('   (found by a script: %s %s)' % ('the lines after ">"' if len(self.of(r)) == 1 and q['how'] == 'marked' else '"%s"' % ends(self.records[B.bare(r['id'])].text[slice(*q['at'])]), where))
        self.text = '\n'.join(out).strip('\n') + '\n'

    def pieces(self):
        """The share, or if it is too long the pieces that are read each by itself: cut before a message of the curator's."""
        k = math.ceil(len(self.text) / CUT)
        if k < 2:
            return [self]
        can = [n for n, r in enumerate(self.rows) if n and r['kind'] == 'curator' and B.bare(r['id']) != B.bare(self.rows[n - 1]['id'])]
        cuts = sorted({min(can, key=lambda n: abs(self.at[n] - j * len(self.text) / k)) for j in range(1, k)}) if can else []
        out = []
        for a, b in zip([0] + cuts, cuts + [len(self.rows)]):
            lead = next((n for n in range(a) if self.at[a] - self.at[n] <= LEAD), a)
            while 0 < lead < a and B.bare(self.rows[lead]['id']) == B.bare(self.rows[lead - 1]['id']):
                lead += 1
            out.append(Share(None, self, a, b, lead))
        return out

    def of(self, r):
        """The quotes in a message."""
        if r['kind'] != 'curator':
            return []
        a = self.shift(r)
        return [q for q in self.quotes.get(B.bare(r['id']), ()) if a <= q['at'][0] < a + max(1, len(r['text']))]

    def shift(self, r):
        return self.records[B.bare(r['id'])].shift[r['id']]

    def his(self):
        return [r for r in self.own if r['kind'] == 'curator']


_records = {}


def records():
    if not _records:
        _records.update((t.id, t) for t in B.texts())
    return _records


def ends(text):
    w = re.sub(r'^\s*>\s*', '', text).replace('\n>', ' ').split()
    return ' '.join(w) if len(w) < 11 else ' '.join(w[:5]) + ' ... ' + ' '.join(w[-4:])


# ---- the question ----

FRAME = '''Below stands a stretch of the conversation between two people who revive a programming language, Fortress. The curator directs the work and dictates on a phone. The coordinator is the Claude session that plans, talks to the curator and briefs other agents, the workers.

A line that starts with "§" was written by a script: the number of the line, who speaks, and the time since the text opened. "curator" and "coordinator": the words below it are theirs, whole. "work": what the coordinator's tools did in between, in its own few words. "queued": written while the coordinator was at work, so the texts right after it may not know it yet. "interim": said between two calls. "after notice": no message came before it, a worker had ended. "page": a comment on a page, with the number of its thread; "at" and "on" name the passage it was put on. Lines after ">" are quoted; the script says from which line they come, or from which text B1, B2 before this stretch.

<conversation>
%s</conversation>

'''
TASK = '''Take this conversation apart for later use. Others will work with your lines alone and never see the conversation, so what you leave out is lost to them. You answer with lines, each a JSON list, and with nothing else.
%s
**The curator's points.** Take every message of the curator's in turn. A point is one thing that they ask, want, settle, find wrong, propose or tell, also what they recall of the coordinator's words or promises. A short message is one point; a long dictated one often holds three to eight. Each question is a point of its own, also where three stand in a row, unless one only says another again; and so are any two things that could get different answers, also in one sentence. The reasons, doubts and examples for a point belong to it and lie inside its words, so that nearly every word of a long message stands in some point. A message without any point (thanks, a greeting, a bare sign, a picture alone) gets the line ["N", line]. No message of the curator's may be missing.

**The coordinator's points.** Its texts are long, and most of what they say is explanation. Take from them only what the curator could later hold it to, or answered:
- what it asks the curator for, and what it proposes. An ask for a yes is a "proposal", one for each thing that could get its own yes or no. It is a "question" only where the coordinator wants to know something;
- what it did or settled without asking, or takes as settled unless the curator objects ("decision");
- what it promises, also in half a sentence such as "I'll tell you when it lands" ("promise");
- what it says is done or was found, one point for a whole piece of work and not one for each of its parts ("report");
- what it admits as its own mistake, or takes back ("correction");
- for each question of the curator's, the one statement that answers it ("statement", or "report" if the answer is that a work is done);
- a passage that a later point of the curator's answers, quotes or doubts, if no point covers it yet. You may give its line when you come to that answer.
Seldom more than five from one text; most interim texts hold none. What is most easily passed over stands deep in a long text: an admission in half a sentence, a small promise, a request to the curator.

**The line of a point:** ["P", line, kind, words, says, subject, tie, to, passage]
- line: the number of the line in which it stands.
- kind, what the speaker does with it. The names come from dialogue acts (ISO 24617-2), from issues, positions and arguments (IBIS) and from questions, options and criteria (QOC). One of nine, or two with "+" between them if the same words do two things at once, the main one first ("request+criterion"):
  "question": wants to know something, or to hear a view; also "I don't understand". A question that finds fault ("Why did you start that?!") is a correction, or "correction+question" if it waits for an answer. A hope or a rhetorical question is none.
  "request": wants something done, changed or stopped, however politely.
  "proposal": puts a way or an idea forward that is not settled yet, or asks for a yes to it. If it offers several ways, the sentence names them.
  "decision": settles something: a yes, a no, a go, a choice; of the coordinator's, also what it did or takes without asking.
  "correction": says that something said or done is wrong, or was not what was asked for; also one's own mistake.
  "criterion": says what holds beyond this one case: a rule, a requirement, how to judge such things. A request is done once, a criterion goes on holding.
  "promise": says what the speaker will do later.
  "report": says that a piece of work was done, how far it is, or what came out of it.
  "statement": says how something is or how it works, or gives a reason or an experience, and none of the others fits.
- words: where the point stands, from its first word to its last, reasons and examples included. Give the first four words or so, copied exactly, then " ... ", then the last four or so; a point of up to ten words whole. Lines after ">" are somebody else's words and never a point, unless they are plainly the curator's own.
- says: the point in one plain sentence of at most 25 words that can be understood without the conversation. It says what these words say, and nothing of the point beside it. Name the thing instead of "it", and mend what dictation garbled ("table" or "stable" is the model Fable, "rank" is rung, "lunch" is launch).
- subject: what it is about, in two to five words, as in the index of a book. Use the same words for the same subject through the whole text.
- tie, how the point stands to what was said or done before, one of six:
  "answers": gives what a question, a request or a promise was waiting for: the answer, the result. Work that is only started, ordered or promised does not answer the request, it accepts it. A report that keeps an earlier promise answers the promise too.
  "accepts": says yes to it, confirms it, or speaks for it.
  "rejects": says no to it, contradicts it, finds it wrong, or speaks against it.
  "takes up": goes on from it without a yes or a no: asks about it, adds to it, does something with it.
  "repeats": the same person says or asks again what they had said before.
  "opens": nothing before set it off. This is rare. What stands in a reply takes up the message that it replies to, unless it is another matter; and a further point of a message stands to the same line as its first one, unless its words lead elsewhere. With "opens", to and passage are "".
- to: the number of the line whose words or subject set the point off. This is often not the newest text: the curator reads long texts bit by bit and answers one that stands several lines back, with others in between. Look back for it. It can be
  - a line of the curator's or the coordinator's, also the point's own line, if it is about the words beside it ("Do you see what I mean?");
  - a line of work, if the point is about something that was done, not said;
  - "B1", for a text that the script names so;
  - "page", for a comment on a page that is about its passage;
  - "before", if the words show that it goes on from something you don't see here ("also", "again", "still", "that idea").
- passage: the words in that line that the point stands to, copied exactly, at most ten, in the same way as words; where a point of yours stands there, words of that point. For a line of work, a few words of what was done. With "before", a few words to search for it. "" if no words fit.
A point that stands to two lines, such as one yes to two questions, gets its line twice, each with its own tie, to and passage.

**The episodes.** An episode is a stretch in which the talk and the work are about one matter. Cut where they turn to another one, not at each message; a short question in between, such as how a run is doing, cuts nothing. An episode is seldom shorter than four messages of the curator's. The first one begins at line %d, and each goes on to where the next one begins.
The line of an episode: ["E", line, subject, wanted, done, came]
- line: the number of the line at which it begins. subject: as for a point.
- wanted, done, came: what the curator wanted; what was done; what came out of it. Each one plain sentence of at most 25 words, "" if there is nothing to say.

**Rules**
- Judge by what each of them says and does, not by what the coordinator says about its own conduct.
- Mark nothing about health, home, politics or other people, and don't name it in a sentence. A message that holds only that gets ["N", line].
- Copy words from the lines of the curator and the coordinator, never from the script's.
- A script checks every number and every quote.

**An answer looks like this,** about another conversation:
%s

Give the points in the order of the text, one line each, then the episodes, then ["Z"] as the last line, and nothing around them.'''
EXAMPLE = [
    ["P", 4, "correction", "that's not the file I meant ... the one from yesterday", "The curator says that the coordinator changed another settings file than the one from the day before.", "settings file", "rejects", 3, "I've changed the settings"],
    ["P", 4, "request+criterion", "undo it first and always ... you touch a second one", "The curator wants the change undone, and to be asked each time before a second file is changed.", "settings file", "takes up", 3, "I've changed the settings"],
    ["P", 5, "promise", "I'll check the other two ... when the run ends", "The coordinator promises to check the two other files after the run.", "settings file", "accepts", 4, "undo it first"],
    ["P", 7, "correction+question", "Why is that run going at all?", "The curator objects to the test run having been started and asks for the reason.", "test run", "rejects", 6, "start the test run"],
    ["N", 9], ["E", 1, "settings file", "The curator wanted the time limit raised in one file.", "The coordinator changed a wrong file and undid it.", "The right file has the new limit."], ["Z"]]


def prompt(share):
    lead = '\nThe lines before §%d stand here only to show what was said before. Mark nothing in them; a tie may lead to them.\n' % share.first if share.first > 1 else ''
    return FRAME % share.text + TASK % (lead, share.first, '\n'.join(json.dumps(x, ensure_ascii=False) for x in EXAMPLE))


# ---- the check ----

def lines_in(text):
    """The JSON lists of an answer, one a line, and the lines that are none."""
    good, bad = [], []
    for x in re.sub(r'\]\s*(?=\["[PNEZ]")', ']\n', text).split('\n'):
        x = x.strip().rstrip(',')
        if not x or x.startswith('```') or x in '[]':
            continue
        try:
            d = json.loads(x)
            (good if isinstance(d, list) and d and d[0] in ('P', 'N', 'E', 'Z') else bad).append(d if isinstance(d, list) else x)
        except ValueError:
            bad.append(x)
    return good, bad


def found_in(share, r, quote, reach=False):
    """The range of a quote in the record of a row, or None: word for word, or else from its first words to its last ones. The
    curator's own lines come before those after ">". reach: for a point, whose last words a reader often gives from memory: then
    the range goes from the first words to the end of their paragraph."""
    t, a = share.records[B.bare(r['id'])], share.shift(r)
    text = t.text[a:a + len(r['text'])]
    w = [x for x in quote.replace('\u2026', ' ... ').split() if x != '...']
    for text in ([B.own(text)] if r['kind'] == 'curator' and B.own(text) != text else []) + [text]:
        at = B.place(text, quote)
        if not at and len(w) > 7:
            at = B.place(text, ' '.join(w[:3]) + ' ... ' + ' '.join(w[-3:])) or None
            at = None if at and ('...' not in quote or at[1] - at[0] > 2500) and len(text[slice(*at)].split()) > 3 * len(w) + 30 else at
        if not at and reach and len(w) > 5:
            start = B.place(text, ' '.join(w[:4]))
            if start:
                end = text.find('\n', start[1])
                tails = [x for n in (3, 2) for x in [B.place(text[start[0]:end if end > 0 else None], ' '.join(w[:4]) + ' ... ' + ' '.join(w[-n:]))] if x]
                at = [start[0], start[0] + tails[0][1]] if tails else [start[0], len(text[:end if end > 0 else None].rstrip())]
        if at:
            return [at[0] + a, at[1] + a]
    return None


def number(x):
    x = str(x if x is not None else '').strip().strip('§')
    return int(x) if x.isdigit() else None


def check(share, d):
    """A line of an answer: what goes into the lenses, or None; and what is wrong with it, or ''."""
    r = share.rows[number(d[1]) - 1] if len(d) > 1 and number(d[1]) and number(d[1]) <= len(share.rows) else None
    if not r:
        return None, 'there is no such line'
    if r['n'] < share.first:
        return None, 'the lines before §%d are not to be marked' % share.first
    if d[0] == 'N':
        return (dict(what='none', row=r), '') if r['kind'] == 'curator' else (None, '"N" is for messages of the curator\'s')
    if d[0] == 'E':
        return (dict(what='episode', row=r, **dict(zip(('subject', 'wanted', 'done', 'came'), map(str, d[2:])))), '') if len(d) == 6 else (None, 'an episode has six fields: "E", line, subject, wanted, done, came')
    if len(d) != 9:
        return None, 'a point has nine fields: "P", line, kind, words, says, subject, tie, to, passage'
    kind, words, says, subject, tie, to, passage = [str(x if x is not None else '').strip() for x in d[2:]]
    if r['kind'] == 'work':
        return None, 'line %d is work; a point stands in a line of the curator\'s or the coordinator\'s' % r['n']
    at, moved = found_in(share, r, words), ''
    if not at:          # the right words with the number of a neighbour
        near = [x for x in share.own if x['kind'] == r['kind'] and 0 < abs(x['n'] - r['n']) <= 6 and len(words.split()) > 2 and found_in(share, x, words)]
        if len(near) == 1:
            r, at, moved = near[0], found_in(share, near[0], words), 'the words stand in line %d' % near[0]['n']
    if not at:
        at, moved = found_in(share, r, words, True), 'the last words do not stand there; the range goes to the end of the paragraph'
    if not at:
        return None, 'these words do not stand in line %d: %s' % (r['n'], words[:80])
    if any(q['how'] == 'marked' and q['about'] and q['at'][0] <= at[0] and at[1] <= q['at'][1] for q in share.of(r)):
        return None, 'these words are quoted from somebody else: ' + words[:80]
    said = [k for k in dict.fromkeys(re.split(r'[^a-z]+', kind.lower())) if k in KINDS][:2]
    if not said:
        return None, 'kind is one of: ' + ', '.join(KINDS)
    if not says or not subject:
        return None, 'says or subject is empty'
    out = dict(what='point', row=r, at=at, kinds=said, says=says, subject=subject, ties=[], moved=moved)
    t, why = tied(share, out, tie, to.strip('§'), passage)
    if t:
        out['ties'] = [t]
        out['moved'] = out['moved'] or t.pop('moved', '')
    return out, why


def tied(share, p, tie, to, passage):
    """A tie, or None and what is wrong with it."""
    r = p['row']
    if tie not in TIES:
        return None, 'tie is one of: ' + ', '.join(TIES)
    if tie == 'answers' and p['kinds'] == ['promise']:
        tie = 'accepts'             # what is only promised has not come
    if to == 'page' or tie == 'opens' and r.get('page') and not any(x.get('thread') == r['thread'] for x in share.rows[:r['n'] - 1]):
        return (dict(tie='takes up' if tie == 'opens' else tie, about=[], how='page'), '') if r.get('page') else (None, 'line %d is no comment on a page' % r['n'])
    if tie == 'opens':
        return dict(tie='opens', about=[]), ''
    if to == 'before':
        return dict(tie=tie, about=[], seek=passage or p['subject']), ''
    if re.fullmatch(r'B\d+', to) and 0 < int(to[1:]) <= len(share.before):
        source, there = share.before[int(to[1:]) - 1]
        return dict(tie=tie, about=[source], about_at=passage and B.place(share.records[source].text, passage) or there), ''
    s = share.rows[int(to) - 1] if to.isdigit() and 0 < int(to) <= len(share.rows) else None
    if not s or s['n'] > r['n']:
        return None, 'to is the number of an earlier line or the point\'s own, "B1", "page", "before", or with "opens" empty; not %s' % (to or 'empty')
    if s['kind'] == 'work':
        words, calls = {w for w, _, _ in B.words_of(passage)}, share.calls[s['id']]
        best = max(calls, key=lambda c: len(words & {w for w, _, _ in B.words_of(c['text'])}), default=s)
        return dict(tie=tie, about=[best['id'] if words else s['id']]), ''
    there, moved = found_in(share, s, passage) if passage else None, ''
    if passage and not there:
        near = [x for x in share.rows if x['kind'] in ('curator', 'coordinator') and x['n'] < r['n'] and len(passage.split()) > 2 and found_in(share, x, passage)]
        if not near:
            return dict(tie=tie, about=[B.bare(s['id'])]), 'this passage does not stand in line %d: %s' % (s['n'], passage[:80])
        s = max(near, key=lambda x: x['n'])
        there, moved = found_in(share, s, passage), 'the passage stands in line %d' % s['n']
    if s is r and there and B.over(there, p['at']) > 0.5 * (there[1] - there[0]):
        return None, 'a point does not stand to itself'
    return dict(tie=tie, about=[B.bare(s['id'])], **({'about_at': there} if there else {}), **({'moved': moved} if moved else {})), ''


def uncovered(share, good):
    """The runs of the curator's own words that no point holds: [(row, words)]."""
    held, out = collections.defaultdict(list), []
    for x in good:
        if x['what'] == 'point':
            held[B.bare(x['row']['id'])].append(x['at'])
    none = {x['row']['n'] for x in good if x['what'] == 'none'}
    for r in share.his():
        a, run, text = share.shift(r), [], share.records[B.bare(r['id'])].text
        for w, x, y in B.words_of(B.own(text[a:a + len(r['text'])])) + [('', None, None)]:
            if x is not None and not any(p <= x + a < q for p, q in held[B.bare(r['id'])]):
                run.append((x + a, y + a))
                continue
            if len(run) >= RUN and r['n'] not in none:
                out.append((r, ends(text[run[0][0]:run[-1][1]]), len(run)))
            run = []
    return out


def unread(share, good):
    have = {x['row']['n'] for x in good if x['what'] != 'episode'}
    return [r['n'] for r in share.his() if r['n'] not in have]


def free():
    with open('/proc/meminfo') as f:
        return next(int(x.split()[1]) * 1024 for x in f if x.startswith('MemAvailable'))


CLAUDE = '''#!/bin/sh
# The cap keeps a session that runs away from costing more than a few good ones. Claude Code goes on after a cap, so it is no hard end.
export CLAUDE_CODE_MAX_OUTPUT_TOKENS=%d
exec claude "$@"
'''
RULES_KEY = hashlib.sha1((FRAME + TASK + json.dumps(EXAMPLE)).encode()).hexdigest()


class Reading(Sessions):
    """The sessions of a run. An answer of a job is a dict: good, wrong, uncovered, unread, ended, again. form: what checks an
    answer: RULES_KEY, FAULTS, sort, unread and again, as this module has them. marker.py brings its own."""

    def __init__(self, out, lanes=5, most=64000, limit=10 ** 9, form=None):
        super().__init__(out, lanes, os.path.abspath(out) + '/claude.sh')
        self.limit, self.expected, self.form = limit, {}, form or sys.modules[__name__]
        with open(self.claude, 'w') as f:
            f.write(CLAUDE % most)
        os.chmod(self.claude, 0o755)

    def used(self):
        if not os.path.exists(self.out + '/log.tsv'):
            return 0
        with open(self.out + '/log.tsv') as f:
            return sum(int(x.split('\t')[5]) + int(x.split('\t')[7]) for x in f)

    def turn(self, job, text, session, again=False):
        """One turn: all that it wrote. Of an answer that hit the cap the program's own result holds the last piece alone."""
        begun = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='milliseconds')[:23]          # to the second, the end of the turn before it would count as this one's
        said, ok = self.call(job.label, job.role, text, session, again)
        pieces, seen = [], set()
        for path in glob.glob(os.path.expanduser('~/.claude/projects/*/%s.jsonl' % session)):
            with open(path) as f:
                for r in map(json.loads, f):
                    if r['type'] == 'assistant' and r['timestamp'] >= begun and r['uuid'] not in seen:
                        seen.add(r['uuid'])
                        pieces += [b['text'] for b in r['message']['content'] if b['type'] == 'text']
        return ''.join(pieces) if len(pieces) > 1 else said, ok

    def one(self, job):
        share = job.check
        path = '%s/sessions/%s.json' % (self.out, re.sub(r'[^\w.+-]', '_', job.label))
        # not the whole prompt: a word of the lens quotes that changed must not make the session be paid again
        lines = hashlib.sha1(' '.join([*job.role, str(share.first)] + [r['id'] for r in share.rows]).encode()).hexdigest()
        if os.path.exists(path):
            with open(path) as f:
                old = json.load(f)
            if old['lines'] == lines and (old['rules'] == self.form.RULES_KEY or self.stopped):       # stopped: --write takes what is there
                share.before = [tuple(x) for x in old['before']]
                return self.form.sort(share, old['texts'])
        need = len(job.prompt) * 6 // 10
        with self.lock:
            if self.stopped or self.lost >= 3:
                return None
            if self.used() + sum(self.expected.values()) + need > self.limit:
                print('%s: not started, the limit of %d tokens is reached' % (job.label, self.limit), file=sys.stderr)
                return None
            self.expected[job.label] = need
        try:
            while free() < FREE and not self.stopped:
                time.sleep(15)
            texts = []
            for _ in range(2):
                session = str(uuid.uuid4())
                text, ok = self.turn(job, job.prompt, session)
                if ok or self.stopped:
                    break
            self.lost = 0 if ok else self.lost + 1
            if not ok:
                print('%s: no answer. %s' % (job.label, text[:200]), file=sys.stderr)
                return None
            texts.append(['answer', text])
            now = self.form.sort(share, texts)
            if not now['ended'] and self.form.unread(share, now['good']):
                text, ok = self.turn(job, 'Your answer stopped before its end. Go on after your last line, up to ["Z"].', session, True)
                texts += [['more', text]] * ok
                now = self.form.sort(share, texts)
            if len(now['wrong']) + 2 * len(now['unread']) + len(now['uncovered']) > self.form.FAULTS:
                text, ok = self.turn(job, self.form.again(now), session, True)
                texts += [['mended', text]] * ok
            with open(path + '.tmp', 'w') as f:
                json.dump({'label': job.label, 'lines': lines, 'rules': self.form.RULES_KEY, 'model': job.role[0], 'effort': job.role[1], 'session': session, 'before': share.before, 'texts': texts}, f, ensure_ascii=False)
            os.replace(path + '.tmp', path)
            return self.form.sort(share, texts)
        finally:
            self.expected.pop(job.label, None)


def again(now):
    out = ['A script found faults in your answer. Give only what mends them, each as one JSON list, and nothing else. Leave out what cannot be mended.']
    if now['wrong']:
        out += ['', 'These lines are wrong; give them again, corrected:'] + ['%s\n  %s' % (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False), why) for x, why in now['wrong'][:60]]
    if now['unread']:
        out += ['', 'There is no line for these messages of the curator\'s: ' + ', '.join(map(str, now['unread']))]
    if now['uncovered']:
        out += ['', 'No point holds these words of the curator\'s. Give the point that is missing; or, if they belong to a point that you gave, its whole line again with words that reach over them:'] + ['line %d: "%s"' % (r['n'], words) for r, words, _ in now['uncovered'][:40]]
    return '\n'.join(out)


def sort(share, texts):
    """What the texts of a session come to. A later line for the same words, or for more words around them, takes the place of the first."""
    good, wrong, ended = [], [], False
    for what, text in texts:
        lists, bad = lines_in(text)
        ended = ended or ['Z'] in lists
        now = [(d, *check(share, d)) for d in lists if d[0] != 'Z']
        for _, x, _ in now:
            if x and what == 'mended' and x['what'] == 'point':
                same = [y for y in good if y['what'] == 'point' and not y.get('second') and y['row'] is x['row'] and x['kinds'][0] in y['kinds'] and B.over(x['at'], y['at']) >= 0.9 * (y['at'][1] - y['at'][0])]
                good = [y for y in good if y not in same]
                x['second'] = True
            if x:
                good.append(x)
        wrong = (wrong if what == 'more' else []) + [(d, why) for d, _, why in now if why] + [(x, 'this is no JSON list that starts with "P", "N", "E" or "Z"') for x in bad]
    if not any(x['what'] == 'episode' for x in good):
        wrong.append(('', 'there is no episode'))
    return dict(good=good, wrong=wrong, uncovered=uncovered(share, good), unread=unread(share, good), ended=ended, again=len(texts) - 1)


# ---- the lenses ----

def alike(a, b):
    a, b = ({w for w, _, _ in B.words_of(x)} for x in (a, b))
    return len(a & b) >= 0.7 * max(len(a), len(b))


def points_of(read):
    """The points of all pieces, by record: lines of the lens with their ties; a point that was given twice, for its second tie,
    is one."""
    by = collections.defaultdict(list)
    for share, got in read:
        for x in got['good']:
            if x['what'] != 'point':
                continue
            L = by[B.bare(x['row']['id'])]
            twin = next((y for y in L if B.over(x['at'], y['at']) > 0.9 * max(x['at'][1] - x['at'][0], y['at'][1] - y['at'][0]) and alike(x['says'], y['says'])), None)
            if twin:
                twin['kinds'] = list(dict.fromkeys(twin['kinds'] + x['kinds']))[:2]
                twin['ties'] += [t for t in x['ties'] if (t['tie'], t['about'], t.get('about_at')) not in [(u['tie'], u['about'], u.get('about_at')) for u in twin['ties']]]
            else:
                L.append(dict(at=x['at'], kinds=x['kinds'], says=x['says'], subject=x['subject'], ties=[dict(t) for t in x['ties']], share=share))
    return by


def numbered(one, new, old):
    """The points of a record get their numbers. A number that stood for other words is never given again: a point that holds
    mostly the words of an old one takes over its number, and an old one that nothing takes over stays as "gone"."""
    new.sort(key=lambda p: (p['at'], p['subject']))
    old = {int(p['id'].partition('.')[2]): p for p in old if '.' in p['id']}
    left, given = dict(old), {}
    for share, n, k in sorted(((B.over(p['at'], q['at']) / max(1, max(p['at'][1], q['at'][1]) - min(p['at'][0], q['at'][0])), n, k) for n, p in enumerate(new) for k, q in old.items()), key=lambda x: (-x[0], x[1:])):
        if share >= 0.3 and n not in given and k in left:
            given[n] = k
            del left[k]
    top = max(old, default=0)
    for n, p in enumerate(new):
        if n not in given:
            top += 1
            given[n] = top
        p['id'] = '%s.%d' % (one, given[n])
    return new + [dict(id='%s.%d' % (one, k), at=q['at'], kinds=['gone'], says=q['says'], subject=q['subject'], ties=[]) for k, q in left.items()]


def lead(t, by):
    """A tie to a record, led to the points that stand in its passage: all that lie in it, else the smallest that holds it. A
    message of the curator's with one point alone is that point, whatever words were named."""
    there, record = t.get('about_at'), B.bare(t['about'][0]) if t['about'] else None
    if record not in by:
        return t
    L = [p for p in by[record] if p.get('at') and p['kinds'] != ['gone'] and p['id'] != t['id']]
    if len(L) == 1 and record != B.bare(t['id']) and records()[record].who == 'curator':
        return dict(t, about=[L[0]['id']])
    if not there:
        return t
    size = lambda x: x[1] - x[0]
    inside = [p for p in L if B.over(p['at'], there) >= 0.8 * size(p['at'])]
    around = min((p for p in L if B.over(p['at'], there) >= 0.5 * size(there)), key=lambda p: size(p['at']), default=None) or max((p for p in L if B.over(p['at'], there)), key=lambda p: B.over(p['at'], there), default=None)
    return dict(t, about=[p['id'] for p in inside] or ([around['id']] if around else [record]))


def write(part, read, tag, by):
    """The three lenses of a part, from what was read of it. What stands there of records that were not read now stays."""
    names = {x: x + ('-' + tag if tag else '') for x in ('points', 'ties', 'episodes')}
    old = {x: B.stored(n, part) or [] for x, n in names.items()}
    mine = {B.bare(r['id']) for share, _ in read for r in share.own}
    order = {}
    for r in W.rows(part):
        order.setdefault(B.bare(r['id']), len(order))
    new, was = points_of(read), collections.defaultdict(list)
    for p in old['points']:
        was[B.bare(p['id'])].append(p)
    P, T = [p for p in old['points'] if B.bare(p['id']) not in mine], [t for t in old['ties'] if B.bare(t['id']) not in mine]
    for one in set(new) | {x for x in was if x in mine}:
        P += numbered(one, new.get(one, []), was[one])
    none, said = collections.defaultdict(list), {B.bare(p['id']) for p in P}
    for share, got in read:
        empty = {x['row']['n'] for x in got['good'] if x['what'] == 'none'}
        for r in share.his():
            none[B.bare(r['id'])].append(r['n'] in empty)
    P += [dict(id=one, kinds=['none' if all(L) else 'unread']) for one, L in none.items() if one not in said]
    by_record = collections.defaultdict(list)
    for p in P:
        by_record[B.bare(p['id'])].append(p)
    for p in P:
        share = p.pop('share', None)
        for t in p.pop('ties', ()):
            t = lead(dict(id=p['id'], tie=t['tie'], about=t['about'], **{k: t[k] for k in ('about_at', 'how', 'seek') if t.get(k)}), by_record)
            if t['about']:
                record = B.bare(t['about'][0])
                if any(q['about'] == [record] and B.over(q['about_at'], t.get('about_at') or [0, 0]) for q in share.quotes.get(B.bare(p['id']), ())):
                    t['how'] = 'quote'
            T.append(t)
    E = [e for e in old['episodes'] if B.bare(e['id']) not in mine]
    for n, (share, got) in enumerate(read):
        cuts = {x['row']['n']: x for x in got['good'] if x['what'] == 'episode'}
        if cuts and min(cuts) != share.first:
            cuts[share.first] = cuts.pop(min(cuts))
        E += [dict(id=B.bare(share.rows[a - 1]['id']), **{k: cuts[a][k] for k in ('subject', 'wanted', 'done', 'came')}, **({'cut': 'for the reader'} if a == share.first > 1 else {})) for a in sorted(cuts)]
    key = lambda x: (order.get(B.bare(x['id']), 1 << 30), x.get('at') or [int(x['id'].partition('.')[2] or 0)])
    P = sorted((dict(id=p['id'], **{k: v for k, v in p.items() if k != 'id'}) for p in P), key=key)
    place = {p['id']: n for n, p in enumerate(P)}
    T.sort(key=lambda t: place.get(t['id'], 0))
    E.sort(key=lambda e: order.get(e['id'], 0))
    for lens, L in (('points', P), ('ties', T), ('episodes', E)):
        if L:
            B.store(names[lens], part, L, by, ('conversation', 'quotes') if lens != 'ties' else ('conversation', 'quotes', names['points']))
    return P, T, E


def join(tag):
    """Ties that end at a record of another part, led to the point that a reader has marked there meanwhile."""
    parts, name, by, home, moved = W.everything()[0], lambda x: x + ('-' + tag if tag else ''), collections.defaultdict(list), {}, 0
    for p in parts:
        for x in B.stored(name('points'), p) or ():
            by[B.bare(x['id'])].append(x)
    for p in parts:
        T = B.stored(name('ties'), p)
        new = [lead(t, by) if len(t['about']) == 1 and '.' not in t['about'][0] else t for t in T or ()]
        if T and new != T:
            moved += sum(a != b for a, b in zip(new, T))
            with open(B.lenses.lens_file(B.TRIAL, name('ties'), p.name)) as f:
                head = json.loads(f.readline())
            B.store(name('ties'), p, new, head['by'], ('conversation', 'quotes', name('points')))
    print('%d ties lead to a point now' % moved)


# ---- the run ----

def sum_up(what, shares, got, P, T, E):
    """What a reader made of a stretch, for --state; doubtful: why a checker should look at it."""
    ids = {B.bare(r['id']) for s in shares for r in s.own}
    P = [p for p in P if B.bare(p['id']) in ids and p.get('at') and p['kinds'] != ['gone']]
    his = sum(len(B.words_of(B.own(r['text']))) for s in shares for r in s.his())
    lost, wrong, late = sum(n for g in got for _, _, n in g['uncovered']), sum(len(g['wrong']) for g in got), sum(len(g['unread']) for g in got)
    doubt = ['%d messages unread' % late] * bool(late) + ['%d of %d words of the curator\'s in no point' % (lost, his)] * (lost > 0.15 * his) + ['%d wrong lines' % wrong] * (wrong > 0.05 * len(P) + 3) + ['an answer without its end'] * any(not g['ended'] for g in got)
    return dict(stretch=what, pieces=len(shares), messages=sum(len(s.his()) for s in shares), points=len(P), ties=sum(B.bare(t['id']) in ids for t in T), episodes=sum(e['id'] in ids for e in E),
                wrong=wrong, asked_again=sum(g['again'] for g in got), his_words=his, uncovered=lost, doubtful=doubt)


def run(a, write_only=False):
    S, lock, state, faults = Reading(a['out'], a.get('lanes', 5), a.get('most', 64000), a.get('limit', 10 ** 9)), threading.Lock(), {}, {}
    S.stopped = write_only
    todo, waiting, jobs = {}, {}, []
    for what in a['stretches']:
        shares = Share(what).pieces()
        for r in a['readers']:
            if what in r.get('stretches', a['stretches']):
                todo[what, r['tag']], waiting[what, r['tag']] = (r, shares), len(shares)
                jobs += [(what, r, s) for s in shares]
    got = {}

    def done(what, r, s, answer):
        with lock:
            got[what, r['tag'], s.name] = answer
            waiting[what, r['tag']] -= 1
            shares = todo[what, r['tag']][1]
            read = [(x, got[what, r['tag'], x.name]) for x in shares if got.get((what, r['tag'], x.name))]
            if waiting[what, r['tag']] or not read:
                return
            P, T, E = write(s.part, read, r['tag'], '%s at %s, %s' % (r['model'].capitalize(), r['effort'], B.commit_of('reader.py')))
            if len(read) == len(shares):
                state[what + ' ' + r['tag']] = sum_up(what, *zip(*read), P, T, E) | dict(tag=r['tag'])
            faults[what, r['tag']] = [dict(stretch=what, tag=r['tag'], line=d, why=why) for _, g in read for d, why in g['wrong']] + [dict(stretch=what, tag=r['tag'], moved=x['moved'], says=x['says']) for _, g in read for x in g['good'] if x.get('moved')]
            for name, lines in (('state', state.values()), ('faults', [x for L in faults.values() for x in L])):
                with open('%s/%s.jsonl' % (S.out, name), 'w') as f:
                    f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in lines)
            if not write_only:
                print('%s %s: %s' % (what, r['tag'], json.dumps({k: v for k, v in state.get(what + ' ' + r['tag'], {'state': 'in part'}).items() if k not in ('stretch', 'tag')}, ensure_ascii=False)), file=sys.stderr)

    def one(x):
        what, r, s = x
        try:
            done(what, r, s, S.one(Job('read:%s:%s' % (s.name, r['tag'] or 'all'), (r['model'], r['effort']), prompt(s), s)))
        except Exception:                   # one part that breaks a script does not stop the others
            print('%s %s: a fault of the script\n%s' % (what, r['tag'], traceback.format_exc()), file=sys.stderr)
    with concurrent.futures.ThreadPoolExecutor(S.lanes) as pool:
        list(pool.map(one, jobs))
    left = [k for k in todo if ' '.join(k) not in state]
    if left and not write_only:
        sys.exit('not read, or in part: %s\nThe same command goes on from here.' % ', '.join(' '.join(k).strip() for k in left))


def show_state(a):
    path, state = a['out'] + '/state.jsonl', []
    if os.path.exists(path):
        with open(path) as f:
            state = [json.loads(x) for x in f]
    want = sum(what in r.get('stretches', a['stretches']) for what in a['stretches'] for r in a['readers'])
    add = lambda k: sum(x[k] for x in state)
    print('%d of %d stretches read; %d messages of the curator\'s, %d points, %d ties, %d episodes; %d wrong lines, %d asked again; %d of %d words of the curator\'s in no point' % (
        len(state), want, *map(add, ('messages', 'points', 'ties', 'episodes', 'wrong', 'asked_again', 'uncovered', 'his_words'))))
    if os.path.exists(a['out'] + '/log.tsv'):
        spent(a['out'])
    for x in state:
        if x['doubtful']:
            print('doubtful: %s %s: %s' % (x['stretch'], x['tag'], '; '.join(x['doubtful'])))


def cut(file, a, n, side=1):
    """n shares of about equal length, the newest talk first. side: so many shares cover the same time, dealt like cards."""
    found = []
    for p in W.everything()[0]:
        c = W.rows(p)
        if c and not p.open and any(r['kind'] == 'curator' and r['text'] not in ('.', '') for r in c):
            found.append((c[0]['id'], sum(len(r['text']) + 60 for r in c if r['kind'] in ('curator', 'coordinator', 'call')), p.start[:10]))
    found.reverse()
    total, sofar, bands = sum(x[1] for x in found), 0, collections.defaultdict(list)
    for x in found:
        bands[min(n // side - 1, int((sofar + x[1] / 2) * (n // side) / total))].append(x)
        sofar += x[1]
    shares = []
    for k in sorted(bands):
        hands = [[] for _ in range(side)]
        for x in bands[k]:
            min(hands, key=lambda h: sum(y[1] for y in h)).append(x)
        shares += hands
    a.pop('stretches', None)
    a['shares'] = [[x[0] for x in h] for h in shares]
    with open(file, 'w') as f:
        f.write('{\n' + ',\n'.join(' %s: %s' % (json.dumps(k), json.dumps(v) if k != 'shares' else '[\n  ' + ',\n  '.join(json.dumps(x) for x in v) + ']') for k, v in a.items()) + '\n}\n')
    for k, h in enumerate(shares, 1):
        print('share %d: %d parts, %d characters, %s back to %s' % (k, len(h), sum(x[1] for x in h), h[0][2], h[-1][2]))


def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    if what[:1] == ('--cut',):
        return cut(file, a, *map(int, what[1:3]))
    if what[:1] == ('--join',):
        return [join(r['tag']) for r in a['readers']] and None
    if '--lot' in what:
        n = int(what[what.index('--lot') + 1])
        a = dict(a, out='%s/read-%d' % (a['out'], n), stretches=a['shares'][n - 1])
    if what[:1] == ('--prompt',):
        return print('\n\n========\n\n'.join(prompt(s) for s in Share(what[1]).pieces()))
    if 'stretches' not in a:
        sys.exit('ARGS holds shares: name one with --lot N')
    if '--state' in what:
        return show_state(a)
    run(a, '--write' in what)
    show_state(a)


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 and sys.argv[1][:1] != '-' else print(__doc__)
