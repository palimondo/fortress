#!/usr/bin/env python3
# made.py snap FOLDER FILE   : writes down each file of a caches folder: name, size, date, inode, and where a link points.
# made.py diff FOLDER FILE   : what is new or changed since, by kind, in one line. Counts files, asks no fortress command.
import json, os, re, sys
what, folder, state = sys.argv[1:4]
def look():
    out = {}
    for root, dirs, files in os.walk(folder):
        for f in files + [d for d in dirs if os.path.islink(os.path.join(root, d))]:
            p = os.path.join(root, f)
            try: s = os.lstat(p)
            except FileNotFoundError: continue
            out[os.path.relpath(p, folder)] = [s.st_size, s.st_mtime_ns, s.st_ino, os.readlink(p) if os.path.islink(p) else None]
    return out
if what == 'snap':
    json.dump(look(), open(state, 'w')); sys.exit()
old, new = json.load(open(state)), look()
kinds, names, size = {}, {'trees': [], 'code': []}, 0
def kind(p, v):
    d, f = p.split(os.sep)[0], os.path.basename(p)
    if v[3] is not None: return 'link'
    if f.endswith('.jar'): return 'jar'
    if re.search(r'\.tfi$', f): return 'api tree'
    if re.search(r'\.tfs$', f): return 'rewritten tree' if d == 'interpreter_cache' else 'component tree'
    if f.endswith(('.rec', '.fingerprint')): return 'fingerprint'
    if f.endswith('.class'): return 'wrapper'
    if f.endswith('.facts'): return 'facts'
    return 'other'
for p, v in sorted(new.items()):
    if old.get(p) == v: continue
    k = kind(p, v); kinds[k] = kinds.get(k, 0) + 1
    if v[3] is None: size += v[0]
    unit = re.sub(r'^fortress\.', '', os.path.basename(p))
    unit = re.sub(r'-[0-9a-f]+(\.tf[is])$', r'\1', unit); unit = re.sub(r'-[0-9a-f]{20}\.jar$', '.jar', unit)
    if k == 'jar': names['code'].append(unit[:-4])
gone = len([p for p in old if p not in new])
made = ', '.join('%d %s%s' % (n, k, '' if n == 1 else 's') for k, n in sorted(kinds.items()) if k in ('api tree', 'component tree', 'rewritten tree', 'jar', 'wrapper'))
print('   written: ' + (made or 'no tree, no jar') + (' (code of %s)' % ', '.join(names['code']) if names['code'] else '')
      + ('; %d files gone' % gone if gone else ''))
