#!/usr/bin/env python3
"""promote.py <ProjectFortress> <folder>: a plain copy, in <folder>, of each program whose expected failure the one
library ends (the class "failure gone" of table.tsv): the component without XXX, and a .test file with link, run and
run_out_contains=PASS. It prints the .test files, for one JVM from ProjectFortress/ with FORTRESS_LIBRARY=one:
    bin/fortress junit $(python3 promote.py . /abs/folder)
A program that does not print PASS gets run_out_does_not_contain=FAIL: it still needs its assertion."""
import csv, os, re, sys
HERE = os.path.dirname(os.path.realpath(__file__))
pf, out = os.path.realpath(sys.argv[1]), os.path.realpath(sys.argv[2])
os.makedirs(out, exist_ok=True)
for r in csv.DictReader(open(os.path.join(HERE, 'table.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['class'] != 'failure gone' or r['kind'] != 'XXX': continue
    d, t = r['test'].split('/')
    m = re.search(r'(?m)^tests=\s*(\S+)', open(os.path.join(pf, d, t)).read())
    prog = m.group(1) if m else t[:-5]
    name = re.sub(r'^XXX', '', t[:-5])
    src = re.sub(r'\b%s\b' % re.escape(prog), name, open(os.path.join(pf, d, prog + '.fss')).read())
    src = src.replace('NothingObject[\\', 'Nothing[\\').replace(': Character', ': Char')
    open(os.path.join(out, name + '.fss'), 'w').write(src)
    check = 'run_out_contains=PASS' if 'PASS' in src else 'run_out_does_not_contain=FAIL'
    open(os.path.join(out, name + '.test'), 'w').write('tests=%s\nlink\nrun\n%s\n' % (name, check))
    print(os.path.join(out, name + '.test'))
