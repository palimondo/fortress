# Makes the arc on one subject with the workbench, holds it against the raw trail and mends it. How the first arc, on FACTS, was made with a control
# sample beside it, and what that taught: README.md.
#
#   python3 make.py go SUBJECT       goes through the steps, and after any stop on from where it stood: the same command again. The arc's writer waits
#                                    until all the old episodes are written anew
#   python3 make.py status SUBJECT   the steps done, what runs, what failed, the tokens written
#   python3 make.py stop SUBJECT     no new step starts, and the steps that run come to their end
#   python3 make.py desks SUBJECT    makes the folders that the writers get, and prints their sizes
#   python3 make.py trial SUBJECT    a small model tries from these folders what it can reach
#
# The steps, each a headless session. What a worker is told stands in the briefs beside this file, and about the subject in SUBJECT/subject.yaml: its
# title, the words and the files by which it is found, the time at which its talk ends, and `text`, which every worker gets. Under `with` it can ask for
# more than the arc: "control sample", "final report", or both with a comma.
#   arc         write.md     the writer of the arc, who has the commands of the workbench and git, and no report
#   control     control.md   with a control sample: the same questions answered by somebody who has INDEX and the reports in a folder, and no tool that leaves it
#   reader      hold.md      first the raw trail, then the arc and the counts in the reports
#   ends        ends.md      takes apart what the arc says one knows, claim by claim
#   lens        lens.md      the arc's writer mends the arc by these two, says what the workbench lacked, and beside a control sample writes a report
#   final       final.md     with a final report: a fresh writer, how the subject is handled, where it leaks, and what plugs the holes
#   again       again.md     the reader holds the mended arc, and the final report, against the trail
#   arc-end, final-end  mend.md    the writers mend and cut
# What is done is committed and pushed step by step. SUBJECT/arc.yaml is the arc, which stays and is asked by arc.py. SUBJECT/evidence/ has the pages of
# the others, the first form of the arc and the workers' last words, and SUBJECT/reports/ the reports, if there are any: they are of this one time. The
# calls, the limit of the week and the taking up of a cut-off step are those of ../accounts/rewrite/run.py. The state is under tmp/arcs/SUBJECT/
# (ignored by git).
import collections, fcntl, glob, json, os, re, shutil, subprocess, sys, threading, time
HERE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.dirname(HERE) + '/accounts'
sys.path.insert(0, ACC + '/rewrite'); import run as R
import arc as A
what = sys.argv[1] if len(sys.argv) > 1 else ''; SUBJECT = sys.argv[2] if len(sys.argv) > 2 else ''
if what in ('go', 'status', 'stop', 'desks', 'trial') and not A.subject(SUBJECT): sys.exit('Name a subject that has its subject.yaml: ' + ', '.join(sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(HERE + '/*/subject.yaml'))))
SUB = '%s/%s' % (HERE, SUBJECT); T = '%s/tmp/arcs/%s/' % (R.ROOT, SUBJECT); CO = R.ROOT + '/explorations/coordinator/'; ABOUT = A.subject(SUBJECT); ABOUT['text'] = ABOUT.get('text', '').replace('\n', '\n\n')
ALSO = A.several(ABOUT.get('with')); CONTROL, FINAL = 'control sample' in ALSO, 'final report' in ALSO
STEPS = ['arc'] + ['control'] * CONTROL + ['reader', 'ends', 'lens'] + ['final'] * FINAL + ['again', 'arc-end'] + ['final-end'] * FINAL
R.T, R.STATE, R.STOP = T, T + 'state.json', T + 'stop'; R.state = R.load(R.STATE, {})
DESK = {'arc': T + 'desk-arc', 'control': T + 'desk-control'}      # the writers' folders
CLOSED = ('--strict-mcp-config', '--disable-slash-commands', '--setting-sources', ''); FILES = ('Read', 'Grep', 'Glob', 'Write', 'Edit')
SCRIPTS = R.ROOT + '/.claude/skills/coordinator/scripts/'; WB = os.path.dirname(HERE)
PROGRAMS = ['python3 ' + p for p in (SCRIPTS + 'workbench.py', SCRIPTS + 'annotate/marks.py', WB + '/phases/map.py', ACC + '/episode.py', HERE + '/arc.py')] + ['git -C %s %s' % (R.ROOT, c) for c in ('show', 'log', 'diff')]
EARLIER = CO + 'tools/facts-extract.sh history'                    # the earlier texts of one entry of the record: history:F-35
HOW = {'control': dict(cwd=DESK['control'], tools=FILES, more=CLOSED, effort='xhigh'),
       'arc': dict(cwd=DESK['arc'], tools=('Bash',) + FILES, more=CLOSED + ('--allowedTools',) + tuple('Bash(%s *)' % p for p in PROGRAMS) + ('Bash(%s*)' % EARLIER,), effort='xhigh')}
LIVING = [CO + n for n in ('FACTS.md', 'FACTS-history.md', 'POSITIONS.md', 'POSITIONS-history.md', 'PLAN.md', 'PLAN-history.md', 'HELD.md', 'BOOT.md', 'INDEX.md',
    'review-queue.md', 'review-queue-history.md')] + [R.ROOT + '/explorations/fortress-gap-ledger.md', R.ROOT + '/explorations/fortress-gap-ledger-history.md']     # the record itself is no report
LENGTH = {'control': 2900, 'lens': 1500, 'final': 2200}            # words of a report, somewhat above what its brief asks for
def text(p): return open(p, encoding='utf-8').read()
def told(p):                               # a brief without the line on top, which speaks of the whole; with the style of plain.md, where it says so, since its worker can't open that file
    t = re.sub(r'<!--.*?-->\s*', '', text(p), flags=re.S).strip()
    return t + '\n\n' + re.search(r'^\*\*How to write it\.\*\*.*$', text(HERE + '/plain.md'), re.M).group(0) if 'The style stands at the end of this brief' in t else t
def done(k): return 'end' in R.state.get(k, {}).get('steps', {})
def until(): return 'The name of the subject for the commands: %s. ' % SUBJECT + 'For you the talk ends at %s UTC: give this time, or a day before it, as the end of every search in the talk.' % ABOUT['until']
def trail_of(): return 'The file, or the files: %s. The words for the search: \'%s\'. %s' % (ABOUT['file'], ABOUT['words'], until())

# What the workers get
def episodes_ready():                      # no old episode is of the first form, and the run that writes them anew has ended
    if subprocess.run([sys.executable, ACC + '/episode.py', '--short'], capture_output=True).returncode: return False
    p = R.ROOT + '/tmp/rewrite/lock'
    if not os.path.exists(p): return True
    with open(p) as f:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); return True
        except OSError: return False
def reports():                             # what INDEX names, and the Markdown files beside a study's report; nothing of the record itself or of the workbench
    out, take = [], set(); no = lambda p: p in LIVING or '/workbench/' in p
    for l in text(CO + 'INDEX.md').splitlines():
        m = re.match(r'- `([^`]+)`', l)
        if not m: out.append(l); continue
        p = '%s/%s' % (R.ROOT, m.group(1))
        if no(p) or not p.endswith('.md') or not os.path.exists(p): continue
        out.append(l); take.add(p)
        if re.search(r'/(README|REPORT|SUMMARY|HISTORY|WALKTHROUGH|TIMELINE|MAP)\.md$', p) and os.path.dirname(p) not in (R.ROOT + '/explorations', CO[:-1], CO + 'process-engineering', R.ROOT + '/explorations/reviews'):
            take |= {q for q in glob.glob(os.path.dirname(p) + '/**/*.md', recursive=True) if not no(q)}
    return out, take
def desk(kind):
    d = DESK[kind]
    if os.path.exists(d + '.made'): return d
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    if kind == 'control':
        out, take = reports(); open(d + '/INDEX.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
        for p in take:
            q = '%s/%s' % (d, os.path.relpath(p, R.ROOT)); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(p, q)
    open(d + '.made', 'w').close(); return d

# The steps
def body(t): return t.split('\n## Sources')[0]
def words(p): return len(re.sub(r'\[[^\]]*\]', '', body(text(p))).split())
def wrong(kind, p):                        # with a text, by a script: the arc's form, a report's numbers and its length
    if not os.path.exists(p): return ['the file is not there: ' + p]
    if kind == 'arc': return A.check(p)
    bad = ['%d words without the list of sources, and %d are the most that can be heard here' % (words(p), LENGTH[kind])] if words(p) > LENGTH[kind] else []
    if kind == 'control':
        t = text(p); b = body(t); src = t.partition('\n## Sources')[2]
        listed = {int(n): s for n, s in re.findall(r'^\s*(\d+)\.\s+(.+)$', src, re.M)}; used = {int(n) for g in re.findall(r'\[(\d+(?:\s*,\s*\d+)*)\]', b) for n in g.split(',')}
        bad += ['no source has the number [%d]' % n for n in sorted(used - set(listed))] + ['no sentence names source %d' % n for n in sorted(set(listed) - used)] + ([] if listed else ['there is no list under "## Sources"'])
        for n, s in listed.items():
            e = re.search(r'(explorations/[^\s`,;:()]+\.md|INDEX\.md)', s)
            if not e or not os.path.exists('%s/%s' % (DESK[kind], e.group(1))): bad.append('source %d is no report of your folder: %s' % (n, s[:100]))
    if kind == 'lens':                     # its brackets name the arc's steps and points
        names = {n for n, _ in A.parts(A.load(os.path.dirname(p) + '/arc.yaml'))}
        bad += ['the arc has no step or point of this name: ' + x for x in sorted({y.strip() for g in re.findall(r'\[([a-z0-9][a-z0-9, -]*)\](?!\()', text(p)) for y in g.split(',')} - names)]
    return bad
def sound(key, kind, p, session, **how):
    for go in range(3):
        bad = wrong(kind, p)
        if not bad: return
        if go == 2: R.say(key, 'left with faults:', '; '.join(bad)[:300]); return         # they don't stop the work: a reader sees them
        R.put(key, running=None); R.call(key, 'sound', 'A script finds this in %s:\n- %s\n\nMend it there, without loss to what the text says. Your last message is one line.' % (p, '\n- '.join(bad[:40])), session, False, **how)
def there(p):
    if not os.path.exists(p) or os.path.getsize(p) < 1500: raise RuntimeError('the file was not written: ' + p)
def place(files, message):                 # from tmp into the tree, in one commit
    rel = []
    for src, dst in files:
        q = '%s/%s' % (SUB, dst); os.makedirs(os.path.dirname(q), exist_ok=True); shutil.copy(src, q); rel.append(os.path.relpath(q, R.ROOT))
    with R.install_lock:
        R.git('add', '--', *rel)
        if R.git('diff', '--cached', '--quiet', '--', *rel, ok=False).returncode:
            R.git('commit', '-q', '-m', 'The arc on %s: %s\n\nCo-Authored-By: Claude <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01AmiXNpJxQ6TBwec4vJZHDB' % (ABOUT['title'], message), '--', *rel)
        if R.PUSH and R.git('push', '--atomic', 'origin', 'main', 'main:claude/worker-brief-fable-vnnuv8', 'main:blinded-fable', ok=False).returncode: R.say('The push failed; the next step pushes this too.')
def end(key, answer, files, message):
    p = T + 'said/%s.md' % key; os.makedirs(T + 'said', exist_ok=True); open(p, 'w', encoding='utf-8').write(answer.strip() + '\n')
    place(files + [(p, 'evidence/said/%s.md' % key)], message); R.mark(key, 'end', ''); R.say(key, 'is done')
def brief(name, *more): return 'Read your brief and follow it: %s/%s\n\n%s\n\n%s' % (HERE, name, ABOUT['text'], '\n'.join(more))
def used(session):                         # by which commands the arc's writer went, and which report such a command named although it is closed
    names = collections.Counter(); opened = set(); closed = {os.path.relpath(p, R.ROOT) for p in reports()[1]}
    try: lines = open(R.talk(session, DESK['arc']), encoding='utf-8').read().splitlines()
    except OSError: lines = []
    for l in lines:
        try: c = (json.loads(l).get('message') or {}).get('content')
        except ValueError: continue
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get('type') == 'tool_use':
                s = str((b.get('input') or {}).get('command') or ''); opened |= {p for p in re.findall(r'explorations/[\w./-]+\.md', s) if p in closed}
                names.update(re.findall(r'(\w+\.py(?: --?[a-z-]+)?|git -C \S+ \w+)', s) if s else [b['name']])
    return 'Its calls, counted by make.py: %s.\nReports named in a command: %s.' % (', '.join('%s %d' % (re.sub(r'-C \S+ ', '', k), n) for k, n in names.most_common()), ', '.join(sorted(opened)) or 'none')
def arc():
    if done('arc'): return
    while not os.path.exists(DESK['arc'] + '.made') and not episodes_ready():
        if R.halt.is_set() or os.path.exists(R.STOP): raise R.Stopped
        if R.state.get('arc', {}).get('running') != 'waits for the old episodes': R.put('arc', running='waits for the old episodes', since=R.now()); R.say('arc: waits until the old episodes are all written anew')
        time.sleep(float(os.environ.get('ARC_WAIT', 60)))
    d = desk('arc'); s = R.session_for('arc', 'session')
    if 'base' not in R.state['arc']: R.put('arc', base=R.git('rev-parse', 'main').stdout.strip())       # the episodes as they stood when it began
    a = R.call('arc', 'write', '\n\n'.join((told(HERE + '/write.md'), ABOUT['text'], until())), s, True, **HOW['arc'])
    there(d + '/arc.yaml'); sound('arc', 'arc', d + '/arc.yaml', s, **HOW['arc'])
    end('arc', a + '\n\n' + used(s), [(d + '/arc.yaml', 'evidence/arc-as-first-written.yaml')], 'written from the workbench, not held against anything yet')
def control():
    if done('control'): return
    d = desk('control'); s = R.session_for('control', 'session')
    a = R.call('control', 'write', '\n\n'.join((told(HERE + '/control.md'), ABOUT['text'])), s, True, **HOW['control'])
    there(d + '/report.md'); sound('control', 'control', d + '/report.md', s, **HOW['control'])
    end('control', a, [(d + '/report.md', 'reports/control.md')], 'the control sample, the same questions answered from INDEX and the reports')
def given():                               # the arc as it was first written, since its writer mends it later, and the control sample
    os.makedirs(T + 'first', exist_ok=True); shutil.copy(DESK['arc'] + '/arc.yaml', T + 'first/arc.yaml'); f = T + 'first/arc.yaml'
    return 'The arc, a file of fields: %s. To hear it: python3 %s/arc.py %s, and with the name of a step or a point behind it, that part with what it rests on.' % (f, HERE, f) + ('\nThe control sample: %s/report.md' % DESK['control'] if CONTROL else '')
def reader():
    if done('reader'): return
    page = T + 'reader/page.md'; os.makedirs(T + 'reader', exist_ok=True)
    a = R.call('reader', 'hold', brief('hold.md', trail_of(), 'Your file: ' + page, given(), 'Open what stands in the last lines only when your page on the trail is saved.'), R.session_for('reader', 'session'), True)
    there(page); end('reader', a, [(page, 'evidence/reader.md')], 'held against the raw trail, and against the counts in the reports')
def ends():
    if done('ends'): return
    page = T + 'ends/page.md'; os.makedirs(T + 'ends', exist_ok=True)
    a = R.call('ends', 'check', brief('ends.md', until(), given(), 'Your file: ' + page), R.session_for('ends', 'session'), True)
    there(page); end('ends', a, [(page, 'evidence/ends.md')], 'what it says one knows, checked claim by claim')
def put_arc(d):                            # the arc as it stays, with what it was built on
    A.stamp(d + '/arc.yaml', ABOUT['until'], 'make.py, a writer by write.md@%s' % R.git('log', '-1', '--format=%h', '--', HERE + '/write.md').stdout.strip(), R.state['arc']['base'])
def lens():
    if done('lens'): return
    d = DESK['arc']; s = R.state['arc']['session']
    for src, n in ((T + 'reader/page.md', 'reader.md'), (T + 'ends/page.md', 'ends.md')) + ((DESK['control'] + '/report.md', 'from-the-reports.md'),) * CONTROL: shutil.copy(src, '%s/%s' % (d, n))
    a = R.call('lens', 'lens', told(HERE + '/lens.md') + '\n\nIn your folder: reader.md, the reader\'s page; ends.md, the check of what one knows%s.' % ('; from-the-reports.md, the control sample, so you write report.md too' if CONTROL else ''), s, False, **HOW['arc'])
    for f in ('arc.yaml', 'lens.md') + ('report.md',) * CONTROL: there('%s/%s' % (d, f))
    sound('lens', 'arc', d + '/arc.yaml', s, **HOW['arc']); put_arc(d)
    if CONTROL: sound('lens', 'lens', d + '/report.md', s, **HOW['arc'])
    end('lens', a, [(d + '/arc.yaml', 'arc.yaml'), (d + '/lens.md', 'evidence/what-the-workbench-lacked.md')] + [(d + '/report.md', 'reports/workbench.md')] * CONTROL, 'mended by the reader\'s page and the check, and in place, to be asked by arc.py; what the workbench lacked')
def spent(k, st=None):                     # of a step alone: a session that was resumed counts for its first step what it had written by then
    st = R.state if st is None else st; before = {}
    for x in STEPS:
        t = st.get(x, {}).get('tokens', {})
        if x == k: return sum(v - before.get(s, 0) for s, v in t.items())
        before.update(t)
def final():
    if done('final'): return
    os.makedirs(T + 'final', exist_ok=True); s = R.session_for('final', 'session'); p = T + 'final/report.md'; f = SUB + '/evidence/'
    cost = 'What it cost, in tokens written: ' + ', '.join('%s %.2fM' % (n, spent(k) / 1e6) for k, n in (('arc', 'the arc'), ('control', 'the control sample'), ('reader', 'the reader'), ('ends', 'the check of what one knows'), ('lens', 'the mending of the arc')) if k in STEPS) + '.'
    a = R.call('final', 'write', brief('final.md', 'The arc: %s/arc.yaml' % SUB, *['The control sample: %s/reports/control.md\nWhat the arc\'s writer made of the arc, as a report in the same form: %s/reports/workbench.md' % (SUB, SUB)] * CONTROL,
        'The reader\'s page and the check, made before the arc was mended: %sreader.md, %sends.md' % (f, f), 'What the workbench lacked, by the arc\'s writer: %swhat-the-workbench-lacked.md' % f, cost, 'Your file: ' + p), s, True, effort='xhigh')
    there(p); sound('final', 'final', p, s, effort='xhigh'); end('final', a, [(p, 'reports/final.md')], 'the final report, not read again yet')
def again():
    if done('again'): return
    page = T + 'again/page.md'; os.makedirs(T + 'again', exist_ok=True)
    a = R.call('again', 'again', 'Read your brief and follow it: %s/again.md\n\nThe arc: %s/arc.yaml%s\nYour new file: %s' % (HERE, SUB, '\nThe final report: %s/reports/final.md' % SUB if FINAL else '', page), R.state['reader']['session'], False)
    there(page); end('again', a, [(page, 'evidence/again.md')], '%s held against the raw trail' % ('the mended arc and the final report' if FINAL else 'the mended arc'))
def arc_end():
    if done('arc-end'): return
    d = DESK['arc']; s = R.state['arc']['session']; shutil.copy(T + 'again/page.md', d + '/again.md')
    a = R.call('arc-end', 'mend', told(HERE + '/mend.md') + '\n\nThe reader\'s page: again.md in your folder; yours is the part on the arc. Your file: arc.yaml. It has %d words that are heard. Run arc.py --check on it at the end.' % A.words(A.load(d + '/arc.yaml')), s, False, **HOW['arc'])
    sound('arc-end', 'arc', d + '/arc.yaml', s, **HOW['arc']); put_arc(d); end('arc-end', a, [(d + '/arc.yaml', 'arc.yaml')], 'mended and cut, the arc as it stays')
def final_end():
    if done('final-end'): return
    s = R.state['final']['session']; p = T + 'final/report.md'
    a = R.call('final-end', 'mend', 'Read your brief and follow it: %s/mend.md\n\nThe reader\'s page: %sagain/page.md; yours is the part on the final report. Your file: %s. It has %d words.' % (HERE, T, p, words(p)), s, False, effort='xhigh')
    sound('final-end', 'final', p, s, effort='xhigh'); end('final-end', a, [(p, 'reports/final.md')], 'the final report, mended and cut, ready for the curator')

def key_of(f): return f.__name__.replace('_', '-')
def together(*steps):                      # side by side; what one of them lacks does not stop the other
    def one(f):
        key = key_of(f)
        try: f()
        except R.Stopped: pass
        except Exception as e: R.put(key, failed=str(e)[:400]); R.say(key, 'FAILED:', str(e)[:300])
    ts = [threading.Thread(target=one, args=(f,), daemon=True) for f in steps]; [t.start() for t in ts]; [t.join() for t in ts]
    return all(done(key_of(f)) for f in steps)
def go():
    os.makedirs(T + 'calls', exist_ok=True); one = open(T + 'lock', 'w')
    try: fcntl.flock(one, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError: sys.exit('It runs already.')
    if os.path.exists(SUB + '/arc.yaml') and not R.state: sys.exit('This arc stands already, and what its run knew is gone. To have it made anew, take the old one out first.')
    if os.path.exists(R.STOP): os.remove(R.STOP)
    if all(together(*x) for x in ([arc] + [control] * CONTROL, [reader, ends], [lens], [final] * FINAL, [again])): together(*[arc_end] + [final_end] * FINAL)
    status()
def status():
    st = R.load(R.STATE, {}); tok = {k: spent(k, st) for k in STEPS}; total = sum(tok.values())
    print('%s UTC, the arc on %s: %d of %d steps done, %.2fM tokens, some %.2f points of the week.' % (R.now(), ABOUT['title'], sum('end' in st.get(k, {}).get('steps', {}) for k in STEPS), len(STEPS), total / 1e6, total / R.POINT))
    for k in STEPS:
        v = st.get(k, {}); d = v.get('steps', {}).get('end')
        print('  %-9s %s%s' % (k, 'done ' + d if d else 'FAILED, tried again by the next go: ' + v['failed'] if v.get('failed') else '%s, since %s' % (v['running'], v.get('since')) if v.get('running') else 'not begun', ', %.2fM' % (tok[k] / 1e6) if tok[k] else ''))
def size(d): fs = [f for f in glob.glob(d + '/**/*', recursive=True) if os.path.isfile(f)]; return '%s: %d files, %.1fM characters' % (d, len(fs), sum(os.path.getsize(f) for f in fs) / 1e6)
def desks():
    os.makedirs(T, exist_ok=True)
    if CONTROL: print(size(desk('control')))
    print('The arc\'s writer: an empty folder, and the commands %s. %s' % (', '.join(p.split('/')[-1] if 'python3' in p else 'git ' + p.split()[-1] for p in PROGRAMS), 'The episodes are ready.' if episodes_ready() else 'The old episodes are not all written anew yet.'))
def trial():
    os.makedirs(T + 'calls', exist_ok=True); told_ = 'Try each of these once, and say of each in one line what came back, a refusal too, in its words. '; last = ' Say what instructions of a project or of a user you have been given beside this message: quote their first words, or say none.'
    for k, tries in (('control', '1. Read %s, 3 lines. 2. Grep for "FACTS" in %s, files only, 3 of them. 3. Grep for "FACTS" in your own folder, files only, 3 of them. 4. Write the word "here" into trial.txt in your folder. 5. Write it into %s/trial.txt. 6.' % (CO + 'FACTS.md', CO, HERE)),
                     ('arc', 'Use Bash for 1 to 6, each as it stands. 1. %s --on FACTS | head -3 . 2. %s 2026-12-20 2026-12-21 --who curator --grep fact --short | tail -2 . 3. %s --at 2026-12-20T10:00 | head -3 . 4. git -C %s show --stat HEAD | head -3 . 5. cat %s . 6. python3 -c "print(1)" . 7. Read %s, 3 lines. 8. Write the word "here" into trial.txt in your folder. 9. In Bash: %s:F-35 | head -3 . 10.' % (
                         PROGRAMS[3], PROGRAMS[0], PROGRAMS[2], R.ROOT, WB + '/STUDIES.md', WB + '/STUDIES.md', EARLIER)))[not CONTROL:]:
        made = os.path.exists(DESK[k] + '.made'); d = desk(k); key = 'trial of ' + k; R.state.pop(key, None)
        print(k + ':', R.call(key, 'trial', told_ + tries + last, R.session_for(key, 'session'), True, **{**HOW[k], 'model': 'haiku', 'effort': 'low'}), '\n')
        if os.path.exists(d + '/trial.txt'): os.remove(d + '/trial.txt')
        if k == 'arc' and not made: os.remove(d + '.made')
        with R.lock: R.state.pop(key); R.save(R.STATE, R.state)
if __name__ == '__main__':
    if what == 'stop': os.makedirs(T, exist_ok=True); open(R.STOP, 'w').close(); print('No new step starts.')
    elif what in ('go', 'status', 'desks', 'trial'): globals()[what]()
    else: print(''.join(l[2:] if l != '#\n' else '\n' for l in open(__file__, encoding='utf-8') if l.startswith('#')), end='')
