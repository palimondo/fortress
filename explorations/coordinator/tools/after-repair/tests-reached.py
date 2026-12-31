#!/usr/bin/env python3
"""tests-reached.py <before> [<after>] | --paths PATH...: the tests that a change of test files alone can reach.

After a repair on a batch's merged tree only what the repair can change runs again (the study of the workflow,
explorations/reviews/workflow-redesign-2026-12-23/REPORT.md, section 8.8). Where it changed test files alone, these are
the changed tests and the tests that import one of them. This tool names them: for the paths that git diff --name-only
<before> <after> prints (<after> is HEAD if it is left out), or for the paths after --paths.

A test file is a .fss, .fsi or .test file directly in ProjectFortress/tests/, a ProjectFortress/*_tests/ folder or
ProjectFortress/test_library/. One reaches another where the other imports it, or an api that it exports, where it is
an api that the other exports, or where a .test file lists it in its tests= line or bears its name. That is followed as far as it goes, through the helpers of
test_library/ too. A deleted file has no run of its own; what imported it has.

It prints first a line for each changed test file, tab-separated: FILE, its path, changed or deleted, and the number of
runs that take it in. Then a line for each run: how to run it, the test, and why.
  walk        a program of ProjectFortress/tests/, by harness-one.sh, its X.test beside it where there is one
  compiled    a .test file of another test folder, by junit.sh, all of one folder in one call
  step7       a program of ProjectFortress/tests/ again, on the compiled path, by step7-again.py beside this file
  NOT-A-TEST  a changed path that is no test file
  NO-RUN      a changed test file that no test reaches and that is still there: no run shows what it does
Exit 0 if it printed only runs, 1 if there is a NOT-A-TEST or NO-RUN line: then these runs do not answer for the whole
change. What else has to run is decided from the paths (runsAgain in ../../climb-batch-workflow.js)."""
import os
import re
import subprocess
import sys

ROOT = os.environ.get('TESTS_REACHED_ROOT') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
PF = os.path.join(ROOT, 'ProjectFortress')
TEST = re.compile(r'^ProjectFortress/((?:tests|[A-Za-z_]+_tests|test_library)/([^/]+)\.(fss|fsi|test))$')
NOT_RUN = re.compile(r'(Syntax|DynamicSemantics|Satisfiability)\.fss$|GenomeUtil')     # FileTests.interpreterSuite leaves these out
UNGATED = re.compile(r'^(not_working_|obsolete_|linker_tests/|syntax_abstraction_tests/)')      # folders that no suite runs


def read(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read()
    except OSError:
        return ''


def code(text):
    """The text without its comments, which Fortress writes (* ... *)."""
    return re.sub(r'\(\*.*?\*\)', ' ', text, flags=re.S)


def imports(text):
    """The names of the apis that a component or an api imports."""
    out = set()
    for m in re.finditer(r'^[ \t]*import[ \t]+(?!java\b)(.*(?:\n[ \t]+\S.*)*)', code(text), re.M):
        t = m.group(1)
        if t.startswith('api'):
            out.update(n for n in re.findall(r'[A-Za-z_][\w.]*', re.sub(r'\bas\s+[\w.]+', '', t[3:])))
        else:
            n = re.match(r'([A-Za-z_][\w.]*?)\.?(?:\{|\s|$)', t)
            if n:
                out.add(n.group(1))
                out.add(n.group(1).rsplit('.', 1)[0])       # import A.f names the api A
    return out


def exports(text):
    out = set()
    for m in re.finditer(r'^[ \t]*export[ \t]+(.*)$', code(text), re.M):
        out.update(re.findall(r'[A-Za-z_][\w.]*', m.group(1)))
    return out - {'Executable'}


def main(argv):
    if not argv:
        sys.exit(__doc__.splitlines()[0])
    if argv[0] == '--paths':
        changed = argv[1:]
    else:
        changed = subprocess.run(['git', '-C', ROOT, 'diff', '--name-only', '--no-renames', argv[0], argv[1] if len(argv) > 1 else 'HEAD'],
                                 check=True, capture_output=True, text=True).stdout.split('\n')
    changed = [p.strip() for p in changed if p.strip()]
    folders = sorted(d for d in os.listdir(PF) if re.fullmatch(r'tests|[A-Za-z_]+_tests|test_library', d) and os.path.isdir(os.path.join(PF, d)))
    uses, lists = {}, {}                 # file -> the apis that it imports or exports; .test file -> the names in its tests= line, else its own
    for d in folders:
        for f in sorted(os.listdir(os.path.join(PF, d))):
            p = d + '/' + f
            if f.endswith(('.fss', '.fsi')):
                uses[p] = imports(read(os.path.join(PF, p))) | (exports(read(os.path.join(PF, p))) if f.endswith('.fss') else set())
            elif f.endswith('.test'):
                m = re.search(r'^\s*tests\s*=(.*(?:\\\n.*)*)', read(os.path.join(PF, p)), re.M)
                lists[p] = set(m.group(1).replace('\\\n', ' ').split()) if m else {f[:-5]}
    def runs_of(start):
        """The runs that take in one changed file, each with the step that led to it."""
        queue, seen, runs = [start], {start: None}, {}

        def reach(p, reason):
            if p not in seen:
                seen[p] = reason
                queue.append(p)

        for p in queue:                  # it grows as it is read
            d, f = p.split('/', 1)
            name, ext = f.rsplit('.', 1)
            if UNGATED.match(p):
                continue
            if ext == 'test' and d != 'tests':
                if os.path.exists(os.path.join(PF, p)):
                    runs[('compiled', p)] = seen[p]
                continue
            if ext != 'test':
                names = {name} | (exports(read(os.path.join(PF, p))) if ext == 'fss' else set())
                for q in uses:
                    if uses[q] & names:
                        reach(q, 'uses ' + name)
                for t in lists:
                    if t.split('/')[0] == d and name in lists[t]:
                        reach(t, 'lists ' + name)
            program = 'tests/' + name + '.fss'
            if d == 'tests' and os.path.exists(os.path.join(PF, program)) and not NOT_RUN.search(program):
                runs[('walk', program)] = runs[('step7', program)] = seen[p]
        return runs

    bad, every = [], {}
    for path in changed:
        m = TEST.match(path)
        if m:
            runs = runs_of(m.group(1))
            there = os.path.exists(os.path.join(ROOT, path))
            print('FILE\t%s\t%s\t%d' % (path, 'changed' if there else 'deleted', len(runs)))
            if there and not runs:
                bad.append(('NO-RUN', path, 'no test reaches it'))
            for r, reason in runs.items():
                every.setdefault(r, reason or ('changed' if there else 'deleted'))
        elif not path.startswith('explorations/'):
            bad.append(('NOT-A-TEST', path, 'no test file'))
    for kind, t in sorted(every):
        print('%s\tProjectFortress/%s\t%s' % (kind, t, every[(kind, t)]))
    for line in bad:
        print('\t'.join(line))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
