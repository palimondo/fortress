#!/usr/bin/env python3
"""reader.py: the one reading. A session without tools gets one part of the conversation, or a stretch of it, and answers with a
line for each point and each episode; this script checks every line and writes the lenses points, ties and episodes. READING.md
beside it says what they are. The lens quotes comes first (quotes.py --write): the readers are told where a quote comes from.

  reader.py ARGS.json                  the whole run. It goes on where a stopped one stood
  reader.py ARGS.json --share ID       the text of one stretch, as the readers get it
  reader.py ARGS.json --prompt ID TAG  the whole prompt of one reader; with --pass N its second or third question
  reader.py ARGS.json --write          the lenses again, from the answers that are there

ARGS: {"out": the run's folder, outside the repository, "stretches": [ID of a part, or ID..ID], "lanes": 4, "most": 48000, "limit": 600000,
       "readers": [{"tag": "one", "model": "sonnet", "effort": "medium", "passes": ["his mine episodes"], "stretches": [...]?}]}
most: the tokens that one answer may have. limit: once the run has spent so many, new input and output, no new session starts. stretches, of a reader: only these. passes: what one question asks for: his, the curator's
points; mine, the coordinator's; episodes. All questions to one model about one text go one after the other, so the later ones read
the text from the cache. The lenses of a reader are points-TAG, ties-TAG and episodes-TAG; with the tag "" they are points, ties and
episodes.

An answer is lines, each a JSON list. Its numbers are those of this one text; the lenses hold the transcript's own IDs:
  ["P", line, kind, words, says, subject, tie, to, passage]    a point
  ["N", line]                                                  a message of the curator's without one
  ["E", line, subject, wanted, done, came, open]               an episode, from this line to the next one's
What is wrong with a line is told to the reader once, and it gives only these lines again. A line that is still wrong is dropped
and counted (OUT/faults.jsonl).
"""
import collections
import concurrent.futures
import hashlib
import json
import os
import re
import sys
import uuid

import blocks as B
sys.path.insert(0, B.HERE + '/../reading')
from sessions import Job, Sessions, spent      # noqa: E402

KINDS = ('question', 'request', 'proposal', 'decision', 'correction', 'criterion', 'argument', 'promise', 'report', 'statement')
TIES = ('answers', 'accepts', 'rejects', 'takes up', 'repeats', 'opens')
W = B.W

# ---- the text ----


class Share:
    """A stretch of the conversation for a reader: numbered lines, no ID, no date, no model, no size."""

    def __init__(self, what):
        self.context, rows = W.stretch(what)
        self.part = W.part_named(self.context)[0]
        self.rows = [r for r in rows if r['kind'] != 'context' and (r['kind'] == 'work' or r['text'] not in ('.', ''))]
        self.name = self.context[0]['id'] + ('' if '..' not in what and len(rows) == len([r for r in self.context if r['kind'] not in W.ROWS]) else '-' + self.rows[0]['id'][:8])
        self.records = {t.id: t for t in B.texts()}
        self.quotes = collections.defaultdict(list)
        for q in B.stored('quotes', self.part) or ():
            self.quotes[q['id']].append(q)
        number, self.before = {}, []
        for n, r in enumerate(self.rows, 1):
            r['n'] = n
            number.setdefault(B.bare(r['id']) if r['kind'] in ('curator', 'coordinator') else r['id'], n)
        out, calls, begun = [], collections.defaultdict(list), self.context[0]['ts']
        for r in self.context:
            if r['kind'] == 'call':
                calls[r['block']].append(r)
        for r in self.rows:
            head = W.work(r, calls[r['id']], None, begun) if r['kind'] == 'work' else W.head(r, begun)
            out += [''] * (r['kind'] == 'curator') + ['§%d %s' % (r['n'], re.sub(r'^§ (\w+) \S+', r'\1', head).replace(' typed', '', r['kind'] == 'curator'))]
            out += [re.sub(r'^§', ' §', r['text'], flags=re.M)] if r['kind'] != 'work' else []
            for q in self.of(r):
                words = self.words(r, q['at'])
                source = q['about'][0] if q['about'] else None
                if source and source not in number:
                    self.before.append((source, q['about_at']))
                where = '§%d' % number[source] if source in number else 'B%d, a text from before' % len(self.before) if source else 'elsewhere, a file or a page'
                q['n'] = number.get(source) or ('B%d' % len(self.before) if source else None)
                out.append('   (found by a script: %s come from %s)' % ('the lines after ">"' if len(self.of(r)) == 1 and q['how'] == 'marked' else '"%s"' % ends(words), where))
        self.text = '\n'.join(out).strip('\n') + '\n'

    def of(self, r):
        """The quotes in a message."""
        if r['kind'] != 'curator':
            return []
        a = self.shift(r)
        return [q for q in self.quotes.get(B.bare(r['id']), ()) if a <= q['at'][0] < a + max(1, len(r['text']))]

    def shift(self, r):
        return self.records[B.bare(r['id'])].shift[r['id']]

    def words(self, r, at):
        return self.records[B.bare(r['id'])].text[slice(*at)]

    def his(self):
        return [r for r in self.rows if r['kind'] == 'curator']


def ends(text):
    w = re.sub(r'^\s*>\s*', '', text).replace('\n>', ' ').split()
    return ' '.join(w) if len(w) < 11 else ' '.join(w[:5]) + ' ... ' + ' '.join(w[-4:])


# ---- the question ----

FRAME = '''Below stands a stretch of the conversation between two people who revive a programming language, Fortress. The curator directs the work and dictates on a phone. The coordinator is the Claude session that plans, talks to the curator and briefs other agents, the workers.

A line that starts with "§" was written by a script: the number of the line, who speaks, and the time since the text opened. "curator" and "coordinator": the words below it are theirs, whole. "work": what the coordinator's tools did in between, in its own few words. "queued": written while the coordinator was at work, so the texts right after it may not know it yet. "interim": said between two calls. "after notice": no message came before it, a worker had ended. "page": a comment on a page. Lines after ">" are quoted; the script says from which line they come, or from which text B1, B2 before this stretch.

<conversation>
%s</conversation>

'''
TASK = 'Take this conversation apart for later use. Others will work with your lines alone and never see the conversation, so what you leave out is lost to them. You answer with lines, each a JSON list, and with nothing else.\n\n'
HIS = '''**The curator's points.** Take every message of the curator's in turn. A point is one thing that they ask, want, settle, find wrong, propose or tell. A short message is one point; a long dictated one often holds three to eight. Give each its own line, also where two stand in one sentence. What only explains a point belongs to that point. A message without any point (thanks, a greeting, a bare sign, a picture alone) gets the line ["N", line]. No message of the curator's may be missing.
'''
MINE = '''**The coordinator's points.** Its texts are long, and most of what they say is explanation. Take from them only what the curator could later hold it to, seldom more than four points from one text:
- what it asks, and what it proposes ("question", "proposal");
- what it did or settled without asking, or takes as settled unless the curator objects ("decision");
- what it promises, also in half a sentence such as "I'll tell you when it lands" ("promise");
- what it says is done or was found, one point for a whole piece of work and not one for each of its parts ("report");
- what it admits as its own mistake, or takes back ("correction");
- for each question of the curator's, the one statement that answers it ("statement", or "report" if the answer is that a work is done).
Most interim texts hold none.
'''
POINT = '''**The line of a point:** ["P", line, kind, words, says, subject, tie, to, passage]
- line: the number of the line in which it stands.
- kind, what the speaker does with it, one of ten:
  "question": wants to know something, or to hear a view; also "I don't understand".
  "request": wants something done, changed or stopped, however politely.
  "proposal": puts a way or an idea forward that is not settled yet.
  "decision": settles something: a yes, a no, a go, a choice; of the coordinator's, also what it did or takes without asking.
  "correction": says that something said or done is wrong, or was not what was asked for; also one's own mistake.
  "criterion": says what holds beyond this one case: a rule, a requirement, how to judge such things.
  "argument": a reason, a doubt or an experience for or against something, without settling it.
  "promise": says what the speaker will do later.
  "report": says that a piece of work was done, how far it is, or what came out of it.
  "statement": says how something is or how it works, and none of the others fits.
- words: the words that carry the point, copied exactly from that line. Lines after ">" are somebody else's words and never a point. If they are more than ten words, give the first four or so, then " ... ", then the last four or so.
- says: the point in one plain sentence of at most 25 words that can be understood without the conversation. Name the thing instead of "it", and mend what dictation garbled ("table" or "stable" is the model Fable, "rank" is rung, "lunch" is launch).
- subject: what it is about, in two to five words, as in the index of a book. Use the same words for the same subject through the whole text.
- tie, how the point stands to what was said before, one of six:
  "answers": gives what a question, a request or a promise was waiting for.
  "accepts": says yes to it, or confirms it.
  "rejects": says no to it, contradicts it, or finds it wrong.
  "takes up": goes on from it without a yes or a no: asks about it, adds to it, does something with it.
  "repeats": the same person says or asks again what they had said before.
  "opens": nothing before set it off. Then to and passage are "".
- to: the number of the line whose words or subject set the point off. This is often not the newest text: the curator reads long texts bit by bit and answers one that stands several lines back, with others in between. Look back for it. Give "B1" for a text that the script names so, and "before" if it was said before this stretch and the script does not name it.
- passage: the words in that line that the point stands to, copied exactly, at most ten, in the same way as words. With "before": a few words to search for it.
A point that stands to two lines, such as one yes to two questions, gets its line twice, each with its own tie, to and passage.
'''
EPISODES = '''**The episodes.** An episode is a stretch in which the talk and the work are about one matter. Cut where they turn to another one, not at each message; a short question in between, such as how a run is doing, cuts nothing. An episode is seldom shorter than four messages of the curator's. The first one begins at line 1, and each goes on to where the next one begins.
The line of an episode: ["E", line, subject, wanted, done, came, open]
- line: the number of the line at which it begins. subject: as for a point.
- wanted, done, came, open: what the curator wanted; what was done; what came out of it; what was still open at its end. Each one plain sentence of at most 25 words, "" if there is nothing to say.
'''
RULES = '''**Rules**
- Judge by what each of them says and does, not by what the coordinator says about its own conduct.
- Mark nothing about health, home, politics or other people. A message that holds only that gets ["N", line].
- Copy words from the lines of the curator and the coordinator, never from the script's.
- A script checks every number and every quote.

**An answer looks like this,** about another conversation:
'''
EXAMPLE = {
    'his': [["P", 4, "correction", "that's not the file I meant", "The curator says that the coordinator changed another file than the one they had meant.", "settings file", "rejects", 3, "I've changed the settings"],
            ["P", 4, "request", "undo it first ... then ask me", "The curator wants the change undone, and to be asked before the next one.", "settings file", "opens", "", ""], ["N", 7]],
    'mine': [["P", 5, "promise", "I'll check the other two ... when the run ends", "The coordinator promises to check the two other files after the run.", "settings file", "answers", 4, "undo it first"]],
    'episodes': [["E", 1, "settings file", "The curator wanted the time limit raised in one file.", "The coordinator changed a wrong file and undid it.", "The right file has the new limit.", "Two other files are still to be checked."]]}


def prompt(share, tasks):
    order = 'Give the points in the order of the text%s, one line each, and nothing around them.' % (', then the episodes' if 'episodes' in tasks and len(tasks) > 1 else '') if tasks != ['episodes'] else 'Give the episodes in their order, one line each, and nothing around them.'
    said = [x for t, x in (('his', HIS), ('mine', MINE)) if t in tasks] + ([POINT] if 'his' in tasks or 'mine' in tasks else []) + ([EPISODES] if 'episodes' in tasks else [])
    return FRAME % share.text + TASK + '\n'.join(said) + '\n' + RULES + '\n'.join(json.dumps(x, ensure_ascii=False) for t in tasks for x in EXAMPLE[t]) + '\n\n' + order


# ---- the check ----

def lines_in(text):
    """The JSON lists of an answer, one a line, and the lines that are none."""
    good, bad = [], []
    for x in text.split('\n'):
        x = x.strip().rstrip(',')
        if not x or x.startswith('```') or x in '[]':
            continue
        try:
            d = json.loads(x)
            (good if isinstance(d, list) and d and d[0] in ('P', 'N', 'E') else bad).append(d if isinstance(d, list) else x)
        except ValueError:
            bad.append(x)
    return good, bad


def found_in(share, r, quote):
    """The range of a quote in the record of a row, or None: word for word, or else from its first words to its last ones."""
    t, a = share.records[B.bare(r['id'])], share.shift(r)
    text = t.text[a:a + len(r['text'])]
    at = B.place(text, quote)
    w = quote.replace('\u2026', ' ... ').split()
    if not at and len(w) > 7:
        at = B.place(text, ' '.join(w[:3]) + ' ... ' + ' '.join(w[-3:])) or None
        at = None if at and len(text[slice(*at)].split()) > 3 * len(w) + 30 else at
    return at and [at[0] + a, at[1] + a]


def check(share, d, tasks):
    """A line of an answer as what goes into the lenses, or what is wrong with it."""
    said = {r['n']: r for r in share.rows}
    try:
        r = said.get(int(str(d[1]).strip('§')))
    except (ValueError, IndexError):
        r = None
    if not r:
        return None, 'there is no such line'
    if d[0] == 'N':
        return dict(what='none', row=r), None if r['kind'] == 'curator' else '"N" is for messages of the curator\'s'
    if d[0] == 'E':
        if len(d) != 7:
            return None, 'an episode has seven fields: "E", line, subject, wanted, done, came, open'
        return dict(what='episode', row=r, **dict(zip(('subject', 'wanted', 'done', 'came', 'open'), map(str, d[2:])))), None
    if len(d) != 9:
        return None, 'a point has nine fields: "P", line, kind, words, says, subject, tie, to, passage'
    _, _, kind, words, says, subject, tie, to, passage = [x if n < 2 else str(x if x is not None else '').strip() for n, x in enumerate(d)]
    if r['kind'] == 'work':
        return None, 'line %s is work; a point stands in a line of the curator\'s or the coordinator\'s' % r['n']
    if ('his' if r['kind'] == 'curator' else 'mine') not in tasks:
        return None, 'only the points of the %s are asked for' % ('coordinator' if r['kind'] == 'curator' else 'curator')
    at, moved = found_in(share, r, words), None
    if not at:          # the right words with the number of a neighbour
        near = [x for x in share.rows if x['kind'] == r['kind'] and 0 < abs(x['n'] - r['n']) <= 6 and len(words.split()) > 2 and found_in(share, x, words)]
        if len(near) == 1:
            r, at, moved = near[0], found_in(share, near[0], words), 'line'
    if not at:
        return None, 'these words do not stand in line %s: %s' % (r['n'], words[:80])
    if kind not in KINDS:
        return None, 'kind is one of: ' + ', '.join(KINDS)
    if tie not in TIES:
        return None, 'tie is one of: ' + ', '.join(TIES)
    if not says or not subject:
        return None, 'says or subject is empty'
    out = dict(what='point', row=r, at=at, kind=kind, says=says, subject=subject, tie=tie)
    to = to.strip('§')
    if tie == 'opens':
        return out, None
    if to == 'before':
        return dict(out, seek=passage), None
    if re.fullmatch(r'B\d+', to) and int(to[1:]) <= len(share.before):
        source, there = share.before[int(to[1:]) - 1]
        got = B.place(share.records[source].text, passage) if passage else None
        return dict(out, about=source, about_at=got or there), None
    s = said.get(int(to)) if to.isdigit() else None
    if not s or s['kind'] == 'work' or s['n'] >= r['n'] and not (s['n'] == r['n'] and tie == 'repeats'):
        return None, 'to is the number of an earlier line of the curator\'s or the coordinator\'s, "before", or with "opens" empty; not %s' % (to or 'empty')
    there = found_in(share, s, passage) if passage else None
    if passage and not there:
        near = [x for x in share.rows if x['kind'] in ('curator', 'coordinator') and x['n'] < r['n'] and len(passage.split()) > 2 and found_in(share, x, passage)]
        if near:
            s = max(near, key=lambda x: x['n'])
            there, moved = found_in(share, s, passage), 'to'
        else:
            return None, 'this passage does not stand in line %s: %s' % (s['n'], passage[:80])
    return dict(out, about=B.bare(s['id']), **({'about_at': there} if there else {}), **({'moved': moved} if moved else {})), None


def missing(share, good, tasks):
    """What a whole answer lacks."""
    out = []
    if 'his' in tasks:
        have = {x['row']['n'] for x in good}
        lack = [r['n'] for r in share.his() if r['n'] not in have]
        if lack:
            out.append('there is no line for these messages of the curator\'s: ' + ', '.join(map(str, lack)))
    if 'episodes' in tasks and not any(x['what'] == 'episode' for x in good):
        out.append('there is no episode')
    return out


CLAUDE = '''#!/bin/sh
# The cap keeps a session that runs away from costing more than a few good ones: on 2026-12-24 Haiku at medium thought for
# 128,000 tokens over a text of 14,000 and gave half an answer. Claude Code goes on after a cap, so it is no hard end.
export CLAUDE_CODE_MAX_OUTPUT_TOKENS=%d
exec claude "$@"
'''
FAULTS = 3      # so many wrong lines are dropped without a word: to mend them, the reader's whole answer is paid for once more


class Reading(Sessions):
    """Sessions that give only the wrong lines again. The answer of a job is (its good lines, what was dropped)."""

    def __init__(self, out, lanes, most, limit=10 ** 9):
        self.limit = limit
        super().__init__(out, lanes, os.path.abspath(out) + '/claude.sh')
        with open(self.claude, 'w') as f:
            f.write(CLAUDE % most)
        os.chmod(self.claude, 0o755)

    def used(self):
        if not os.path.exists(self.out + '/log.tsv'):
            return 0
        with open(self.out + '/log.tsv') as f:
            return sum(int(x.split('\t')[5]) + int(x.split('\t')[7]) for x in f)

    def one(self, job):
        share, tasks = job.check
        path = '%s/sessions/%s.json' % (self.out, re.sub(r'[^\w.+-]', '_', job.label))
        key = hashlib.sha1(('%s %s\n' % job.role + job.prompt).encode()).hexdigest()
        if os.path.exists(path):
            with open(path) as f:
                old = json.load(f)
            if old['key'] == key:
                return self.sort(share, tasks, old['texts'])[:2]
        if self.stopped or self.lost >= 3:
            return None
        if self.used() + len(job.prompt) // 5 > self.limit:
            print('%s: not started, the limit of %d tokens is reached' % (job.label, self.limit), file=sys.stderr)
            return None
        texts = []
        for _ in range(2):
            session = str(uuid.uuid4())
            text, ok = self.call(job.label, job.role, job.prompt, session)
            if ok or self.stopped:
                break
        self.lost = 0 if ok else self.lost + 1
        if not ok:
            print('%s: no answer. %s' % (job.label, text[:200]), file=sys.stderr)
            return None
        texts.append(text)
        good, wrong, lack = self.sort(share, tasks, texts)
        if len(wrong) > FAULTS or lack:
            ask = 'A script refused %d of your lines%s. Give only these lines, corrected, each as one JSON list, and nothing else. Leave out a line that cannot be mended.\n\n%s' % (
                len(wrong), ' and misses some' if lack else '', '\n'.join(['%s\n  %s' % (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False), why) for x, why in wrong[:60]] + lack))
            text, ok = self.call(job.label, job.role, ask, session, True)
            if ok:
                texts.append(text)
        with open(path + '.tmp', 'w') as f:
            json.dump({'label': job.label, 'key': key, 'model': job.role[0], 'effort': job.role[1], 'session': session, 'texts': texts}, f, ensure_ascii=False)
        os.replace(path + '.tmp', path)
        good, wrong, lack = self.sort(share, tasks, texts)
        print('%s: %d lines; %d were wrong at first, %d dropped%s' % (job.label, len(good), len(self.sort(share, tasks, texts[:1])[1]), len(wrong), '; ' + '; '.join(lack) if lack else ''), file=sys.stderr)
        return good, wrong

    def ask(self, jobs):
        """The jobs with one text and one model go one after the other, so that all but the first read the text from the cache."""
        rows = collections.OrderedDict()
        for n, j in enumerate(jobs):
            rows.setdefault((j.check[0].name, j.role[0]), []).append(n)
        with concurrent.futures.ThreadPoolExecutor(self.lanes) as pool:
            got = dict(x for row in pool.map(lambda L: [(n, self.one(jobs[n])) for n in L], rows.values()) for x in row)
        return [got[n] for n in range(len(jobs))]

    @staticmethod
    def sort(share, tasks, texts):
        good, wrong = [], []
        for n, text in enumerate(texts):
            lists, bad = lines_in(text)
            now = [(d, *check(share, d, tasks)) for d in lists]
            good += [x for _, x, why in now if not why]
            wrong = [(d, why) for d, _, why in now if why] + [(x, 'this is no JSON list that starts with "P", "N" or "E"') for x in bad]
        return good, wrong, missing(share, good, tasks)


# ---- the lenses ----

def lens_lines(share, good):
    """The lines of the three lenses. A tie leads to a point where one stands in the passage, else to the record."""
    points, more = {}, collections.defaultdict(list)
    for x in good:
        if x['what'] == 'point':
            first = points.setdefault((B.bare(x['row']['id']), tuple(x['at'])), x)
            if first is not x and (x['tie'], x.get('about')) != (first['tie'], first.get('about')):
                more[id(first)].append(x)               # the same point again, with a second tie
    points = sorted(points.values(), key=lambda x: (x['row']['n'], x['at']))
    count, own = collections.Counter(), collections.defaultdict(list)
    for x in points:
        one = B.bare(x['row']['id'])
        count[one] += 1
        x['id'] = '%s.%d' % (one, count[one])
        own[one].append(x)
    P = [dict(id=x['id'], at=x['at'], kind=x['kind'], says=x['says'], subject=x['subject']) for x in points]
    T = []
    for x in (y for x in points for y in [x] + [dict(y, id=x['id']) for y in more[id(x)]]):
        t = dict(id=x['id'], tie=x['tie'], about=[])
        if x.get('about'):
            t['about'] = [x['about']]
            there = x.get('about_at')
            if there:
                over = lambda y: min(there[1], y['at'][1]) - max(there[0], y['at'][0])
                hit = max((y for y in own.get(x['about'], ()) if y is not x), key=over, default=None)
                if hit and over(hit) > 0:
                    t['about'] = [hit['id']]
                t['about_at'] = there
            t['how'] = 'quote' if any(q['about'] == [x['about']] for q in share.quotes.get(B.bare(x['row']['id']), ())) else 'words'
        elif 'seek' in x:
            t['seek'] = x['seek']
        T.append(t)
    for r in share.his():
        if not count[B.bare(r['id'])] and not any(p['id'] == B.bare(r['id']) for p in P):
            P.append(dict(id=B.bare(r['id']), kind='none'))
    place = {B.bare(r['id']): r['n'] for r in reversed(share.rows)}
    P.sort(key=lambda p: (place[B.bare(p['id'])], p.get('at') or [0]))
    E, cuts = [], {x['row']['n']: x for x in good if x['what'] == 'episode'}
    if cuts:
        first = min(cuts)
        cuts[1] = cuts.pop(first)
    order = sorted(cuts)
    for a, b in zip(order, order[1:] + [len(share.rows) + 1]):
        x = cuts[a]
        E.append(dict(id=B.bare(share.rows[a - 1]['id']), to=B.bare(share.rows[b - 2]['id']), **{k: x[k] for k in ('subject', 'wanted', 'done', 'came', 'open')}))
    return dict(points=P, ties=T, episodes=E)


def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    asked = what[1:2] if what[:1] in (('--share',), ('--prompt',)) else a['stretches']
    shares = {s: Share(s) for s in asked}
    if what[:1] == ('--share',):
        return print(shares[what[1]].text, end='')
    if what[:1] == ('--prompt',):
        r = next(r for r in a['readers'] if r['tag'] == what[2])
        return print(prompt(shares[what[1]], r['passes'][int(what[4]) - 1 if '--pass' in what else 0].split()))
    S, jobs = Reading(a['out'], a.get('lanes', 4), a.get('most', 48000), a.get('limit', 10 ** 9)), []
    if '--write' in what:
        S.stopped = True
    for s in a['stretches']:
        for r in a['readers']:
            if s not in r.get('stretches', a['stretches']):
                continue
            for n, tasks in enumerate(r['passes'], 1):
                jobs.append((s, r, Job('read:%s:%s:%d' % (shares[s].name, r['tag'], n), (r['model'], r['effort']), prompt(shares[s], tasks.split()), (shares[s], tasks.split()))))
    got = S.ask([j for _, _, j in jobs])
    done, faults = collections.defaultdict(lambda: collections.defaultdict(list)), []
    lost = [j.label for (_, _, j), g in zip(jobs, got) if g is None]
    for (s, r, j), g in zip(jobs, got):
        if g is not None:
            done[r['tag'], shares[s].part.name][s] += g[0]
            faults += [dict(label=j.label, line=d, why=why) for d, why in g[1]]
    with open(S.out + '/faults.jsonl', 'w') as f:
        f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in faults)
    who = {r['tag']: r for r in a['readers']}
    for (tag, _), by in done.items():
        lines = collections.defaultdict(list)
        for s, good in by.items():
            for lens, L in lens_lines(shares[s], good).items():
                lines[lens] += L
        for lens, L in lines.items():
            if L:
                B.store(lens + ('-' + tag if tag else ''), shares[next(iter(by))].part, L, '%s at %s, %s' % (who[tag]['model'].capitalize(), who[tag]['effort'], B.commit_of('reader.py')),
                        ('conversation', 'quotes') if lens != 'ties' else ('conversation', 'quotes', 'points' + ('-' + tag if tag else '')))
    if os.path.exists(S.out + '/log.tsv'):
        spent(S.out)
    if lost and '--write' not in what:
        sys.exit('without an answer: %s\nThe same command asks them again.' % ', '.join(lost))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 and sys.argv[1][:1] != '-' else print(__doc__)
