#!/usr/bin/env python3
"""What the growth of FACTS.md (or POSITIONS.md) between two commits is made of, by commit kind and by entry.

  growth.py dump BASE HEAD FACTS|POSITIONS DIR    write each version of the file on the first-parent line into DIR
  growth.py commits DIR                           one line for each commit: kind, change, births, growth, cuts, removals
  growth.py report DIR                            the tables: by kind, by age of entry, by section, by marker

A version is DIR/NNNN-commit.md with its time, subject and changed top folders in DIR/log.tsv.
The kind of a commit comes from its subject and its paths (KINDS below); "commits" prints it, so it can be checked by eye.
"""
import collections, datetime, os, re, statistics, subprocess, sys
ID = re.compile(r'^- (?:\*\*)?([FP]-\d+)\b')
KINDS = [
    ('a pass over the whole record: clarity or re-sort chunks', re.compile(r"clarity chunk|clarity calibration|calibration's three entries|re-sort's chunk|FACTS consolidated", re.I)),
    ('landing workflow', re.compile(r"record[- ]landing|landing in FACTS|contradiction check|^Record(:| after) climb batch \d+\w*'s( run \d+)? landing", re.I)),
    ('batch: gather, fold and gate commits', re.compile(r"^Climb batch \d+\w*(, run \d+)?('s|:).*(record|gather)|^Fold the review's corrections|^Record the gate's tables|^Close the rows", re.I)),
]

def git(*a):
    return subprocess.run(['git', *a], capture_output=True, check=True).stdout.decode()

def kind(subject, code):
    for k, rx in KINDS:
        if rx.search(subject):
            return k
    if code or subject.startswith('Decision D for C4'):      # that rung's code lies under explorations/
        return 'commits that change the code, most of them batch rungs'
    return "between landings: probes, reviews, the coordinator's filings"

def dump(base, head, name, out):
    os.makedirs(out, exist_ok=True)
    path = f'explorations/coordinator/{name}.md'
    cat = subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    rows = [f'{base}\t{git("log", "-1", "--format=%ct%x09%s", base).strip()}'] + \
           git('log', '--first-parent', '--reverse', '--format=%H%x09%ct%x09%s', f'{base}..{head}', '--', path).splitlines()
    done = [l.split('\t')[1] for l in open(f'{out}/log.tsv')] if os.path.exists(f'{out}/log.tsv') else []
    with open(f'{out}/log.tsv', 'a') as log:                    # a killed dump goes on where it stopped
        for i, r in enumerate(rows):
            if i < len(done):
                assert r.startswith(done[i]), (i, done[i]); continue
            h, t, s = r.split('\t', 2)
            cat.stdin.write(f'{h}:{path}\n'.encode()); cat.stdin.flush()
            n = int(cat.stdout.readline().split()[2]); data = cat.stdout.read(n); cat.stdout.read(1)
            open(f'{out}/{i:04d}.md', 'wb').write(data)
            files = git('diff-tree', '--no-commit-id', '--name-only', '-r', '-m', '--first-parent', h).split('\n')
            code = any(re.match(r'(ProjectFortress|Library|Specification)/', f) for f in files)
            ts = datetime.datetime.fromtimestamp(int(t), datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')
            log.write(f'{i:04d}\t{h[:10]}\t{ts}\t{int(code)}\t{s}\n'); log.flush()

def entries(text):
    out, sec = {}, ''
    for line in text.split('\n'):
        if line.startswith('#'):
            sec = line.strip('# ')
        m = ID.match(line)
        if m:
            out[m.group(1)] = (line, sec)
    return out

def steps(out):
    prev = None
    for l in open(f'{out}/log.tsv'):
        i, h, ts, code, s = l.rstrip('\n').split('\t', 4)
        e = entries(open(f'{out}/{i}.md').read())
        if prev is not None:
            yield h, ts, kind(s, code == '1'), s, prev, e
        prev = e

def commits(out):
    for h, ts, k, s, a, b in steps(out):
        new = sum(len(b[x][0]) for x in b if x not in a); nn = sum(x not in a for x in b)
        up = sum(max(0, len(b[x][0]) - len(a[x][0])) for x in b if x in a)
        dn = sum(min(0, len(b[x][0]) - len(a[x][0])) for x in b if x in a)
        rm = -sum(len(a[x][0]) for x in a if x not in b)
        print(f'{h}\t{ts}\t{new+up+dn+rm:+d}\tnew {nn} {new:+d}\tgrown {up:+d}\tcut {dn:+d}\tremoved {rm:+d}\t{k}\t{s[:110]}')

MARK = [('a date, a batch, a rung or a commit hash', re.compile(r'20\d\d-\d\d-\d\d|climb batch|\brungs?\b|`?\b[0-9a-f]{9,10}\b')),
        ('names a gap-ledger row', re.compile(r'\bR-\d+')), ('points to another entry', re.compile(r'\b[FP]-\d+')),
        ('names a file with a line', re.compile(r'\.(?:java|scala|fss|fsi|tex|rats|py|sh)`?:\d')),
        ('a measured number with a unit', re.compile(r'\d\s?(?:ms|s\b|ns|µs|%|MB|KB|bytes|seconds|minutes|M\b)')),
        ('names tests', re.compile(r'\b(?:XXX\w+|tests?/|compiler_tests|\w+\.test\b)|[Tt]ests? `')),
        ('names its report', re.compile(r'REPORT\.md|explorations/|\.md`? (?:section|§)|"[^"]+"\)'))]

def report(out):
    by, births = collections.defaultdict(lambda: [0]*7), {}
    first = last = None
    path = collections.defaultdict(int)
    for h, ts, k, s, a, b in steps(out):
        first = first or a; last = b
        r = by[k]; r[0] += 1
        for x in b:
            if x not in a:
                r[1] += 1; r[2] += len(b[x][0]); births.setdefault(x, (len(b[x][0]), k, ts))
            elif len(b[x][0]) != len(a[x][0]):
                d = len(b[x][0]) - len(a[x][0]); r[4 if d > 0 else 5] += d; r[3] += 1
        r[6] -= sum(len(a[x][0]) for x in a if x not in b)
    size = lambda e: sum(len(v[0]) for v in e.values())
    med = lambda e: int(statistics.median(len(v[0]) for v in e.values()))
    print(f'start {size(first)} characters in {len(first)} entries, median {med(first)}, over 600 {sum(len(v[0])>600 for v in first.values())}, over 2000 {sum(len(v[0])>2000 for v in first.values())}')
    print(f'end   {size(last)} characters in {len(last)} entries, median {med(last)}, over 600 {sum(len(v[0])>600 for v in last.values())}, over 2000 {sum(len(v[0])>2000 for v in last.values())}')
    tot = size(last) - size(first)
    print(f'net {tot:+d}\n\nkind\tcommits\tnew entries\tcharacters at birth\tentries changed\tgrown\tcut\tremoved\tnet\tshare')
    for k, r in sorted(by.items(), key=lambda kv: -(kv[1][2]+kv[1][4]+kv[1][5]+kv[1][6])):
        n = r[2]+r[4]+r[5]+r[6]; print(k, r[0], r[1], r[2], r[3], r[4], r[5], r[6], n, f'{100*n/tot:.0f}%', sep='\t')
    old = [x for x in last if x in first]; new = [x for x in last if x not in first]; gone = [x for x in first if x not in last]
    g = sum(len(last[x][0]) - len(first[x][0]) for x in old)
    b = sum(births[x][0] for x in new); c = size({x: last[x] for x in new})
    print(f'\nnew entries that stand: {len(new)}, {b} characters at birth, {c} now ({c-b:+d} after birth); median at birth {int(statistics.median(births[x][0] for x in new))}, now {int(statistics.median(len(last[x][0]) for x in new))}')
    print(f'entries of the start that stand: {len(old)}, {g:+d}; {sum(len(last[x][0])>len(first[x][0]) for x in old)} longer, {sum(len(last[x][0])<len(first[x][0]) for x in old)} shorter, {sum(last[x][0]==first[x][0] for x in old)} unchanged; gone {len(gone)}, {-size({x:first[x] for x in gone})}')
    print('\nsection\tentries start\tentries now\tcharacters start\tnow\tchange')
    secs = collections.defaultdict(lambda: [0]*4)
    for e, o in ((first, 0), (last, 1)):
        for l, s in e.values():
            secs[s][o] += 1; secs[s][2+o] += len(l)
    for s, v in sorted(secs.items(), key=lambda kv: kv[1][2]-kv[1][3]):
        print(s[:90], *v, v[3]-v[2], sep='\t')
    print('\nsentences by marker (one sentence can hold several)\tstart\tnow\tchange')
    cut = lambda e: [x for l, _ in e.values() for x in re.split(r'(?<=[.;:])\s+', l)]
    A, B = cut(first), cut(last)
    for n, rx in MARK:
        p, q = sum(len(x) for x in A if rx.search(x)), sum(len(x) for x in B if rx.search(x))
        print(n, p, q, f'{q-p:+d}', sep='\t')
    none = lambda S: sum(len(x) for x in S if not any(rx.search(x) for _, rx in MARK))
    print('none of these', none(A), none(B), f'{none(B)-none(A):+d}', sep='\t')
    op = lambda e: sum(len(m.group(0)) for l, _ in e.values() for m in [re.search(r'\*\*.*?\*\*', l)] if m)
    print('openings, the bold titles', op(first), op(last), f'{op(last)-op(first):+d}', sep='\t')
    print('\nthe 25 entries that grew most since the start (or since birth)')
    for d, x in sorted(((len(last[x][0]) - (len(first[x][0]) if x in first else births[x][0]), x) for x in last), reverse=True)[:25]:
        print(x, d, len(last[x][0]), last[x][0][:120], sep='\t')
    print('\nfile-and-line citations: entries that hold one, and the change in their number by kind of commit')
    fl = re.compile(r'\.(?:java|scala|fss|fsi|tex|rats|py|sh)`?:\d')
    print('entries', sum(bool(fl.search(l)) for l, _ in first.values()), sum(bool(fl.search(l)) for l, _ in last.values()), sep='\t')
    cc = collections.defaultdict(int)
    for h, ts, k, s, a, b in steps(out):
        cc[k] += sum(len(fl.findall(l)) for l, _ in b.values()) - sum(len(fl.findall(l)) for l, _ in a.values())
    for k, v in cc.items(): print(k, f'{v:+d}', sep='\t')
    print('\nnew entries by the kind that made them')
    c = collections.defaultdict(list)
    for x in new: c[births[x][1]].append(births[x][0])
    for k, v in c.items(): print(k, len(v), sum(v), int(statistics.median(v)), sep='\t')

if __name__ == '__main__':
    if len(sys.argv) < 3: sys.exit(__doc__)
    {'dump': dump, 'commits': commits, 'report': report}[sys.argv[1]](*sys.argv[2:])
