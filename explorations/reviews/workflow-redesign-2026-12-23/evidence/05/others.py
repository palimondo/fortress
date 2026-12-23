# others.py > others.tsv: the coordinating session's workers outside the batch runs (its Agent-tool workers, and the
# agents of its other Workflow runs) that ran a heavy command: a build, a suite, a stage, a program or a JVM of their
# own: first answer, last line, number of calls with one, the first and the last of them, where it ran (Agent, or its run), label. They shared the machine with the batches.
import glob, json, os, re
from sources import BACKUP, LIVE, SESSION, T, iso, tsv
HEAVY = re.compile(r'\bant (?:-\S+ )*(?:compileAll|test\w+|clean)|/run\.sh |harness-one\.sh|junit\.sh|mg-run\.sh|mg-compiled\.sh|fortress (?:compile|run|walk|\S+\.fss)|\bjava -')
ours = {r[1] for r in tsv('launches.tsv')} | {r[3] for r in tsv('launches.tsv')}
seen = {}
for root in (BACKUP + '/projects', LIVE):
    for m in glob.glob(f'{root}/-home-user-fortress/{SESSION}/subagents/agent-*.meta.json') + glob.glob(f'{root}/-home-user-fortress/{SESSION}/subagents/workflows/*/agent-*.meta.json'):
        run = m.split('/workflows/')[1].split('/')[0] if '/workflows/' in m else 'Agent'
        if run in ours: continue
        a = os.path.basename(m)[:-10]; j = m[:-10] + '.jsonl'
        fs = [j] if os.path.exists(j) else sorted(glob.glob(j + '.parts/*'))
        size = sum(os.path.getsize(f) for f in fs)
        if fs and (a not in seen or size > seen[a][0]): seen[a] = (size, fs, run, json.load(open(m)).get('description') or '')
print('#first\tlast\theavy\tfirst_heavy\tlast_heavy\twhere\tlabel')
rows = []
for a, (size, fs, run, lab) in seen.items():
    first = last = None; hs = []
    for f in fs:
        for l in open(f, 'rb'):
            m = re.search(rb'"timestamp":"([^"]+)"', l)
            if not m: continue
            t = m.group(1).decode()[:19]
            if first is None and b'"type":"assistant"' in l: first = t
            last = max(last or '', t)
            if b'"tool_use"' in l and b'"Bash"' in l:
                for c in re.findall(rb'"command":"((?:[^"\\]|\\.)*)"', l):
                    x = c.decode('utf-8', 'replace')
                    x = re.sub(r'(?:grep|sed|cat|ls|git)\b[^;|&\\]*', '', x)
                    if HEAVY.search(x) and t not in hs: hs.append(t)
    if first and hs: rows.append((first, last, str(len(hs)), hs[0], hs[-1], run, lab))
for r in sorted(rows): print('\t'.join(r))
