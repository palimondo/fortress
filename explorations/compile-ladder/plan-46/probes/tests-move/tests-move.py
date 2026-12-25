#!/usr/bin/env python3
"""tests-move.py [--root TREE] [--out FILE]: what each compiled test file that runs against the compiler's prelude
takes to move onto the one library. It writes the table (default: table.tsv beside this script), one line a test file
of compiler_tests/, parser_tests/, library_tests/ and other_compiler_tests/, and prints the counts.

It reads, and runs nothing:
  - the test files: their steps, programs (the tests= key, as FileTests.suiteFromListOfFiles reads it), and the
    components and apis that these import from the same folder;
  - git: whether the team's last commit a874948ac holds the test file, and whether the file or a program of it changed
    since b8fccfd90d, the tree of F-522's run;
  - F-522's classes and failures (perf-probes/switchover-inventory/probe-x/);
  - evidence/runs.tsv, the runs of this probe under the one library (runs.py writes it from their logs);
  - evidence/hand.tsv, one line for each test file whose move is no plain git mv, read by hand: the class and the change;
  - the gap ledger's rows, and every line of a text that describes the tree as it is now (LIVE) that names a file of
    these folders by its path;
  - the gate's list of concurrency programs (coordinator/tools/atomic-runs.sh).
After a landing, run it again: a test file that is new since the table, with no run and no hand line, is class "?".
"""
import argparse, collections, csv, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--root', default=os.path.realpath(os.path.join(HERE, '../../../../..')))
ap.add_argument('--out', default=os.path.join(HERE, 'table.tsv'))
a = ap.parse_args()
ROOT, PF = a.root, os.path.join(a.root, 'ProjectFortress')
DIRS = ['compiler_tests', 'parser_tests', 'library_tests', 'other_compiler_tests']
TRACK = {'compiler_tests': 'one-compiler', 'parser_tests': 'one-compiler', 'library_tests': 'one-library',
         'other_compiler_tests': 'one-other'}
F522, TEAM = 'b8fccfd90d', 'a874948ac'
STEPS = ['parse', 'disambiguate', 'desugar', 'grammar', 'typecheck', 'compile', 'link', 'run', 'unparse', 'api']

def git(*args):
    return subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, text=True, check=True).stdout

def props(path):
    """A .test file's keys: a Java property file, a value continued over a line that ends in a backslash."""
    lines, acc = [], None
    for l in open(path, errors='replace').read().split('\n'):
        ls = l.lstrip()
        if acc is None and ls[:1] in ('#', '!'): continue
        cur = (acc or '') + (l if acc is None else ls)
        if (len(cur) - len(cur.rstrip('\\'))) % 2: acc = cur[:-1]; continue
        lines.append(cur); acc = None
    if acc: lines.append(acc)
    d = {}
    for l in lines:
        m = re.match(r'((?:\\.|[^\s:=\\])+)\s*[:=]?\s*(.*)$', l.strip(), re.S)
        if m: d[m.group(1)] = m.group(2)
    return d

def strip_comments(s):
    out, i, depth = [], 0, 0
    while i < len(s):
        if s.startswith('(*)', i) and depth == 0:
            j = s.find('\n', i); i = len(s) if j < 0 else j; continue
        if s.startswith('(*', i): depth += 1; i += 2; continue
        if s.startswith('*)', i) and depth: depth -= 1; i += 2; continue
        if depth == 0: out.append(s[i])
        i += 1
    return ''.join(out)

stem = lambda f: re.sub(r'\.(fss|fsi|test)$', '', f)
files = {d: sorted(os.listdir(os.path.join(PF, d))) for d in DIRS}
srcs = {d: collections.defaultdict(list) for d in DIRS}
for d in DIRS:
    for f in files[d]:
        if f.endswith(('.fss', '.fsi')): srcs[d][stem(f)].append(f)

# The components and apis of the folder that a file imports, exports, or, as a compound api, comprises (M1's script).
STMT = re.compile(r'\b(?:import|export)\b(.*?)(?=\n\s*\n|\bimport\b|\bexport\b|\n\s*(?:component|api|trait|object|end|run|opr|var|value|private)\b|\Z)', re.S)
def deps(d, f):
    t = strip_comments(open(os.path.join(PF, d, f), errors='replace').read())
    bodies = STMT.findall(t) + re.findall(r'\bapi\s+[\w.]+\s+comprises\s*\{([^}]*)\}', t)
    found = set()
    for b in bodies:
        if b.lstrip().startswith('java'): continue
        for tok in re.findall(r'[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*', b):
            parts = tok.split('.')
            for k in range(len(parts), 0, -1):
                p = '.'.join(parts[:k])
                if p in srcs[d]:
                    if p != stem(f): found.add(p)
                    break
    return found
def closure(d, stems):
    seen, todo = set(), [s for s in stems if s in srcs[d]]
    while todo:
        s = todo.pop()
        if s in seen: continue
        seen.add(s)
        for f in srcs[d][s]: todo += [x for x in deps(d, f) if x not in seen]
    return seen

T = {}
for d in DIRS:
    for f in files[d]:
        if not f.endswith('.test'): continue
        p = props(os.path.join(PF, d, f))
        progs = p.get('tests', '').split() or [f[:-5]]
        named = [stem(q.rsplit('/', 1)[-1]) for q in progs]
        clo = closure(d, named)
        steps = [s for s in STEPS if s in p]
        T[d + '/' + f] = dict(dir=d, file=f, props=p, progs=progs, stems=named, clo=clo, steps=steps, xxx=f.startswith('XXX'),
                              cases=len(steps) * len(progs), own={f} | {x for s in clo for x in srcs[d][s]},
                              outside=any('/' in q for q in progs))

# A test file moves only with each test file that shares a file with it: the groups.
parent = {t: t for t in T}
def root(t):
    while parent[t] != t: t = parent[t]
    return t
byfile = collections.defaultdict(list)
for t, v in T.items():
    for f in v['own']: byfile[(v['dir'], f)].append(t)
for ts in byfile.values():
    for x in ts[1:]: parent[root(x)] = root(ts[0])
group = collections.defaultdict(list)
for t in T: group[root(t)].append(t)

team = set()
for d in DIRS: team |= {l.split('/', 1)[1] for l in git('ls-tree', '--name-only', TEAM, 'ProjectFortress/%s/' % d).splitlines()}
since = {}
for d in DIRS:
    for l in git('diff', '--no-renames', '--name-status', F522, 'HEAD', '--', 'ProjectFortress/' + d).splitlines():
        s, p = l.split('\t'); since[p.split('/', 1)[1]] = s

# F-522's classes, by track and program; a program that the table does not hold, or holds as class f, passed.
PX = os.path.join(ROOT, 'explorations/perf-probes/switchover-inventory/probe-x/classes-%s.tsv' % F522)
px = {}
for r in csv.reader(open(PX), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r[2] != 'f': px[(r[1], stem(r[0]))] = r[2]

def table(name):
    p = os.path.join(HERE, 'evidence', name)
    return list(csv.DictReader(open(p), delimiter='\t', quoting=csv.QUOTE_NONE)) if os.path.exists(p) else []
runs = {r['test']: r for r in table('runs.tsv')}
hand = {r['test']: r for r in table('hand.tsv')}

# The ledger's rows by the test files and programs that they name.
sys.path.insert(0, os.path.join(ROOT, 'explorations/coordinator/tools'))
import ledger
CLOSED = ('FIXED', 'RETIRED', 'DUPLICATE')
WORDS = {'Go', 'U', 'TO', 'Char', 'Arrow', 'Test1', 'parse', 'api', 'A', 'B'}       # names that are words of prose too
allstems = collections.defaultdict(set)
for d in DIRS:
    for f in files[d]: allstems[stem(f)].add(d)
rows = collections.defaultdict(dict)
for l in open(os.path.join(ROOT, 'explorations/fortress-gap-ledger.md')):
    m = re.match(r'\|\s*(\d+)\s*\|', l)
    if not m: continue
    c = [x.strip() for x in ledger.split_cells(l.rstrip('\n'))]
    if c and c[0] == '': c = c[1:]
    for m2 in re.finditer(r'(?:(\w+)/)?(\w+(?:\.\w+)*)', l):
        s = stem(m2.group(2))
        if s in allstems and s not in WORDS and not (m2.group(1) and m2.group(1).endswith('tests') and m2.group(1) not in allstems[s]):
            rep = re.search(r'(?<![\w.])' + re.escape(s) + r'(?!\w)', c[5]) is not None
            rows[s][int(m.group(1))] = (c[2], rep)

# The citations by path in the texts that describe the tree as it is now.
LIVE = re.compile(r"""(explorations/coordinator/(FACTS|POSITIONS|PLAN|review-queue|BOOT|HELD|INDEX)\.md
    |explorations/coordinator/climb-batch-workflow\.(js|md)|explorations/fortress-gap-ledger\.md|build\.xml|CLAUDE\.md|README\.md
    |\.claude/skills/.*|explorations/coordinator/map/.*|explorations/coordinator/tools/(?!record-landing/evidence/|record-test/).*
    |explorations/compile-ladder/gate/.*|bin/.*|Documentation/.*|Specification/.*\.tex|ProjectFortress/src/.*
    |explorations/representation-design/[^/]*\.md|Library/.*|ProjectFortress/LibraryBuiltin/.*
    |ProjectFortress/\w*tests\w*/.*\.(fss|fsi|test))$""", re.X)
PATH = re.compile(r'(?<!\w)(' + '|'.join(DIRS) + r')/(\{[^}]*\}|[\w.*]+)')
cites = collections.defaultdict(set)
for f in git('ls-files').splitlines():
    if not LIVE.match(f) or '__pycache__' in f: continue
    try: lines = open(os.path.join(ROOT, f), encoding='utf-8').read().split('\n')
    except (UnicodeDecodeError, IsADirectoryError, FileNotFoundError): continue
    for i, l in enumerate(lines, 1):
        for m in PATH.finditer(l):
            d, n = m.groups()
            if f.startswith('ProjectFortress/%s/' % d) and f.endswith('.test'): continue     # its own STATIC_TESTS_DIR
            for x in ([y.strip() for y in n[1:-1].split(',')] if n[0] == '{' else [n]):
                x = x.rstrip('.')
                if '*' in x:
                    r = re.compile(re.escape(x).replace(r'\*', '.*') + r'(\.(fss|fsi|test))?$')
                    hits = {s for s in allstems if d in allstems[s] and r.match(s)}
                else: hits = {stem(x)} & set(s for s in [stem(x)] if d in allstems.get(s, ()))
                for s in hits: cites[(d, s)].add('%s:%d' % (f, i))
short = lambda c: re.sub(r'^explorations/(coordinator/)?|^\.claude/skills/[^/]*/(references/)?|^Specification/appendices/', '', c)

sh = open(os.path.join(ROOT, 'explorations/coordinator/tools/atomic-runs.sh')).read()
atomic = {('other_compiler_tests' if k == 'OTHER' else 'compiler_tests', x)
          for k, v in re.findall(r'^ATOMIC_(OTHER|COMPILER)="([^"]*)"', sh, re.M) for x in v.split()}
one = set(os.listdir(os.path.join(PF, 'one_library_tests')))

COLS = ['test', 'kind', 'steps', 'cases', 'made by', 'class', 'way', 'what its move takes', 'under the one library: F-522',
        'under the one library: this probe', 'open rows', 'closed rows', 'citations by path', 'files', 'moves with',
        'static dir line', 'gate atomic', 'cited at']
out, C = [], collections.Counter()
for t, v in sorted(T.items(), key=lambda kv: (DIRS.index(kv[1]['dir']), kv[1]['file'])):
    d = v['dir']
    cls = sorted({px[(TRACK[d], s)] for s in v['stems'] if (TRACK[d], s) in px})
    ch = [since[d + '/' + f] for f in v['own'] if d + '/' + f in since]
    f522 = ('not run' if v['file'] in {x.split('/')[1] for x in since if since[x] == 'A' and x.startswith(d + '/')} else
            ','.join(cls) if cls else 'pass') + (' (changed since)' if ch and 'A' not in ch else '')
    r = {}
    for s in set(v['stems']) | {v['file'][:-5]}:
        for n, (st, rep) in rows.get(s, {}).items(): r[n] = (st, rep or r.get(n, ('', False))[1])
    op = sorted(n for n, x in r.items() if x[0] not in CLOSED); rep = [n for n in op if r[n][1]]
    cl = sorted(n for n, x in r.items() if x[0] in CLOSED)
    ci = sorted(set().union(*(cites[(d, s)] for s in v['clo'] | {v['file'][:-5]})))
    h, ru = hand.get(t), runs.get(t)
    good = (ru and ru['verdict'] == 'pass') or (not ru and f522 == 'pass')     # a pass from before a change counts for nothing
    if h: k, what = h['class'], h['change']
    elif v['xxx'] and good: k, what = ('gap stands' if rep else 'refusal stands'), 'nothing in the file'
    elif good: k, what = 'passes', 'nothing in the file'
    else: k, what = '?', 'its failure under the one library read, or its first run there'
    others = [x.split('/')[1] for x in group[root(t)] if x != t]
    out.append([t, 'XXX' if v['xxx'] else 'plain', '+'.join(v['steps']), v['cases'],
                'team' if t in team else 'revival', k, '', what, f522, ru['verdict'] if ru else '-',
                ' '.join('R-%d%s' % (n, '' if n in rep else '(notes)') for n in op), ' '.join('R-%d' % n for n in cl), len(ci),
                len(v['own']), ' '.join(others[:6]) + (' and %d more' % (len(others) - 6) if len(others) > 6 else ''),
                'yes' if 'STATIC_TESTS_DIR' in v['props'] else '', 'yes' if any((d, s) in atomic for s in v['stems']) else '',
                ' '.join(short(c) for c in ci)])
    C[(d, 'XXX' if v['xxx'] else 'plain', k, 'cited' if ci else 'not cited')] += 1
# The way that a test file can go today, read over its whole group: nothing but `git mv`; with the citations of its
# path; or it waits (a member's class asks a change, a decision, or a first run under the one library).
ci = COLS.index
at = {r[0]: r for r in out}
AS_IS = ('passes', 'refusal stands', 'gap stands')
for t, r in at.items():
    g = [at[x] for x in group[root(t)]]
    if any(x[ci('class')] not in AS_IS for x in g): w = 'waits' if r[ci('class')] not in AS_IS else 'waits for its group'
    elif any(f in one for x in g for f in T[x[0]]['own']): w = 'waits: a name of one_library_tests/'
    elif any(x[ci('citations by path')] for x in g) or any(x[ci('gate atomic')] for x in g): w = 'git mv, citations'
    else: w = 'git mv'
    r[ci('way')] = w
with open(a.out, 'w') as g:
    g.write('\t'.join(COLS) + '\n')
    for r in out: g.write('\t'.join(map(str, r)) + '\n')
kinds = sorted({k[2] for k in C})
for w in sorted({r[ci('way')] for r in out}):
    s = [r for r in out if r[ci('way')] == w]
    fs = {(T[r[0]]['dir'], f) for r in s for f in T[r[0]]['own']}
    print('way %-38s %5d test files %5d files %5d cases %5d citing lines, %d with a STATIC_TESTS_DIR line, %d in the gate\'s atomic runs'
          % (w, len(s), len(fs), sum(r[ci('cases')] for r in s), len({c for r in s for c in r[-1].split()}),
             sum(r[ci('static dir line')] == 'yes' for r in s), sum(r[ci('gate atomic')] == 'yes' for r in s)))
print('%-44s %6s %6s %6s' % ('class, kind', 'files', 'cited', 'cases'))
for k in kinds:
    for x in ('plain', 'XXX'):
        s = [r for r in out if r[ci('class')] == k and r[ci('kind')] == x]
        if s: print('%-44s %6d %6d %6d' % (k + ', ' + x, len(s), sum(r[ci('citations by path')] > 0 for r in s), sum(r[ci('cases')] for r in s)))
print('%-44s %6d %6d %6d' % ('all', len(out), sum(r[ci('citations by path')] > 0 for r in out), sum(r[ci('cases')] for r in out)))
for d in DIRS: print('%-22s' % d, sum(r[0].startswith(d + '/') for r in out), 'test files,', sum(r[ci('cases')] for r in out if r[0].startswith(d + '/')), 'cases')
