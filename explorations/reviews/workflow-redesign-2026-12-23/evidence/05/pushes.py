# pushes.py > pushes.tsv: the first `git push` by which each run's commit agent, or each record-landing run's agents,
# moved main on GitHub: kind, run, label, start, end. A run with no line here pushed nothing itself.
import re
from sources import run_agents, calls, tsv
print('#kind\trun\tlabel\tstart\tend')
files, best = {}, {}
for kind, run, lab, a, b, mn, bm, n, ag in tsv('agents.tsv'):
    if kind == 'batch' and not lab.startswith('commit'): continue
    if run not in files: files[run] = run_agents(run)
    for s, e, tool, inp, o in calls(files[run][ag][1]):
        cmd = re.sub(r"<<'?EOF'?.*?\nEOF", '', inp.get('command', ''), flags=re.S) if tool == 'Bash' else ''
        if e and re.search(r'git push', cmd) and re.search(r'main\s*->\s*main|HEAD\s*->\s*main', o):
            k = (kind, run, lab)
            if k not in best or (s < best[k][0] if kind == 'batch' else s > best[k][0]): best[k] = (s[:19], e[:19])
for k, v in sorted(best.items(), key=lambda x: x[1]): print('\t'.join(k + v))
