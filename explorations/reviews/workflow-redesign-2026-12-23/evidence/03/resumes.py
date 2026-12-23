#!/usr/bin/env python3
"""What a resume of a climb batch run kept and what it ran again, from the run journals.

  resumes.py            for each batch run in which an agent call started twice: which calls, and two tests
  resumes.py RUN        the run's calls in the journal's order, with key, first and last time and result line

The journals: ~/.claude/projects/*/*/subagents/workflows/<run>/journal.jsonl (this container) and the same files in
the transcript backup, /home/user/fortress-transcripts-blinded/projects/ (from 2026-09-08). A `started` line stands
for each launch of an agent call, a `result` line for each one that returned. A call that a resume took from the
journal has no second `started` line.
Test 1, KEPT AFTER AN UNFINISHED ONE: a call that had started after another one, had returned at the stop, and did
not start again though that other one, unfinished, did. The Workflow tool's own reference says that everything after
the first unfinished call runs live; these lines show that it did not.
Test 2, KEY CHANGED: one label under two keys in one run, so that the resume did not know the call again: its brief
or options changed, or, up to October 2026, its place in the order of the calls.
"""
import glob, json, os, re, sys
def text(p):
    if os.path.isdir(p): return ''.join(open(q, errors='replace').read() for q in sorted(glob.glob(p + '/*')))
    return open(p, errors='replace').read()
runs = {}
for j in glob.glob('/root/.claude/projects/*/*/subagents/workflows/*/journal.jsonl') + \
         glob.glob('/home/user/fortress-transcripts-blinded/projects/**/journal.jsonl*', recursive=True):
    r = [x for x in j.split('/') if x.startswith('wf_')]
    if not r: continue
    t = text(j)
    if r[0] not in runs or len(t) > len(runs[r[0]][1]): runs[r[0]] = (os.path.dirname(j), t)
def events(t):
    out = []
    for l in t.split('\n'):
        try: out.append(json.loads(l))
        except Exception: pass
    return out
def span(d, a):
    f = l = None
    for p in glob.glob(d + '/agent-' + a + '.jsonl*'):
        for m in re.finditer(r'"timestamp":"([^"]{19})', text(p)):
            f = min(f, m[1]) if f else m[1]; l = max(l, m[1]) if l else m[1]
    return (f or '?')[5:], (l or '?')[5:]
if len(sys.argv) > 1:
    d, t = runs[sys.argv[1]]; ev = events(t)
    res = {e.get('agentId'): i for i, e in enumerate(ev) if e.get('type') == 'result'}
    for i, e in enumerate(ev):
        if e.get('type') == 'started':
            a, b = span(d, e['agentId'])
            print('%3d %-26s %s  %s -> %s  result: %s' % (i, e.get('label'), e['key'][:13], a, b, res.get(e['agentId'], 'none')))
    sys.exit()
names = {}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs.txt')
for l in open(p) if os.path.exists(p) else []:
    m = re.match(r'(\S+)  batch\s+(\S+)\s+(wf_\S+)', l)
    if m: names[m[3]] = (m[1][:10], m[2])
n = again = 0
rows = []
for r, (d, t) in runs.items():
    ev = events(t); st = [(i, e) for i, e in enumerate(ev) if e.get('type') == 'started']
    labs = [str(e.get('label')) for _, e in st]
    if not any(x.startswith('rung:') or x == 'commit' for x in labs): continue
    n += 1
    dup = sorted({x for x in labs if labs.count(x) > 1 and x != 'None'})   # None: a call whose line has no label
    if not dup: continue
    again += 1
    fin = {e['key']: i for i, e in enumerate(ev) if e.get('type') == 'result'}
    kept = set()
    for i, e in st:
        later = [j for j, f in st if f['key'] == e['key'] and j > i]
        if not later or fin.get(e['key'], 1e9) < later[0]: continue
        for k, f in st:
            if i < k < later[0] and fin.get(f['key'], 1e9) < later[0] and not any(g['key'] == f['key'] and m > k for m, g in st):
                if span(d, f['agentId'])[1] > span(d, e['agentId'])[1]: continue   # it returned after the stop, so no resume kept it
                kept.add('%s kept, %s ran again' % (f.get('label'), e.get('label')))
    keys = {x: len({e['key'] for _, e in st if str(e.get('label')) == x}) for x in dup}
    rows.append((names.get(r, ('?', '?')), r, dup, sorted(kept), [x for x in dup if keys[x] > 1]))
print('%d batch runs with a journal; %d of them hold a call that started twice' % (n, again))
for (day, b), r, dup, kept, ch in sorted(rows):
    print('%s  climb batch %-5s %s  started twice: %s' % (day, b, r, ', '.join(dup)))
    if kept: print('    KEPT AFTER AN UNFINISHED ONE: ' + '; '.join(kept[:6]) + (' (and %d more)' % (len(kept) - 6) if len(kept) > 6 else ''))
    if ch: print('    KEY CHANGED: ' + ', '.join(ch))
