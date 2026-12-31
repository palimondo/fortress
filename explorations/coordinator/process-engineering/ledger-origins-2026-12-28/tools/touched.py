#!/usr/bin/env python3
"""Who worked at the place of a gap while its row was open, for the study of the ledger's gaps (../PLAN.md, section 2).

usage: touched.py [ROW ...]      without rows it writes ../evidence/worked-beside.json for every row that has evidence, and prints the count

For each place in the code that a row names (evidence.py's `source`), this finds the method around it and follows it through main, commit by
commit, by the hunks of each diff: from the filing of the row to its fix, or to today for an open row. Each commit that changed a line of
the method, or put one in, is a candidate: somebody worked there and the gap stayed. For a fixed row without such a place, the lines that its fix took out are
followed backwards, if the fix closed at most three rows. A commit of a batch is named with its rung, and with what that rung was given: `briefed`
if the rung's block in the batch's script, as launched, or its section in the batch's record names the row; `reports` are the texts of the
rung's folder that name it. Left out: the fix itself; and a rung whose batch was launched before the row was filed, since nobody there
could know of it.

Limits: a place that the row names only in words is not found; a method that moved into another file is lost there; a commit that only moved
the method, or changed it for another matter, is a candidate all the same. So this is a list to read, and no verdict.
"""
import bisect, collections, csv, gzip, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/../evidence/'
ROOT = '/home/user/fortress'; SEALED = '75cca6683'; LEDGER = 'explorations/fortress-gap-ledger.md'; SCRIPT = 'explorations/coordinator/climb-batch-workflow.js'
CODE = ['ProjectFortress/src', 'ProjectFortress/src-one', 'ProjectFortress/astgen', 'Library', 'ProjectFortress/LibraryBuiltin']
def git(*a):
    p = subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True, errors='replace')
    return p.stdout if not p.returncode else ''

# ---- main's own line: its commits in order, the hunks of each by file, and where each row came in and was closed
PARENTS = {x[0]: x[1:] for x in (l.split() for l in git('rev-list', '--parents', SEALED + '..main').split('\n')) if x}
SUBJECT = dict(l.split(' ', 1) for l in git('log', '--merges', '--format=%H %s', SEALED + '..main').split('\n') if ' ' in l)
def line():
    """main's own commits, oldest first: at a merge its first parent, but where a side branch had taken main in and then became main, the second."""
    got, h = [], git('rev-parse', 'main').strip()
    while h in PARENTS:
        p = PARENTS[h]; got.append(h); h = p[1] if len(p) > 1 and re.match(r"Merge main\b|Merge remote-tracking branch 'origin/main'", SUBJECT.get(h, '')) else p[0]
    return got[::-1]
LINE = line(); AT = {h: i for i, h in enumerate(LINE)}
def patches(*paths):
    """The diff of each commit of the line against the one before it, with a head line for each: single commits in one pass, merges one by one."""
    out = git('log', '--no-merges', '-p', '-U0', '--no-color', '--no-renames', '--format=@@C %H %cI %s', SEALED + '..main', '--', *paths)
    for part in re.split(r'^(?=@@C [0-9a-f]{40} )', out, flags=re.M):
        if part[4:44] in AT: yield AT[part[4:44]], part
    for i, h in enumerate(LINE):
        if len(PARENTS[h]) > 1:
            d = git('diff', '-U0', '--no-color', '--no-renames', LINE[i - 1] if i else SEALED, h, '--', *paths)
            if d: yield i, git('log', '-1', '--format=@@C %H %cI %s', h) + d
def place(h):
    """The index on main's line of a commit, or of the merge that brought it."""
    h = git('rev-parse', '--verify', '-q', h + '^{commit}').strip()
    if h in AT: return AT[h]
    return min((AT[x] for x in git('rev-list', '--ancestry-path', h + '..main').split() if x in AT), default=None) if h else None
def changes():
    by, info = collections.defaultdict(dict), {}
    for i, part in patches(*CODE):
        path = None
        for l in part.split('\n'):
            if l.startswith('@@C '): h, d, t = l[4:].split(' ', 2); info[i] = (h, d, t)
            elif l.startswith('--- a/'): path = l[6:]
            elif l.startswith('+++ b/') and path is None: path = l[6:]
            elif l.startswith('diff --git'): path = None
            elif l.startswith('@@ ') and path:
                m = re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l); by[path].setdefault(i, []).append(tuple(int(x) if x is not None else 1 for x in m.groups()))
    return by, info
def ledger():
    came, went = {}, {}
    for i, part in sorted(patches(LEDGER)):
        for m in re.finditer(r'^\+(\| (\d+) \|.*)', part, re.M):
            n = int(m[2]); came.setdefault(n, i); c = [x.strip() for x in re.split(r'(?<!\\)\|', m[1])[1:-1]]
            if len(c) > 2 and c[2] in ('FIXED', 'RETIRED', 'DUPLICATE'): went.setdefault(n, i)
            else: went.pop(n, None)
    old = {int(m[1]) for m in re.finditer(r'^\| (\d+) \|', git('show', f'{SEALED}:{LEDGER}'), re.M)}
    return {**came, **{n: -1 for n in old}}, went

# ---- the method around a line
HEAD = {'java': re.compile(r'^\s*(?!return\b|else\b|new\b|throw\b|if\b|for\b|while\b|switch\b|case\b|\*|//)(?:@\w+\s+)*(?:(?:public|private|protected|static|final|abstract|synchronized|native)\s+|<[^>]*>\s*)*[\w.]+(?:<.*>)?(?:\[\])*\s+(\w+)\s*\((?:[^;]*$|[^;={]*\)\s*(?:throws [\w, .]+)?\{)'),
        'scala': re.compile(r'^\s*(?:(?:override|private|protected|final|implicit|lazy)(?:\[\w+\])?\s+)*def\s+(\S+?)[\s(\[:=]'),
        'fss': re.compile(r'^\s*(?:(?:abstract|override|private|getter|setter|atomic|io)\s+)*(?:(opr\b.*?)(?:\(|:|=)|(coerce)\b|((?!if\b|do\b|for\b|case\b|typecase\b|while\b|end\b|trait\b|object\b|value\b|component\b|api\b|import\b|export\b)[A-Za-z_]\w*\'?)(?:\[\\.*?\\\])?\s*\()')}
pad = lambda l: len(l.expandtabs(8)) - len(l.expandtabs(8).lstrip())
def method(t, a, b, path):
    """(first line, last line, name) of the innermost method around lines a to b, of a long one the 25 lines on either side; else those lines."""
    ext = path.rsplit('.', 1)[-1]; rx = HEAD.get({'fsi': 'fss'}.get(ext, ext))
    if not rx or a > len(t) or b - a > 80: return a, b, None
    limit = 10 ** 6
    for i in range(a, max(0, a - 600), -1):
        l = t[i - 1]
        if not l.strip() or pad(l) >= limit and i != a: continue
        m = rx.match(l)
        if m and (i == a or pad(l) < limit):
            e = i + 1
            while e <= len(t) and (not t[e - 1].strip() or pad(t[e - 1]) > pad(l) or t[e - 1].strip()[0] in '})' or t[e - 1].strip().startswith(('{', 'end'))):
                stop = t[e - 1].strip()[:1] == '}' and pad(t[e - 1]) <= pad(l); e += 1
                if stop: break
            if e > b or i == a:
                e = max(b, e - 1); name = next(g for g in m.groups() if g).strip()
                return (i, e, name) if e - i < 80 else (max(i, a - 25), min(e, b + 25), name)     # of a long method, what lies near
        limit = min(limit, pad(l) if i != a else pad(l) + (1 if not m else 0)) if pad(l) else 0
        if not limit: break
    return a, b, None

def touches(a, b, hunk, new):
    """Does the hunk change a line of a to b, on its old side or its new one? A pure insertion counts strictly inside."""
    s, n = (hunk[2], hunk[3]) if new else (hunk[0], hunk[1])
    return s <= b and s + n - 1 >= a if n else a <= s < b
def follow(path, a, b, start, end, back=False, name=None):
    """The commits after `start` up to `end` on main's line that changed lines a to b of `path`, as the lines move; `back`: from end to start."""
    size = b - a + 1; idx = sorted(DIFF.get(path, {})); seq = idx[bisect.bisect_right(idx, start):bisect.bisect_right(idx, end)]; got = []
    for i in (reversed(seq) if back else seq):
        hs = DIFF[path][i]; hit = [h for h in hs if touches(a, b, h, back)]
        if hit: got.append(i)
        def move(x, last):      # a line's number on the other side of the commit
            off = 0
            for o, n, c, d in hs:
                s, k, s2, k2 = (c, d, o, n) if back else (o, n, c, d)
                first = s if k else s + 1
                if x >= first + k: off += k2 - k
                elif x >= first: return (s2 + k2 - 1 if last else s2) if k2 else s2 + (0 if last else 1)
                else: break
            return x + off
        a, b = move(a, False), move(b, True)
        if b < a: break         # the whole method went
        if hit and b - a + 1 > size + 3:      # the change put more than the method in its place: find the method in it again, or stop
            t = git('show', f'{LINE[i - 1] if back else LINE[i]}:{path}').split('\n'); near = [k for k in range(max(1, a - 5), min(len(t), b + 5) + 1) if method(t, k, k, path)[::2] == (k, name)] if name else []
            if not near: break
            a, b, _ = method(t, near[0], near[0], path); size = max(size, b - a + 1)
    return got

# ---- the batches: when each was launched, and what each rung was given
def given():
    out, block = {}, {}
    for r in csv.DictReader(open(HERE + 'rungs.tsv'), delimiter='\t'):
        for h in r['commit'].split(): out[place(h)] = r
    first = {}
    for i, r in out.items():
        if i is not None: first[r['batch']] = min(first.get(r['batch'], i), i)
    named = lambda s: {int(x) for m in re.finditer(r'(?:\bR-|\bledger:|\brows? )(\d+(?:(?:, and |, | and | or |/)\d+)*)', s) for x in re.findall(r'\d+', m[1])}
    for b, i in first.items():
        before = LINE[i - 1]; h = next((LINE[k] for k in reversed(SPLICED) if k < i), None)
        parts = re.split(r"^\s*(?:\{\s*)?id: '(\w+)'", git('show', f'{before}:{SCRIPT}'), flags=re.M)
        rungs = {k: named(s) for k, s in zip(parts[1::2], parts[2::2])}
        for f in {f'explorations/coordinator/CLIMB-BATCH-{b}.md', f'explorations/coordinator/CLIMB-BATCH-{re.sub("[a-z]$", "", b)}.md'}:
            p = re.split(r'^###+ (?:Rung )?([A-Z]+\d?)\b(?=[.,: ]|$)', git('show', f'{LINE[i]}:{f}'), flags=re.M)
            for k, s in zip(p[1::2], p[2::2]): rungs.setdefault(k, set()).update(named(re.split(r'^## ', s, flags=re.M)[0]))
        block[b] = (AT.get(h, i), rungs)
    return out, block
texts = {}
def reports(slug, n):
    if slug not in texts:
        d = f'{ROOT}/explorations/compile-ladder/{slug}'; texts[slug] = {}
        for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
            if f.endswith('.md'): texts[slug][f] = {int(x) for m in re.finditer(r'(?:\bR-|\bledger:|\brows? )(\d+(?:(?:, and |, | and | or |/)\d+)*)', open(f'{d}/{f}', errors='replace').read()) for x in re.findall(r'\d+', m[1])}
    return [f for f, s in texts[slug].items() if n in s]

def beside(n, e):
    start = CAME.get(n)
    if start is None: return []
    fix = place(e['fix']['commit']) if 'fix' in e else None
    end = fix - 1 if fix is not None else WENT.get(n, len(LINE)) - (1 if n in WENT else 0); got = collections.defaultdict(set)
    for s in e['source']:
        if s.get('lost'): continue
        path, _, r = s['cite'].rpartition(':'); a, _, b = r.partition('-'); a = int(a); b = int(b or a)
        t = git('show', f'{s["at"]}:{path}').split('\n'); a, b, name = method(t, a, b, path) if 'method' not in s else (a, b, s['method'])
        now = git('show', f'{LINE[start] if start >= 0 else SEALED}:{path}').split('\n')
        if now[a - 1:b] != t[a - 1:b]:          # the row cites another commit: find the first line again at the filing
            k = [i + 1 for i, l in enumerate(now) if l.strip() and l == t[a - 1]]
            if not k: continue
            c = min(k, key=lambda i: abs(i - a)); a, b = c, c + b - a
        for i in follow(path, a, b, start, end, name=name): got[i].add(name or f'{path.split("/")[-1]}:{r}')
    if not e['source'] and fix is not None and e['fix']['closes'] <= 3 and e['fix'].get('hunks', 99) <= 12:
        for path, by in DIFF.items():
            for a, k, _, _ in by.get(fix, []):
                if not k: continue
                t = git('show', f'{LINE[fix]}^:{path}').split('\n'); a, b, name = method(t, a, a + k - 1, path)
                for i in follow(path, a, b, start, fix - 1, True, name): got[i].add(name or path.split('/')[-1])
    out = []
    for i in sorted(got):
        r = RUNG.get(i); h, d, s = INFO[i]
        if r and BLOCK[r['batch']][0] <= start: continue
        x = {'commit': h[:10], 'date': d[:10], 'subject': s[:160], 'changed': sorted(got[i])}
        if r: x.update(batch=r['batch'], rung=r['rung'], folder=r['slug'], briefed=n in BLOCK[r['batch']][1].get(r['rung'], ()), reports=reports(r['slug'], n))
        out.append(x)
    return out

DIFF, INFO = changes(); CAME, WENT = ledger(); SPLICED = sorted(i for i, _ in patches(SCRIPT)); RUNG, BLOCK = given()
if __name__ == '__main__':
    E = {}
    for f in ('rows-evidence.jsonl.gz', 'rows-evidence-early.jsonl.gz'):
        if os.path.exists(HERE + f): E.update({r['row']: r for r in map(json.loads, gzip.open(HERE + f, 'rt'))})
    if sys.argv[1:]:
        for n in map(int, sys.argv[1:]): print(n, json.dumps(beside(n, E[n]), indent=1, ensure_ascii=False))
        sys.exit()
    out = {n: x for n in sorted(E) for x in [beside(n, E[n])] if x}
    json.dump(out, open(HERE + 'worked-beside.json', 'w'), indent=0, ensure_ascii=False)
    c = [x for v in out.values() for x in v]; b = [x for x in c if 'batch' in x]
    print(f'{len(out)} of {len(E)} rows have a commit that worked at their place while they were open: {len(c)} times, {len(b)} by a rung; {sum(x["briefed"] for x in b)} of these had the row in the briefing, {sum(bool(x["reports"]) for x in b)} name it in a report')
