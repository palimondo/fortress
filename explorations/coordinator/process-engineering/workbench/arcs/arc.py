# The arcs, a lens on top of the episodes: one file for each subject, SUBJECT/arc.yaml, whose every step and every point of what we know leads down to its episodes, and from there to the messages. What the fields say: write.md. SUBJECT/subject.yaml has the words and the file by which the subject is found.
#
#   arc.py                            the arcs that there are, a line for each, and whether something newer has outdated them
#   arc.py facts                      an arc whole, to be heard. Also a path to a file of this form
#   arc.py facts end                  only what we know now; "steps": only what was tried
#   arc.py facts NAME                 a step or a point by its name, and below it what it rests on, down to the messages in a sentence each
#   arc.py --steps [WORD...]          across all arcs: what was tried, by its form and whether it held. Each WORD leaves only the steps that have it:
#                                     a form, how it went, or how the step started, in quotes: --steps 'rule in a text' 'came back'
#   arc.py --points [STATE]           across all arcs: what we know, or only one state of it, such as 'nobody looked', which also gives the steps after which nobody looked
#   arc.py --of WHAT...               the arcs, steps and points that an episode, a message (ID, with its point or without), a commit or a report belongs to.
#                                     With the path of a skill, a role's file, a tool or a hook: the remedies that stand there today, and what came of them. A folder
#                                     stands for all that lies in it
#   arc.py --stale [facts]            what has come since an arc was made: new and changed episodes, his messages on the subject, the file's commits,
#                                     and the remedies that no longer stand where the arc says
#   arc.py --unused facts [FILE]      the episodes whose first line or matter speaks of the subject, and which the arc, or a FILE of this form, does not name
#   arc.py --check [FILE...]          writes each file anew in the one form, every line under 80 characters, and says what is wrong; exits 1 on any. Without FILE: all arcs
#   arc.py --stamp FILE UNTIL BY      says in the file what it was built on: the talk up to UNTIL, the episodes as main has them now, and by whom
import glob, os, re, signal, subprocess, sys
CODE = os.path.dirname(os.path.abspath(__file__)); ACC = os.path.join(os.path.dirname(CODE), 'accounts'); HERE = os.environ.get('ARCS', CODE)     # a test has arcs of its own
sys.path.insert(0, ACC); import episode as E
ROOT = E.ROOT; SCRIPTS = ROOT + '/.claude/skills/coordinator/scripts'
FORMS = ['rule in a text', 'script', 'step that runs by itself', 'habit', 'home of its own', 'one-time work']
HELD = ['held', 'came back', 'in part', 'nobody looked']
STARTS = ['from what was known', 'found out once more', 'nothing was known', 'not told']
STATES = ['works', 'does not work', 'nobody looked', 'nobody has tried']
BELOW = ('episodes', 'from', 'commits', 'docs')          # the fields that lead down
STEP = ('when', 'what', 'trouble', 'before', 'start', 'done', 'form', 'came', 'held', 'after'); POINT = ('state', 'what', 'shown', 'form', 'today', 'steps')
NAME = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$'); EPISODE = re.compile(r'\b\d\d-\d\d-[a-z0-9]+(?:-[a-z0-9]+)*'); DAYS = re.compile(r'^\d{4}-\d\d-\d\d(?: to \d{4}-\d\d-\d\d)?$')
LENGTH = 2900                                            # words that are heard; write.md asks for some 2,500

def path_of(name): return name if os.path.exists(name) and os.path.isfile(name) else '%s/%s/arc.yaml' % (HERE, name)
def load(name):
    p = path_of(name)
    if not os.path.exists(p): sys.exit('no such arc: %s. There are: %s' % (name, ', '.join(sorted(every())) or 'none yet'))
    return E.read(open(p, encoding='utf-8').read())
def every(): return {os.path.basename(os.path.dirname(p)): E.read(open(p, encoding='utf-8').read()) for p in sorted(glob.glob(HERE + '/*/arc.yaml'))}
def subject(name): p = '%s/%s/subject.yaml' % (HERE, name); return E.read(open(p, encoding='utf-8').read()) if os.path.exists(p) else {}
def several(v): return [x.strip() for x in str(v or '').split(',') if x.strip()]
def parts(d): return [('began', d.get('began') or {})] + list((d.get('steps') or {}).items()) + list((d.get('known') or {}).items())
def spoken(d): return [d.get('arc', '')] + [str(v) for n, x in parts(d) for k, v in x.items() if k not in BELOW + ('form', 'today', 'held', 'start', 'state', 'steps', 'when')] + [d.get('silent', '')]
PLACE = re.compile(r'((?:\.?[\w-]+/)+[\w.-]*\w)(?:\s+"([^"]+)")?')                 # where a remedy stands today: PATH "its words there"
def places(x): return PLACE.findall(one(x.get('today', '')))
def gone(d):                                             # the remedies that don't stand, or stand no longer, where the arc says
    out = []
    for n, x in d['known'].items():
        for p, w in places(x):
            f = '%s/%s' % (ROOT, p)
            if not os.path.exists(f): out.append('%s: no such file: %s' % (n, p))
            elif w and (os.path.isdir(f) or one(w) not in one(open(f, encoding='utf-8').read())): out.append('%s: these words do not stand in %s: "%s"' % (n, p, w))
    return out
def words(d): return sum(len(x.split()) for x in spoken(d))
def one(s): return ' '.join(str(s).split())

# What is wrong with a file
def faults(d):
    bad = ['field missing: ' + k for k in ('arc', 'when', 'began', 'steps', 'known') if not d.get(k)]
    if bad: return bad
    if not all(isinstance(x, dict) and all(isinstance(v, str) for v in x.values()) for _, x in parts(d)): return ['began, and each step and point, holds fields, and each of these one text']
    bad += ['a field that no arc has: ' + k for k in d if k not in ('arc', 'when', 'made', 'began', 'steps', 'known', 'silent')]
    names = [n for n, _ in parts(d)]; bad += ['two parts have the name ' + n for n in sorted({n for n in names if names.count(n) > 1})]; last = ''
    for n, x in parts(d):
        step, point = n in d['steps'], n in d['known']; need = STEP if step else ('state', 'what') if point else ('what',); may = (STEP if step else POINT if point else ('what',)) + BELOW; at = n + ': '
        if not NAME.match(n): bad.append('a name has small letters, digits and hyphens: ' + n)
        bad += [at + k + ' is missing' for k in need if not x.get(k)] + [at + 'no such field: ' + k for k in x if k not in may]
        for k, some in (('form', FORMS), ('held', HELD), ('start', STARTS), ('state', STATES)):
            v = several(x.get(k)); bad += ['%s%s is one of: %s; not: %s' % (at, k, ', '.join(some), y) for y in v if y not in some]
            if k != 'form' and len(v) > 1: bad.append('%s%s has one word of the list' % (at, k))
        if step and x.get('when'):
            if not DAYS.match(x['when']): bad.append(at + 'when has a day, or "DAY to DAY": ' + x['when'])
            elif x['when'][:10] < last: bad.append(at + 'stands after a later step')
            last = max(last, x['when'][:10])
        if point:
            bad += [at + 'no such step: ' + s for s in several(x.get('steps')) if s not in d['steps']]
            if x.get('state') in STATES[:2] and not x.get('shown'): bad.append(at + 'what shows it is missing (shown)')
            if x.get('form') and not x.get('today'): bad.append(at + 'it is a remedy (form), so it says where that stands today: PATH "its words there", or "nowhere"')
            if x.get('today') and not places(x) and not x['today'].startswith('nowhere'): bad.append(at + 'today has the path of a file from the top of the repository, with the words that stand there in quotes, or begins with "nowhere"')
        if not any(x.get(k) for k in BELOW) and not (point and x.get('steps')): bad.append(at + 'leads down to nothing: episodes, from, commits or docs')
        elif not any(x.get(k) for k in BELOW[:3]) and not (point and x.get('steps')): bad.append(at + 'rests on reports alone. Name the episode, the messages or the commits on which they rest')
        bad += [at + 'no such episode: ' + e for e in re.split(r'[,\s]+', x.get('episodes', '')) if e and not os.path.exists('%s/episodes/%s.yaml' % (ACC, e))]
        bad += [at + y for y in E.sources_bad(x)]
    bad += E.ids_bad({n: x['from'] for n, x in parts(d) if x.get('from')}) + E.speaks(' '.join(spoken(d)))
    if not DAYS.match(d['when']): bad.append('when has a day, or "DAY to DAY"')
    if words(d) > LENGTH: bad.append('%d words are heard, and some 2,500 can be' % words(d))
    return bad
def check(p):
    s = open(p, encoding='utf-8').read()
    try: d = E.read(s)
    except E.yaml.YAMLError as e: return ['no YAML: %s' % one(e)]
    if not isinstance(d, dict): return ['no fields']
    bad = faults(d)
    try: new = E.form(d)
    except (AttributeError, TypeError): return bad + ['a field holds a text or fields, no list']
    if E.not_held(new, d): return bad + E.not_held(new, d)
    if new != s: open(p, 'w', encoding='utf-8').write(new)
    return bad

# To be heard
def days(s): return ' to '.join('%d %s' % (int(x[8:10]), ('January February March April May June July August September October November December'.split())[int(x[5:7]) - 1]) for x in s.split(' to '))
def step_text(x): return '\n\n'.join(['### %s: %s' % (days(x['when']), one(x['what']))] + [one(x[k]) for k in ('trouble', 'before', 'done', 'came', 'after') if x.get(k)] + ['(%s. %s. Its start: %s.)' % (x.get('form', '').capitalize(), x.get('held', '').capitalize(), x.get('start', ''))])
def point_text(x): return '- %s%s' % (one(x['what']), ' ' + one(x['shown']) if x.get('shown') else '')
def hear(d, part=''):
    out = []
    if not part: out += ['# ' + one(d['arc']), built(d), '## How it came about', '\n\n'.join(p.strip() for p in d['began']['what'].split('\n') if p.strip())]
    if part in ('', 'steps'): out += ['## What was tried'] + [step_text(x) for x in d['steps'].values()]
    if part in ('', 'end'):
        out += ['## What we know now']
        for s in STATES:
            l = [point_text(x) for x in d['known'].values() if x.get('state') == s]
            if l: out += ['### ' + s.capitalize(), '\n'.join(l)]
    if not part and d.get('silent'): out += ['## What the sources do not say', one(d['silent'])]
    return '\n\n'.join(x for x in out if x)
def built(d): m = d.get('made') or {}; return 'Days: %s. Built on the talk up to %s and the episodes of %s, by %s.' % (d['when'], m.get('until'), m.get('base', '')[:10], m.get('by')) if m else 'Days: %s.' % d['when']
def below(x, d):                                         # what a part rests on, down to the messages
    out = []; steps = several(x.get('steps'))
    if steps: out.append('Steps: ' + '; '.join('%s (%s)' % (s, one(d['steps'][s]['what'])) for s in steps if s in d['steps']))
    for e in EPISODE.findall(x.get('episodes', '')): out.append('Episode %s: %s' % (e, line_of(e)))
    found, _ = told(x.get('from', ''))
    for i in x.get('from', '').split():
        m, _, ps = i.partition('.'); out += ['Message %s: %s' % (m + ('.' + p if p else ''), one(found.get(m, {}).get(p) or 'workbench.py %s prints it' % m)) for p in (ps.split(',') if ps else [''])]
    return '\n'.join(out + ['%s: %s' % (a, one(x[k])) for a, k in (('Commits', 'commits'), ('Reports', 'docs'), ('Today', 'today')) if x.get(k)])
def line_of(e): p = '%s/episodes/%s.yaml' % (ACC, e); return one(E.read(open(p, encoding='utf-8').read())['episode']) if os.path.exists(p) else 'gone'
def told(ids):                                           # the sentence that a reader wrote on each point (the lens glosses)
    import json
    m = sorted({i.split('.')[0] for i in ids.split()}); found = {}
    if m:
        for l in subprocess.run(['grep', '-rhE', '"id": ?"(%s)"' % '|'.join(m), E.STORE + 'glosses'], capture_output=True, text=True).stdout.splitlines():
            g = json.loads(l); found.setdefault(g['id'], {}).update(g.get('glosses', {}))
    return found, m

# Across the arcs
def steps(asked):
    bad = [a for a in asked if a not in FORMS + HELD + STARTS]
    if bad: sys.exit('no such word: %s. Form: %s. How it went: %s. Start: %s' % (', '.join(bad), ', '.join(FORMS), ', '.join(HELD), ', '.join(STARTS)))
    all_ = [(a, n, x) for a, d in every().items() for n, x in d['steps'].items()]; out = []
    for f in [f for f in FORMS if f in asked] or FORMS:
        l = [(a, n, x) for a, n, x in all_ if f in several(x.get('form')) and all(w in several(x.get('form')) + [x.get('held'), x.get('start')] for w in asked)]
        if l: out += ['%s (%d): %s' % (f, len(l), ', '.join('%s %d' % (h, sum(x.get('held') == h for _, _, x in l)) for h in HELD if any(x.get('held') == h for _, _, x in l)))] + ['  %s %s, %s, %s: %s' % (a, n, x['when'], x['held'], one(x['what'])) for a, n, x in l]
    if not asked and all_: out += ['how they started: ' + ', '.join('%s %d' % (s, sum(x.get('start') == s for _, _, x in all_)) for s in STARTS)]
    return out or ['none']
def points(asked):
    if asked and asked not in STATES: sys.exit('no such state: %s. There are: %s' % (asked, ', '.join(STATES)))
    out = []
    for s in [asked] if asked else STATES:
        l = ['  %s %s: %s%s' % (a, n, one(x['what']), ' (Today: %s)' % (', '.join(p for p, _ in places(x)) or one(x['today'])) if x.get('today') else '') for a, d in every().items() for n, x in d['known'].items() if x.get('state') == s]
        if s == 'nobody looked': l += ['  %s %s, a step: %s' % (a, n, one(x['what'])) for a, d in every().items() for n, x in d['steps'].items() if x.get('held') == s and not any(n in several(y.get('steps')) and y.get('state') == s for y in d['known'].values())]
        if l: out += ['%s: %d' % (s, len(l))] + l
    return out or ['none']
def stands(what, paths): return what in paths or any(p.startswith(what.rstrip('/') + '/') for p in paths)      # a file, or a folder with what lies in it
def belongs(what):                                       # directly, or through an episode that the part names
    m = E.ID.match(what); ids = lambda s: {(a, p) for i in s.split() for a, _, ps in [i.partition('.')] for p in (ps.split(',') if ps else [''])}; out = []; through = set()
    asked = what.split('.')[0][:13]; wanted = set(what.partition('.')[2].split(',')) - {''}
    hits = lambda s: any(a == asked and (not wanted or p in wanted or not p) for a, p in ids(s))
    if m:
        for p in subprocess.run(['grep', '-rlF', asked, ACC + '/episodes'], capture_output=True, text=True).stdout.split():
            if any(hits(v) for v in (E.read(open(p, encoding='utf-8').read()).get('from') or {}).values()): through.add(os.path.basename(p)[:-5])
    elif re.fullmatch(r'[0-9a-f]{8,40}', what):
        through = {os.path.basename(p)[:-5] for p in subprocess.run(['grep', '-rlE', r'\b' + what[:8], ACC + '/episodes'], capture_output=True, text=True).stdout.split() if re.search(r'\b' + what[:8], E.read(open(p, encoding='utf-8').read()).get('commits', ''))}
    for a, d in every().items():
        for n, x in parts(d):
            named = EPISODE.findall(x.get('episodes', ''))
            direct = what in named or m and hits(x.get('from', '')) or not m and re.fullmatch(r'[0-9a-f]{8,40}', what) and re.search(r'\b' + what[:8], x.get('commits', '')) or stands(what.split('explorations/')[-1], several(x.get('docs'))) or stands(what, [p for p, _ in places(x)])
            if direct or through & set(named): out.append('%s %s: %s%s' % (a, n, one(x['what']), '' if direct else ' (through the episode %s)' % ', '.join(sorted(through & set(named)))))
    return out or ['no arc rests on it' + (', but the episode %s does' % ', '.join(sorted(through)) if through else '')]
def newer(name, d):                                      # what has come since the arc was made
    m = d.get('made') or {}; s = subject(name); out = []
    if not m.get('base'): return ['it does not say what it was built on: --stamp']
    sys.path.insert(0, SCRIPTS); import trail, workbench
    mine = {e for _, x in parts(d) for e in EPISODE.findall(x.get('episodes', ''))}; now = {}; folder = os.path.relpath(ACC, ROOT) + '/episodes'
    for l in subprocess.run(['git', '-C', ROOT, 'diff', '--name-status', '--no-renames', m['base'], '--', folder], capture_output=True, text=True).stdout.splitlines():
        k, p = l.split('\t'); now[os.path.basename(p)[:-5]] = k
    for e in subprocess.run(['git', '-C', ROOT, 'ls-files', '--others', '--exclude-standard', '--', folder], capture_output=True, text=True).stdout.split(): now[os.path.basename(e)[:-5]] = 'A'
    on = {x['name'] for x in E.on(s['words'], s.get('file'))} if s.get('words') else set()
    for k, text, l in (('A', 'new episodes that speak of it', [e for e in now if now[e] == 'A' and e in on]), ('M', 'episodes that it rests on have changed', [e for e in now if now[e] == 'M' and e in mine]), ('D', 'episodes that it rests on are gone', [e for e in now if now[e] == 'D' and e in mine])):
        if l: out.append('%s: %s' % (text, ', '.join(sorted(l))))
    if s.get('words') and m.get('until'):
        r = [x for x in trail.said(workbench, s['words'], m['until'], 'now') if x['ts'][:len(m['until'])] > m['until']]
        if r: out.append('%d messages of the curator\'s on it since %s, the last %s; workbench.py %s now --who curator --grep \'%s\'' % (len(r), m['until'], r[-1]['id'], m['until'], s['words']))
    if s.get('file') and m.get('until'):
        import calendar, time
        at = calendar.timegm(time.strptime(m['until'][:16], '%Y-%m-%dT%H:%M')) if 'T' in m['until'] else calendar.timegm(time.strptime(m['until'], '%Y-%m-%d')) + 86399
        for f in several(s['file']):
            r = trail.commits(f, at)
            if r: out.append('%d commits on %s: from %d to %d characters' % (len(r), f, r[0]['size'] - r[0]['change'], r[-1]['size']))
    if gone(d): out.append('remedies that no longer stand where it says: ' + '; '.join(gone(d)))
    return out
def unused(name, d):                                     # an arc that leaves a near episode out does it knowingly
    s = subject(name); mine = {e for _, x in parts(d) for e in EPISODE.findall(x.get('episodes', ''))}
    if not s.get('words'): sys.exit('no words for the search: %s/%s/subject.yaml' % (HERE, name))
    l = [x for x in E.on(s['words'], s.get('file')) if {'episode', 'matter'} & set(x['fields']) and x['name'] not in mine and x['when'][:10] <= s.get('until', '9')[:10]]
    return ['Episodes that speak of it in their first line or matter, and that it does not name: %d' % len(l)] + ['%s  %s' % (x['name'], one(x['line'])) for x in l]
def stamp(p, until, by, base=None):
    d = E.read(open(p, encoding='utf-8').read()); base = base or subprocess.run(['git', '-C', ROOT, 'rev-parse', 'main'], capture_output=True, text=True).stdout.strip()
    new = {}
    for k, v in d.items():
        if k != 'made': new[k] = v
        if k == 'when': new['made'] = {'until': until, 'base': base, 'by': by}
    open(p, 'w', encoding='utf-8').write(E.form(new))

def main(a):
    if not a:
        for n, d in every().items(): print('%s  %s\n  %s' % (n, one(d['arc']), '\n  '.join([built(d)] + newer(n, d))))
        if not every(): print('no arc yet')
    elif a[0] == '--check':
        any_bad = 0
        for f in a[1:] or sorted(glob.glob(HERE + '/*/arc.yaml')):
            b = check(path_of(f)); any_bad |= bool(b); print(os.path.relpath(path_of(f), HERE), 'sound' if not b else ''); [print('  -', x) for x in b]
        sys.exit(any_bad)
    elif a[0] == '--steps': print('\n'.join(steps(a[1:])))
    elif a[0] == '--points': print('\n'.join(points(' '.join(a[1:]))))
    elif a[0] == '--of' and a[1:]:
        for x in a[1:]: print('\n'.join(([x + ':'] if len(a) > 2 else []) + belongs(x)))
    elif a[0] == '--stale':
        for n in a[1:] or sorted(every()): print('%s: %s' % (n, '\n  '.join(newer(n, load(n)) or ['nothing newer'])))
    elif a[0] == '--unused' and len(a) in (2, 3): print('\n'.join(unused(a[1], load(a[-1]))))
    elif a[0] == '--stamp' and len(a) == 4: stamp(path_of(a[1]), a[2], a[3])
    elif a[0].startswith('-') or len(a) > 2: print(''.join(l[2:] if l != '#\n' else '\n' for l in open(__file__, encoding='utf-8') if l.startswith('#')), end='')
    elif len(a) == 1 or a[1] in ('end', 'steps'): print(hear(load(a[0]), (a + [''])[1]))
    else:
        d = load(a[0]); x = dict(parts(d)).get(a[1])
        if not x: sys.exit('no such step or point: %s. There are: %s' % (a[1], ', '.join(n for n, _ in parts(d))))
        print((step_text(x) if a[1] in d['steps'] else ('%s: ' % x['state'].capitalize() if x.get('state') else '') + one(x['what']) + (' ' + one(x['shown']) if x.get('shown') else '')) + '\n\n' + below(x, d))
if __name__ == '__main__': signal.signal(signal.SIGPIPE, signal.SIG_DFL); main(sys.argv[1:])     # | head is no fault
