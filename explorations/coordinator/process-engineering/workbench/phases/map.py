#!/usr/bin/env python3
"""map.py: the map of the talk, from the phases down to the words. It stores nothing: it joins the lenses phases, events, annotations, glosses,
across, agreements, mistakes, commits, runs and workers. An episode is a chain of messages that belong to one thing; a message can lie in several.

  map.py                             the phases, in order of time, on two tracks: "work", what is built, and "way", how the two work
  map.py 7                           one phase: what set it off, its turns with the curator's words, how it ended, what was launched, landed and
                                     changed meanwhile, the topics talked about more than elsewhere
  map.py 7 --episodes                the episodes under it, a line for each: ID, time, curator's messages, faults found, wanted | came
  map.py ID                          an episode, by its ID or by any message in it: its messages in order, each point as one sentence, the
                                     curator's in full; what was launched and committed; agreed and what became of it; mistakes in it
  map.py ID --chain                  the episodes tied to it over all weeks, before and after: said again, replaced, not kept, finished
  map.py --find 'WORDS' [FROM TO]    episodes and phases whose name, wish or outcome fits a pattern
  map.py --at TIME|ID                the phases and episodes then

Down from an episode: workbench.py ID -C 2 for the talk around a message, workbench.py --inside CALL for a worker that it launched.
Up: whatever has the ID of a message has its episode and its phases.
"""
import collections, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import events                                                             # noqa: E402
import phases                                                             # noqa: E402
from phases import A, Marks                                               # noqa: E402

TIES = {'to': 'goes back to', 'restates': 'says again', 'replaces': 'takes the place of'}


def lens(name):
    out = collections.defaultdict(list)
    for f in glob.glob(events.LENSES + name + '/*.jsonl'):
        for r in map(json.loads, list(open(f))[1:]):
            out[r['id']].append(r)
    return out


class Map:
    def __init__(self):
        self.M = Marks(A.lens())
        self.L = phases.episodes(self.M)
        self.E = {e['id']: e for e in self.L}
        self.of = {p['id']: e['id'] for e in self.L for p in e['points']}
        d = json.load(open(phases.LENS)) if os.path.exists(phases.LENS) else {'phases': [], 'by': 'nobody'}
        self.P, self.by = d['phases'], d['by']
        self.P.sort(key=lambda p: self.E[p['from']]['ts'])

    def track(self, e):
        n = collections.Counter((p['topic'][0] in events.WAY) for p in e['points'] if p.get('topic'))
        return 'way' if n[True] > n[False] else 'work'

    def when(self, p):
        return self.E[p['from']]['ts'], max([self.E[p['to']]['ts']] + [self.E[t['episode']]['ts'] for t in p['turns']])

    def under(self, p):
        a, b = self.when(p)
        return [e for e in self.L if a <= e['ts'] <= b and self.track(e) == p['track']]

    def head(self, n):
        p = self.P[n - 1]
        (a, b), c = self.when(p), p['closed']
        return '%2d %-4s %s to %s  %s (%d episodes)%s' % (n, p['track'], 'before' if p['began'] else a[5:10], 'goes on' if p['open'] else b[5:10], p['name'], len(self.under(p)), '; %s on %s' % (c['how'], self.E[c['episode']]['ts'][5:10]) if c else '')

    def line(self, e):
        return '%s %s %2d [%d] %s | %s' % (e['id'], e['ts'][5:16].replace('T', ' '), len({p['id'].split('.')[0] for p in e['mine']}), e['faults'], e['wanted'], e['came'])

    def words(self, i, most):
        """What the curator said in an episode: what finds fault, wants or settles first, what is to last before what is for once."""
        weigh = lambda p: (p['act'] in ('reject', 'decide', 'request', 'question', 'accept')) + 2 * ('standing' in p['more']) + 2 * (p['act'] == 'reject' or 'negative' in p['more']) + (len(self.M.words(p)) > 40)
        L = sorted(self.E[i]['mine'], key=lambda p: -weigh(p))[:most]
        return ['        %s %s: "%s"' % (p['id'], p['act'], ' '.join(self.M.words(p).split())[:240]) for p in sorted(L, key=self.M.ts)]

    def phase(self, n):
        p, day = self.P[n - 1], lambda i: self.E[i]['ts'][5:16].replace('T', ' ')
        a, b = self.when(p)
        print(self.head(n))
        if p['found']:
            print('   %s: %s' % ('aim' if p['track'] == 'work' else 'cause named', p['found']))
        for i in p['off']:
            print('   set off, %s, %s: %s' % (day(i), i, self.E[i]['wanted']), *self.words(i, 2), sep='\n')
        for t in p['turns']:
            print('   turn, %s, %s: %s' % (day(t['episode']), t['episode'], t['what']), *self.words(t['episode'], 1), sep='\n')
        if p['closed']:
            print('   %s, %s, %s: %s' % (p['closed']['how'], day(p['closed']['episode']), p['closed']['episode'], self.E[p['closed']['episode']]['came']), *self.words(p['closed']['episode'], 2), sep='\n')
        ev = [e for e in events.stored() if a <= e['timestamp'] <= b]
        for k in ('launched', 'landed'):
            print('   %s meanwhile: %s' % (k, ', '.join(dict.fromkeys(e['of'] for e in ev if e['event'] == k)) or 'nothing'))
        print('   changed meanwhile: ' + (', '.join('%s %d' % x for x in collections.Counter(w for e in ev if e['event'] == 'changed' for w in e['of'].split(', ')).most_common(7)) or 'nothing'))
        inside, all_ = collections.Counter(), collections.Counter()
        for q in self.M.points.values():
            if q.get('topic') and self.M.who(q['id']) == 'curator' and (q['topic'][0] in events.WAY) == (p['track'] == 'way'):
                all_[tuple(q['topic'])] += 1
                inside[tuple(q['topic'])] += a <= self.M.ts(q) <= b
        share = sum(inside.values()) / max(1, sum(all_.values()))
        for t in sorted((t for t in inside if inside[t] >= 5), key=lambda t: -inside[t] * (inside[t] / all_[t] - share))[:6]:
            print('   much on: %s (%d of the %d points on it)' % (t[1], inside[t], all_[t]))

    def ties(self, i):
        """[(which way, what kind, the other episode)] over the marks and the lens across, without what a judge called wrong."""
        if not hasattr(self, 'T'):
            self.T = collections.defaultdict(collections.Counter)
            def tie(a, k, b, n):
                a, b = self.of.get(a), self.of.get(b)
                if a and b and a != b:
                    self.T[a][k, b] += n
                    self.T[b]['later one ' + k, a] += n
            for p in self.M.points.values():
                for k in TIES:
                    for t in p.get(k) or []:
                        tie(p['id'], TIES[k], t.get('id'), 1)
            for i_, rows in lens('across').items():
                for r in rows:
                    for q in r['points']:
                        for k in TIES:
                            for t in q.get(k) or []:
                                if t.get('judged') != 'wrong':
                                    tie('%s.%s' % (i_, q['n']), TIES[k], t['id'], 2 if t.get('judged') == 'right' else 1)
        return self.T[i]

    def episode(self, i):
        e = self.E[i]
        print(self.line(e))
        print('   under: ' + ('; '.join('%d %s' % (n, p['name']) for n, p in enumerate(self.P, 1) if any(x['id'] == i for x in self.under(p))) or 'no phase'))
        inside = {p['id'].split('.')[0] for p in e['points']}
        for p in e['points']:
            mine = self.M.who(p['id']) == 'curator'
            if mine or p['act'] in ('decide', 'retract', 'offer', 'answer') or 'executionPositive' in p['more']:
                said = ' '.join(self.M.words(p).split())
                print('   %s %s %-11s %s: %s' % (self.M.ts(p)[5:16].replace('T', ' '), p['id'], 'CURATOR' if mine else 'coordinator', '+'.join([p['act'], *p['more']]), '"%s"' % said[:400] if mine else (self.M.gloss(p) or said)[:200]))
        ev = [x for x in events.stored() if x['id'] in inside]
        for x in ev:
            print('   %s: %s %s %s' % (x['event'], x['of'], x.get('commit') or x.get('runId') or '', x.get('subject', '')[:100]))
        for name, show in (('agreements', lambda r: 'agreed: %s -> %s%s' % (r.get('agreed'), r.get('became'), ', at the step "%s": %s' % (r.get('step'), r.get('fell')) if r.get('became') == 'lost' else '')), ('mistakes', lambda r: 'mistake: %s: %s' % (r.get('kind'), r.get('what')))):
            for k, rows in lens(name).items():
                for r in rows:
                    if k in inside:
                        print('   %s %s' % (k, show(r)))
        n = sum(n for (k, b), n in self.ties(i).items())
        print('   tied to %d other episodes: map.py %s --chain' % (len({b for k, b in self.ties(i)}), i) if n else '   tied to no other episode')

    def chain(self, i, least=2, most=25):
        w = collections.Counter()
        how = collections.defaultdict(list)
        for (k, b), n in self.ties(i).items():
            w[b] += n
            how[b].append(k)
        L = sorted((b for b, n in w.most_common(most) if n >= least), key=lambda b: self.E[b]['ts'])
        for b in sorted(L + [i], key=lambda b: self.E[b]['ts']):
            print(('=> ' if b == i else '   ') + self.line(self.E[b]) + ('' if b == i else ' {%s}' % ', '.join(sorted(set(how[b])))))
        print('%d tied more loosely are left out' % (len(w) - len(L)) if len(w) > len(L) else '')

    def find(self, x):
        """The episode of an ID: its own, or the one in which the message has most points."""
        n = collections.Counter(self.of[p] for p in self.of if p.startswith(x) or self.of[p].startswith(x) and x in self.of[p])
        own = [e for e in self.E if e.startswith(x)]
        return own[0] if own and '.' in x else n.most_common(1)[0][0] if n else sys.exit('no episode holds ' + x)


def main(*a):
    if a and a[0] in ('-h', '--help'):
        return print(__doc__)
    m = Map()
    if not a:
        for n in range(1, len(m.P) + 1):
            print(m.head(n))
        print('read by ' + m.by)
    elif a[0].isdigit() and len(a[0]) < 5:
        if '--episodes' in a:
            for e in m.under(m.P[int(a[0]) - 1]):
                print(m.line(e))
        else:
            m.phase(int(a[0]))
    elif a[0] == '--find':
        lo, hi = (a[2], a[3]) if len(a) > 3 else ('', '9')
        for n, p in enumerate(m.P, 1):
            if re.search(a[1], json.dumps(p, ensure_ascii=False), re.I):
                print('phase', m.head(n))
        for e in m.L:
            if lo <= e['ts'][:len(lo)] and e['ts'][:len(hi)] <= hi and re.search(a[1], ' '.join([e['subject'], e['wanted'], e['came']]), re.I):
                print(m.line(e))
    elif a[0] == '--at':
        t = a[1] if a[1][:2] == '20' else next(x.ts for i, x in m.M.text.items() if i.startswith(a[1]))
        for n, p in enumerate(m.P, 1):
            lo, hi = m.when(p)
            if lo[:len(t)] <= t <= hi[:len(t)]:
                print('phase', m.head(n))
        for e in m.L:
            if e['ts'][:len(t)] <= t <= e['end'][:len(t)]:
                print(m.line(e))
    else:
        i = m.find(a[0])
        m.chain(i) if '--chain' in a else m.episode(i)


if __name__ == '__main__':
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    main(*sys.argv[1:])
