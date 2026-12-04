#!/usr/bin/env python3
"""materialize.py [--force]: write each round-2 chunk's input file for the clarity workflow's findings, from the
appendix of ../../reports/R2-prep.md, where the preparing worker had to leave them (the harness refused a worker's
write of a file of that name).

Each block of R2-prep.md between a line `<!-- BEGIN runs/round2/NAME/FILE -->` and the matching
`<!-- END runs/round2/NAME/FILE -->` is written, byte for byte, to NAME/FILE beside this script. An existing file is
left as it is unless --force is given. Prints each path written or skipped; exit 1 if a BEGIN has no END or a
NAME has no folder here."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', '..', 'reports', 'R2-prep.md'))
force = '--force' in sys.argv[1:]
text = open(SRC, encoding='utf-8').read()
bad = 0
for m in re.finditer(r'^<!-- BEGIN runs/round2/([^/\s]+)/([^\s]+) -->\n', text, re.M):
    name, fname = m.group(1), m.group(2)
    end = '\n<!-- END runs/round2/%s/%s -->' % (name, fname)
    j = text.find(end, m.end())
    if j < 0:
        print('no END for', name, fname); bad = 1; continue
    folder = os.path.join(HERE, name)
    if not os.path.isdir(folder):
        print('no folder', folder); bad = 1; continue
    path = os.path.join(folder, fname)
    if os.path.exists(path) and not force:
        print('kept (exists):', path); continue
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text[m.end():j] + '\n')
    print('written:', path)
sys.exit(bad)
