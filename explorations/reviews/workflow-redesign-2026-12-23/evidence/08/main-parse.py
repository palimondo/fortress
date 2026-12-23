# main-parse.py: the coordinating session's own requests, from all its transcripts, into work/main.json.gz
# (time, id, input, written, written for one hour, read, model, tools called) and the marks of compactions and stops.
import gzip, json
from common import *
by, order, marks, last = {}, [], [], None
pend = None
for l in sources.main_transcripts():
    if b'"usage"' not in l and b'compact' not in l and b'"type":"user"' not in l and b'"type": "user"' not in l: continue
    try: d = json.loads(l)
    except Exception: continue
    if d.get('isSidechain') or not d.get('timestamp'): continue
    t = T(d['timestamp']); m = d.get('message') if isinstance(d.get('message'), dict) else {}
    if d.get('type') == 'system' and 'compact' in str(d.get('subtype')): marks.append((t, d['subtype']))
    if d.get('type') == 'user': pend = t; continue
    if d.get('type') != 'assistant' or 'usage' not in m or m.get('model') == '<synthetic>': continue
    i = m.get('id'); q = m['usage']
    if i not in by: by[i] = dict(id=i, t0=t, t1=t, ready=pend, model=m.get('model'), tools=[]); order.append(i); pend = None
    r = by[i]; r['t0'] = min(r['t0'], t); r['t1'] = max(r['t1'], t)
    r['inp'] = q.get('input_tokens', 0) or 0; r['cc'] = q.get('cache_creation_input_tokens', 0) or 0; r['cr'] = q.get('cache_read_input_tokens', 0) or 0
    r['h1'] = (q.get('cache_creation') or {}).get('ephemeral_1h_input_tokens', 0) or 0
    c = m.get('content')
    for b in c if isinstance(c, list) else []:
        if b.get('type') == 'tool_use' and b['id'] not in [x[0] for x in r['tools']]:
            r['tools'].append((b['id'], b['name'], str((b.get('input') or {}).get('command') or (b.get('input') or {}).get('description') or '')[:200]))
R = sorted(by.values(), key=lambda r: r['t0'])
with gzip.open(f'{WORK}/main.json.gz', 'wt') as f: json.dump(dict(req=R, marks=sorted(set(marks))), f)
print(len(R), 'requests', iso(R[0]['t0']), iso(R[-1]['t0']), 'marks', len(set(marks)))
