# calibrate.py: where the cache's life ends. For every request after an agent's first whose context did not shrink: the
# seconds from the request before it to it, and whether it read the context back. Prints the share lost by age.
from common import *
import collections
def age(p, r): return (r['ready'] or r['t0']) - (p['ready'] or p['t0'])
if __name__ == '__main__':
    H = collections.defaultdict(lambda: [0, 0, 0, 0]); odd = []
    for b, k, run in runs():
        for a, x in load(run).items():
            q = x['req']
            for p, r in zip(q, q[1:]):
                P = p['inp'] + p['cc'] + p['cr']; N = r['inp'] + r['cc'] + r['cr']
                if P < 20000: continue
                g = r['t0'] - p['t0']; h = age(p, r)
                lost = P - r['cr']; key = int(h // 10 * 10) if 200 <= h < 420 else (0 if h < 200 else 420)
                c = H[key]; c[0] += 1
                if N < P - 5000: c[2] += 1
                elif lost > 5000: c[1] += 1
                elif 'x' and lost > 1000: c[3] += 1
    print('seconds between requests | requests | context lost | context shrank | 1 to 5 thousand lost')
    for k in sorted(H): print(k, *H[k])
