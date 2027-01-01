# Writes the old episodes anew, by the steps that three accounts were made with, which the curator accepted on 31 December 2026.
#
#   python3 run.py go [STRETCH...]     all stretches of stretches.json that are not in place yet, in its order, or those named. Goes on after any
#                                      stop where it stood: the same command again. --wide N: accounts at a time, 10 if not given.
#                                      --join-only: the first step alone, then halt; `cuts` prints what it decided
#   python3 run.py status              how many accounts are done and left, what runs, what failed, the tokens written and what the rest will cost
#   python3 run.py cuts [STRETCH...]   which old files were joined and which split, with the reason, and where a writer found the cut wrong
#   python3 run.py stop                no new step starts, and the steps that run come to their end
#   python3 run.py cites               the old names that the tree still cites and that are gone, once all is in place
#
# The steps, each a headless session, since the writer is resumed twice. What a worker is asked to do stands in the briefs beside this file.
#   join    join.md   for each stretch: which of its old files are one talk, and which holds two -> cuts/STRETCH.json
#   read    read.md   for each account: a worker reads the days, saves its own page, then opens the old files and compares
#   anew    anew.md   the same worker writes the account anew, by write.md
#   second  read.md   a fresh worker holds the new account against the days, as the first one did with the old
#   cut     cut.md    the writer mends what that one found, and cuts the account to what can be heard
# When all accounts of a stretch are written, the stretch is put in place in one commit: the new files into ../episodes/, the old ones into
# ../evidence/before-the-rewrite/, ../later.yaml in line with it, the readers' pages and the writers' answers into evidence/STRETCH/. Until then the
# tree has the old files, so a stop never leaves a stretch half in place. An entry of later.yaml whose day now lies within its episode leaves it and
# stands in evidence/STRETCH/within.yaml. The state is under tmp/rewrite/ of the repository (ignored by git).
import ctypes, datetime, fcntl, glob, json, os, queue, re, shutil, signal, subprocess, sys, threading, time, uuid
HERE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.dirname(HERE)
ROOT = subprocess.run(['git', '-C', HERE, 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
sys.path.insert(0, ACC); import episode
T = ROOT + '/tmp/rewrite/'; STATE = T + 'state.json'; STOP = T + 'stop'
CLAUDE = os.environ.get('CLAUDE_BIN', 'claude'); PUSH = os.environ.get('REWRITE_PUSH', '1') == '1'     # a test sets both
PROJECTS = os.path.expanduser('~/.claude/projects/'); TOOLS = ('Bash', 'Read', 'Write', 'Edit', 'Grep', 'Glob')
def talk(session, cwd=ROOT): return PROJECTS + re.sub(r'[^A-Za-z0-9]', '-', cwd) + '/' + session + '.jsonl'     # its transcript, by the folder it works in
POINT = 3.6e6                              # tokens written for one point of the curator's week: 47M took 13 points on 31 December 2026
WORDS = 1250                               # above it the writer is asked once more to cut
STEPS = ['read', 'anew', 'second', 'cut']
TEXT_NOT = ('from', 'commits', 'workers', 'docs', 'phases', 'kind')
lock = threading.RLock(); install_lock = threading.Lock(); halt = threading.Event()
def load(p, other=None): return json.load(open(p)) if os.path.exists(p) else other
def save(p, d):
    open(p + '.new', 'w').write(json.dumps(d, indent=1, ensure_ascii=False)); os.replace(p + '.new', p)
stretches = load(HERE + '/stretches.json'); by_id = {s['id']: s for s in stretches}
state = load(STATE, {})                    # KEY: {session, steps: {STEP: the minute it ended}, tokens: {SESSION: written}, failed: why}; 'in place': [STRETCH...]
def put(key, **new):
    with lock: state.setdefault(key, {}).update(new); save(STATE, state)
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime('%m-%d %H:%M')
def say(*x): print(now(), *x, flush=True)
def cut_of(s): return load('%s/cuts/%s.json' % (HERE, s))
def old_path(name):                        # an old file, or the one on the static numerals, which never had the first form
    for d in ('episodes', 'evidence/before-the-rewrite', 'evidence/second-form'):
        if os.path.exists('%s/%s/%s.yaml' % (ACC, d, name)): return '%s/%s/%s.yaml' % (ACC, d, name)
def written(session, cwd=ROOT):            # tokens written by a session: input and what went into the cache, each answer once
    seen = {}
    try:
        for l in open(talk(session, cwd), encoding='utf-8'):
            if '"usage"' not in l: continue
            m = json.loads(l).get('message') or {}; u = m.get('usage')
            if u: seen[m.get('id')] = u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
    except (OSError, ValueError): pass
    return sum(seen.values())
def words(path): return sum(len(v.split()) for k, v in episode.read(open(path, encoding='utf-8').read()).items() if k not in TEXT_NOT)
def sound(path):
    r = subprocess.run([sys.executable, ACC + '/episode.py', path], capture_output=True, text=True)
    return '' if r.returncode == 0 else (r.stdout + r.stderr)[-1500:]

def die_with_me(): ctypes.CDLL('libc.so.6').prctl(1, signal.SIGTERM)     # a session does not outlive the runner, or it would work twice
class Stopped(Exception): pass
def call(key, step, prompt, session, fresh, cwd=ROOT, model='opus', effort='high', tools=TOOLS, more=('--allowedTools',) + TOOLS):
    """One step of a session. Gives its last message. A step that was cut off, by a stop or a fault, is taken up again in the same session.
    The arcs (../../arcs/make.py) use it too, and give their workers other folders and tools."""
    if halt.is_set() or os.path.exists(STOP): raise Stopped
    begun = os.path.exists(talk(session, cwd))
    if state.get(key, {}).get('running') == step and begun:
        prompt = 'You were cut off in the middle of this step. Look first at what your last call did and what stands in your file already, and go on from there. The task of the step was:\n\n' + prompt
    how = ['--session-id', session] if fresh and not begun else ['--resume', session]
    put(key, running=step, since=now()); why = ''
    for go in range(3):
        if go:
            if halt.is_set() or os.path.exists(STOP): raise Stopped
            time.sleep(float(os.environ.get('REWRITE_WAIT', 60)) * go * go); how = ['--resume', session] if os.path.exists(talk(session, cwd)) else how
            text = 'You were cut off (%s). Look first at what your last call did and what stands in your file already, and go on from there. The task of the step was:\n\n%s' % (why[:200], prompt)
        else: text = prompt
        out = '%scalls/%s.%s.%d.json' % (T, key.replace('/', '__'), step, int(time.time()))
        with open(out, 'w') as o, open(out[:-5] + '.err', 'w') as e:
            try:
                p = subprocess.run([CLAUDE, '-p', '--model', model, '--effort', effort] + how + ['--permission-mode', 'acceptEdits', '--tools', *tools, *more,
                    '--output-format', 'json'], input=text, text=True, stdout=o, stderr=e, cwd=cwd,
                    env={**os.environ, 'FORTRESS_HEADLESS': '1'}, timeout=3600, preexec_fn=die_with_me)
                code = p.returncode
            except subprocess.TimeoutExpired: code = 'an hour'
        with lock: t = state[key].setdefault('tokens', {}); t[session] = written(session, cwd); save(STATE, state)
        try: d = json.load(open(out))
        except ValueError: d = {}
        if code == 0 and d and not d.get('is_error'): return d.get('result') or ''
        why = str(d.get('result') or open(out[:-5] + '.err').read()[-400:] or code).strip()
        say(key, step, 'broke off:', why[:200])
        if re.search(r'(usage|weekly|session|hour) limit|limit reached|hit your|out of .*usage|credit balance', why, re.I):
            halt.set(); say('The limit of the week or the hour is reached. Nothing new starts; the same command goes on later.'); raise Stopped
    raise RuntimeError(why[:300] or 'no answer')
def mark(key, step, answer):
    with lock:
        s = state[key]; s.setdefault('steps', {})[step] = now(); s.setdefault('answers', {})[step] = answer; s.pop('running', None); s.pop('failed', None); save(STATE, state)
def session_for(key, name):                # the ID stands in the state before the session starts
    if name not in state.get(key, {}): put(key, **{name: str(uuid.uuid4())})
    return state[key][name]

def cut_wrong(c, s):                       # what is wrong with a cut: nothing of the old files may be lost
    bad = []; pieces = c.get('pieces') or {}; stand = [f for g in c.get('groups', []) for f in g.get('files', [])]
    for f in s['files']:
        if f in pieces:
            if len(pieces[f]) < 2: bad.append('%s has a single piece' % f)
            bad += ['%s/%s stands in no group' % (f, k) for k in pieces[f] if '%s/%s' % (f, k) not in stand and f not in stand]
        elif f not in stand: bad.append(f + ' stands in no group')
    known = set(s['files']) | {'%s/%s' % (f, k) for f in pieces for k in pieces[f]}
    bad += ['no such file or piece in this stretch: ' + f for f in stand if f not in known]
    names = [g.get('name') for g in c.get('groups', [])]
    for g in c.get('groups', []):
        n = g.get('name') or ''
        if not re.match(r'^\d\d-\d\d-[a-z0-9-]+$', n): bad.append('a name has the form MM-DD-short-name: %r' % n)
        if names.count(n) > 1: bad.append('two groups have the name ' + n)
        if n not in s['files'] and (os.path.exists('%s/episodes/%s.yaml' % (ACC, n)) or any(n == h.get('name') for o in stretches if o is not s for h in (cut_of(o['id']) or {}).get('groups', []))): bad.append('the name belongs to an episode of another stretch: ' + n)
        for k in ('from', 'to'):
            if not re.match(r'^2026-\d\d-\d\d$', str(g.get(k))): bad.append('%s: %s is no day like 2026-09-24' % (n, k))
        if not g.get('topic') or not g.get('files') or not g.get('phases'): bad.append(n + ': topic, phases or files are missing')
        if (len(g.get('files', [])) > 1 or any('/' in f for f in g.get('files', []))) and not g.get('why'): bad.append(n + ': a join or a piece needs its why')
    return bad
def join(s):
    path = '%s/cuts/%s.json' % (HERE, s['id']); key = s['id']
    if load(path) and 'join' in state.get(key, {}).get('steps', {'join': 1}): return
    draft = T + 'cuts/%s.json' % key; ses = session_for(key, 'reader')
    prompt = 'Read your brief and follow it: %s/join.md\n\nStretch: %s\nPhases: %s\nOld files, in %s/episodes/: %s\nYour file: %s' % (HERE, key, ', '.join(map(str, s['phases'])), ACC, ', '.join(f + '.yaml' for f in s['files']), draft)
    answer = call(key, 'join', prompt, ses, True)
    for go in range(3):
        try: c = load(draft, {}); bad = cut_wrong(c, s)
        except (ValueError, AttributeError, TypeError) as e: bad = ['no JSON of the form that the brief asks for: %s' % e]
        if not bad: break
        if go == 2: raise RuntimeError('the cut is not sound: ' + '; '.join(bad)[:300])
        put(key, running=None); answer = call(key, 'join', 'Your file %s has faults:\n- %s\n\nMend them in the file. Your last message is one line.' % (draft, '\n- '.join(bad)), ses, False)
    c['groups'].sort(key=lambda g: (g['from'], g['name']))
    with lock:                             # two stretches can choose one name at the same time
        bad = cut_wrong(c, s)
        if bad: raise RuntimeError('; '.join(bad)[:300])
        save(path, c); mark(key, 'join', answer)
    say(key, 'joined: %d old files, %d accounts' % (len(s['files']), len(c['groups'])))

def account(s, g):
    key = s['id'] + '/' + g['name']; n = g['name']; done = lambda st: st in state.get(key, {}).get('steps', {})
    pieces = (cut_of(s['id']).get('pieces') or {}); olds = []
    for f in g['files']:
        name, _, k = f.partition('/')
        olds.append(old_path(name) + (', of which only this part belongs to these days: "%s"' % pieces[name][k] if k else ''))
    page = T + 'pages/%s.md' % n; new = T + 'episodes/%s.yaml' % n; copy = T + 'account/%s.yaml' % n; second = T + 'second/%s.md' % n
    days = 'Topic: %s\nDays: %s to %s\nPhases of the talk that touch it: %s' % (g['topic'], g['from'], g['to'], ', '.join(map(str, g['phases'])))
    brief = lambda b: 'Read your brief and follow it: %s/%s\n\n' % (HERE, b)
    writer = session_for(key, 'reader')
    def there(p):
        if not os.path.exists(p) or os.path.getsize(p) < 400: raise RuntimeError('the file was not written: ' + p)
    if not done('read'):
        a = call(key, 'read', brief('read.md') + days + '\nYour file: %s\nThe account, for later: %s' % (page, '\n  and '.join(olds)), writer, True); there(page); mark(key, 'read', a)
    if not done('anew'):
        a = call(key, 'anew', brief('anew.md') + 'Your file: %s' % new, writer, False); there(new); mend(key, 'anew', new, writer); mark(key, 'anew', a)
    if not done('second'):
        shutil.copy(new, copy)
        a = call(key, 'second', brief('read.md') + days + '\nYour file: %s\nThe account, for later: %s' % (second, copy), session_for(key, 'fresh'), True); there(second); mark(key, 'second', a)
    if not done('cut'):
        try: words(new)
        except Exception: shutil.copy(copy, new)       # a stop in the middle of a write left it empty or broken
        a = call(key, 'cut', brief('cut.md') + 'Your file: %s\nThe reader\'s report: %s\nWords in your fields of text: %d' % (new, second, words(new)), writer, False); there(new)
        mend(key, 'cut', new, writer)
        if words(new) > WORDS: put(key, running=None); call(key, 'cut', 'The fields of text of %s still have %d words, and some 1,000 can be heard. Cut it to that, by the same brief, and run episode.py on it. Your last message is one line.' % (new, words(new)), writer, False); mend(key, 'cut', new, writer)
        mark(key, 'cut', a); say(key, 'written, %d words' % words(new))
def mend(key, step, path, session):
    for go in range(3):
        bad = sound(path)
        if not bad: return
        if go == 2: raise RuntimeError('not sound: ' + bad[-250:])
        put(key, running=None); call(key, step, 'episode.py finds this wrong with your file:\n%s\nMend it, and run episode.py on it until it is sound. Your last message is one line.' % bad, session, False)

def git(*a, ok=True):
    for go in range(20):
        r = subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True)
        if r.returncode and 'index.lock' in r.stderr: time.sleep(3); continue
        break
    if r.returncode and ok: raise RuntimeError('git %s: %s' % (a[0], (r.stderr or r.stdout)[-300:]))
    return r
def in_head(path):                         # a file as the last commit has it, or nothing
    r = git('show', 'HEAD:' + os.path.relpath(path, ROOT), ok=False); return r.stdout if r.returncode == 0 else None
def later(s, groups, olds):                # later.yaml by the new names, from the text of the last commit; and what no longer lies after its episode
    head = in_head(ACC + '/later.yaml'); top = ''.join(l for l in head.splitlines(True) if l.startswith('#')); d = episode.read(head) or {}
    into = {}
    for g in groups:
        for f in sorted(g['files'], key=lambda f: '/' in f): into.setdefault(f.partition('/')[0], g['name'])
    end = {g['name']: re.findall(r'\d{4}-\d\d-\d\d', episode.read(open(T + 'episodes/%s.yaml' % g['name'], encoding='utf-8').read())['when'])[-1] for g in groups}
    out, within = {}, {}
    for n, entries in d.items():
        to = into.get(n, n) if n in olds else n
        for day, e in entries.items():
            home = within if to in end and day <= end[to] else out
            o = home.setdefault(to, {})
            if day not in o: o[day] = dict(e); continue
            for k, v in e.items():
                have = o[day].get(k); o[day][k] = v if not have else have if v == have else ' '.join(dict.fromkeys((have + ' ' + v).split())) if k == 'from' else have + ('\n' if k == 'what' else ', ') + v
    pat = re.compile(r'(?<![\w/-])(%s)(?![\w-])' % ('|'.join(map(re.escape, olds)) or '(?!)'))      # the text of an entry names an old file: it lies elsewhere now
    for home in (out, within):
        for entries in home.values():
            for e in entries.values():
                if e.get('what'): e['what'] = pat.sub(r'evidence/before-the-rewrite/\1', e['what'])
    form = lambda x: episode.form({n: dict(sorted(v.items())) for n, v in x.items()})
    return top + form(out), form(within) if within else ''
def install(s):
    """All of it is made from the last commit, so it can be done again from the start after a stop at any place."""
    with install_lock:
        if in_head('%s/evidence/%s/answers.md' % (HERE, s['id'])) is not None:                # committed already, and a stop came before the state knew
            with lock: state.setdefault('in place', []).append(s['id']); save(STATE, state)
            return
        groups = cut_of(s['id'])['groups']; olds = [f for f in s['files'] if in_head('%s/episodes/%s.yaml' % (ACC, f)) is not None]
        text, within = later(s, groups, olds); ev = '%s/evidence/%s' % (HERE, s['id']); paths = set()
        def write(p, t):
            os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(t); paths.add(p)
        for f in olds:
            write('%s/evidence/before-the-rewrite/%s.yaml' % (ACC, f), in_head('%s/episodes/%s.yaml' % (ACC, f)))
            p = '%s/episodes/%s.yaml' % (ACC, f); paths.add(p)
            if os.path.exists(p): os.remove(p)
        answers = '<!-- What the workers of this stretch said at the end of each step: what changed, what was left out, what came up about later days (for later.yaml), and whether the old files were rightly put together. Written by `run.py`. -->\n\n# %s\n' % s['id']
        for g in groups:
            n = g['name']; st = state['%s/%s' % (s['id'], n)]
            write('%s/episodes/%s.yaml' % (ACC, n), open(T + 'episodes/%s.yaml' % n, encoding='utf-8').read())
            for d in ('pages', 'second'): write('%s/%s-%s.md' % (ev, n, d), open(T + '%s/%s.md' % (d, n), encoding='utf-8').read())
            answers += '\n## %s\n\n%s\n' % (n, '\n\n'.join('**%s.** %s' % (k, st['answers'][k].strip()) for k in ('anew', 'cut')))
        write(ev + '/answers.md', answers); write(ACC + '/later.yaml', text)
        if within: write(ev + '/within.yaml', within)
        paths.add('%s/cuts/%s.json' % (HERE, s['id']))
        bad = sound(ACC + '/later.yaml') or ''.join(sound('%s/episodes/%s.yaml' % (ACC, g['name'])) for g in groups)
        paths.add(ACC + '/later.yaml'); rel = sorted(os.path.relpath(p, ROOT) for p in paths)
        if bad:                            # the tree as the last commit has it, or the next stretch finds episodes missing that later.yaml names
            for p in paths - {'%s/cuts/%s.json' % (HERE, s['id'])}:
                was = in_head(p)
                if was is not None: open(p, 'w', encoding='utf-8').write(was)
                elif os.path.exists(p): os.remove(p)
            raise RuntimeError('not sound in place: ' + bad[-250:])
        git('add', '-A', '--', *rel)
        if git('diff', '--cached', '--quiet', '--', *rel, ok=False).returncode:
            git('commit', '-q', '-m', 'Episodes written anew, stretch %s: %d accounts in place of %d old files\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB' % (s['id'], len(groups), len(olds)), '--', *rel)
        with lock: state.setdefault('in place', []).append(s['id']); save(STATE, state)
        with lock: state.get(s['id'], {}).pop('failed', None); save(STATE, state)
        say(s['id'], 'is in place: %d accounts for %d old files' % (len(groups), len(olds)))
        if PUSH and git('push', '--atomic', 'origin', 'main', 'main:claude/worker-brief-fable-vnnuv8', 'main:blinded-fable', ok=False).returncode: say('The push failed; the next stretch pushes this one too.')

def go(ids, wide, join_only):
    os.makedirs(T, exist_ok=True)
    for d in ('calls', 'cuts', 'pages', 'episodes', 'account', 'second'): os.makedirs(T + d, exist_ok=True)
    one = open(T + 'lock', 'w')
    try: fcntl.flock(one, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: sys.exit('It runs already.')
    if os.path.exists(STOP): os.remove(STOP)
    q = queue.PriorityQueue(); order = {s['id']: i for i, s in enumerate(stretches)}; open_ = {}; left = [0]
    def ready(s): return all('cut' in state.get('%s/%s' % (s['id'], g['name']), {}).get('steps', {}) for g in cut_of(s['id'])['groups'])
    def add(*x):
        with lock: left[0] += 1
        q.put(x)
    def follow(s):                         # the accounts of a stretch that is joined, or its last step
        if join_only: return
        if ready(s): return add(order[s['id']], 0, 'install', s['id'], None)
        for i, g in enumerate(cut_of(s['id'])['groups']):
            if 'cut' not in state.get('%s/%s' % (s['id'], g['name']), {}).get('steps', {}): add(order[s['id']], i + 1, 'account', s['id'], i)
    def work():
        while True:
            with lock:
                if not left[0]: return
            try: _, _, what, sid, i = q.get(timeout=1)
            except queue.Empty: continue
            s = by_id[sid]; key = sid if i is None else '%s/%s' % (sid, cut_of(sid)['groups'][i]['name'])
            try:
                if halt.is_set() or os.path.exists(STOP): continue
                if what == 'join': join(s); follow(s)
                elif what == 'account':
                    account(s, cut_of(sid)['groups'][i])
                    with lock: last = ready(s) and sid not in open_; open_.update({sid: 1} if last else {})
                    if last: key = sid; install(s)
                else: install(s)
            except Stopped: pass
            except Exception as e: put(key, failed='%s: %s' % (what, str(e)[:400])); say(key, 'FAILED:', str(e)[:300])
            finally:
                with lock: left[0] -= 1
    for s in stretches:
        if (ids and s['id'] not in ids) or s['id'] in state.get('in place', []): continue
        if cut_of(s['id']): follow(s)
        else: add(order[s['id']], 0, 'join', s['id'], None)
    say('%d stretches to go, %d at a time' % (len({x[3] for x in q.queue}), wide))
    ts = [threading.Thread(target=work, daemon=True) for _ in range(wide)]; [t.start() for t in ts]; [t.join() for t in ts]
    one.close(); say('Ended.'); status()

def status():
    st = load(STATE, {}); placed = st.get('in place', []); tok = lambda k: sum(st.get(k, {}).get('tokens', {}).values())
    joins = accounts = done = files = 0; spent_done = 0; olds_cut = groups_cut = olds_left = 0; live = []; failed = []
    for s in stretches:
        c = cut_of(s['id']); files += len(s['files']); joins += tok(s['id'])
        for k, v in st.items():
            if k != 'in place' and (k == s['id'] or k.startswith(s['id'] + '/')):
                if v.get('failed'): failed.append('%s: %s' % (k, v['failed']))
                if v.get('running'): live.append((v.get('since', ''), k, v['running']))
        if not c: olds_left += len(s['files']); continue
        olds_cut += len(s['files']); groups_cut += len(c['groups'])
        for g in c['groups']:
            k = '%s/%s' % (s['id'], g['name'])
            if 'cut' in st.get(k, {}).get('steps', {}): done += 1; spent_done += tok(k)
    total = sum(sum(v.get('tokens', {}).values()) for k, v in st.items() if isinstance(v, dict))
    ratio = groups_cut / olds_cut if olds_cut >= 20 else 0.4; left = groups_cut - done + olds_left * ratio
    each = spent_done / done if done else 5e5; half = total - spent_done - joins; njoin = sum(1 for s in stretches if tok(s['id'])); jleft = sum(1 for s in stretches if not cut_of(s['id']))
    rest = max(0, left * each - half) + jleft * (joins / njoin if njoin else 1.5e5)
    began = [int(f.split('.')[-2]) for f in glob.glob(T + 'calls/*.read.*.json')]; pace = ''
    if done >= 5 and left: pace = ' At this pace it ends at about %s UTC.' % (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(seconds=(time.time() - min(began)) / done * left)).strftime('%H:%M')
    try: one = open(T + 'lock'); fcntl.flock(one, fcntl.LOCK_EX | fcntl.LOCK_NB); runs = False
    except OSError: runs = os.path.exists(T + 'lock')
    print('%s UTC: %d of %s%.0f accounts finished, %d of %d stretches in place. %.1fM tokens, some %.1f points of the week; the rest some %.0fM, %.1f points%s.%s%s' % (now(), done, 'about ' if olds_left else '', done + left,
        len(placed), len(stretches), total / 1e6, total / POINT, rest / 1e6, rest / POINT, '' if done else " by the trial's 500K an account", pace if runs else ' Nothing runs.', ' %d FAILED.' % len(failed) if failed else ''))
    at = [w for _, _, w in live]
    if at: print(('At work: ' if runs else 'Cut off: ') + ', '.join('%d %s' % (at.count(k), t) for k, t in (('join', 'putting old files together'), ('read', 'reading the days'), ('anew', 'writing'), ('second', 'reading as the second'), ('cut', 'cutting')) if k in at))
    for f in failed: print('FAILED, tried again by the next go:', f)
def cuts(ids):
    for s in stretches:
        c = cut_of(s['id'])
        if not c or (ids and s['id'] not in ids): continue
        print('\n%s: %d old files, %d accounts' % (s['id'], len(s['files']), len(c['groups'])))
        for g in c['groups']:
            if len(g['files']) > 1 or '/' in g['files'][0]: print('- %s, from %s. %s' % (g['name'], ' and '.join(g['files']), g['why']))
        for f, ps in (c.get('pieces') or {}).items(): print('- split: %s: %s' % (f, '; '.join('%s, %s' % x for x in ps.items())))
        for b in c.get('beside') or []: print('- beside:', b)
        for k, v in state.items():
            if k.startswith(s['id'] + '/'):
                for st, a in v.get('answers', {}).items():
                    for l in re.findall(r'^\W*The cut:\W*(.+)', a, re.M):
                        if not re.match(r'fits\W*$', l): print('- the writer of %s on the cut: %s' % (k.split('/')[1], l))
def cites():
    have = {os.path.basename(f)[:-5] for f in glob.glob(ACC + '/episodes/*.yaml')}
    for f in sorted({f for s in stretches for f in s['files']} - have):
        r = git('grep', '-l', '-F', f, '--', '.', ':!%s' % os.path.relpath(HERE, ROOT), ':!%s/evidence' % os.path.relpath(ACC, ROOT), ':!*/later.yaml', ok=False).stdout.split()
        if r: print(f, '->', ', '.join(r))
if __name__ == '__main__':
    a = sys.argv[1:]; wide = 10; only = '--join-only' in a; a = [x for x in a if x != '--join-only']
    if '--wide' in a: i = a.index('--wide'); wide = int(a[i + 1]); del a[i:i + 2]
    ids = a[1:]; unknown = [x for x in ids if x not in by_id]
    if unknown: sys.exit('no such stretch: ' + ', '.join(unknown))
    if a[:1] == ['go']: go(ids, wide, only)
    elif a == ['status']: status()
    elif a[:1] == ['cuts']: cuts(ids)
    elif a == ['stop']: open(STOP, 'w').close(); print('No new step starts. Steps that run come to their end.')
    elif a == ['cites']: cites()
    else: print(''.join(l[2:] if l.startswith('# ') else l[1:] for l in open(__file__) if l.startswith('#'))); sys.exit(2)
