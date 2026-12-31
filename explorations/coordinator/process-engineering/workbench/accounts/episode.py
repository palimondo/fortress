# Writes and checks episodes: python3 episode.py FILE... writes each file anew in the one form, every line under 80 characters, and says what is wrong with the fields, the IDs, the commits and the paths. It exits 1 on any. Without FILE, it takes all of episodes/. --list prints the first line of each, the one by which an episode is found.
# A writer (write.md) types the fields as YAML with lines of any length. No word changes: the new text is read back and compared before the file is written.
import glob, json, os, re, subprocess, sys
import yaml
WIDTH = 79                                 # the curator reads the files on a phone
ROOT = '/home/user/fortress'; STORE = '/home/user/fortress-transcripts-blinded/workbench/'
FIELDS = ['episode', 'when', 'matter', 'wrong', 'why', 'done', 'worked', 'open', 'from', 'commits', 'docs', 'phases', 'kind']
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
def form(d):
    out = ''
    for k, v in d.items(): out += '%s:\n%s' % (k, ''.join(value(a, b, '  ') for a, b in v.items())) if isinstance(v, dict) else value(k, v, '')
    return out
def points(prefixes):                      # the points that the annotations have for these messages, and the messages that the conversation has
    if not prefixes: return {}, set()
    pat = '|'.join(sorted(prefixes)); found, seen = {}, set()
    for l in subprocess.run(['grep', '-rhE', '"id": ?"(%s)"' % pat, STORE + 'glosses'], capture_output=True, text=True).stdout.split('\n'):
        if l.strip(): d = json.loads(l); found.setdefault(d['id'], set()).update(d.get('glosses', {}))
    for m in re.findall(r'(%s)' % pat, subprocess.run(['grep', '-rohE', '(%s)' % pat, STORE + 'conversation'], capture_output=True, text=True).stdout): seen.add(m)
    return found, seen
def check(f):
    s = open(f, encoding='utf-8').read(); bad = []
    try: d = read(s)
    except yaml.YAMLError as e: return ['no YAML: %s' % str(e).replace('\n', ' ')]
    if not isinstance(d, dict) or any(not isinstance(v, str) for k, v in d.items() if k != 'from'): return ['a field holds one text, and only from holds fields of its own']
    bad += ['field missing: ' + k for k in NEED if not d.get(k)]
    size = len(' '.join(s.split()))        # the breaks and the indentation don't count
    if size > 3000: bad.append('%d characters, at most 3000' % size)
    src = d.get('from') or {}
    if not isinstance(src, dict) or any(not isinstance(v, str) for v in src.values()): return bad + ['from: for each field its IDs, with a space between them']
    new = form(d)
    if read(new) != d or max(map(len, new.split('\n'))) > WIDTH: return bad + ['not written anew: the form does not hold this text, look at episode.py']
    if new != s: open(f, 'w', encoding='utf-8').write(new)
    ids = {}
    for k, v in src.items():
        if k not in d: bad.append('from names a field that is not there: %s' % k)
        for i in str(v).split():
            if not ID.match(i): bad.append('from.%s: no ID of the form 449d8d7d-2135.2: %s' % (k, i))
            else: ids.setdefault(i.split('.')[0], []).append(i)
    found, seen = points(set(ids))
    for m, l in ids.items():
        if m not in seen: bad.append('no such message: ' + m); continue
        for i in l:
            if '.' in i and m in found and set(i.split('.')[1].split(',')) - found[m]: bad.append('the message has no such point: ' + i)
            if '.' not in i and m in found: bad.append('name the point, its message has %s: %s' % (', '.join(sorted(found[m], key=int)), i))
            if '.' in i and m not in found: bad.append('no annotation of this message yet, so no point either: ' + i)
    text = ' '.join(str(d.get(k) or '') for k in d if k not in ('from', 'commits', 'docs', 'phases'))
    said = sorted(set(re.findall(r"\b(I|we|We|our|Our|us|you|You|your|Your|my|My)\b", text)))
    if said: bad.append('speaks to or for somebody: ' + ', '.join(said))
    for c in re.findall(r'\b[0-9a-f]{8,12}\b', str(d.get('commits') or '')):
        if subprocess.run(['git', '-C', ROOT, 'cat-file', '-e', c + '^{commit}'], capture_output=True).returncode: bad.append('no such commit: ' + c)
    for p in [x.strip() for x in str(d.get('docs') or '').split(',') if x.strip()]:
        if not os.path.exists(os.path.join(ROOT, 'explorations', p)): bad.append('no such file below explorations/: ' + p)
    return bad
if __name__ == '__main__':
    if sys.argv[1:] == ['--list']: [print('%s  %s' % (os.path.basename(f)[:-5], read(open(f, encoding='utf-8').read())['episode'])) for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml')))]; sys.exit()
    any_bad = 0
    for f in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
        b = check(f); any_bad |= bool(b); print(os.path.basename(f), 'sound' if not b else ''); [print('  -', x) for x in b]
    sys.exit(any_bad)
