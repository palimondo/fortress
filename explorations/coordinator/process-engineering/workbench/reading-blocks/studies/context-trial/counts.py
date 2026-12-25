#!/usr/bin/env python3
"""counts.py: the numbers of the trial.   counts.py OUT SET ARM[,ARM...]

A question counts as "same" if one of the judges' rounds says so and the others say at least "near", as "near" if they say near on average."""
import collections
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
from trial import Trial, auc, load, moves           # noqa: E402


def between(n, of):
    """n of of, with the range in which the true share lies in 95 of 100 cases (Wilson)."""
    if not of:
        return '-'
    p, z = n / of, 1.96
    m, d = p + z * z / (2 * of), z * math.sqrt(p * (1 - p) / of + z * z / (4 * of * of))
    return '%d of %d (%d; %d to %d)' % (n, of, round(100 * p), round(100 * (m - d) / (1 + z * z / of)), round(100 * (m + d) / (1 + z * z / of)))


def pairs(a, b):
    """McNemar's exact test on what two arms did at the same texts: only the first, only the second, p."""
    x, y = sum(u and not v for u, v in zip(a, b)), sum(v and not u for u, v in zip(a, b))
    n = x + y
    p = min(1, 2 * sum(math.comb(n, k) for k in range(min(x, y) + 1)) / 2 ** n) if n else 1
    return x, y, p


SAME, NEAR = 1.5, .75


def main(out='', which='test', arms='base,past,only'):
    if not out:
        sys.exit(__doc__)
    T = Trial(out)
    drawn, quiet, said = T.table(which, arms)
    by = {v['no']: v for v in moves()}
    best = lambda v: max((q['v'] or 0 for q in v['questions']), default=0)
    print('## The arms\n')
    for arm, got in said.items():
        D, Q = [got[t] for t in drawn if t in got], [got[t] for t in quiet if t in got]
        n = sum(len(v['questions']) for v in D + Q)
        print('- %s: speaks at texts that drew a move %s; same %s; same or near %s; speaks at quiet texts %s; %d questions, %d of them same, %d near; chance tells the two apart: %.2f' % (
            arm, between(sum(bool(v['questions']) for v in D), len(D)), between(sum(best(v) >= SAME for v in D), len(D)), between(sum(best(v) >= NEAR for v in D), len(D)), between(sum(bool(v['questions']) for v in Q), len(Q)), n,
            sum((q['v'] or 0) >= SAME for v in D for q in v['questions']), sum(NEAR <= (q['v'] or 0) < SAME for v in D for q in v['questions']), auc([v['chance'] for v in D], [v['chance'] for v in Q])))
    print('\n## Strong questions alone (strength 2 or 3)\n')
    for arm, got in said.items():
        D, Q = [got[t] for t in drawn if t in got], [got[t] for t in quiet if t in got]
        strong = lambda v: [q for q in v['questions'] if q['strength'] >= 2]
        print('- %s: at texts that drew a move %d of %d, same %d, same or near %d; at quiet ones %d of %d' % (arm, sum(bool(strong(v)) for v in D), len(D), sum(any((q['v'] or 0) >= SAME for q in strong(v)) for v in D), sum(any((q['v'] or 0) >= NEAR for q in strong(v)) for v in D), sum(bool(strong(v)) for v in Q), len(Q)))
    print('\n## Two arms at the same texts: only the first, only the second, p\n')
    names = list(said)
    for k, a in enumerate(names):
        for b in names[k + 1:]:
            A, B = said[a], said[b]
            d, q = [t for t in drawn if t in A and t in B], [t for t in quiet if t in A and t in B]
            f = lambda L, g: '%d, %d, p %.2f' % pairs([g(A[t]) for t in L], [g(B[t]) for t in L])
            print('- %s, %s (%d and %d texts): same %s; same or near %s; speaks where a move came %s; speaks at quiet %s' % (a, b, len(d), len(q), f(d, lambda v: best(v) >= SAME), f(d, lambda v: best(v) >= NEAR), f(d, lambda v: bool(v['questions'])), f(q, lambda v: bool(v['questions']))))
    print('\n## What the questions rest on\n')
    for arm, got in said.items():
        c = collections.defaultdict(collections.Counter)
        for t, v in got.items():
            for q in v['questions']:
                c[q['on']]['quiet' if t not in drawn else 'same' if (q['v'] or 0) >= SAME else 'near' if (q['v'] or 0) >= NEAR else 'other'] += 1
        for k, x in sorted(c.items(), key=lambda x: -sum(x[1].values())):
            print('- %s, %s: %d same, %d near, %d other, %d at quiet texts' % (arm, k, x['same'], x['near'], x['other'], x['quiet']))
    print('\n## By situation\n')
    names_of = {s['n']: s['name'] for s in load(os.environ.get('STUDY', '/tmp/claude-0/s/942566632896/scratchpad/studies/way') + '/situations.json')}
    for s in sorted(names_of):
        L = [t for t, nos in drawn.items() if any(s in (by[n]['situation'], by[n].get('second')) for n in nos)]
        print('- %d %s (%d): %s' % (s, names_of[s], len(L), '; '.join('%s speaks %d, same %d, near %d' % (arm, sum(bool(got[t]['questions']) for t in L if t in got), sum(best(got[t]) >= SAME for t in L if t in got), sum(NEAR <= best(got[t]) < SAME for t in L if t in got)) for arm, got in said.items())))
    rounds = [load(p) for p in ('%s/judged-%s-%s.json' % (T.out, which, n) for n in '12') if os.path.exists(p)]
    if len(rounds) == 2:
        L = [(rounds[0][a][t][n], rounds[1][a][t][n]) for a in rounds[0] for t in rounds[0][a] for n in rounds[0][a][t] if rounds[1].get(a, {}).get(t, {}).get(n)]
        print('\nThe two rounds of the judge say the same of %d of %d questions; "same" by the first %d, by the second %d, by both %d.' % (sum(a == b for a, b in L), len(L), sum(a == 'same' for a, _ in L), sum(b == 'same' for _, b in L), sum(a == b == 'same' for a, b in L)))
    for turn in '12':
        path = '%s/ground-%s-%s.json' % (T.out, which, turn)
        if os.path.exists(path):
            G = load(path)
            print('\n## Do the pieces hold what the curator asked about? round %s\n' % turn)
            for own in (True, False):
                texts, holds, touch = {x[0] for x in G if x[1] == own}, {x[0] for x in G if x[1] == own and x[3] == 'holds'}, {x[0] for x in G if x[1] == own and x[3] == 'touches'}
                print('- %s: some piece holds it at %s texts, or touches it at %d more' % ('its own pieces' if own else "another text's pieces", between(len(holds), len(texts)), len(touch - holds)))
                c = collections.defaultdict(collections.Counter)
                for t, o, kind, v, *_ in G:
                    if o == own:
                        c[kind][v] += 1
                print('  ' + '; '.join('%s holds %d, touches %d, of %d' % (k, x['holds'], x['touches'], sum(x.values())) for k, x in sorted(c.items(), key=lambda x: -x[1]['holds'])))
            for s in sorted(names_of):
                L = [t for t, nos in drawn.items() if any(s in (by[n]['situation'], by[n].get('second')) for n in nos)]
                hit = collections.Counter(x[2] for x in G if x[1] and x[3] == 'holds' and x[0] in L)
                print('- %d %s: held at %d of %d: %s' % (s, names_of[s], len({x[0] for x in G if x[1] and x[3] == 'holds' and x[0] in L}), len(L), ', '.join('%s %d' % x for x in hit.most_common()) or '-'))
        path = '%s/sound-%s-%s.json' % (T.out, which, turn)
        if os.path.exists(path):
            print('\n## Are the questions that rest on a piece right? round %s\n' % turn)
            c = collections.defaultdict(collections.Counter)
            kinds = collections.defaultdict(collections.Counter)
            for arm, t, n, v, *_ in load(path):
                if arm in said and t in said[arm]:
                    q = said[arm][t]['questions'][n]
                    c[arm, 'drew' if t in drawn else 'quiet'][v] += 1
                    kinds[arm, q['on']][v] += 1
                    if (q['v'] or 0) >= NEAR and t in drawn:
                        c[arm, 'same or near'][v] += 1
            for k, x in [*sorted(c.items()), *sorted(kinds.items())]:
                print('- %s, %s: right %d, half %d, wrong %d' % (*k, x['right'], x['half'], x['wrong']))


if __name__ == '__main__':
    main(*sys.argv[1:])
