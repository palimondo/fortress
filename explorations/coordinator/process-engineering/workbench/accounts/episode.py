# Writes and checks episodes: python3 episode.py FILE... writes each file anew in the one form, every line under 80 characters, and says what is wrong with the fields, the IDs, the commits and the paths. It exits 1 on any. Over 5000 characters it asks whether a file holds two matters, which is no fault. Without FILE, it takes all of episodes/, and later.yaml, what was found about the days after them. --list prints the first line of each, the one by which an episode is found, and the fields that some have of their own. --text FILE... prints each without its sources, for a cold reader.
# A writer (write.md) types the fields as YAML with lines of any length. No word changes: the new text is read back and compared before the file is written.
import glob, json, os, re, subprocess, sys
import yaml
WIDTH = 79                                 # the curator reads the files on a phone
ROOT = '/home/user/fortress'; STORE = '/home/user/fortress-transcripts-blinded/workbench/'
FIELDS = ['episode', 'when', 'matter', 'wrong', 'why', 'done', 'worked', 'open', 'from', 'commits', 'workers', 'docs', 'phases', 'kind']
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
def speaks(text):
    said = sorted(set(re.findall(r"\b(I|we|We|our|Our|us|you|You|your|Your|my|My)\b", text)))
    return ['speaks to or for somebody: ' + ', '.join(said)] if said else []
def check_later(f):                        # later.yaml: by episode and day, what was found about the time after an episode
    s = open(f, encoding='utf-8').read(); d = read(s); bad = []
    head = ''.join(l for l in s.splitlines(True) if l.startswith('#')); new = head + form(d)
    if read(new) != d or max(map(len, new.split('\n'))) > WIDTH: return ['not written anew: the form does not hold this text, look at episode.py']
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
    size = len(' '.join(s.split()))        # the breaks and the indentation don't count
    if size > 5000: print('%s: %d characters. A question, no fault: are these two matters, each with a file of its own?' % (os.path.basename(f), size))
    src = d.get('from') or {}
    if not isinstance(src, dict) or any(not isinstance(v, str) for v in src.values()): return bad + ['from: for each field its IDs, with a space between them']
    new = form(d)
    if read(new) != d or max(map(len, new.split('\n'))) > WIDTH: return bad + ['not written anew: the form does not hold this text, look at episode.py']
    if new != s: open(f, 'w', encoding='utf-8').write(new)
    bad += ['from names a field that is not there: ' + k for k in src if k not in d] + ids_bad(src)
    text = ' '.join(str(d.get(k) or '') for k in d if k not in ('from', 'commits', 'docs', 'phases'))
    return bad + speaks(text) + sources_bad(d) + workers_bad(d.get('workers') or '')
if __name__ == '__main__':
    if sys.argv[1:] == ['--list']:
        own = {}
        for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
            d = read(open(f, encoding='utf-8').read())
            print('%s  %s' % (os.path.basename(f)[:-5], d['episode']))
            for k in d:
                if k not in FIELDS: own.setdefault(k, []).append(os.path.basename(f)[:-5])
        print('\nFields of their own:', '; '.join('%s (%s)' % (k, ', '.join(v)) for k, v in sorted(own.items())) or 'none')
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
