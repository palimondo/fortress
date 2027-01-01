#!/usr/bin/env python3
# Lists the open rows of the gap ledger that cite a file which climb batches 43 to 46 edited, for the planner of climb batch 47: these batches ran
# without the order to name each open row of their files that stays, and why (HELD.md, "Owed once the role files are mended"). Writes open-rows-43-46.md
# beside itself. The files come from the lens on the batches, the rows from the ledger of this checkout, and what the probes end from their records.
#
#   python3 open-rows.py            run it again after a landing: the rows that are closed by then fall out
import collections, glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(HERE + '/../../..'); CO = ROOT + '/explorations/coordinator/'
sys.path.insert(0, CO + 'tools'); import ledger as L
BATCHES = ('43', '44', '44b', '45', '46')
LAST_BEFORE = 1672       # the last row of the ledger at a45ec22ded, the base of climb batch 43
PROBES = {'takes': 'origin/probe/together-2', 'members': 'origin/probe/members', 'dispatch': 'origin/probe/together-2', 'together-2': 'origin/probe/together-2', 'test-tracks': 'origin/probe/test-tracks'}
IN_WORDS = {1634: 'takes', 1216: 'the type assumption on together-2'}        # together-2/record.md says these two end in a sentence below its tables
PART = {851: 'dispatch', 538: 'dispatch', 1212: 'dispatch', 446: 'dispatch', 818: 'together-2', 1723: 'together-2', 1724: 'dispatch and takes'}   # end in part, or change their text
TESTS = re.compile(r'(^|/)(tests|compiler_tests|one_library_tests|library_tests|other_compiler_tests|other_tests|static_tests|parser_tests|specData|SpecData|demos|test_library)/')

edited = collections.defaultdict(lambda: collections.defaultdict(set))       # file -> rung -> the methods that the lens names
for b in BATCHES:
    for u in json.load(open(CO + 'process-engineering/workbench/batches/lens/%s.json' % b))['units']:
        if u.get('landed') != 'landed': continue
        for f, m in u.get('files', {}).items():
            if not TESTS.search(f) and not f.startswith('explorations/'): edited[f][u['unit']] |= set(m[2])
ended = collections.defaultdict(list)
for p, at in PROBES.items():
    t = subprocess.run(['git', '-C', ROOT, 'show', '%s:explorations/perf-probes/%s/record.md' % (at, p)], capture_output=True, text=True, check=True).stdout
    sec = ''
    for l in t.split('\n'):
        if l.startswith('## '): sec = l
        if sec.startswith('## Rows that end') and re.match(r'\| *R-\d', l):
            cell = l.split('|')[1]
            for n in re.findall(r'R-(\d+)', cell):
                if p not in ended[int(n)]: ended[int(n)].append(p)
for n, p in IN_WORDS.items(): ended[n].append(p)
for n in PART: ended.pop(n, None)
plans = ''.join(open(CO + f, encoding='utf-8').read() for f in ('PLAN.md', 'review-queue.md'))

def named(m, f, line):           # the row names the method, in code: a word of prose, a short name and the file's own class say nothing
    m = re.split(r'[.(\[ ]', m.replace('opr ', ''))[-1] if not f.endswith('.tex') else ''
    return len(m) > 3 and not re.fullmatch(r'[A-Z]+\d*', m) and m != os.path.basename(f).split('.')[0] and any(re.search(r'(?<![\w-])%s(?![\w-])' % re.escape(m), q) for q in re.findall(r'`([^`]*)`', line))
rows = []
for line in open(ROOT + '/explorations/fortress-gap-ledger.md', encoding='utf-8'):
    if not L.ROW.match(line): continue
    c = [x.strip() for x in L.split_cells(line.rstrip('\n'))]; c = c[1:] if c and not c[0] else c
    n, claim, status, cls = int(c[0]), c[1], c[2], c[3]
    if status not in L.OPEN_DEFECT or cls.split(' (')[0] in L.ON_PURPOSE: continue
    hit = {}
    for f, rungs in edited.items():
        if L.cites(line, f):
            units = {u: [m for m in ms if named(m, f, line)] for u, ms in rungs.items()}
            hit[f] = units
    if hit: rows.append((n, claim, status, cls, hit))

def area(cls): m = re.search(r'\((\w+)\)', cls); return m.group(1) if m else 'none'
def short(f): return os.path.basename(f) if sum(os.path.basename(g) == os.path.basename(f) for g in edited) == 1 else '/'.join(f.split('/')[-2:])
def what(n):
    w = []
    if n in ended: w.append('ends with ' + ' and '.join(ended[n]))
    elif n in PART: w.append('in part with ' + PART[n])
    if re.search(r'\bR-%d\b' % n, plans): w.append('on PLAN or the queue')
    return w
left = [r for r in rows if r[0] not in ended]; old = [r for r in left if r[0] <= LAST_BEFORE]
near = [r for r in left if any(ms for h in r[4].values() for ms in h.values())]
out = ['<!-- The open rows of the gap ledger that cite a file which climb batches 43 to 46 edited, for the planner of climb batch 47: by area, with the rungs that had the file in hand, whether the row names a method that they changed, and whether a probe of 31 December ends it. Made by open-rows.py beside it, from the ledger and the lens on the batches. -->', '',
 '# Open rows in the files that climb batches 43 to 46 edited', '',
 'Until climb batch 42, each rung named the open rows of its files that stay, and why. The records of climb batches 43 to 46 did not ask for it, so nobody said it of these rows (`HELD.md`, "Owed once the role files are mended"). The planner goes through them for the next batch.', '',
 '- **%d open rows** hold a defect or a missing thing and cite a file that these batches edited. Tests and rows that are so on purpose are left out.' % len(rows),
 '- **%d of them end with the probes** of 31 December, by the probes\' records; they stand at the end. **%d are left.**' % (len(rows) - len(left), len(left)),
 '- Of these %d, **%d stood in the ledger before climb batch 43** (R-%d and below), so the rungs could have seen them. The other %d were opened since, most of them by these batches.' % (len(left), len(old), LAST_BEFORE, len(left) - len(old)),
 '- **%d name a method that a rung changed in that file.** That is the sharper sign, and there the rung stands in bold with the method. A file such as `CodeGen.java` was in hand for many rungs that came nowhere near the row.' % len(near),
 '- A row that cites no file, or only a test, is not here. So the list is not all that these rungs could have mended.', '',
 'A line: the row, what stands about it elsewhere, its claim; then each file with the rungs that edited it. `+` and a hash is a commit of ours beside the batches. Within an area, the rows with a changed method come first.', '']
def hands(us):
    near = {u: ms for u, ms in us.items() if ms}
    if near: return '**' + ', '.join('%s `%s`' % (u, '`, `'.join(sorted(ms))) for u, ms in sorted(near.items())) + '**'
    return ', '.join(sorted(us)) if len(us) < 4 else '%d rungs and commits' % len(us)
def lines(rs):
    for n, claim, status, cls, hit in rs:
        w = what(n); new = [] if n <= LAST_BEFORE else ['new since 43']
        out.append('- **R-%d**%s %s' % (n, ' (%s)' % '; '.join(new + w) if new + w else '', L.clip(claim, 230)))
        out.append('  - ' + '; '.join('`%s`: %s' % (short(f), hands(us)) for f, us in sorted(hit.items(), key=lambda x: short(x[0]))))
order = collections.Counter(area(r[3]) for r in left)
for a, k in order.most_common():
    out += ['## %s (%d)' % (a, k), '']
    rs = [r for r in left if area(r[3]) == a]
    lines(sorted(rs, key=lambda r: (not any(ms for h in r[4].values() for ms in h.values()), r[0]))); out.append('')
out += ['## End with the probes (%d)' % (len(rows) - len(left)), '', ', '.join('R-%d (%s)' % (r[0], ', '.join(ended[r[0]])) for r in rows if r[0] in ended), '']
open(HERE + '/open-rows-43-46.md', 'w', encoding='utf-8').write('\n'.join(out))
print(len(rows), 'rows;', len(left), 'left;', len(old), 'old;', len(near), 'name a changed method;', sum(len(x) for x in out), 'characters;', dict(order))
