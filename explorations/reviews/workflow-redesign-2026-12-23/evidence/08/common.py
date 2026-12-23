# common.py: where the scripts of this folder read, the list of runs, the roles, the reader of one transcript.
# It takes the transcripts' places and the agents of a run from sources.py of the study's evidence/05 (or $E05).
import json, os, re, sys, gzip
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
E05 = os.environ.get('E05') or next(p for p in (os.path.join(HERE, '../05'),
    '/home/user/fortress/explorations/reviews/workflow-redesign-2026-12-23/evidence/05') if os.path.exists(p + '/sources.py'))
sys.path.insert(0, E05)
import sources
from sources import run_agents, tsv, T, iso
WORK = os.environ.get('WORK') or os.path.join(HERE, 'work')          # the parsed transcripts, 60 MB, not kept in git

def runs():
    """[(batch, kind, run)], oldest first: evidence/05/batches.tsv and then runs-added.tsv of this folder"""
    out = [(b, k, r) for b, k, r, *_ in tsv('batches.tsv')]
    f = os.path.join(HERE, 'runs-added.tsv')
    if os.path.exists(f):
        for l in open(f):
            if l.strip() and not l.startswith('#'):
                b, k, r = l.rstrip('\n').split('\t')[:3]
                if r not in {x[2] for x in out}: out.append((b, k, r))
    return out

def name(model):
    """the record's name of a model: Opus 5.5"""
    p = model.replace('claude-', '').split('-'); return p[0].capitalize() + ' ' + '.'.join(p[1:3])
ROLES = ['rung worker', 'skeptic', 'judge', 'gather', 'review', 'gate', 'commit stage', 'repair', 'other']
def role(kind, label):
    if kind == 'landing': return 'landing'
    l = label.lower()
    for p, r in (('rung', 'rung worker'), ('skeptic', 'skeptic'), ('judge', 'judge'), ('gather', 'gather'), ('review', 'review'),
                 ('gate', 'gate'), ('commit', 'commit stage'), ('repair', 'repair'), ('resume', 'other'), ('coldread', 'other'), ('disk', 'other')):
        if l.startswith(p): return r
    return 'other'

def text(c):
    if isinstance(c, str): return c
    if isinstance(c, list): return ' '.join(y.get('text', '') for y in c if isinstance(y, dict))
    return ''

def read_agent(files):
    """the requests of one transcript, in order. A request is one message id; its usage is the last one written for it.
    t0, t1: first and last line of the answer; ready: the last line before the answer that is not the answer's own (the
    result or the prompt that it waited for), so about the moment when the request was sent."""
    req, by, use, pend, ev = [], {}, {}, None, []
    seen = set()
    for f in files:
        for l in open(f, encoding='utf-8', errors='replace'):
            try: d = json.loads(l)
            except Exception: continue
            u = d.get('uuid')
            if u:
                if u in seen: continue
                seen.add(u)
            ts = d.get('timestamp')
            if not ts: continue
            t = T(ts); m = d.get('message') if isinstance(d.get('message'), dict) else {}
            c = m.get('content')
            if d.get('type') == 'assistant':
                if m.get('model') == '<synthetic>' or 'usage' not in m:
                    ev.append((t, 'synthetic', text(c)[:160])); continue
                i = m.get('id') or u
                if i not in by:
                    r = by[i] = dict(id=i, model=m.get('model'), t0=t, t1=t, ready=pend, calls=[], ev=ev); req.append(r); pend = None; ev = []
                r = by[i]; r['t1'] = max(r['t1'], t); q = m['usage']
                r['inp'] = q.get('input_tokens', 0) or 0; r['cc'] = q.get('cache_creation_input_tokens', 0) or 0
                r['cr'] = q.get('cache_read_input_tokens', 0) or 0; r['out'] = max(r.get('out', 0), q.get('output_tokens', 0) or 0)
                r['h1'] = (q.get('cache_creation') or {}).get('ephemeral_1h_input_tokens', 0) or 0
                for b in c if isinstance(c, list) else []:
                    if b.get('type') == 'tool_use' and b['id'] not in use:
                        x = b.get('input') or {}
                        k = dict(name=b['name'], t=t, end=None, n=0, cmd=str(x.get('command') or x.get('file_path') or x.get('skill') or x.get('pattern') or '')[:6000],
                                 to=x.get('timeout'), bg=bool(x.get('run_in_background')), res='')
                        use[b['id']] = k; r['calls'].append(k)
            else:
                if d.get('type') == 'system' or d.get('isCompactSummary'):
                    ev.append((t, str(d.get('subtype') or 'compact-summary'), str(d.get('content') or '')[:160]))
                if d.get('type') == 'user':
                    pend = max(pend or 0, t)
                    for b in c if isinstance(c, list) else []:
                        if b.get('type') == 'tool_result' and b.get('tool_use_id') in use:
                            k = use[b['tool_use_id']]
                            if k['end'] is None:
                                x = text(b.get('content')) if not isinstance(b.get('content'), str) else b['content']
                                k['end'] = t; k['n'] = len(x); k['res'] = x[:300] + (' ... ' + x[-200:] if len(x) > 500 else '')
                        elif b.get('type') == 'text': ev.append((t, 'user-text', b['text'][:160]))
                    if isinstance(c, str): ev.append((t, 'user-text', c[:160]))
    if ev and req: req[-1]['after'] = ev
    return req

def load(run):
    with gzip.open(f'{WORK}/{run}.json.gz', 'rt') as f: return json.load(f)
