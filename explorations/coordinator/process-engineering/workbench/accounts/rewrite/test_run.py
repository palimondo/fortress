# Tries run.py without a model: a copy of the accounts in a git repository of its own, and a stand-in for `claude` that writes the files that each
# step asks for, breaks off now and then, gives a cut that loses a file, and an account that is too long. The run is killed twice on the way.
# First a stretch cannot go in place, since a line at the head of later.yaml is too long, as on 1 January: the tree has to be as before, and the
# message has to name the line. The accounts are those of BASE, the commit before the first stretch went in place, with the scripts and briefs of now.
# python3 test_run.py: some two minutes, exits 1 on a fault.
import glob, json, os, re, shutil, signal, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.dirname(HERE); ROOT = '/home/user/fortress'
STAND_IN = r'''#!/usr/bin/env python3
import json, os, re, sys, time, random
a = sys.argv; new = '--session-id' in a; ses = a[a.index('--session-id' if new else '--resume') + 1]; p = sys.stdin.read()
talks = os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', os.getcwd()) + '/'; os.makedirs(talks, exist_ok=True); t = talks + ses + '.jsonl'
if new and os.path.exists(t): sys.exit('Session ID is already in use')
if not new and not os.path.exists(t): sys.exit('No conversation found')
past = [json.loads(l) for l in open(t)] if os.path.exists(t) else []
def log(d): open(t, 'a').write(json.dumps(d) + '\n')
log({'prompt': p}); log({'message': {'id': 'm%d' % len(past), 'usage': {'input_tokens': 10, 'cache_creation_input_tokens': 90000}}})
random.seed(ses + str(len(past))); time.sleep(random.random() * 1.5)
if random.random() < 0.12 and not (past and past[-1].get('broke')): log({'broke': 1}); print(json.dumps({'is_error': True, 'result': 'API Error: 529 overloaded'})); sys.exit(1)
f = re.search(r'Your file: (\S+)', p); f = f and f.group(1); answer = 'done.\nThe cut: fits'
if '/join.md' in p:
    olds = [x[:-5] for x in re.search(r'episodes/: (.*)', p).group(1).split(', ')]; d = lambda n: '2026-' + n[:5]
    g = [{'name': o, 'topic': 'the days of ' + o, 'from': d(o), 'to': d(o), 'phases': [1], 'files': [o]} for o in olds[2:]]; c = {'pieces': {}, 'groups': g, 'beside': []}
    if len(olds) > 1: g.insert(0, {'name': olds[0][:6] + 'joined-' + str(len(olds)), 'topic': 'x', 'from': d(olds[0]), 'to': d(olds[1]), 'phases': [1], 'files': olds[:2], 'why': 'One question led to the other.'})
    else: g.append({'name': olds[0], 'topic': 'x', 'from': d(olds[0]), 'to': d(olds[0]), 'phases': [1], 'files': olds})
    if len(olds) > 3:
        c['pieces'] = {olds[2]: {'a': 'one', 'b': 'two'}}; g[1]['files'] = [olds[2] + '/a']; g[1]['why'] = 'It is another talk.'
        g[2]['files'].append(olds[2] + '/b'); g[2]['why'] = 'The second half came from here.'; lost = g.pop()
        json.dump(c, open(f + '.whole', 'w')) if g.append(lost) is None else 0; g.pop()
    json.dump(c, open(f, 'w'))
elif 'has faults' in p: os.replace(re.search(r'file (\S+) has', p).group(1) + '.whole', re.search(r'file (\S+) has', p).group(1))
elif '/read.md' in p: open(f, 'w').write('What these days were.\n' * 40)
elif '/anew.md' in p:
    old = re.search(r'for later: ([^\s,]+)', [x['prompt'] for x in past if 'for later' in x.get('prompt', '')][0]).group(1); s = re.sub(r'\nkind:.*', '\nkind: the record', open(old).read(), flags=re.S)      # one old file has a kind of an earlier list
    open(f, 'w').write(s.replace('matter: >-\n', 'matter: >-\n' + ('  It was long.\n' * 500), 1)); answer = 'done.\nThe cut: a part belongs elsewhere'
elif '/cut.md' in p: s = open(f).read().replace('  It was long.\n' * 100, ''); open(f, 'w').write(re.sub(r'(It was long\.\s+)+', 'It was long. ' * 400, s))
elif 'still have' in p: n = re.search(r'text of (\S+) still', p).group(1); s = open(n).read(); open(n, 'w').write(re.sub(r'(It was long\.\s+)+', 'It was. ', s))
print(json.dumps({'is_error': False, 'result': answer}))
'''
def sh(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
tmp = tempfile.mkdtemp(prefix='rewrite-test-'); rel = os.path.relpath(ACC, ROOT); acc = '%s/%s' % (tmp, rel)
BASE = '177e304a5d^'; subprocess.run('git -C %s archive %s %s | tar -x -C %s' % (ROOT, BASE, rel, tmp), shell=True, check=True)
for d in ('evidence/first-form', 'evidence/against-their-days', 'rewrite/evidence'): shutil.rmtree('%s/%s' % (acc, d), ignore_errors=True)
for f in sum((glob.glob('%s/%s*.%s' % (ACC, d, e)) for d in ('', 'rewrite/') for e in ('py', 'md', 'json')), []): shutil.copy(f, '%s/%s' % (acc, os.path.relpath(f, ACC)))
shutil.rmtree(acc + '/rewrite/cuts', ignore_errors=True); os.makedirs(acc + '/rewrite/cuts'); before = tmp + '/before'; shutil.copytree(acc, before)
stand = tmp + '/stand-in'; open(stand, 'w').write(STAND_IN); os.chmod(stand, 0o755)
open(tmp + '/.gitignore', 'w').write('tmp/\nbefore/\nstand-in\n__pycache__/\n')
for c in (['init', '-q', '-b', 'main'], ['config', 'user.email', 'test@example.org'], ['config', 'user.name', 'test'], ['add', '-A'], ['commit', '-q', '-m', 'start']): sh('git', '-C', tmp, *c)
env = {**os.environ, 'CLAUDE_BIN': stand, 'REWRITE_PUSH': '0', 'REWRITE_WAIT': '0.1'}; run = [sys.executable, acc + '/rewrite/run.py']
ids = ['11-08-static-numerals', '08-30-claims-and-fair-runs', '12-14-how-to-measure', '09-29-true-to-the-spirit', '11-16-rules-loaded-not-followed']; faults = []
def go(seconds, ids=ids):
    p = subprocess.Popen(run + ['go'] + ids, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
    try: return p.communicate(timeout=seconds)[0]
    except subprocess.TimeoutExpired: p.send_signal(signal.SIGKILL); return p.communicate()[0] + '\n(killed)'
whole = open(acc + '/later.yaml').read(); long = '# ' + 'a line that is too long ' * 4 + '\n'; save = lambda t, m: (open(acc + '/later.yaml', 'w').write(t), sh('git', '-C', tmp, 'commit', '-q', '-a', '-m', m))
save(long + whole, 'a long line'); out = go(120, ids[2:3]); left = sh('git', '-C', tmp, 'status', '--short').stdout
if 'FAILED: not sound in place' not in out or 'line 1 has %d characters' % (len(long) - 1) not in out: faults.append('the long line is not named: ' + out[-600:])
if [l for l in left.splitlines() if '/rewrite/' not in l or '/evidence/' in l]: faults.append('a stretch that failed left files behind: ' + left)
save(whole, 'the line mended')
out = go(7); print(out[-900:]); print(sh(*run, 'status', env=env).stdout)
out += go(9); out += go(240); print(out[-2500:])
S = {s['id']: s for s in json.load(open(acc + '/rewrite/stretches.json'))}; state = json.load(open(tmp + '/tmp/rewrite/state.json'))
if sorted(state.get('in place', [])) != sorted(ids): faults.append('in place: %s' % state.get('in place'))
if 'Traceback' in out: faults.append('a traceback')
log = sh('git', '-C', tmp, 'log', '--format=%s').stdout.split('\n')
for i in ids:
    if sum(i in l for l in log) != 1: faults.append('%s has not one commit' % i)
    cut = json.load(open('%s/rewrite/cuts/%s.json' % (acc, i))); new = {g['name'] for g in cut['groups']}
    for f in S[i]['files']:
        if i != '11-08-static-numerals':
            was = open('%s/episodes/%s.yaml' % (before, f)).read() if os.path.exists('%s/episodes/%s.yaml' % (before, f)) else None
            if was and open('%s/evidence/before-the-rewrite/%s.yaml' % (acc, f)).read() != was: faults.append('the old text is not kept: ' + f)
        if f not in new and os.path.exists('%s/episodes/%s.yaml' % (acc, f)): faults.append('still there: ' + f)
    faults += ['not there: ' + n for n in new if not os.path.exists('%s/episodes/%s.yaml' % (acc, n))]
r = sh(sys.executable, acc + '/episode.py', acc + '/later.yaml')
if r.returncode: faults.append(r.stdout)
dirty = sh('git', '-C', tmp, 'status', '--short').stdout
if dirty: faults.append('not committed: ' + dirty)
import yaml
a = yaml.safe_load(open(before + '/later.yaml')); b = yaml.safe_load(open(acc + '/later.yaml')); within = [yaml.safe_load(open(f)) for f in glob.glob(acc + '/rewrite/evidence/*/within.yaml')]
size = lambda d: sum(len(str(e.get('from', '')).split()) for x in d.values() for e in x.values())
if size(a) != size(b) + sum(map(size, within)): print('IDs in later.yaml: %d before, %d now and %d within; the same ID under two joined entries counts once' % (size(a), size(b), sum(map(size, within))))
print(sh(*run, 'cuts', ids[1], env=env).stdout[:1500]); print(sh(*run, 'cites', env=env).stdout[:600])
print('\n'.join(['FAULT: ' + f for f in faults]) or 'All right.'); print(tmp)
if not faults: shutil.rmtree(tmp); shutil.rmtree(os.path.expanduser('~/.claude/projects/') + re.sub(r'[^A-Za-z0-9]', '-', tmp), ignore_errors=True)
sys.exit(bool(faults))
