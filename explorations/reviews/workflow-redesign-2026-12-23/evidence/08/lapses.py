# lapses.py > lapses.tsv: every request that had to write again what the request before it had left in the cache.
# The context of the request before is P = input + written + read. The next one should read P back. What it does not read
# back, up to what it wrote, is "again". kind: lapse (sent 300 s or more after the one before), compaction (its context is
# smaller than P: the harness replaced the conversation by a summary), early (lost in under 300 s). See calibrate.py.
from common import *
from calibrate import age
def of(q):
    for i in range(1, len(q)):
        p, r = q[i-1], q[i]; P = p['inp'] + p['cc'] + p['cr']; N = r['inp'] + r['cc'] + r['cr']
        lost = P - r['cr']
        if lost <= 5000: continue
        h = age(p, r)
        kind = 'compaction' if N < P - 5000 else 'lapse' if h >= 300 else 'early'
        yield i, kind, h, P, r['cr'], r['cc'] + r['inp'], min(lost, r['cc'] + r['inp'])
if __name__ == '__main__':
    print('#batch\tkind\trun\trole\tlabel\tagent\trequest\tutc\tevent\tseconds\tcontext before\tread\twritten\tagain')
    for b, k, run in runs():
        for a, x in load(run).items():
            for i, ev, h, P, cr, w, again in of(x['req']):
                print('\t'.join(map(str, [b, k, run, role(k, x['label']), x['label'], a, i, iso(x['req'][i]['t0']), ev, round(h), P, cr, w, again])))
