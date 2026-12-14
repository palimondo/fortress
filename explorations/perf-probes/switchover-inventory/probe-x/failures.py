#!/usr/bin/env python3
"""failures.py <junit log> [<tsv out>]: the failing steps of compiled JUnit runs, one line a step.

Reads the text runner's output of CompilerJUTest, OtherCompilerJUTest or LibraryJUTest (run by track.sh beside
this file), of fortress junit over a list (junit-list.sh), or of single.sh, whose log holds one section a .test,
each opened by a '#### <test file>' line. Each step prints '. <command> <test>  OK|FAIL' or
'. run <test> (<n>ms) <verdict>', with 'F' or 'E' before the dot of the step after a failed one (the dot
sometimes on a line of its own), and a failing step's output after its line or on it.
JUnit's own list of failures ('N) <test>(...FileTests$CommandTest|TestTest)...') is the authority: an XXX step
that saw its expected failure prints its verdict after its output, so a step line alone does not say that it
failed. Writes: run<TAB>test<TAB>step<TAB>first message line<TAB>whole message (newlines as ' | ', cut at 3000)
<TAB>.test file (single.sh's sections only). Prints the summary lines' totals, the count of failing steps and of
distinct programs, and any failure of JUnit's lists that no step block matched.
"""
import re, sys
CMDS = 'compile|desugar|link|api|parse|disambiguate|grammar|typecheck|unparse|compare|build|run|runOpt'
start = re.compile(r'^(?:[FE]*\.)? ?(' + CMDS + r') ((?:/|\w+_tests/)\S+?)(\s.*)?$')
passed = re.compile(r'^\s+(OK \(|Saw expected failure)|^ \(\d+ms\) Passed\s*$')
junitline = re.compile(r'^\d+\) \S*/([^/(]+)\(com\.sun\.fortress\.tests\.unit_tests\.FileTests\$(\w+)\)junit\.framework\.AssertionFailedError: (.*)$', re.M)

def clean(msg):
    keep = []
    for l in msg:
        l = re.sub(r'^\(\d+ms\)\s*', '', l.strip())
        l = re.sub(r'^Picked up _JAVA_OPTIONS: .*?_base64_decodeBlock\s*', '', l)
        if not l or l == 'FAIL' or l.startswith('at ') or l.startswith('Picked up _JAVA_OPTIONS'): continue
        keep.append(l)
    return keep

def section(lines, label, testfile):
    rows, cur = [], None
    for ln in lines:
        if ln.startswith('There were ') or ln.startswith('There was '):
            break
        m = start.match(ln)
        if m:
            if cur: rows.append(cur)
            cmd, path, rest = m.groups()
            rest = rest or ''
            test = path.rsplit('/', 1)[1]
            cur = None if passed.search(rest) else [cmd, test, [rest.strip()] if rest.strip() else []]
            continue
        if cur is not None:
            cur[2].append(ln)
    if cur: rows.append(cur)
    junit = set()
    for m in junitline.finditer('\n'.join(lines)):
        test, kind, msg = m.groups()
        junit.add((test, 'run' if kind == 'TestTest' else msg.split()[-1]))
    rows = [r for r in rows if (r[1], r[0]) in junit]
    missing = junit - {(r[1], r[0]) for r in rows}
    res = []
    for cmd, test, msg in rows:
        k = clean(msg)
        first = next((l for l in k if not re.match(r'^\S+\.fs[si]:\d', l)), '')
        res.append((label, test, cmd, first[:300], ' | '.join(k)[:3000], testfile))
    run = fail = 0
    for ln in lines:
        m = re.match(r'^Tests run: (\d+),\s+Failures: (\d+)', ln) or re.match(r'^OK \((\d+) tests?\)', ln)
        if m: run += int(m.group(1)); fail += int(m.group(2)) if m.lastindex and m.lastindex > 1 else 0
    return res, missing, run, fail

if __name__ == '__main__':
    log, out = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    label = log.rsplit('/', 1)[-1].rsplit('.', 1)[0]
    lines = open(log, errors='replace').read().split('\n')
    secs = []
    if any(l.startswith('#### ') for l in lines):
        cur = None
        for l in lines:
            if l.startswith('#### END'): cur = None; continue
            if l.startswith('#### '): cur = (l[5:].strip(), []); secs.append(cur); continue
            if cur: cur[1].append(l)
    else:
        secs = [('', lines)]
    res, missing, run, fail = [], set(), 0, 0
    for tf, ls in secs:
        r, mi, ru, fa = section(ls, label, tf)
        res += r; missing |= mi; run += ru; fail += fa
    if out:
        with open(out, 'w') as f:
            for r in res: f.write('\t'.join(r) + '\n')
    print('sections', len(secs), 'tests run', run, 'failures', fail)
    print('failing steps', len(res), 'distinct programs', len({r[1] for r in res}),
          'junit failures without a step block', len(missing), sorted(missing)[:10])
