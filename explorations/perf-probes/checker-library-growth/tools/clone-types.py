#!/usr/bin/env python3
"""clone-types.py <tree without the four types> <tree with them> <out-dir>

Writes the library's four files with four more number types beside ZZ8, ZZ16, NN8 and NN16, declared
as those are: each block of lines that commit e143d45f00 added is written twice, the second time
for ZZ4, ZZ12, NN4 and NN12. A clone's native bodies raise, since no Java helper serves it. The
result is an input for the checker's counts, no library to run."""
import difflib, os, re, sys
a, b, out = sys.argv[1:4]
FILES = ['Library/FortressLibrary.fsi', 'Library/FortressLibrary.fss',
         'ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi', 'ProjectFortress/LibraryBuiltin/FortressBuiltin.fss']
NEW = {'8': '4', '16': '12'}
def clone(line):
    line = re.sub(r'(?<![A-Za-z])((?:as|bitsAs)?(?:ZZ|NN|ℤ|ℕ))(16|8)(?![0-9])', lambda m: m.group(1) + NEW[m.group(2)], line)
    return re.sub(r'builtinPrimitive\("[^"]*"\)', 'throw IntegerOverflow', line)
for f in FILES:
    x = open(os.path.join(a, f), encoding='utf-8').read().split('\n')
    y = open(os.path.join(b, f), encoding='utf-8').read().split('\n')
    r = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        block = y[j1:j2]
        if op == 'insert': r += block + [clone(l) for l in block]
        elif op == 'replace':
            assert len(block) == 1 and 'comprises' in block[0], block
            r.append(block[0].replace('NN8 }', 'NN8, ZZ12, ZZ4, NN12, NN4 }'))
        else: r += block
    p = os.path.join(out, f); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write('\n'.join(r))
