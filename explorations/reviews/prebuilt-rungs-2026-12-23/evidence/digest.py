# digest.py: writes one JSON file for each agent of the runs of common.py into $DIGEST (scratch, not committed): its first
# answer, its last line, each tool call with its start, its end, its command and the head of its result, and the fixes
# that a skeptic returned. A few seconds.
import json, os
from concurrent.futures import ProcessPoolExecutor
from common import RUNS, DIGEST, sources
def one(a):
    b, run, ag, label, files = a
    out, use, first, last, fixes = [], {}, None, None, None
    for f in files:
        for l in open(f, encoding='utf-8', errors='replace'):
            try: d = json.loads(l)
            except Exception: continue
            t = d.get('timestamp')
            if not t: continue
            if d.get('type') == 'assistant' and first is None: first = t
            last = t
            c = (d.get('message') or {}).get('content')
            for x in c if isinstance(c, list) else []:
                if x.get('type') == 'tool_use' and x['id'] not in use:
                    i = x['input']; use[x['id']] = len(out)
                    if x['name'] == 'StructuredOutput':
                        fixes = i.get('fixes') or []
                        if isinstance(fixes, str): fixes = json.loads(fixes)
                    out.append([t, None, x['name'], (i.get('command', '') if x['name'] == 'Bash' else json.dumps(i))[:6000], bool(i.get('run_in_background'))])
                elif x.get('type') == 'tool_result' and x.get('tool_use_id') in use:
                    o = out[use[x['tool_use_id']]]
                    if o[1] is None: o[1] = t
    json.dump(dict(batch=b, run=run, agent=ag, label=label, first=first, last=last, calls=out, fixes=fixes),
              open(os.path.join(DIGEST, f'{b}__{label.replace(":", "-").replace("/", "-")}__{ag}.json'), 'w'))
if __name__ == '__main__':
    os.makedirs(DIGEST, exist_ok=True)
    jobs = [(b, run, ag, label, files) for b, run in RUNS for ag, (label, files) in sources.run_agents(run).items() if not label.startswith('disk')]
    with ProcessPoolExecutor(3) as ex: list(ex.map(one, jobs, chunksize=2))
    print(len(jobs), 'agents in', DIGEST)
