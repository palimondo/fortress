# Checks episodes written by write.md: python3 check_episode.py FILE... prints what is wrong with the form, the IDs, the commits and the paths, and exits 1 on any.
import glob, json, os, re, subprocess, sys
import yaml
ROOT = '/home/user/fortress'; STORE = '/home/user/fortress-transcripts-blinded/workbench/'
FIELDS = ['episode', 'when', 'matter', 'wrong', 'why', 'done', 'worked', 'open', 'from', 'commits', 'docs', 'phases', 'kind']
NEED = ['episode', 'when', 'matter', 'from', 'phases', 'kind']
ID = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}(\.\d+(,\d+)*)?$')
def points(prefixes):                      # the points that the annotations have for these messages, and the messages that the conversation has
    if not prefixes: return {}, set()
    pat = '|'.join(sorted(prefixes)); found, seen = {}, set()
    for l in subprocess.run(['grep', '-rhE', '"id": ?"(%s)"' % pat, STORE + 'glosses'], capture_output=True, text=True).stdout.split('\n'):
        if l.strip(): d = json.loads(l); found.setdefault(d['id'], set()).update(d.get('glosses', {}))
    for m in re.findall(r'(%s)' % pat, subprocess.run(['grep', '-rohE', '(%s)' % pat, STORE + 'conversation'], capture_output=True, text=True).stdout): seen.add(m)
    return found, seen
def check(f):
    s = open(f, encoding='utf-8').read(); bad = []
    try: d = yaml.safe_load(s)
    except yaml.YAMLError as e: return ['no YAML: %s' % str(e).split('\n')[0]]
    bad += ['field missing: ' + k for k in NEED if not d.get(k)]
    if len(s) > 3000: bad.append('%d characters, at most 3000' % len(s))
    src = d.get('from') or {}
    if not isinstance(src, dict): return bad + ['from: one line of IDs for each field']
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
    any_bad = 0
    for f in sys.argv[1:] or sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'episodes/*.yaml'))):
        b = check(f); any_bad |= bool(b); print(os.path.basename(f), 'sound' if not b else ''); [print('  -', x) for x in b]
    sys.exit(any_bad)
