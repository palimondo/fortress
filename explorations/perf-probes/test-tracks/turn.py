#!/usr/bin/env python3
"""turn.py: makes the rungs of the probe test-tracks again on a later main, and says what is left for a person.
Run it in a worktree of that main that is built, on a branch of its own, with nothing uncommitted.  TURN_MAIN names
another later tree than origin/main, for a trial.

    turn.py              take, respell, build and run, below, in this order
    turn.py take [G|T|H] git cherry-pick -x of the commits that commits.txt names, for one rung or for all.  Git places
                         each change by the text around it.  A file that it cannot place stays with conflict marks, and
                         the script prints it and stops: mend it, `git add`, `git cherry-pick --continue`, start again.
                         A commit that is there already is passed over.
    turn.py respell      in the test files that main has added or changed since commits.txt's `start`: makes the changes
                         of RULES, and prints for a person what LOOK matches.
    turn.py build        ant compileAll: the rungs change the harness, which is Java.
    turn.py run [TEST..] the tests that these files reach, or the named ones, in one JVM against the one library.  For
                         each that fails it prints what the harness said, and which of the cases below it looks like.
                         It exits 1 if one fails.
    turn.py promote TEST..  moves a test whose failure the one library ends to one_library_tests/, as a plain test
                         (git mv; without XXX; link, run, PASS), with what it imports beside it; its companion that
                         only links goes.  Where another test needs that import too, it says so and moves nothing.
    turn.py table LOG..  writes table.tsv: what became of each test file of the start commit, with its verdict in the
                         logs of the tracks' runs.  It stops if a file is not accounted for.

A TEST is a .test file, with its folder or, where only one folder has it, without.  test_turn.py beside this holds the tests.

The cases of a test that fails against the one library, and what to do:
  gone       an XXX that passes, or that is refused no longer: `turn.py promote`; its row keeps its gap until the
             prelude goes (reproducer `none`).  If the gap stands in another form, respell the program so that it shows it.
  message    the expected text differs in a name or a rendering of the library: respell the key.
  name       a name of the prelude's: respell it, see RULES and LOOK.
  prelude    the program tests the prelude itself: git mv to prelude_tests/, which goes with it.
  key        the harness reads no such key: it is misspelt, or belongs to a step that the file does not ask for.
"""
import collections, glob, io, os, re, subprocess, sys, tarfile

HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True, check=True).stdout.strip()
PF = os.path.join(ROOT, 'ProjectFortress')
TURNED = ['compiler_tests', 'parser_tests', 'library_tests', 'other_compiler_tests']   # the folders of the three tracks
ONE, PRELUDE = 'one_library_tests', 'prelude_tests'
STEPS = ['parse', 'disambiguate', 'desugar', 'grammar', 'typecheck', 'compile', 'link', 'run', 'unparse', 'api']


def git(*args, check=True):
    r = subprocess.run(['git', '-C', ROOT] + list(args), capture_output=True, text=True)
    if check and r.returncode: sys.exit('git %s: %s' % (' '.join(args), r.stderr.strip()))
    return r.stdout


# ---- The test files: keys, programs, and the files of the folder that these import. -----------------------------------

def props(text):
    """A .test file's keys: a Java property file, a value continued over a line that ends in a backslash."""
    lines, acc = [], None
    for l in text.split('\n'):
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


STMT = re.compile(r'\b(?:import|export)\b(.*?)(?=\n\s*\n|\bimport\b|\bexport\b|\n\s*(?:component|api|trait|object|end|run|opr|var|value|private)\b|\Z)', re.S)
stem = lambda f: re.sub(r'\.(fss|fsi|test)$', '', f)


class Folder:
    """A test folder at a commit, or as it lies in the tree (commit None)."""
    def __init__(self, d, commit=None):
        self.d, self.commit, self.memo = d, commit, {}
        p = 'ProjectFortress/' + d + '/'
        if commit:
            tar = subprocess.run(['git', '-C', ROOT, 'archive', commit, '--', p], capture_output=True, check=True).stdout
            with tarfile.open(fileobj=io.BytesIO(tar)) as t:
                self.texts = {m.name[len(p):]: t.extractfile(m).read().decode('utf-8', 'replace') for m in t if m.isfile()}
            self.files = list(self.texts)
        else:
            self.files = [os.path.relpath(f, PF + '/' + d) for f in glob.glob(PF + '/' + d + '/**/*', recursive=True) if os.path.isfile(f)]
        self.srcs = collections.defaultdict(list)
        for f in self.files:
            if f.endswith(('.fss', '.fsi')): self.srcs[stem(f)].append(f)

    def text(self, f):
        if self.commit: return self.texts[f]
        return open('%s/%s/%s' % (PF, self.d, f), errors='replace').read()

    def deps(self, f):
        if f in self.memo: return self.memo[f]
        t = strip_comments(self.text(f))
        found = set()
        for b in STMT.findall(t) + re.findall(r'\bapi\s+[\w.]+\s+comprises\s*\{([^}]*)\}', t):
            if b.lstrip().startswith('java'): continue
            for tok in re.findall(r'[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)*', b):
                parts = tok.split('.')
                for k in range(len(parts), 0, -1):
                    p = '.'.join(parts[:k])
                    if p in self.srcs:
                        if p != stem(f): found.add(p)
                        break
        self.memo[f] = found
        return found

    def tests(self):
        """Each test file: its keys, its steps, and the files of the folder that it needs, itself among them."""
        out = {}
        for f in sorted(x for x in self.files if x.endswith('.test')):
            p = props(self.text(f))
            progs = p.get('tests', '').split() or [f[:-5]]
            seen, todo = set(), [stem(q) for q in progs if stem(q) in self.srcs]
            while todo:
                s = todo.pop()
                if s in seen: continue
                seen.add(s)
                for x in self.srcs[s]: todo += [y for y in self.deps(x) if y not in seen]
            out[self.d + '/' + f] = dict(props=p, progs=progs, steps=[s for s in STEPS if s in p],
                                         own={self.d + '/' + f} | {self.d + '/' + x for s in seen for x in self.srcs[s]})
        return out


def place(test):
    """A test file as the harness takes it, folder/X.test."""
    test = re.sub(r'^(.*/)?ProjectFortress/', '', test)
    at = [d + test for d in ([''] if '/' in test else [d + '/' for d in TURNED + [ONE, PRELUDE]]) if os.path.isfile('%s/%s%s' % (PF, d, test))]
    if len(at) != 1: sys.exit('%s: %s' % (test, 'in more than one folder, ' + ', '.join(at) if at else 'no such test file'))
    return at[0]


def promote(test):
    """A gone failure: its program and its test file to one_library_tests/ under the name without XXX."""
    test = place(test)
    d, f = test.split('/')
    tests = Folder(d).tests()
    prog, name = tests[test]['progs'][0], re.sub('^XXX', '', f[:-5])
    beside = sorted(tests[test]['own'] - {test, '%s/%s.fss' % (d, prog)})
    for x in [name + '.fss', name + '.test'] + [b.split('/', 1)[1] for b in beside]:
        if os.path.exists('%s/%s/%s' % (PF, ONE, x)): sys.exit('%s/%s is there already' % (ONE, x))
    same = [t for t, v in tests.items() if t != test and v['progs'] == [prog]]
    links = [t for t in same if tests[t]['steps'] == ['link']]              # the companion that only links the same program
    for t, v in tests.items():
        shared = v['own'].intersection(beside)
        if shared and t not in [test] + links:
            sys.exit('%s stays: %s needs %s too. Take the XXX off where it is, or copy what it imports.' % (test, t, ', '.join(sorted(shared))))
    for t in links: git('rm', '-q', '-f', 'ProjectFortress/' + t)
    for t in same:
        if t not in links: print('left: %s names the same program' % t)
    for b in beside: git('mv', 'ProjectFortress/' + b, 'ProjectFortress/%s/%s' % (ONE, b.split('/', 1)[1]))
    for ext in ('.fss', '.test'):
        git('mv', 'ProjectFortress/%s/%s%s' % (d, prog if ext == '.fss' else f[:-5], ext), 'ProjectFortress/%s/%s%s' % (ONE, name, ext))
    p = '%s/%s/%s.fss' % (PF, ONE, name)
    src = re.sub(r'\b%s\b' % re.escape(prog), name, open(p).read())
    open(p, 'w').write(src)
    open(p[:-4] + '.test', 'w').write('tests=%s\nlink\nrun\nrun_out_contains=PASS\n' % name)
    print('%s/%s.test%s' % (ONE, name, '' if 'PASS' in src else '   prints no PASS: it needs an assertion'))


# ---- The rungs' commits. ----------------------------------------------------------------------------------------------

def commits():
    """commits.txt: `start` and `verified`, each a commit; and for each rung its commits, in order."""
    d = {}
    for l in open(HERE + '/commits.txt'):
        w = l.split('#')[0].split()
        if w: d[w[0]] = w[1:]
    return d


def take(rungs):
    if git('status', '--porcelain', '--untracked-files=no').strip(): sys.exit('take: there are uncommitted changes')
    c = commits()
    there = git('log', '--format=%H %B', '%s..HEAD' % c['start'][0])
    for r in rungs or [k for k in c if len(k) == 1]:
        for h in c[r]:
            if h in there: print('%s %s is there' % (r, h[:10])); continue
            p = subprocess.run(['git', '-C', ROOT, 'cherry-pick', '-x', h], capture_output=True, text=True)
            if p.returncode:
                left = git('diff', '--name-only', '--diff-filter=U').split()
                print('%s %s: git could not place these %d files; mend them, `git add`, `git cherry-pick --continue`:' % (r, h[:10], len(left)))
                sys.exit('\n'.join(left) or p.stderr)
            print('%s %s taken' % (r, git('log', '-1', '--format=%h %s').strip()))


# ---- What main has added or changed since the start commit. -----------------------------------------------------------

RULES = [  # what, by what; in programs and, where the text has it, in .test files
    (r'\bimport CompilerSystem\b', 'import System'),
    (r'\bCompilerBuiltin\.Exception\b', 'FortressLibrary.Exception'),
    (r'\bmakeCharacter\(', 'char('),
    (r'\bCharacter\b', 'Char'),
    (r'\bNothingObject\[', 'Nothing['),
    (r'\bGeneratorZZ32\b', r'Generator[\\ZZ32\\]'),
    (r'\.asRR64\(\)', '.asRR64'),
    (r'\):\s*JavaString\b', '):String'),                       # a helper's result
]
LOOK = [  # what the rules cannot decide, and how the branch did it
    (r'\bJavaString\b|\.asJavaString\b', "a helper's string parameter is a FlatString: see flat in NativeHelperFamilyStringCompiled"),
    (r'\b(StringVector|ZZ32Vector|makeStringVector|makeZZ32Vector)\b', "the prelude's own vector: to prelude_tests/, or an array"),
    (r'\bCompiler(Builtin|Library|Algebra|System)\b', 'the components of the one library are FortressLibrary, FortressBuiltin, System'),
    (r'\.substring\(', 'a string takes a range: s[lo#n]'),
    (r'\bnanoTime\(\)', 'gives a ZZ64, not an RR64'),
    (r'<<|>>', "the shifts are LSHIFT and RSHIFT"),
    (r'\bNothing\b(?!\[)', 'Nothing has a static argument'),
    (r'_(equals|contains|matches)=.*=/=', 'assert prints a string by its class, as J5/0:text: a _WImatches key'),
    (r'^import .*\bexcept\b', 'the component that declares the name is another'),
]


def changed():
    """The test files of the turned folders that main has added or changed since `start`, as they are named now."""
    start, main = commits()['start'][0], git('merge-base', 'HEAD', os.environ.get('TURN_MAIN', 'origin/main')).strip()
    out = git('diff', '--name-only', '--diff-filter=AM', '--no-renames', start, main, '--', *['ProjectFortress/' + d for d in TURNED])
    return [f[len('ProjectFortress/'):] for f in out.split() if os.path.exists(ROOT + '/' + f)]


def respell():
    files = changed()
    for f in files:
        if not f.endswith(('.fss', '.fsi', '.test')): continue
        old = new = open('%s/%s' % (PF, f), encoding='utf-8').read()
        for a, b in RULES: new = re.sub(a, b, new)
        if new != old: open('%s/%s' % (PF, f), 'w', encoding='utf-8').write(new)
        look = collections.defaultdict(list)
        for i, (o, n) in enumerate(zip(old.split('\n'), new.split('\n')), 1):
            if o != n: print('made  %s:%d: %s' % (f, i, n.strip()[:160]))
            for a, why in LOOK:
                if re.search(a, n): look[why].append('%d: %s' % (i, n.strip()[:160])); break
        for why, at in look.items():
            print('LOOK  %s: %s\n        %s%s' % (f, why, '\n        '.join(at[:3]), '\n        and %d more lines' % (len(at) - 3) if len(at) > 3 else ''))
    print('%d test files are new or changed since the start commit' % len(files))
    return files


# ---- Runs. ------------------------------------------------------------------------------------------------------------

CASE = re.compile(r'(?:^|[\s.EF])(%s) (?:/\S*/ProjectFortress/)?((?:%s)/\S+)(.*)$' % ('|'.join(STEPS), '|'.join(TURNED + [ONE, PRELUDE])))


def cases(lines):
    """(step, program) -> what the harness printed for it."""
    out, key = {}, None
    for l in lines:
        l = re.sub(r'^\s*\[junit\] ?', '', l.rstrip('\n'))
        m = CASE.search(l)
        if m and not l.startswith(' ' * 4): key = m.group(1), m.group(2); out[key] = [m.group(3)]
        elif re.match(r'Time: |FAILURES|OK \(|There w|Tests run:', l): key = None
        elif key: out[key].append(l)
    return {k: '\n'.join(v) for k, v in out.items()}


BAD = re.compile(r'UNEXPECTED|Missing expected|Did not see expected|did not satisfy|Did not satisfy|Failed to satisfy|^\s*FAIL$|in an XXX test', re.M)


def verdict(case, text):
    step, prog = case
    if not BAD.search(text): return 'ok'
    if re.search(r'Missing expected|Did not see expected', text): return 'gone'
    if step != 'run' and re.match(r'\s*Saw failure, but did not satisfy', text): return 'gone'      # nothing was refused, so its key found nothing
    if step == 'run' and prog.split('/')[-1].startswith('XXX') and 'PASS' in text and not re.search(r'FAIL|Exception|Error', text): return 'gone'
    if re.search(r'Could not load', text): return 'name'            # it did not link
    if re.search(r'atisfy', text): return 'message'
    return 'name'


def java():
    env = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', '_JAVA_OPTIONS')}
    env.setdefault('JAVA_HOME', '/usr/lib/jvm/java-25-openjdk-amd64')
    return dict(env, PATH=env['JAVA_HOME'] + '/bin:' + env['PATH'], FORTRESS_HOME=ROOT)


def build():
    p = subprocess.run(['ant', 'compileAll'], cwd=ROOT, env=java(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
    if p.returncode: sys.exit(p.stdout[-3000:])
    print('built')


def run(tests):
    if not tests:
        c = set(changed())
        tests = sorted(t for d in TURNED for t, v in Folder(d).tests().items() if v['own'] & c)
    if not tests: print('no test to run'); return
    env = dict(java(), FORTRESS_LIBRARY='one', FORTRESS_THREADS='4', JAVA_FLAGS='-Xmx3g -Xss64m')
    print('%d test files in one JVM: the first compile of the library takes minutes' % len(tests), flush=True)
    p = subprocess.run([ROOT + '/bin/fortress', 'junit'] + tests, cwd=PF, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
    if failures(p.stdout): sys.exit(1)


def failures(out):
    """Prints each failing case of a run's output, and the harness's own count of them, and says whether there are any."""
    bad = 0
    for (step, prog), text in cases(out.split('\n')).items():
        v = verdict((step, prog), text)
        if v == 'ok': continue
        bad += 1
        said = [l[:200] for l in text.strip().split('\n') if not re.match(r'\s+at |.*Picked up _JAVA_OPTIONS|F?$', l)]
        print('\n%-8s %s %s\n    %s' % (v, step, prog, '\n    '.join(said[-6:] if v == 'message' else said[:8])))
    for file, keys in sorted(set(re.findall(r'(\S+\.test): nothing reads (.*)', out))):
        bad += 1
        print('\n%-8s %s: nothing reads %s' % ('key', re.sub('.*/ProjectFortress/', '', file), keys))
    count = re.findall(r'OK \(\d+ tests?\)|Tests run:.*|$', out)[0]
    print('\n%s; %d cases to look at' % (count or 'no suite ran:\n' + out[-600:], bad))
    return bad or not count.startswith('OK')


# ---- What became of each test file. ------------------------------------------------------------------------------------

def table(logs):
    c = commits()
    start, end = c['start'][0], c['verified'][0]
    seen = {}
    for l in logs: seen.update({k: (verdict(k, t), re.sub(r'\.log$', '', os.path.basename(l))) for k, t in cases(open(l, errors='replace')).items()})
    tree = lambda d, h: {x[len('ProjectFortress/'):] for x in git('ls-tree', '-r', '--name-only', h, '--', 'ProjectFortress/' + d).split('\n') if x}
    now = {f for d in TURNED + [ONE, PRELUDE] for f in tree(d, end)}
    blob = lambda h: dict((l.split('\t')[1][len('ProjectFortress/'):], l.split()[2]) for l in git('ls-tree', '-r', h, '--', 'ProjectFortress').split('\n') if l)
    b0, b1 = blob(start), blob(end)
    tests = {t: v for d in TURNED + [ONE, PRELUDE] for t, v in Folder(d, end).tests().items()}
    before = {o for d in TURNED for v in Folder(d, start).tests().values() for o in v['own']}
    of = collections.defaultdict(list)
    for t, v in tests.items():
        for o in v['own']: of[o].append(t)

    def ran(t):
        """The verdict of a .test file: each of its steps on each of its programs, in the logs."""
        v, d = tests[t], t.split('/')[0]
        got = [seen.get((s, '%s/%s' % (d, p)), ('not run', '')) for p in v['progs'] for s in v['steps']]
        bad = [g for g in got if g[0] != 'ok']
        return ('%d of %d cases not ok' % (len(bad), len(got)) if bad else 'ok'), len(got)

    rows, count = [], collections.Counter()
    for f in sorted(f for d in TURNED for f in tree(d, start)):
        d, name = f.split('/', 1)
        plain = '%s/%s' % (ONE, re.sub('^XXX', '', name))
        if f in now: to, what = f, 'as it was' if b0[f] == b1[f] else 'respelled'
        elif PRELUDE + '/' + name in now: to, what = PRELUDE + '/' + name, 'to the prelude\'s folder'
        elif plain in now and plain not in b0: to, what = plain, 'its failure is gone: a plain test of the one library'
        elif f.endswith('.test'): to, what = '', 'it only linked a program that moved, whose test links it now'
        else: to, what = '', ''
        if not what: sys.exit('not accounted for: ' + f)
        use = sorted(of.get(to, []))
        res = {ran(t)[0] for t in use}
        if to and not use and f in before: sys.exit('no test reaches it any longer: ' + f)
        how = 'ok' if res == {'ok'} else '; '.join(sorted(res)) if res else '' if not to else 'no test reaches it, nor did one before'
        rows.append((f, what, to if to != f else '', ' '.join(t.split('/')[1] for t in use[:3]) + (' and %d more' % (len(use) - 3) if len(use) > 3 else ''), how))
        count[what, how] += 1
    if len(rows) != len({r[0] for r in rows}): sys.exit('a file stands twice')
    with open(HERE + '/table.tsv', 'w') as o:
        o.write('test file at the start commit\twhat became of it\twhere it is now, if elsewhere\tthe .test files that take it in\tin the tracks\' runs\n')
        for r in rows: o.write('\t'.join(r) + '\n')
    for (what, how), n in sorted(count.items()): print('%5d  %s; %s' % (n, what, how or '-'))
    print('%5d  files of the start commit, of which %d .test files' % (len(rows), sum(r[0].endswith('.test') for r in rows)))


if __name__ == '__main__':
    verb, rest = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('', [])
    if verb == '': take([]); respell(); build(); run([])
    elif verb == 'take': take(rest)
    elif verb == 'respell': respell()
    elif verb == 'build': build()
    elif verb == 'run': run([place(t) for t in rest])
    elif verb == 'promote': [promote(t) for t in rest]
    elif verb == 'table': table(rest)
    else: sys.exit(__doc__)
