#!/usr/bin/env python3
"""Where does each batch's reading list (the briefing) stand today? For where-the-reading-list-stands.md.

  reading-list-places.py     a line for each run since 27 September: the keys that its rung workers were told to print, taken
                             from their first messages in the transcripts, and the share of them that stands today in the
                             batch's record, in its lists file under compile-ladder/plan-*/manifest/, and in the batch script

A key counts as there if its last part (after '#' and '>') stands in the file; for a lists file, if the program's own data
hold the whole key. Run it from the root of the repository."""
import collections, contextlib, glob, gzip, io, json, os, re
B, L = '/home/user/fortress-transcripts-blinded/', 'explorations/compile-ladder/'
def prompts():
    rows, idx = {}, {}
    for f in glob.glob(B + 'workbench/workers/*'):
        for l in open(f, encoding='utf-8'):
            try: d = json.loads(l)
            except ValueError: continue
            if (d.get('start') or '') > '2026-09-27' and d.get('runId') and str(d.get('description', '')).startswith('rung'): rows[d['agentId']] = d
    for r in ('/root/.claude/projects', B + 'projects'):
        for p, _, ff in os.walk(r):
            for x in ff:
                m = re.match(r'agent-(a[0-9a-f]+)\.jsonl(\.gz)?$', x)
                if m and m.group(1) in rows: idx.setdefault(m.group(1), os.path.join(p, x))
    for a, p in idx.items():
        T = []
        for l in (gzip.open if p.endswith('.gz') else open)(p, 'rt', encoding='utf-8'):
            r = json.loads(l)
            if r.get('type') == 'assistant': break
            if r.get('type') == 'user':
                c = r['message']['content']; T.append(c if isinstance(c, str) else ''.join(b.get('text', '') for b in c if b.get('type') == 'text'))
        yield rows[a]['runId'], rows[a]['start'], rows[a]['description'], max(T, key=len)
def keys(t):
    found = [[x[1:-1] for x in re.findall(r"'[^'\n]*'|\"[^\"\n]*\"", m.group(1))] for m in re.finditer(r"facts-extract\.sh((?:\s+(?:\\\n\s*)?(?:'[^'\n]*'|\"[^\"\n]*\"|--[\w-]+(?: \S+)?|[A-Za-z][\w:-]+))+)", t)]
    return max(found, key=len) if found else []
def tail(k): return re.sub(r'^(ledger|doc|code|positions|facts|section|map):', '', k.split('#')[-1].split(' > ')[-1])
def data(f):
    g, out = {'__name__': 'x', '__file__': os.path.abspath(f)}, set()
    def walk(o):
        if isinstance(o, str): out.add(o)
        elif isinstance(o, dict): [walk(x) for x in list(o) + list(o.values())]
        elif isinstance(o, (list, tuple, set)): [walk(x) for x in o]
    try:
        with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(f).read(), f, 'exec'), g)
    except (Exception, SystemExit): pass
    walk({k: v for k, v in g.items() if k != '__builtins__'}); return out
R = collections.OrderedDict()
for run, start, d, t in sorted(prompts(), key=lambda x: x[1]): R.setdefault(run, []).append((start, d, t))
js = open('explorations/coordinator/climb-batch-workflow.js').read()
lists = {f: (data(f), open(f).read()) for f in glob.glob(L + 'plan-*/manifest/lists*.py')}
records = {os.path.basename(f)[12:-3]: open(f).read() for f in glob.glob('explorations/coordinator/CLIMB-BATCH-*.md')}
for run, xs in R.items():
    seen = {d.split()[0]: t for _, d, t in xs}; ks = [k for t in seen.values() for k in keys(t)]
    if not ks: continue
    inside = lambda t: sum(tail(k) in t for k in ks) / len(ks)
    r, n = max((inside(t), n) for n, t in records.items())
    l, f = max((sum(k in d or tail(k) in t for k in ks) / len(ks), f) for f, (d, t) in lists.items())
    print('%s | %2d rungs, %3d keys | record %-4s %3d %% | lists %-40s %3d %% | script today %3d %%' % (xs[0][0][5:16].replace('T', ' '), len(seen), len(ks), n, 100 * r, f.replace(L, ''), 100 * l, 100 * inside(js)))
