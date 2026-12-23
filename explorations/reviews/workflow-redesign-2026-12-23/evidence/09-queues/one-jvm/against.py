"""against.py <a> <b> [library]: two runs of step 7's compiles, program by program: exit code, message, class files, and the
trees and wrappers that each compile left. A run is a work folder of run.sh kept with SUITE_KEEP=1 (the library named), or
a folder of fresh.sh. Of a message it leaves out the JVM's "Picked up" line and a stack trace's frames from Shell down."""
import os, re, sys, zipfile
class Run:
    def __init__(s, d, lib):
        s.kept = os.path.isdir(f'{d}/{lib}/compiled'); s.d = f'{d}/{lib}/compiled' if s.kept else d; s.rc = {}
        for f in ['compiles.tsv'] if s.kept else [f for f in os.listdir(d) if f.startswith('results')]:
            for l in open(f'{s.d}/{f}'):
                c = l.rstrip('\n').split('\t')
                if s.kept: s.rc[c[0] + '/' + c[1]] = (int(c[2]), int(c[3]))
                else: s.rc[c[0]] = (int(c[1]), int(c[2]))
    def text(s, p):
        t = [l for l in open(f'{s.d}/raw/{p}.compile', encoding='utf-8', errors='replace') if not l.startswith('Picked up ')]
        return [l for l in t if not re.match(r'\s+(at |\.\.\. \d+ more)', l)], [l for l in t if re.match(r'\s+at ', l)]
    def files(s, p):
        r = f'{s.d}/files/{p}' if s.kept else f'{s.d}/files/{p.split("/")[1]}'; out = {}
        for w, _, fs in os.walk(r):
            for f in fs:
                k = os.path.relpath(os.path.join(w, f), r)
                out[k if s.kept else k.split('/', 1)[1]] = os.path.join(w, f)
        return out
def jar(p):
    if not zipfile.is_zipfile(p): return {'(not a jar)': open(p, 'rb').read()}
    z = zipfile.ZipFile(p); return {i.filename: z.read(i) for i in z.infolist()}
lib = sys.argv[3] if len(sys.argv) > 3 else 'one'
a, b = Run(sys.argv[1], lib), Run(sys.argv[2], lib)
n = dict(codes=0, messages=0, frames=0, jars=0, others=0); jars = entries = 0; only = {}
for p in sorted(set(a.rc) | set(b.rc)):
    if p not in a.rc or p not in b.rc: print('ONLY IN', 'a' if p in a.rc else 'b', p); continue
    if a.rc[p][0] != b.rc[p][0]: n['codes'] += 1; print('CODE', p, a.rc[p][0], b.rc[p][0]); continue
    (ta, fa), (tb, fb) = a.text(p), b.text(p)
    if ta != tb: n['messages'] += 1; print('MESSAGE', p); print(*[f'   {x!r}\n   {y!r}' for x, y in zip(ta, tb) if x != y][:2], sep='\n')
    top = lambda f: [l for l in f if 'com.sun.fortress.Shell.' not in l and 'CompileSuite' not in l and 'java.base' not in l]
    if top(fa) != top(fb): n['frames'] += 1; print('FRAMES', p)
    x, y = a.files(p), b.files(p)
    for f in sorted(set(x) | set(y)):
        if 'logs/' in f: continue
        if f not in x or f not in y: n['others'] += 1; only.setdefault(('a' if f in x else 'b', f), []).append(p); continue
        if f.endswith('.jar'):
            u, v = jar(x[f]), jar(y[f]); jars += 1; entries += len(u)
            d = [k for k in sorted(set(u) | set(v)) if u.get(k) != v.get(k)]
            if d: n['jars'] += 1; print('JAR', p, len(d), 'of', len(u), 'entries:', *d[:6])
        elif open(x[f], 'rb').read() != open(y[f], 'rb').read(): n['others'] += 1; print('FILE', p, f)
for (r, f), ps in only.items(): print('FILE ONLY IN', r, f, 'at', len(ps), 'programs, as', ps[0])
ms = lambda r: sorted(t for _, t in r.rc.values())
for r, name in (a, sys.argv[1]), (b, sys.argv[2]): print(f'{name}: {len(r.rc)} programs, {sum(ms(r)) / 1000:.0f} s of compiling, median {ms(r)[len(r.rc) // 2]} ms, longest {ms(r)[-1]} ms')
print('jars compared', jars, 'with', entries, 'entries; differ:', n)
