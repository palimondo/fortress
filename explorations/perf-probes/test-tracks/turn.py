#!/usr/bin/env python3
"""turn.py: makes the two rungs of the probe test-tracks again on a later main, and says what is left for a person.
Run it in a worktree of that main that is built (seed-worktree.sh), on a branch of its own, with no uncommitted change.

    turn.py              all of the below, in this order: take, respell, run
    turn.py take [G|T]   git cherry-pick -x of the commits that commits.txt names, for one rung or for both.  Git places
                         each change by the text around it.  A file that it cannot place stays with conflict marks, and
                         the script prints it and stops: mend it, `git add`, `git cherry-pick --continue`, start again.
    turn.py respell      the test files that are new or changed since commits.txt's `verified` commit: the changes of
                         RULES are made in them, and each line that LOOK matches is printed for a person.
    turn.py run [TEST..] these test files, or the named ones, in one JVM against the one library.  For each that fails
                         it prints what the test pins, what came, and which of the cases below it is.
    turn.py promote TEST..  moves a test whose failure the one library ends to one_library_tests/, as a plain test
                         (git mv; without XXX; link, run, PASS); its companion that only links goes.
    turn.py table [LOG..]   writes table.tsv: what became of each test file of the start commit, with its verdict in the
                         logs of the tracks' runs.  It stops if a file is missing or the counts do not add up.

The cases of a test that fails against the one library, and what to do:
  gone       an XXX that passes, or no longer meets its refusal: `turn.py promote`; its row keeps its gap until the
             prelude goes (reproducer `none`).  If the gap stands in another form, respell the program so that it shows it.
  message    the expected text differs only in a name or a rendering of the library: respell the key.
  name       a name of the prelude's: respell it, see RULES and LOOK.
  prelude    the program tests the prelude itself: git mv to prelude_tests/, which goes with it.
"""
import collections, csv, glob, os, re, subprocess, sys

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
            self.files = [l[len(p):] for l in git('ls-tree', '-r', '--name-only', commit, '--', p).splitlines()]
        else:
            self.files = [os.path.relpath(f, PF + '/' + d) for f in glob.glob(PF + '/' + d + '/**/*', recursive=True) if os.path.isfile(f)]
        self.srcs = collections.defaultdict(list)
        for f in self.files:
            if f.endswith(('.fss', '.fsi')): self.srcs[stem(f)].append(f)

    def text(self, f):
        if self.commit: return git('show', '%s:ProjectFortress/%s/%s' % (self.commit, self.d, f))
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


def promote(test):
    """A gone failure: its program and its test file to one_library_tests/ under the name without XXX."""
    d, f = test.split('/')
    keys = props(open('%s/%s' % (PF, test)).read())
    prog, name = keys.get('tests', f[:-5]).split()[0], re.sub('^XXX', '', f[:-5])
    for ext in ('.fss', '.test'):
        if os.path.exists('%s/%s/%s%s' % (PF, ONE, name, ext)): sys.exit('%s/%s%s is there already' % (ONE, name, ext))
    for t in glob.glob('%s/%s/*.test' % (PF, d)):              # the companion that only links the same program
        k = props(open(t).read())
        if t.endswith('/' + f) or k.get('tests', os.path.basename(t)[:-5]).split() != [prog]: continue
        if [s for s in STEPS if s in k] == ['link']: git('rm', '-q', '-f', t)
        else: print('left: %s names the same program' % os.path.relpath(t, PF))
    for ext in ('.fss', '.test'):
        git('mv', 'ProjectFortress/%s/%s%s' % (d, prog if ext == '.fss' else f[:-5], ext), 'ProjectFortress/%s/%s%s' % (ONE, name, ext))
    p = '%s/%s/%s.fss' % (PF, ONE, name)
    src = re.sub(r'\b%s\b' % re.escape(prog), name, open(p).read())
    open(p, 'w').write(src)
    open(p[:-4] + '.test', 'w').write('tests=%s\nlink\nrun\nrun_out_contains=PASS\n' % name)
    print('%s/%s.test%s' % (ONE, name, '' if 'PASS' in src else '   prints no PASS: it needs an assertion'))


if __name__ == '__main__':
    if sys.argv[1:2] == ['promote']:
        for t in sys.argv[2:]: promote(t)
