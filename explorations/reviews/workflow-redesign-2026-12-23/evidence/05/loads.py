# loads.py BATCH ... > loads.tsv: the machine's load and memory while those batches' gates ran: each reading that an
# agent of the run printed inside a gate's span (uptime, /proc/loadavg, free, ps), with the step that ran then.
# A copy of an old log is left out: a reading counts only if it carries the call's own time (uptime's clock within
# 10 s), or comes from a command that reads /proc/loadavg or free directly.
import re, sys
from sources import tsv, run_agents, calls, T, iso
B = {}
for b, kind, run, a, z in tsv('batches.tsv'):
    if kind == 'batch' and b in sys.argv[1:]: B.setdefault(b, []).append(run)
G = {}
for r in tsv('gate-steps.tsv'):
    if r[1].startswith('gate') and r[5]: G.setdefault(r[0], []).append((r[4], r[5], r[3]))
GA = {}
for kind, run, lab, a, z, *_ in tsv('agents.tsv'):
    if lab.startswith('gate'): GA.setdefault(run, []).append((a, z))
print('#batch\tutc\tsteps running\tload1\tload5\tload15\tmem_used_mb\tmem_available_mb\tread by')
for b in sys.argv[1:]:
    for run in B[b]:
        rows = {}
        for ag, (lab, files) in run_agents(run).items():
            for s, e, tool, inp, o in calls(files):
                if tool != 'Bash' or not e or not any(x <= s[:19] <= y for x, y in GA.get(run, [])): continue
                cmd = inp.get('command', ''); t = l = None
                for m in re.finditer(r'(\d\d:\d\d:\d\d) up .*?load average: ([\d.]+), ([\d.]+), ([\d.]+)', o):
                    for c in (s, e):
                        if abs(T(c[:11] + m.group(1)) - T(c[:19])) <= 10: t, l = c[:11] + m.group(1), m.groups()[1:]
                if l is None and re.search(r'cat /proc/loadavg|< ?/proc/loadavg', cmd):
                    m = re.search(r'(?:^|\s)([\d.]+) ([\d.]+) ([\d.]+) \d+/\d+ \d+', o)
                    if m: t, l = e[:19], m.groups()
                mem = re.search(r'Mem:\s+(\d+)\s+(\d+)\s+\d+\s+\d+\s+\d+\s+(\d+)', o) if re.search(r'\bfree -m', cmd) else None
                if not l and not mem: continue
                t = t or e[:19]
                rows[t] = (l or ('', '', ''), mem.groups()[1:] if mem else ('', ''), lab)
        for t in sorted(rows):
            l, mem, lab = rows[t]; st = '+'.join(n for a, z, n in sorted(G.get(run, [])) if a <= t <= z) or 'between steps'
            print('\t'.join([b, t, st, *l, *mem, lab]))
