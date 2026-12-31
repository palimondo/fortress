#!/usr/bin/env python3
"""runs.py <ProjectFortress> <log>...: the verdict of each test file whose every step ran in the logs, written to
evidence/runs.tsv, which tests-move.py reads.

A log is the output of one JVM, from ProjectFortress/ with FORTRESS_LIBRARY=one and FORTRESS_THREADS=4:
    bin/fortress junit compiler_tests/X.test compiler_tests/Y.test ... 2>&1 | grep -v '^\\s*at ' | sed "s#$TREE/##g"
A step's block starts at its ' compile compiler_tests/P ' and ends at the next one's; it passed where the harness says
OK, Passed, Saw expected failure or Saw expected exception. A test file with a step that no log holds is left out."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.realpath(__file__))
PF, logs = os.path.realpath(sys.argv[1]), sys.argv[2:]
sys.argv = [sys.argv[0]]
STEP = re.compile(r'(?m)^[.FE]*\s*(disambiguate|typecheck|compile|link|run) (?:ProjectFortress/)?(\S+?)(?:\.fss)? (?=\s*(?:OK|FAIL|\(|$|Saw|Missing|Did|\S))')
GOOD = re.compile(r'OK \(time|Saw expected failure|OK Saw expected exception|(?m:^Passed)')
BAD = re.compile(r'FAIL|UNEXPECTED|Did not see|[Dd]id not satisfy|Failed to satisfy|Missing expected')
seen = {}
for log in logs:
    t = open(log, errors='replace').read().replace('\0', '')
    m = list(STEP.finditer(t))
    for i, x in enumerate(m):
        body = t[x.start():m[i + 1].start() if i + 1 < len(m) else len(t)]
        if not GOOD.search(body) and not BAD.search(body): continue        # cut off
        body = re.split(r'\n(?:Time: |There (?:was|were) \d)', body)[0]
        lines = [l.strip() for l in body.split('\n')[1:] if l.strip() and not l.startswith('Picked up') and 'REACHED' not in l]
        seen[(x.group(1), x.group(2))] = (bool(GOOD.search(body)), (lines or [''])[0][:160])
src = open(os.path.join(HERE, 'tests-move.py')).read()
ns = {'__file__': os.path.join(HERE, 'tests-move.py'), '__name__': 'x'}
exec(src[:src.index('# A test file moves only')], ns)
out = []
for t, v in ns['T'].items():
    steps = [(s, v['dir'] + '/' + re.sub(r'\.fss$', '', p)) for p in v['progs'] for s in v['steps']]
    if not steps or any(s not in seen for s in steps): continue
    bad = [s for s in steps if not seen[s][0]]
    out.append((t, 'fail' if bad else 'pass', '; '.join('%s %s: %s' % (s[0], s[1].split('/')[-1], seen[s][1]) for s in (bad or steps[-1:]))))
with open(os.path.join(HERE, 'evidence/runs.tsv'), 'w') as g:
    g.write('test\tverdict\tfirst line\n')
    for r in sorted(out): g.write('\t'.join(r) + '\n')
print(len(out), 'test files,', sum(r[1] == 'pass' for r in out), 'pass')
