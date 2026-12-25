#!/usr/bin/env python3
"""test_pieces.py OUT SET [N]: does anything later than a text leak into its pieces? For N texts of a set, spread over the time, everything
that was said from the text on is taken out of the talk and of its marks, and the pieces are made anew. They have to be the stored ones."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import pieces as P                          # noqa: E402
from trial import Trial, load               # noqa: E402


def main(out='', which='test', n='8'):
    if not out:
        sys.exit(__doc__)
    have = load('%s/pieces-%s.json' % (out, which))
    ids = [*Trial(out).texts(which)[0]]
    wrong = 0
    for t in ids[::max(1, len(ids) // int(n))][:int(n)]:
        T = P.Past()
        k, ts = T.place[t], T.M.text[t].ts
        T.L, T.bags, T.sums = T.L[:k + 1], T.bags[:k + 1], T.sums[:k + 1]
        T.M.points = {i: p for i, p in T.M.points.items() if T.place[P.bare(i)] < k}
        T.M.text = {x.id: x for x in T.L}
        T.M.came.clear()
        T.workers = [w for w in T.workers if w['end'] <= ts]
        new = T.at(t).pieces()
        same = json.dumps(new, sort_keys=True) == json.dumps(have[t], sort_keys=True)
        wrong += not same
        print(t, ts[:16], 'the same' if same else 'DIFFERENT: %s' % [x for x in {*new, *have[t]} if new.get(x) != have[t].get(x)])
    print('all well' if not wrong else '%d differ' % wrong)


if __name__ == '__main__':
    main(*sys.argv[1:])
