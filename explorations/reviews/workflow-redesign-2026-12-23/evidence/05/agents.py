# agents.py > agents.tsv: each agent of each run that launches.tsv names (and of the ladder climb of 2026-09-17,
# from origin/transcripts): kind, run, label, first answer, last line, minutes from first to last, minutes with at
# least one Bash call open, number of tool calls, agent id. An agent's first transcript line can be older than its
# first answer (a resumed launch writes the prompt early), so the first answer is the start.
import json, re
from sources import run_agents, tsv, T, iso
KIND = {}
for u, kind, what, run, args in tsv('launches.tsv'):
    if kind != 'stop': KIND[run] = kind
def union(iv):
    tot, cur = 0.0, None
    for a, b in sorted(iv):
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    return tot + (cur[1] - cur[0] if cur else 0)
print('#kind\trun\tlabel\tfirst_answer\tlast\tmin\tbash_min\tcalls\tagent')
rows = []
for run, kind in KIND.items():
    for a, (label, files) in run_agents(run).items():
        first = last = None; use = {}; iv = []; n = 0
        for f in files:
            for l in open(f, encoding='utf-8', errors='replace'):
                try: d = json.loads(l)
                except Exception: continue
                t = d.get('timestamp')
                if not t: continue
                if d.get('type') == 'assistant' and first is None: first = T(t)
                last = max(last or 0, T(t))
                c = (d.get('message') or {}).get('content')
                for b in c if isinstance(c, list) else []:
                    if b.get('type') == 'tool_use':
                        n += 1
                        if b['name'] == 'Bash': use[b['id']] = T(t)
                    elif b.get('type') == 'tool_result' and b.get('tool_use_id') in use:
                        iv.append((use.pop(b['tool_use_id']), T(t)))
        if first is None: continue
        rows.append((kind, run, label, iso(first), iso(last), f'{(last-first)/60:.1f}', f'{union(iv)/60:.1f}', str(n), a))
for r in sorted(rows, key=lambda r: (r[0], r[1], r[3])): print('\t'.join(r))
