# Tries make.py without a model: a small git repository of its own, with a record, three reports and some episodes, and a stand-in for `claude` that
# writes what each step asks for and breaks off now and then. The run is killed once on the way, the episodes come late, and the limit of the week
# ends one call. python3 test_make.py: under a minute, exits 1 on a fault.
import glob, json, os, re, shutil, signal, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); WB = os.path.dirname(HERE)
STAND_IN = r'''#!/usr/bin/env python3
import json, os, re, sys, time
a = sys.argv; new = '--session-id' in a; ses = a[a.index('--session-id' if new else '--resume') + 1]; p = sys.stdin.read(); cwd = os.getcwd()
talks = os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', cwd) + '/'; os.makedirs(talks, exist_ok=True); t = talks + ses + '.jsonl'
if new and os.path.exists(t): sys.exit('Session ID is already in use')
if not new and not os.path.exists(t): sys.exit('No conversation found')
past = open(t).read().splitlines() if os.path.exists(t) else []
def log(d): open(t, 'a').write(json.dumps(d) + '\n')
log({'prompt': p, 'args': a}); log({'message': {'id': 'm%d' % len(past), 'usage': {'input_tokens': 10, 'cache_creation_input_tokens': 90000}, 'content': [{'type': 'tool_use', 'name': 'Bash', 'input': {'command': 'python3 /x/workbench.py --grep a; cat explorations/coordinator/one.md'}}]}}); time.sleep(0.5)
def fail(x): print(json.dumps({'is_error': True, 'result': x})); sys.exit(1)
once = os.environ['STAND'] + '.limit'
if '/ends.md' in p and not os.path.exists(once): open(once, 'w').close(); fail("You've hit your weekly limit")
if 'Write an arc' in p and 'cut off' not in p: fail('API Error: 529 overloaded')
if re.match('# (Write an arc|Answer these questions)', p) and re.search('control sample|test_make|word for word', p): fail('the brief tells of the whole')
EP = os.environ['EPISODE']
def arc(**more): return ('arc: FACTS, and what became of them\nwhen: 2026-09-15 to 2026-12-31\nbegan:\n  what: ' + 'How it came about. ' * 90 + '\n  episodes: EP\nsteps:\n  a-step:\n    when: 2026-09-15\n    what: A step\n    trouble: x\n    before: x\n    start: not told\n    done: x\n    form: habit\n    came: x\n    held: held\n'
    + ('' if more.get('lost') else '    after: x\n') + '    episodes: EP\nknown:\n  a-point:\n    state: %s\n    what: x\n    steps: a-step\n' % more.get('state', 'nobody looked')).replace('EP', EP)
def put(f, s): os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True); open(f, 'w').write(s)
def report(src, n): return 'A word. ' * n + 'It was so [1]. And so [1, 2].\n\n## Sources\n1. %s\n2. %s\n' % tuple(src)
if 'A script finds this in' in p:
    f = re.search(r'finds this in (\S+):', p).group(1); put(f, arc() if f.endswith('.yaml') else report(re.findall(r'^\d\. (\S+)', open(f).read(), re.M), 300) if 'desk-control' in f else 'Mended [a-step]. ' * 300)
elif 'Write an arc' in p:
    if 'Bash(python3 ' not in ' '.join(a) or 'Bash' not in a: fail('no way to the workbench')
    put('arc.yaml', arc(lost=True))
elif 'Answer these questions from the reports' in p:
    if '--allowedTools' in a or 'Bash' in a: fail('the control sample with a way out')
    put('report.md', report(sorted('explorations/' + os.path.relpath(os.path.join(r, f), 'explorations') for r, _, fs in os.walk('explorations') for f in fs)[:2], 4000))
elif 'say what the workbench lacked' in p:
    if sorted(x for x in os.listdir('.') if x.endswith('.md')) != ['ends.md'] + ['from-the-reports.md'] * ('so you write report.md too' in p) + ['reader.md']: fail('the folder holds ' + str(os.listdir('.')))
    put('arc.yaml', arc(state='nobody has tried')); put('lens.md', 'It lacked. ' * 300)
    if 'so you write report.md too' in p: put('report.md', 'So it was [a-step, a-gone-step]. ' * 200)
elif '# Mend and cut' in p: put('arc.yaml', arc(state='nobody has tried').replace('A step\n', 'The last form\n'))
else: put(re.search(r'[Yy]our (?:new )?file: (\S+?)\.?(?:\s|$)', p).group(1), ('The last form. ' if '/mend.md' in p else 'What it was. ') * 200)
print(json.dumps({'is_error': False, 'result': 'done.'}))
'''
tmp = tempfile.mkdtemp(prefix='arcs-test-'); wb = tmp + '/explorations/coordinator/process-engineering/workbench'; co = tmp + '/explorations/coordinator'; faults = []
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
os.makedirs(wb + '/accounts/rewrite'); shutil.copytree(HERE, wb + '/arcs', ignore=shutil.ignore_patterns('evidence', 'reports', '__pycache__', 'arc.yaml'))
for f in ('episode.py', 'later.yaml', 'rewrite/run.py', 'rewrite/stretches.json'): shutil.copy('%s/accounts/%s' % (WB, f), '%s/accounts/%s' % (wb, f))
os.makedirs(wb + '/accounts/episodes'); eps = sorted(glob.glob(WB + '/accounts/episodes/*.yaml'))[:4]; [shutil.copy(f, wb + '/accounts/episodes/') for f in eps]
late = '%s/accounts/episodes/%s' % (wb, os.path.basename(eps[3])); whole = open(late).read(); open(late, 'w').write(whole.replace('\noutcome:', '\nwrong:'))     # the first form
def put(p, t): os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w').write(t)
put(co + '/study/REPORT.md', 'r'); put(co + '/study/evidence/e.md', 'e'); put(co + '/one.md', '1'); put(co + '/HELD.md', 'our story'); put(wb + '/README.md', 'our story')
put(co + '/INDEX.md', '# Index\n\n' + ''.join('- `explorations/coordinator/%s`: a line\n' % p for p in ('study/REPORT.md', 'one.md', 'HELD.md', 'process-engineering/workbench/README.md', 'FACTS.md')))
put(co + '/FACTS.md', '- F-1 a\n'); put(tmp + '/.gitignore', 'tmp/\nstand-in*\n__pycache__/\n'); put(tmp + '/stand-in', STAND_IN); os.chmod(tmp + '/stand-in', 0o755)
for c in (['init', '-q', '-b', 'main'], ['config', 'user.email', 'test@example.org'], ['config', 'user.name', 'test'], ['add', '-A'], ['commit', '-q', '-m', 'start']): sh('git', '-C', tmp, *c)
env = {**os.environ, 'CLAUDE_BIN': tmp + '/stand-in', 'STAND': tmp + '/stand-in', 'EPISODE': os.path.basename(eps[0])[:-5], 'REWRITE_PUSH': '0', 'REWRITE_WAIT': '0.1', 'ARC_WAIT': '0.5'}; run = [sys.executable, wb + '/arcs/make.py']
def go(seconds, subject='facts'):
    p = subprocess.Popen(run + ['go', subject], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    try: return p.communicate(timeout=seconds)[0]
    except subprocess.TimeoutExpired: p.send_signal(signal.SIGKILL); return p.communicate()[0] + '\n(killed)'
facts = wb + '/arcs/facts/'; out = go(7); print(out)
if not os.path.exists(facts + 'reports/control.md') or os.path.exists(facts + 'evidence/arc-as-first-written.yaml') or 'waits until' not in out: faults.append('the control sample did not go ahead alone')
open(late, 'w').write(whole); base = sh('git', '-C', tmp, 'rev-parse', 'main').stdout.strip(); out = go(60); print(out)
if 'The limit of the week' not in out or os.path.exists(facts + 'arc.yaml'): faults.append('the limit did not end the run')
out = go(60); print(out)
for f in ('arc.yaml', 'reports/control.md', 'reports/workbench.md', 'reports/final.md') + tuple('evidence/' + x for x in ('arc-as-first-written.yaml', 'reader.md', 'ends.md', 'what-the-workbench-lacked.md', 'again.md')):
    if not os.path.exists(facts + f): faults.append('missing: ' + f)
if '9 of 9 steps done' not in out: faults.append('not all steps are done')
def read(p): return open(p).read() if os.path.exists(p) else ''
if 'The last form' not in read(facts + 'arc.yaml') or 'The last form' not in read(facts + 'reports/final.md'): faults.append('the last mending is not in place')
if 'base: ' + base not in read(facts + 'arc.yaml') or 'until: 2026-12-31T16:00' not in read(facts + 'arc.yaml'): faults.append('the arc does not say what it was built on: ' + read(facts + 'arc.yaml')[:400])
if '[a-step, a-gone-step]' in read(facts + 'reports/workbench.md'): faults.append('a name that the arc does not have stayed in the report')
if 'Reports named in a command: explorations/coordinator/one.md' not in read(facts + 'evidence/said/arc.md') or 'workbench.py --grep' not in read(facts + 'evidence/said/arc.md'): faults.append('the calls of the arc\'s writer are not told: ' + read(facts + 'evidence/said/arc.md'))
desk = tmp + '/tmp/arcs/facts/desk-control'; have = sorted(os.path.relpath(f, desk) for f in glob.glob(desk + '/**/*.md', recursive=True))
if have != ['INDEX.md', 'explorations/coordinator/one.md', 'explorations/coordinator/study/REPORT.md', 'explorations/coordinator/study/evidence/e.md', 'report.md']: faults.append('the folder of the reports holds %s' % have)
if any(w in read(desk + '/INDEX.md') for w in ('HELD', 'workbench', 'FACTS.md')): faults.append('INDEX leads to the record or the workbench')
talks = [json.loads(l) for f in glob.glob(os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', tmp) + '*/*.jsonl') for l in open(f)]
if any('\nThe control sample: ' not in l['prompt'] for l in talks if re.search('/(hold|ends).md', l.get('prompt', ''))): faults.append('the reader or the check does not get the control sample')
left = sh('git', '-C', tmp, 'status', '--short', '--', wb + '/arcs').stdout
if left: faults.append('left uncommitted: ' + left)
calls = sum('message' in l for l in talks)
if '9 of 9 steps done, %.2fM' % (calls * 90010 / 1e6) not in out: faults.append('the tokens are counted twice, or not all: %d calls' % calls)
alone = wb + '/arcs/alone/'; put(alone + 'subject.yaml', read(facts + 'subject.yaml').replace('\nwith: control sample, final report', '').replace('title: FACTS', 'title: alone')); out = go(60, 'alone'); print(out)
if '6 of 6 steps done' not in out or not os.path.exists(alone + 'arc.yaml') or os.path.exists(alone + 'reports') or 'The last form' not in read(alone + 'arc.yaml'): faults.append('a subject that asks for the arc alone')
shutil.rmtree(tmp + '/tmp/arcs/alone'); before = read(alone + 'arc.yaml'); out = go(60, 'alone')
if 'stands already' not in out or read(alone + 'arc.yaml') != before: faults.append('an arc that stands is made anew: ' + out)
print('\n'.join(faults) or 'All right.')
for d in glob.glob(os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', tmp) + '*'): shutil.rmtree(d)
if faults: print(tmp); sys.exit(1)
shutil.rmtree(tmp)
