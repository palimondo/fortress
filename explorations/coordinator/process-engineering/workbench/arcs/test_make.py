# Tries make.py without a model: a small git repository of its own, with a record, three reports and some episodes, and a stand-in for `claude` that
# writes what each step asks for and breaks off now and then. The run is killed once on the way, the episodes come late, and the limit of the week
# ends one call. python3 test_make.py: under a minute, exits 1 on a fault.
import glob, json, os, re, shutil, signal, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); WB = os.path.dirname(HERE)
STAND_IN = r'''#!/usr/bin/env python3
import json, os, random, re, sys, time
a = sys.argv; new = '--session-id' in a; ses = a[a.index('--session-id' if new else '--resume') + 1]; p = sys.stdin.read(); cwd = os.getcwd()
talks = os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', cwd) + '/'; os.makedirs(talks, exist_ok=True); t = talks + ses + '.jsonl'
if new and os.path.exists(t): sys.exit('Session ID is already in use')
if not new and not os.path.exists(t): sys.exit('No conversation found')
past = open(t).read().splitlines() if os.path.exists(t) else []
def log(d): open(t, 'a').write(json.dumps(d) + '\n')
log({'prompt': p, 'args': a}); log({'message': {'id': 'm%d' % len(past), 'usage': {'input_tokens': 10, 'cache_creation_input_tokens': 90000}}}); time.sleep(0.5)
def fail(x): print(json.dumps({'is_error': True, 'result': x})); sys.exit(1)
once = os.environ['STAND'] + '.limit'
if '/ends.md' in p and not os.path.exists(once): open(once, 'w').close(); fail("You've hit your weekly limit")
if 'Find the sources that bear' in p and 'cut off' not in p: fail('API Error: 529 overloaded')
def arc(src, n=100, lost=False): return '# FACTS: a line\n\n## How it came about\n%s [1].\n\n## What was tried\n### Then: a step\nA step [1, 2].\n\n## What we know now\n### Works\nx\n### Does not work\nx\n### Nobody looked\nx\n%s\n## What the sources do not say\nx [3].\n\n## Sources\n1. %s\n2. %s\n' % ('word ' * n, '' if lost else '### Nobody has tried\nx\n', *src)
if 'Find the sources that bear' in p:
    if '--allowedTools' in a or 'Bash' in a: fail('a writer with a way out')
    src = sorted('explorations/' + os.path.relpath(os.path.join(r, f), 'explorations') for r, _, fs in os.walk('explorations') for f in fs)[:2] if os.path.exists('INDEX.md') else [f[:-5] for f in sorted(os.listdir('episodes'))[:2]]
    open('arc.md', 'w').write(arc(src, 4000, True))
elif 'A script finds this in' in p:
    f = re.search(r'finds this in (\S+):', p).group(1); s = open(f).read(); src = re.findall(r'^\d\. (.*)$', s, re.M); open(f, 'w').write(arc(src, 1500).replace('x [3]', 'x'))
else:
    f = re.search(r'Your (?:new )?file: (\S+)', p); f = f and [f.group(1)] or re.search(r'Your files: (.*)', p).group(1).split(', ')
    for x in f: os.makedirs(os.path.dirname(x), exist_ok=True); open(x, 'w').write(arc(['explorations/a.md', '08-21-x'], 1400) if x.endswith('arc.md') else 'What it was.\n' * 200)
print(json.dumps({'is_error': False, 'result': 'done.'}))
'''
tmp = tempfile.mkdtemp(prefix='arcs-test-'); wb = tmp + '/explorations/coordinator/process-engineering/workbench'; co = tmp + '/explorations/coordinator'; faults = []
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
os.makedirs(wb + '/accounts/rewrite'); shutil.copytree(HERE, wb + '/arcs', ignore=shutil.ignore_patterns('evidence', '__pycache__', 'arc.md', 'ways.md', 'next.md'))
for f in ('episode.py', 'later.yaml', 'rewrite/run.py', 'rewrite/stretches.json'): shutil.copy('%s/accounts/%s' % (WB, f), '%s/accounts/%s' % (wb, f))
os.makedirs(wb + '/accounts/episodes'); eps = sorted(glob.glob(WB + '/accounts/episodes/*.yaml'))[:4]; [shutil.copy(f, wb + '/accounts/episodes/') for f in eps]
late = '%s/accounts/episodes/%s' % (wb, os.path.basename(eps[3])); whole = open(late).read(); open(late, 'w').write(whole.replace('\noutcome:', '\nwrong:'))     # the first form
def put(p, t): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(t)
put(co + '/study/REPORT.md', 'r'); put(co + '/study/evidence/e.md', 'e'); put(co + '/one.md', '1'); put(co + '/HELD.md', 'our story'); put(wb + '/README.md', 'our story')
put(co + '/INDEX.md', '# Index\n\n' + ''.join('- `explorations/coordinator/%s`: a line\n' % p for p in ('study/REPORT.md', 'one.md', 'HELD.md', 'process-engineering/workbench/README.md', 'FACTS.md')))
put(co + '/FACTS.md', '- F-1 a\n'); put(tmp + '/.gitignore', 'tmp/\nstand-in*\n__pycache__/\n'); put(tmp + '/stand-in', STAND_IN); os.chmod(tmp + '/stand-in', 0o755)
for c in (['init', '-q', '-b', 'main'], ['config', 'user.email', 'test@example.org'], ['config', 'user.name', 'test'], ['add', '-A'], ['commit', '-q', '-m', 'start']): sh('git', '-C', tmp, *c)
put(co + '/FACTS.md', '- F-1 a\n' * 1000); sh('git', '-C', tmp, 'commit', '-q', '-a', '-m', 'it grows')
env = {**os.environ, 'CLAUDE_BIN': tmp + '/stand-in', 'STAND': tmp + '/stand-in', 'REWRITE_PUSH': '0', 'REWRITE_WAIT': '0.1', 'ARC_WAIT': '0.5'}; run = [sys.executable, wb + '/arcs/make.py']
def go(seconds):
    p = subprocess.Popen(run + ['go'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    try: return p.communicate(timeout=seconds)[0]
    except subprocess.TimeoutExpired: p.send_signal(signal.SIGKILL); return p.communicate()[0] + '\n(killed)'
ev = wb + '/arcs/facts/evidence/'; out = go(7); print(out)
if not os.path.exists(ev + 'from-the-reports.md') or os.path.exists(ev + 'from-the-episodes.md') or 'waits until' not in out: faults.append('the reports did not go ahead alone')
open(late, 'w').write(whole); out = go(60); print(out)
if 'The limit of the week' not in out or os.path.exists(wb + '/arcs/facts/arc.md'): faults.append('the limit did not end the run')
out = go(60); print(out)
for f in ('arc.md', 'ways.md', 'next.md') + tuple('evidence/' + x for x in ('from-the-episodes.md', 'from-the-reports.md', 'reader-1.md', 'reader-2.md', 'ends.md', 'again.md')):
    if not os.path.exists(wb + '/arcs/facts/' + f): faults.append('missing: ' + f)
if '8 of 8 steps done' not in out: faults.append('not all steps are done')
have = sorted(os.path.relpath(f, tmp + '/tmp/arcs/facts/desk-2') for f in glob.glob(tmp + '/tmp/arcs/facts/desk-2/**/*.md', recursive=True))
if have != ['INDEX.md', 'arc.md', 'explorations/coordinator/one.md', 'explorations/coordinator/study/REPORT.md', 'explorations/coordinator/study/evidence/e.md']: faults.append('the folder of the reports holds %s' % have)
if any(w in open(tmp + '/tmp/arcs/facts/desk-2/INDEX.md').read() for w in ('HELD', 'workbench', 'FACTS.md')): faults.append('INDEX leads to the record or the workbench')
if open(tmp + '/tmp/arcs/facts/reader-1/first.md').read() != open(tmp + '/tmp/arcs/facts/reader-2/second.md').read(): faults.append('the readers have the arcs in one order')
if '+7992 characters, 1000 entries: it grows' not in open(tmp + '/tmp/arcs/facts/trail.txt').read(): faults.append('the list of the history is wrong')
left = sh('git', '-C', tmp, 'status', '--short', '--', wb + '/arcs').stdout
if left: faults.append('left uncommitted: ' + left)
calls = sum(open(f).read().count('"usage"') for f in glob.glob(os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', tmp) + '*/*.jsonl'))
if '8 of 8 steps done, %.2fM' % (calls * 90010 / 1e6) not in out: faults.append('the tokens are counted twice, or not all: %d calls' % calls)
print('\n'.join(faults) or 'All right.')
for d in glob.glob(os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', tmp) + '*'): shutil.rmtree(d)
if faults: print(tmp); sys.exit(1)
shutil.rmtree(tmp)
