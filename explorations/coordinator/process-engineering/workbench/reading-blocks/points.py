#!/usr/bin/env python3
"""points.py: takes things out of the marks that the reading left (points, ties, episodes), by script alone. A study starts here and
not at the conversation.

  points.py --kind question --who curator            all points of a kind, or of several (question,proposal), in order of time
  points.py --about 'heap|memory' --who curator      the points whose sentence or subject fits a pattern: what a worker's brief on
                                                     one matter needs of what was asked, ordered, decided and corrected there
  points.py --owed                                   what waits: open, taken on, or said to be done and not closed. --news: what
                                                     the coordinator settled alone and nobody has answered
  points.py --back ID                                the way back from a point, tie by tie, to where the matter began
  points.py --sizes                                  how many of each kind and tie

  Where: --in ID, ID..ID, or FROM [TO], such as 2026-12-22 (without it, all that is read); --tag T for the lenses of one reader
  Form:  --json, a line for each point with its words, its episode and its ties, ready to be the ground of a further lens;
         --count, the number alone

A point is owed, by the lens of the ties:
  what can wait   of the curator's: every point but a statement or a report, and but a decision that only says no. Of the
                  coordinator's: a promise, and a question or a proposal, which wait for the curator
  open            no tie leads to it but "takes up" and "repeats"
  taken on        the coordinator has accepted it, or has started or promised it
  said            the coordinator has answered it or refused it, and nothing else shows it
  closed          the curator has accepted the answer; or the words of the answer name a commit; or the curator took the point
                  back. A question or a proposal of the coordinator's is closed when the curator answers, accepts or rejects it
A point that the same person repeats shares its state with the earlier one, which is shown, with the number of times. Silence
closes nothing. Whether work that nobody spoke of again was done, no tie can tell: that takes a look at the commits.
"""
import collections
import json
import re
import signal
import sys

import blocks as B

HIS = {'question', 'request', 'proposal', 'decision', 'correction', 'criterion', 'promise'}
MINE = {'question', 'proposal', 'promise'}
HASH = re.compile(r'(?<![\w/-])(?=[0-9a-f]*\d)[0-9a-f]{7,40}(?![\w-])')


class Marks:
    """The lenses of one reader for the whole conversation, or for some parts of it."""

    def __init__(self, tag='', parts=None):
        name = lambda x: x + ('-' + tag if tag else '')
        self.text = {t.id: t for t in B.texts()}
        self.points, self.ties, self.to, self.episode = {}, collections.defaultdict(list), collections.defaultdict(list), {}
        for p in parts or B.W.everything()[0]:
            for x in B.stored(name('points'), p) or ():
                if x.get('at') and B.kinds(x) != ['gone']:
                    self.points[x['id']] = x
            for t in B.stored(name('ties'), p) or ():
                self.ties[t['id']].append(t)
                for one in t['about']:
                    self.to[one].append(t)
            cuts, now = {e['id']: e for e in B.stored(name('episodes'), p) or ()}, None
            for r in B.W.rows(p) if cuts else ():
                now = cuts.get(B.bare(r['id']), now)
                self.episode.setdefault(B.bare(r['id']), now)
        when = lambda p: (self.text[B.bare(p['id'])].ts, p['at'])
        self.points = {p['id']: p for p in sorted(self.points.values(), key=when)}

    def who(self, i):
        return self.text[B.bare(i)].who if B.bare(i) in self.text else 'work'

    def words(self, p):
        return self.text[B.bare(p['id'])].text[slice(*p['at'])]

    def line(self, p):
        e = self.episode.get(B.bare(p['id']))
        return dict(p, who=self.who(p['id']), ts=self.text[B.bare(p['id'])].ts, words=self.words(p), ties=[{k: v for k, v in t.items() if k != 'id'} for t in self.ties[p['id']]],
                    answered=[dict(id=t['id'], tie=t['tie']) for t in self.to[p['id']]], **({'episode': e['id'], 'episode_subject': e['subject']} if e else {}))

    # ---- what waits ----

    def owed(self):
        """[(state, the point, the points that repeat it, what shows the state)] of all that can wait, and the coordinator's decisions."""
        first = {}

        def root(i, seen=()):
            for t in self.ties.get(i, ()):
                if t['tie'] == 'repeats' and i not in seen:
                    for one in t['about']:
                        if one in self.points and one != i and self.who(one) == self.who(i):
                            return root(one, (*seen, i))
            return i
        for i in self.points:
            first[i] = root(i)
        same = collections.defaultdict(list)
        for i, r in first.items():
            same[r].append(i)
        out, news = [], []
        for r, group in same.items():
            p, who = self.points[r], self.who(r)
            kinds = set(B.kinds(p))
            if who == 'coordinator' and 'decision' in kinds:
                if not any(self.who(t['id']) == 'curator' for i in group for t in self.to[i]):
                    news.append(p)
                continue
            if not kinds & (HIS if who == 'curator' else MINE) or kinds == {'decision'} and {t['tie'] for t in self.ties[r]} == {'rejects'}:
                continue
            out.append((*self.state(group, who), p, [i for i in group if i != r]))
        return out, news

    def state(self, group, who):
        ties = [t for i in group for t in self.to[i] if t['id'] not in group]
        other = [t for t in ties if self.who(t['id']) != who]
        if who == 'coordinator' and not {'promise'} & {k for i in group for k in B.kinds(self.points[i])}:
            for t in other:
                if t['tie'] in ('answers', 'accepts', 'rejects'):
                    return 'closed', t['id']
            return 'open', ''
        for t in ties:              # the speaker takes it back
            if self.who(t['id']) == who == 'curator' and t['tie'] == 'rejects':
                return 'closed', t['id']
        # who says that it is done: the coordinator, of a point of the curator's as of its own promise
        said = [t for t in ties if self.who(t['id']) == 'coordinator' and t['tie'] in ('answers', 'rejects') and t['id'] in self.points]
        for t in said:
            for u in self.to[t['id']]:
                if self.who(u['id']) == 'curator' and u['tie'] == 'accepts':
                    return 'closed', u['id']
            if HASH.search(self.words(self.points[t['id']])):
                return 'closed', t['id']
        if who == 'coordinator' and any(self.who(t['id']) == 'curator' and t['tie'] == 'rejects' for t in ties):
            return 'closed', next(t['id'] for t in ties if self.who(t['id']) == 'curator' and t['tie'] == 'rejects')
        if said:
            return 'said', said[-1]['id']
        on = [t for t in ties if self.who(t['id']) == 'coordinator' and t['tie'] == 'accepts']
        return ('taken on', on[-1]['id']) if on else ('open', '')

    # ---- the way back ----

    def back(self, i):
        """The chain of ties from a point to where it began: [(tie, the ID it leads to, its words)]."""
        out, seen = [], set()
        while i not in seen:
            seen.add(i)
            ties = [t for t in self.ties.get(i, ()) if t['about'] or 'seek' in t or t.get('how') == 'page']
            if not ties:
                break
            t = ties[0]
            if not t['about']:
                out.append((t['tie'], '', 'a passage of a page' if t.get('how') == 'page' else 'before: ' + t.get('seek', '')))
                break
            there, at = t['about'][0], t.get('about_at')
            text = self.text.get(B.bare(there))
            out.append((t['tie'], there, self.points[there]['says'] if there in self.points else ' '.join(text.text[slice(*at)].split())[:200] if text and at else 'work' if not text else 'the text as a whole'))
            i = there if there in self.points else next((x for x in self.points if B.bare(x) == B.bare(there) and self.ties.get(x) and self.ties[x][0]['about']), there)
        return out


def parts_of(where):
    """The parts of a stretch, and a test whether a record lies in it."""
    if not where:
        return None, lambda t: True
    if B.W.is_id(where[0].partition('..')[0]):
        c, rows = B.W.stretch(where[0])
        ids = {B.bare(r['id']) for r in rows}
        return [B.W.part_named(c)[0]], lambda t: t.id in ids
    a, b = B.W.span(*where[:2])
    return None, lambda t: a <= t.ts <= b


def main(*what):
    o, name = collections.defaultdict(list), None
    for x in what:
        if x.startswith('--'):
            name = x[2:]
            o[name]
        else:
            o[name].append(x)
    parts, inside = parts_of(o.get('in'))
    M = Marks((o.get('tag') or [''])[0], parts)
    here = {i for i in M.points if inside(M.text[B.bare(i)])}
    fits = lambda p: p['id'] in here and (not o.get('who') or M.who(p['id']) == o['who'][0]) and (not o.get('about') or re.search(o['about'][0], p['says'] + ' ' + p['subject'], re.I)) and (
        not o.get('kind') or set(B.kinds(p)) & set(o['kind'][0].split(',')))
    stamp = lambda i: M.text[B.bare(i)].ts[5:16].replace('T', ' ')
    if 'back' in o:
        i = next(i for i in M.points if i.startswith(o['back'][0]))
        print('%s %s %s: %s' % (i, stamp(i), M.who(i), M.points[i]['says']))
        for tie, there, said in M.back(i):
            print('  %s %s%s %s' % (tie, there, ' ' + stamp(there) if B.bare(there) in M.text else '', said))
    elif 'owed' in o or 'news' in o:
        owed, news = M.owed()
        news = [p for p in news if fits(p)]
        owed = [x for x in owed if fits(x[2])]
        count = collections.Counter((M.who(p['id']), state) for state, _, p, _ in owed)
        print('; '.join('%s: %s' % (w, ', '.join('%s %d' % (s, count[w, s]) for s in ('open', 'taken on', 'said', 'closed'))) for w in ('curator', 'coordinator')) + '; settled by the coordinator alone %d' % len(news))
        for state, by, p, more in owed if 'owed' in o and 'count' not in o else ():
            if state != 'closed':
                print(json.dumps(dict(M.line(p), state=state, by=by, repeated=more), ensure_ascii=False) if 'json' in o else '%s %s %s, %s%s%s: %s' % (
                    p['id'], stamp(p['id']), M.who(p['id']), state, ' by ' + by if by else '', ', said %d times' % (len(more) + 1) if more else '', p['says']))
        for p in news if 'news' in o and 'count' not in o else ():
            print(json.dumps(M.line(p), ensure_ascii=False) if 'json' in o else '%s %s settled alone: %s' % (p['id'], stamp(p['id']), p['says']))
    elif 'sizes' in o:
        for w in ('curator', 'coordinator'):
            P = [p for p in M.points.values() if fits(p) and M.who(p['id']) == w]
            print('%s: %d points; %s; ties: %s' % (w, len(P), ', '.join('%s %d' % x for x in collections.Counter(k for p in P for k in B.kinds(p)).most_common()),
                  ', '.join('%s %d' % x for x in collections.Counter(t['tie'] for p in P for t in M.ties[p['id']]).most_common())))
    else:
        P = [p for p in M.points.values() if fits(p)]
        if 'count' in o:
            return print(len(P))
        for p in P:
            print(json.dumps(M.line(p), ensure_ascii=False) if 'json' in o else '%s %s %s, %s: %s\n    "%s"' % (p['id'], stamp(p['id']), M.who(p['id']), '+'.join(B.kinds(p)), p['says'], ' '.join(M.words(p).split())[:300]))


if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)           # "| head" ends it without a word
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
