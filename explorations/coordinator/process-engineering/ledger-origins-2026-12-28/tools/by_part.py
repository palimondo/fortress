#!/usr/bin/env python3
"""The ledger by the parts of Fortress and by whose the fault is: by_part.py [rows] > ../evidence/by-part.txt     (under a minute; no judging)

It joins the judges' verdicts (../judged/, by numbers.py) with the ledger's own cells on main. The text on it is ../evidence/by-part.md.

part          one for each row: where its fault lies. By the area in the row's class cell. A row whose cell names the interpreter, the checker, the code
              generator or the run time goes to the front end that both paths share, if the first source file that the judge names lies there and none
              lies in the cell's part. A row without an area goes to the first part that the judge
              names. A file name that two parts have decides nothing.
whose         the judge's verdict: a bug of ours, a bug of the team's, missing, or a wrong test, tool or text
both paths    ALIKE: the row says that the other path has the same gap, or fails at the same program too. APART: it says that the other path is right,
              or does something else. NOT SAID: it names one path alone. By patterns on the claim and the notes; then I read the claims of all 437 rows
              of the four parts that one path alone has, and SAME, OTHER and OPEN hold what the patterns got wrong. A second reader
              then found 40 rows whose text or judge's answer names the other path though they had come out as not said; they stand there too, with
              R-725, and R-1395 by a run of the compiled checker on its program (31 December). The front end and the one library
              serve both paths, so a row there that names no path is alike, one that names both is apart, and one that names one path is not said.
Open rows are all judged. Of the closed ones from R-310 on, 200 of 903 are, so what rests on them has Wilson's range at 95 %.
"""
import collections, math, os, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('WORK', '/tmp/ledger-by-part'); sys.dont_write_bytecode = True
sys.path[:0] = [here, here + '/view']
from base import *
rows, cur = {}, {}
for l in open(REPO + '/explorations/fortress-gap-ledger.md', encoding='utf-8'):
    if re.match(r'\| \d+ \|', l): c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]; cur[int(c[0])] = c
O = [n for n in opens if cur[n][2] not in ('FIXED', 'RETIRED', 'DUPLICATE')]; CL = sorted(sample)
PARTS = ['front end', 'interpreter', 'checker', 'code generator', 'run time', 'library', 'old library', 'specification', 'tests and tools']
CELL = dict(parser='front end', walk='interpreter', checker='checker', codegen='code generator', runtime='run time', library='library', prelude='old library', specification='specification', tests='tests and tools', tools='tests and tools')

def place(p):
    "The part to which a source file belongs."
    if p.startswith('Library/') or '/LibraryBuiltin/' in p: return 'old library' if re.search(r'/Compiler(Library|Builtin|Algebra)\.fs[si]$', p) else 'library'
    if p.startswith('Specification/'): return 'specification'
    if re.search(r'JUTest|/unit_tests/|/tests/|_tests/|/demos/', p) or 'com/sun/fortress/' not in p: return 'tests and tools'
    q = p.split('com/sun/fortress/')[1]
    if q.startswith('interpreter/'): return 'interpreter'
    if q.startswith(('scala_src/typechecker', 'scala_src/overloading', 'scala_src/types', 'scala_src/useful', 'compiler/typechecker')) or q in ('compiler/StaticChecker.java', 'compiler/ReturnTypeChecker.java', 'compiler/Types.java'): return 'checker'
    if q.startswith(('compiler/codegen', 'compiler/nativeInterface', 'compiler/optimization', 'compiler/asmbytecodeoptimizer')) or q in ('compiler/NamingCzar.java', 'compiler/OverloadSet.java', 'compiler/NativeTypes.java', 'compiler/FactsPublisher.java', 'compiler/TreeCheck.java', 'compiler/FortressClosure.java'): return 'code generator'
    if q.startswith(('runtimeSystem/', 'compiler/runtimeValues', 'nativeHelpers/', 'numerics/', 'unicode/')): return 'run time'
    if q.startswith(('ant_tasks', 'tools/', 'fib_tests', 'Shell.java')): return 'tests and tools'
    return 'front end'
FILES = [p for p in git('ls-files', 'ProjectFortress', 'Library', 'Specification').split('\n') if re.search(r'\.(java|scala|rats|fss|fsi|tex)$', p)]
base, stem = collections.defaultdict(set), collections.defaultdict(set)
for p in FILES:
    b = os.path.basename(p); base[b].add(place(p))
    if b.endswith(('.java', '.scala')): stem[b.rsplit('.', 1)[0]].add(place(p))
def named(n):
    "The parts of the source files that the judge names, in their order."
    t = f"{V[n].get('seen', '')} {V[n].get('because', '')}"; out = []
    for m in re.finditer(r'\b((?:[a-z]\w*/)*)([A-Za-z_]\w*\.(?:java|scala|rats|fss|fsi|tex))\b|\b([A-Z][A-Za-z]{4,})\.[a-z]\w+\b', t):
        c = ({'interpreter'} if 'interpreter/' in m.group(1) else base.get(m.group(2), ())) if m.group(2) else stem.get(m.group(3), ())
        if len(c) == 1 and not {'tests and tools', 'specification'} & set(c): out += c
    return out
BY_HAND = {1375: 'checker'}  # the judge names the fold of numerals, but the half that is open is the checker's tuple assignment (impls/Operators.scala)
ONE_PATH = ('interpreter', 'checker', 'code generator', 'run time'); moved, clash = [], []
def part(n):
    m = re.search(r'\((.+?)\)', cur[n][3] if n in cur else ''); a = CELL.get(m.group(1), 'tests and tools') if m else None; e = named(n)
    if n in BY_HAND: return BY_HAND[n]
    if a is None: return e[0] if e else 'tests and tools'
    if a in ONE_PATH and e and e[0] == 'front end' and a not in e: moved.append(n); return 'front end'
    if e and a not in e and a not in ('specification', 'tests and tools', 'front end'): clash.append((n, a, e[0]))
    return a
P = {n: part(n) for n in O + CL}; WH = ['ours', "team's", 'missing', 'wrong text']
def whose(n): k = verdict(V[n]); return 'wrong text' if k.startswith('aside') else 'missing' if k == 'missing' else 'ours' if k.endswith('ours') else "team's"
def table(X, title):
    print(f'\n{title}: {len(X)}\n' + f"{'':18}{'all':>6}" + ''.join(f'{w:>12}' for w in WH))
    for p in PARTS + ['all']:
        R = [n for n in X if p in (P[n], 'all')]; print(f'{p:18}{len(R):>6}' + ''.join(f'{sum(whose(n) == w for n in R):>12}' for w in WH))
def wilson(k, n, N, z=1.96):
    q = k / n; m = (q + z * z / 2 / n) / (1 + z * z / n); d = z * math.sqrt(q * (1 - q) / n + z * z / 4 / n / n) / (1 + z * z / n); return round(N * q), round(N * max(0, m - d)), round(N * (m + d))
table(O, 'Open rows'); table(CL, 'Closed rows, the 200 judged')
print('\nmoved to the front end by the judge\'s evidence', len([n for n in set(moved) if n in O]), sorted(n for n in set(moved) if n in O))
print('the judge names files of other parts only', len({c for c in clash if c[0] in O}), dict(collections.Counter((a, b) for n, a, b in set(clash) if n in O).most_common()))

# Do the two paths answer alike?
SAME = {24, 112, 122, 304, 320, 404, 406, 414, 466, 539, 725, 774, 779, 807, 868, 880, 892, 896, 904, 912, 913, 922, 931, 1077, 1228, 1237, 1246, 1290, 1291, 1356, 1367, 1393, 1418, 1465, 1486, 1510, 1558, 1568, 1571, 1572, 1649, 1705, 1743, 1756, 1763, 1806, 1809, 1814, 1815, 1822}
OTHER = {29, 237, 307, 339, 343, 369, 441, 524, 587, 705, 728, 841, 851, 853, 854, 984, 1000, 1008, 1027, 1159, 1233, 1245, 1273, 1283, 1287, 1318, 1389, 1395, 1437, 1438, 1443, 1449, 1462, 1480, 1498, 1505, 1507, 1569, 1579, 1622, 1624, 1666, 1670, 1693, 1698, 1736, 1737, 1751, 1757, 1840}
OPEN = {101, 164, 487, 833, 1087}
BOTH = re.compile(r"\b(both|either) paths?\b|\bneither path\b|walk (too|also|alike|as well|does the same|answers the same|dies too)|(under|on|and) walk,? too\b|also (under|on) walk|(compiled|compiled path) (too|as well|alike)\b|(also|too) on the compiled path|alike on both|walk and the compiled path (refuse|accept)", re.I)
VERB = r"(prints?|answers?|gives?|runs?|accepts?|refuses?|stops?|loads?|keeps?|takes?|reads?|finds?|picks?|chooses?|calls?|raises?|throws?|passes|returns?|dies|fails|converts?|binds?|checks?|does|has|is|writes?|tests?|dispatches|types?|compiles?|lets?|treats?|folds?|ran|gave|printed|orders)"
SEEN = {True: re.compile(r"\b(compiled path|compiled checker|compiled code|compiler|checker|code generator|compiled program|compiled)('s [a-z ]{3,30})?,? ((also|still|then|itself|rightly|correctly|alone) )?" + VERB + r"\b|\bcompiled[,:]|on the compiled path|compiled runs? ", re.I),
        False: re.compile(r"\b(walk|the interpreter)('s [a-z ]{3,30})?,? ((also|still|then|itself|rightly|correctly|alone) )?" + VERB + r"\b|\b(under|on|by) walk\b|walk'?s\b|walk is right", re.I)}
def alike(n):
    t = cur[n][1] + ' ; ' + cur[n][7]
    if P[n] in ('tests and tools', 'specification'): return 'no path'
    if P[n] == 'old library': return 'old library'
    if n in SAME: return 'ALIKE'
    if n in OTHER: return 'APART'
    if n in OPEN: return 'NOT SAID'
    if BOTH.search(t): return 'ALIKE'
    if P[n] in ONE_PATH: return 'APART' if SEEN[P[n] == 'interpreter'].search(t) else 'NOT SAID'
    w = re.search(r"\bwalk\b|the interpreter", cur[n][1], re.I); c = re.search(r"compiled|checker|code generator", cur[n][1], re.I)
    return 'APART' if w and c else 'ALIKE' if not w and not c or '(parser)' in cur[n][3] else 'NOT SAID'
A = {n: alike(n) for n in O}
silent = lambda n: cur[n][4].strip().lower().startswith('silent')
print('\nDo the two paths answer alike?', dict(collections.Counter(A.values()).most_common()))
for k in ('APART', 'ALIKE', 'NOT SAID'):
    R = [n for n in O if A[n] == k]; print(f'\n{k} {len(R)}; whose', dict(collections.Counter(map(whose, R)).most_common()), '\n   part', dict(collections.Counter(P[n] for n in R).most_common()),
          '\n   the specification has no word on it', sum(map(silent, R)), '; unsettled (CONTESTED)', sum(cur[n][2] == 'CONTESTED' for n in R))
D = [n for n in O if A[n] == 'APART']; side = lambda n: 'the interpreter' if P[n] == 'interpreter' else 'the compiled path' if P[n] in ONE_PATH else 'other'
print('\nWhere they answer apart, the side with the fault:'); [print('  ', s, len(R := [n for n in D if side(n) == s]), dict(collections.Counter(map(whose, R)).most_common()), 'specification silent', sum(map(silent, R)), 'unsettled', sum(cur[n][2] == 'CONTESTED' for n in R)) for s in ('the interpreter', 'the compiled path', 'other')]
X = [n for n in O if cur[n][2] == 'CONTESTED']; print('\nUnsettled what is right:', len(X), dict(collections.Counter(P[n] for n in X)), X)

# The interpreter's rows on its own checks at load. Once walk runs the compiled checker on its programs (P-12), that check decides these.
LOAD = re.compile(r"load check|at load\b|\bwalk loads\b|\bloads and\b|, loads\b|\bloads?, |overloading check|Meet Rule|No Duplicates|Return Type Rule|is not (checked|read) against|is not refused|walk accepts|walk does not check|overrides nothing|comprises check", re.I)
R = [n for n in O if P[n] == 'interpreter' and LOAD.search(cur[n][1])]; print("\nThe interpreter's rows on what it checks before a run, by the claim:", len(R), dict(collections.Counter(map(whose, R)).most_common()))
Q = [n for n in R if A[n] == 'APART']; print('   of these the compiled checker does it otherwise', len(Q), dict(collections.Counter(map(whose, Q)).most_common()))

# How much we built in each part: the lines that stand on main and not in the team's tree (75cca6683), without the generated parsers, the tests and src-one, the copy.
ours_l = collections.Counter(); 
for l in git('diff', '--numstat', '--no-renames', '75cca6683', 'main', '--', 'ProjectFortress/src/', 'ProjectFortress/LibraryBuiltin', 'Library', 'Specification').split('\n'):
    if l and not l.startswith('-'):
        a, d, p = l.split('\t')
        if re.search(r'\.(java|scala|rats|fss|fsi|tex)$', p) and not p.endswith(('parser/Fortress.java', 'TemplateParser.java', 'PreFortress.java')): ours_l[place(p)] += int(a)
print(f"\nOur bugs against what we built\n{'':18}{'our lines':>10}{'open':>6}{'closed, estimate':>24}{'in all per 1,000 of our lines':>32}")
for p in PARTS[:6]:
    o = sum(P[n] == p and whose(n) == 'ours' for n in O); k = sum(P[n] == p and whose(n) == 'ours' for n in CL); e, lo, hi = wilson(k, 200, 903)
    print(f'{p:18}{ours_l[p]:>10}{o:>6}{e:>10} ({lo} to {hi}){"":4}{(o + e) / ours_l[p] * 1000:>12.1f} ({(o + lo) / ours_l[p] * 1000:.1f} to {(o + hi) / ours_l[p] * 1000:.1f})')
if len(sys.argv) > 1:
    print('\nTHE ROWS')
    for p in PARTS:
        for w in WH: R = [n for n in sorted(O) if P[n] == p and whose(n) == w]; R and print(f'{p}, {w}, {len(R)}:', ' '.join(f'R-{n}' for n in R))
    print('The interpreter on what it checks before a run:', ' '.join(f'R-{n}' for n in sorted(n for n in O if P[n] == 'interpreter' and LOAD.search(cur[n][1]))))
    for k in ('APART', 'ALIKE', 'NOT SAID'): print(f'{k}:', ' '.join(f'R-{n}' for n in sorted(O) if A[n] == k))
