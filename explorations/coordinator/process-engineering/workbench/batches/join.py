#!/usr/bin/env python3
"""join.py: the half of the lens "batches" that a script makes: which commits a rung landed with, their files, the methods that they changed,
the sections of the record on it, and every other change of the original tree beside the rungs. No model reads anything here.

  join.py [BATCH ...]     writes lens/BATCH.json, for all batches without a name; what a reader wrote there stays

A unit is a rung, "46/M", or a commit that belongs to no rung, "+b7b5b0c02b": the gather, a repair after a review, work beside a batch. Every
commit since 18 August 2026 that changes the original tree is in exactly one unit; `join.py --check` says so, or names what is missing.
`join.py --faults` writes, once, which of our commits wrote the faulty lines of the gap ledger's rows.
How a rung finds its commit, in this order: early.json (batches 1 to 13b, whose records hold no table), the table of the batch's RECORD.md, the
message of the commit ("Climb batch 46, rung M"). git show is asked for the rest.
"""
import collections, concurrent.futures, csv, functools, glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
REPO = HERE.split('/explorations/')[0] + '/'
X = REPO + 'explorations/'
LENS = HERE + 'lens/'
TREE = ('ProjectFortress/', 'Library/', 'Specification/', 'SpecData/', 'bin/', 'build.xml')
PROGRAMS = [':(glob)explorations/%s/**/*.fs[si]' % d for d in ('run-c4', 'run-c5', 'apl')]      # the versions of the model program
START = '2026-08-17'
STUDY = X + 'coordinator/process-engineering/kaizen-timeline-2026-12-31/evidence/what-went-into-each-batch.tsv'
SRC = 'ProjectFortress/src/com/sun/fortress/'
MADE = re.compile(r'ProjectFortress/src/com/sun/fortress/nodes/|parser/(Fortress|FortressBase)\.java$|TemplateParser\.java$|\.dependencies/|\.pdf$|third_party/|TEST-RESULTS')
NOISE = re.compile(r"^(Record the gate's tables|Record the landed commits)")

# The part of Fortress in which a file lies: the first pattern that fits. Under src/ the paths begin at com/sun/fortress/.
PARTS = [('tests', r'^ProjectFortress/(\w*tests\w*|\w*tests?_\w*|demos|test_library|not_passing_yet|compiler_regressions|shelltests)/|JUTest\.(java|scala)$|^@tests/|^@unit_tests/|^SpecData/'),
         ('specification', r'^Specification'),
         ('model program', r'^explorations/'),
         ('prelude', r'(LibraryBuiltin|Library)/(Compiler\w*|CompilerLibrary|NatReflect)\.fs[si]$'),
         ('library', r'^(Library|ProjectFortress/LibraryBuiltin)/'),
         ('interpreter', r'^@interpreter/'),
         ('checker', r'^@scala_src/(typechecker|types|overloading)/|^@compiler/typechecker/|^@scala_src/useful/|^@compiler/(StaticChecker|ReturnTypeChecker|Types|TreeCheck|FactsPublisher)\.java|^@compiler/desugarer/CoercionDesugarer'),
         ('code generator', r'^@compiler/(codegen|asmbytecodeoptimizer|nativeInterface|environments)/|^@compiler/(NamingCzar|OverloadSet|BuiltinPrimitiveRewriter|ByteCodeWriter)\w*\.java'),
         ('run time', r'^@(runtimeSystem|nativeHelpers|compiler/runtimeValues)/|^ProjectFortress/src-one/'),
         ('front end', r'^@(parser|parser_util|astgen|nodes_util|syntax_abstractions|scala_src|compiler|useful|unicode|numerics|exceptions)/|^ProjectFortress/astgen/'),
         ('tools', r'^@(Shell\.java|repository|linker|tools|ant_tasks|fib_tests)|^bin/|build\.xml$|^ProjectFortress/')]
NAMES = [n for n, _ in PARTS]


def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True, errors='replace').stdout


def part(path):
    p = '@' + path[len(SRC):] if path.startswith(SRC) else path
    return next((n for n, rx in PARTS if re.search(rx, p)), 'tools')


# ---- the method that holds a line
WORD = r'(?!(?:return|else|new|throw|if|for|while|switch|case|catch|assert)\b)'
HEAD = {'java': re.compile(r'^\s+' + WORD + r'(?:@\w+\s+)*(?:(?:public|private|protected|static|final|abstract|synchronized|native|default)\s+|<[^>]*>\s*)*[\w.]+(?:<.*>)?(?:\[\])*\s+(\w+)\s*\([^;]*$|^\s*(?:(?:public|private|protected|static|final|abstract)\s+)+(\w+)\s*\([^;]*$|^\s*(?:(?:public|private|protected|static|final|abstract|sealed)\s+)*(?:class|interface|enum|record)\s+(\w+)'),
        'scala': re.compile(r'^\s*(?:(?:override|private|protected|final|implicit|lazy|abstract|sealed|case)(?:\[\w+\])?\s+)*(?:def|object|class|trait)\s+([^\s(\[:={]+)'),
        'fss': re.compile(r'^\s*(?:(?:abstract|override|private|getter|setter|value|native|test)\s+)*(?:(?:trait|object)\s+(\w+)|(opr\s*[^:=]*?\S)\s*(?::|=|$)|(coerce)\b|' + r'(?!(?:if|do|for|case|typecase|while|end|component|api|import|export|label|try|also|then|else|elif|extends|excludes|comprises|where)\b)([A-Za-z_]\w*)\s*(?:\[\\.*?\\\])?\()'),
        'tex': re.compile(r'^\s*\\(?:chapter|section|subsection|subsubsection|Trait|Method|entry)\*?\{([^}]*)')}
HEAD['fsi'] = HEAD['fss']


def holders(text, lines, ext):
    """The names of the innermost methods that hold these lines, each with how many of the lines it holds."""
    rx, t, got = HEAD.get(ext), text.split('\n'), collections.Counter()
    if not rx:
        return got
    at, stack = {}, []                                                   # one pass from the top: the open heads by their indent
    want = set(lines)
    for n, l in enumerate(t, 1):
        if l.strip():
            pad = len(l) - len(l.lstrip())
            m = rx.match(l)
            if ext == 'tex':
                stack = [(0, m[1])] if m else stack
            else:
                while stack and pad <= stack[-1][0] and (m or not l.strip().startswith(('}', ')', 'end', '{', '//', '*'))):
                    stack.pop()
                if m and (not stack or ext in ('scala', 'fss', 'fsi') or pad <= 12):
                    stack.append((pad, next(g for g in m.groups() if g)))
        if n in want and stack:
            at[n] = stack[-1][1]
    for n in lines:
        if n in at:
            got[at[n]] += 1
    return got


def touched(commit):
    """{path: [lines added, lines deleted, {method: lines}]} of a commit, for the files of the original tree that somebody wrote."""
    out, path = {}, None
    old, new = collections.defaultdict(list), collections.defaultdict(list)
    for l in git('show', '--format=', '-U0', '--no-renames', '--no-color', commit, '--', *TREE, *PROGRAMS).split('\n'):
        if l.startswith('diff --git '):
            path = l.split(' b/')[-1]
            path = None if MADE.search(path) else path
            if path:
                out[path] = [0, 0, {}]
        elif path and l.startswith('@@ '):
            a, n, b, m = (int(x) if x else 1 for x in re.match(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l).groups())
            old[path] += range(a, a + n)
            new[path] += range(b, b + m)
            out[path][0] += m
            out[path][1] += n
    for p, r in out.items():
        ext = p.rsplit('.', 1)[-1]
        if ext in HEAD and part(p) != 'tests':
            c = collections.Counter()
            for rev, L in ((commit + '^', old[p]), (commit, new[p])):
                c += holders(git('show', '%s:%s' % (rev, p)), L, ext) if L else {}
            r[2] = dict(c.most_common(60))
    return out


def ours(commit):
    """{an earlier commit of the revival: how many of its lines this commit deleted or rewrote}, in the code and the library, by git blame."""
    got, old, path = collections.Counter(), collections.defaultdict(list), None
    for l in git('show', '--format=', '-U0', '--no-renames', '--no-color', commit, '--', *TREE).split('\n'):
        if l.startswith('--- '):
            path = l[6:] if l.startswith('--- a/') and not MADE.search(l) and part(l[6:]) not in ('tests', 'specification') else None
        elif path and l.startswith('@@ '):
            a, n = re.match(r'@@ -(\d+)(?:,(\d+))?', l).groups()
            if n != '0':
                old[path].append((int(a), int(a) + int(n or 1) - 1))
    for p, L in old.items():
        for k in range(0, len(L), 200):
            for l in git('blame', '-s', '--abbrev=12', '--since=' + START, *(x for a, b in L[k:k + 200] for x in ('-L', '%d,%d' % (a, b))), commit + '^', '--', p).split('\n'):
                m = re.match(r'([0-9a-f]{12})\S* (?:\S+ +)?\d+\) (.*)', l)      # a line that the team wrote begins with ^
                if m and re.search(r'\w', m[2]) and not re.match(r'\s*(//|\*|/\*|\(\*|import )', m[2]):
                    got[m[1][:10]] += 1
    return got


# ---- which rung a commit is
@functools.lru_cache(None)
def commits():
    """{first ten digits: {"commit", "date", "subject", "body", "files"}} for each commit that changes the original tree, oldest first."""
    out = collections.OrderedDict()
    for c in git('log', '--reverse', '--since=' + START, '--no-merges', '--name-only', '--format=%x01%H%x02%cI%x02%s%x02%b%x03', 'main').split('\x01')[1:]:
        h, d, s, rest = c.split('\x02', 3)
        body, _, files = rest.partition('\x03')
        files = [f for f in files.split('\n') if f]
        if any(f.startswith(TREE) and not MADE.search(f) for f in files):
            out[h[:10]] = dict(commit=h[:10], date=d[:16], subject=s, body=body.strip(), files=files)
    return out


def known(h):
    """A commit by its hash, also one that a rung landed with and that leaves the original tree alone, as a change of the model program."""
    if h not in commits():
        t = git('show', '--name-only', '--format=%cI%x02%s%x02%b%x03', h)
        d, s, rest = t.split('\x02', 2)
        body, _, files = rest.partition('\x03')
        return dict(commit=h, date=d[:16], subject=s, body=body.strip(), files=files.split())
    return commits()[h]


@functools.lru_cache(None)
def full(h):
    """The first ten digits of a commit that is named by some of them, or None if main doesn't hold it."""
    f = next((c for c in commits() if c.startswith(h[:10]) or h.startswith(c)), None) or git('rev-parse', '--verify', '-q', h + '^{commit}').strip()[:10]
    return f if f and (f in commits() or subprocess.run(['git', '-C', REPO, 'merge-base', '--is-ancestor', f, 'main']).returncode == 0) else None


def table(batch):
    """{rung: (slug, [commits], what)} from the table in the batch's RECORD.md."""
    out, f = {}, X + 'compile-ladder/climb-batch-%s/RECORD.md' % batch
    for l in open(f) if os.path.exists(f) else ():
        m = re.match(r'\|(?: \d+ \|)? ([A-Z]+[0-9]*)\b(?:, |[^|]*\| )?([^|]*?)(?: \| )?`(rung-[\w-]+)` \|(.*)\|\s*$', l)
        c = [h for h in map(full, re.findall(r'`([0-9a-f]{7,40})`', m[4].split('|')[-1])) if h] if m else []
        if c:
            out.setdefault(m[1], (m[3], c, m[2].strip()))
    return out


@functools.lru_cache(None)
def said():
    """{(batch, rung): [commits]} by what the commits' messages say; the first rung that a message names counts."""
    out = collections.defaultdict(list)
    for h, c in commits().items():
        m = re.search(r"[Cc]limb batch ([\w.]+?)(?:,|'s)? (?:run \d+,? )?rung ([A-Z]\d?)\b", c['subject'] + '\n' + c['body'])
        if m and not re.match(r"Fold the review|Climb batch \S+('s| repair|,? the judge|: the)|The nineteen source files", c['subject']):
            out[m[1], m[2]].append(h)
    return out


def section(batch, rung):
    """(path, first line, text) of the plan's section on a rung: in the batch's own record, or in that of the batch whose later run it is."""
    for b in (batch, re.sub(r'(?<=\d)[a-z]$', '', batch)):
        f = X + 'coordinator/CLIMB-BATCH-%s.md' % b
        if os.path.exists(f):
            L = open(f).read().split('\n')
            best = None
            for n, l in enumerate(L):
                m = re.match(r'(#{2,4}) (?:Rung )?%s(?=[.,: ])' % re.escape(rung), l)
                if m:
                    e = next((k for k in range(n + 1, len(L)) if re.match(r'#{1,%d} ' % len(m[1]), L[k])), len(L))
                    t = '\n'.join(L[n:e])
                    best = max(best or ('', 0, ''), (f, n + 1, t), key=lambda x: len(x[2]))
            if best:
                return best
    return None


def told(batch, rung, slug):
    """The sections of the batch's RECORD.md on a rung: [(line, text)]."""
    f = X + 'compile-ladder/climb-batch-%s/RECORD.md' % batch
    L = open(f).read().split('\n') if os.path.exists(f) else []
    out = []
    for n, l in enumerate(L):
        m = re.match(r'(#{2,4}) ', l)
        if m and (re.match(r'#{2,4} (?:Rung )?%s(?=[.,: ]+(?:\(|`|$|the ))' % re.escape(rung), l) or slug and '`%s`' % slug in l):
            e = next((k for k in range(n + 1, len(L)) if re.match(r'#{1,%d} ' % len(m[1]), L[k])), len(L))
            out.append((n + 1, '\n'.join(L[n:e])))
    return out


def rel(path):
    return path.replace(REPO, '')


def batches():
    """The batches in the order in which they landed: [(batch, {rung: what is known})]. The study of 31 December has each rung until batch 46
    with its title and kind; a later batch has its rungs from its own record."""
    early, out = json.load(open(HERE + 'early.json')), collections.OrderedDict()
    for r in csv.DictReader(open(STUDY), delimiter='\t'):
        b = early['names'].get(r['batch'], r['batch'].split(',')[0])
        out.setdefault(b, collections.OrderedDict())[r['rung']] = dict(title=r['title'], kind=r['kind'], landed=r['outcome'])
    for f in glob.glob(X + 'compile-ladder/climb-batch-*/RECORD.md'):
        b = f.split('climb-batch-')[1].split('/')[0]
        for k, (slug, c, what) in table(b).items():
            out.setdefault(b, collections.OrderedDict()).setdefault(k, dict(title=what or slug[5:].replace('-', ' '), kind=None, landed='landed'))
    hand = {(full(h) or h): k for k, L in early['commits'].items() for h in L}
    for b, R in out.items():
        T = table(b)
        for k, r in R.items():
            r['commits'] = [full(h) or h for h in early['commits'].get('%s/%s' % (b, k), [])] or T.get(k, (0, []))[1] or said().get((b, k), []) if r['landed'].startswith('landed') else []
            if k in T:                                                   # a commit that says it is the rung's, beside the one of the table
                more = {h for h in said().get((b, k), []) if len(said()[b, k]) > 1 and hand.get(h, '%s/%s' % (b, k)) == '%s/%s' % (b, k)}
                r['commits'] = sorted(set(r['commits']) | more, key=lambda h: known(h)['date'])
    return out


def units():
    """{batch: {"rungs": {...}, "beside": [commits]}}: what no rung brought lies with the batch that was landing then, or by month."""
    B, C, order = batches(), commits(), list(commits())
    of = {h: b for b, R in B.items() for r in R.values() for h in r['commits']}
    ends = {}                                                            # a batch lands from its first rung's commit to the gate's tables
    for b, R in B.items():
        at = [order.index(h) for r in R.values() for h in r['commits'] if h in C]
        if at and os.path.isdir(X + 'compile-ladder/climb-batch-' + b):
            t = git('log', '--diff-filter=A', '--format=%cI', '--', *('explorations/compile-ladder/climb-batch-%s/%s' % (b, f) for f in ('gate/summary.txt', 'RECORD.md'))).split('\n')
            ends[b] = C[order[min(at)]]['date'], max([x[:16] for x in t if x] + [C[order[max(at)]]['date']])
    out = {b: dict(rungs=R, beside=[]) for b, R in B.items()}
    for h, c in C.items():
        if h in of or NOISE.match(c['subject']):
            continue
        m = re.search(r'[Cc]limb batch (\w+(?:\.\d\w*)?)', c['subject'])
        b = m[1] if m and m[1] in out else next((b for b, (lo, hi) in ends.items() if lo <= c['date'] <= hi), None) or 'beside ' + c['date'][:7]
        out.setdefault(b, dict(rungs={}, beside=[]))['beside'].append(h)
    when = lambda b: min([order.index(h) for r in out[b]['rungs'].values() for h in r['commits'] if h in C] + ([order.index(h) for h in out[b]['beside']] if not out[b]['rungs'] else []) or [10 ** 6])
    return collections.OrderedDict((b, out[b]) for b in sorted(out, key=when))


def cite(text, letter):
    return sorted({int(n) for m in re.finditer(r'\b%s-(\d+)\b' % letter, text) for n in [m[1]]})


def own_folder(hashes, plan):
    """The rung's folder under compile-ladder/, where its record has no table: the one with most new files in its commits, of those that the plan
    names if it names any. A commit can also touch another rung's folder, to correct a line there."""
    n = collections.Counter(m[1] for h in hashes for f in git('show', '--format=', '--name-only', '--diff-filter=A', h, '--', 'explorations/compile-ladder/').split('\n') for m in [re.match(r'explorations/compile-ladder/(rung[\w-]*)/', f)] if m)
    named = [k for k in n if k in plan]
    return max(named or n, key=lambda k: n[k], default=None)


def unit(name, title, kind, landed, hashes, batch, rung):
    files = collections.OrderedDict()
    for h in hashes:
        for p, (a, d, M) in touched(h).items():
            o = files.setdefault(p, [0, 0, collections.Counter()])
            o[0] += a
            o[1] += d
            o[2].update(M)
    over = collections.Counter()
    for h in hashes:
        over.update({k: n for k, n in ours(h).items() if k not in hashes})
    s = section(batch, rung) if rung else None
    slug = ((table(batch).get(rung) or [None])[0] or own_folder(hashes, s[2] if s else '')) if rung else None
    folder = X + 'compile-ladder/%s/' % slug
    text = (s[2] if s else '') + ' '.join(known(h)['body'] for h in hashes)
    src = dict(plan='%s:%d' % (rel(s[0]), s[1]) if s else None, report=rel(folder + 'REPORT.md') if slug and os.path.exists(folder + 'REPORT.md') else None,
               record=['explorations/compile-ladder/climb-batch-%s/RECORD.md:%d' % (batch, n) for n, _ in told(batch, rung, slug)] if rung else [])
    return dict(unit=name, title=title, kind=kind, landed=landed, date=known(hashes[-1])['date'][:10] if hashes else None, commits=hashes, subject=known(hashes[0])['subject'] if hashes else None, slug=slug,
                sources={k: v for k, v in src.items() if v}, rows=cite(text, 'R'), decisions=cite(text + (open(folder + 'REPORT.md').read() if 'report' in src and src['report'] else ''), 'P'), over=dict(over.most_common(12)),
                files={p: [a, d, dict(M.most_common(40))] for p, (a, d, M) in sorted(files.items(), key=lambda x: -x[1][0] - x[1][1]) if part(p) != 'tests'},
                tests=sorted({os.path.basename(p).rsplit('.', 1)[0] for p in files if part(p) == 'tests'}))


def plan_of(batch):
    return next((rel(p) for p in (X + 'coordinator/CLIMB-BATCH-%s.md' % b for b in (batch, re.sub(r'(?<=\d)[a-z]$', '', batch))) if os.path.exists(p)), None)


def path(batch):
    return LENS + batch.replace(' ', '-') + '.json'


def write(batch, u):
    old = json.load(open(path(batch))) if os.path.exists(path(batch)) else {}
    read = {x['unit']: x for x in old.get('units', [])}
    todo = [('%s/%s' % (batch, k), r['title'], r['kind'], r['landed'], r['commits'], batch, k) for k, r in u['rungs'].items()] + [('+' + h, commits()[h]['subject'], None, 'landed', [h], batch, None) for h in u['beside']]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        got = list(pool.map(lambda t: unit(*t), todo))
    for x in got:
        x.update({k: v for k, v in read.get(x['unit'], {}).items() if k == 'mended'}, changes=read.get(x['unit'], {}).get('changes'))
    f = X + 'reviews/batch-%s-review.md' % batch
    record = X + 'compile-ladder/climb-batch-%s/RECORD.md' % batch
    d = dict(batch=batch, theme=old.get('theme'), by=old.get('by'), sources={k: p for k, p in (('plan', plan_of(batch)), ('record', rel(record)), ('review', rel(f))) if p and os.path.exists(REPO + p)}, units=got)
    os.makedirs(LENS, exist_ok=True)
    dump(path(batch), d)
    return d


def shown(x, pad=0):
    """JSON with what fits on a line on one line, so that git shows a change of the lens as a change of few lines."""
    t = json.dumps(x, ensure_ascii=False)
    if not isinstance(x, (dict, list)) or len(t) + pad <= 170:
        return t
    a, b = '{}' if isinstance(x, dict) else '[]'
    rows = [json.dumps(k, ensure_ascii=False) + ': ' + shown(v, pad + 1) for k, v in x.items()] if a == '{' else [shown(v, pad + 1) for v in x]
    return a + '\n' + ',\n'.join(' ' * (pad + 1) + r for r in rows) + '\n' + ' ' * pad + b


def dump(name, d):
    t = shown(d)
    assert json.loads(t) == d
    with open(name + '.tmp', 'w') as f:
        f.write(t + '\n')
    os.replace(name + '.tmp', name)


def faults():
    """lens/faults.json: {row of the gap ledger: {commit: lines}}, whose of our commits wrote the faulty lines. The study of the ledger's gaps
    (ledger-origins-2026-12-28) found the lines of each row that was on file until 29 December; git blame tells who wrote them."""
    import gzip
    D = X + 'coordinator/process-engineering/ledger-origins-2026-12-28/evidence/'
    ours_ = {r['row'] for r in csv.DictReader(open(D + 'rows.tsv'), delimiter='\t') if r['blame'] in ('revival', 'both')}
    todo = [d for d in map(json.loads, gzip.open(D + 'rows-evidence.jsonl.gz', 'rt')) if str(d['row']) in ours_]

    def one(d):
        got = collections.Counter()
        for x in d['source']:
            f, _, l = x['cite'].partition(':')
            if (x.get('by') or {}).get('revival') and re.fullmatch(r'\d+(-\d+)?', l):
                a, _, b = l.partition('-')
                for y in git('blame', '-s', '--abbrev=12', '--since=' + START, '-L', '%s,%s' % (a, b or a), x['at'], '--', f).split('\n'):
                    m = re.match(r'([0-9a-f]{12})\S* (?:\S+ +)?\d+\) .*\w', y)
                    got.update([m[1][:10]] if m else [])
        return d['row'], dict(got.most_common(4))
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        out = {str(n): c for n, c in pool.map(one, todo) if c}
    dump(LENS + 'faults.json', out)
    print('%d rows, %d with the commits that wrote their faulty lines' % (len(todo), len(out)))


def check():
    U, bad = units(), []
    n = collections.Counter(h for u in U.values() for h in [h for r in u['rungs'].values() for h in r['commits']] + u['beside'])
    bad += ['%s stands in %d units' % x for x in n.items() if x[1] > 1]
    bad += ['%s in no unit: %s' % (h, c['subject']) for h, c in commits().items() if h not in n and not NOISE.match(c['subject'])]
    bad += ['%s/%s landed, and no commit is known' % (b, k) for b, u in U.items() for k, r in u['rungs'].items() if r['landed'].startswith('landed') and not r['commits']]
    print('%d batches and stretches, %d rungs, %d other commits; %d commits in all' % (len(U), sum(len(u['rungs']) for u in U.values()), sum(len(u['beside']) for u in U.values()), len(commits())))
    print('\n'.join(bad) or 'every commit is in one unit, and every landed rung has its commit')
    return bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--check']:
        sys.exit(bool(check()))
    if a == ['--faults']:
        sys.exit(faults())
    if a and a[0].startswith('-'):
        sys.exit(__doc__)
    U = units()
    for b in a or U:
        d = write(b, U[b])
        print('%s: %d units, %d files' % (b, len(d['units']), sum(len(x['files']) for x in d['units'])))
