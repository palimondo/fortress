# tally.py STRACE CACHES: the files of the caches folder that a traced command opened, by folder and mode.
import re, sys, os, collections
st, caches = sys.argv[1], os.path.realpath(sys.argv[2])
R, WR, MISS, UN = (collections.OrderedDict() for _ in range(4))
for l in open(st, errors='replace'):
    m = re.search(r'(openat|creat|unlink|rename)\((?:AT_FDCWD, )?"([^"]*)"(.*)', l)
    if not m: continue
    call, p, rest = m.groups()
    p = os.path.normpath(p)
    if not p.startswith(caches + '/'):
        if p.endswith('Error.log'): (WR if 'O_WRONLY' in rest else UN if call == 'unlink' else R).setdefault('(beside the source) ' + os.path.basename(p), 1)
        continue
    q = p[len(caches) + 1:]
    if q.startswith('logs/'): q = 'logs/.../' + os.path.basename(q)
    if call == 'unlink': UN[q] = 1
    elif 'O_DIRECTORY' in rest: continue
    elif 'ENOENT' in rest: MISS[q] = 1
    elif 'O_WRONLY' in rest or 'O_RDWR' in rest or call == 'creat': WR[q] = WR.get(q, 0) + 1
    else: R[q] = R.get(q, 0) + 1
def show(name, d):
    by = collections.OrderedDict()
    for q in d:
        by.setdefault(os.path.dirname(q), []).append(os.path.basename(q))
    for folder, fs in by.items():
        size = sum(os.path.getsize(os.path.join(caches, folder, f)) for f in fs if os.path.isfile(os.path.join(caches, folder, f)))
        if folder.startswith('nativewrapper'): fs = ['%d wrapper classes' % len(fs)]
        fs = [re.sub(r'-[0-9a-f]+(\.tf[is])$', r'\1', f) for f in fs]
        print('   %-7s %-26s %2d files %9d bytes  %s' % (name, folder[:26] or '.', len(by[folder]), size, ' '.join(sorted(fs))))
show('reads', R); show('writes', WR); show('missing', MISS); show('deletes', UN)
