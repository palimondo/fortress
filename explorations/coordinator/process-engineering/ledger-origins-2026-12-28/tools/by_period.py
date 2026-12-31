#!/usr/bin/env python3
"""The ledger by the periods of our work, and what of it is debt: by_period.py > ../evidence/chains/by-period.txt     (about a minute; no judging)

It walks the ledger through main, commit by commit, and joins the walk with the judges' answers (../judged/, by numbers.py and tools/view/). The text on it
is ../evidence/chains/by-period.md. A period goes from one landing to the next, by what the curator's words then asked for (../evidence/the-big-picture.md).

What the words mean here, so that a script can decide them:
open          a row whose status is one of the three open ones and whose class is no limit of the design and nothing that is so on purpose
opened        its first commit on main as an open row. A row that came and went inside one landing is never open there, and is in no count
mended        it leaves the open rows with the status FIXED
our own hole  a bug of ours by the judge. Known: its rung's own worker or a check before the landing had filed it (view/klass.py, FOUND). Seen later: ESC there
set aside     a rung worked at the place and left the row with a reason (`kept`), counted in times; or, for the rows open at a cut, PLAN or the review
              queue names its number on that day. The script can't tell if a naming is a decision or only a list, nor if a reason was a good one
overlooked    a rung worked at the place, and nobody in that change dealt with the row (`missed`), counted in times
split         the message of the commit that filed the row says that it split another
debt          a row from before microGPT compiled (climb batch 41's landing) that waits for no decision and no design by the judge, and that does not
              go with the compiler's prelude. Its reason, off microGPT's path, ended with that landing and P-198
Open rows are all judged. Of the closed ones from R-310 on, 200 of 903 are, so what rests on them has Wilson's range at 95 %, within its period.
"""
import collections, csv, datetime, gzip, json, math, os, pickle, re, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); os.environ.setdefault('WORK', '/tmp/ledger-by-period'); sys.dont_write_bytecode = True
for s in ('orig', 'times'):
    if not os.path.exists(f"{os.environ['WORK']}/{s}.pkl"): os.makedirs(os.environ['WORK'], exist_ok=True); subprocess.run([sys.executable, f'{here}/view/{s}.py'], stdout=subprocess.DEVNULL, check=True)
sys.path.insert(0, here + '/view')
from klass import *
import flow
UNTIL = '2026-12-30T03:30:00Z'; LEDGER = flow.L; PLAN = 'explorations/coordinator/PLAN.md'; QUEUE = 'explorations/coordinator/review-queue.md'
when = lambda t: datetime.datetime.fromisoformat(t).astimezone(datetime.timezone.utc)
F, LATE, kind = set(FOUND), set(ESC), G['kind']; tally = lambda xs: dict(collections.Counter(xs).most_common())

# The periods. The six days between microGPT compiled and his order of 18 December had no batch.
land = {r['batch'].split()[1]: when(git('log', '-1', '--format=%cI', r['landing_commit'].split()[0]).strip())
        for r in csv.DictReader(open(REPO + '/explorations/coordinator/process-engineering/record-growth/landings.csv')) if re.match(r'batch \d', r['batch'])}
CUT = [('before climb batch 11', land['10']), ('A  setting aside allowed, 11 to 29', land['29']), ('B  the path first, 29b to 34b', land['34b']), ('C  clean up as we go, 35 to 38c', land['38c']),
       ('D  back to the path, 39 to 41', land['41']), ('E  no batch, 12 to 18 December', when('2026-12-18T05:21:07Z')), ('F  the consolidation, 42 to 42d', land['42d']), ('G  the consolidation, 43 to 46', land['46']), ('since', when('2027-01-01T00:00:00Z'))]
N = [n for n, _ in CUT]; start, A, B1, C1, D, E, FF, GG, since = N
period = lambda t: next(n for n, e in CUT if t <= e)

# The walk: which rows are open, commit by commit.
pipe = subprocess.Popen(['git', '-C', REPO, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
def blob(h, path=LEDGER):
    pipe.stdin.write(f'{h}:{path}\n'.encode()); pipe.stdin.flush(); s = pipe.stdout.readline().split(); b = pipe.stdout.read(int(s[2])); pipe.stdout.read(1); return b.decode()
def ledger(h):
    d = {}
    for l in blob(h).split('\n'):
        if re.match(r'\| \d+ \|', l):
            c = [x.strip() for x in re.split(r'(?<!\\)\|', l)[1:-1]]
            if len(c) >= 8: d[int(c[0])] = c
    return d
is_open = lambda c: c[2] in flow.OPEN and flow.defect(c)
last, open_now, seen, born, moves, at_cut, i = {}, set(), set(), {}, [], {}, 0
for l in git('log', '--first-parent', '--reverse', '--since=2026-09-09', '--until=' + UNTIL, '--format=%H %cI', 'main', '--', LEDGER).split('\n'):
    if not l: continue
    h, t = l.split(); t = when(t)
    while t > CUT[i][1]: at_cut[CUT[i][0]] = set(open_now); i += 1
    d = ledger(h); o = {n for n, c in d.items() if is_open(c)}
    for n in d:
        if n not in last and n not in born: born[n] = t
    for n in o - open_now: moves.append((t, n, 'opened' if n not in seen else 'opened again')); seen.add(n)
    for n in open_now - o: moves.append((t, n, 'mended' if n in d and d[n][2].startswith('FIXED') else 'closed otherwise'))
    last, open_now = d, o
at_cut[since] = open_now; P = {n: period(t) for n, t in born.items()}
rungs = collections.Counter(period(land[r['batch']]) for r in RUNGS)
print(f'1. ROWS THROUGH THE PERIODS (main until {UNTIL})')
for a, b in zip(N, N[1:]):
    m = [x for x in moves if period(x[0]) == b]; c = tally(k for _, _, k in m); f = [(t, n) for t, n, k in m if k == 'mended']; age = sorted((t - born[n]).total_seconds() / 86400 for t, n in f)
    x = f"; {rungs[b]} rungs, {c.get('mended', 0) / rungs[b]:.1f} mended a rung" if rungs[b] else ''
    print(f'{b}: open {len(at_cut[a])} -> {len(at_cut[b])}; {c}{x}')
    if f: print(f"      the mended ones were opened in {tally(P[n][:1] if P[n] != start else 'before' for _, n in f)}; median age {age[len(age) // 2]:.1f} days, over 30 days {sum(x > 30 for x in age)}")
print('of the rows that were open at a cut, still open at the later ones:')
for a in N[1:5]: print(f'      {a}: {len(at_cut[a])}; ' + ', '.join(f'{b[:1]} {len(at_cut[a] & at_cut[b])}' for b in N[N.index(a) + 1:-1]) + f', now {len(at_cut[a] & open_now)}')

print('\n2. OF WHAT SORT THE OPENED ROWS ARE: open today, and all by estimate (its range)')
def est(test, inn):
    o = sum(map(test, filter(inn, OPEN))); c = sum(map(inn, CLOSED)); s = [n for n in SAMPLE if inn(n)]; k = sum(map(test, s))
    if not s: return f'{o}'
    n, z = len(s), 1.96; p = k / n; q = 1 + z * z / n; m = (p + z * z / (2 * n)) / q; h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / q
    return f'{o}, {o + p * c:.0f} ({o + max(k, (m - h) * c):.0f} to {o + min(1, m + h) * c:.0f})'
SORTS = {'bugs of ours': ours, 'known at their landing': F.__contains__, 'seen later': LATE.__contains__, "bugs of the team's": theirs, 'missing': kind('missing'), 'tests, tools, texts': kind('aside')}
commit = {r['row']: r['filing'][:10] for r in map(json.loads, gzip.open(S + '/evidence/rows-evidence.jsonl.gz', 'rt'))}
subject = dict(l.split(' ', 1) for l in git('log', '--full-history', '--abbrev=10', '--format=%h %s', '--', LEDGER).split('\n') if ' ' in l)
split = lambda n: bool(re.search(r'\bsplit R-\d', subject.get(commit.get(n), '')))
WHO = {'worker': 'by the rungs', 'skeptic': 'by the rungs', 'gate': 'by the rungs', 'probe': 'by probes and reviews', 'review': 'by probes and reviews'}
for p in N[:-1]:
    inn = lambda n: P.get(n) == p; pop = [n for n in OPEN + CLOSED if inn(n)]
    print(f'{p}: {len(pop)} rows, {sum(map(inn, SAMPLE))} of the closed ones judged, by a split {sum(map(split, pop))}, found {tally(WHO.get(flow.finder(last[n]), "otherwise") for n in pop)}'); print('      ' + '; '.join(f'{k} {est(f, inn)}' for k, f in SORTS.items()))

print('\n3. OUR OWN HOLES, by the period in which the line was written: open today, and all by estimate')
wrote = {n: start if o[0] in ('early', '?') else period(land[o[0]]) for n, o in O.items()}
for p in N[:-1]:
    k, s = [n for n in F if wrote[n] == p], [n for n in LATE if wrote[n] == p]
    if k or s:
        r = f"; known ones for 100 rungs: {100 * sum(map(wt, k)) / rungs[p]:.0f}, of those open today {100 * sum(n in opens for n in k) / rungs[p]:.0f}" if rungs[p] else ''
        print(f'{p}: known at the landing {sum(n in opens for n in k)}, {sum(map(wt, k)):.0f}; seen later {sum(n in opens for n in s)}, {sum(map(wt, s)):.0f}{r}')
both = [n for n in O if P.get(n) in (E, FF, GG)]; print(f'bugs of ours opened in E to G: {len(both)} judged, of which written before microGPT compiled {sum(wrote[n] in N[:5] for n in both)}')

print("\n4. WORKED BESIDE AND LEFT, in times: open rows, and the closed ones by estimate. The rung's own section as the reason is found by words")
scope = re.compile(r'section|beyond|X3|own mechanism|another subject|outside|its brief|six steps|none of|not among|not this rung|not its|no row|not the emitter|triage class|as another|changes no behaviour|no behaviour|not touch', re.I)
left = collections.defaultdict(collections.Counter)
for n, x, _, i_, r in pickle.load(open(HERE + '/times.pkl', 'rb')):
    p = period(land[r[0]]) if r and r[0] in land else period(when(i_[1])); w = n in opens
    left[p][x['how'], w] += 1
    if x['how'] == 'kept' and scope.search(x['why']): left[p]['scope', w] += 1
for p in N[:-1]: print(f'{p}: ' + '; '.join(f'{t} {left[p][k, True]} + {4.515 * left[p][k, False]:.0f}' for t, k in (('set aside with a reason', 'kept'), ("the rung's section as the reason", 'scope'), ('overlooked', 'missed'))))

print('\n5. THE OPEN ROWS AND THE PLAN')
def ids(s):
    x = {int(n) for n in re.findall(r'R-(\d+)', s)}
    for m in re.finditer(r'\brows?\s+((?:\d+(?:\s*(?:,|and|or)\s*)*)+)', s): x |= {int(n) for n in re.findall(r'\d+', m[1])}
    return x
def text(path, t): h = git('rev-list', '-1', '--first-parent', f'--before={t:%Y-%m-%dT%H:%M:%SZ}', 'main', '--', path).strip(); return blob(h, path)
def parts(s, mark):
    out, k = {}, ''
    for l in s.split('\n'):
        if l.startswith(mark): k = l[len(mark):]
        out[k] = out.get(k, '') + l + '\n'
    return out
for p, e in CUT[:-1] + [('now', when(UNTIL))]:
    o = at_cut.get(p, open_now); a, q = ids(text(PLAN, e)), ids(text(QUEUE, e)); print(f'{p}: {len(o)} open; PLAN names {len(o & a)}, the review queue {len(o & q)}, neither {len(o - a - q)}')
content = parts(text(PLAN, when('2026-12-18T22:00:00Z')), '## ')["Climb batch 42's content"]; print("climb batch 42's content, as PLAN held it on 18 December, by its headings: open rows named, of them mended by the end of F, of G, open now")
for k, v in parts(content, '### ').items():
    x = ids(v) & at_cut[E]
    if x: print(f'      {k[:80]}: {len(x)}, {len(x - at_cut[FF])}, {len(x - at_cut[GG])}, {len(x & open_now)}')

print('\n6. DEBT')
prelude = lambda n: 'prelude' in last[n][3] or bool(re.search(r'(goes|dies|deleted|leaves|ends|gone|go) (with|at) the (switch-over|prelude)|until the switch-over|the switch-over (deletes|ends|removes)|the prelude goes', ' '.join(last[n])))
why = lambda n: "goes with the compiler's prelude" if prelude(n) else {'decision': 'waits for a decision', 'hard': 'waits for a design'}.get(V[n].get('open_because'), 'waits for nothing')
old = lambda n: born[n] <= land['41']
for w in ('waits for nothing', 'waits for a design', 'waits for a decision', "goes with the compiler's prelude"):
    x = [n for n in open_now if n in V and why(n) == w]; print(f'{w}: {len(x)}, filed before microGPT compiled {sum(map(old, x))}, after {sum(not old(n) for n in x)}')
plan, queue = text(PLAN, when(UNTIL)), text(QUEUE, when(UNTIL)); parked = ids(parts(plan, '## ')['Off the path, parked']); named = ids(plan) | ids(queue)
beside = collections.defaultdict(set)
for n, x, _, i_, r in pickle.load(open(HERE + '/times.pkl', 'rb')): beside[n].add(period(land[r[0]]) if r and r[0] in land else period(when(i_[1])))
for t, x in (('DEBT, from before', {n for n in open_now if n in V and why(n) == 'waits for nothing' and old(n)}), ('since then', {n for n in open_now if n in V and why(n) == 'waits for nothing' and not old(n)})):
    print(f'{t}: {len(x)}: {tally(verdict(V[n]) for n in x)}\n      on PLAN or in the queue {len(x & named)}, of them under "Off the path, parked" {len(x & parked)}; named nowhere {len(x - named)}: {tally(verdict(V[n]) for n in x - named)}'
          f'\n      a rung of 42 to 46 worked beside it and left it {sum(bool(beside[n] & {FF, GG}) for n in x)}; by area {tally(area(n) for n in x)}\n      ' + ', '.join(f'R-{n}' for n in sorted(x)))
print('not judged, since filed later:', sorted(open_now - set(V)))
