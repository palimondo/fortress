#!/usr/bin/env python3
"""Summarise ML's run under -XX:+PrintValueLayout -XX:+PrintFlatArrayLayout -XX:+PrintFieldLayout.

For each class of ML (and the holder classes), one block: the instance fields with their offsets as the
JVM printed them (kind, size/alignment, name, descriptor, and a flat field's layout kind), the five layout
lines, the null marker's offset, and each flat array class the JVM made for it (layout kind, element size).
Then the program's own lines (flat, atomic, null-restricted, bytes an element) for the class.
Usage: python3 -I summarize.py <ml-print.txt>
"""
import re, sys

text = open(sys.argv[1]).read().split('\n')
blocks, arrays, own = {}, {}, {}
i = 0
cur_own = None
while i < len(text):
    line = text[i]
    m = re.match(r'^Layout of class ML\$(\w+)@', line)
    if m:
        name, body = m.group(1), []
        i += 1
        while i < len(text) and not text[i].startswith('---'):
            body.append(text[i]); i += 1
        blocks[name] = body
        continue
    m = re.match(r'^Flat Type Array: \[LML\$(\w+);', line)
    if m:
        kind = text[i + 2].split(':', 1)[1].strip()
        size = text[i + 4].strip()
        arrays.setdefault(m.group(1), []).append('%s, %s' % (kind, size))
        i += 5
        continue
    m = re.match(r'^== (\w+) ', line)
    if m:
        cur_own = m.group(1)
    m = re.match(r'^\s+(plain|nullableAtomic|nrAtomic|nrNonAtomic)\s+(.*)$', line)
    if m and cur_own:
        own.setdefault(cur_own, []).append('%-15s %s' % (m.group(1), m.group(2).strip()))
    i += 1

for name in blocks:
    body = blocks[name]
    print('== ' + name)
    inst = False
    for b in body:
        if b.startswith('Instance fields:'):
            inst = True; continue
        if b.startswith('Static fields:'):
            inst = False; continue
        if inst and 'RESERVED' not in b:
            print('   ' + re.sub(r'ML\$\w+@0x[0-9a-f]+ ', '', b.strip()))
        if re.match(r'^(Instance size|BUFFERED|NULL_FREE|NULLABLE|Null marker offset)', b):
            print('   ' + b.strip())
    for a in arrays.get(name, []):
        print('   array class: ' + a)
    for o in own.get(name, []):
        print('   ML: ' + o)
