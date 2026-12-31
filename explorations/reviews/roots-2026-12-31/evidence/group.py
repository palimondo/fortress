#!/usr/bin/env python3
"""The 617 open rows by the decision that they depart from: python3 -B group.py > groups.md   (under a minute; judges nothing)

Reads groups.txt (one group and one kind of cause for each row), harm.txt (where a wrong answer comes without an error), p12.txt (what becomes
of the interpreter's rows once walk runs the checker), refused.txt (what the checker refuses though walk runs it), runs.tsv, and, by ledger-origins-2026-12-28/tools/by_part.py, the part of Fortress and whose the fault is.
Refuses a row that is missing or stands twice. The rows are those that were open on 30 December 2026.
"""
import collections, contextlib, io, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.normpath(here + '/../../../..')
tools = root + '/explorations/coordinator/process-engineering/ledger-origins-2026-12-28/tools'
os.environ.setdefault('WORK', '/tmp/ledger-by-part'); os.makedirs(os.environ['WORK'], exist_ok=True); sys.dont_write_bytecode = True; sys.argv = sys.argv[:1]
g = {'__file__': tools + '/by_part.py', '__name__': 'by_part'}
with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(tools + '/by_part.py').read(), 'by_part.py', 'exec'), g)
O, P, cur, whose = g['O'], g['P'], g['cur'], g['whose']
def lines(f): return [l.split() for l in open(here + '/' + f) if l.strip() and l[0] != '#']
G = {}
for n, k, c in lines('groups.txt'): assert int(n) not in G, n; G[int(n)] = (k, c)
assert set(G) == set(O), (set(O) ^ set(G))
H = {}
for l in lines('harm.txt'):
    for n in l[1:]: assert int(n) not in H, n; H[int(n)] = l[0]
W = {int(l[0]): l[1][0] for l in lines('p12.txt')}
TITLE = collections.OrderedDict(l.rstrip('\n').split('\t') for l in open(here + '/titles.tsv') if l.strip())
assert set(TITLE) == {k for k, _ in G.values()}, set(TITLE) ^ {k for k, _ in G.values()}
CAUSE = dict(S='several places', P='built twice', F='one place, a form missing', L='one place, wrong', B='never built', X='text, tool or open question')
SIL = {'SILENT-COMPILED': 'compiled', 'SILENT-BOTH': 'on both paths', 'SILENT-WALK': 'under walk', 'SILENT-PRELUDE': 'on the old library'}
R = lambda ns: ', '.join(f'R-{n}' for n in sorted(ns)) or 'none'
cnt = lambda ns, f: collections.Counter(map(f, ns))
print('<!-- The 617 open rows of the gap ledger of 30 December 2026 in groups by the decision that each departs from, with the kind of cause, whose the fault is and which rows give a wrong answer without an error; then what becomes of the interpreter\'s rows once walk runs the compiled checker. Written by group.py beside this file from groups.txt, harm.txt, p12.txt and titles.tsv; the text on it is ../REPORT.md. -->\n')
print('# The open rows by the decision that they depart from\n')
print('## The kinds of cause\n')
parts = g['PARTS']; print('| | all | ' + ' | '.join(parts) + ' | ours | the team\'s |\n|---|' + '---|' * (len(parts) + 3))
for c, t in CAUSE.items():
    ns = [n for n in O if G[n][1] == c]; w = cnt(ns, whose); p = cnt(ns, lambda n: P[n])
    print(f'| {t} | {len(ns)} | ' + ' | '.join(str(p[q]) for q in parts) + f" | {w['ours']} | {w[chr(116)+'eam'+chr(39)+'s']} |")
p = cnt(O, lambda n: P[n]); w = cnt(O, whose); print(f'| all | {len(O)} | ' + ' | '.join(str(p[q]) for q in parts) + f" | {w['ours']} | {w[chr(116)+'eam'+chr(39)+'s']} |")
s = {k: [n for n in O if H.get(n) == k] for k in SIL}
print('\n**Wrong answers without an error**, by cause:', '; '.join(f'{t} {len(ns)} (' + ', '.join(f'{CAUSE[c]} {k}' for c, k in cnt(ns, lambda n: G[n][1]).most_common()) + ')' for k, t in SIL.items() for ns in [s[k]]) + '.')
print('\nCompiled and silent: ' + R(s['SILENT-COMPILED']) + '.\n\nSilent on both paths: ' + R(s['SILENT-BOTH']) + '.')
print('\n## The groups\n')
for k, t in TITLE.items():
    ns = [n for n in O if G[n][0] == k]; w = cnt(ns, whose); c = cnt(ns, lambda n: G[n][1])
    print(f'### {k}: {t}\n\n{len(ns)} rows: ' + ', '.join(f'{v} {x}' for x, v in w.most_common()) + '. ' + ', '.join(f'{CAUSE[x]} {v}' for x, v in c.most_common()) + '. By part: ' + ', '.join(f'{x} {v}' for x, v in cnt(ns, lambda n: P[n]).most_common()) + '.')
    for h, tt in SIL.items():
        q = [n for n in ns if H.get(n) == h]
        if q: print(f'- Wrong without an error, {tt}: {R(q)}')
    for x in parts:
        q = [n for n in ns if P[n] == x]
        if q: print(f'- {x}: {R(q)}')
    print()
print('## Once walk runs the checker\n')
WT = dict(R='the checker refuses the wrong program that walk lets through', A="walk's own check goes, which refuses a valid program or stops at one", T='only if walk also takes the static arguments, the conversions and the types that the checker wrote', C='open which is right; the checker answers another way than walk', N='stays')
for c, t in WT.items(): ns = [n for n in W if W[n] == c]; print(f'- **{len(ns)}**, {t}: {R(ns)}')
ref = {int(n) for l in lines('refused.txt') for n in l}; assert ref <= set(O), ref - set(O)
print(f'\n**The other direction.** In {len(ref)} rows the checker refuses or stops at a program that walk runs, and that is valid or that nobody has called wrong: ' + ', '.join(f'{x} {v}' for x, v in cnt(ref, lambda n: P[n]).most_common()) + '. By group: ' + ', '.join(f'{x} {v}' for x, v in cnt(ref, lambda n: G[n][0]).most_common()) + f'. The rows: {R(ref)}.')
meas = {int(l.split('\t')[0]) for l in open(here + '/runs.tsv') if l[0].isdigit()}
print(f'\nA program of the row compiled on 31 December, and run where it compiles: {len(meas & set(W))} of the {len(W)} (runs.tsv).')
