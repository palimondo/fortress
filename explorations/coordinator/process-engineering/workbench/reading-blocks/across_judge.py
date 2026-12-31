#!/usr/bin/env python3
"""across_judge.py ARGS.json READING... [--matters NAME...]: how many of the ties of across.py are right. The large reader gets each tie that any of the readings made, once, with
the words of both points and no word on who made it, in an order that says nothing, and calls it right, half right or wrong. Prints the share for each reading
and each kind. The answers stay in OUT/judge/, the verdicts in OUT/verdicts.json; a second call asks only about new ties. After --matters stand
the matters that alone are judged; "rules" is the one for the ties of --rules. No new question is asked over the limit of ARGS."""
import collections
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
import across as X          # noqa: E402
import instruction as I     # noqa: E402
from marker import cut, lines_any, names        # noqa: E402
from sessions import Job    # noqa: E402

ASK = '''Below stand pairs of points out of a long conversation between two people who revive a programming language. ''' + I.WHO + ''' The two points of a pair were said in different parts of it, with days, weeks or months between them. Readers claim that the later one goes back to the earlier one in the way that is named. Say whether that is true.
- "restates": the same speaker says the same thing again: the same question, wish, order, rule, complaint, idea or offer, in other words, also as a reminder, a question whether it is being done, or a reproach that it wasn't. Wrong if it only stays on the subject, or brings another thing.
- "replaces": the earlier point no longer holds because of the later one; whoever went by the earlier one would now do it wrongly.
- "unkept": the later one says or admits that what the earlier one had asked, promised, agreed or ruled was not kept, not done, forgotten or done otherwise, or that it had been settled and was treated as open again.
- "done": the later one says that the very thing of the earlier one is finished, and the whole of it.

%s

Answer with one line for each number and nothing else, a JSON list: [number, "right" or "half" or "wrong"]. "half": it is a matter of view, or true for a part only. In doubt between right and half, half.'''


def main(file, *more):
    only, more = [], list(more)
    if '--matters' in more:
        only, more = more[more.index('--matters') + 1:], more[:more.index('--matters')]
    a = X.load(file)
    M, path = X.marked(a), a['out'] + '/verdicts.json'
    by = collections.defaultdict(set)
    for name in more:
        with open('%s/ties-%s.json' % (a['out'], name)) as f:
            for m, x in json.load(f).items():
                if not only or m in only:
                    for t in x['ties']:
                        by[tuple(t)].add(name)
    V = json.load(open(path)) if os.path.exists(path) else {}
    new = sorted(t for t in by if ' '.join(t) not in V)
    random.Random(7).shuffle(new)

    def show(n, t):
        p, kind, q = M.points[t[0]], t[1], M.points[t[2]]
        side = lambda x: '%s, %s, %s: "%s" (%s)' % (M.ts(x)[:16].replace('T', ' '), M.who(x['id']), '+'.join([x['act'], *x['more']]), cut(M.clear(x), 420), M.gloss(x))
        return '%d. later: %s\n   %s\n   earlier: %s' % (n, side(p), kind, side(q))

    def checker(some):
        def check(text):
            got = {x[0]: x[1] for x in lines_any(text) if len(x) == 2 and x[1] in ('right', 'half', 'wrong') and isinstance(x[0], int) and 0 < x[0] <= len(some)}
            return got, ['no line for ' + ', '.join(str(n) for n in range(1, len(some) + 1) if n not in got)] * (len(got) < len(some))
        return check
    groups = [new[k:k + 40] for k in range(0, len(new), 40)]
    S = X.sessions(a, 'judge')
    label = lambda g: 'judge:' + __import__('hashlib').sha1(json.dumps(g).encode()).hexdigest()[:10]
    jobs = [Job(label(g), (names(a)['large'], 'medium'), ASK % '\n'.join(show(n, t) for n, t in enumerate(g, 1)), checker(g)) for g in groups]
    for k, got in X.in_turns(a, S, jobs):
        V.update({' '.join(t): x[n] for g, x in zip(groups[k:], got) if x for n, t in enumerate(g, 1)})
        with open(path + '.tmp', 'w') as f:
            json.dump(V, f, indent=0)
        os.replace(path + '.tmp', path)
    for name in more:
        C = collections.defaultdict(collections.Counter)
        for t, who in by.items():
            if name in who and ' '.join(t) in V:
                C[t[1]][V[' '.join(t)]] += 1
                C['all'][V[' '.join(t)]] += 1
        print('%-5s' % name, '; '.join('%s %d right, %d half, %d wrong' % (k, C[k]['right'], C[k]['half'], C[k]['wrong']) for k in ('all', *X.TIES)))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 2 else print(__doc__)
