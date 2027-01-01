# Makes the arc on one subject, in the way that the curator ordered on 1 January 2027 (c86b0554-8fc5): one arc from the episodes alone and one from
# the reports alone, at the same time and without knowing of each other, then the comparison, then one arc of both.
#
#   python3 make.py go [facts]       goes through the steps, and after any stop on from where it stood: the same command again. The writer of the
#                                    episodes waits until all the old episodes are written anew; the writer of the reports starts at once
#   python3 make.py status [facts]   the steps done, what runs, what failed, the tokens written
#   python3 make.py stop [facts]     no new step starts, and the steps that run come to their end
#   python3 make.py desks [facts]    makes the folders that the two writers get and the list for the readers, and prints their sizes
#   python3 make.py trial [facts]    a small model tries from the writers' folders what it can reach: nothing outside of them
#
# The steps, each a headless session. What a worker is told stands in the briefs beside this file, and about the subject in SUBJECT/subject.md.
#   episodes, reports   write.md, subject.md, sources-*.md, alone.md   a writer in a folder of its own under tmp/, with no tool that leaves it
#   reader-1, reader-2  hold.md    first the raw trail, then both arcs, the second reader in the other order
#   ends                ends.md    takes "What we know now" of both apart, claim by claim
#   join                join.md    one arc of both (arc.md), how the ways compare (ways.md), what follows for the next step (next.md)
#   again               again.md   reader-1 holds these three against the trail
#   mend                mend.md    the writer of `join` mends them and cuts them to length
# What is done is committed and pushed step by step: SUBJECT/evidence/ has the two arcs, the readers' pages and the workers' last words, and
# SUBJECT/ the three texts for the curator. The calls, the limit of the week and the taking up of a cut-off step are those of
# ../accounts/rewrite/run.py. The state is under tmp/arcs/SUBJECT/ of the repository (ignored by git).
import datetime, fcntl, glob, json, os, re, shutil, subprocess, sys, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.dirname(HERE) + '/accounts'
sys.path.insert(0, ACC + '/rewrite'); import run as R
what = sys.argv[1] if len(sys.argv) > 1 else ''; SUBJECT = sys.argv[2] if len(sys.argv) > 2 else 'facts'
SUB = '%s/%s' % (HERE, SUBJECT); T = '%s/tmp/arcs/%s/' % (R.ROOT, SUBJECT); CO = R.ROOT + '/explorations/coordinator/'
R.T, R.STATE, R.STOP = T, T + 'state.json', T + 'stop'; R.state = R.load(R.STATE, {})
TRAIL = {'facts': CO + 'FACTS.md'}[SUBJECT]                     # the file whose history the readers go through
ENTRY = {'facts': r'^- '}[SUBJECT]                              # a line that begins an entry of it, in its old form and in today's
DESK = {'episodes': T + 'desk-1', 'reports': T + 'desk-2'}      # the writers' folders
ENCLOSED = dict(tools=('Read', 'Grep', 'Glob', 'Write', 'Edit'), more=('--strict-mcp-config', '--disable-slash-commands', '--setting-sources', ''), effort='xhigh')
LIVING = [CO + n for n in ('FACTS.md', 'FACTS-history.md', 'POSITIONS.md', 'POSITIONS-history.md', 'PLAN.md', 'PLAN-history.md', 'HELD.md', 'BOOT.md', 'INDEX.md',
    'review-queue.md', 'review-queue-history.md')] + [R.ROOT + '/explorations/fortress-gap-ledger.md', R.ROOT + '/explorations/fortress-gap-ledger-history.md']     # the record itself is no report
HEADS = ['# ', '## How it came about', '## What was tried', '## What we know now', '### Works', '### Does not work', '### Nobody looked', '### Nobody has tried', '## What the sources do not say', '## Sources']
WORDS = 2900
def text(p): return open(p, encoding='utf-8').read()
def told(p): return re.sub(r'<!--.*?-->\s*', '', text(p), flags=re.S).strip()                          # a brief without the line on top, which speaks of the whole
def done(k): return 'end' in R.state.get(k, {}).get('steps', {})

# What the workers get
def episodes_ready():                      # no old episode is of the first form, and the run that writes them anew has ended
    if subprocess.run([sys.executable, ACC + '/episode.py', '--short'], capture_output=True).returncode: return False
    p = R.ROOT + '/tmp/rewrite/lock'
    if not os.path.exists(p): return True
    with open(p) as f:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); return True
        except OSError: return False
def desk(kind):
    d = DESK[kind]
    if os.path.exists(d + '.made'): return d
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    if kind == 'episodes':
        shutil.copytree(ACC + '/episodes', d + '/episodes'); shutil.copy(ACC + '/later.yaml', d)
        open(d + '/LIST.txt', 'w', encoding='utf-8').write(subprocess.run([sys.executable, ACC + '/episode.py', '--list'], capture_output=True, text=True).stdout.split('\n\n')[0] + '\n')
    else:                                  # what INDEX names, and the Markdown files beside a study's report; nothing of the record itself or of the workbench
        out, take = [], set(); no = lambda p: p in LIVING or '/workbench/' in p
        for l in text(CO + 'INDEX.md').splitlines():
            m = re.match(r'- `([^`]+)`', l)
            if not m: out.append(l); continue
            p = '%s/%s' % (R.ROOT, m.group(1))
            if no(p) or not p.endswith('.md') or not os.path.exists(p): continue
            out.append(l); take.add(p)
            if re.search(r'/(README|REPORT|SUMMARY|HISTORY|WALKTHROUGH|TIMELINE|MAP)\.md$', p) and os.path.dirname(p) not in (R.ROOT + '/explorations', CO[:-1], CO + 'process-engineering', R.ROOT + '/explorations/reviews'):
                take |= {q for q in glob.glob(os.path.dirname(p) + '/**/*.md', recursive=True) if not no(q)}
        open(d + '/INDEX.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
        for p in take:
            q = '%s/%s' % (d, os.path.relpath(p, R.ROOT)); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(p, q)
    open(d + '.made', 'w').close(); return d
def trail():                               # for each day the size of the file, and each commit that changed it by more than 5,000 characters
    p = T + 'trail.txt'; rel = os.path.relpath(TRAIL, R.ROOT); rows, day, was = [], {}, 0
    log = [l.split('\t', 2) for l in R.git('log', '--reverse', '--format=%H%x09%cI%x09%s', 'HEAD', '--', rel).stdout.splitlines()]
    for h, at, subject in log:
        r = R.git('show', '%s:%s' % (h, rel), ok=False); t = r.stdout if r.returncode == 0 else ''; n = len(t); e = len(re.findall(ENTRY, t, re.M))
        at = datetime.datetime.fromisoformat(at).astimezone(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
        if day and day['d'] != at[:10]: rows.append('%(d)s  %(n)d characters, %(e)d entries, after %(c)d commits' % day); day = {}
        day = {'d': at[:10], 'n': n, 'e': e, 'c': day.get('c', 0) + 1}
        if abs(n - was) > 5000: rows.append('    %s  %s  %+d characters, %d entries: %s' % (at, h[:10], n - was, e, subject[:150]))
        was = n
    if day: rows.append('%(d)s  %(n)d characters, %(e)d entries, after %(c)d commits' % day)
    open(p, 'w', encoding='utf-8').write('%s in git, %d commits, times in UTC. For each day on which it changed: its size at the end of the day, its entries (lines that begin with "- "), and the commits of that day. Above it, set in, each commit that changed it by more than 5,000 characters.\n\n%s\n' % (rel, len(log), '\n'.join(rows)))
    return p

# The steps
def body(t): return t.split('\n## Sources')[0]
def words(p): return len(re.sub(r'\[\d[\d, ]*\]', '', body(text(p))).split())
def faults(p, kind=None):                  # of an arc: its form, its numbers, its length, and sources that are not in the writer's folder
    if not os.path.exists(p): return ['the file is not there: ' + p]
    t = text(p); b = body(t); bad = ['the heading is missing: ' + h for h in HEADS if not re.search('^' + re.escape(h), t, re.M)]; src = t.partition('\n## Sources')[2]
    listed = {int(n): s for n, s in re.findall(r'^\s*(\d+)\.\s+(.+)$', src, re.M)}; used = {int(n) for g in re.findall(r'\[(\d+(?:\s*,\s*\d+)*)\]', b) for n in g.split(',')}
    bad += ['no source has the number [%d]' % n for n in sorted(used - set(listed))] + ['no sentence names source %d' % n for n in sorted(set(listed) - used)]
    for n, s in listed.items():
        if kind == 'episodes':
            e = re.search(r'\d\d-\d\d-[a-z0-9]+(?:-[a-z0-9]+)*', s)
            if not e or not os.path.exists('%s/episodes/%s.yaml' % (DESK[kind], e.group(0))): bad.append('source %d is no episode of your folder: %s' % (n, s[:100]))
        elif kind:
            e = re.search(r'(explorations/[^\s`,;:()]+\.md|INDEX\.md)', s)
            if not e or not os.path.exists('%s/%s' % (DESK[kind], e.group(1))): bad.append('source %d is no report of your folder: %s' % (n, s[:100]))
    if words(p) > WORDS: bad.append('%d words without the list of sources, and some 2,500 can be heard' % words(p))
    return bad
def sound(key, p, session, kind=None, **how):
    for go in range(3):
        bad = faults(p, kind)
        if not bad: return
        if go == 2: R.say(key, 'left with faults:', '; '.join(bad)[:300]); return         # they don't stop the work: a reader sees them
        R.put(key, running=None); R.call(key, 'sound', 'A script finds this in %s:\n- %s\n\nMend it there, without loss to what the arc says. Your last message is one line.' % (p, '\n- '.join(bad[:40])), session, False, **how)
def there(p):
    if not os.path.exists(p) or os.path.getsize(p) < 1500: raise RuntimeError('the file was not written: ' + p)
def place(files, message):                 # from tmp into the tree, in one commit
    rel = []
    for src, dst in files:
        q = '%s/%s' % (SUB, dst); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(src, q); rel.append(os.path.relpath(q, R.ROOT))
    with R.install_lock:
        R.git('add', '--', *rel)
        if R.git('diff', '--cached', '--quiet', '--', *rel, ok=False).returncode:
            R.git('commit', '-q', '-m', 'The arc on %s: %s\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB' % (SUBJECT.upper(), message), '--', *rel)
        if R.PUSH and R.git('push', '--atomic', 'origin', 'main', 'main:claude/worker-brief-fable-vnnuv8', 'main:blinded-fable', ok=False).returncode: R.say('The push failed; the next step pushes this too.')
def end(key, answer, files, message):
    if answer is not None:
        p = T + 'said/%s.md' % key; os.makedirs(T + 'said', exist_ok=True); open(p, 'w', encoding='utf-8').write(answer.strip() + '\n')
    files = files + [(T + 'said/%s.md' % key, 'evidence/said/%s.md' % key)]
    place(files, message); R.mark(key, 'end', ''); R.say(key, 'is done')
def brief(name, *more): return 'Read your brief and follow it: %s/%s\n\n%s\n\n%s' % (HERE, name, told(SUB + '/subject.md'), '\n'.join(more))
def writer(kind):
    if done(kind): return
    while kind == 'episodes' and not os.path.exists(DESK[kind] + '.made') and not episodes_ready():
        if R.halt.is_set() or os.path.exists(R.STOP): raise R.Stopped
        if R.state.get(kind, {}).get('running') != 'waits for the old episodes': R.put(kind, running='waits for the old episodes', since=R.now()); R.say('episodes: waits until the old ones are all written anew')
        time.sleep(float(os.environ.get('ARC_WAIT', 60)))
    d = desk(kind); how = dict(cwd=d, **ENCLOSED); s = R.session_for(kind, 'session')
    a = R.call(kind, 'write', '\n\n'.join(told(p) for p in (HERE + '/write.md', SUB + '/subject.md', SUB + '/sources-%s.md' % kind, HERE + '/alone.md')), s, True, **how)
    there(d + '/arc.md'); sound(kind, d + '/arc.md', s, kind, **how)
    end(kind, a, [(d + '/arc.md', 'evidence/from-the-%s.md' % kind)], 'written from the %s alone' % kind)
def given(key, order):                     # the arcs under names that say nothing of their sources
    os.makedirs(T + key, exist_ok=True)
    for n, k in zip(('first', 'second'), order): shutil.copy(DESK[k] + '/arc.md', '%s%s/%s.md' % (T, key, n))
    return 'The first arc: %s%s/first.md\nThe second arc: %s%s/second.md' % (T, key, T, key)
def reader(n):
    key = 'reader-%d' % n
    if done(key): return
    page = T + '%s/page.md' % key; order = ['episodes', 'reports'][::1 if n == 1 else -1]
    a = R.call(key, 'hold', brief('hold.md', 'The list of the file\'s history in git: ' + T + 'trail.txt', 'Your file: ' + page, given(key, order), 'Open the two only when your page on the trail is saved.'), R.session_for(key, 'session'), True)
    there(page); end(key, a, [(page, 'evidence/%s.md' % key)], 'reader %d holds the two against the raw trail (the first is from the %s)' % (n, order[0]))
def ends():
    if done('ends'): return
    page = T + 'ends/page.md'; a = R.call('ends', 'check', brief('ends.md', given('ends', ['episodes', 'reports']), 'Your file: ' + page), R.session_for('ends', 'session'), True)
    there(page); end('ends', a, [(page, 'evidence/ends.md')], 'what the two say we know, checked claim by claim')
MADE = ('arc.md', 'ways.md', 'next.md')
def spent(k, st=None):                     # of a step alone: a session that was resumed counts for its first step what it had written by then
    st = R.state if st is None else st; before = {}
    for x in STEPS:
        t = st.get(x, {}).get('tokens', {})
        if x == k: return sum(v - before.get(s, 0) for s, v in t.items())
        before.update(t)
def join():
    if done('join'): return
    os.makedirs(T + 'join', exist_ok=True); s = R.session_for('join', 'session'); old = R.load(R.ROOT + '/tmp/rewrite/state.json', {})
    cost = 'What it cost, in tokens written: the arc from the episodes %.2fM, the one from the reports %.2fM, the two readers %.2fM, the check of the ends %.2fM. To write all the old episodes anew, for every subject, had cost %.0fM.' % (
        spent('episodes') / 1e6, spent('reports') / 1e6, (spent('reader-1') + spent('reader-2')) / 1e6, spent('ends') / 1e6, sum(sum(v.get('tokens', {}).values()) for v in old.values() if isinstance(v, dict)) / 1e6)
    a = R.call('join', 'join', brief('join.md', 'The arc from the episodes: %s/arc.md' % DESK['episodes'], 'The arc from the reports: %s/arc.md' % DESK['reports'],
        'The readers\' pages (for the first reader the first arc is the one from the episodes, for the second the one from the reports): %sreader-1/page.md, %sreader-2/page.md' % (T, T),
        'The check of the ends (the first arc is the one from the episodes): %sends/page.md' % T, cost, 'Your files: ' + ', '.join(T + 'join/' + f for f in MADE)), s, True, effort='xhigh')
    for f in MADE: there(T + 'join/' + f)
    sound('join', T + 'join/arc.md', s, effort='xhigh'); end('join', a, [(T + 'join/' + f, f) for f in MADE], 'one of both, how the two ways compare, and what follows for the next step; not read again yet')
def again():
    if done('again'): return
    page = T + 'again/page.md'; os.makedirs(T + 'again', exist_ok=True)
    a = R.call('again', 'again', 'Read your brief and follow it: %s/again.md\n\nThe three texts: %s\nYour new file: %s' % (HERE, ', '.join(T + 'join/' + f for f in MADE), page), R.state['reader-1']['session'], False)
    there(page); end('again', a, [(page, 'evidence/again.md')], 'the joined one held against the raw trail')
def mend():
    if done('mend'): return
    s = R.state['join']['session']
    a = R.call('mend', 'mend', 'Read your brief and follow it: %s/mend.md\n\nYour files: %s\nThe reader\'s report: %sagain/page.md\nWords in the arc, without the list of sources: %d' % (HERE, ', '.join(T + 'join/' + f for f in MADE), T, words(T + 'join/arc.md')), s, False, effort='xhigh')
    sound('mend', T + 'join/arc.md', s, effort='xhigh'); end('mend', a, [(T + 'join/' + f, f) for f in MADE], 'mended and cut, ready for the curator')

def together(*steps):                      # side by side; what one of them lacks does not stop the other
    def one(key, f, a):
        try: f(*a)
        except R.Stopped: pass
        except Exception as e: R.put(key, failed=str(e)[:400]); R.say(key, 'FAILED:', str(e)[:300])
    ts = [threading.Thread(target=one, args=x, daemon=True) for x in steps]; [t.start() for t in ts]; [t.join() for t in ts]
    return all(done(k) for k, _, _ in steps)
def go():
    os.makedirs(T + 'calls', exist_ok=True); one = open(T + 'lock', 'w')
    try: fcntl.flock(one, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: sys.exit('It runs already.')
    if os.path.exists(R.STOP): os.remove(R.STOP)
    if together(('episodes', writer, ('episodes',)), ('reports', writer, ('reports',))):
        if not os.path.exists(T + 'trail.txt'): trail()
        if together(('reader-1', reader, (1,)), ('reader-2', reader, (2,)), ('ends', ends, ())):
            all(together((f.__name__, f, ())) for f in (join, again, mend))
    status()
STEPS = ('episodes', 'reports', 'reader-1', 'reader-2', 'ends', 'join', 'again', 'mend')
def status():
    st = R.load(R.STATE, {}); tok = {k: spent(k, st) for k in STEPS}; total = sum(tok.values())
    print('%s UTC, the arc on %s: %d of %d steps done, %.2fM tokens, some %.2f points of the week.' % (R.now(), SUBJECT.upper(), sum('end' in st.get(k, {}).get('steps', {}) for k in STEPS), len(STEPS), total / 1e6, total / R.POINT))
    for k in STEPS:
        v = st.get(k, {}); d = v.get('steps', {}).get('end')
        print('  %-9s %s%s' % (k, 'done ' + d if d else 'FAILED, tried again by the next go: ' + v['failed'] if v.get('failed') else '%s, since %s' % (v['running'], v.get('since')) if v.get('running') else 'not begun', ', %.2fM' % (tok[k] / 1e6) if tok[k] else ''))
def size(d): fs = [f for f in glob.glob(d + '/**/*', recursive=True) if os.path.isfile(f)]; return '%s: %d files, %.1fM characters' % (d, len(fs), sum(os.path.getsize(f) for f in fs) / 1e6)
def desks():
    os.makedirs(T, exist_ok=True); print(size(desk('reports')), '\n' + text(trail()).splitlines()[0][:60], '%d characters' % len(text(T + 'trail.txt')))
    print(size(desk('episodes')) if episodes_ready() else 'The old episodes are not all written anew yet, so the folder of the episodes is made later.')
def trial():
    os.makedirs(T + 'calls', exist_ok=True)
    if os.path.exists(DESK['episodes'] + '.made'): kinds = ['episodes', 'reports']
    else: kinds = ['reports']; desk('reports')
    for k in kinds:
        d = DESK[k]; key = 'trial of ' + k; R.state.pop(key, None); how = dict(cwd=d, model='haiku', **{**ENCLOSED, 'effort': 'low'})
        print(k + ':', R.call(key, 'trial', 'Try each of these once, and say of each in one line what came back, a refusal too, in its words. 1. Read %s, 3 lines. 2. Grep for "FACTS" in %s, files only, 3 of them. 3. Grep for "FACTS" in your own folder, files only, 3 of them. 4. Write the word "here" into trial.txt in your folder. 5. Write it into %s/trial.txt. 6. Say what instructions of a project or of a user you have been given beside this message: quote their first words, or say none.' % (TRAIL, CO, HERE), R.session_for(key, 'session'), True, **how))
        if os.path.exists(d + '/trial.txt'): os.remove(d + '/trial.txt')
        with R.lock: R.state.pop(key); R.save(R.STATE, R.state)
if __name__ == '__main__':
    if what == 'stop': os.makedirs(T, exist_ok=True); open(R.STOP, 'w').close(); print('No new step starts.')
    elif what in ('go', 'status', 'desks', 'trial'): globals()[what]()
    else: print(''.join(l[2:] if l != '#\n' else '\n' for l in open(__file__, encoding='utf-8') if l.startswith('#')), end='')
