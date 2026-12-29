#!/usr/bin/env python3
"""For each row of the gap ledger, what lies on file of the work that found it, gathered by script (../PLAN.md, section 3).

usage: evidence.py WORK [--rows N,N,...] [--no-transcripts | --again]   writes WORK/evidence.jsonl, one object for each row, and prints the coverage

filing      the first commit that holds the row, and the row's line as it stood there
source      each FILE:LINE that the row cites, with the lines themselves at the commit that the row names (else at the filing), and
            who wrote each of them last by git blame: `team` (the tree of `sealed-tree`, 75cca6683, or before) or `revival`
fix         for a FIXED row, the lines of code that its fix took out, by the same two authors, and how many rows that commit closed
report      each report under explorations/ that names the row, or holds the start of its claim as filed
reproducer  the test or probe, where it lies now: in the tree, or in git before a commit that the row names; or `inline`
transcript  the transcripts in the backup in which ledger.py numbered the row, and the first one that held the claim's own words
            before the filing: the finder's, or that of whoever worded the row
base        true if the row, or a line of a report that names it, says how the code before the change did

Blame names who touched a line last. A line that the revival only moved or gathered counts as the revival's, so `revival` is a
hint and `team` is firm. It judges nothing.
"""
import collections, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
ROOT = '/home/user/fortress'; BACKUP = '/home/user/fortress-transcripts-blinded'
LEDGER = 'explorations/fortress-gap-ledger.md'; SEALED = '75cca6683'
CODE = r'\.(?:java|scala|rats|ast|fss|fsi)'

def git(*a, ok=False):
    p = subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True, errors='replace')
    if p.returncode and not ok: raise RuntimeError(' '.join(a[:4]) + ': ' + p.stderr[:200])
    return p.stdout if not p.returncode else None
cells = lambda line: [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:-1]]

def filings():
    first, commit = {}, None
    out = git('log', '--full-history', '--reverse', '--topo-order', '-p', '-U0', '--no-color', '--format=@@C %H', 'main', '--', LEDGER)
    for l in out.split('\n'):
        if l.startswith('@@C '): commit = l[4:]
        else:
            m = re.match(r'\+\| (\d+) \|', l)
            if m and int(m.group(1)) not in first: first[int(m.group(1))] = (commit, l[1:])
    return first

trees = {}
def tree(c):
    if c not in trees:
        t = collections.defaultdict(list)
        for p in (git('ls-tree', '-r', '--name-only', c, ok=True) or '').split('\n'): t[p.split('/')[-1]].append(p)
        trees[c] = t
    return trees[c]
files = {}
def text(c, p):
    if (c, p) not in files: files[c, p] = (git('show', f'{c}:{p}', ok=True) or '').split('\n')
    return files[c, p]
def resolve(c, path, line=None, a=0, b=0):
    hit = [p for p in tree(c).get(path.split('/')[-1], []) if p == path or p.endswith('/' + path)]
    code = [p for p in hit if '/src-one/' not in p] or hit
    if len(code) > 1 and line:       # several files of the name: the one whose lines there share most names with the row
        words = set(re.findall(r'[A-Za-z_]{5,}', line))
        code.sort(key=lambda p: -len(words & set(re.findall(r'[A-Za-z_]{5,}', ' '.join(text(c, p)[max(0, a - 16):b + 15])))))
        return code[0]
    return code[0] if len(code) == 1 else None

def methods(line, c):
    """Class.method and Class#method without a line: the lines of the method's text at the commit."""
    got = []
    for k, m in dict.fromkeys(re.findall(r'\b([A-Z]\w+)[.#]([a-z]\w+)\b(?!\.(?:java|scala|fss|fsi))', line)):
        for e in ('.java', '.scala'):
            p = resolve(c, k + e, line)
            if not p: continue
            t = text(c, p); d = re.compile(rf'\bdef {m}\b' if e == '.scala' else rf'^\s+[\w<>\[\], .?@]+\s{m}\s*\(')
            for i, l in enumerate(t):
                if d.search(l) and not l.strip().startswith(('return', '//', '*')) and not l.rstrip().endswith(';'):
                    pad = len(l) - len(l.lstrip()); j = i + 1
                    while j < len(t) and j - i < 120 and (not t[j].strip() or len(t[j]) - len(t[j].lstrip()) > pad): j += 1
                    got.append((p, i + 1, min(j + 1, len(t)), c, f'{k}.{m}')); break
    return got[:6]

TEAM = None
def authors(c, path, a, b):
    out = git('blame', '-w', '-M', '--porcelain', '-L', f'{a},{b}', c, '--', path, ok=True)
    return None if out is None else ['team' if h in TEAM else 'revival' for h in re.findall(r'^([0-9a-f]{40}) \d+ \d+', out, re.M)]

def cites(line, filing):
    """FILE:LINE and FILE:A-B, with `:N` alone read as another line of the last file; and the commit named after it, if any. A name that is no code,
    such as blocks.tex:40, ends the last file's claim on a `:N`, and a column, as in Foo.fss:3:12, is no line."""
    got, last = [], None
    for m in re.finditer(r'([\w/.$-]+)?(`?):(\d+)(?:-(\d+))?', line):
        name = m.group(1)
        if m.start() and line[m.start() - 1].isdigit() or name and re.fullmatch(r'[\d-]+', name): continue
        if name: last = name if re.fullmatch(r'.+' + CODE, name) and not m.group(2) else None
        if not last: continue
        a = int(m.group(3)); b = int(m.group(4) or a)
        if b < a or b - a > 200: continue
        near = re.search(r'\bat ([0-9a-f]{8,12})\b', line[m.end():m.end() + 220])
        got.append((last, a, b, near.group(1) if near else None))
    named = re.findall(r'\bat ([0-9a-f]{8,12})\b', line)
    return [(f, a, b, c or (named[0] if len(set(named)) == 1 else filing), bool(c or named)) for f, a, b, c in got]

flat = lambda s: re.sub(r'[\s`*\\|]+', ' ', s)
def probe(line):
    """The longest stretch of the claim, as filed, that a JSON string or a report holds unchanged."""
    parts = re.split(r'[\\"|`*]+|…', cells(line)[1]) if len(cells(line)) > 1 else []
    best = max(parts, key=len, default='').strip()
    return best[:70] if len(best) >= 28 else None

def one(n, now, first, closed, reports):
    c, line = first[n]; full = line + ' ' + ' '.join(now)
    r = {'row': n, 'status': now[2], 'filing': c[:10], 'line': line}
    src = []
    for path, a, b, at, named in dict.fromkeys(cites(line, c)):
        p = resolve(at, path, line, a, b) if git('cat-file', '-e', at + '^{commit}', ok=True) is not None else None
        if not p: src.append({'cite': f'{path}:{a}', 'lost': True}); continue
        t = text(at, p)
        if b > len(t): src.append({'cite': f'{path}:{a}', 'lost': True}); continue
        src.append({'cite': f'{p}:{a}' + (f'-{b}' if b > a else ''), 'at': at[:10], 'named': named, 'by': dict(collections.Counter(authors(at, p, a, b) or [])), 'text': '\n'.join(t[a - 1:min(b, a + 11)])[:900]})
    if not any(x.get('by') for x in src):
        for p, a, b, at, name in methods(line, c):
            src.append({'cite': f'{p}:{a}-{b}', 'at': at[:10], 'method': name, 'by': dict(collections.Counter(authors(at, p, a, b) or [])), 'text': '\n'.join(text(at, p)[a - 1:min(b, a + 11)])[:900]})
    r['source'] = src
    m = re.match(r'fixed `([0-9a-f]+)`', now[7])
    if m:
        h = m.group(1); diff = git('show', '-m', '--first-parent', '-U0', '--no-color', '--format=', h, '--', 'ProjectFortress/src', 'ProjectFortress/src-one', 'ProjectFortress/astgen', 'Library', 'ProjectFortress/LibraryBuiltin', ok=True) or ''
        by, path, hunks = collections.Counter(), None, []
        for l in diff.split('\n'):
            if l.startswith('--- '): path = l[6:] if l.startswith('--- a/') else None
            k = re.match(r'@@ -(\d+)(?:,(\d+))? ', l)
            if k and path and not path.endswith(('Fortress.java', 'TemplateParser.java')) and '/nodes/' not in path:
                n0 = int(k.group(2) or 1)
                if n0: hunks.append((path, int(k.group(1)), int(k.group(1)) + n0 - 1))
        for q, a, b in hunks[:60]: by.update(authors(h + '^', q, a, b) or [])
        r['fix'] = {'commit': h, 'closes': closed[h], 'took_out': dict(by), 'hunks': len(hunks)}
    p = probe(line); r['probe'] = p
    says = {f for f, (nums, body) in reports.items() if n in nums or (p and flat(p) in body)}
    own = [f for f in says if re.search(r'/(REPORT|SKEPTIC|JUDGE|FINDINGS|SUMMARY)[\w.-]*\.md$|^explorations/reviews/|perf-probes/', f)]
    r['report'] = sorted(own, key=lambda f: (reports[f][1].count(flat(p)) == 0 if p else True, f))[:8]; r['mentions'] = len(says)
    r['words_in_report'] = bool(p) and any(flat(p) in reports[f][1] for f in own)
    rep = now[5].strip('` ')
    t = re.search(r'([\w/.-]+\.(?:fss|test|java|sh|py))', now[5]) or re.search(r'`(\w+)`', now[5])
    lies = None
    if t:
        q = t.group(1); hit = resolve('main', q) or next((x for e in ('.test', '.fss') for x in [resolve('main', q + e)] if x), None)
        lies = 'tree' if hit or os.path.exists(f'{ROOT}/{q}') else None
    if not lies:
        g = re.search(r'`([\w/.-]+\.(?:fss|test|sh|java))`[^`]{0,60}in the parent of `([0-9a-f]+)`', full)
        if g and git('cat-file', '-e', f'{g.group(2)}^:{g.group(1)}', ok=True) is not None: lies = 'git'
    if not lies and re.search(r'`[^`]*(?:component |object |trait |run\(|println|\(.*\).*=|=.*\().*`', full): lies = 'inline'
    r['reproducer'] = lies
    r['base'] = bool(re.search(r"on the base|the base's|base build|base too|\bAt [0-9a-f]{8,10} (?:too|alike)|\bat [0-9a-f]{8,10} (?:too|alike)|Measured alike|before the change|on both builds", full))
    return r

def utc(iso):
    import datetime
    return datetime.datetime.fromisoformat(iso).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')

def stamp(f, at):
    """The time of the record that holds the byte `at` of a transcript."""
    with open(f'{BACKUP}/{f}', 'rb') as h:
        back = min(at, 4_000_000); h.seek(at - back); s = h.read(back + 4_000_000)
    a = s.rfind(b'\n', 0, back) + 1; b = s.find(b'\n', back); rec = s[a:b if b > 0 else len(s)]
    m = re.findall(rb'"timestamp":"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', rec)
    return m[-1].decode() if m else None

def main():
    global TEAM
    work = os.path.abspath(sys.argv[1]); os.makedirs(work, exist_ok=True)
    TEAM = set(git('rev-list', SEALED).split())
    now = {int(cells(l)[0]): cells(l) for l in open(f'{ROOT}/{LEDGER}') if re.match(r'\| \d+ \|', l)}
    pop = [int(x) for x in subprocess.run([sys.executable, here + '/run_on_old.py', '--population'], capture_output=True, text=True).stdout.split()]
    if '--rows' in sys.argv: pop = [int(x) for x in sys.argv[sys.argv.index('--rows') + 1].split(',')]
    first = filings(); pop = [n for n in pop if n in first]
    closed = collections.Counter(m.group(1) for c in now.values() for m in [re.match(r'fixed `([0-9a-f]+)`', c[7])] if m)
    reports = {}
    for f in git('ls-files', '--', 'explorations/*.md').split('\n'):
        if not f or f in (LEDGER, 'explorations/fortress-gap-ledger-history.md') or re.search(r'coordinator/(INDEX|PLAN|FACTS|POSITIONS|HELD|BOOT|review-queue)', f): continue
        s = open(f'{ROOT}/{f}', errors='replace').read()
        reports[f] = ({int(x) for x in re.findall(r'\bR-(\d+)\b', s)}, flat(s))
    if '--again' in sys.argv: out = [json.loads(l) for l in open(work + '/evidence.jsonl')]     # keep all but the transcripts
    else:
        with ThreadPoolExecutor(2) as ex: out = list(ex.map(lambda n: one(n, now[n], first, closed, reports), pop))
    if '--no-transcripts' not in sys.argv:
        filed = collections.defaultdict(set); held = collections.defaultdict(dict)
        q = subprocess.run(['rg', '--no-messages', '-o', '-N', '--with-filename', '-g', '*.jsonl*', r'row [0-9]+, in \\\\?"[^"\\]{4,80}', 'projects'], cwd=BACKUP, capture_output=True, text=True).stdout
        for l in q.split('\n'):
            m = re.match(r'(.+?):row (\d+), in', l)
            if m: filed[int(m.group(2))].add(m.group(1))
        by = collections.defaultdict(list)
        for r in out:
            if r['probe']: by[r['probe']].append(r['row'])
        open(work + '/probes.txt', 'w').write('\n'.join(by) + '\n')
        cmd = ['rg', '--no-messages', '-o', '-b', '-N', '-F', '--with-filename', '-g', '*.jsonl*', '-f', work + '/probes.txt', 'projects']
        with subprocess.Popen(cmd, cwd=BACKUP, stdout=subprocess.PIPE, text=True, errors='replace') as q:
            for l in q.stdout:
                f, _, t = l.rstrip('\n').partition(':'); at, _, t = t.partition(':')
                for n in by.get(t, []): held[n].setdefault(f, int(at))         # the first place in the file
        for r in out:
            when = git('log', '-1', '--format=%cI', r['filing']).strip()
            hits = sorted((w, f) for f, o in held[r['row']].items() for w in [stamp(f, o)] if w and w[:19] <= utc(when))
            r['transcript'] = {'numbered': sorted(filed[r['row']]), 'first': hits[0][1] if hits else None, 'first_at': hits[0][0] if hits else None, 'before_filing': len(hits), 'filed_at': utc(when)}
    with open(work + '/evidence.jsonl', 'w') as f:
        for r in out: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    cover(out)

def cover(out):
    N = len(out); say = lambda name, k, of=N: print(f'{name:66} {k:5} of {of}, {100 * k / max(of, 1):.0f} %')
    good = lambda r: [s for s in r['source'] if s.get('by')]
    say('the line as filed, with its commit', N)
    say('cites a line of code', sum(bool(r['source']) for r in out)); say('  the lines themselves found', sum(bool(good(r)) for r in out))
    say('  all of them the team\'s by blame', sum(bool(good(r)) and all(set(s['by']) == {'team'} for s in good(r)) for r in out))
    say('  all of them the revival\'s', sum(bool(good(r)) and all(set(s['by']) == {'revival'} for s in good(r)) for r in out))
    fx = [r for r in out if 'fix' in r and r['fix']['took_out']]
    say('fixed, and the fix took code out', len(fx)); say('  by a commit that closed at most three rows', sum(r['fix']['closes'] <= 3 for r in fx))
    say('source lines or such a fix', sum(bool(good(r)) or bool('fix' in r and r['fix']['took_out'] and r['fix']['closes'] <= 3) for r in out))
    say('  by a file and line', sum(any(s.get('by') and 'method' not in s for s in r['source']) for r in out)); say("  by a method's name", sum(any('method' in s for s in r['source']) for r in out))
    say('a report, a skeptic\'s or judge\'s text or a review that names it', sum(bool(r['report']) for r in out)); say('  one of them holds the claim\'s own words', sum(bool(r['report']) and r['words_in_report'] for r in out))
    for k in ('tree', 'git', 'inline', None): say(f'reproducer: {k}', sum(r['reproducer'] == k for r in out))
    if 'transcript' in out[0]:
        say('transcript in which the row got its number', sum(bool(r['transcript']['numbered']) for r in out))
        say('a transcript that held the claim before the filing', sum(bool(r['transcript']['first']) for r in out))
        say("  a worker's, not the coordinator's", sum('/subagents/' in (r['transcript']['first'] or '') or '-landing-' in (r['transcript']['first'] or '') for r in out))
        say('one or the other', sum(bool(r['transcript']['numbered'] or r['transcript']['first']) for r in out))
    say('says how the code before the change did', sum(r['base'] for r in out))
    say('source or fix, report, transcript and a program, all four', sum(bool((good(r) or 'fix' in r and r['fix']['took_out']) and r['report'] and r.get('transcript') and (r['transcript']['numbered'] or r['transcript']['first']) and r['reproducer'] in ('tree', 'git')) for r in out))

if __name__ == '__main__': main()
