# trees.py A B NAME: compares two checked trees of NAME.fss (analyzed_cache/NAME-*.tfs), declaration by declaration, without places, with the
# made names numbered anew in each, and without an Overloading's own info, which is its first reference's.
import re, sys
def load(f):
    t = re.sub(r' @(?:"[^"]*"|[0-9:~.])*', '', open(f, errors='replace').read())
    t = re.sub(r'\(Overloading\s+_info=\(ExprInfo(\s+_parenthesized=true)?\)', '(Overloading _info', t)
    d = {}
    for p in re.split(r'(?=\n[ ]*\(FnDecl)', t):
        m, made = re.search(r'_text="(call\d+)"', p), {}
        d[m.group(1) if m else 'other%d' % len(d)] = re.sub(r'([$#])(\d+)', lambda m: m.group(1) + 'n%d' % made.setdefault(m.group(2), len(made)), p)
    return d
a, b, name = load(sys.argv[1]), load(sys.argv[2]), sys.argv[3]
bad = [k for k in a if a[k] != b.get(k)] + [k for k in b if k not in a]
print(f"{name}: {len(a)} parts of the checked tree, {sum(k[:4] == 'call' for k in a)} of them calls, {len(bad)} differ")
src = open(name + '.fss').read().split('\n')
for k in bad[:6]:
    x, y = a.get(k, ''), b.get(k, '')
    i = next((i for i, (p, q) in enumerate(zip(x, y)) if p != q), 0)
    print('  ', k, [l for l in src if l.startswith('  ' + k + '()')], '\n     kept ', repr(x[max(0, i-60):i+140]), '\n     fresh', repr(y[max(0, i-60):i+140]))
sys.exit(1 if bad else 0)
