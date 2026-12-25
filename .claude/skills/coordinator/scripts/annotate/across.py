#!/usr/bin/env python3
"""across.py: ties the points of one matter over all parts of the conversation. A reader of the talk sees one part, and the pass "again"
sees one part too, so what was said in August and again in December is joined by its topic alone. This pass reads the points of one matter
in the order in which they were said, never the talk, and says which later point says an earlier one again, takes its place, shows that it
was not kept, or finishes it.

  across.py ARGS.json --with small=NAME middle=NAME large=NAME      which models these are; once, it is kept in OUT
  across.py ARGS.json --matters                   puts the narrow topics together into matters, OUT/matters.json; one session. Later it puts
                                                  only the new topics to them
  across.py ARGS.json --plan                      the matters, first those that hold most of the curator's complaints and rules, with their
                                                  points, the price up to each, and how much of the complaints and rules they hold together
  across.py ARGS.json --read READING [MATTER...]  reads these matters, by the reading's settings; a number takes so many from the top of the
                                                  plan, "all" takes all. The ties go to OUT/ties-READING.json
  across.py ARGS.json --rules READING             after the matters: the complaints and admissions that no matter has tied to what they
                                                  break, held against all rules of the curator's, whatever matter they were given in. Once:
                                                  its ties stay when more matters are read, and a second time costs the whole price again
  across.py ARGS.json --prompt READING MATTER     a question as the reader gets it, without a session
  across.py ARGS.json --store READING DIR         the ties as the lens "across" in DIR, a folder like the workbench's, which holds the marks
  across.py ARGS.json --state                     what each reading has cost
  across.py ARGS.json --show READING MATTER       what a matter came to: what holds; each thing that the curator said again, with every time and
                                                  what had been agreed before it; what was not kept; what took the place of what
  across.py ARGS.json --show READING MATTER steps      the way of the matter in order of time, each group of things that ties join by itself
  across.py ARGS.json --show READING MATTER unchecked  what was agreed or promised, and nobody says that it came: a list to look up in git and the
                                                  record, not to be shown to anybody before

ARGS: {"out": the run's folder, outside the repository, "tag": the marks that are read, none for the lens of the workbench, "lanes": 6,
       "from": "2026-10-21T23:00", where nothing older is to be read, "to": where nothing newer is,
       "dollars": what 1,000 points cost, for the plan, "limit": the dollars at which no new session starts, over all steps of this folder,
       "points": how many a matter may hold,
       "matters": {NAME: {"topics": [narrow topics]} or {"joins": [matters]}} beside those of OUT/matters.json,
       "readings": {NAME: {"reader": "middle", "effort": "medium", "sees": "gloss" or "words" or "both", "own": points in one question or 0 for
       the whole matter, "all": true for the coordinator's bare statements too, "goes on": true, so that a matter that was read is
       asked about its new points alone}}}

An answer's line: [number, "restates" or "replaces" or "unkept" or "done", [earlier numbers]]; ["S", [numbers]], what holds at the end; ["O",
[numbers]], what was agreed and never came to be; ["Z"].

The lens across has a line for each message with a tie, in the form of the marks: {"id", "points": [{"n", "to": [ties], "restates": [ties],
"replaces": [ties]}]}, and a tie is {"id": the earlier point, "judged": "right" or "half" or "wrong", "by": "rules"}. "judged" stands there once
the ties were judged (OUT/verdicts.json, by across_judge.py), and "by" only where --rules made the tie and no matter. "to" holds two of the
four, and the act of the point tells which (finds_fault): a complaint or an admission leads to what was settled in an earlier part and was not
kept, any other point to the wish or the promise that it finishes. The lens stands apart from the marks, since marks.py takes a "to" for more than this pass can prove: there a complaint that leads to
a promise refuses it. across/matters.json has each matter with its topics, what holds, what never came by the talk ("unchecked"), and the last point that was read.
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
from marks import Marks, finds_fault, interim, telling
from sessions import Job, Sessions, spent       # noqa: E402  (reader.py has set the way to it)

W = B.W
TIES = ('restates', 'replaces', 'unkept', 'done')
ENOUGH = 5              # of the weight of a matter's own words, for a point whose topic is another

KNOWN = '''
These matters are there already, each with its topics. Put a topic under one or more of them wherever the test holds, with the name in the very same words, and make a new matter only where none fits. Give a line only for a matter that gets a topic from the list above.
%s
'''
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
Then two more lines, on the whole matter as it is after the last point:
- ["S", [numbers]]: what holds. As few points as say it all, at most fifteen: the rules, decisions, names and forms that are in force, each by the point that says it last and best. Leave out what was replaced, what is finished and needs nothing more, and what was only told.
- ["O", [numbers]]: what was agreed or promised and never came to be: no later point says that it was done, and nothing else took its place. At most ten, the weightiest first, each by the point that agreed to it or promised it. What is only a few hours old, or was wanted and never agreed, does not belong here.'''
RULES = '''Below stand two lists of points out of a long conversation between two people who revive a programming language. ''' + I.WHO + ''' A line with "====" gives the day on which a new part of the talk began. Between two parts the coordinator lost its memory and began again from notes.

The first list: what the curator had said that is to hold beyond one time, a rule, a requirement, a measure to judge by.

%s

The second list: where the curator found something wrong, or the coordinator admitted a mistake.

%s

Say for each point of the second list whether it shows that a rule of the first list was not kept, one said in an EARLIER part. The rule may have been said on quite another matter, for that is why nobody has noticed: a rule about how structures are designed is broken by one repair of one cache. Test: read the rule alone. Would somebody who had it before their eyes have done otherwise here? A rule that only speaks of the same thing is none, nor is one so wide that every fault breaks it, such as "work with care". Most points have none. Take the one rule that says it most plainly, two at most.
Answer with one line for each find and nothing else, a JSON list: [number of the point, [numbers of the rules]], and ["Z"] as the last line.'''
SEES = {'gloss': 'one sentence that says it.', 'words': 'their words.', 'both': 'their words; behind "=" one sentence of a reader that says it.'}


def paid(a):
    """What all steps of this run have cost so far, in dollars."""
    logs = [a['out'] + '/' + x + '/log.tsv' for x in os.listdir(a['out'])]
    return sum(float(line.rstrip('\n').split('\t')[10]) for x in logs if os.path.exists(x) for line in open(x))


def in_turns(a, S, jobs):
    """The answers to some jobs at a time, as many as two for each lane: what is there is kept, and no new ones start over the run's limit."""
    for k in range(0, len(jobs), 2 * S.lanes):
        if paid(a) >= a.get('limit', 10 ** 6) or S.lost >= 3 or S.stopped:
            print('stopped with %d of %d questions asked, at $%.2f; the limit is $%s. The same command goes on from here' % (k, len(jobs), paid(a), a.get('limit', 'none')))
            return
        yield k, S.ask(jobs[k:k + 2 * S.lanes])


def load(file):
    with open(file) as f:
        a = json.load(f)
    a.setdefault('tag', 'annotations')
    return a


def marked(a):
    """The marks, from the day on that ARGS names, and up to another, if it does."""
    M = Marks(a['tag'])
    M.since, M.to = a.get('from', ''), a.get('to', '9')
    return M


def sessions(a, name, most=64000):
    S = Sessions('%s/%s' % (a['out'], name), a.get('lanes', 6), '%s/%s/claude.sh' % (os.path.abspath(a['out']), name))
    wrapped(S, most, 'You answer exactly in the form that is asked for.')
    return S


def bears(M, p, everything=False):
    """Whether a point can be said again, replaced, broken or finished, or do so. The coordinator's explanations cannot, nor its small steps
    between two calls."""
    if p.get('made') or p['act'] == 'none' or not M.since <= M.ts(p) < M.to:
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
    """{name: {"topics": [narrow topics]}}: those that the large reader made, and those that ARGS names, by topics or by the matters that they join."""
    path, out = a['out'] + '/matters.json', {}
    if os.path.exists(path):
        with open(path) as f:
            out = json.load(f)
    for m, x in a.get('matters', {}).items():
        out[m] = {'topics': sorted({*x.get('topics', ()), *(t for k in x.get('joins', ()) for t in out[k]['topics'])})}
    return out


def make_matters(a, M):
    """Puts the topics that stand in no matter yet into matters. Those that are there keep their names and topics, so that what was read of them holds."""
    T, path = topics(M), a['out'] + '/matters.json'
    old = json.load(open(path)) if os.path.exists(path) else {}
    there = {t for x in old.values() for t in x['topics']}
    L = sorted((t for t in T if t[1] not in there), key=lambda t: (t[0], -len(T[t])))
    if not L:
        return print('every topic stands in a matter')
    most = a.get('points', 700)

    def said(t):
        some = [p for p in T[t] if M.who(p['id']) == 'curator'] or T[t]
        return ' / '.join(cut(M.gloss(some[k]), 90) for k in sorted({0, len(some) // 2}))
    text = MATTERS % ('\n'.join('%d. %s: %s (%d; %s)' % (n, *t, len(T[t]), said(t)) for n, t in enumerate(L, 1)), most) + (KNOWN % '\n'.join('%s: %s' % (m, '; '.join(x['topics'])) for m, x in old.items()) if old else '')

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
    fresh = [m for m in got if m not in old]
    for m, x in got.items():
        old[m] = {'topics': old.get(m, {'topics': []})['topics'] + x['topics']}
    with open(path, 'w') as f:
        json.dump(old, f, ensure_ascii=False, indent=1)
    print('%d topics put into matters, %d matters are new, %d there are in all' % (len(L), len(fresh), len(old)))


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


def in_order(a, M):
    """[(matter, its points, the share of all faults and rules that it and those before it hold)]. First come those that add the most for their
    length: the curator's complaints and rules, and the coordinator's admissions. So a reading can stop where the rest adds little."""
    left = {m: points_of(M, x) for m, x in matters(a, M).items()}
    weighs = {p['id'] for L in left.values() for p in L if p['act'] in ('reject', 'retract') or M.who(p['id']) == 'curator' and {'negative', 'alloNegative', 'standing'} & set(p['more'])}
    out, got = [], set()
    while left:
        m = max(left, key=lambda m: len({p['id'] for p in left[m]} & weighs - got) / (20 + len(left[m]) ** .7))
        got |= {p['id'] for p in left[m]} & weighs
        out.append((m, left.pop(m), len(got) / max(1, len(weighs))))
    return out


def line(M, n, p, sees):
    gloss, words = M.gloss(p), cut(M.words(p), 400 if sees == 'words' else 260)
    text = gloss if sees == 'gloss' and gloss else '"%s"' % words + (' = ' + gloss if sees == 'both' and gloss else '')
    return '%d. %s, %s: %s' % (n, M.who(p['id']), '+'.join([p['act'], *p['more']]), text)


def part(M, p):
    return M.text[B.bare(p['id'])].part


def listed(M, P, sees, before=0):
    out, last = [], None
    for n, p in enumerate(P, before + 1):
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
        got, bad, ends = [], [], {}
        for x in lines_any(text):
            if x == ['Z']:
                continue
            if len(x) == 2 and x[0] in ('S', 'O') and isinstance(x[1], list):
                ends[x[0]] = [P[n - 1]['id'] for n in map(R.number, x[1]) if n and n <= len(P)]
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
        bad += ['the line ["%s", [numbers]] is missing' % x for x in ('S', 'O') if last and x not in ends] + ['the last line ["Z"] is missing'] * ('"Z"' not in text)
        return {'ties': got, 'stands': ends.get('S', []), 'open': ends.get('O', [])}, bad
    return check


def slug(name):
    return re.sub(r'\W+', '-', name.lower()).strip('-')[:60]


def read(a, M, name, only):
    r, A = a['readings'][name], matters(a, M)
    if len(only) == 1 and (only[0] == 'all' or R.number(only[0])):
        only = [m for m, _, _ in in_order(a, M)][:R.number(only[0])]
    if len({slug(m) for m in only}) < len(only):
        sys.exit('two matters have the same first words, and their answers would take each other\'s place')
    S, jobs, about, path = sessions(a, 'read-' + name), [], [], '%s/ties-%s.json' % (a['out'], name)
    old = json.load(open(path)) if os.path.exists(path) else {}
    for m in only:
        P = points_of(M, A[m], r.get('all'))
        if len({part(M, p) for p in P}) < 2:
            continue
        Q, was = questions(M, P, r), old.get(m, {}) if r.get('goes on') else {}
        if was.get('until') in M.points:            # only the points since then are asked about; all before them stand there to look back on
            first = sum(M.ts(p) <= M.ts(M.points[was['until']]) for p in P)
            if first == len(P):
                continue
            Q = [(P, first)]
        for k, (L, first) in enumerate(Q):
            last = k == len(Q) - 1
            jobs.append(Job('across:%s.%d' % (slug(m), k), (names(a).get(r['reader'], r['reader']), r['effort']), asked(M, L, first, r, last), checker(M, L, first, last and r.get('stands', True))))
            about.append((m, P[-1]['id'], was))
    out, still = {}, collections.Counter(m for m, _, _ in about)
    for n, got in in_turns(a, S, jobs):
        for (m, until, was), x in zip(about[n:], got):
            o = out.setdefault(m, {'ties': list(was.get('ties', ())), 'stands': [], 'open': [], 'lost': 0, 'until': until})
            still[m] -= 1
            if x is None:
                o['lost'] += 1
            else:
                o['ties'] += x['ties']
                o.update({k: x[k] or o[k] for k in ('stands', 'open')})
        old.update({m: o for m, o in out.items() if not o['lost'] and not still[m]})
        with open(path + '.tmp', 'w') as f:
            json.dump(old, f, ensure_ascii=False, indent=0)
        os.replace(path + '.tmp', path)
    for m, o in out.items():
        print('%s: %d ties, %s' % (m, len(o['ties']), dict(collections.Counter(t for _, t, _ in o['ties']))), '%d questions lost' % o['lost'] if o['lost'] else '')


def rules(a, M, name, only=None):
    """What a matter can't show, since the rule was given in another one: the complaints and admissions that no matter has tied to anything are
    held against all rules of the curator's. The ties stand under a matter of their own, "rules"."""
    r, path = a['readings'][name], '%s/ties-%s.json' % (a['out'], name)
    old = json.load(open(path)) if os.path.exists(path) else {}
    tied = {p for m, x in old.items() if m != 'rules' for p, t, _ in x['ties'] if t == 'unkept'}
    P = [p for p in M.points.values() if bears(M, p)]
    said = [p for p in P if M.who(p['id']) == 'curator' and 'standing' in p['more']]
    asks = [p for p in P if finds_fault(M, p) and (p['act'] != 'question' or 'negative' in p['more']) and (p['act'] != 'request' or 'negative' in p['more']) and (p['id'] in only if only else p['id'] not in tied)]
    S, jobs = sessions(a, 'rules-' + name), []

    def checker(R_, L):
        def check(text):
            got, bad = [], []
            for x in lines_any(text):
                if x == ['Z']:
                    continue
                n, to = (R.number(x[0]), [R.number(m) for m in (x[1] if isinstance(x[1], list) else [x[1]])]) if len(x) == 2 else (None, [])
                if not n or not len(R_) < n <= len(R_) + len(L) or any(not m or m > len(R_) for m in to):
                    bad.append('no line of the form [number of a point of the second list, [numbers of the first]]: ' + json.dumps(x)[:90])
                    continue
                p = L[n - len(R_) - 1]
                got += [[p['id'], 'unkept', R_[m - 1]['id']] for m in to if part(M, R_[m - 1]) < part(M, p) and B.bare(R_[m - 1]['id']) != B.bare(p['id'])]
            return got, bad + ['the last line ["Z"] is missing'] * ('"Z"' not in text)
        return check
    for k in range(0, len(asks), 150):
        L = asks[k:k + 150]
        R_ = [p for p in said if part(M, p) < part(M, L[-1])]
        if R_:
            jobs.append(Job('rules:%d' % (k // 150), (names(a).get(r['reader'], r['reader']), r['effort']), RULES % (listed(M, R_, r['sees']), listed(M, L, r['sees'], len(R_))), checker(R_, L)))
    got = [x for _, some in in_turns(a, S, jobs) for x in some]
    ties = [t for x in got if x for t in x]
    old['rules'] = {'ties': ties, 'stands': [], 'open': [], 'lost': len(jobs) - sum(x is not None for x in got)}
    with open(path, 'w') as f:
        json.dump(old, f, ensure_ascii=False, indent=0)
    print('%d complaints and admissions held against %d rules: %d ties, %d questions lost' % (len(asks), len(said), len(ties), old['rules']['lost']))


# ---- what comes out ----

def verdicts(a):
    """{(point, kind, earlier point): "right", "half" or "wrong"}, as far as across_judge.py has judged the ties."""
    path = a['out'] + '/verdicts.json'
    if not os.path.exists(path):
        return {}
    with open(path) as f:
        return {tuple(k.split()): v for k, v in json.load(f).items()}


class Matter:
    """The ties of a matter, ready to be asked. A thing that was said again is one thing with all its times."""

    def __init__(self, a, M, name, m):
        with open('%s/ties-%s.json' % (a['out'], name)) as f:
            x = json.load(f)[m]
        self.M, self.name, self.P, self.stands, self.open = M, m, points_of(M, matters(a, M)[m], a['readings'][name].get('all')), *([i for i in x.get(k, ()) if i in M.points] for k in ('stands', 'open'))
        V, up = verdicts(a), {}
        self.ties = [(p, t, q) for p, t, q in x['ties'] if p in M.points and q in M.points and V.get((p, t, q)) != 'wrong']

        def top(i):
            while up.setdefault(i, i) != i:
                i = up[i]
            return i
        inside = {p['id'] for p in self.P}
        for p in self.P:
            for q in M.leads(p, 'restates'):
                if q['id'] in inside:
                    up[top(p['id'])] = top(q['id'])
        for p, t, q in self.ties:
            if t == 'restates':
                up[top(p)] = top(q)
        self.top, self.chain = top, collections.defaultdict(list)
        for p in self.P:
            self.chain[top(p['id'])].append(p)
        self.of = collections.defaultdict(list)
        for p, t, q in self.ties:
            self.of[p, t].append(M.points[q])
        for p in self.P:                    # what the reading of one part had found
            for q in M.leads(p, 'replaces'):
                self.of[p['id'], 'replaces'].append(q)

    def times(self, p):
        """The messages in which a thing was said, in order, each by its first point."""
        out = {}
        for q in self.chain[self.top(p['id'])]:
            out.setdefault(B.bare(q['id']), q)
        return list(out.values())

    def told(self, p, n=0):
        said = self.M.gloss(p) or self.M.words(p)
        return '%s, %s: %s' % (self.stamp(p), self.M.who(p['id']), cut(said, n) if n else said)

    def stamp(self, p):
        d = self.M.ts(p)
        return '%d %s %s `%s`' % (int(d[8:10]), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(d[5:7]) - 1], d[11:16], p['id'])

    def agreed(self, p, before):
        """What had been agreed on a thing before the curator said it once more: what this point, or the coordinator's reply to it, shows as not kept;
        else what the coordinator had taken on when it was said the time before."""
        near = [q for x in [p] + [r for _, r in self.M.came[p['id']] if self.M.who(r['id']) == 'coordinator'] for q in self.of[x['id'], 'unkept']]
        if near:
            return max(near, key=self.M.ts)
        took = [r for x, r in self.M.came[before['id']] if x == 'to' and self.M.who(r['id']) == 'coordinator' and (r['act'] in ('promise', 'accept', 'decide') or I.DONE in r['more'])]
        return max(took, key=self.M.ts) if took else None

    def again(self):
        """[(the times that the curator said a thing)], the most frequent first, where they lie in more than one part."""
        out = []
        for i, L in self.chain.items():
            T = self.times(L[0])
            if self.M.who(L[0]['id']) == 'curator' and len({part(self.M, p) for p in T}) > 1:
                out.append(T)
        return sorted(out, key=lambda T: (-len(T), self.M.ts(T[0])))

    def unkept(self):
        """{an agreement: the points that show it as not kept}"""
        out = collections.OrderedDict()
        for p, t, q in sorted(self.ties, key=lambda x: self.M.ts(self.M.points[x[0]])):
            if t == 'unkept':
                out.setdefault(q, []).append(self.M.points[p])
        return out


    def steps(self):
        """[(point, what is to be said of it)], in order of time: every point that a tie joins to another part, that holds, or that never came."""
        when = lambda p: self.stamp(p).partition(' `')[0]
        failed, gone = self.unkept(), collections.defaultdict(list)
        for (p, t), L in self.of.items():
            for q in L if t == 'replaces' else ():
                gone[q['id']].append(self.M.points[p])
        out = []
        for p in self.P:
            i, T, says = p['id'], self.times(p), []
            if len({part(self.M, q) for q in T}) > 1 and p in T:
                says.append('first said, and %s after it' % ('once' if len(T) == 2 else '%d times' % (len(T) - 1)) if p is T[0] else 'again, %d of %d' % (T.index(p) + 1, len(T)))
            says += ['not kept: ' + self.stamp(q) for q in self.of[i, 'unkept']]
            says += ['in place of ' + self.stamp(q) for q in self.of[i, 'replaces']]
            says += ['finishes ' + self.stamp(q) for q in self.of[i, 'done']]
            if i in failed:
                L = [when(q) for q in failed[i]]
                says.append('shown as not kept %s' % ('on ' + L[0] if len(L) == 1 else '%d times, from %s to %s' % (len(L), L[0], L[-1])))
            if gone[i]:
                says.append('held until ' + when(min(gone[i], key=self.M.ts)))
            says += ['**holds**'] * (i in self.stands)
            if says:
                out.append((p, '; '.join(says)))
        return out

    def threads(self):
        """The steps in groups that no tie joins, the largest first; those that stand alone come last, together. A matter mostly holds two or
        three things that have little to do with each other."""
        up = {}

        def top(i):
            while up.setdefault(i, i) != i:
                i = up[i]
            return i
        L = self.steps()
        for p, _ in L:
            up[top(p['id'])] = top(self.top(p['id']))
            for t in ('unkept', 'replaces', 'done'):
                for q in self.of[p['id'], t]:
                    up[top(p['id'])] = top(q['id'])
        by = collections.defaultdict(list)
        for x in L:
            by[top(x[0]['id'])].append(x)
        some = sorted((G for G in by.values() if len(G) > 2), key=lambda G: -len(G))
        few = sorted((x for G in by.values() if len(G) < 3 for x in G), key=lambda x: self.M.ts(x[0]))
        return some, few


UNCHECKED = '''NOT FOR ANYBODY'S EYES AS IT STANDS. On "%s", these were agreed or promised, and no later point of the matter says that they came.
The talk seldom says it: of 14 such lines, 6 had come after all. Look each one up in git and the record, and show only what you found.'''


def show(a, M, name, m, how=''):
    """how: "" for what holds, what was said again, what was not kept and what took the place of what; "steps" for the way of the matter in order
    of time; "unchecked" for what was agreed and never came by the talk, which nobody may be shown before it has been looked up."""
    X = Matter(a, M, name, m)
    P, out = X.P, []
    if how == 'unchecked':
        return print('\n'.join([UNCHECKED % m, ''] + ['- ' + X.told(M.points[i]) for i in X.open]))
    out += ['## %s' % m, '', '%d points of %d parts, from %s to %s.' % (len(P), len({part(M, p) for p in P}), X.stamp(P[0]), X.stamp(P[-1]))]
    if how == 'steps':
        some, few = X.threads()
        for G in some + [few] * bool(few):
            out += ['', '### ' + ('What stands by itself' if G is few else '%d steps: %s' % (len(G), M.gloss(G[0][0]).rstrip('.'))), '']
            for p, says in G:
                out.append('- %s, %s: %s *(%s)*' % (X.stamp(p), M.who(p['id']), M.gloss(p) or cut(M.words(p), 160), says))
        return print('\n'.join(out))
    out += ['', '### What holds', '']
    for i in sorted(X.stands, key=lambda i: M.ts(M.points[i])):
        out.append('- ' + X.told(M.points[i]))
        out += ['  - in place of ' + X.told(q) for q in X.of[i, 'replaces']]
    out += ['', '### What the curator said again', '']
    for T in X.again():
        out.append('- **%d times from %s to %s:** %s' % (len(T), X.stamp(T[0]).split(' `')[0], X.stamp(T[-1]).split(' `')[0], M.gloss(T[0])))
        for before, p in zip(T, T[1:]):
            q = X.agreed(p, before)
            out.append('  - ' + X.told(p) + (' *Agreed before it:* ' + X.told(q) if q else ''))
    out += ['', '### What was agreed and not kept', '']
    for q, L in X.unkept().items():
        out.append('- ' + X.told(M.points[q]))
        out += ['  - shown at ' + X.told(p) for p in L]
    out += ['', '### What took the place of something', '']
    for p in P:
        out += ['- %s\n  - before: %s' % (X.told(p), X.told(q)) for q in X.of[p['id'], 'replaces']]
    print('\n'.join(out))


def store(a, M, name, base):
    """The ties of a reading as a lens beside the marks, a line for each message as they have it, and the matters with what holds and what never
    came. A tie that was found in two matters stands once, and as the matter's where --rules found it too. One whose kind the act of its point doesn't show falls away, since a script would
    take it for the other: 27 of 558 in the trial."""
    with open('%s/ties-%s.json' % (a['out'], name)) as f:
        R = json.load(f)
    lost, V, by = 0, verdicts(a), collections.defaultdict(lambda: collections.defaultdict(lambda: collections.defaultdict(dict)))
    for m, x in sorted(R.items(), key=lambda x: x[0] == 'rules'):
        for p, t, q in x['ties']:
            if t in ('unkept', 'done') and finds_fault(M, M.points[p]) != (t == 'unkept'):
                lost += 1
                continue
            by[B.bare(p)][int(p.partition('.')[2])][{'unkept': 'to', 'done': 'to'}.get(t, t)].setdefault(q, dict(id=q, **{'judged': V[p, t, q]} if (p, t, q) in V else {}, **{'by': 'rules'} if m == 'rules' else {}))
    parts, r = collections.defaultdict(list), a['readings'][name]
    for i in sorted(by, key=lambda i: M.text[i].ts):
        parts[M.text[i].part].append({'id': i, 'points': [dict(n=n, **{t: sorted(by[i][n][t].values(), key=lambda x: M.ts(M.points[x['id']])) for t in ('to', 'restates', 'replaces') if t in by[i][n]}) for n in sorted(by[i])]})
    for x in os.listdir(base + '/across') if os.path.exists(base + '/across') else ():        # the lens is made whole each time
        if x.endswith('.jsonl') and x[:-6] not in {W.everything()[0][k].name for k in parts}:
            os.remove(base + '/across/' + x)
    for k, L in parts.items():
        B.store('across', W.everything()[0][k], L, 'the %s reader at %s, %s' % (r['reader'], r['effort'], B.commit_of('across.py')), ('annotations', 'glosses'), base)
    A = matters(a, M)
    with open(base + '/across/matters.json', 'w') as f:
        json.dump({m: dict(A[m], holds=x['stands'], unchecked=x.get('open', []), until=points_of(M, A[m], r.get('all'))[-1]['id']) for m, x in R.items() if m in A}, f, ensure_ascii=False, indent=1)
    print('%d messages of %d parts, %d matters; %d ties left out, since their act does not show what they are' % (len(by), len(parts), len(R), lost))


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
    elif what == '--show':
        show(a, M, *more[:3])
    elif what == '--rules':
        rules(a, M, more[0], set(more[1:]))
    elif what == '--store':
        store(a, M, *more[:2])
    elif what == '--prompt':
        r, P = a['readings'][more[0]], points_of(M, matters(a, M)[more[1]], a['readings'][more[0]].get('all'))
        L, first = questions(M, P, r)[-1]
        print(asked(M, L, first, r, True))
    elif what == '--plan':
        n = 0
        for k, (m, P, share) in enumerate(in_order(a, M), 1):
            n += len(P)
            print('%3d  %4d points in %3d parts, so far %6d points and $%.1f, %3d of 100 faults and rules: %s' % (k, len(P), len({part(M, p) for p in P}), n, n * a.get('dollars', .36) / 1000, 100 * share, m))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
