# headless.py: the cache's life in sessions that are neither the coordinating one nor subagents (claude -p and the like):
# every transcript that lies directly in a project folder of the live tree. Prints kept and lost by the gap in minutes.
import glob, collections
from common import *
from calibrate import age
H = collections.defaultdict(lambda: [0, 0]); n = h1 = m5 = 0
for f in glob.glob(sources.LIVE + '/*/*.jsonl'):
    if sources.SESSION in f: continue
    q = read_agent([f]); n += bool(q)
    for r in q: h1 += r['h1']; m5 += r['cc'] - r['h1']
    for p, r in zip(q, q[1:]):
        P = p['inp'] + p['cc'] + p['cr']; N = r['inp'] + r['cc'] + r['cr']; g = age(p, r)
        if P < 20000 or N < P - 5000: continue
        k = '0 to 5' if g < 300 else '5 to 15' if g < 900 else '15 to 58' if g < 3480 else '58 to 62' if g < 3720 else 'over 62'
        H[k][P - r['cr'] > 5000] += 1
print(n, 'sessions; written for one hour', round(h1 / 1e6, 1), 'M, for five minutes', round(m5 / 1e6, 1), 'M')
for k in ('0 to 5', '5 to 15', '15 to 58', '58 to 62', 'over 62'): print(k, 'minutes: kept', H[k][0], 'lost', H[k][1])
