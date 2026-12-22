#!/usr/bin/env python3
"""supertypes.py <tree>: the supertypes of some types of the one library, read from the extends clauses
of its apis, for the count of JVM interfaces that a direct mapping of covariance would give an instance."""
import re, sys
root = sys.argv[1]
text = ''
for f in ('Library/FortressLibrary.fsi', 'ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi',
          'ProjectFortress/LibraryBuiltin/AnyType.fsi'):
    try: text += open(root + '/' + f, encoding='utf-8').read() + '\n'
    except FileNotFoundError: pass
out, i, depth = [], 0, 0                                   # drop (* nested comments *)
while i < len(text):
    if text.startswith('(*', i): depth += 1; i += 2
    elif text.startswith('*)', i) and depth: depth -= 1; i += 2
    else:
        if not depth: out.append(text[i])
        i += 1
text = ''.join(out)

def split(s):                                              # at top-level commas
    r, d, cur = [], 0, ''
    k = 0
    while k < len(s):
        if s.startswith('[\\', k) : d += 1; cur += '[\\'; k += 2; continue
        if s.startswith('\\]', k) : d -= 1; cur += '\\]'; k += 2; continue
        if s[k] in '({': d += 1
        if s[k] in ')}': d -= 1
        if s[k] == ',' and d == 0: r.append(cur.strip()); cur = ''
        else: cur += s[k]
        k += 1
    if cur.strip(): r.append(cur.strip())
    return r

NAME = r'([A-Za-z][A-Za-z0-9_]*)'
decl = {}
for m in re.finditer(r'(?m)^\s*(?:private\s+)?(?:value\s+)?(?:trait|object)\s+' + NAME, text):
    j, params = m.end(), ''
    if text.startswith('[\\', j):
        d, k = 0, j
        while True:
            if text.startswith('[\\', k): d += 1; k += 2
            elif text.startswith('\\]', k):
                d -= 1; k += 2
                if d == 0: break
            else: k += 1
        params, j = text[j+2:k-2], k
    if j < len(text) and text[j] == '(':
        d, k = 0, j
        while True:
            d += {'(': 1, ')': -1}.get(text[k], 0); k += 1
            if d == 0: break
        j = k
    names = []
    for p in split(params):
        p = re.sub(r'^(nat|int|bool|opr)\s+', '', p); names.append(re.match(r'\S+', p).group(0))
    rest = text[j:j+1500]
    e = re.match(r'\s*extends\s*', rest)
    exts = []
    if e:
        r = rest[e.end():]
        if r[0] == '{':
            d, k = 0, 0
            while True:
                d += {'{': 1, '}': -1}.get(r[k], 0); k += 1
                if d == 0: break
            exts = split(r[1:k-1])
        else:
            q = re.match(NAME + r'(\[\\.*?\\\](?=\s))?', r, re.S); exts = [q.group(0)]
    exts = [re.sub(r'\s+where\s*\{.*\}$', '', x, flags=re.S) for x in exts]
    decl.setdefault(m.group(1), (names, exts))

def parents(t):
    m = re.match(NAME + r'(?:\[\\(.*)\\\])?$', t, re.S)
    if not m or m.group(1) not in decl: return []
    names, exts = decl[m.group(1)]
    args = dict(zip(names, split(m.group(2) or '')))
    r = []
    for x in exts:
        head = re.match(NAME, x).group(0)
        r.append(head + re.sub(r'\b([A-Za-z][A-Za-z0-9_]*)\b', lambda q: args.get(q.group(1), q.group(1)), x[len(head):]))
    return r

def closure(t):
    seen, todo = [], [t]
    while todo:
        x = todo.pop()
        if x in seen: continue
        seen.append(x); todo += parents(x)
    for x in ('Object', 'Any'):
        if x not in seen: seen.append(x)
    return seen

for t in sys.argv[2:] or ['ZZ32', 'RR64']:
    c = closure(t)
    print('%s: %d types, itself among them: %s' % (t, len(c), ', '.join(re.sub(r'\s+', ' ', x) for x in c)))
