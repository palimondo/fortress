# tables.py: writes rungs.tsv (one line a rung: times, launches, the landed commit and its lines, the patch's share, the
# first and last commit of the implementation or the library on its branch, the skeptic's code defects, and the minutes by
# kind of work), runs.tsv (one line a run) and prints the medians that REPORT.md quotes. Reads the digest of digest.py.
import collections, json, os, re, statistics as st
from common import *
import classify
KINDS = {'reading': ('skills', 'reading', 'setup'), 'apply': ('apply',), 'edits': ('edit',), 'builds': ('build',), 'own_tests': ('tests',),
         'checker_stages': ('stage',), 'big_runs': ('suite', 'suite7', 'oracle', 'gpt'), 'spec_pdf': ('spec',), 'report_record': ('report',), 'other': ('memory', 'other')}
CODE = ['ProjectFortress', 'Library', 'build.xml', 'bin', E + 'run-c4', E + 'apl', E + 'run-c5']
SRC = ['ProjectFortress/src', 'Library', 'ProjectFortress/LibraryBuiltin', 'ProjectFortress/astgen']
def slugs():
    out = {}
    for b in ('38', '39', '40', '41', '42'):
        t = open(f'{REPO}/{E}coordinator/CLIMB-BATCH-{b}.md').read(); t = t[:t.index('## 2. For the curator')]
        for s in re.split(r'\n(?=### )', t)[1:]:
            m = re.search(r'\*\*slug:\*\* `([^`]+)`', s)
            if m: out[(b, s.split('\n', 1)[0][4:].strip())] = m.group(1)
    for m in re.finditer(r'\| 1 \| (\w+) \| `([^`]+)`', open(f'{REPO}/{E}coordinator/CLIMB-BATCH-43.md').read()): out[('43', m.group(1))] = m.group(2)
    return out
def lines(diff):
    add, rem = collections.Counter(), collections.Counter()
    for l in diff.split('\n'):
        if l.startswith(('+++ ', '--- ')): continue
        if l[:1] in '+-' and l: (add if l[0] == '+' else rem)[re.sub(r'\s+', ' ', l[1:]).strip()] += 1
    for c in (add, rem): c.pop('', None)
    return add, rem
SL = slugs(); A = collections.defaultdict(list); K = {}; FX = {}
for d in digests():
    if d['label'].startswith(('rung:', 'skeptic:')):
        _, tool, model, _ = classify.analyse(d); k = (d['batch'], d['label'])
        K.setdefault(k, collections.Counter()).update(tool); K[k].update(model)
        K.setdefault(k + ('model',), collections.Counter())['m'] += sum(model.values())
        if d['fixes'] is not None: FX[k] = d['fixes']
    A[(d['batch'], d['label'])].append((T(d['first']), T(d['last'])))
rows = []
for (b, l), v in A.items():
    if not l.startswith('rung:'): continue
    k = l[5:]; v.sort(); s = A.get((b, 'skeptic:' + k), []); slug = SL[(re.match(r'\d+', b).group(0), k)]
    h = git('log', '--diff-filter=A', '--format=%h', '--', f'{E}compile-ladder/{slug}/REPORT.md').split()[-1]
    r = dict(batch=b, rung=k, patch=kind(b, k), worker=sum(e - a for a, e in v) / 60, launches=len(v), skeptic=sum(e - a for a, e in s) / 60, commit=h, files=0, src=0, test=0, spec=0)
    for x in git('show', '-M', '--numstat', '--format=', h, '--', *CODE, 'Specification').strip().split('\n'):
        x = x.split('\t')
        if len(x) < 3 or x[0] == '-': continue
        r['files'] += 1
        r['spec' if x[2].startswith('Specification') else 'test' if re.search(r'tests?/|JUTest', x[2]) else 'src'] += int(x[0]) + int(x[1])
    if (b, k) in PRE:
        la, lr = lines(git('show', '-M', '--format=', h, '--', *CODE, 'Specification')); pa, pr = collections.Counter(), collections.Counter()
        for p in PRE[(b, k)][1]:
            x, y = lines(open(os.path.join(REPO, p), errors='replace').read()); pa += x; pr += y
        c = sum((la & pa).values()) + sum((lr & pr).values())
        r.update(patch_of_landed=round(100 * c / (sum(la.values()) + sum(lr.values()))), landed_of_patch=round(100 * c / (sum(pa.values()) + sum(pr.values()))))
    ref = next((x for x in ('origin/wip/' + slug, 'wip/' + slug) if git('rev-parse', '--verify', '-q', x).strip()), None)
    if ref:
        cs = [int(t) for t in git('log', '--format=%ct', '-60', ref, '--', *SRC).split()]; cs = [t for t in cs if v[0][0] <= t <= v[-1][1]]
        rel = lambda t: sum(min(t, e) - a for a, e in v if t > a) / 60
        if cs: r.update(first_code=rel(min(cs)), last_code=rel(max(cs)))
    fx = FX.get((b, 'skeptic:' + k), [])
    r['code_defects'] = sum(1 for x in fx if x.get('kind') == 'defect' and any(re.search(r'/src/|Library/|LibraryBuiltin', p) for p in x.get('paths') or []))
    for role, name in (('rung:', 'w_'), ('skeptic:', 's_')):
        c = K.get((b, role + k), {})
        for g, cs in KINDS.items(): r[name + g] = sum(c.get(x, 0) for x in cs) / 60
        r[name + 'model'] = K.get((b, role + k, 'model'), {}).get('m', 0) / 60
    rows.append(r)
rows.sort(key=lambda r: (ORDER.index(r['batch']), r['rung']))
F = ['batch', 'rung', 'patch', 'worker', 'launches', 'skeptic', 'commit', 'files', 'src', 'test', 'spec', 'patch_of_landed', 'landed_of_patch', 'first_code', 'last_code', 'code_defects'] + [p + g for p in ('w_', 's_') for g in list(KINDS) + ['model']]
def cell(x): return '' if x is None else f'{x:.1f}' if isinstance(x, float) else str(x)
with open(os.path.join(HERE, 'rungs.tsv'), 'w') as o:
    o.write('#' + '\t'.join(F) + '\n')
    for r in rows: o.write('\t'.join(cell(r.get(f)) for f in F) + '\n')
# the runs
def cover(iv):
    tot, cur = 0, None
    for a, b in sorted(iv):
        if cur is None or a > cur[1]:
            if cur: tot += cur[1] - cur[0]
            cur = [a, b]
        else: cur[1] = max(cur[1], b)
    return (tot + (cur[1] - cur[0] if cur else 0)) / 60
with open(os.path.join(HERE, 'runs.tsv'), 'w') as o:
    o.write('#batch\trungs\tat_work\trung_stage\trung_stage_share\tgather\tgates_review_judges_repairs\tcommit\tagent_minutes_of_rungs\tat_once\tlongest_rung\tits_worker_and_skeptic\n')
    for b in ORDER:
        v = [(a, e, l) for (bb, l), x in A.items() if bb == b for a, e in x]
        front = [x for x in v if x[2].startswith(('rung:', 'skeptic:')) or x[2].startswith('judge:') and x[2][6:] not in ('gate', 'review')]
        back = [x for x in v if x not in front]; F_, tot = cover([x[:2] for x in front]), cover([x[:2] for x in v])
        s = sum(e - a for a, e, _ in front) / 60; L = max((r for r in rows if r['batch'] == b), key=lambda r: r['worker'] + r['skeptic'])
        part = lambda *n: cover([x[:2] for x in back if x[2].split(':')[0] in n])
        o.write('\t'.join(cell(x) for x in (b, sum(r['batch'] == b for r in rows), tot, F_, round(100 * F_ / tot), part('gather'), part('gate', 'gate2', 'review', 'judge', 'repair'), part('commit'), s, s / F_, L['rung'], L['worker'] + L['skeptic'])) + '\n')
# the medians
def show(n, L):
    m = lambda f: st.median([f(r) for r in L]); w = [r['worker'] for r in L]; s = [r['skeptic'] for r in L]
    print(f"{n:34s} n {len(L):2d}  worker {st.median(w):5.1f} ({min(w):.0f} to {max(w):.0f})  skeptic {st.median(s):5.1f} ({min(s):.0f} to {max(s):.0f})  both {m(lambda r: r['worker'] + r['skeptic']):5.1f}  lines {m(lambda r: r['src'] + r['test'] + r['spec']):4.0f}  rungs with a code defect {sum(r['code_defects'] > 0 for r in L)}, defects {sum(r['code_defects'] for r in L)}")
def mean(n, L):
    for role, p in (('worker', 'w_'), ('skeptic', 's_')):
        print(f"{n}, {role}, mean minutes: " + ', '.join(f"{g} {st.mean([r[p + g] for r in L]):.1f}" for g in KINDS))
no42d = [r for r in rows if r['batch'] != '42d']
for k in ('full', 'part', 'none'): show(k + ', without 42d', [r for r in no42d if r['patch'] == k])
for k in ('full', 'part', 'none'): show(k + ', all', [r for r in rows if r['patch'] == k])
for b in ORDER:
    for k in ('full', 'part', 'none'):
        L = [r for r in rows if r['batch'] == b and r['patch'] == k]
        if L: show(b + ', ' + k, L)
mean('full', [r for r in rows if r['patch'] == 'full']); mean('part, 41', [r for r in rows if r['patch'] == 'part' and r['batch'] == '41']); mean('none, without 42d', [r for r in no42d if r['patch'] == 'none'])
L = [r for r in no42d if r['patch'] == 'none' and r.get('last_code')]
print(f"none, without 42d: last commit of code at {st.median([r['last_code'] for r in L]):.0f}, after it {st.median([r['worker'] - r['last_code'] for r in L]):.0f} minutes (medians, {len(L)} rungs)")
