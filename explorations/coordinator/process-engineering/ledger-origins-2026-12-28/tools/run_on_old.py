#!/usr/bin/env python3
"""Runs the reproducers of gap-ledger rows on the team's code, for the study of the rows' origin (../PLAN.md).

usage: run_on_old.py OLD WORK OUT.jsonl [--lanes N] ROW ...      rows by number; `all` for the whole population
       run_on_old.py --population                                prints the population, one row number to a line

OLD   the built worktree of the tag `sealed-tree` (75cca6683), whose prelude is compiled into its caches.
WORK  a folder of this script's own; it gets a copy of main's test folders and one caches folder for each lane.
OUT   one JSON line for each row: how the old code ends (exit codes, first lines), and `sort`, the script's first sorting:
      works     the test passes on the team's code: the gap came in later, or the test holds something else (a reader decides)
      same      an open row's expected failure (XXX) fails on the team's code with the very words that its .test file asks for; or, where
                the file has a `load_` key, which names the refusal that walk owes, the team's walk loads and runs the program too
      fails     it does not; whether as the row says or earlier, a reader decides
      respell   the program uses a name that the team's prelude lacks. Its assert has no form with two values, so a program that stops at
                one runs again with an assert of this script's in its place (`respelled`); what still stops is left to a reader
      no-run    the reproducer is no program of tests/, compiler_tests/ or library_tests/
The script judges nothing else. A row of the one library compiled (one_library_tests/) is `no-run`: that way to compile did
not exist in the team's tree.
"""
import json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from queue import Queue

ROOT = '/home/user/fortress'
LEDGER = ROOT + '/explorations/fortress-gap-ledger.md'
SKIP = {'POSITIVE-VERIFIED', 'RETIRED', 'DUPLICATE'}
RESPELL = re.compile(r'Could not check call to function (assertQ?|deny|shouldRaise|println)|(assert|deny|shouldRaise) is (undefined|not)|Variable (assert|deny|shouldRaise)|Operator \S+ is not defined')

def rows():
    d = {}
    for line in open(LEDGER):
        if re.match(r'\| \d+ \|', line):
            c = [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:-1]]
            d[int(c[0])] = c
    return d

def population(d):
    """Rows found after the revival began to change the code, less those that hold no defect."""
    return [n for n, c in sorted(d.items()) if n >= 310 and c[2] not in SKIP
            and c[3].split('(')[0].strip() not in ('design limit', 'deliberate', '—')]

def reproducer(c):
    m = re.search(r'((?:ProjectFortress/)?(tests|compiler_tests|library_tests|other_compiler_tests)/([\w.]+?)\.(fss|test))', c[5])
    if m: return m.group(2), m.group(3)
    m = re.fullmatch(r'`?(\w+)(?:\.fss|\.test)?`?', c[5])
    if m and m.group(1) != 'none':
        for f in ('tests', 'compiler_tests', 'library_tests'):
            if os.path.exists(f'{ROOT}/ProjectFortress/{f}/{m.group(1)}.fss'): return f, m.group(1)
    return None

def env(old, caches, tmp):
    e = {k: v for k, v in os.environ.items() if k not in ('JAVA_TOOL_OPTIONS', 'FORTRESS_LIBRARY')}
    j = '/usr/lib/jvm/java-25-openjdk-amd64'
    e.update(JAVA_HOME=j, PATH=j + '/bin:' + e['PATH'], FORTRESS_HOME=old, FORTRESS_THREADS='1', TMPDIR=tmp, FORTRESS_CACHES=caches,
             JAVA_FLAGS=f'-Xmx3g -Xss64m -Djava.io.tmpdir={tmp} -Dfortress.caches={caches}')
    return e

def call(args, cwd, e, limit=150, keep=None):
    try:
        p = subprocess.run(args, cwd=cwd, env=e, capture_output=True, text=True, timeout=limit)
        out, rc = p.stdout + p.stderr, p.returncode
    except subprocess.TimeoutExpired as x:
        out, rc = (x.stdout or b'').decode(errors='replace') + '\nTIMEOUT', 124
    lines = [l[:300] for l in out.split('\n') if l.strip() and not l.startswith(('Picked up', '\tat ', 'WARNING'))]
    if keep is not None: keep.append(out)
    return rc, lines[:8]

def flat(s): return re.sub(r'\s+', '', s)

def tests_of(src, name):
    """The .test files that run the program `name`: its own, and any other that names it."""
    hit = [f'{src}/{name}.test'] if os.path.exists(f'{src}/{name}.test') else []
    for f in TESTS.setdefault(src, {f: open(f'{src}/{f}', errors='replace').read() for f in os.listdir(src) if f.endswith('.test')}):
        if re.search(rf'^tests=(.*\s)?{re.escape(name)}(\s|$)', TESTS[src][f], re.M) and f'{src}/{f}' not in hit: hit.append(f'{src}/{f}')
    return hit
TESTS = {}

def imports(folder, name, seen):
    try: text = open(f'{folder}/{name}.fss').read()
    except OSError: return
    for i in re.findall(r'^\s*import\s+(?:api\s+)?\{?\s*([\w.]+?)(?:\.\{|\s|$|\.\w+$|\})', text, re.M):
        if i not in seen and i != name and os.path.exists(f'{folder}/{i}.fss'):
            seen.append(i); imports(folder, i, seen)

TYPES = ('ZZ32', 'ZZ64', 'NN32', 'NN64', 'RR64', 'RR32', 'ZZ', 'String', 'Boolean')
SHIM = '\n'.join(['assertQ(c: Boolean): () = if c then () else println("FAIL") end', 'assertQ(c: Boolean, m: String): () = if c then () else println("FAIL: " m) end']
    + [f'assertQ(a: {t}, b: {t}, m: String): () = if a = b then () else println("FAIL: " m) end\nassertQ(a: {t}, b: {t}): () = if a = b then () else println("FAIL: two values") end' for t in TYPES if t not in ('Boolean', 'String')]
    + [f'assertQ(a: {t}, b: {t}, m: String): () = if a = b then () else println("FAIL: " m) end' for t in ('Boolean', 'String')])

def respelled(folder):
    """A second copy of a test folder, with assertQ, defined in each program, in place of assert."""
    to = folder.replace('/src/', '/src-q/')
    if os.path.exists(to): return to
    shutil.copytree(folder, to + '.part')
    for f in os.listdir(to + '.part'):
        p = f'{to}.part/{f}'
        if not f.endswith('.fss'): continue
        t = open(p, errors='replace').read(); k = [m.start() for m in re.finditer(r'^end\b', t, re.M)]
        if k and re.search(r'\bassert\(', t): open(p, 'w').write(re.sub(r'\bassert\(', 'assertQ(', t[:k[-1]]) + SHIM + '\n' + t[k[-1]:])
    os.rename(to + '.part', to); return to

def one(n, c, old, work, lane):
    r = attempt(n, c, old, work, lane, 'src')
    if r['sort'] != 'respell' or 'compile' not in r or 'function assert' not in ' '.join(r['compile'][1]): return r
    again = attempt(n, c, old, work, lane, 'src-q'); again['respelled'] = True
    return again

def attempt(n, c, old, work, lane, copy):
    seen = []
    r = reproducer(c)
    out = {'row': n, 'status': c[2], 'class': c[3], 'reproducer': c[5][:160]}
    if not r: return {**out, 'sort': 'no-run'}
    folder, name = r
    src = f'{work}/{copy}/{folder}'
    e = env(old, f'{work}/caches-{lane}', f'{work}/tmp-{lane}')
    F = old + '/bin/fortress'
    prog = name
    own = f'{src}/{name}.test'
    m = re.search(r'^tests=(\S+)', open(own).read(), re.M) if os.path.exists(own) else None
    if m and not os.path.exists(f'{src}/{name}.fss'): prog = m.group(1)
    files = tests_of(src, prog)
    if own in files: files = [own]                      # the row names the test itself
    keys = '\n'.join(open(f, errors='replace').read() for f in files)
    if not os.path.exists(f'{src}/{prog}.fss'): return {**out, 'sort': 'no-run', 'why': 'no program ' + prog}
    out.update(folder=folder, program=prog)
    if folder == 'tests':
        rc, lines = call([F, prog + '.fss'], src, e, keep=seen); out['walk'] = [rc, lines]
        good = rc == 0 and not any('FAIL' in l for l in lines)
    else:
        deps = []; imports(src, prog, deps)
        for x in reversed(deps):
            rc, lines = call([F, 'compile', x + '.fss'], src, e)
            if rc: out.setdefault('deps', []).append([x, rc, lines[:3]])
        rc, lines = call([F, 'compile', prog + '.fss'], src, e, keep=seen); out['compile'] = [rc, lines]
        good = rc == 0
        if rc == 0 and re.search(r'^\s*export\s+Executable', open(f'{src}/{prog}.fss').read(), re.M):
            rc, lines = call([F, 'run', prog], src, e, 90, seen); out['run'] = [rc, lines]
            good = rc == 0 and not any('FAIL' in l for l in lines)
    refused = re.search(r'^(compile|typecheck|load)_(err|exception)?\w*=', keys, re.M)
    wants = [v.strip() for v in re.findall(r'^\w+_(?:err|out|exception)_\w*(?:contains|equals)=(.+)$', keys, re.M) if v.strip()]
    said = flat(' '.join(seen)); met = bool(wants) and all(flat(v) in said for v in wants)
    if refused: out['wants-refusal'] = wants[:3]; good = met
    text = ' '.join(l for k in ('walk', 'compile', 'run') if k in out for l in out[k][1])
    xxx = name.startswith('XXX') and c[2] != 'FIXED'    # an open row's test pins the wrong behaviour of today
    if xxx: out['expected-failure'] = True
    if xxx and folder == 'tests' and re.search(r'^load_', keys, re.M):      # the key names the refusal that walk owes, not today's words
        out['sort'] = 'same' if out['walk'][0] == 0 and 'FAIL' not in text else 'works' if met else 'fails'
        return out
    if xxx: good = good and not refused
    out['sort'] = 'same' if xxx and met else 'works' if good else 'respell' if RESPELL.search(text) else 'fails'
    return out

def main():
    d = rows()
    if sys.argv[1:] == ['--population']: print('\n'.join(map(str, population(d)))); return
    a = sys.argv[1:]; lanes = 3
    if '--lanes' in a: i = a.index('--lanes'); lanes = int(a[i + 1]); del a[i:i + 2]
    old, work, outfile, ask = os.path.abspath(a[0]), os.path.abspath(a[1]), a[2], a[3:]
    todo = population(d) if ask == ['all'] else [int(x) for x in ask]
    done = {json.loads(l)['row'] for l in open(outfile)} if os.path.exists(outfile) else set()
    for f in ('tests', 'compiler_tests', 'library_tests', 'other_compiler_tests'):
        if not os.path.exists(f'{work}/src/{f}'): shutil.copytree(f'{ROOT}/ProjectFortress/{f}', f'{work}/src/{f}')
    for f in ('compiler_tests', 'library_tests', 'other_compiler_tests'): respelled(f'{work}/src/{f}')
    q = Queue()
    for i in range(lanes):
        q.put(i); os.makedirs(f'{work}/tmp-{i}', exist_ok=True)
        if not os.path.exists(f'{work}/caches-{i}'): shutil.copytree(old + '/default_repository/caches', f'{work}/caches-{i}', symlinks=True)
    def job(n):
        lane = q.get()
        try: r = one(n, d[n], old, work, lane)
        except Exception as x: r = {'row': n, 'sort': 'error', 'why': repr(x)}
        finally: q.put(lane)
        with open(outfile, 'a') as f: f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with ThreadPoolExecutor(lanes) as p: list(p.map(job, [n for n in todo if n not in done]))

if __name__ == "__main__": main()
