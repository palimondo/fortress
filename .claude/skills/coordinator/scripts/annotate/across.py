#!/usr/bin/env python3
"""across.py: ties the points of one matter over all parts of the conversation. A reader of the talk sees one part, and the pass "again"
sees one part too, so what was said in August and again in December is joined by its topic alone. This pass reads the points of one matter
in the order in which they were said, never the talk, and says which later point says an earlier one again, takes its place, shows that it
was not kept, or finishes it.

  across.py ARGS.json --with small=NAME middle=NAME large=NAME      which models these are; once, it is kept in OUT
  across.py ARGS.json --matters                   puts the narrow topics together into matters, OUT/matters.json; one session
  across.py ARGS.json --plan                      the matters with their points, and what the reading of each would cost
  across.py ARGS.json --read READING [MATTER...]  reads these matters, by the reading's settings; stores the ties as the lens NAME
  across.py ARGS.json --prompt READING MATTER     a question as the reader gets it, without a session
  across.py ARGS.json --state                     what each reading has cost
  across.py ARGS.json --show READING MATTER       what a matter came to: each thing once, with every time that it was said again, what took
                                                  its place, where it was not kept, what finished it

ARGS: {"out": the run's folder, outside the repository, "tag": the marks that are read, none for the lens of the workbench, "lanes": 6,
       "from": "2026-10-21T23:00", where nothing older is to be read,
       "matters": {NAME: {"topics": [narrow topics]}} in place of OUT/matters.json,
       "readings": {NAME: {"reader": "middle", "effort": "medium", "sees": "gloss" or "words" or "both", "own": points in one question or 0 for
       the whole matter, "all": true for the coordinator's bare statements too}}}

An answer's line: [number, "restates" or "replaces" or "unkept" or "done", [earlier numbers]]; ["S", [numbers]], what holds at the end; ["Z"].

The lens across-READING has a line for each point that was read, in the form of the marks: {"id", "restates": [points], "replaces": [points],
"to": [points]}. "to" holds two of the four: from finished work, the wish or promise of an earlier part that it finishes; from any other
point, what was settled in an earlier part and was not kept. The act of the point tells them apart, so there is no new field.
"""
import collections
import functools
import json
import math
import os
import re
import sys

import blocks as B
import instruction as I
import reader as R
from marker import cut, lines_any, names, wrapped
from marks import Marks, interim, telling
from sessions import Job, Sessions, spent       # noqa: E402  (reader.py has set the way to it)

W = B.W
TIES = ('restates', 'replaces', 'unkept', 'done')
ENOUGH = 5              # of the weight of a matter's own words, for a point whose topic is another

MATTERS = '''Below stand the topics of a long conversation between two people who revive a programming language, one a line: its number, the wide topic, the narrow one, how many points of the talk it holds, and what was said under it once or twice. ''' + I.WHO + '''

%s

Put topics together that belong to one matter. The test: could something that was asked, agreed or settled under the one topic be said again, changed, broken or carried out under the other, perhaps weeks later and in other words? Then they belong to one matter, whatever wide topic they stand under. For each matter another reader gets all its points in one list and looks for just that. So a topic that is missing from a matter is lost for it, and one that has nothing to do with it only costs a little.
- A topic may stand in two or three matters, and many do: a rule about workers' tests belongs to the tests, and to how workers are told.
- A matter is as wide as one question of the curator's: "what did we agree on about sending copies of the coordinator, and what became of it?" Not "the coordinator's work", and not one evening's talk.
- At most some %d points in one matter; one with more is two matters, which may share topics.
- Every topic stands in at least one matter.
Answer with one line for each matter and nothing else, a JSON list: [name of the matter in at most eight words, [numbers of its topics]], and ["Z"] as the last line.'''

ACROSS = '''Below stand points out of a long conversation between two people who revive a programming language: all that was said on one matter, in the order in which it was said, over weeks or months. ''' + I.WHO + ''' A line with "====" opens a new part of the talk. Between two parts the coordinator lost its memory and began again from notes. Each point has a number, who speaks, what they do with it, and %s

%s

What was said in one part has never been held against what was said in another. Do that now%s. Take the points one by one from the second part on, and look back over ALL earlier parts, the first as well as the last. Give a line where a point goes back to a point of an EARLIER part in one of these four ways. Ties within one part are known already; leave them out.
- "restates": the same speaker says the same thing again: the same question, wish, order, rule, complaint, idea or offer, in whatever words. A reminder says it again, and so do a question whether it is being done and a reproach that it wasn't. Test: had the earlier one been heard and followed for good, the speaker would not have had to say this. One that brings a further thing on the same matter is none.
- "replaces": the earlier point, of either speaker, no longer holds because of this one: another form, wording, number, rule, name or plan stands in its place now, or it is called off. A yes that puts a new wording in force replaces the old one too. Test: whoever went by the earlier one would now do it wrongly. Work that carries the earlier one out replaces nothing.
- "unkept": this point says or admits that what the earlier one had asked, promised, agreed or ruled was not kept, not done, forgotten or done otherwise, or that it had been settled and was treated as open again. Ask it of each complaint of the curator's and of each admission of the coordinator's. Tie it to the point that had settled it: the promise, the yes or the rule itself, the latest one before. Both can hold: a reproach of the curator's restates their own wish and shows a promise of the coordinator's unkept. Then give two lines.
- "done": this point says that what the earlier one had asked, promised or agreed is finished now, that very thing and the whole of it. That it is on the same subject proves nothing.
For "restates" and "replaces" take the latest earlier point that fits, and no second one unless it is another thing. Most points have no tie: coming back to a subject is none. But the curator comes back to the same wish more often than one expects, in other words each time, so look for the wish and not for the words.
Answer with one line for each find and nothing else, a JSON list: [number, "restates" or "replaces" or "unkept" or "done", [earlier numbers]].%s The last line is ["Z"].'''
STANDS = '''
Then one line ["S", [numbers]]: what holds on this matter after the last point. As few points as say it all, at most fifteen: the rules, decisions, names and forms that are in force, each by the point that says it last and best, and each wish of the curator's that is agreed and still not carried out. Leave out what was replaced, what is finished and needs nothing more, and what was only told.'''
SEES = {'gloss': 'one sentence that says it.', 'words': 'their words.', 'both': 'their words; behind "=" one sentence of a reader that says it.'}


def load(file):
    with open(file) as f:
        a = json.load(f)
    a.setdefault('tag', 'annotations')
    return a


def marked(a):
    """The marks, from the day on that ARGS names, if it does."""
    M = Marks(a['tag'])
    M.since = a.get('from', '')
    return M


def sessions(a, name, most=64000):
    S = Sessions('%s/%s' % (a['out'], name), a.get('lanes', 6), '%s/%s/claude.sh' % (os.path.abspath(a['out']), name))
    wrapped(S, most, 'You answer exactly in the form that is asked for.')
    return S


def bears(M, p, everything=False):
    """Whether a point can be said again, replaced, broken or finished, or do so. The coordinator's explanations cannot, nor its small steps
    between two calls."""
    if p.get('made') or p['act'] == 'none' or M.ts(p) < M.since:
        return False
    if everything or M.who(p['id']) == 'curator':
        return True
    if p['act'] in ('inform', 'answer', 'question'):
        return I.DONE in p['more'] or 'standing' in p['more'] or 'deferred' in p['more']
    return not (p['act'] == 'promise' and B.bare(p['id']) in interim())


def topics(M):
    """{(wide, narrow): [points]}"""
    T = collections.defaultdict(list)
    for p in M.points.values():
        if p.get('topic') and not p.get('made'):
            T[tuple(p['topic'])].append(p)
    return T


def matters(a, M):
    path = a['out'] + '/matters.json'
    if 'matters' in a:
        return a['matters']
    with open(path) as f:
        return json.load(f)


def make_matters(a, M):
    T = topics(M)
    L = sorted(T, key=lambda t: (t[0], -len(T[t])))
    most = a.get('points', 700)

    def said(t):
        some = [p for p in T[t] if M.who(p['id']) == 'curator'] or T[t]
        return ' / '.join(cut(M.gloss(some[k]), 90) for k in sorted({0, len(some) // 2}))
    text = MATTERS % ('\n'.join('%d. %s: %s (%d; %s)' % (n, *t, len(T[t]), said(t)) for n, t in enumerate(L, 1)), most)

    def check(answer):
        got, bad, seen = {}, [], set()
        for x in lines_any(answer):
            if x == ['Z']:
                continue
            if len(x) != 2 or not isinstance(x[1], list) or any(not R.number(n) or n > len(L) for n in x[1]):
                bad.append('no line of the form [name, [numbers]]: ' + json.dumps(x)[:90])
                continue
            got[str(x[0])] = sorted(set(got.get(str(x[0]), [])) | set(x[1]))
            seen |= set(x[1])
        missing = [n for n in range(1, len(L) + 1) if n not in seen]
        bad += ['in no matter: %s' % ', '.join(map(str, missing))] * bool(missing)
        return {k: {'topics': [L[n - 1][1] for n in v]} for k, v in got.items()}, bad + ['the last line ["Z"] is missing'] * ('"Z"' not in answer)
    S = sessions(a, 'matters', 48000)
    got = S.ask([Job('matters:all', (names(a)[a.get('matters-by', 'large')], a.get('matters-effort', 'low')), text, check)])[0]
    if got is None:
        sys.exit('no answer that holds; see ' + S.out)
    with open(a['out'] + '/matters.json', 'w') as f:
        json.dump(got, f, ensure_ascii=False, indent=1)
    print('%d topics in %d matters' % (len(L), len(got)))


def told_of(M, p):
    return telling('%s %s' % (M.gloss(p) or M.words(p), p.get('subject') or ''))


@functools.lru_cache(None)
def words_in(M, everything):
    """The points that count, each with its words, and in how many of them each word stands."""
    P = {p['id']: told_of(M, p) for p in M.points.values() if bears(M, p, everything)}
    return P, collections.Counter(w for x in P.values() for w in x)


def own_words(M, P, everything):
    """The words that stand in the points of a matter far more often than elsewhere, each with its weight."""
    said, often = words_in(M, everything)
    here, out = collections.Counter(w for p in P for w in said[p['id']]), {}
    for w, c in here.items():
        if c >= 4:
            more = (c / len(P)) / ((often[w] - c + .5) / max(1, len(said) - len(P)))
            if more > 8:
                out[w] = math.log(more) * min(1, c / 8)
    return out


def points_of(M, m, everything=False):
    """The points of a matter in order. First those of its topics. Then what stands elsewhere, since a message has one topic and speaks of
    several things: the points that hold enough of the words that are the matter's own, and those of the curator's and the coordinator's
    admissions that a tie joins to one that is in, as a bare "Yes" is."""
    want = set(m['topics'])
    P = [p for p in M.points.values() if (p.get('topic') or ['', ''])[1] in want and bears(M, p, everything)]
    if not P:
        return P
    have, own = {p['id'] for p in P}, own_words(M, P, everything)
    more = {i for i, x in words_in(M, everything)[0].items() if i not in have and sum(own.get(w, 0) for w in x) >= ENOUGH}
    for p in P:
        for q in [q for x in ('to', 'restates', 'replaces') for q in M.leads(p, x)] + [q for x, q in M.came[p['id']] if x != 'retracts']:
            if (M.who(q['id']) == 'curator' or q['act'] in ('retract', 'accept')) and bears(M, q, everything):
                more.add(q['id'])
    return [p for i, p in M.points.items() if i in have or i in more]


def line(M, n, p, sees):
    gloss, words = M.gloss(p), cut(M.words(p), 400 if sees == 'words' else 260)
    text = gloss if sees == 'gloss' and gloss else '"%s"' % words + (' = ' + gloss if sees == 'both' and gloss else '')
    return '%d. %s, %s: %s' % (n, M.who(p['id']), '+'.join([p['act'], *p['more']]), text)


def part(M, p):
    return M.text[B.bare(p['id'])].part


def listed(M, P, sees):
    out, last, first = [], None, None
    for n, p in enumerate(P, 1):
        if part(M, p) != last:
            last = part(M, p)
            out.append('==== %s' % M.ts(p)[:10])
        out.append(line(M, n, p, sees))
    return '\n'.join(out)


def questions(M, P, r):
    """[(the points of a question, the number of the first that is asked about)]: the whole matter, or pieces that each have all before them."""
    own = r.get('own') or len(P)
    return [(P[:k + own], k) for k in range(0, len(P), own)]


def asked(M, P, first, r, last):
    return ACROSS % (SEES[r['sees']], listed(M, P, r['sees']), ' for the points from number %d on' % (first + 1) if first else '', STANDS if last and r.get('stands', True) else '')


def checker(M, P, first, last):
    def check(text):
        got, bad, stands = [], [], []
        for x in lines_any(text):
            if x == ['Z']:
                continue
            if len(x) == 2 and x[0] == 'S' and isinstance(x[1], list):
                stands = [n for n in x[1] if R.number(n) and n <= len(P)]
                continue
            if len(x) == 3:
                x = [R.number(x[0]), x[1], [R.number(n) for n in (x[2] if isinstance(x[2], list) else [x[2]])]]
            if len(x) != 3 or x[1] not in TIES or not x[0] or not first < x[0] <= len(P):
                bad.append('no line of the form [number, one of %s, [earlier numbers]]: %s' % (', '.join(TIES), json.dumps(x)[:90]))
                continue
            for m in x[2]:
                if not m or m >= x[0]:
                    bad.append('%s: %s stands not before it' % (json.dumps(x)[:60], m))
                elif part(M, P[m - 1]) != part(M, P[x[0] - 1]) and (x[1] != 'restates' or M.who(P[m - 1]['id']) == M.who(P[x[0] - 1]['id'])):
                    got.append([P[x[0] - 1]['id'], x[1], P[m - 1]['id']])          # a tie within one part, or a repetition of the other's words, falls away without a word
        bad += ['the line ["S", [numbers]] is missing'] * (last and not stands) + ['the last line ["Z"] is missing'] * ('"Z"' not in text)
        return {'ties': got, 'stands': [P[n - 1]['id'] for n in stands]}, bad
    return check


def slug(name):
    return re.sub(r'\W+', '-', name.lower()).strip('-')[:60]


def read(a, M, name, only):
    r, A = a['readings'][name], matters(a, M)
    S, jobs, about = sessions(a, 'read-' + name), [], []
    for m in only or A:
        P = points_of(M, A[m], r.get('all'))
        if len({part(M, p) for p in P}) < 2:
            continue
        Q = questions(M, P, r)
        for k, (L, first) in enumerate(Q):
            last = k == len(Q) - 1
            jobs.append(Job('across:%s.%d' % (slug(m), k), (names(a).get(r['reader'], r['reader']), r['effort']), asked(M, L, first, r, last), checker(M, L, first, last and r.get('stands', True))))
            about.append(m)
    got, out = S.ask(jobs), {}
    for m, x in zip(about, got):
        o = out.setdefault(m, {'ties': [], 'stands': [], 'lost': 0})
        if x is None:
            o['lost'] += 1
        else:
            o['ties'] += x['ties']
            o['stands'] = x['stands'] or o['stands']
    path = '%s/ties-%s.json' % (a['out'], name)
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(out)
    with open(path, 'w') as f:
        json.dump(old, f, ensure_ascii=False, indent=0)
    for m, o in out.items():
        print('%s: %d ties, %s' % (m, len(o['ties']), dict(collections.Counter(t for _, t, _ in o['ties']))), '%d questions lost' % o['lost'] if o['lost'] else '')


def main(file, what, *more):
    a = load(file)
    if what == '--with':
        return names(a, more) and None
    if what == '--state':
        for n in sorted(os.listdir(a['out'])):
            if os.path.exists('%s/%s/log.tsv' % (a['out'], n)):
                print('--', n)
                spent('%s/%s' % (a['out'], n))
        return
    M = marked(a)
    if what == '--matters':
        make_matters(a, M)
    elif what == '--read':
        read(a, M, more[0], more[1:])
    elif what == '--prompt':
        r, P = a['readings'][more[0]], points_of(M, matters(a, M)[more[1]], a['readings'][more[0]].get('all'))
        L, first = questions(M, P, r)[-1]
        print(asked(M, L, first, r, True))
    elif what == '--plan':
        for m, x in matters(a, M).items():
            P = points_of(M, x)
            print('%5d points in %3d parts, %6d characters: %s' % (len(P), len({part(M, p) for p in P}), len(listed(M, P, 'gloss')), m))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
