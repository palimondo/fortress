# tokens.py > tokens.tsv: one line for each agent of each run. written = input + written to the cache, once a request
# (as spend.py counts). again = the part of it that was in the cache and was written anew after a lapse (lapses.py).
import statistics as st
from common import *
from lapses import of
from calibrate import age
from causes import WAIT
def polls(q):
    """the requests that follow a message whose only call was a wait of 100 to 290 s, with the cache kept"""
    for p, r in zip(q, q[1:]):
        if len(p['calls']) == 1 and WAIT.search(p['calls'][0]['cmd']) and 100 <= age(p, r) < 312 and p['inp'] + p['cc'] + p['cr'] - r['cr'] < 5000: yield p, r
def long_waits(q):
    """[seconds, context, calls in the message] of each wait of 100 s or more"""
    for p in q:
        for c in p['calls']:
            if c['end'] and c['end'] - c['t'] >= 100 and WAIT.search(c['cmd']): yield c['end'] - c['t'], p['inp'] + p['cc'] + p['cr'], len(p['calls'])
if __name__ == '__main__':
    print('#batch\tkind\trun\trole\tlabel\tagent\tfirst answer\tlast\tmodel\trequests\twritten\tagain\tlapses\tcontext at the lapses\tfirst request written\tfirst context\tlargest context\tcompactions\tpolls\twritten by polls\tcalls a message')
    for b, k, run in runs():
        for a, x in sorted(load(run).items(), key=lambda z: z[1]['req'][0]['t0'] if z[1]['req'] else 0):
            q = x['req']
            if not q: print('\t'.join([b, k, run, role(k, x['label']), x['label'], a] + ['-'] * 3 + ['0'] * 4 + ['-'] + ['0'] * 6 + ['-'])); continue
            L = [z for z in of(q)]; la = [z for z in L if z[1] == 'lapse']; P = [r['inp'] + r['cc'] for p, r in polls(q)]
            print('\t'.join(map(str, [b, k, run, role(k, x['label']), x['label'], a, iso(q[0]['t0']), iso(q[-1]['t1']), '+'.join(sorted({name(r['model']) for r in q})), len(q),
                sum(r['inp'] + r['cc'] for r in q), sum(z[6] for z in la), len(la), ','.join(str(z[3]) for z in la) or '-', q[0]['inp'] + q[0]['cc'], q[0]['inp'] + q[0]['cc'] + q[0]['cr'],
                max(r['inp'] + r['cc'] + r['cr'] for r in q), sum(z[1] == 'compaction' for z in L), len(P), sum(P), round(sum(len(r['calls']) for r in q) / len(q), 2)])))
