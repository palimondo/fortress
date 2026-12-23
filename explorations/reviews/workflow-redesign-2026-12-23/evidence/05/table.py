# table.py [batch ...] : one line for each batch out of times.tsv, minutes: what the report's text rests on.
#  span     launch to push;  idle  no agent at work in it;  rungs/most at once
#  phase    rung phase without idle;  tail  end of the rung phase to the push;  of it gather, first gate, later gates, merged judges+repairs+review2, commit
#  suites   testFast, testSystem, step 7 or the ladder, of the last gate that ran them;  rec  the push to the record-landing's end
import re, sys, os
from sources import T
R = {}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../times.tsv')):
    if l.startswith('#'): continue
    b, step, s, e, m, src, note = l.rstrip('\n').split('\t'); R.setdefault(b, []).append((step, s, e, float(m) if m else None, note))
def rows(b, st): return [r for r in R[b] if r[0] == st]
if __name__ == '__main__':
    print('\t'.join('batch launch rungs most span idle phase tail gather gate1 later-gates jud+rep commit tF tS step7 ladder rec-end'.split()))
    for b in R:
        if sys.argv[1:] and b not in sys.argv[1:]: continue
        if not rows(b, 'rung-workers'): continue
        la = min(r[1] for r in rows(b, 'launch')); pu = rows(b, 'push'); push = pu[-1][2] if pu else (rows(b, 'landing-commit') or [(0, None)])[0][1]
        idle = [r for r in rows(b, 'nobody') if r[1] >= la and r[2] <= (push or '9')]; ph = rows(b, 'rung-phase')[0]
        rest = [r for r in idle if r[1] >= ph[1] and r[2] <= ph[2]]
        g = rows(b, 'gate'); ng = sorted(g, key=lambda r: r[1])
        w = rows(b, 'rung-workers')[0][4]
        def last(st): x = [r[3] for r in rows(b, st) if r[3]]; return f'{x[-1]:.0f}' if x else ''
        s7 = [r[3] for r in rows(b, 'gate.suite-compiled') if r[3]]
        print('\t'.join(str(x) for x in [b, la[5:16], re.search(r'rungs=(\d+)', w).group(1), re.search(r'once=(\d+)', ph[4]).group(1),
            round((T(push) - T(la)) / 60) if push else '', round(sum(r[3] for r in idle)), round(ph[3] - sum(r[3] for r in rest)),
            round((T(push) - T(ph[2])) / 60) if push else '', round(sum(r[3] for r in rows(b, 'gather'))), round(ng[0][3]) if ng else '', round(sum(r[3] for r in ng[1:])) or '',
            round(sum(r[3] for k in ('judge-merged', 'repair-merged', 'review2') for r in rows(b, k))) or '', round(sum(r[3] for r in rows(b, 'commit'))),
            last('suite.testFast'), last('suite.testSystem'), f'{s7[-1]:.0f}' if s7 else '', last('gate.ladder'),
            round((T(max(r[2] for r in rows(b, 'record-landing'))) - T(push)) / 60) if rows(b, 'record-landing') and push else '']))
