#!/usr/bin/env python3
# judge_run.py FOLDER PROGRAM STAMPFILE : what `fortress run PROGRAM` could say before it starts, from the small files that
# both designs already write.  It answers whether the program's code and each part that the run would take were made by the
# compiler that runs now, and against one content of each api.  Neither design has this check: it shows that the folder of each
# holds what the check needs.  It reads no source.
import glob, hashlib, os, sys
folder, program, stampfile = sys.argv[1:4]
now = open(stampfile).read().strip()
B, A = os.path.join(folder, 'bytecode_cache'), os.path.join(folder, 'analyzed_cache')
parts = os.path.join(B, program + '.parts')
places = parts if os.path.isdir(parts) else B
def code(unit):
    for n in (unit, 'fortress.' + unit):
        p = os.path.join(places, n + '.jar')
        if os.path.exists(p): return p
def says(unit, jar):
    if os.path.islink(jar):                                       # the store: the name leads to the entry, the fingerprint lies beside it
        f = os.path.realpath(jar) + '.fingerprint'
        lines = [l.split() for l in open(f)]
        for l in lines:
            if l[0] == 'code': lines = lines + [m.split() for m in open(os.path.join(A, l[1] + '.fingerprint'))]
        return ' '.join(next(l[1:] for l in lines if l[0] == 'compiler')), {l[1]: l[2] for l in lines if l[0] == 'source'}
    h = hashlib.sha1(open(jar, 'rb').read()).hexdigest()           # our repair: the one of the unit's small files that names this jar's content
    for f in glob.glob(os.path.join(A, unit + '-*.tfs.rec')):
        lines = [l.split() for l in open(f)]
        if any(l[0] == 'jar' and l[1] == h for l in lines):
            return ' '.join(next(l[1:] for l in lines if l[0] == 'build')), {l[4]: l[1] for l in lines if l[0] in ('source', 'read')}
    return None, {}
wrong, seen, todo, apis = [], set(), [program], {}
while todo:
    u = todo.pop()
    if u in seen or not code(u): continue
    seen.add(u); made, sources = says(u, code(u))
    if made != now: wrong.append(u + ' was made by another compiler' if made else u + "'s jar is not the one that its file names")
    for s, h in sources.items():
        if s.endswith('.fsi'):
            todo.append(s[:-4])
            if apis.setdefault(s, (h, u))[0] != h: wrong.append('%s and %s were made against two contents of %s' % (apis[s][1], u, s))
print('   the check would say: ' + ('; '.join(wrong) if wrong else 'the %d parts fit' % len(seen)))
