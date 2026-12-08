#!/usr/bin/env python3
# count.py FILE...: for each Fortress source file, its lines and characters whole, and of code: the text without
# comments, (* ... *) nested and (*) to the end of the line, and without the lines that are then blank.  A character
# is a Unicode code point, so a sign such as ∑ counts as one.  A last line gives the totals.
import sys

def code(text):
    out, i, depth = [], 0, 0
    while i < len(text):
        if text.startswith('(*)', i) and depth == 0:
            while i < len(text) and text[i] != '\n':
                i += 1
        elif text.startswith('(*', i):
            depth += 1; i += 2
        elif text.startswith('*)', i) and depth > 0:
            depth -= 1; i += 2
        elif depth > 0:
            if text[i] == '\n':
                out.append('\n')
            i += 1
        else:
            out.append(text[i]); i += 1
    lines = [l.rstrip() for l in ''.join(out).split('\n')]
    return '\n'.join(l for l in lines if l.strip()) + '\n'

tw = tc = cw = cc = 0
for path in sys.argv[1:]:
    text = open(path, encoding='utf-8').read()
    c = code(text)
    a = (text.count('\n'), len(text), c.count('\n'), len(c))
    tw += a[0]; tc += a[1]; cw += a[2]; cc += a[3]
    print('%-60s whole %4d/%6d  code %4d/%6d' % ((path,) + a))
if len(sys.argv) > 2:
    print('%-60s whole %4d/%6d  code %4d/%6d' % ('total', tw, tc, cw, cc))
