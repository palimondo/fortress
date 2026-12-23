# launches.py > launches.tsv: every launch, resume and stop of a climb batch run and of a record-landing run,
# from the coordinating session's transcript: UTC time, kind (batch, landing, stop), launch or resume, run id, args.
import json, re
from sources import main_transcripts
KIND = [('batch', re.compile(r'(climb-batch-workflow|repair-batch-workflow|wf-N-run1-[a-z-]+|wf-6\.5b-launched|wf-6\.5-run1-launched|climb-6b-[0-9a-f]+)\.js')),
        ('landing', re.compile(r'record-landing(-attempt2)?\.js'))]
calls, seen, tasks = {}, set(), {}
for line in main_transcripts():
    if b'"Workflow"' in line or b'"TaskStop"' in line:
        try: d = json.loads(line)
        except Exception: continue
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_use' and b['id'] not in calls:
                i = b['input']
                if b['name'] == 'Workflow':
                    k = next((k for k, x in KIND if x.search(i.get('scriptPath') or '')), None)
                    if k and 'trial' not in i.get('scriptPath', ''):
                        calls[b['id']] = [d['timestamp'][:19], k, 'resume' if i.get('resumeFromRunId') else 'launch',
                                          i.get('resumeFromRunId', ''), json.dumps(i.get('args'))]
                elif b['name'] == 'TaskStop':
                    calls[b['id']] = [d['timestamp'][:19], 'stop', 'stop', '', i.get('task_id', '')]
    if b'tool_result' in line and b'wf_' in line:
        try: d = json.loads(line)
        except Exception: continue
        c = (d.get('message') or {}).get('content')
        for b in c if isinstance(c, list) else []:
            if b.get('type') == 'tool_result' and b.get('tool_use_id') in calls:
                t = json.dumps(b.get('content'))
                m = re.search(r'wf_[0-9a-f]{8}-[0-9a-f]{3}', t)
                v = calls[b['tool_use_id']]
                if m and v[1] != 'stop':
                    v[3] = m.group(0)
                    k = re.search(r'(?:Task ID|taskId|task_id)\W+([a-z0-9]{6,})', t)
                    if k: tasks[k.group(1)] = v[3]
print('#utc\tkind\twhat\trun\targs')
for v in sorted(calls.values()):
    if v[1] == 'stop':
        if v[4] not in tasks: continue      # a stop of something else than these runs
        v[3], v[4] = tasks[v[4]], 'task ' + v[4]
    print('\t'.join(v))
