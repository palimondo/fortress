# batches.py > batches.tsv: which run belongs to which climb batch. A batch run is the one in whose span the batch's
# gate/summary.txt was committed; a record-landing run names its batch in its arguments; the rest is runs-by-hand.tsv.
import json
from sources import tsv, T
S = {r[0]: r[1] for r in tsv('summaries.tsv')}
hand = {r[0]: r[1] for r in tsv('runs-by-hand.tsv')}
span = {}
for kind, run, lab, a, b, mn, bm, n, ag in tsv('agents.tsv'):
    s = span.setdefault((kind, run), [a, b]); s[0] = min(s[0], a); s[1] = max(s[1], b)
name = {}
for r in tsv('launches.tsv'):
    if r[1] == 'landing' and r[3]:
        try: name[r[3]] = json.loads(r[4]).get('batch')
        except Exception: pass
print('#batch\tkind\trun\tfirst_agent\tlast_line')
for (kind, run), (a, b) in sorted(span.items(), key=lambda x: x[1]):
    if kind == 'landing': bt = name.get(run, '?')
    else: bt = hand.get(run) or next((k for k, t in S.items() if a <= t <= b), '?')
    print('\t'.join([bt, kind, run, a, b]))
