# demos.py > demos.tsv: the gather's run of the 52 team demos in each batch: the call that started it, and the end of
# the gather's last wait for it (a call of 15 s or more that names the demos). The driver can have ended up to one wait
# earlier. A batch without a line has no such run in its gather's transcript.
import re
from sources import tsv, run_agents, calls, T
print('#batch\tstart\tend\tminutes')
for b, kind, run, a, z in tsv('batches.tsv'):
    if kind != 'batch': continue
    st = en = None
    for ag, (lab, files) in run_agents(run).items():
        if not lab.startswith('gather'): continue
        for s, e, tool, inp, o in calls(files):
            c = inp.get('command', '') if tool == 'Bash' else ''; d = (inp.get('description') or '') if tool == 'Bash' else ''
            if not e: continue
            if re.search(r'demos?\b', c) and 'nohup' in c and re.search(r'demo', d + c[c.find('nohup'):]) and st is None: st = s
            if st and s > st and re.search(r'demo', d + c) and T(e) - T(s) > 15: en = e
    if st: print('\t'.join([b, st[:19], (en or '')[:19], f'{(T(en)-T(st))/60:.1f}' if en else '']))
