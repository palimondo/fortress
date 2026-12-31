#!/usr/bin/env python3
"""score_across.py ARGS.json KEY READING... [--matters NAME...] [--more]
score_across.py ARGS.json cases READING...     the cases of across-cases.json: for each, whether a point of the messages that show it is tied
to the agreement, or to another point as not kept, or in no way

Holds the ties of across.py against across-keys.json, message by message. KEY is clones or numerals. A thing said again counts as found if a chain of "restates" leads from the message to an earlier one of the same line of the key,
in another part. What was replaced or not kept counts if a tie of that kind leads from one of the newer messages to one of the older ones, or to
a point that a chain joins with it; in brackets, if the newer message has such a tie at all, since the key names only some of the places
where a thing was agreed. --more prints what was missed. How right the ties are, the key can't say: across_judge.py asks that."""
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE + '/../../../../../.claude/skills/coordinator/scripts/annotate')
import across as X          # noqa: E402
import blocks as B          # noqa: E402


def chains(M, ties):
    """{message: its chain}, by "restates" of the ties and of the marks within a part."""
    up = {}

    def top(i):
        while up.setdefault(i, i) != i:
            i = up[i]
        return i
    for p in M.points.values():
        for q in M.leads(p, 'restates'):
            up[top(p['id'])] = top(q['id'])
    for a, t, b in ties:
        if t == 'restates':
            up[top(a)] = top(b)
    return top


def cases(a, M, names):
    with open(HERE + '/across-cases.json') as f:
        K = json.load(f)['cases']
    for name in names:
        with open('%s/ties-%s.json' % (a['out'], name)) as f:
            ties = [t for x in json.load(f).values() for t in x['ties']]
        top, sums = chains(M, ties), collections.Counter()
        for c in K:
            shown, agreed = {p['id'] for i in c['shown'] for p in M.by.get(i, ())}, {p['id'] for i in c['agreed'] for p in M.by.get(i, ())}
            chain = {top(i) for i in agreed}
            to = lambda q: q in agreed or top(q) in chain
            mine = [t for t in ties if t[0] in shown]
            found = 'tied to the agreement as not kept' if any(t[1] == 'unkept' and to(t[2]) for t in mine) else 'tied to the agreement, as ' + next(t[1] for t in mine if to(t[2])) if any(to(t[2]) for t in mine) else 'not kept, of another point' if any(t[1] == 'unkept' for t in mine) else 'no'
            sums[found.partition(', as')[0]] += 1
            print('  %-60s %s' % (c['case'], found + ''.join('\n        %s: %s' % (M.ts(M.points[t[2]])[5:16], M.gloss(M.points[t[2]])) for t in mine if t[1] == 'unkept' and found.startswith('not kept'))))
        print(name, dict(sums))


def main(file, key, *more):
    full, only = '--more' in more, []
    more = [x for x in more if x != '--more']
    if '--matters' in more:
        only, more = more[more.index('--matters') + 1:], more[:more.index('--matters')]
    a = X.load(file)
    M = X.marked(a)
    if key == 'cases':
        return cases(a, M, more)
    with open(HERE + '/across-keys.json') as f:
        K = json.load(f)[key]
    part = lambda i: M.text[i].part
    points = lambda ids: [p['id'] for i in ids for p in M.by.get(i, ())]
    for name in more:
        with open('%s/ties-%s.json' % (a['out'], name)) as f:
            R = {m: x for m, x in json.load(f).items() if not only or m in only}
        ties, stands = [t for x in R.values() for t in x['ties']], {i for x in R.values() for i in x['stands']}
        top, hit, said = chains(M, ties), collections.Counter(), []
        of = lambda ids: {top(i) for i in points(ids)}
        for g in K['again']:
            at = [i for i in g['at'] if M.by.get(i)]
            for n, i in enumerate(at):
                before = [j for j in at[:n] if part(j) != part(i)]
                if before:
                    ok = bool(of([i]) & of(before))
                    hit['again', ok] += 1
                    said += ['   not said again: %s of %s' % (i, g['says'][:60])] * (not ok)
        for kind, tie, new, old in (('replaces', 'replaces', 'new', 'old'), ('broken', 'unkept', 'shown', 'agreed')):
            for x in K[kind]:
                if points(x[new]) and points(x[old]):
                    N, O, chain = set(points(x[new])), set(points(x[old])), of(x[old])
                    ok = any(t == tie and p in N and (q in O or top(q) in chain) for p, t, q in ties)
                    near = any(p in N and t == tie for p, t, q in ties)
                    hit[kind, ok] += 1
                    hit[kind + ' at all', ok or near] += 1
                    said += ['   not %s: %s%s' % (kind, x['what'], ' (but such a tie leads elsewhere)' if near else '')] * (not ok)
        for x in K['stands']:
            ok = bool(stands & set(points(x['at'])))
            hit['stands', ok] += 1
            said += ['   not in what stands: ' + x['what']] * (not ok)
        kinds = collections.Counter(t for _, t, _ in ties)
        print('%-6s %s: said again %d of %d, replaced %d (%d) of %d, not kept %d (%d) of %d, stands %d of %d; %d ties: %s; %d points in "stands"' % (
            name, key, *[n for k in ('again', 'replaces', 'broken', 'stands') for n in ([hit[k, True]] + [hit[k + ' at all', True]] * (k in ('replaces', 'broken')) + [hit[k, True] + hit[k, False]])], len(ties), ', '.join('%s %d' % x for x in kinds.most_common()), len(stands)))
        if full:
            print('\n'.join(said))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 3 else print(__doc__)
