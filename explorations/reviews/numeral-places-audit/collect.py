# collect.py: print each cell of the probes, as walk and the compiled run print it, and the checker errors by source line, from the outputs that all.sh leaves in $OUT.
import re, os, sys, glob
import os
here = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUT') or os.path.join(os.popen('git -C %s rev-parse --show-toplevel' % here).read().strip(), 'tmp', 'numeral-places-audit-out')
names = open(os.path.join(here, 'names.txt')).read().split()
def walkish(path):
    out = {}; err = None
    if not os.path.exists(path): return out, 'not run'
    lines = open(path).read().splitlines()
    for l in lines:
        m = re.match(r'^([a-z]+\.\d+) (.*): (\S.*)$', l)
        if m:
            key = m.group(1)
            out.setdefault(key, []).append((m.group(2), m.group(3)))
    # first error line
    txt = '\n'.join(l for l in lines if not l.startswith('Picked up') and not l.startswith('\tat '))
    for pat in ['Error trying to close method scope', 'VerifyError', 'CastError', 'ClassCastException', 'is unreachable', 'Right-hand side has type', 'Could not', 'Must provide', 'Unification error', 'Type mismatch', 'RHS expression type', "Can't infer", 'Failed to find', 'CompilerError', 'Syntax Error']:
        if pat in txt:
            i = txt.index(pat); err = txt[max(0,i-80):i+200].replace('\n',' | ')
            break
    return out, err
def chk(path, src):
    res = []
    if not os.path.exists(path): return ['not run']
    txt = open(path).read()
    srcl = open(src).read().splitlines()
    for m in re.finditer(r'chk/(\w+)\.fss:(\d+):[^\n]*\n\s+(.*)', txt):
        ln = int(m.group(2)); res.append('L%d [%s] %s' % (ln, srcl[ln-1].strip()[:70], m.group(3)[:200]))
    if 'CompilerError' in txt: res.append('codegen wall (CompilerError, sayWhat)')
    if not res: res.append('accepted')
    return res
for n in names:
    print('=====', n)
    w, we = walkish(os.path.join(OUT, 'walk-%s.txt' % n))
    c, ce = walkish(os.path.join(OUT, 'comp-%s.txt' % n))
    for k in sorted(set(w) | set(c), key=lambda s: (s.split('.')[0], int(s.split('.')[1]))):
        print('  %-7s walk: %-40s comp: %s' % (k, '; '.join(v for _, v in w.get(k, [])) or '-', '; '.join(v for _, v in c.get(k, [])) or '-'))
    if we: print('  walk-stop:', we[:300])
    if ce: print('  comp-stop:', ce[:300])
    for r in chk(os.path.join(OUT, 'chkc-%s.txt' % n), os.path.join(here, 'chk', '%sC.fss' % n)): print('  chk:', r)
