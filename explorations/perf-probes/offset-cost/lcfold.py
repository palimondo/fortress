#!/usr/bin/env python3
"""lcfold.py: the offset-cost probe's filter of lctree.py's output (stdin): the first compile only, without the
call counts, and with the subtree of each inlined box factory or constructor (FZZ32::make, FBoolean::make,
ConcreteTuple::make, <init>: the method-handle frames under them) folded away, except its calls that C2 did
not inline, which are kept at their own depth."""
import sys, re
skip = None; n = 0
for line in sys.stdin:
    line = line.rstrip('\n')
    if line.startswith('=='):
        n += 1
        if n > 1: break
        print(line); continue
    d = len(line) - len(line.lstrip(' '))
    if skip is not None and d > skip:
        if ': NOT' in line: print(re.sub(r' count \d+', '', line))
        continue
    skip = None
    print(re.sub(r' count \d+', '', line))
    if re.search(r'::make \(|::<init> \(', line) and ': INLINE' in line: skip = d
