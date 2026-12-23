# main-lapses.py > main-lapses.tsv: the coordinating session's own losses of its cache, which lives one hour, from
# work/main.json.gz (main-parse.py): each with what ran at that time. Prints the sums to stderr.
import collections, sys
from common import *
d = json.load(gzip.open(WORK + '/main.json.gz', 'rt')); R, marks = d['req'], d['marks']
span = []
for b, k, run in runs():
    for a, x in load(run).items():
        if x['req']: span.append((x['req'][0]['t0'], x['req'][-1]['t1'], b, k))
print('#utc\tevent\tseconds\tcontext before\tread\twritten\tagain\tran in the gap\tseconds of the gap with an agent of it at work\tmodel changed')
S = collections.defaultdict(lambda: [0, 0]); tot = 0
for p, r in zip(R, R[1:]):
    tot += r['cc'] + r['inp']; P = p['inp'] + p['cc'] + p['cr']; N = r['inp'] + r['cc'] + r['cr']
    s = p['ready'] or p['t0']; e = r['ready'] or r['t0']; e = r['t0'] if e < p['t0'] else e; h = e - s
    if P < 20000 or P - r['cr'] <= 5000: continue
    ag = min(P - r['cr'], r['cc'] + r['inp']); ev = 'compaction' if N < P - 5000 else 'lapse' if h >= 3600 else 'early'
    on = collections.Counter()
    for z in span: on[z[3], z[2]] += max(0, min(z[1], e) - max(z[0], s))
    w = max(on, key=on.get) if on and max(on.values()) > 0 else None
    print('\t'.join(map(str, [iso(r['t0']), ev, round(h), P, r['cr'], r['cc'], ag, ' '.join(w) if w else 'nothing', round(on[w]) if w else 0, p['model'] != r['model']])))
    c = S[ev, w[0] if w else 'nothing']; c[0] += 1; c[1] += ag
print('written in all', round(tot / 1e6, 2), 'M;', {k: (v[0], round(v[1] / 1e6, 2)) for k, v in S.items()}, file=sys.stderr)
