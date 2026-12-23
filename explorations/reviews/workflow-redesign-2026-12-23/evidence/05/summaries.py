# summaries.py > summaries.tsv: what git holds of each landed gate: the landing commit's time, the counts of tests by
# track, ant's times, the machine, the checker's distance stage (its own seconds), step 7's list and the library's size.
import re, subprocess, glob, os
from sources import REPO, T, iso
def git(*a): return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True).stdout
def secs(t):
    m = re.search(r'(?:(\d+) hours? )?(?:(\d+) minutes? ?)?(?:(\d+) seconds?)?', t)
    return int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)
SUITES = ['fast-compiler', 'fast-onelibrary', 'fast-othercompiler', 'fast-library', 'fast-misc', 'system', 'specdata']
ANT = ['compileAll', 'testFast', 'testSystem', 'testSpecData']
cols = ['batch', 'landed_utc', 'commit'] + SUITES + ['tests'] + [a + '_s' for a in ANT] + ['atomic_runs', 'distance_s',
        'distance_components', 'distance_load', 'step7_listed', 'library_lines', 'cpu', 'mhz', 'model', 'load_at_machine_line', 'jdk', 'microgpt_walk_s', 'microgpt_compiled_s']
print('#' + '\t'.join(cols))
rows = []
for f in sorted(glob.glob(f'{REPO}/explorations/compile-ladder/climb-batch-*/gate/summary.txt')):
    b = re.search(r'climb-batch-([^/]+)/', f).group(1); rel = os.path.relpath(f, REPO)
    h, t = git('log', '--diff-filter=A', '--format=%h %ct', '--', rel).split('\n')[0].split()
    r = dict(batch=b, landed_utc=iso(int(t)), commit=h); atom = 0; mgw = mgc = 0
    for l in open(f):
        l = l.rstrip('\n')
        p = l.split('\t')
        if not l.startswith('#') and len(p) > 1 and p[1].isdigit():
            s = re.sub(r'-\d+$', '', p[0].split('/')[0]); r[s] = r.get(s, 0) + int(p[1]); r['tests'] = r.get('tests', 0) + int(p[1])
        m = re.match(r'# *(\w+): *Total time: (.*)', l)
        if m: r[m.group(1) + '_s'] = secs(m.group(2))
        if l.startswith('# atomic '): atom += 1
        m = re.match(r'# machine model name\s*: (.*)', l);  r['cpu'] = m.group(1) if m else r.get('cpu', '')
        m = re.match(r'# machine cpu MHz\s*: (.*)', l);     r['mhz'] = m.group(1) if m else r.get('mhz', '')
        m = re.match(r'# machine loadavg (.*)', l);          r['load_at_machine_line'] = ' '.join(m.group(1).split()[:3]) if m else r.get('load_at_machine_line', '')
        m = re.match(r'# machine (?:openjdk|java) version "([^"]*)', l); r['jdk'] = m.group(1) if m else r.get('jdk', '')
        m = re.match(r'# microgpt-walk rc=\d+ secs=(\d+)', l); mgw += int(m.group(1)) if m else 0
        m = re.match(r'# microgpt-compiled all \d+: secs=(\d+)', l); mgc = int(m.group(1)) if m else mgc
        m = re.search(r'family \d+ model (\d+)', l); r['model'] = m.group(1) if m else r.get('model', '')
        m = re.match(r'# machine nproc 4, ([^,]*), ([\d.]+) MHz', l)
        if m: r['cpu'], r['mhz'] = m.groups()
    r['atomic_runs'] = atom; r['microgpt_walk_s'] = mgw or ''; r['microgpt_compiled_s'] = mgc or ''
    d = os.path.join(os.path.dirname(f), 'distance.txt')
    if os.path.exists(d):
        x = open(d).read()
        m = re.search(r'^#seconds\t(\d+)', x, re.M); r['distance_s'] = m.group(1) if m else ''
        m = re.search(r'(\d+) components', x); r['distance_components'] = m.group(1) if m else ''
        m = re.search(r'^#machine.*?; ([^;]*); ([\d.]+) MHz; load at start ([\d. ]+)', x, re.M)
        if m:
            r['cpu'] = r.get('cpu') or m.group(1); r['mhz'] = r.get('mhz') or m.group(2); r['distance_load'] = m.group(3).strip()
    x = git('show', f'{h}:explorations/compile-ladder/gate/suite-compiled.tsv')
    r['step7_listed'] = sum(1 for l in x.split('\n') if l and not l.startswith('#')) or ''
    names = [n for n in git('ls-tree', '-r', '--name-only', h, 'Library', 'ProjectFortress/LibraryBuiltin').split('\n') if re.search(r'\.fs[si]$', n)]
    if names:
        p = subprocess.run(['git', '-C', REPO, 'cat-file', '--batch'], input='\n'.join(f'{h}:{n}' for n in names).encode(), capture_output=True).stdout
        r['library_lines'] = p.count(b'\n') - 2 * len(names)
    rows.append(r)
for r in sorted(rows, key=lambda r: r['landed_utc']): print('\t'.join(str(r.get(c, '')) for c in cols))
