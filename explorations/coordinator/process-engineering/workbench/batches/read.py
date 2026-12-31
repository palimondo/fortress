#!/usr/bin/env python3
"""read.py: the half of the lens "batches" that a reader makes: what is different in Fortress since a rung, and what a batch was about.

  read.py --add [BATCH ...]              after a landing: takes in what main has and the lens lacks, by join.py, asks the reader that the trial
                                         chose for that alone, and writes lens/. Commits nothing. With names, only these batches
  read.py --plan BATCH [...]             how much the reading would be
  read.py --material 46/M                what a reader gets for a rung, a commit (+b7b5b0c02b) or a batch (46)
  read.py --read OUT MODEL EFFORT BATCH [...]     asks, by sessions without tools; the answers lie in OUT, and what is done isn't asked again
  read.py --mend OUT MODEL EFFORT BATCH [...]      a second reader holds each entry of the lens against its diff, by mender.md, and mends what is
                                                   not so; once for each change
  read.py --check OUT MODEL EFFORT BATCH|RUNG [...]    a fresh reader holds entries of the lens against the diffs, by checker.md: OUT/checked.json
  read.py --themes OUT MODEL EFFORT BATCH [...]    what each batch was about, from the lens
  read.py --parts OUT MODEL EFFORT [MONTH ...]     the level above, from the lens: each part of Fortress, month by month, in a few lines. lens/parts.json
  read.py --store OUT BATCH [...]        writes the answers of OUT into lens/

What a reader is told stands in reader-rung.md, reader-batch.md and topics.json beside this file, and not here. A script checks each answer: the files
are of the diff, the rows and the words of an earlier change stand in what was read. BATCH "all" means every batch of the lens.
"""
import collections, json, os, re, sys, tempfile
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.abspath(__file__)) + '/../reading']
import join                                                               # noqa: E402
from join import HERE, REPO, X, git, part                                 # noqa: E402
from sessions import Job, Sessions, as_json, spent                        # noqa: E402

READER, MENDER, TELLER = ('sonnet', 'medium'), ('opus', 'high'), ('opus', 'low')       # chosen by the trials, evidence/trial.md: for a change, for the second look
                                                                                       # at it, and for what stands above
EFFECTS = ('runs', 'refused', 'answer', 'message', 'accepted', 'new', 'gone', 'faster', 'inside', 'text', 'work')
SEEN, HOW = ('walk', 'compiled', 'both', 'none'), ('mends', 'replaces', 'finishes')
TOPICS = json.load(open(HERE + 'topics.json'))
DIFF, FILE = 60000, 16000                                                 # characters of a diff, and of one file in it


def cut(text, most, what):
    return text if len(text) <= most else text[:most].rsplit('\n', 1)[0] + '\n[cut here: %d more characters of %s]' % (len(text) - most, what)


def text_of(path):
    return open(REPO + path).read() if path and os.path.exists(REPO + path) else ''


def under(path, words):
    """The sections of a text whose heading fits."""
    L, out = text_of(path).split('\n'), []
    for n, l in enumerate(L):
        m = re.match(r'(#{2,4}) (.*)', l)
        if m and re.search(words, m[2]):
            e = next((k for k in range(n + 1, len(L)) if re.match(r'#{1,%d} ' % len(m[1]), L[k])), len(L))
            out.append('\n'.join(L[n:e]))
    return '\n\n'.join(out)


def message(h):
    c = join.known(h)
    body = re.split(r'\n(?:historical:|Co-Authored-By:|Claude-Session:)', '\n' + c['body'])[0]
    return c['subject'] + '\n' + body


def diff(u):
    """The diff of what somebody wrote: the code and the library by the number of changed lines, then the specification; the tests by name."""
    out, left = [], DIFF
    for p, (a, d, M) in sorted(u['files'].items(), key=lambda x: (part(x[0]) == 'specification', -x[1][0] - x[1][1])):
        if left < 800:
            if len(out) < 100:
                out.append('[not shown: %s, %d lines added, %d deleted; in %s]' % (p, a, d, ', '.join(list(M)[:12]) or '-'))
            continue
        t = '\n'.join(git('show', '--format=', '-U3', '--no-renames', '--no-color', h, '--', p) for h in u['commits'])
        t = '\n'.join(l for l in t.split('\n') if not re.match(r'(diff --git|index |--- |new file mode|deleted file mode)', l))
        t = cut(t, min(FILE, left), 'this file; it changes also in ' + ', '.join(list(M)[:25]))
        left -= len(t)
        out.append(t)
    return '\n'.join(out)


def material(u, batch):
    """What a reader gets for a unit."""
    s = u['sources']
    out = ['# The change', 'Batch %s%s, landed %s.' % (batch, ', rung ' + u['unit'].split('/')[1] if '/' in u['unit'] else ', a commit beside its rungs' if not batch.startswith('beside') else ': no batch, a commit by itself', u['date'])]
    out += ['## The message of its commit', *(message(h) for h in u['commits'])]
    if '/' in u['unit']:
        plan = join.section(batch, u['unit'].split('/')[1])
        out += ['## What the plan asked for', cut(plan[2], 9000, 'the plan')] if plan else []
    if s.get('report'):
        out += ['## The report of its worker', cut(re.sub(r'<!--.*?-->', '', text_of(s['report']), flags=re.S), 9000, 'the report')]
        k = os.path.dirname(REPO + s['report']) + '/SKEPTIC.md'
        out += ['## What the skeptic, a second worker, found and mended', cut(open(k).read(), 3500, 'it')] if os.path.exists(k) else []
    if s.get('record'):
        t = '\n\n'.join(x for _, x in join.told(batch, u['unit'].split('/')[1], u['slug']))
        out += ['## What the record of the batch says of it', cut(t, 6000, 'the record')]
    out += ['## The files of the diff', *('%s (%s): %d added, %d deleted%s' % (p, part(p), a, d, '; in ' + ', '.join(list(M)[:25]) if M else '') for p, (a, d, M) in list(u['files'].items())[:60])]
    out += ['and %d files more' % (len(u['files']) - 60)] if len(u['files']) > 60 else []
    out += ['Tests: ' + ', '.join(u['tests'][:120])] if u['tests'] else []
    return '\n\n'.join(out + ['## The diff, without the tests', diff(u) or '[only tests]'])


def about(d, units):
    """What a reader gets for a batch: its plan's words to the head of the project, what its rungs changed, its review."""
    b, s = d['batch'], d['sources']
    out = ['# Batch %s' % b]
    if b[0].isdigit() or b == 'N':
        runs = [x for x in join.batches() if s.get('plan') and x != b and join.plan_of(x) == s['plan']]
        out += ['The plan below covers several runs, and each is a batch of its own. This one is batch %s, with the rungs %s. The others are %s. Say only what this one was for.' % (b, ', '.join(u['unit'].split('/')[1] for u in units if '/' in u['unit']), ', '.join(runs))] if runs else []
        plan = under(s.get('plan'), r'(?i)for the curator$|for pavol$|what the batch is for|why this batch|^\d?\.? ?the go$') if s.get('plan') else ''
        plan = plan if len(plan) > 400 else text_of(s.get('plan'))
        out += ['## The plan, to the head of the project', cut(plan, 16000, 'the plan')]
    out += ['## What each rung changed']
    for u in units:
        out.append('**%s** %s%s' % (u['unit'], u['title'], '' if u['landed'] == 'landed' else ' [%s]' % u['landed']))
        out += ['- (%s) %s' % (c['effect'], c['since']) for c in u['changes'] or []]
    if s.get('record'):
        out += ['## The record of the landing', cut(re.sub(r'<!--|-->', '', text_of(s['record'])), 2500, 'it'), cut(under(s['record'], r'(?i)did not land|not landed'), 2000, 'it')]
    if s.get('review'):
        t = text_of(s['review'])
        out += ['## The review after the landing', cut(re.sub(r'<!--|-->', '', t), 6000, 'the review'), cut(under(s['review'], r'(?i)for the curator$|for pavol$'), 5000, 'it')]
    return '\n\n'.join(out)


squeeze = lambda t: re.sub(r'[\s`*"“”]+', ' ', t).lower().strip()


def rung_check(u, seen):
    methods = {os.path.basename(p): M for p, (a, d, M) in u['files'].items()}
    names, flat = {os.path.basename(p) for p in u['files']} | set(u['tests']), squeeze(seen)

    def check(d):
        bad, L = [], d.get('changes') if isinstance(d, dict) else None
        if not isinstance(L, list) or not 1 <= len(L) <= 12:
            return d, ['"changes" is a list of one to ten entries']
        for n, c in enumerate(L, 1):
            who = 'entry %d: ' % n
            bad += [who + '"%s" is missing' % k for k in ('short', 'since') if not isinstance(c.get(k), str) or not c[k].strip()]
            if isinstance(c.get('short'), str) and len(c['short'].split()) > 18:
                bad.append(who + '"short" has %d words; at most 14' % len(c['short'].split()))
            bad += [who + '"effect" is one of ' + ', '.join(EFFECTS)] if c.get('effect') not in EFFECTS else []
            bad += [who + '"seen" is one of ' + ', '.join(SEEN)] if c.get('seen') not in SEEN else []
            W = [w if isinstance(w, list) else [w] for w in c.get('where') or [] if w]
            c['where'] = []
            for w in W:                                                  # a method that the script did not find in the file is left out in silence
                f = str(w[0]).split('/')[-1]
                f = f.rsplit('.', 1)[0] if f not in names and f.rsplit('.', 1)[0] in names else f
                c['where'].append(dict({'file': f}, **{'in': [m for m in w[1:] if m in methods.get(f, ())]}))
            wrong = [w['file'] for w in c['where'] if w['file'] not in names]
            bad += [who + 'not among the files of the diff: ' + ', '.join(wrong)] if wrong else []
            wrong = [t for t in c.get('topics') or ['none'] if t not in TOPICS]
            bad += [who + 'not among the topics: ' + ', '.join(wrong)] if wrong else []
            c['rows'] = [int(re.sub(r'\D', '', str(r)) or 0) for r in c.get('rows') or []]
            wrong = [r for r in c['rows'] if not re.search(r'\b%d\b' % r, seen)]
            bad += [who + 'rows that the text does not name: %s' % wrong] if wrong else []
            c['earlier'] = c.get('earlier') or []
            for e in c['earlier']:
                e['unit'] = re.sub(r'^(climb )?batch ', '', str(e.get('unit') or '').strip())
                bad += [who + '"how" is one of ' + ', '.join(HOW)] if e.get('how') not in HOW else []
                m = re.search(r"(?:rung ([A-Z]\d?) of (?:climb )?batch (\w+(?:\.\d\w*)?)|batch (\w+(?:\.\d\w*)?)(?:'s|,)? rung ([A-Z]\d?))\b", str(e.get('words')))
                if m and '/' not in e['unit'] and known_unit('%s/%s' % (m[2] or m[3], m[1] or m[4])):
                    e['unit'] = '%s/%s' % (m[2] or m[3], m[1] or m[4])
                if known_unit(e['unit']) and when(e['unit']) > join.known(u['commits'][-1])['date']:
                    e['unit'] = None                                     # it landed later, so a letter was taken for another batch's; the tie goes
                    continue
                if e['unit'] and not known_unit(e['unit']):
                    bad.append(who + 'no batch, rung or commit is called "%s"; "45/E", "45", ten digits of a commit, or ""' % e['unit'])
                if e['unit'] == u['unit']:
                    bad.append(who + 'the change is not earlier than itself')
                w = [squeeze(x) for x in re.split(r'\[?(?:\.\.\.|…)\]?', str(e.get('words') or '')) if squeeze(x)]
                if not w or not all(x in flat for x in w):
                    bad.append(who + 'these words do not stand in the text: "%s"' % e.get('words'))
            c['earlier'] = [e for e in c['earlier'] if e['unit'] is not None]
        return L, bad
    return as_json(check)


UNITS = {}


def when(x):
    """The date of a commit, of a rung, or of the first commit of a batch; "" if it has none."""
    B = UNITS.setdefault('batches', join.batches())
    b, _, k = x.partition('/')
    H = [r['commits'] for r in ([B[b].get(k, {'commits': []})] if k else B[b].values())] if b in B else [[join.full(x)]]
    return min((join.known(h)['date'] for L in H for h in L if h), default='')


def known_unit(name):
    B = UNITS.setdefault('batches', join.batches())
    b, _, k = name.partition('/')
    return b in B and (not k or k in B[b]) or bool(re.fullmatch(r'[0-9a-f]{7,40}', name) and join.full(name))


def batch_check(d):
    bad = ['"%s" is missing' % k for k in ('theme', 'aim', 'came') if not isinstance(d.get(k), str) or not d[k].strip()]
    if not bad and len(d['theme'].split()) > 18:
        bad.append('"theme" has %d words; at most 14' % len(d['theme'].split()))
    return {k: d.get(k) or '' for k in ('theme', 'aim', 'came', 'left')}, bad


def load(b):
    return json.load(open(join.path(b)))


def readable(u):
    """A rung that landed, and a commit beside the rungs unless it only changes tests: there its subject says all."""
    return bool(u['commits']) and (bool(u['files']) or '/' in u['unit'])


def ask_rungs(D):
    told = open(HERE + 'reader-rung.md').read() % {'topics': '\n'.join('- %s: %s' % x for x in TOPICS.items())}
    return [(d['batch'], u, told + '\n\n' + material(u, d['batch'])) for d in D for u in d['units'] if readable(u)]


def version(*files):
    return ', '.join('%s@%s' % (f, git('log', '-1', '--format=%h', '--', HERE + f).strip() or 'not yet committed') for f in files)


def read(out, model, effort, names, again=True):
    """Asks for each change. again=False leaves out what the lens has already. The answers: OUT/BATCH.json."""
    D = [load(b) for b in names]
    Q = [q for q in ask_rungs(D) if again or not q[1]['changes']]
    got = Sessions(out, 8).ask([Job('rung:' + u['unit'], (model, effort), t, rung_check(u, t)) for b, u, t in Q])
    of = collections.defaultdict(dict)
    for (b, u, t), a in zip(Q, got):
        if a:
            of[b][u['unit']] = a
    for b in names:
        json.dump({'changes': of[b], 'by': '%s at %s, %s' % (model.capitalize(), effort, version('reader-rung.md'))}, open('%s/%s.json' % (out, b.replace(' ', '-')), 'w'), ensure_ascii=False, indent=1)
    lost = [u['unit'] for (b, u, t), a in zip(Q, got) if a is None]
    print('not answered, the same command asks again: ' + ', '.join(lost) if lost else 'all answered')
    spent(out)
    return lost


def themes(out, model, effort, names):
    """What each batch was about, from what the lens holds of its rungs, its plan and its review. Straight into the lens."""
    told = open(HERE + 'reader-batch.md').read() + '\n\n'
    D = [d for d in map(load, names) if not d['batch'].startswith('beside')]
    got = Sessions(out, 8).ask([Job('batch:' + d['batch'], (model, effort), told + about(d, d['units']), as_json(batch_check)) for d in D])
    for d, a in zip(D, got):
        if a:
            d['theme'] = dict(a, theme=a['theme'].rstrip('.'), by='%s at %s, %s' % (model.capitalize(), effort, version('reader-batch.md')))
            join.dump(join.path(d['batch']), d)
    print('%d batches asked, %d answered' % (len(D), sum(bool(a) for a in got)))
    spent(out)


def mend(out, model, effort, names):
    """The second reader: holds each entry of the lens against its change and writes anew what is not so. Straight into the lens, where a unit
    then says so, "mended", with how many of its entries; it is not looked at again."""
    global DIFF, FILE
    small, (DIFF, FILE) = (DIFF, FILE), (150000, 50000)                  # the second reader sees more of a long diff than the first
    brief = open(HERE + 'reader-rung.md').read() % {'topics': '\n'.join('- %s: %s' % x for x in TOPICS.items())}
    told, Q = open(HERE + 'mender.md').read() % {'brief': brief[:brief.index('Answer with JSON alone')]}, []
    D = {b: load(b) for b in names}
    for b, d in D.items():
        for u in d['units']:
            if u['changes'] and 'mended' not in u:
                L = [dict({k: v for k, v in c.items() if k != 'where'}, n=n, where=[[w['file'], *w['in']] for w in c['where']]) for n, c in enumerate(u['changes'], 1)]
                Q.append((b, u, L, told + '# The entries\n\n' + json.dumps(L, ensure_ascii=False, indent=1) + '\n\n' + material(u, b)))
    DIFF, FILE = small

    def right(u, L, text):
        first = rung_check(u, text)

        def check(d):
            M, G, A = (d.get(k) or [] for k in ('mended', 'gone', 'added'))
            bad = ['there is no entry %s' % x for x in [m.get('n') for m in M] + G if x not in [e['n'] for e in L]]
            if bad or len(G) == len(L) and not A:
                return d, bad or ['no entry is left']
            new = {m['n']: m['entry'] for m in M}
            keep = [(e['n'], new.get(e['n'], e)) for e in L if e['n'] not in G] + [('added', a) for a in A]
            got, faults = first(json.dumps({'changes': [c for _, c in keep]}, ensure_ascii=False))
            for c in got if isinstance(got, list) else []:
                c.pop('n', None)
            return dict(changes=got, mended=len(M), gone=len(G), added=len(A), why=[m.get('why') for m in M]), faults
        return as_json(check)
    got = Sessions(out, 8).ask([Job('mend:' + u['unit'], (model, effort), t, right(u, L, t)) for b, u, L, t in Q])
    n = collections.Counter()
    for (b, u, L, t), a in zip(Q, got):
        if a:
            u['changes'], u['mended'] = a['changes'], {k: a[k] for k in ('mended', 'gone', 'added') if a[k]}
            n.update({k: a[k] for k in ('mended', 'gone', 'added')}, entries=len(L))
    for b, d in D.items():
        d['by'] = d['by'].split('; mended by')[0] + '; mended by %s at %s, %s' % (model.capitalize(), effort, version('mender.md'))
        join.dump(join.path(b), d)
    print('%d of %d changes looked at; of %d entries %d mended, %d taken out; %d added' % (sum(bool(a) for a in got), len(Q), n['entries'], n['mended'], n['gone'], n['added']))
    spent(out)


def check(new, model, effort, names):
    """A fresh reader holds the entries of the lens against the changes themselves. names: batches, or single rungs and commits."""
    global DIFF, FILE
    DIFF, FILE = 150000, 50000                                           # the checker sees more of the diff than the reader did
    fields = open(HERE + 'reader-rung.md').read()
    told = open(HERE + 'checker.md').read() % {'fields': 'What the fields mean, in the words that the writer was given:\n\n' + fields[fields.index('- **"effect"**'):fields.index('**Take it from')] + '\nThe topics: ' + ', '.join(TOPICS)}
    Q = []
    for d in map(json.load, map(open, (join.LENS + f for f in sorted(os.listdir(join.LENS)) if f not in ('parts.json', 'faults.json')))):
        for u in d['units']:
            if u['changes'] and (u['unit'] in names or d['batch'] in names):
                L = [dict(n=n, **c) for n, c in enumerate(u['changes'], 1)]
                Q.append((u, L, told + '\n\n# The entries\n\n' + json.dumps(L, ensure_ascii=False, indent=1) + '\n\n' + material(u, d['batch'])))

    def right(L):
        return as_json(lambda d: (d, [] if isinstance(d.get('entries'), list) and sorted(e.get('n') or 0 for e in d['entries']) == [c['n'] for c in L] and all(e.get('holds') in ('yes', 'partly', 'no') for e in d['entries']) else ['"entries" has one for each of the %d entries, "holds" is yes, partly or no' % len(L)]))
    got = Sessions(new, 8).ask([Job('check:' + u['unit'], (model, effort), t, right(L)) for u, L, t in Q])
    json.dump({u['unit']: dict(a, entries=[dict(e, short=L[e['n'] - 1]['short']) for e in a['entries']]) for (u, L, t), a in zip(Q, got) if a}, open(new + '/checked.json', 'w'), ensure_ascii=False, indent=1)
    E = [e for a in got if a for e in a['entries']]
    n = collections.Counter(e['holds'] for e in E)
    print('%d entries: %s; %d with a wrong field, %d not understood alone; %d things missing in %d changes' % (len(E), ', '.join('%s %d' % x for x in n.items()), sum(bool(e.get('fields')) for e in E), sum(not e.get('alone', True) for e in E), sum(len(a.get('missing') or []) for a in got if a), len(Q)))
    spent(new)


def parts(out, model, effort, months=None):
    """The level above the changes: for each part and month a few lines, each with the rungs that it rests on. Only the months named are asked again."""
    import batches
    told, G, near = open(HERE + 'reader-part.md').read(), collections.defaultdict(list), collections.defaultdict(list)
    for c in batches.Lens().changes():
        if not c.get('unread'):
            m = c['date'][:7]
            for p in c['parts'][:2]:                                      # the parts of its two most important files
                G[p, m].append(c)
            for p, path in (('interpreter', 'walk'), ('checker', 'compiled')):      # what the shared front end settles shows on these
                if 'front end' in c['parts'][:2] and p not in c['parts'][:2] and c['seen'] in (path, 'both'):
                    near[p, m].append(c)
    file = join.LENS + 'parts.json'
    old = json.load(open(file)) if os.path.exists(file) else {'by': None, 'months': {}}
    Q = [(p, m, C) for (p, m), C in sorted(G.items()) if not months or m in months]
    row = lambda c: '[%s] (%s%s) %s. %s' % (c['unit'], c['effect'], '' if c['seen'] == 'none' else ', ' + c['seen'], c['short'].rstrip('.'), c['since'])

    def right(C):
        have = {c['unit'] for c in C}                                     # C: the changes of the part and those of the front end beside it

        def check(d):
            L, bad = d.get('lines') if isinstance(d, dict) else None, []
            if not isinstance(L, list) or not L or len(L) > 8:
                return d, ['"lines" is a list of one to eight']
            for n, x in enumerate(L, 1):
                x['units'] = list(dict.fromkeys(str(u).strip('[] ') for u in x.get('units') or []))
                wrong = [u for u in x['units'] if u not in have]
                bad += ['line %d: not in the list: %s' % (n, ', '.join(wrong))] if wrong else []
                bad += ['line %d names no rung' % n] if not x['units'] else []
                bad += ['line %d has %d words; at most 45' % (n, len(x['what'].split()))] if len(str(x.get('what')).split()) > 52 else []
            return L, bad
        return as_json(check)
    def ask(p, m, C):
        N = near[p, m]
        return told + '\n\n# %s, %s\n\n' % (p[0].upper() + p[1:], m) + '\n'.join(map(row, C)) + ('\n\n# In the same month in the front end, where it shows here too\n\n' + '\n'.join(map(row, N)) if N else '')
    got = Sessions(out, 8).ask([Job('part:%s %s' % (p, m), (model, effort), ask(p, m, C), right(C + near[p, m])) for p, m, C in Q])
    for (p, m, C), L in zip(Q, got):
        if L:
            in_ = {u for x in L for u in x['units']}
            old['months'].setdefault(p, {})[m] = {'changes': len(C), 'threads': L, 'beside': sorted({c['unit'] for c in C} - in_, key=[c['unit'] for c in C].index)}
    old['by'] = '%s at %s, %s' % (model.capitalize(), effort, version('reader-part.md'))
    join.dump(file, old)
    print('%d parts and months asked, %d answered' % (len(Q), sum(bool(L) for L in got)))
    spent(out)


def store(out, names):
    for b in names:
        d, a = load(b), json.load(open('%s/%s.json' % (out, b.replace(' ', '-'))))
        for u in d['units']:
            u['changes'] = a['changes'].get(u['unit']) or u['changes']
        d['by'] = a['by'] if a['changes'] else d['by']
        join.dump(join.path(b), d)
    print('%d batches in %s' % (len(names), join.LENS))


def main(*a):
    if len(a) < 2 and a != ('--add',) or a[0] not in ('--add', '--plan', '--material', '--read', '--mend', '--check', '--themes', '--parts', '--store'):
        sys.exit(__doc__)
    if a[0] == '--parts':
        return parts(a[1], a[2], a[3], a[4:])
    if a[0] == '--material':
        b = a[1].split('/')[0]
        d = load(b) if os.path.exists(join.path(b)) else None
        d = d or next(x for f in sorted(os.listdir(join.LENS)) for x in [json.load(open(join.LENS + f))] if any(u['unit'] == a[1] for u in x['units']))
        return print(about(d, d['units']) if a[1] == b and d['batch'] == b else material(next(u for u in d['units'] if u['unit'] == a[1]), d['batch']))
    if a == ('--add',):
        have = {h for f in os.listdir(join.LENS) if f not in ('parts.json', 'faults.json') for u in json.load(open(join.LENS + f))['units'] for h in u['commits']}
        a += tuple(b for b, u in join.units().items() if any(h not in have for h in [h for r in u['rungs'].values() for h in r['commits']] + u['beside']))
        if len(a) == 1:
            return print('the lens has every commit of main that changes the original tree')
        print('new: ' + ', '.join(a[1:]))
    names = list(a[4:] if a[0] in ('--read', '--mend', '--themes') else a[4:] if a[0] == '--check' else a[2:] if a[0] == '--store' else a[1:])
    if a[0] == '--add' or names == ['all']:
        U = join.units()
        names = list(U) if names == ['all'] else names
        for b in names:
            if a[0] == '--add' or not os.path.exists(join.path(b)):
                if b not in U:
                    sys.exit('no batch is called %s; the last ones are %s' % (b, ', '.join(list(U)[-5:])))
                join.write(b, U[b])
    if a[0] == '--plan':
        Q = ask_rungs([load(b) for b in names])
        n = sum(len(t) for _, _, t in Q)
        print('%d batches, %d changes to read, %d characters, about %d tokens; the longest %d characters' % (len(names), len(Q), n, n / 3.4, max(len(t) for _, _, t in Q)))
    elif a[0] == '--add':
        out = tempfile.mkdtemp(prefix='batches-')
        lost = read(out, *READER, names, again=False)
        store(out, names)
        mend(out, *MENDER, names)
        themes(out, *TELLER, names)
        parts(out, *TELLER, {u['date'][:7] for b in names for u in load(b)['units'] if u['date']})
        print('the answers lie in ' + out + ('; ask again with --read %s %s %s ..., then --store' % (out, *READER) if lost else '. Look at the lens with batches.py %s, then commit lens/ by name.' % names[0]))
    elif a[0] == '--read':
        read(a[1], a[2], a[3], names)
    elif a[0] == '--mend':
        mend(a[1], a[2], a[3], names)
    elif a[0] == '--themes':
        themes(a[1], a[2], a[3], names)
    elif a[0] == '--check':
        check(*a[1:4], names)
    else:
        store(a[1], names)


if __name__ == '__main__':
    main(*sys.argv[1:])
