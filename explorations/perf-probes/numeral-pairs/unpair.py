#!/usr/bin/env python3
"""unpair.py HOME: in an overlay of a build (own copies of Library/ and LibraryBuiltin/), strikes every = between two different
number types and makes the library's = and =/= over (Any, Any) generic over a type parameter, so that promotion reaches them."""
import re, sys
N = 'ZZ8 ZZ16 NN8 NN16 ZZ32 ZZ64 NN32 NN64 ZZ QQ RR64 RR32'.split()
home, struck = sys.argv[1], {}
for f in ('Library/FortressLibrary', 'ProjectFortress/LibraryBuiltin/FortressBuiltin'):
    for ext in ('.fsi', '.fss'):
        cur, out, n = None, [], 0
        for l in open(home + '/' + f + ext, encoding='utf-8'):
            m = re.match(r'(?:value )?(?:trait|object) (\w+)', l)
            if m: cur = m[1]
            m = re.match(r'\s+opr =\(self, *\w+ *: *(\w+)\) *:', l)
            if m and cur in N and m[1] in N and m[1] != cur: n += 1; continue
            out.append(l)
            if f.startswith('Library') and re.match(r'opr (=|=/=)\(a:Any, b:Any\)', l):
                out[-1] = re.sub(r'(=|=/=)\(a:Any, b:Any\)', r'\1[\\T\\](a:T, b:T)', l, count=1)
        open(home + '/' + f + ext, 'w', encoding='utf-8').write(''.join(out)); struck[f.split('/')[-1] + ext] = n
print(struck)
