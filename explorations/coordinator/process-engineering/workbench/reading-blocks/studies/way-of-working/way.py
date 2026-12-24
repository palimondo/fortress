#!/usr/bin/env python3
"""way.py: cuts out of the marked conversation what the study of the curator's way of working needs, by script alone: whole matters, each from
its first word to its end.

  way.py --out DIR [--from TIME] [--to TIME] [--share 240000] [--most N]       DIR/way-01.md and so on, and way.json
                                              --most: at most so many characters, chosen by turns over the months; 0, the default, takes every
                                              matter that fits the question

A matter is one or more episodes that carry on one another (cuts.py, matters). Every message of the curator's in it stands whole, with the
passage of the coordinator's that set it off, the work since their last message, and in short what the coordinator answered. What fits the
question: matters of at least LEAST messages of theirs of which two or more hold a mark of designing or of troubleshooting. Whether a matter is
one of the two, no mark says yet, so the reader of a share says it first.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
import cuts as C                 # noqa: E402

W, bare, stamp, cut = C.W, C.bare, C.stamp, C.cut
LEAST = 4
DESIGN, FAULT = {'suggest', 'decide', 'standing', 'autoPositive'}, {'reject', 'negative', 'alloNegative'}
WHY = re.compile(r"\bwhy\b|\bhow come\b|\bwhat(?:'s| is| are| was| were|'re| did| has)?\b[^.?!]{0,40}\b(?:caus|reason|wrong|happen|prevent|mak(?:es|ing))|\bhow (?:did|can|could|do) (?:it|they|that|this|we|you)\b[^.?!]{0,30}\b(?:happen|drift|miss|end up|get there)|\bmotivation\b|\broot cause\b", re.I)

HEAD = open(os.path.dirname(os.path.abspath(__file__)) + '/head.txt').read()


class Matter:
    def __init__(self, T, eps, EP):
        self.T, self.eps, M = T, eps, T.M
        self.points = sorted((p for e in eps for p in EP[e]), key=lambda p: (T.ts(p), bare(p['id']), p['at']))
        self.his = list(dict.fromkeys(bare(p['id']) for p in self.points if T.his(p)))
        got = lambda f: {bare(p['id']) for p in self.points if T.his(p) and f(p)}
        marks = lambda p: {p['act'], *p['more']}
        self.design, self.fault = got(lambda p: marks(p) & DESIGN), got(lambda p: marks(p) & FAULT)
        self.why = got(lambda p: p['act'] == 'question' and bool(WHY.search(M.words(p)) or WHY.search(M.gloss(p))))
        self.fits = len(self.his) >= LEAST and len(self.design | self.fault | self.why) >= 2
        self.start, self.end = T.ts(self.points[0]), T.ts(self.points[-1])
        self.month = self.start[:7]
        weight = {e: len({bare(p['id']) for p in EP[e] if T.his(p)}) for e in eps}
        self.name = T.clean(' / '.join(dict.fromkeys(M.episodes[e]['subject'] for e in sorted(eps, key=lambda e: -weight[e])[:4] if e in M.episodes)))

    def text(self):
        """The matter in order of time."""
        T, M, out, last = self.T, self.T.M, [], None
        mine = {p['id'] for p in self.points}
        by = collections.OrderedDict()
        for p in self.points:
            by.setdefault(bare(p['id']), []).append(p)
        for i, L in by.items():
            t = M.text[i]
            if t.who == 'curator':
                every = M.by[i]
                work = T.between(last or t.ts, t.ts)
                out.append('\n**CURATOR %s** %s%s%s' % (stamp(t.ts), i, ', %s later' % C.ago(T.since(last, t.ts)) if last else '', '; between: ' + work if work else ''))
                last = t.ts
                places = [T.place(p, x, 420) for p in every for x in p.get('to', ())]
                places = [y for y in places if y and y[1] != 'curator' and y[3]]
                known = [y for y in places if y[1] != 'before']
                for y in list({y[3]: y for y in known or places}.values())[:3 if known else 1]:
                    out.append('set off by %s%s: %s' % (stamp(y[2]) + ' ' if y[2] else '', bare(y[0]) or 'words from before', y[3]))
                out.append(T.message(i, L, 6000, 3000))
                out.append('(%s)' % '; '.join(dict.fromkeys(C.label(p) for p in every)))
            else:
                keep = [p for p in L if p['act'] in ('retract', 'offer', 'question', 'decide', 'reject', 'suggest') or 'autoPositive' in p['more'] or any(T.his(q) and q['id'] in mine for q in M.leads(p))]
                keep = sorted(sorted(keep, key=lambda p: (p['act'] != 'retract', p['act'] == 'promise', p['at']))[:5], key=lambda p: p['at'])
                if keep:
                    out.append('coordinator %s %s: %s' % (stamp(t.ts)[6:], i, ' / '.join('%s: %s' % (C.SAY[p['act']] if C.I.DONE not in p['more'] else 'finished', cut(T.clean(M.gloss(p) or M.words(p)), 150)) for p in keep)))
        came = ['- %s %s: wanted: %s Came: %s' % (stamp(M.text[bare(e)].ts), *(T.clean(M.episodes[e][k]) for k in ('subject', 'wanted', 'came'))) for e in self.eps if e in M.episodes]
        return '\n'.join(out) + '\n\nWhat each stretch came to, in the marking model\'s words:\n' + '\n'.join(came)


def chosen(L, most):
    """The matters by turns: from each month the one that has most marks of designing, then the one with most faults and causes, as long as they fit."""
    if not most:
        return L
    lots = collections.defaultdict(list)
    for m in L:
        lots[m[0].month].append(m)
    out, size = [], 0
    for k in range(max(map(len, lots.values()))):
        for month in sorted(lots):
            left = [x for x in lots[month] if x not in out]
            worth = (lambda x: len(x[0].design) - len(x[0].fault) / 4) if k % 2 == 0 else (lambda x: len(x[0].fault) / 2 + 2 * len(x[0].why))
            x = max(left, key=worth, default=None)
            if x and size + len(x[1]) <= most:
                out.append(x)
                size += len(x[1])
    return out


def main(*argv):
    o = C.options(list(argv), out='', share='240000', most='0', to=None, **{'from': None})
    if not o['out']:
        sys.exit(__doc__)
    T = C.Talk(o['from'], o['to'])
    eps, EP, beside = T.matters()
    every = [m for m in (Matter(T, L, EP) for L in eps) if m.his]
    fit = [m for m in every if m.fits]
    L = sorted(chosen([(m, m.text()) for m in fit], int(o['most'])), key=lambda x: x[0].start)
    head = lambda n, m: '## %d. %s\n\n%s to %s. %d messages of the curator\'s: %d with a mark of designing, %d that find fault, %d that ask for a cause.' % (n, m.name, stamp(m.start), stamp(m.end), len(m.his), len(m.design), len(m.fault), len(m.why))
    number = {m.eps[0]: n for n, (m, _) in enumerate(L, 1)}

    def tied(m):
        near = sorted({number[x] for pair, k in beside.items() if m.eps[0] in pair and k >= 6 for x in pair if x != m.eps[0] and x in number})
        return ' Tied to matter%s %s.' % ('s' * (len(near) > 1), ', '.join(map(str, near))) if near else ''
    blocks = [(m.start, head(n, m) + tied(m) + '\n' + text, m) for n, (m, text) in enumerate(L, 1)]
    parts = C.shares(blocks, int(o['share']) - 6000)
    held = {i for m, _ in L for i in m.his}
    talk = {t.id for t in T.M.text.values() if t.who == 'curator' and T.inside(t.ts) and t.part in T.read}
    texts = [HEAD % dict(a=stamp(some[0][0]), z=stamp(max(b[2].end for b in some)), n=n, of=len(parts), matters=len(some), all=len(L), left=len(every) - len(L)) + '\n' + C.together(some) + '\n' for n, some in enumerate(parts, 1)]
    C.lay(o['out'], 'way', texts, dict(matters=len(L), fitting=len(fit), all=len(every), messages=len(held), of_messages=len(talk), shares=[dict(share=n, of=[some[0][0], max(b[2].end for b in some)], matters=[dict(n=number[b[2].eps[0]], name=b[2].name, start=b[2].start, end=b[2].end, episodes=b[2].eps, messages=b[2].his) for b in some]) for n, some in enumerate(parts, 1)]))


if __name__ == '__main__':
    main(*sys.argv[1:])
