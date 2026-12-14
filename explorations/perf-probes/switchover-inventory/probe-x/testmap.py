#!/usr/bin/env python3
"""testmap.py <ProjectFortress> <dir>...: one line a program, 'program<TAB>dir/X.test', from each .test file's
tests= key (continuation lines joined, a path cut to its last name), else the .test file's own name, as
FileTests.suiteFromListOfFiles reads them."""
import os, sys
pf = sys.argv[1]
for d in sys.argv[2:]:
    for f in sorted(os.listdir(os.path.join(pf, d))):
        if not f.endswith('.test') or f.startswith('.'): continue
        raw = open(os.path.join(pf, d, f), errors='replace').read().split('\n')
        lines, acc = [], ''
        for l in raw:
            if l.endswith('\\'): acc += l[:-1] + ' '; continue
            lines.append(acc + l); acc = ''
        names = None
        for l in lines:
            s = l.strip()
            if s.startswith('tests') and s[5:].lstrip().startswith('='):
                v = s.split('=', 1)[1].split()
                if v: names = [x.rsplit('/', 1)[-1] for x in v]
        for n in names or [f[:-5]]:
            print(n + '\t' + d + '/' + f)
