#!/usr/bin/env python3
"""old_talk.py: two readings of one stretch each of August, October and November, held against each other and against the curator's
points as counted by hand before either reading was opened. For OLD-TALK.md.

  old_talk.py old-talk.json                  the numbers for each stretch
  old_talk.py old-talk.json --lost           the counted points that a reading has not, or not with a line of their own
  old_talk.py old-talk.json --apart          the common points to which the two gave another act
  old_talk.py old-talk.json --of 1cut 2      the same for other readings than those of the settings; 1cut is 1 after the step "cut"

The count lies in the file that ARGS names as "counted": {stretch: [[line, "must" or "may", act, words], ...]}. "must" is a point that has to
have a line; "may" is one that a reader can take into its neighbour or give a line, so it counts neither for nor against.
"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../../../../.claude/skills/coordinator/scripts/annotate')
import blocks as B                                          # noqa: E402
import marks as Q
import pilot as P
import reader as R


def counted(a, what):
    """(the share, its counted points)."""
    share, out = R.Share(what), []
    with open(B.HERE + '/' + a['counted']) as f:
        for n, (line, must, act, words) in enumerate(json.load(f)[what], 1):
            r = share.rows[line - 1]
            at = R.found_in(share, r, words) or sys.exit('these words do not stand in line %d: %s' % (line, words))
            out.append(dict(id='%s.%d' % (B.bare(r['id']), n), line=line, must=must == 'must', act=act, at=at, words=words))
    return share, out


def held(points, O):
    """(the counted points of which a reading holds half the words, those with a line of their own by the largest matching)."""
    by = collections.defaultdict(list)
    for p in points:
        by[B.bare(p['id'])].append(p['at'])
    size = lambda o: o['at'][1] - o['at'][0]
    # the ranges of a reading may overlap: count each character once
    covers = lambda o: len({n for at in by[B.bare(o['id'])] for n in range(max(at[0], o['at'][0]), min(at[1], o['at'][1]))})
    return {o['id'] for o in O if covers(o) >= 0.5 * size(o)}, {o['id'] for o in P.one_to_one(points, O)}


def main(file, *what):
    with open(file) as f:
        a = json.load(f)
    M = {n: Q.Marks(P.tag(a, n)) for n in (what[what.index('--of') + 1:][:2] if '--of' in what else a['readings'])}
    for name in a['stretches']:
        share, O = counted(a, name)
        ids, must = {B.bare(r['id']) for r in share.own}, [o for o in O if o['must']]
        L = {n: [p for i, p in m.points.items() if B.bare(i) in ids and not p.get('made')] for n, m in M.items()}
        x, y = list(M)[:2]
        both, who = P.pairs(L[x], L[y]), M[x].who
        same = [(p, o) for p, o in both if p['act'] == o['act']]
        near = [(p, o) for p, o in both if p['act'] != o['act'] and any({p['act'], o['act']} <= f for f in P.FAMILY)]
        his = [(p, o) for p, o in both if who(p['id']) == 'curator']
        print('\n== %s: %d characters, %d messages of the curator\'s, %d points counted that must have a line, %d that may' % (name, len(share.text), len(share.his()), len(must), len(O) - len(must)))
        print('the same act for %d of %d common points (%.0f %%), and %d more inside a family; the curator\'s %d of %d, the coordinator\'s %d of %d' % (len(same), len(both), 100 * len(same) / len(both), len(near), sum(p['act'] == o['act'] for p, o in his), len(his), len(same) - sum(p['act'] == o['act'] for p, o in his), len(both) - len(his)))
        for n in M:
            mine = [p for p in L[n] if who(p['id']) == 'curator']
            found, own = held(mine, must)
            right = P.pairs(mine, O)
            print('%s: %d points, %d of them the curator\'s; found %d of %d (%.0f %%), with a line of their own %d (%.0f %%); the act as counted for %d of %d' % (n, len(L[n]), len(mine), len(found), len(must), 100 * len(found) / len(must), len(own), 100 * len(own) / len(must), sum(p['act'] == o['act'] for p, o in right), len(right)))
            if '--lost' in what:
                for o in must:
                    if o['id'] not in own:
                        print('   %s §%d %s: %s' % ('NOT FOUND' if o['id'] not in found else 'no line of its own', o['line'], o['act'], o['words']))
        if '--apart' in what:
            for p, o in both:
                if p['act'] != o['act']:
                    print('   %s %s: %s | %s: %s' % (p['id'], who(p['id']), p['act'], o['act'], P.K.cut(M[x].words(p), 220)))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
