#!/usr/bin/env python3
"""matrix.py gen NAME TYPES OUTDIR [SKIP]: writes NAME.fss, one function for each cell: a value of a number type beside a
numeral, on each side of each operator; TYPES can be a .txt file of lines `TYPE | EXPRESSION in v` instead. SKIP names a file of the checker's output; the functions that it refuses are left out.
matrix.py read NAME.fss TREE: prints, from the checked tree that the checker leaves in analyzed_cache, the declaration that it chose
for each cell (the types of its two parameters, its file and line) and the type into which it converted the numeral.
matrix.py errors NAME.fss LOG: prints the refused cells with the checker's message."""
import re, sys
INT = ['v = 7', '7 = v', 'v < 7', '7 < v', 'v + 7', '7 + v', 'v MAX 7', '7 MAX v', 'v 7', 'v^2']
FLT = ['v = 2.5', '2.5 = v', 'v < 2.5', 'v + 2.5', '2.5 + v', 'v MAX 2.5']
def gen(name, types, out, skip=None):
    bad = set()
    if skip:
        old = open(f'{out}/{name}.fss').read().split('\n')
        for m in re.finditer(re.escape(name) + r'\.fss:(\d+)', open(skip).read()): bad.add(old[int(m[1]) - 1])
    rows, k = [], 0
    if types.endswith('.txt'): cells = [[x.strip() for x in l.split('|', 1)] for l in open(types) if '|' in l]
    else: cells = [(t, e) for t in types.split(',') for e in INT + FLT]
    for t, e in cells:
        k += 1
        l = f'c{k}(v: {t}): Any = {e}'
        if l not in bad: rows.append(l)
    open(f'{out}/{name}.fss', 'w').write(f'component {name}\nexport Executable\n' + '\n'.join(rows) + '\nrun(): () = ()\nend\n')
def read(fss, tree):
    src = open(fss).read().split('\n'); t = open(tree).read()
    decls = re.split(r'\n  \((?=FnDecl @)', t)[1:]
    for d in decls:
        ln = int(re.match(r'FnDecl @(?:"[^"]*":)?(\d+)', d)[1]); s = src[ln - 1]
        m = re.match(r'c\d+\(v: (\w+)\): Any = (.*)', s)
        if not m: continue
        i = d.find('(OpRef '); op = d[i:d.find('\n     _args=[', i)] if i >= 0 else ''
        j = op.find('_domain='); k = op.find('_effect=', j); dom = op[j:k]
        el = [x for x in re.findall(r'_text="(\w+)"', dom) if x not in ('FortressLibrary', 'FortressBuiltin', 'AnyType')]
        if 'AnyType' in dom: el = ['Any'] * dom.count('(AnyType ') or el
        w = re.search(r'_names=\[\s*\((?:NamedOp|Id) @(?:"([^"]*)":)?(\d+)', op)  # a file is named once, then left out
        file = w and (w[1] or re.findall(r'@"([^"]*)":\d', op[:w.start()])[-1]).split('/')[-1]
        args = d[d.find('\n     _args=[', i):]
        conv = re.search(r'_RewriteFnApp @[^\n]*\n\s*_argument=\((Int|Float)LiteralExpr', args)
        to = '-'
        if conv:
            f = args[conv.start():]; r = re.search(r'_range=\(TraitType @[^\n]*\n(?:[^\n]*\n)??\s*_info=\(TypeInfo\)\s*_name=\(Id[^\n]*_text="(\w+)"\)', f)
            to = r[1] if r else '?'
        print(f"{m[1]:5} {m[2]:12} {'(' + ', '.join(el) + ')':26} {file + ':' + w[2] if w else '?':28} {to}")
def errors(fss, log):
    src = open(fss).read().split('\n'); seen = set(); L = open(log).read()
    for m in re.finditer(re.escape(fss.split('/')[-1]) + r':(\d+)[^\n]*\n([^\n]*)', L):
        s = re.match(r'c\d+\(v: (\w+)\): Any = (.*)', src[int(m[1]) - 1])
        if s and m[1] not in seen: seen.add(m[1]); print(f'{s[1]:5} {s[2]:12} REFUSED {m[2].strip()[:110]}')
{'gen': gen, 'read': read, 'errors': errors}[sys.argv[1]](*sys.argv[2:])
