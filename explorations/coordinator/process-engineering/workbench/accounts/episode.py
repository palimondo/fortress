# Writes and checks episodes: python3 episode.py FILE... writes each file anew in the one form, every line under 80 characters, and says what is wrong with the fields, the IDs, the commits and the paths. It exits 1 on any. Over 1,250 words in the fields of text it asks for a cut, which is no fault. Without FILE, it takes all of episodes/, and later.yaml, what was found about the days after them. --list prints the first line of each, the one by which an episode is found, then the fields that some have of their own and how many there are of each kind; --kind NAME prints the first lines of one kind. --text FILE... prints each without its sources, for a cold reader. --sources NAME... prints only these: the points of the talk, field by field, the commits, workers, reports and phases. --short prints all in short form, in the order of the days, for a reader who looks across them (../arcs/subjects.md): name, days, first line, matter, outcome and what stood open. It leaves out the kinds, since they are a sorting of ours already, and exits 1 and names the episodes that have no outcome yet, which are of the first form. --on WORDS [PATH] gives the episodes of a subject, in the order of the days: those whose text holds the words, a pattern such as '\bFACTS\b', each with the fields in which they stand and how often, those that name a commit by which the file PATH, or one of several with a comma between them, changed, and the later finds (later.yaml) that hold the words.
# A writer (write.md) types the fields as YAML with lines of any length. No word changes: the new text is read back and compared before the file is written.
import glob, json, os, re, signal, subprocess, sys
import yaml
WIDTH = 79                                 # the curator reads the files on a phone
ROOT = '/home/user/fortress'; STORE = '/home/user/fortress-transcripts-blinded/workbench/'
FIELDS = ['episode', 'when', 'matter', 'wrong', 'why', 'done', 'worked', 'open', 'from', 'commits', 'workers', 'docs', 'phases', 'kind']
# what `kind` can say: first what the matter was about, then what was the matter with it, or what was made. One or two of each, with commas
ABOUT = ['boot and context', 'the record', 'gap ledger', 'skills and rules of work', 'climb batch', 'tests and gate', 'workers and briefs', 'models and effort', 'questions and decisions of the curator', 'talk with the curator', 'public texts', 'container and platform', 'Fortress itself', 'measuring', 'studies of the past work']
SORT = ["done without the curator's yes", "the curator's word lost or bent", 'rule lost in a rewrite', 'rule known and not followed', 'rule followed by its letter', 'rule from one case', 'practice that nobody decided', 'claim without a look', 'on file and not used', 'stale or false text', 'failure without a sign', 'store that only fills', 'check that misses the fault', 'brief that misleads', 'work lost', 'wrong measure for the goal', 'one thing in several places', 'text that its reader cannot use', 'waste of tokens or time', 'work held up without need', 'new way of working', 'comparison or trial']
NEED = ['episode', 'when', 'matter', 'from', 'phases', 'kind']
ID = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}(\.\d+(,\d+)*)?$')
def read(s): return yaml.load(s, Loader=yaml.BaseLoader)      # every value as the text that stands there: a day stays a day, phase 69 stays 69
def lines(words, width):                   # words into lines; a word too long for a line, a path, breaks after a slash, and ends its line with a backslash
    out = ['']
    for w in words:
        if out[-1] and len(out[-1]) + 1 + len(w) > width: out.append('')
        if out[-1]: out[-1] += ' '
        while len(out[-1]) + len(w) > width:
            i = w.rfind('/', 0, width - 1) + 1 or width - 1
            out[-1] += w[:i] + '\\'; out.append(''); w = w[i:]
        out[-1] += w
    return out
def value(key, v, pad):                    # a field: on its own line if it fits, else as a folded block below it
    one = '%s%s: %s' % (pad, key, v)
    try: plain = '\n' not in v and read(one) == {key: v}
    except yaml.YAMLError: plain = False
    if plain and len(one) <= WIDTH: return one + '\n'
    inner = pad + '  '; width = WIDTH - len(inner)
    if any(len(w) > width for w in v.split()):               # only double quotes let a line end inside a word
        q = v.replace('\\', '\\\\').replace('"', '\\"').split()
        return '%s%s:\n%s"%s"\n' % (pad, key, inner, ('\n' + inner).join(lines(q, width - 2)))
    body = '\n\n'.join('\n'.join(inner + l for l in lines(p.split(), width)) for p in v.split('\n') if p.strip())
    return '%s%s: >-\n%s\n' % (pad, key, body)
def form(d, pad=''):
    return ''.join('%s%s:\n%s' % (pad, k, form(v, pad + '  ')) if isinstance(v, dict) else value(k, v, pad) for k, v in d.items())
def not_held(new, d):                      # why a file is not written anew: the line that is too long, such as one of the comment at the head, which the form leaves as it is
    if read(new) != d: return ['not written anew: the form does not hold this text, look at episode.py']
    return ['not written anew: line %d has %d characters, and %d is the most: %s' % (i, len(l), WIDTH, l) for i, l in enumerate(new.split('\n'), 1) if len(l) > WIDTH]
def points(prefixes):                      # the points that the annotations have for these messages, and the messages that the conversation has
    if not prefixes: return {}, set()
    pat = '|'.join(sorted(prefixes)); found, seen = {}, set()
    for l in subprocess.run(['grep', '-rhE', '"id": ?"(%s)"' % pat, STORE + 'glosses'], capture_output=True, text=True).stdout.split('\n'):
        if l.strip(): d = json.loads(l); found.setdefault(d['id'], set()).update(d.get('glosses', {}))
    for m in re.findall(r'(%s)' % pat, subprocess.run(['grep', '-rohE', '(%s)' % pat, STORE + 'conversation'], capture_output=True, text=True).stdout): seen.add(m)
    return found, seen
def ids_bad(src):                          # what is wrong with the IDs, by the field that names them
    ids, bad = {}, []
    for k, v in src.items():
        for i in v.split():
            if not ID.match(i): bad.append('from.%s: no ID of the form 449d8d7d-2135.2: %s' % (k, i))
            else: ids.setdefault(i.split('.')[0], []).append(i)
    found, seen = points(set(ids))
    for m, l in ids.items():
        if m not in seen: bad.append('no such message: ' + m); continue
        for i in l:
            if '.' in i and m in found and set(i.split('.')[1].split(',')) - found[m]: bad.append('the message has no such point: ' + i)
            if '.' not in i and m in found: bad.append('name the point, its message has %s: %s' % (', '.join(sorted(found[m], key=int)), i))
            if '.' in i and m not in found: bad.append('no annotation of this message yet, so no point either: ' + i)
    return bad
def sources_bad(d):                        # the commits and the documents that a text names
    bad = []
    for c in re.findall(r'\b[0-9a-f]{8,12}\b', str(d.get('commits') or '')):
        if subprocess.run(['git', '-C', ROOT, 'cat-file', '-e', c + '^{commit}'], capture_output=True).returncode: bad.append('no such commit: ' + c)
    for p in [x.strip() for x in str(d.get('docs') or '').split(',') if x.strip()]:
        if not os.path.exists(os.path.join(ROOT, 'explorations', p)): bad.append('no such file below explorations/: ' + p)
    return bad
def workers_bad(text):                     # the workers that a text names by their agent ID
    return ['no such worker: ' + a for a in re.findall(r'\ba[0-9a-f]{16}\b', text) if subprocess.run(['grep', '-rqF', a, STORE + 'workers']).returncode]
def speaks(text):                          # a sentence that is quoted, such as one of a brief, may say you
    text = re.sub(r'"[^"]*"', '', text)
    said = sorted(set(re.findall(r"\b(I|we|We|our|Our|us|you|You|your|Your|my|My)\b", text)))
    return ['speaks to or for somebody: ' + ', '.join(said)] if said else []
def check_later(f):                        # later.yaml: by episode and day, what was found about the time after an episode
    s = open(f, encoding='utf-8').read(); d = read(s); bad = []
    head = ''.join(l for l in s.splitlines(True) if l.startswith('#')); new = head + form(d)
    if not_held(new, d): return not_held(new, d)
    if new != s: open(f, 'w', encoding='utf-8').write(new)
    here = os.path.join(os.path.dirname(os.path.abspath(f)), 'episodes')
    for n, days in d.items():
        if not os.path.exists(os.path.join(here, n + '.yaml')): bad.append('no such episode: ' + n); continue
        end = re.findall(r'\d{4}-\d\d-\d\d', read(open(os.path.join(here, n + '.yaml'), encoding='utf-8').read())['when'])[-1]
        for day, e in days.items():
            if day <= end: bad.append('%s %s: within the days of the episode, to %s' % (n, day, end))
            if not e.get('what'): bad.append('%s %s: what is missing' % (n, day))
            bad += ['%s %s: %s' % (n, day, x) for x in speaks(e.get('what', '')) + sources_bad(e)]
    return bad + ids_bad({'%s %s' % (n, day): e['from'] for n, days in d.items() for day, e in days.items() if e.get('from')})
def check(f):
    s = open(f, encoding='utf-8').read(); bad = []
    try: d = read(s)
    except yaml.YAMLError as e: return ['no YAML: %s' % str(e).replace('\n', ' ')]
    if not isinstance(d, dict) or any(not isinstance(v, str) for k, v in d.items() if k != 'from'): return ['a field holds one text, and only from holds fields of its own']
    bad += ['field missing: ' + k for k in NEED if not d.get(k)]
    kinds = [k.strip() for k in d.get('kind', '').split(',')]
    bad += ['kind: not in the lists ABOUT and SORT of this script: ' + k for k in kinds if k not in ABOUT + SORT]
    size = sum(len(str(v).split()) for k, v in d.items() if k not in ('from', 'commits', 'workers', 'docs', 'phases', 'kind'))
    if size > 1250: print('%s: %d words in the fields of text. No fault, but it is heard, so some 1,000 are enough: cut it as write.md says.' % (os.path.basename(f), size))
    src = d.get('from') or {}
    if not isinstance(src, dict) or any(not isinstance(v, str) for v in src.values()): return bad + ['from: for each field its IDs, with a space between them']
    new = form(d)
    if not_held(new, d): return bad + not_held(new, d)
    if new != s: open(f, 'w', encoding='utf-8').write(new)
    bad += ['from names a field that is not there: ' + k for k in src if k not in d] + ids_bad(src)
    text = ' '.join(str(d.get(k) or '') for k in d if k not in ('from', 'commits', 'docs', 'phases'))
    return bad + speaks(text) + sources_bad(d) + workers_bad(d.get('workers') or '')
def on(words, path=None):                  # the episodes of a subject
    here = os.path.dirname(os.path.abspath(__file__)); hits = lambda v: len(re.findall(words, v, re.I)); found = []
    log = {h[:8] for h in subprocess.run(['git', '-C', ROOT, 'log', '--format=%H', 'main', '--', *re.split(r',\s*', path)], capture_output=True, text=True).stdout.split()} if path else set()
    later = read(open(os.path.join(here, 'later.yaml'), encoding='utf-8').read())
    for f in sorted(glob.glob(os.path.join(here, 'episodes/*.yaml'))):
        d = read(open(f, encoding='utf-8').read()); n = os.path.basename(f)[:-5]
        x = dict(name=n, when=d['when'], line=d['episode'], fields={k: hits(v) for k, v in d.items() if isinstance(v, str) and k not in ('when', 'commits', 'workers', 'docs', 'phases', 'kind') and hits(v)},
                 commits=len({c[:8] for c in re.findall(r'\b[0-9a-f]{8,12}\b', d.get('commits', ''))} & log), later=[day for day, e in later.get(n, {}).items() if hits(e.get('what', ''))])
        if x['fields'] or x['commits'] or x['later']: found.append(x)
    return found
if __name__ == '__main__':
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)                # | head is no fault
    if sys.argv[1:2] == ['--kind'] and len(sys.argv) == 3:
        for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
            d = read(open(f, encoding='utf-8').read())
            if sys.argv[2] in [k.strip() for k in d['kind'].split(',')]: print('%s  %s' % (os.path.basename(f)[:-5], d['episode']))
        sys.exit()
    if sys.argv[1:] == ['--list']:
        own, kinds = {}, {}
        for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
            d = read(open(f, encoding='utf-8').read())
            print('%s  %s' % (os.path.basename(f)[:-5], d['episode']))
            for k in d:
                if k not in FIELDS: own.setdefault(k, []).append(os.path.basename(f)[:-5])
            for k in d['kind'].split(','): kinds[k.strip()] = kinds.get(k.strip(), 0) + 1
        print('\nFields of their own, in how many episodes, with one for example:', '; '.join('%s (%d, %s)' % (k, len(v), v[0]) for k, v in sorted(own.items(), key=lambda x: -len(x[1]))) or 'none')
        print('\nKinds, in how many episodes:', '; '.join('%s (%d)' % (k, kinds.get(k, 0)) for k in ABOUT + SORT))
        sys.exit()
    if sys.argv[1:2] == ['--on'] and len(sys.argv) in (3, 4):
        found = on(*sys.argv[2:]); near = [x for x in found if {'episode', 'matter'} & set(x['fields'])]
        for title, l in (('In the first line or the matter', near), ('Further down, in a commit, or only in what was found later', [x for x in found if x not in near])):
            print('%s (%d):\n' % (title, len(l)))
            for x in l:
                where = ['%s %d' % (k, n) for k, n in x['fields'].items()] + ['commits on the file %d' % x['commits']] * bool(x['commits']) + ['found later: ' + ', '.join(x['later'])] * bool(x['later'])
                print('%s  %s  (%s)' % (x['name'], ' '.join(x['line'].split()), '; '.join(where)))
            print()
        sys.exit()
    if sys.argv[1:] == ['--short']:
        old = []
        for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
            d = read(open(f, encoding='utf-8').read()); n = os.path.basename(f)[:-5]
            if not d.get('outcome'): old.append(n)
            print('\n\n'.join(['# ' + n, '%s. %s' % (d['when'], d['episode'])] + ['%s: %s' % (k, ' '.join(d[k].split())) for k in ('matter', 'outcome', 'open') if d.get(k)]), end='\n\n\n')
        if old: print('Of the first form, without an outcome (%d): %s' % (len(old), ', '.join(old)), file=sys.stderr)
        sys.exit(bool(old))
    if sys.argv[1:2] == ['--sources']:
        for n in sys.argv[2:]:
            d = read(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes', n + '.yaml'), encoding='utf-8').read())
            print('\n'.join(['# ' + n] + ['from %s: %s' % x for x in (d.get('from') or {}).items()] + ['%s: %s' % (k, d[k]) for k in ('commits', 'workers', 'docs', 'phases') if d.get(k)]), end='\n\n')
        sys.exit()
    if sys.argv[1:2] == ['--text']:
        for f in sys.argv[2:]:                 # a path, or the name alone
            if not os.path.exists(f): f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes', f + '.yaml')
            d = read(open(f, encoding='utf-8').read())
            print('\n\n'.join(['# ' + os.path.basename(f)[:-5]] + ['%s: %s' % (k, v) for k, v in d.items() if k not in FIELDS[8:]]), end='\n\n\n')
        sys.exit()
    any_bad = 0
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sys.argv[1:] or sorted(glob.glob(os.path.join(here, 'episodes/*.yaml'))) + [os.path.join(here, 'later.yaml')]:
        b = (check_later if os.path.basename(f) == 'later.yaml' else check)(f); any_bad |= bool(b); print(os.path.basename(f), 'sound' if not b else ''); [print('  -', x) for x in b]
    sys.exit(any_bad)
