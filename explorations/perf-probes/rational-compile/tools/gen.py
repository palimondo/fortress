#!/usr/bin/env python3
"""gen.py <RationalTest.fss> <out-dir>: the programs of the growth counts.

  RatioFirst<n>     the first n assertions of RationalTest
  RatioVars         RationalTest with each numeral of an assertion a variable, n7: ZZ32 = 7 before them
  RatioQuotVars     RationalTest with each quotient of two numerals a variable, q4: QQ = 1/2 before them
  RatioSplit<k>     RationalTest's assertions in functions of k each
  Form<name><n>     one form of assertion n times
  Nest<name><d>     one assertion with a nest of depth d
"""
import os, re, sys
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
text = open(src).read()
asserts = [l.strip() for l in text.split('\n') if l.strip().startswith('assert(')]
def write(name, body, decls=''):
    open('%s/%s.fss' % (out, name), 'w').write('component %s\nexport Executable\n\n%srun(): () = do\n%s\n  println("PASS")\nend\n\nend\n' % (name, decls, '\n'.join('  ' + b for b in body)))
write('RatioWhole', asserts)
for n in (88, 176, 352): write('RatioFirst%d' % n, asserts[:n])
def outside(f, l): return ''.join(p if i % 2 else f(p) for i, p in enumerate(re.split(r'("[^"]*")', l)))
names = {}
def var(m): names.setdefault(m.group(0), 'n' + m.group(0)); return names[m.group(0)]
body = [outside(lambda s: re.sub(r'\b\d+\b', var, s), l) for l in asserts]
write('RatioVars', ['%s: ZZ32 = %s' % (v, k) for k, v in names.items()] + body)
quots = {}
def quot(m):
    k = m.group(0); v = quots.setdefault(k, 'q%d' % len(quots)); return v
body = [outside(lambda s: re.sub(r'\b\d+/\d+\b', quot, s), l) for l in asserts]
write('RatioQuotVars', ['%s: QQ = %s' % (v, k) for k, v in quots.items()] + body)
for k in (50,):
    parts = [asserts[i:i + k] for i in range(0, len(asserts), k)]
    decls = ''.join('part%d(): () = do\n%s\nend\n\n' % (i, '\n'.join('  ' + a for a in p)) for i, p in enumerate(parts))
    write('RatioSplit%d' % k, ['part%d()' % i for i in range(len(parts))], decls)
forms = {
    'Int': lambda i: 'assert(2, 2, "m")',
    'Bool': lambda i: 'assert(1/2 < 3/2, true, "m")',
    'Str': lambda i: 'assert("a", "a", "m")',
    'Quot': lambda i: 'assert(1/2, 3/6, "m")',
    'QuotApart': lambda i: 'assert(1/%d, 3/%d, "m")' % (2 + 2 * i, 6 + 6 * i),
    'QuotZero': lambda i: 'assert(1/0, 3/0, "m")',
    'Max': lambda i: 'assert(1/0 MAX 17/7, 1/0, "m")',
    'Typed': lambda i: 'assert(a, b, "m")',
}
for f, g in forms.items():
    for n in (100, 200, 400):
        if n != 200 and f not in ('Quot', 'QuotApart'): continue
        write('Form%s%d' % (f, n), (['a: QQ = 1/2', 'b: QQ = 3/6'] if f == 'Typed' else []) + [g(i) for i in range(n)])
def nest(op, d):
    e = '1/0'
    for _ in range(d - 1): e = op(e)
    return e
nests = {'Div': lambda e: '1/(%s)' % e, 'Chain': lambda e: e + ' / 1/0', 'Plus': lambda e: '(%s) + 1/0' % e, 'PlusChain': lambda e: e + ' + 1/0'}
for f, op in nests.items():
    for d in (1, 2, 4, 6, 8): write('Nest%s%d' % (f, d), ['assert(%s, 1/0, "m")' % nest(op, d)] * 10)
