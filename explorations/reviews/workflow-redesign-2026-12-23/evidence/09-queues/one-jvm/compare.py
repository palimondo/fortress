"""compare.py <a> <b>: the compile stage of two runs, program by program: exit code, message, the class files, and the
other files that each compile left in the caches (analyzed trees, native wrappers)."""
import os, sys, zipfile
a, b = sys.argv[1:3]; v = len(sys.argv) > 3
def results(d): return {l.split('\t')[0]: l.split('\t')[1] for f in os.listdir(d) if f.startswith('results') for l in open(d + '/' + f) if not l.startswith('#')}
def text(d, p): return [l for l in open(d + '/raw/' + p + '.compile', encoding='utf-8', errors='replace') if not l.startswith('Picked up ')]
def files(d, p):
    r = d + '/files/' + p.split('/')[1]
    return {os.path.relpath(os.path.join(w, f), r): os.path.join(w, f) for w, _, fs in os.walk(r) for f in fs}
def jar(p):
    z = zipfile.ZipFile(p); return {i.filename: z.read(i) for i in z.infolist()}
ra, rb = results(a), results(b); n = dict(same=0, codes=0, messages=0, jars=0, trees=0); extra = {}
classes = 0
for p in sorted(set(ra) | set(rb)):
    if ra.get(p) != rb.get(p): n['codes'] += 1; print('CODE', p, ra.get(p), rb.get(p)); continue
    if text(a, p) != text(b, p): n['messages'] += 1; print('MESSAGE', p); v and print('  ', text(a, p)[:6], '\n  ', text(b, p)[:6])
    fa, fb = files(a, p), files(b, p); ok = True
    for f in sorted(set(fa) & set(fb)):
        if f.endswith('.jar'):
            x, y = jar(fa[f]), jar(fb[f]); classes += len(x)
            d = [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]
            if d: n['jars'] += 1; ok = False; print('JAR', p, len(d), 'of', len(x), 'entries:', ' '.join(d[:6]))
        elif 'logs/' not in f and open(fa[f], 'rb').read() != open(fb[f], 'rb').read():
            n['trees'] += 1; extra.setdefault('differs: ' + f.split('/')[1], []).append(p)
    for f in sorted(set(fa) ^ set(fb)):
        if 'logs/' in f: continue
        if f.endswith('.jar'): ok = False; print('JAR ONLY IN', 'a' if f in fa else 'b', p, f)
        else: extra.setdefault('only in ' + ('a: ' if f in fa else 'b: ') + f, []).append(p)
    n['same'] += ok
print(len(ra), 'programs in', os.path.basename(a), len(rb), 'in', os.path.basename(b), n, 'jar entries compared', classes)
for k, ps in extra.items(): print('  ', k, len(ps), ' '.join(q.split('/')[1] for q in ps[:4]))
