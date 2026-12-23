#!/usr/bin/env python3
"""The growth of explorations/coordinator/INDEX.md, day by day, with what brought each line and who wrote it.

  growth.py scan       read the transcripts into the cache (a minute of processor time; every other command needs it once)
  growth.py days       one row for each day since the index began, tab-separated: this is growth.tsv
  growth.py lines      one row for each added line: when, commit, path, kind, study, input or not, writers, brief
  growth.py periods    lines for each launch and for each study, by period, with the spread
  growth.py models     the same by the model of the coordinating session, run by run
  growth.py breaks     where the rate of lines for each launch changes, tested by shuffling the days
  growth.py routes     how the lines came: whose choice the file's place was, who wrote the line, and after what
  growth.py bursts     the studies with five lines or more: when, whose files, whose choice, how the lines came
  growth.py mix        by period, what the launches were for, and how many of each kind made a note
  growth.py briefs     by week, the share of briefs that name a note to write, an evidence folder, an INDEX line

Options: --until COMMIT ends the history there (default 83526ca76d, the tree that evidence/groups.md read);
FORTRESS_REPO, TRANSCRIPTS and GROWTH_CACHE override the paths below. A later reader who wants the days since then
gives --until HEAD after a new scan.

Terms. A LINE is an entry of INDEX, "- `PATH`: ...". A line is ADDED by a commit that has its path and whose parent
had not. A LAUNCH is a worker's transcript, of the Agent tool or a headless session, by its first message; an agent
inside a Workflow run is counted apart, as a stage. A STUDY is a folder that holds one study, or a file name without
its role and date (function study()). An INPUT is a line that evidence/groups.md, the reading of all 928 lines,
judges to be material of another note (its groups 1 to 9 and section 3; INPUT below). A CHECK is a review of a batch
record before its launch (its group 10). The two CATCH-UPS are the index's first commit and the 48 notes of 2026-09-21.
A commit belongs to the agent whose transcript shows its hash, or, failing that, its message, within the hour.
"""
import bisect, collections, json, math, os, pickle, random, re, subprocess, sys
from datetime import date, datetime, timedelta

REPO = os.environ.get('FORTRESS_REPO', '/home/user/fortress')
BACKUP = os.environ.get('TRANSCRIPTS', '/home/user/fortress-transcripts-blinded') + '/projects'
LIVE = '/root/.claude/projects'
CACHE = os.environ.get('GROWTH_CACHE', '/tmp/index-growth.pkl')
UNTIL = '83526ca76d'
if '--until' in sys.argv:
    k = sys.argv.index('--until'); UNTIL = sys.argv[k + 1]; del sys.argv[k:k + 2]
INDEX = 'explorations/coordinator/INDEX.md'
CATCHUP = ('cc1dd66a', '2c837b17')
# The coordinating sessions, and the refs that hold their transcripts (the current backup lacks 2026-11-07 to 12-06).
A, B = 'bdff267d-67dc-5bb9-b970-8c3dfaa634b6', 'fe616d40-a9c6-56d7-9da1-7168a172765d'
P = 'projects/-home-user-fortress/'
COORD = [(A, 'origin/transcripts', f'{P}{A}.jsonl.parts/'),
         (B, 'origin/transcripts-blinded', f'{P}{B}.until-2026-10-08T15-41.jsonl.parts/'),
         (B, 'origin/transcripts-blinded', f'{P}{B}.until-2026-11-07T23-09.jsonl.parts/'),
         (B, 'e7b6ece3f9', f'{P}{B}.jsonl.parts/'), (B, 'origin/transcripts-blinded', f'{P}{B}.jsonl.parts/')]

def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True, errors='replace').stdout
def ts(x): return datetime.fromisoformat(x.replace('Z', '+00:00')).timestamp()
def utc(x): return datetime.utcfromtimestamp(ts(x)).strftime('%Y-%m-%dT%H:%M:%SZ')
def name(m):
    """The record's name of a model: a tier and its version."""
    x = m.split('-'); return ' '.join([x[0].title(), '.'.join(v for v in x[1:] if len(v) < 3)])
def week(d): y = date.fromisoformat(d[:10]); return (y - timedelta(days=y.weekday())).isoformat()

# ---------------------------------------------------------------- what a line is

def kind(p):
    q = p.replace('explorations/', '', 1); b = q.split('/')[-1]
    if re.search(r'^coordinator/(CLIMB-BATCH|climb-batch|REPAIR-BATCH|repair-batch|batched-climb|batch-2-open|ladder-workflow|next-climb)', q) \
       or re.search(r'^reviews/(batch-|rung-conformance)', q) \
       or re.match(r'compile-ladder/(plan-|climb-batch|rung-)', q) and '/probes/' not in q: return 'batch'
    if re.match(r'(perf-probes|compiler-probes|cc64-stress|java-baseline|python-baseline|compile-ladder)/', q) or '/probes/' in q \
       or 'mie-probes' in q or re.search(r'-probes?(-|\.)|probe\.md', b): return 'probe'
    if re.match(r'(microgpt-walk|coordinator/tools/spec-html)/', q) or re.search(r'revival-page|revival-story|arrays-primer|/page/|timeline-2026|'
       r'checker-explained|batch-workflow-explained|strings-in-fortress|digest-2026|c4-parallelism\.md', q): return 'page'
    if re.match(r'coordinator/(postmortem|process-engineering|positions-audit|ledger-|curator-profile|baseline-interview|skill|overnight|experiment|'
       r'orientation|resort|sorting|row-splits|interrupt-arch|tools/|record|consolidation|usage-|iteration-cost|test-discipline|process-dec|protocol|'
       r'answer-form|resume-rule|fable-use|build-cache|coordinator-work|pages-inv|review-queue-learning|closing-docket|remote-container|checker-gate|pending-script)', q) \
       or re.search(r'^reviews/(skills-|fortress-repo|process-|model-comparison|workflow-redesign|coordinator-|self-check|register-|p102|astra-record|worker-|'
       r'fortress-pretraining|revival-|later-word|plan-review|review-queue|open-)', q): return 'process'
    if re.match(r'coordinator/([A-Z-]+\.md|review-queue|open-items|decision-docket|switchover-docket|array-discussion|map/)', q): return 'record'
    if re.search(r'design|ways|plan|roadmap|judgement|proposal|decision', q): return 'design'
    return 'review'

ROLE = (r'(-(ways|judgement|review|reviews|verdict|evidence|probes?|addendum|synthesis|archaeology|design|brief|draft|proposal|results|report|note|read|'
        r'fable|opus|coordinator|dispatch-way|proof-addendum|blind|b|\d+))+$')
SHELF = {'coordinator', 'reviews', 'process-engineering', 'perf-probes', 'compiler-probes', 'probes', 'compile-ladder', 'tools', 'conversations', 'run-c5', 'run-c4', 'map'}
def study(p):
    q = p.replace('explorations/', '', 1); c = q.split('/')
    m = re.search(r'(?:CLIMB-BATCH-|climb-batch-|reviews/batch-|compile-ladder/plan-)([0-9]+|N|n)', q)
    if m: return 'climb batch ' + m[1].upper()
    if q.startswith('coordinator/postmortem'): return c[1].replace('.md', '').replace('-record-keeping-REPORT', '-record-keeping')
    d = [x for x in c[:-1] if x not in SHELF]
    if d: return d[0]
    s = re.sub(r'\.(md|txt|js)$', '', c[-1])
    return re.sub(ROLE, '', re.sub(r'-?2026-\d\d-\d\d(-to-\d\d-\d\d)?', '', s))

# The lines that evidence/groups.md judges inputs of another note; 258 lines, its 304 less the 46 checks.
INPUT = [r'postmortem-2026-09-19/(?!REPORT)', r'postmortem-2026-09-29/(?!REPORT|characterization)', r'postmortem-2026-10-19-haiku/(?!REPORT)',
 r'postmortem-2026-10-28/(account|brief-additions|run|revival-page|ryu-)', r'postmortem-2026-11-09-numerals/(?!REPORT|design-snapshot)',
 r'postmortem-2026-11-24-record-regrowth/(?!REPORT|HIS-WORDS)', r'postmortem-2026-11-16-light-boot/README', r'postmortem-2026-09-27-record-keeping\.md',
 r'facts-slice-\d', r'record-test/(?!README\.md)', r'overnight-2026-12-02/', r'overnight-2026-12-04/PLAN', r'resort-pilot-prep', r'resort-rule-test',
 r'positions-audit/(scripts-report|scout-search|trial/|sort-)', r'numeral-fidelity', r'literals-one-picture', r'numerics-plan-(fable|coordinator)\.md',
 r'numerics-plan-coordinator/(evidence-A|measure-C)', r'numerics-plan-(fable|synthesis)/README', r'literal-default\.md',
 r'arrays-primer', r'arrays-reminder', r'array-discussion', r'arrays-page-review', r'perf-probes/array-sites/',
 r'batch-2-open-decisions', r'open-items-2026-09-26', r'open-asks-2026-10-16', r'closing-docket', r'switchover-docket', r'decision-docket',
 r'queue-triage-2026-11-23', r'held-audit', r'pre-launch-inventory', r'plan-map', r'plan-consolidation-2026-12-07/moves',
 r'workflow-redesign-2026-12-23/(README|0\d-)', r'design-batch10-', r'design-pricing', r'blind-brief/',
 r'conversion-overloading-ways', r'before-n-questions', r'option-2-soundness', r'plain-beside-generic-ways', r'comprises-type-level-ways',
 r'self-typed-bodies-ways', r'tuple-comparisons-ways', r'generator-size-ways', r'decisions-review/evidence', r'phase3-exit/decisions-evidence',
 r'foundations/(bound|tenets|prelude|rewrite)', r'integer-power-negative', r'integer-conversions-evidence', r'widen-evidence',
 r'jvm-name-collisions-2026-12-17/(?!RANKED|SETTLED)', r'perf-probes/nat/(REPORT|followup|java|runtime|zero|triage|size-probes|size-rung)',
 r'mie-probes/(dispatch-and|price-keep|scope-call|spec-sent)', r'prelude/(exclusion-trace|switch-over-distance|distance-triage)',
 r'plan-25/probes/NOTES', r'plan-(29|29b|30|31|32|33)/PROBES', r'probes/fixes-3[56]', r'climb-batch-3/(JUDGE|REPAIR)-review', r'revival-page-',
 r'record-landing-workflow|workflow-correction-|landing-skill-update|landing-rules-of-work',
 r'row-mentions-|row-citations/review|positive-rows|ledger-splits-followup|row-splits-|ledger-pass/follow-ups|ledger-pass-design|rows-by-reading',
 r'rule-sort|coordinator-skill-outline|coordinator-rewrite-plan|coordinator-writer-task|skill-drafts-2026|skill-rules-regrounded|skill-draft-|'
 r'skill-change-rule|baseline-interview/(?!README)', r'week-review-2026-12-18/w\d',
 r'skills-cold-read-|skills-review-fable|fortress-repo-outline|fortress-repo-rewrite-points',
 r'run-c5/fable(-brief|/check-brief)|report-file-refusal-brief|interrupt-archaeology/evidence|notation-collaboration/(CONTINUITY|QUESTIONS)|symbolic-operators/|ryu-letter']
def role(p):
    if re.search('|'.join(INPUT), p): return 'input'
    return 'check' if re.search(r'climb-batch-.*-review', p) else 'answer'

# ---------------------------------------------------------------- the transcripts

def text(c):
    if isinstance(c, str): return c
    if not isinstance(c, list): return ''
    return '\n'.join(x.get('text', '') if x.get('type') == 'text' else text(x.get('content')) if x.get('type') == 'tool_result' else ''
                     for x in c if isinstance(x, dict))
HASH = re.compile(r'\[(?:[\w./-]+|detached HEAD) (?:\(root-commit\) )?([0-9a-f]{7,40})\] ')
norm = lambda s: re.sub(r'[\W_]+', ' ', s).strip()
def around(c):
    """The parts of a command that can hold a commit's message, without punctuation: enough to find its first 70 letters."""
    return norm(c if len(c) < 5000 else c[:2000] + ' ... '.join(c[max(0, m.start() - 1500):m.start() + 800] for m in re.finditer('commit', c)))

def read(lines, r):
    seen = r['seen']
    for l in lines:
        if '"message"' not in l: continue
        # A long tool result is parsed only if it can hold a commit's hash or a brief that the worker opened.
        if len(l) > 3000 and r['brief'] and '"type":"assistant"' not in l and not HASH.search(l) and not any(w in l for w in r['want']): continue
        try: o = json.loads(l)
        except ValueError: continue
        u = o.get('uuid')
        if u in seen: continue
        if u: seen.add(u)
        t, m = o.get('timestamp'), o.get('message')
        if not t or not isinstance(m, dict): continue
        r['t0'] = min(r['t0'] or t, t); r['t1'] = max(r['t1'], t)
        c = m.get('content')
        if o.get('type') == 'assistant':
            if m.get('model') and m['model'] != '<synthetic>': r['models'].append((t, m['model'].split('claude-')[-1]))
            for b in c or []:
                if not isinstance(b, dict) or b.get('type') != 'tool_use': continue
                r['n'] += 1; i = b.get('input') or {}; n = b['name']
                if n in ('Agent', 'Task', 'Workflow'):
                    r['launch'].append((t, n, b['id'], (i.get('prompt') or '') + '\n' + json.dumps(i.get('args') or '') + (i.get('script') or '')))
                elif n == 'SendMessage': r['msgs'].append((t, str(i.get('to')), json.dumps(i, ensure_ascii=False)))
                elif n == 'Bash':
                    s = i.get('command', '')
                    if 'commit' in s: r['ccmd'].append((t, around(s)))
                    if 'check-index' in s: r['chk'].append(t)
                s = i.get('file_path') or i.get('command') or ''
                if r['n'] <= 12 and r['names'] and 'tmp/' in s and any(x in s for x in r['names']): r['want'].add(b['id'])
        elif o.get('type') == 'user':
            if isinstance(c, list) and any(isinstance(x, dict) and x.get('type') == 'tool_result' for x in c):
                for h in HASH.findall(text(c)): r['hashes'].append((t, h))
                for x in c:
                    if isinstance(x, dict) and x.get('tool_use_id') in r['want']: r['brief'] += '\n' + text(x.get('content'))[:60000]
            elif not r['brief'] and not o.get('isMeta'):
                r['brief'] = text(c)
                if len(r['brief']) < 3000:       # a short launch that points to a brief in a file
                    r['names'] = {os.path.basename(x) for x in re.findall(r'[\w./~-]*/?[\w.-]+\.(?:md|txt)', r['brief'])}

def scan():
    recs = {}
    def rec(i, k): return recs.setdefault(i, dict(kind=k, seen=set(), t0='', t1='', models=[], launch=[], msgs=[], ccmd=[], chk=[], hashes=[],
                                                  brief='', names=set(), want=set(), n=0, desc='', fork=False, call=''))
    for s, ref, folder in COORD:
        for p in git('ls-tree', '--name-only', ref, folder).split(): read(git('show', f'{ref}:{p}').splitlines(), rec(s, 'coordinator'))
    if os.path.exists(f'{LIVE}/-home-user-fortress/{B}.jsonl'): read(open(f'{LIVE}/-home-user-fortress/{B}.jsonl', errors='replace'), rec(B, 'coordinator'))
    files = collections.defaultdict(list)
    for p in git('ls-tree', '-r', '--name-only', 'origin/transcripts').split('\n'):
        if '/subagents/' in p and p.endswith('.jsonl'): files[os.path.basename(p)[:-6]].append('ref:' + p)
    for root in (BACKUP, LIVE):
        for d, _, fs in os.walk(root):
            for f in fs:
                if f.endswith('.jsonl') and '.parts' not in d and f != 'journal.jsonl' and f[:-6] not in (A, B): files[f[:-6]].append(os.path.join(d, f))
    for i, ps in files.items():
        disk = sorted((p for p in ps if not p.startswith('ref:')), key=os.path.getsize)
        p = disk[-1] if disk else ps[0]
        r = rec(i, 'stage' if '/workflows/' in p else 'worker' if '/subagents/' in p else 'headless')
        read(open(p, errors='replace') if disk else git('show', 'origin/transcripts:' + p[4:]).splitlines(), r)
        for q in ps:
            try: m = json.loads(git('show', 'origin/transcripts:' + q[4:-6] + '.meta.json') if q.startswith('ref:') else open(q[:-6] + '.meta.json').read())
            except (OSError, ValueError): continue
            r['desc'], r['fork'], r['call'] = m.get('description') or '', bool(m.get('isFork')), m.get('toolUseId') or ''
    for r in recs.values():
        for k in ('seen', 'want', 'names'): del r[k]
    pickle.dump(recs, open(CACHE, 'wb'))
    print(len(recs), 'transcripts', dict(collections.Counter(r['kind'] for r in recs.values())), file=sys.stderr)

# ---------------------------------------------------------------- the lines and their makers

class Data: pass
def load():
    if not os.path.exists(CACHE): sys.exit('run "growth.py scan" first')
    D = Data(); D.recs = R = pickle.load(open(CACHE, 'rb'))
    end = utc(git('log', '-1', '--format=%cI', UNTIL).strip()); D.end = end
    D.launch = sorted((r['t0'], i) for i, r in R.items() if r['kind'] in ('worker', 'headless') and '2026-09-15' <= r['t0'] <= end)
    D.stage = sorted(r['t0'] for r in R.values() if r['kind'] == 'stage' and '2026-09-15' <= r['t0'] <= end)
    hashes = collections.defaultdict(list); cmds = []
    for i, r in R.items():
        for t, h in r['hashes']: hashes[h[:7]].append((ts(t), i, h))
        for t, c in r['ccmd']: cmds.append((ts(t), i, c))
    cmds.sort(); T = [c[0] for c in cmds]
    subj = dict(l.split('\x01', 1) for l in git('log', '--format=%H\x01%s', UNTIL).splitlines())
    memo = {}
    def agent(h, t):
        if h not in memo:
            x = sorted((abs(a - ts(t)), i) for a, i, g in hashes.get(h[:7], []) if h.startswith(g) and abs(a - ts(t)) < 3600)
            if not x:
                k = norm(subj.get(h, ''))[:70]
                x = sorted((abs(ts(t) - a), i) for a, i, c in cmds[bisect.bisect(T, ts(t) - 1800):bisect.bisect(T, ts(t) + 120)] if k and k in c)
            memo[h] = x[0][1] if x else None
        return memo[h]
    born = {}; D.md = []; D.made = made = collections.defaultdict(lambda: collections.defaultdict(list))
    for rec in git('log', '--reverse', '--topo-order', '--no-merges', '-M', '--diff-filter=AR', '--name-status', '--format=\x01%H\x02%cI', UNTIL, '--', 'explorations').split('\x01')[1:]:
        head, *ls = rec.strip().split('\n'); h, t = head.split('\x02'); t = utc(t)
        for l in ls:
            f = l.split('\t')
            if len(f) > 1 and f[-1].endswith('.md'):
                born.setdefault(f[-1], (t, h)); D.md.append((t, f[0][0], f[-1]))
                if f[0][0] == 'A' and t >= '2026-09-15': made[agent(h, t)]['evidence' if '/evidence/' in f[-1] else 'note'].append(f[-1])
    D.lines = []; D.days = collections.defaultdict(collections.Counter)
    briefs = sorted((t, x) for i, r in R.items() if r['kind'] == 'coordinator' for t, n, _, x in r['launch'])
    told = collections.defaultdict(str)
    for r in R.values():
        for t, to, x in r['msgs']: told[to.replace('agent-', '')] += x
    for rec in git('log', '--reverse', '--topo-order', '--no-merges', '--unified=0', '-p', '--format=\x01%H\x02%cI\x03', UNTIL, '--', INDEX).split('\x01')[1:]:
        head, _, diff = rec.partition('\x03'); h, t = head.split('\x02'); t = utc(t); add, rem = {}, {}
        for l in diff.splitlines():
            m = re.match(r'^([+-])- `([^`]+)`', l)
            if m: (add if m[1] == '+' else rem)[m[2]] = l
        d = D.days[t[:10]]; d['commits'] += 1; d['rewritten'] += sum(p in rem for p in add); d['removed'] += sum(p not in add for p in rem)
        w = agent(h, t)
        for p in add:
            if p in rem: continue
            b = born.get(p); m = agent(b[1], b[0]) if b else None
            q = p.replace('explorations/', '', 1); c = q.split('/')
            keys = [q] + ([c[-1]] if len(c[-1]) > 14 and c[-1] not in ('REPORT.md', 'README.md') else ['/'.join(c[-2:])] if len(c) > 1 else [])
            hit = lambda x: any(k in x for k in keys)
            if m is None: place = 'unknown'
            elif R[m]['kind'] == 'coordinator':
                place = "coordinator's file, named in a brief" if any(hit(x) for a, x in briefs if a <= b[0] and ts(b[0]) - ts(a) < 3 * 86400) else "coordinator's file"
            else: place = "worker's file, named in its brief" if hit(R[m]['brief'] + told.get(m.replace('agent-', ''), '')) else "worker's file, not named"
            chk = w and any(0 <= ts(t) - ts(a) <= 5400 for a in R[w]['chk'])
            D.lines.append(dict(t=t, h=h, p=p, kind=kind(p), study=study(p), role=role(p), writer=w, maker=m, place=place, catchup=h[:8] in CATCHUP,
                when='with the note' if b and b[1] == h else 'later, after a run of check-index.sh' if chk else 'later'))
    D.coord = sorted((t, name(m)) for i in (A, B) for t, m in R[i]['models'] if t >= '2026-09-15' and (i == A) == (t < '2026-09-18'))
    return D
def who(D, i): return 'unknown' if i is None else 'coordinator' if D.recs[i]['kind'] == 'coordinator' else 'worker' if D.recs[i]['kind'] in ('worker', 'headless') else 'stage'

# ---------------------------------------------------------------- the tables

def days(D):
    src = git('show', f'{UNTIL}:explorations/coordinator/check-index.sh')
    exempt = [r'(^|/)[A-Za-z0-9_.-]+-(probes|pairs)/', '(^|/)(' + re.search(r"evidence_dirs='([^']+)'", src)[1] + ')/', '^explorations/(' + re.search(r"run_roots='([^']+)'", src)[1] + ')/']
    needs = lambda p: p != INDEX and not any(re.search(x, p) for x in exempt)
    last = {}
    for l in git('log', '--first-parent', '--format=%H %cI', UNTIL).splitlines():
        h, t = l.split(); last.setdefault(utc(t)[:10], h)
    rungs = collections.Counter(); land = collections.defaultdict(set)
    for l in git('show', f'{UNTIL}:explorations/coordinator/process-engineering/record-growth/rungs.csv').splitlines()[1:]:
        f = l.split(','); rungs[f[2][:10]] += 1; land[f[2][:10]].add(f[0])
    L = collections.defaultdict(list)
    for l in D.lines: L[l['t'][:10]].append(l)
    la = collections.Counter(t[:10] for t, _ in D.launch); st = collections.Counter(t[:10] for t in D.stage)
    mo = collections.defaultdict(collections.Counter)
    for t, m in D.coord: mo[t[:10]][m] += 1
    cols = ['date', 'coordinator', 'launches', 'stages', 'rungs', 'landings', 'lines', 'added', 'removed', 'rewritten'] + \
        ['k_' + k for k in ('batch', 'probe', 'review', 'design', 'process', 'page', 'record')] + ['w_coordinator', 'w_worker', 'w_unknown', 'answers', 'inputs', 'checks', 'studies_new', 'notes_without_line', 'md_exempt_added', 'note']
    print('\t'.join(cols)); d = date(2026, 9, 15); total = 0; seen = set(); lack = ''
    while d.isoformat() <= D.end[:10]:
        k = d.isoformat(); v = L[k]; total += len(v) - D.days[k]['removed']; c = collections.Counter(x['kind'] for x in v); w = collections.Counter(who(D, x['writer']) for x in v)
        ro = collections.Counter(x['role'] for x in v); new = {x['study'] for x in v} - seen; seen |= new
        if k in last:
            tree = git('ls-tree', '-r', '--name-only', last[k], '--', 'explorations').split('\n')
            keys = set(re.findall(r'^- `([^`]+)`', git('show', f'{last[k]}:{INDEX}'), re.M)); lack = sum(1 for p in tree if p.endswith('.md') and needs(p) and p not in keys)
        note = 'catch-up of older notes' if any(x['catchup'] for x in v) else 'no work' if not la[k] and not st[k] and not v and k not in last else ''
        row = [k, ', '.join(m for m, n in mo[k].most_common() if n >= 20), la[k], st[k], rungs[k], len(land[k]), total, len(v), D.days[k]['removed'], D.days[k]['rewritten']] + \
            [c[x] for x in ('batch', 'probe', 'review', 'design', 'process', 'page', 'record')] + [w['coordinator'], w['worker'] + w['stage'], w['unknown'], ro['answer'], ro['input'], ro['check'], len(new), lack,
             sum(1 for t, a, p in D.md if t[:10] == k and a == 'A' and not needs(p) and p != INDEX), note]
        print('\t'.join(map(str, row))); d += timedelta(days=1)

def lines(D):
    print('\t'.join(['time', 'commit', 'path', 'kind', 'study', 'role', 'line_by', 'file_by', 'file_model', 'place', 'when', 'coordinator']))
    T = [t for t, _ in D.coord]
    for l in D.lines:
        m = D.recs[l['maker']]['models'] if l['maker'] else []; j = bisect.bisect(T, l['t']) - 1
        print('\t'.join([l['t'][:16], l['h'][:10], l['p'], l['kind'], l['study'], l['role'], who(D, l['writer']), who(D, l['maker']),
              name(collections.Counter(x for _, x in m).most_common(1)[0][0]) if m and who(D, l['maker']) != 'coordinator' else '', l['place'], 'catch-up' if l['catchup'] else l['when'], D.coord[j][1] if j >= 0 else '']))

PERIODS = ['2026-09-16', '2026-09-26', '2026-10-10', '2026-10-26', '2026-11-16', '2026-12-02T02:23', '2026-12-24']
def periods(D):
    random.seed(1); g = collections.defaultdict(list)
    for l in D.lines:
        if not l['study'].startswith('climb batch'): g[l['study']].append(l)
    print('from\tto\tlaunches\tlines\tper 10\tanswers per 10\tinputs per 10\tinput share\tits 95 %\tstudies begun\tlines a study\tits 95 %\twith one line\tbatch lines\tlandings')
    lnd = [f.split(',')[0:3] for f in git('show', f'{UNTIL}:explorations/coordinator/process-engineering/record-growth/rungs.csv').splitlines()[1:]]
    for a, b in zip(PERIODS, PERIODS[1:]):
        n = sum(a <= t < b for t, _ in D.launch); v = [l for l in D.lines if a <= l['t'] < b and not l['catchup']]; c = collections.Counter(l['role'] for l in v)
        by = collections.defaultdict(list)
        for l in v: by[l['study']].append(l['role'] == 'input')
        by = list(by.values()); boot = []
        for _ in range(2000):
            s = [random.choice(by) for _ in by]; boot.append(sum(map(sum, s)) / sum(map(len, s)))
        boot.sort(); k = [len(x) for x in g.values() if a <= x[0]['t'] < b and not x[0]['catchup']]
        bk = sorted(sum(random.choice(k) for _ in k) / len(k) for _ in range(2000))
        print(a, b, n, len(v), f"{10*len(v)/n:.1f}", f"{10*c['answer']/n:.1f}", f"{10*c['input']/n:.1f}", f"{c['input']/len(v):.0%}", f'{boot[50]:.0%} to {boot[1950]:.0%}', len(k), f'{sum(k)/len(k):.2f}',
              f'{bk[50]:.2f} to {bk[1950]:.2f}', f'{sum(x == 1 for x in k)/len(k):.0%}', sum(l['study'].startswith('climb batch') for l in v), len({x[0] for x in lnd if a <= x[2].replace(' ', 'T') < b}), sep='\t')

def models(D):
    runs = []
    for t, m in D.coord:
        if runs and runs[-1][0] == m: runs[-1][2] = t; runs[-1][3] += 1
        else: runs.append([m, t, t, 1])
    runs = [r for r in runs if r[3] >= 20]; st = [r[1] for r in runs]; X = [collections.Counter() for _ in runs]; tot = collections.defaultdict(collections.Counter)
    at = lambda t: max(0, bisect.bisect(st, t) - 1)
    for t, _ in D.launch: X[at(t)]['launches'] += 1
    for l in D.lines:
        if not l['catchup']: X[at(l['t'])]['lines'] += 1; X[at(l['t'])][l['role']] += 1
    show = lambda c: f"{c['launches']}\t{c['lines']}\t{10*c['lines']/max(1, c['launches']):.1f}\t{c['input']}\t{c['input']/max(1, c['lines']):.0%}"
    print('model\tfrom\tto\tlaunches\tlines\tper 10\tinputs\tinput share')
    for r, c in zip(runs, X): print(r[0], r[1][:16], r[2][:16], show(c), sep='\t'); tot[r[0]].update(c)
    for m, c in tot.items(): print('all', m, '', show(c), sep='\t')

def breaks(D):
    """Splits the days in two where the deviance of a constant rate falls most, and asks how often shuffled days do as well."""
    random.seed(1); la = collections.Counter(t[:10] for t, _ in D.launch); f = lambda y, n: y * math.log(y / n) if y else 0
    def best(v):
        Y, N = sum(y for y, _ in v), sum(n for _, n in v); y = n = 0; top = (0, 0)
        for k, (a, b) in enumerate(v, 1):
            y += a; n += b
            if 5 <= k <= len(v) - 5: top = max(top, (2 * (f(y, n) + f(Y - y, N - n) - f(Y, N)), k))
        return top
    rate = lambda v: f'{10 * sum(y for y, _ in v) / sum(n for _, n in v):.1f}'
    for name, roles in (('all', ('answer', 'input', 'check')), ('answers', ('answer',)), ('inputs', ('input',))):
        c = collections.Counter(l['t'][:10] for l in D.lines if l['role'] in roles and not l['catchup'])
        ds = sorted(d for d in set(la) | set(c) if d >= '2026-09-16'); v = [(c[d], max(1, la[d])) for d in ds]
        Y, N = sum(y for y, _ in v), sum(n for _, n in v)
        print(f'{name}: {Y} lines on {len(ds)} days, {rate(v)} for 10 launches, variance {2 * (sum(f(y, n) for y, n in v) - f(Y, N)) / len(ds):.1f} times that of chance')
        todo = [(0, len(ds))]
        while todo:
            a, b = todo.pop(0)
            if b - a < 12: continue
            g, k = best(v[a:b]); hits = sum(best(random.sample(v[a:b], b - a))[0] >= g for _ in range(1000))
            print(f"  {ds[a]} to {ds[b-1]}: strongest break before {ds[a+k]}, {rate(v[a:a+k])} then {rate(v[a+k:b])}; as strong in {hits} of 1000 shuffles of the days")
            if hits < 50: todo += [(a, a + k), (a + k, b)]

def routes(D):
    v = [l for l in D.lines if not l['catchup']]
    for ro in ('input', 'answer', 'check'):
        x = [l for l in v if l['role'] == ro]
        for key, f in (('place of the file', lambda l: l['place']), ('line written by', lambda l: who(D, l['writer'])), ('line came', lambda l: l['when'])):
            print(ro, len(x), key, '; '.join(f'{k} {c} ({c/len(x):.0%})' for k, c in collections.Counter(map(f, x)).most_common()), sep='\t')

def bursts(D):
    g = collections.defaultdict(list); T = [t for t, _ in D.coord]
    for l in D.lines:
        if not l['catchup'] and not l['study'].startswith('climb batch'): g[l['study']].append(l)
    short = lambda c: ', '.join(f'{n} {k}' for k, n in c.most_common())
    print('study\tfrom\tto\tlines\tinputs\tcoordinator\tplace of the files\tlines written by\tlines came')
    for k, v in sorted(g.items(), key=lambda x: x[1][0]['t']):
        if len(v) >= 5: print(k, v[0]['t'][:10], v[-1]['t'][:10], len(v), sum(l['role'] == 'input' for l in v), short(collections.Counter(D.coord[bisect.bisect(T, l['t']) - 1][1] for l in v)),
              short(collections.Counter(l['place'] for l in v)), short(collections.Counter(who(D, l['writer']) for l in v)), short(collections.Counter(l['when'] for l in v)), sep='\t')

def purpose(r):
    d = r['desc'].lower()
    for k, x in (('skill', r'skill|cold read'), ('batch', r'batch|rung|land'), ('record', r'record|ledger|facts|index|positions|queue|plan\b|slice|consolid|row'), ('page', 'page|chart'),
                 ('research', r'probe|measure|scout|archaeolog|review|judg|design|ways|study|history|find|search|audit|check|survey|research|trace|why|what|evidence|read')):
        if re.search(x, d): return k
    return 'other'
def mix(D):
    print('from\tto\tpurpose\tlaunches\tshare\tmade a note\tmade evidence files only')
    for a, b in zip(PERIODS, PERIODS[1:]):
        c = collections.defaultdict(collections.Counter); n = 0
        for t, i in D.launch:
            if a <= t < b:
                r = D.recs[i]; k = 'headless' if r['kind'] == 'headless' else 'fork' if r['fork'] else purpose(r); m = D.made.get(i, {}); n += 1
                note = any(not re.search(r'/(climb-batch-[^/]+|run-[^/]+|astra|apl)/', p) for p in m.get('note', [])); c[k]['n'] += 1; c[k]['note'] += note; c[k]['ev'] += not note and bool(m.get('evidence'))
        for k, x in sorted(c.items(), key=lambda y: -y[1]['n']): print(a, b, k, x['n'], f"{x['n']/n:.0%}", f"{x['note']} ({x['note']/x['n']:.0%})", x['ev'], sep='\t')

def briefs(D):
    W = collections.defaultdict(collections.Counter)
    for t, i in D.launch:
        r = D.recs[i]
        if r['kind'] != 'worker' or r['fork']: continue
        b = r['brief']; c = W[week(t)]; c['n'] += 1; s = [x for x in re.split(r'(?<=[.;:\n])\s', b) if 'INDEX' in x]
        c['note'] += bool(re.search(r'(?i)\b(write|report|put|save|commit|file)[^.\n]{0,200}(explorations|coordinator|reviews|perf-probes|process-engineering|compile-ladder)/[^\s`]+\.md', b))
        c['evidence'] += bool(re.search(r'(?i)\b(write|report|put|save|commit|file|under|in)\b[^.\n]{0,200}[/`\s]evidence/', b))
        no = any(re.search(r'(?i)\b(no|not|never|leave|without)\b[^.]{0,40}INDEX|INDEX[^.]{0,60}\b(mine|not)\b', x) for x in s)
        c['no'] += no; c['line'] += not no and any(re.search(r'(?i)\b(add|give|its|with|one|the|and)\b[^.;]{0,60}(INDEX[^.;]{0,20}line|line[^.;]{0,60}INDEX)', x) for x in s)
    print('week\tbriefs\tname a note to write\tname an evidence folder\task for the INDEX line\tforbid it')
    for w, c in sorted(W.items()): print(w, c['n'], *(f"{c[k]} ({c[k]/c['n']:.0%})" for k in ('note', 'evidence', 'line', 'no')), sep='\t')

if __name__ == '__main__':
    cmds = dict(days=days, lines=lines, periods=periods, models=models, breaks=breaks, routes=routes, bursts=bursts, mix=mix, briefs=briefs)
    if len(sys.argv) != 2 or sys.argv[1] not in {**cmds, 'scan': 0}: sys.exit(__doc__)
    if sys.argv[1] == 'scan': scan()
    else: cmds[sys.argv[1]](load())
