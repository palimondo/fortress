#!/usr/bin/env python3
"""marker.py: marks the conversation by SCHEME.md. The first go reads the talk: points with their act and what each goes back to,
finished work, explained names, episodes. The later goes read the points alone, never the talk: how a point is meant and whether it
got across, what a claim rests on, topics, and what closes an open point. The text for the readers is in instruction.py; the ground
(numbered lines, the search for quoted words, the sessions with their limits) is reader.py's.

  marker.py ARGS.json --with small=NAME middle=NAME large=NAME      which models these are; once, it is kept in OUT, not here
  marker.py ARGS.json READING...            the first go of these readings, side by side. It goes on where a stopped one stood
  marker.py ARGS.json --state               what is read, the tokens and the price of each
  marker.py ARGS.json --write READING...    the lenses again, from the answers that are there; no session is started
  marker.py ARGS.json --prompt READING [N]  the Nth prompt as the reader gets it, without a session
  marker.py ARGS.json --over GO TAG READER EFFORT       a later go over the points of the lens marks-TAG, by one reader:
                                            extras, claims, asked, again, topics (of all TAGs joined by "+"), closings (needs topics)

ARGS: {"out": the run's folder, outside the repository, "lanes": 8, "stretches": [ID..ID, ...], "readings": {"1": {"reader": "middle",
       "effort": "medium", "cut": "stretch", "limit": 160000}, ...}}
  cut: "stretch", the whole of it; a number, pieces of about so many characters; "turn", a message of the curator's with the
       coordinator's texts up to the next one, one after the other: each gets the six texts before it, the points that still wait
       and the episodes so far, as it is when the talk is marked while it goes on.
  all: true    everything in one question, the extras of the later go too
  to: false    without what a point goes back to, its further places and the episodes; the turns then go side by side
  checks: "7"  the points of that reading stand in the question, to be held against the text
  stretches    in a reading, takes the place of the general ones; {"passages": FILE} is a sample that pilot.py has picked

An answer's line: ["P", line, act, words, says, subject, episode, to, passage, [name, line, passage]...]; ["N", line]; ["D", line, name,
words]; ["E", number, subject, wanted, came]; ["Z"]. What is wrong stands in OUT/READING/faults.jsonl.

The lenses, a line for each:
  marks-TAG      {"id", "at", "act", "more", "says", "subject", "episode", "to": [{"id", "at"}], and where it applies "restates",
                 "replaces", "retracts" in the same form}. In place of "id" a place may hold "seek", words to search for, or "how": "page".
                 No "to": the script refused it. "was": the act that the reader had given, "made": "script", see settle() and passages().
                 {"id": message, "act": "none"} for a message of the curator's without a point, "unread" where the reader gave no line
  names-TAG      {"id", "at", "name"}
  episodes-TAG   {"id": its first point, "subject", "wanted", "came"}
  extras-TAG.READER, claims-..., asked-..., closings-...: {"id": point, "more": [...]}, {"id", "ground"}, {"id", "asked"}, {"id", "how", "by"},
                 topics-...: {"id", "topic": [wide, narrow]}
                 again-...: {"id", "restates": [points], "replaces": [points]}, in place of what the first go had set
"""
import collections
import concurrent.futures
import datetime
import hashlib
import json
import os
import re
import signal
import sys
import threading

import blocks as B
import instruction as I
import reader as R
from sessions import Job, Sessions, spent       # noqa: E402  (reader.py has set the way to it)

BEFORE = 6          # texts of ground before a piece or a turn
BATCH = 50          # points in one question of a later go
W = B.W
GARBLED = re.search(r'mend what dictation garbled \((.*?)\)', R.TASK)[1]       # the list stands in reader.py alone


# ---- the pieces ----

def pieces(share, size):
    """A stretch, cut before messages of the curator's: "stretch", "turn", or pieces of about size characters."""
    if size == 'stretch':
        return share.pieces()
    cuts = [n for n, r in enumerate(share.rows) if n and r['kind'] == 'curator' and any(x['kind'] == 'coordinator' for x in share.rows[max([m for m in range(n) if share.rows[m]['kind'] == 'curator'], default=0):n])]
    if size != 'turn':
        taken, last = [], 0
        for n, after in zip(cuts, cuts[1:] + [None]):
            if (share.at[after] if after else len(share.text)) - share.at[last] > size:
                taken.append(n)
                last = n
        cuts = taken
    out = []
    for a, b in zip([0] + cuts, cuts + [len(share.rows)]):
        lead, texts = a, 0
        while lead and texts < BEFORE and share.at[a] - share.at[lead - 1] <= R.LEAD:
            lead -= 1
            texts += share.rows[lead]['kind'] != 'work'
        out.append(R.Share(None, share, a, b, lead))
    return out


class Passages(R.Share):
    """Short passages out of the whole talk, each a message with the text before it, cut down to what lies around the words that it was
    picked for. picks: [{"id", "before": ID or null, "around": [a, b]}]."""

    def __init__(self, picks, name):
        self.records, self.rows, self.before, self.at, self.quotes = R.records(), [], [], [], {}
        self.context, self.part, self.name, self.calls, out = [], None, name, {}, []
        for k, p in enumerate(picks, 1):
            choice = p.get('picked_for') == 'choice'
            for i, around, mark in ((p['before'], None, choice), (p['id'], p['around'], True)):
                if not i:
                    continue
                t = self.records[i]
                a, b = (len(t.text) - (1800 if choice else 400), len(t.text)) if not around else (around[0] - 300, around[1] + 300)
                a, b = t.text.find(' ', a) + 1 if a > 60 else 0, len(t.text) if b + 60 > len(t.text) else t.text.rfind(' ', 0, b)
                r = dict(id=i, kind=t.who, ts=t.ts, text=t.text, n=len(self.rows) + 1, mark=mark)
                self.rows.append(r)
                out += ['' if i == p['id'] and p['before'] else '\nPassage %d' % k, '§%d %s%s' % (r['n'], t.who, '' if mark else ', only to show what was said before'), '[...] ' * bool(a) + t.text[a:b] + ' [...]' * (b < len(t.text))]
        self.first, self.own, self.text = 1, [r for r in self.rows if r['mark']], '\n'.join(out).strip('\n') + '\n'

    def shift(self, r):
        return 0


# ---- the question ----

class Form:
    """What one reading is asked, and the check of its answers, as reader.Reading wants them."""

    def __init__(self, to=True, all=False, checks=None, turn=False):
        self.to, self.all, self.checks, self.turn, self.FAULTS = to, all, checks, turn, 3 if turn else R.FAULTS
        example = [x if x[0] != 'P' or to else x[:6] for x in I.EXAMPLE if to or x[0] != 'E']
        self.about = I.ABOUT % ('You get' if turn else 'Below stands')
        self.task = I.TASK % dict(lead='%s', line=I.LINE % (', episode, to, passage' if to else ''), fields=I.FIELDS * to, more=I.MORE * all, to=I.TO * to, episodes=(I.EPISODES + I.KNOWN * turn) * to, garbled=GARBLED,
                                  example='\n'.join(json.dumps(x, ensure_ascii=False) for x in example), last=', then the episodes' * to)
        self.RULES_KEY = hashlib.sha1((self.about + self.task + I.CHECKED * bool(checks)).encode()).hexdigest()
        self.system = self.about + '\n' + self.task % self.lead(None) if turn else 'You mark a conversation for an index, exactly in the form that is asked for.'

    def lead(self, share):
        if isinstance(share, Passages):
            return '\nThe text is a row of short passages from different days, cut down to a few lines; "[...]" stands where words are left out. Mark the line of each that is not there only to show what was said before.\n'
        if self.turn:
            return '\nMark only the lines from the one that you are told. The lines before it show what was said; a point may go back to them.\n'
        return '\nThe lines before §%d stand here only to show what was said before. Mark nothing in them; a point may go back to them.\n' % share.first if share.first > 1 else ''

    def prompt(self, share):
        text = '<conversation>\n%s</conversation>\n\n' % share.text
        if self.turn:
            waits = ''.join('%s\n' % x for x in getattr(share, 'waits', ()))
            known = ''.join('%d. %s\n' % x for x in getattr(share, 'known', ()))
            return ('<waiting>\nPoints from before that still wait for something; a point may go back to one.\n%s</waiting>\n\n' % waits) * bool(waits) + ('<episodes>\n%s</episodes>\n\n' % known) * bool(known) + text + 'Mark the lines from §%d on.' % share.first
        checked = I.CHECKED % dict(line='["P", line, act, "#12", "", ""%s]' % (', episode, to, passage' if self.to else ''), points='\n'.join('#%d §%d %s "%s": %s' % (n, p['line'], '+'.join([' or '.join([p['act'], *p.get('or', ())]), *p['more']]), R.ends(p['words']), p['says']) for n, p in enumerate(share.given, 1))) if self.checks else ''
        return self.about + '\n' + text + self.task % self.lead(share) + checked

    # the answer

    def check(self, share, d):
        """A line of an answer: what goes into the lenses, or None; and what is wrong with it, or ''."""
        if d[0] == 'E':
            n = R.number(d[1]) if len(d) == 5 else None
            return (dict(what='episode', n=n, **dict(zip(('subject', 'wanted', 'came'), map(str, d[2:])))), '') if n else (None, 'an episode has five fields: "E", number, subject, wanted, came')
        r = share.rows[R.number(d[1]) - 1] if len(d) > 1 and R.number(d[1]) and R.number(d[1]) <= len(share.rows) else None
        if not r:
            return None, 'there is no such line'
        if not any(x is r for x in share.own):
            return None, 'line %d is not to be marked' % r['n']
        if d[0] == 'N':
            return (dict(what='none', row=r), '') if r['kind'] == 'curator' else (None, '"N" is for messages of the curator\'s')
        if d[0] == 'D':
            at = R.found_in(share, r, str(d[3]), True) if len(d) == 4 and r['kind'] == 'coordinator' else None
            return (dict(what='name', row=r, at=at, name=str(d[2])), '') if at else (None, 'a name has four fields, "D", line, name, words, and the words stand in that line of the coordinator\'s')
        want = 9 if self.to else 6
        if len(d) < want or any(not isinstance(x, list) or len(x) != 3 for x in d[want:]):
            return None, 'a point has these fields: %s, and behind them only lists [name, line, passage]' % (I.LINE % (', episode, to, passage' if self.to else ''))
        act, words, says, subject = [str(x if x is not None else '').strip() for x in d[2:6]]
        if r['kind'] == 'work':
            return None, 'line %d is work; a point stands in a line of the curator\'s or the coordinator\'s' % r['n']
        moved, given = '', re.fullmatch(r'#(\d+)', words)
        if given and self.checks and 0 < int(given[1]) <= len(share.given):
            p = share.given[int(given[1]) - 1]
            r, at, says, subject = share.rows[p['line'] - 1], p['at'], says or p['says'], subject or p['subject']
        else:
            r, at, moved = placed(share, r, words)
        if not at:
            return None, 'these words do not stand in line %d: %s' % (r['n'], words[:80])
        if any(q['how'] == 'marked' and q['about'] and q['at'][0] <= at[0] and at[1] <= q['at'][1] for q in share.of(r)):
            return None, 'these words are quoted from somebody else: ' + words[:80]
        names = re.findall(r'[A-Za-z]+', act)
        acts, more = [x for x in names if x in I.ACTS], [x for x in names if x == I.DONE or self.all and x in I.MEANT + I.ACROSS]
        if not acts:
            return None, 'act is one of: ' + ', '.join(I.ACTS)
        if not says or not subject:
            return None, 'says or subject is empty'
        out, why = dict(what='point', row=r, at=at, act=acts[0], more=sorted(set(more), key=more.index), says=says, subject=subject, places=[], moved=moved), ''
        if self.to:
            out['episode'] = R.number(d[6])
            for name, to, passage in [['to', d[7], d[8]]] + d[9:]:
                name, to, passage = str(name), str(to if to is not None else '').strip().strip('§'), str(passage or '').strip()
                if name not in I.LINKS or name == 'retracts' and acts[0] != 'retract' or name != 'to' and to in ('-', ''):
                    why = 'behind the passage stands one of: %s, the last only with "retract"' % ', '.join(I.LINKS)
                    continue
                t, bad = R.tied(share, dict(row=r, at=at, kinds=['x']), 'opens' if to in ('-', '') else 'takes up', to, passage)
                why = bad.replace(', or with "opens" empty', ' or "-"') or why
                if t:
                    out['moved'] = out['moved'] or t.pop('moved', '')
                    out['places'].append(dict({k: t[k] for k in ('about', 'about_at', 'how', 'seek') if t.get(k)}, link=name))
        return out, why

    def sort(self, share, texts):
        """What the texts of a session come to. A later line for the same words takes the place of the first."""
        good, wrong, ended = [], [], False
        for what, text in texts:
            lists, bad = lines_in(text)
            ended = ended or ['Z'] in lists
            now = [(d, *self.check(share, d)) for d in lists if d[0] != 'Z']
            for _, x, _ in now:
                if x and what == 'mended' and x['what'] == 'point':
                    good = [y for y in good if y['what'] != 'point' or y.get('second') or y['row'] is not x['row'] or B.over(x['at'], y['at']) < 0.9 * (y['at'][1] - y['at'][0]) or not R.alike(x['says'], y['says']) and x['act'] != y['act']]
                    x['second'] = True
                if x:
                    good.append(x)
            wrong = (wrong if what == 'more' else []) + [(d, why) for d, _, why in now if why] + [(x, 'this is no JSON list that starts with "P", "N", "D", "E" or "Z"') for x in bad]
        return dict(good=good, wrong=wrong, uncovered=R.uncovered(share, [x for x in good if x['what'] in ('point', 'none')]), unread=self.unread(share, good), ended=ended, again=len(texts) - 1)

    def unread(self, share, good):
        have = {x['row']['n'] for x in good if x['what'] in ('point', 'none')}
        return [r['n'] for r in share.his() if r['n'] not in have] if not isinstance(share, Passages) else []

    again = staticmethod(R.again)


def placed(share, r, words):
    """The line and the range of quoted words: in the line that was named, or in a near one of the same speaker."""
    at = R.found_in(share, r, words)
    if at:
        return r, at, ''
    near = [x for x in share.own if x['kind'] == r['kind'] and 0 < abs(x['n'] - r['n']) <= 6 and len(words.split()) > 2 and R.found_in(share, x, words)]
    if len(near) == 1:
        return near[0], R.found_in(share, near[0], words), 'the words stand in line %d' % near[0]['n']
    return r, R.found_in(share, r, words, True), 'the last words do not stand there; the range goes to the end of the paragraph'


def lines_in(text):
    good, bad = [], []
    for x in re.sub(r'\]\s*(?=\["[PNDEZ]")', ']\n', text).split('\n'):
        x = x.strip().rstrip(',')
        if x and not x.startswith('```') and x not in '[]':
            try:
                d = json.loads(x)
                (good if isinstance(d, list) and d and d[0] in ('P', 'N', 'D', 'E', 'Z') else bad).append(d if isinstance(d, list) else x)
            except ValueError:
                bad.append(x)
    return good, bad


# ---- the lenses ----

YES = re.compile(r'\W*(?:\(?[0-9a-c]\)?(?:\W|$)|options? \w+|yes|yeah|yep|ok|okay|sure|agreed?|of course|definitely|absolutely|go\b|do (?:it|that|so)|please do|fine|let.s|sounds? good|that.s it)', re.I)
NO = re.compile(r'\W*(?:no\b|nope|hell,? no|don.t|do not|never\b)', re.I)


def settle(p, points):
    """Whatever says yes and leads to an offer or a listed way accepts it, and what says no rejects it: readers took the one for the
    other in 3 of 12 cases. The reader's own act stays in "was"."""
    if p['act'] == 'answer' and any(points[x['id']]['act'] in ('offer', 'suggest') for x in p.get('to', ()) if x.get('id') in points and p['id'][:13] != x['id'][:13]):
        text = B.own(R.records()[B.bare(p['id'])].text[slice(*p['at'])])
        act = 'accept' if YES.match(text) else 'reject' if NO.match(text) else None
        if act:
            p.update(was=p['act'], act=act)


def sentence(text, at):
    """A range, widened to whole sentences."""
    a = max([m.end() for m in re.finditer(r'[.?!:]["*)”]*\s+|\n+(?:[-•*]|\d+\.)?\s*', text[:at[0]])], default=0)
    m = re.compile(r'[.?!]["*)”]*(?=\s|$)|\n').search(text, max(at[0], at[1] - 1))
    return [a, len(text[:m.end() if m else len(text)].rstrip())]


def lead(t, by):
    """The points that a place leads to: all that lie in its passage, else the smallest that holds it; else the record."""
    if not t.get('about'):
        return []
    there, record = t.get('about_at'), B.bare(t['about'][0])
    L = [p for p in by.get(record, ()) if p.get('at') and p['act'] != 'gone' and p['id'] != t['id']]
    if len(L) == 1 and record != B.bare(t['id']) and R.records()[record].who == 'curator':
        return L
    if not there or not L:
        return []
    size = lambda x: x[1] - x[0]
    inside = [p for p in L if B.over(p['at'], there) >= 0.8 * size(p['at'])]
    around = min((p for p in L if B.over(p['at'], there) >= 0.5 * size(there)), key=lambda p: size(p['at']), default=None) or max((p for p in L if B.over(p['at'], there)), key=lambda p: B.over(p['at'], there), default=None)
    return inside or ([around] if around else [])


def write(read, tag, by):
    """The lenses, from what was read. What stands there of records that were not read now stays. read: [(share, answer)]."""
    mine, home = {B.bare(r['id']) for s, _ in read for r in s.own}, W.everything()[0]
    parts = sorted({R.records()[i].part for i in mine if i in R.records()})
    old = {k: {x: B.stored('%s-%s' % (x, tag), home[k]) or [] for x in ('marks', 'names', 'episodes')} for k in parts}
    new, was, first = collections.defaultdict(list), collections.defaultdict(list), {}
    for k in parts:
        for p in old[k]['marks']:
            was[B.bare(p['id'])].append(p)
    for share, got in read:
        for x in got['good']:
            if x['what'] != 'point':
                continue
            L = new[B.bare(x['row']['id'])]
            twin = next((y for y in L if y['act'] == x['act'] and B.over(x['at'], y['at']) > 0.9 * max(x['at'][1] - x['at'][0], y['at'][1] - y['at'][0]) and R.alike(x['says'], y['says'])), None)
            if twin:
                twin['places'] += [t for t in x['places'] if t not in twin['places']]
            else:
                L.append(dict({k: x[k] for k in ('at', 'act', 'more', 'says', 'subject')}, kinds=[x['act']], ties=[], places=x['places'], share=share, n=x.get('episode'), refused=share_has_to(x)))
    held = collections.defaultdict(list)            # the points of each record, numbered
    for i, L in was.items():
        held[i] = [p for p in L if '.' in p['id']]
    for i in mine:
        gone = {p['id']: p for p in held[i]}
        L = R.numbered(i, new.get(i, []), [dict(p, says=p.get('says', ''), subject=p.get('subject', '')) for p in held[i] if p.get('at')])
        held[i] = [dict(id=p['id'], at=p['at'], act='gone', says=p['says'], subject=p['subject'], made=gone[p['id']].get('made', '')) if p['kinds'] == ['gone'] else p for p in L]
    fresh = [p for i in mine for p in held[i] if p.get('share')]
    fresh.sort(key=lambda p: (R.records()[B.bare(p['id'])].ts, p['at']))
    passages(fresh, held)
    for p in fresh:                                 # episodes: a number of a share, by the ID of its first point
        if p['n']:
            known = getattr(p['share'], 'known_ids', ())
            p['episode'] = known[p['n'] - 1] if p['n'] <= len(known) else first.setdefault((p['share'].name, p['n']), p['id'])
    for p in fresh:
        for t in p['places']:
            entry, i = {k: t[k] for k in ('how', 'seek') if t.get(k)}, B.bare(t['about'][0]) if t.get('about') else None
            if i and any(q['about'] == [i] and B.over(q['about_at'], t.get('about_at') or [0, 0]) for q in p['share'].quotes.get(B.bare(p['id']), ())):
                entry['how'] = 'quote'
            to = [x['id'] for x in lead(dict(t, id=p['id']), held)] or ([t['about'][0]] if i else [])
            entry.update({'at': t['about_at']} if t.get('about_at') else {})
            p.setdefault(t['link'], []).extend([dict(id=x, **entry) for x in to] or ([entry] if entry else []))
        if not p.pop('refused') and p['share'] is not None:
            p.setdefault('to', [])
    points = {p['id']: p for L in held.values() for p in L}
    for p in fresh:
        settle(p, points)
    said = collections.defaultdict(list)
    for share, got in read:
        empty = {x['row']['n'] for x in got['good'] if x['what'] == 'none'}
        for r in share.his():
            said[B.bare(r['id'])].append(r['n'] in empty)
    episodes = {(share.name, x['n']): x for share, got in read for x in got['good'] if x['what'] == 'episode'}
    known = {}
    for (name, n), x in episodes.items():
        share = next(s for s, _ in read if s.name == name)
        ids = getattr(share, 'known_ids', ())
        i = ids[n - 1] if n <= len(ids) else first.get((name, n))
        if i:
            known[i] = dict(id=i, **{k: x[k] for k in ('subject', 'wanted', 'came')})
    for i in first.values():
        known.setdefault(i, dict(id=i, subject=points[i]['subject'], wanted='', came=''))
    fields = ('id', 'at', 'act', 'was', 'more', 'says', 'subject', 'episode', *I.LINKS, 'made')
    when = lambda x: (R.records()[B.bare(x['id'])].ts, x.get('at') or [0])
    for k in parts:
        P = [{f: p[f] for f in fields if p.get(f) not in (None, '') and (p.get(f) or f in ('to', 'at'))} for i, L in held.items() if i in R.records() and R.records()[i].part == k for p in L]
        have = {B.bare(p['id']) for p in P if p['act'] != 'gone'}
        P += [dict(id=i, act='none' if all(L) else 'unread') for i, L in said.items() if i not in have and R.records()[i].part == k]
        P += [p for i, L in was.items() if i not in mine and R.records()[i].part == k for p in L if '.' not in p['id']]
        D = [x for x in old[k]['names'] if x['id'] not in mine] + [dict(id=B.bare(x['row']['id']), at=x['at'], name=x['name']) for _, got in read for x in got['good'] if x['what'] == 'name' and R.records()[B.bare(x['row']['id'])].part == k]
        E = {x['id']: x for x in old[k]['episodes'] if B.bare(x['id']) not in mine}
        E.update({i: x for i, x in known.items() if R.records()[B.bare(i)].part == k})
        for lens, L in (('marks', P), ('names', D), ('episodes', list(E.values()))):
            if L or old[k][lens]:
                B.store('%s-%s' % (lens, tag), home[k], sorted(L, key=when), by, ('conversation', 'quotes'))


def share_has_to(x):
    """Whether the script refused where a point goes back to."""
    return not any(t['link'] == 'to' for t in x['places']) if 'episode' in x else True


def passages(fresh, held):
    """A passage of the coordinator's that a later point goes back to, and that no point holds, becomes one by script: an inform with the
    words of the whole sentence. So no reader has to foresee what the curator will answer."""
    for p in list(fresh):
        for t in p['places']:
            i = B.bare(t['about'][0]) if t.get('about') else None
            if i not in R.records() or not t.get('about_at') or i == B.bare(p['id']) or R.records()[i].who != 'coordinator' or R.records()[i].part != R.records()[B.bare(p['id'])].part:
                continue
            if lead(dict(t, id=p['id']), held) or not held.get(i) and i not in {B.bare(r['id']) for r in p['share'].rows}:
                continue
            at = sentence(R.records()[i].text, t['about_at'])
            gone = next((q for q in held[i] if q['act'] == 'gone' and q.get('made') and B.over(q['at'], at) > 0.9 * (at[1] - at[0])), None)
            q = dict(id=gone['id'] if gone else '%s.%d' % (i, max([int(q['id'].partition('.')[2]) for q in held[i]], default=0) + 1), at=at, act='inform', more=[], says='', subject=p['subject'], made='script')
            held[i] = [x for x in held[i] if x is not gone] + [q]


# ---- the first go ----

WRAP = '''#!/bin/sh
# The reader sees its own text alone: no settings, no other system prompt. The cap ends a session that runs away.
# To write a text into the cache costs twice its price, and nobody reads these texts again.
export CLAUDE_CODE_MAX_OUTPUT_TOKENS=%d DISABLE_PROMPT_CACHING=1
exec claude --setting-sources '' --system-prompt "$(cat '%s')" "$@"
'''


def wrapped(S, most, system):
    with open(S.out + '/system.txt', 'w') as f:
        f.write(system)
    with open(S.claude, 'w') as f:
        f.write(WRAP % (most, S.out + '/system.txt'))
    os.chmod(S.claude, 0o755)


def names(a, given=()):
    """Which model is small, middle and large: kept in the run's folder."""
    path = a['out'] + '/readers.json'
    os.makedirs(a['out'], exist_ok=True)
    if given:
        with open(path, 'w') as f:
            json.dump(dict(x.split('=') for x in given), f)
    if not os.path.exists(path):
        sys.exit('say first which models are meant: marker.py ARGS.json --with small=NAME middle=NAME large=NAME')
    with open(path) as f:
        return json.load(f)


class Run:
    """One reading of the settings."""

    def __init__(self, a, n, write_only=False):
        r = a['readings'][n]
        self.a, self.n, self.r, self.tag = a, n, r, a.get('name', 'p') + n
        self.form = Form(r.get('to', True), r.get('all', False), r.get('checks'), r['cut'] == 'turn')
        self.S = R.Reading('%s/%s' % (a['out'], n), a.get('lanes', 8), a.get('most', 48000), r.get('limit', 200000), self.form)
        self.S.stopped = write_only
        wrapped(self.S, a.get('most', 48000), self.form.system)
        self.role = (names(a).get(r['reader'], r['reader']), r['effort'])
        self.by = 'the %s reader at %s, instruction.py@%s' % (r['reader'], r['effort'], B.commit_of('instruction.py').partition('@')[2])
        self.read, self.lock = [], threading.Lock()

    def groups(self):
        """The shares of each stretch, in order."""
        for what in self.r.get('stretches', self.a['stretches']):
            if isinstance(what, dict):
                with open(what['passages'].replace('OUT', self.a['out'])) as f:
                    picks = json.load(f)
                yield [Passages(picks[k:k + 20], 'passages-%d' % (k // 20 + 1)) for k in range(0, len(picks), 20)]
            else:
                yield pieces(R.Share(what), self.r['cut'])

    def ground(self, share):
        """What a share needs of other marks: for a turn, what waits and the episodes so far; for a check, the points."""
        from marks import Marks
        if self.r.get('checks'):
            M = Marks(self.a.get('name', 'p') + self.r['checks'], [share.part] if share.part else None)
            line = {B.bare(r['id']): r['n'] for r in share.own}
            share.given = [dict(p, line=line[B.bare(i)], words=M.words(p)) for i, p in M.points.items() if B.bare(i) in line and not p.get('made')]
        elif self.form.turn and self.form.to:
            M = Marks(self.tag, [share.part])
            ids, now = {B.bare(r['id']) for r in self.whole.rows}, self.whole.records[B.bare(share.own[0]['id'])].ts
            before = sorted((x for x in [y[:3] for y in M.owed() if y[0] not in ('closed', 'replaced', 'taken back')] + [('no word yet', '', p) for p in M.unanswered()] if B.bare(x[2]['id']) in ids and M.ts(x[2]) < now), key=lambda x: (M.ts(x[2]), x[2]['at']))
            k = len(share.before)
            share.before = share.before + [(B.bare(p['id']), p['at']) for _, _, p in before]
            share.waits = ['B%d %s, %s, %s: %s' % (k + n, M.who(p['id']), p['act'], s, p.get('says') or M.words(p)) for n, (s, _, p) in enumerate(before, 1)]
            E = [e for e in M.episodes.values() if B.bare(e['id']) in ids and M.text[B.bare(e['id'])].ts < now]
            share.known_ids, share.known = [e['id'] for e in E], [(n, e['subject']) for n, e in enumerate(E, 1)]

    def ask(self, share, group):
        self.ground(share)
        got = self.S.one(Job('read:%s:%s' % (share.name, self.n), self.role, self.form.prompt(share), share))
        if got:
            with self.lock:
                self.read.append((share, got))
                write([(share, got)] if self.form.turn and self.form.to else [x for x in self.read if x[0] in group], self.tag, self.by)
        return got

    def go(self):
        groups = list(self.groups())
        lanes = self.S.lanes
        if self.form.turn and self.form.to:             # each turn needs the marks of those before it
            def row(g):
                one = Run.__new__(Run)
                one.__dict__.update(self.__dict__, whole=Whole(g))
                for share in g:
                    if not one.ask(share, g):
                        return
            jobs = [(row, (g,)) for g in groups]
        else:
            jobs = [(self.ask, (s, g)) for g in groups for s in g]
        with concurrent.futures.ThreadPoolExecutor(lanes) as pool:
            for x in [pool.submit(f, *y) for f, y in jobs]:
                x.result()
        shares = [s for g in groups for s in g]
        done = {id(s): g for s, g in self.read}
        with open(self.S.out + '/faults.jsonl', 'w') as f:
            for s, g in self.read:
                f.writelines(json.dumps(x, ensure_ascii=False) + '\n' for x in [dict(share=s.name, line=d, why=why) for d, why in g['wrong']] + [dict(share=s.name, moved=x['moved'], says=x['says']) for x in g['good'] if x.get('moved')])
        his = sum(len(B.words_of(B.own(r['text']))) for s, _ in self.read for r in s.his())
        state = dict(reading=self.n, read=len(done), of=len(shares), points=sum(x['what'] == 'point' for _, g in self.read for x in g['good']), wrong=sum(len(g['wrong']) for _, g in self.read), asked_again=sum(g['again'] for _, g in self.read),
                     unread=sum(len(g['unread']) for _, g in self.read), words=his, uncovered=sum(n for s, g in self.read if not isinstance(s, Passages) for _, _, n in g['uncovered']), cut_off=sum(not g['ended'] for _, g in self.read))
        with open(self.S.out + '/state.json', 'w') as f:
            json.dump(state, f)
        print(json.dumps(state))


class Whole:
    """The rows of a stretch that is read turn by turn."""

    def __init__(self, group):
        self.rows, self.records = [r for s in group for r in s.own], group[0].records


# ---- the later goes ----

def over(a, go, tag, reader, effort, only=None):
    """A question over points. only: the IDs to ask about."""
    import marks
    tags = tag.split('+')
    M = marks.Marks(tags[0])
    S = Sessions('%s/%s-%s.%s' % (a['out'], go, tag, reader), a.get('lanes', 8), '%s/%s-%s.%s/claude.sh' % (os.path.abspath(a['out']), go, tag, reader))
    wrapped(S, a.get('most', 48000), 'You answer exactly in the form that is asked for.')
    role, by, name = (names(a).get(reader, reader), effort), 'the %s reader at %s, instruction.py@%s' % (reader, effort, B.commit_of('instruction.py').partition('@')[2]), '%s-%s.%s' % (go, tag, reader)
    if go == 'topics':
        return topics(a, S, role, [marks.Marks(t) for t in tags], tags, name)
    if go == 'closings':
        return closings(a, S, role, by, M, tag, name)
    if go == 'again':
        return again(S, role, by, M, tag, name, only)
    fits = {'extras': lambda p: True, 'claims': lambda p: p['act'] in ('inform', 'answer') and I.DONE not in p['more'], 'asked': lambda p: p['act'] in ('promise', 'accept', 'decide') or I.DONE in p['more']}[go]
    P = [p for i, p in M.points.items() if (not only or i in only) and not p.get('made') and fits(p) and (go == 'extras' or M.who(i) == 'coordinator')]
    names_of = {'extras': I.MEANT + I.ACROSS, 'claims': I.CLAIMS, 'asked': I.ASKED}[go]

    def show(n, p):
        to = [M.words(M.points[t['id']]) if t['id'] in M.points else M.text[B.bare(t['id'])].text[slice(*t['at'])] if t.get('at') and B.bare(t['id']) in M.text else '' for t in p.get('to', ()) if t.get('id')]
        to = ' / '.join(cut(x, 300) for x in to if x)
        return '%d. %s, %s: "%s"%s' % (n, M.who(p['id']), p['act'], cut(M.words(p), 900), '\n   to: "%s"' % to if to else '')

    def checker(some):
        def check(text):
            got, bad = {}, []
            for x in lines_any(text):
                n = R.number(x[0]) if x else None
                if not n or n > len(some):
                    bad.append('no such number: ' + json.dumps(x))
                    continue
                said = [str(y) for y in x[1:] if y != '-']
                wrong = [y for y in said if y not in names_of] + (['one name'] if go != 'extras' and len(said) > 1 else []) + (['at most one of ' + ', '.join(I.ACROSS)] if sum(y in I.ACROSS for y in said) > 1 else [])
                bad += ['number %d: %s' % (n, ', '.join(wrong))] * bool(wrong)
                got[n] = said
            bad += ['no line for %s' % ', '.join(str(n) for n in range(1, len(some) + 1) if n not in got)] * (len(got) < len(some))
            return got, bad
        return check
    groups = [P[k:k + BATCH] for k in range(0, len(P), BATCH)]
    got = S.ask([Job('%s:%d' % (go, k), role, I.OVER % '\n'.join(show(n, p) for n, p in enumerate(g, 1)) + I.ASKS[go], checker(g)) for k, g in enumerate(groups)])
    lines = [dict(id=p['id'], **({'more': x[n]} if go == 'extras' else {'ground' if go == 'claims' else 'asked': (x[n] or ['-'])[0]})) for g, x in zip(groups, got) if x for n, p in enumerate(g, 1)]
    keep(name, lines, by, 'marks-' + tag)
    print('%s: %d points' % (name, len(lines)))


def cut(text, n):
    text = ' '.join(text.split())
    return text if len(text) <= n else text[:n * 2 // 3] + ' [...] ' + text[-n // 3:]


def lines_any(text):
    """The JSON lists of an answer, one a line or all in a list around them."""
    out = []
    for x in re.findall(r'\[(?:[^\[\]"]|"(?:[^"\\]|\\.)*"|\[[^\[\]]*\])*\]', text):
        try:
            d = json.loads(x)
            out += d if d and all(isinstance(y, list) for y in d) else [d]
        except ValueError:
            pass
    return out


def keep(name, lines, by, on, records=()):
    """Stores lines, each in the file of its part; what stood there of other points stays, but not of these records."""
    home, by_part = W.everything()[0], collections.defaultdict(list)
    for x in lines:
        by_part[R.records()[B.bare(x['id'])].part].append(x)
    for k, L in by_part.items():
        new = {x['id'] for x in L}
        L += [x for x in B.stored(name, home[k]) or () if x['id'] not in new and B.bare(x['id']) not in records]
        B.store(name, home[k], sorted(L, key=lambda x: (R.records()[B.bare(x['id'])].ts, int(x['id'].partition('.')[2] or 0))), by, (on,))


def topics(a, S, role, readings, tags, name):
    """All subjects of these readings into one list on two levels: OUT/topics.json {subject: [wide, narrow]}, and for each point as a lens."""
    said = collections.OrderedDict()
    for M in readings:
        for p in M.points.values():
            if p.get('says'):
                said.setdefault(p['subject'].strip().lower(), p['says'])
    L = list(said)

    def check(text):
        got, bad = {}, []
        for x in lines_any(text):
            if len(x) != 3 or not isinstance(x[2], list):
                bad.append('no line of the form [wide, narrow, [numbers]]: ' + json.dumps(x)[:80])
                continue
            for n in x[2]:
                if not R.number(n) or n > len(L) or n in got:
                    bad.append('number %s: there is none, or it stands in two topics' % n)
                else:
                    got[n] = x[:2]
        bad += ['in no topic: %s' % ', '.join(str(n) for n in range(1, len(L) + 1) if n not in got)] * (len(got) < len(L))
        return {L[n - 1]: x for n, x in got.items()}, bad
    got = S.ask([Job('topics:all', role, I.TOPICS % '\n'.join('%d. %s (%s)' % (n, s, said[s]) for n, s in enumerate(L, 1)), check)])[0]
    if got:
        with open(a['out'] + '/topics.json', 'w') as f:
            json.dump(got, f, ensure_ascii=False, indent=0)
        for t, M in zip(tags, readings):
            keep(name.replace('+'.join(tags), t), [dict(id=i, topic=list(got[p['subject'].strip().lower()])) for i, p in M.points.items() if p['subject'].strip().lower() in got], 'marker.py, topics of all subjects', 'marks-' + t)
        print('%d subjects in %d narrow topics under %d wide ones' % (len(L), len({tuple(x) for x in got.values()}), len({x[0] for x in got.values()})))


def again(S, role, by, M, tag, name, only=None, own=150, before=100):
    """Which points say an earlier one again, or take its place: asked over the sentences of a part's points, in order."""
    parts = collections.defaultdict(list)
    for i, p in M.points.items():
        if not p.get('made') and p.get('says') and (not only or i in only):
            parts[M.text[B.bare(i)].part].append(p)
    groups = [(L[max(0, k - before):k + own], min(k, before)) for L in parts.values() for k in range(0, len(L), own)]

    def checker(some, first):
        def check(text):
            got, bad = [], []
            for x in lines_any(text):
                if x == ['Z']:
                    continue
                n, m = (R.number(x[0]), R.number(x[2])) if len(x) == 3 else (None, None)
                if not n or not m or not first < n <= len(some) or m >= n or x[1] not in ('restates', 'replaces'):
                    bad.append('no line of the form [number, "restates" or "replaces", earlier number]: ' + json.dumps(x))
                elif x[1] == 'replaces' or M.who(some[n - 1]['id']) == M.who(some[m - 1]['id']):          # what the other says is not said again
                    got.append((n, x[1], m))
            return got, bad + ['the last line ["Z"] is missing'] * ('"Z"' not in text)
        return check
    show = lambda n, p: '%d. %s, %s: %s' % (n, M.who(p['id']), '+'.join([p['act'], *[x for x in p['more'] if x == I.DONE]]), p['says'])
    got = S.ask([Job('again:%d' % k, role, I.AGAIN % ('\n'.join(show(n, p) for n, p in enumerate(g, 1)), first + 1), checker(g, first)) for k, (g, first) in enumerate(groups)])
    lines = [{'id': p['id'], **{v: [g[m - 1]['id'] for n, w, m in x if g[n - 1] is p and w == v] for v in ('restates', 'replaces')}} for (g, first), x in zip(groups, got) if x is not None for p in g[first:]]
    keep(name, lines, by, 'marks-' + tag)
    print('%s: %d points, %d say one again, %d take the place of one' % (name, len(lines), sum(bool(x['restates']) for x in lines), sum(bool(x['replaces']) for x in lines)))


def closings(a, S, role, by, M, tag, name):
    """For each open point: does a later point on its topic, or a commit, settle it or bring it back?"""
    with open(a['out'] + '/topics.json') as f:
        T = json.load(f)
    topic = lambda p: T.get(p['subject'].strip().lower())
    log = [x.split('\t') for x in B.lenses.git('log', 'origin/main', '--since=2026-08-01', '--format=%h%x09%cI%x09%s').stdout.decode().split('\n') if x]
    rare = lambda text: {w for w, _, _ in B.words_of(text) if len(w) > 4}
    waiting = [p for state, _, p, _ in M.owed() if state not in ('closed', 'replaced', 'taken back')] + [p for i, p in M.points.items() if M.who(i) == 'coordinator' and (p['act'] == 'decide' or 'deferred' in p['more']) and p['act'] != 'promise']
    items = []
    for p in waiting:
        ts = M.text[B.bare(p['id'])].ts
        later = [q for i, q in M.points.items() if topic(q) and topic(q) == topic(p) and M.text[B.bare(i)].ts > ts and q.get('says')][:14]
        end = W.seconds(ts) + 3 * 86400
        near = sorted((c for c in log if ts[:19] < utc(c[1]) and W.seconds(utc(c[1]) + 'Z') < end), key=lambda c: -len(rare(c[2]) & rare(p.get('says', '') + ' ' + p['subject'])))[:6]
        near = [c for c in near if len(rare(c[2]) & rare(p.get('says', '') + ' ' + p['subject'])) > 1]
        if later or near:
            items.append((p, [(q['id'], '%s, %s: %s' % (M.who(q['id']), '+'.join([q['act'], *q['more']]), q['says'])) for q in later] + [(c[0], 'commit: ' + c[2]) for c in near]))

    def checker(some):
        def check(text):
            got, bad = {}, []
            for x in lines_any(text):
                n = R.number(x[0]) if x else None
                ok = n and n <= len(some) and (len(x) == 2 and x[1] == '-' or len(x) == 3 and x[1] in ('settled', 'back') and len(str(x[2])) == 1 and 0 <= ord(str(x[2])) - 97 < len(some[n - 1][1]))
                if ok:
                    got[n] = x[1:]
                else:
                    bad.append('no such line: ' + json.dumps(x))
            bad += ['no line for %s' % ', '.join(str(n) for n in range(1, len(some) + 1) if n not in got)] * (len(got) < len(some))
            return got, bad
        return check
    groups = [items[k:k + 20] for k in range(0, len(items), 20)]
    show = lambda n, p, L: '%d. %s, %s: %s\n   "%s"\n%s' % (n, M.who(p['id']), p['act'], p.get('says', ''), cut(M.words(p), 400), '\n'.join('   %s) %s' % (chr(97 + k), x) for k, (_, x) in enumerate(L)))
    got = S.ask([Job('closings:%d' % k, role, I.CLOSINGS % '\n'.join(show(n, *x) for n, x in enumerate(g, 1)), checker(g)) for k, g in enumerate(groups)])
    lines = [dict(id=g[n - 1][0]['id'], how=x[0], by=g[n - 1][1][ord(x[1]) - 97][0]) for g, y in zip(groups, got) if y for n, x in sorted(y.items()) if x[0] != '-']
    keep(name, lines, by, 'marks-' + tag)
    print('%s: %d open points asked about, %d found settled, %d brought back' % (name, len(items), sum(x['how'] == 'settled' for x in lines), sum(x['how'] == 'back' for x in lines)))


def utc(stamp):
    return W.lenses.iso(datetime.datetime.fromisoformat(stamp).timestamp())[:19]


# ---- the command ----

def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    if what[:1] == ('--with',):
        return names(a, what[1:]) and None
    if what[:1] == ('--over',):
        return over(a, *what[1:5])
    if what[:1] == ('--state',):
        for n in sorted(os.listdir(a['out'])):
            if os.path.exists('%s/%s/log.tsv' % (a['out'], n)):
                print('--', n)
                spent('%s/%s' % (a['out'], n))
        return
    if what[:1] == ('--prompt',):
        x = Run(a, what[1])
        L = [s for g in x.groups() for s in g]
        share = L[int(what[2]) - 1 if len(what) > 2 else 0]
        x.whole = Whole([share])
        x.ground(share)
        return print(*(['<system>', x.form.system, '</system>', ''] if x.form.turn else []), x.form.prompt(share), sep='\n')
    only = [x for x in what if x != '--write'] or list(a['readings'])
    runs = [Run(a, n, '--write' in what) for n in only]
    slots = threading.BoundedSemaphore(a.get('lanes', 8))          # so many sessions at once for all readings together

    def in_turn(call):
        def of(*x, **y):
            with slots:
                return call(*x, **y) if not any(r.S.stopped for r in runs) else ('', False)
        return of
    for r in runs:
        r.S.call = in_turn(r.S.call)

    def stop(*_):                               # each Sessions had set the signal for itself alone
        for r in runs:
            r.S.stopped = True
            for p in list(r.S.running):
                p.terminate()
        sys.exit('stopped; the same command goes on from here')
    for s in (signal.SIGTERM, signal.SIGINT):
        signal.signal(s, stop)
    with concurrent.futures.ThreadPoolExecutor(len(runs)) as pool:
        for x in [pool.submit(r.go) for r in runs]:
            x.result()


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 and sys.argv[1][:1] != '-' else print(__doc__)
