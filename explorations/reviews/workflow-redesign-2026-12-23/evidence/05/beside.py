# beside.py > beside.tsv: the coordinating session's other workers that ran heavy commands (others.tsv) while each
# batch's rung phase and each of its gates ran: batch, stage, its start, end, how many such workers overlapped it by
# their first to last heavy command, and their labels. What ran before others.tsv's transcripts begin is not here.
from sources import tsv
O = [(r[3], r[4], int(r[2]), r[6] + ('' if r[5] == 'Agent' else f' [{r[5]}]')) for r in tsv('others.tsv')]
print('#batch\tstage\tstart\tend\tworkers\tcalls\twho')
n = 0
for r in tsv('../../times.tsv'):
    b, step, s, e = r[:4]
    if step == 'gate': n = n + 1 if last == b else 1; last = b
    if step == 'rung-phase': last = b; n = 0
    if step not in ('rung-phase', 'gate') or not e: continue
    h = [o for o in O if o[0] < e and o[1] > s]
    print('\t'.join([b, step + (f' {n}' if step == 'gate' else ''), s, e, str(len(h)), str(sum(o[2] for o in h)), '; '.join(o[3] for o in h)[:400]]))
