# sources.py: where the scripts of this folder read, and the small readers that they share.
# The transcripts are in the worktree of the branch transcripts-blinded (default
# /home/user/fortress-transcripts-blinded, else $TRANSCRIPTS) and, for the running session,
# under ~/.claude/projects. The coordinating session's own transcript was cut three times; its
# earlier parts are read from that branch's history (main_transcripts below).
import glob, json, os, re, subprocess
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = subprocess.run(['git', '-C', HERE, 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip()
BACKUP = os.environ.get('TRANSCRIPTS', '/home/user/fortress-transcripts-blinded')
LIVE = os.path.expanduser('~/.claude/projects')
SESSION = 'fe616d40-a9c6-56d7-9da1-7168a172765d'
MAIN = f'projects/-home-user-fortress/{SESSION}.jsonl'
# the commits of the backup branch just before the session's transcript was cut and begun again
CUTS = ['a8decfa559', '5fea714b24', '7659fc632d']

def T(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00')).replace(tzinfo=timezone.utc).timestamp()

def iso(t):
    return datetime.fromtimestamp(t, timezone.utc).strftime('%Y-%m-%dT%H:%M:%S')

def main_transcripts():
    """every line of the coordinating session's transcript, as bytes, oldest first (lines can repeat)"""
    for c in CUTS:
        parts = subprocess.run(['git', '-C', BACKUP, 'ls-tree', '--name-only', c + '^', MAIN + '.parts/'],
                               capture_output=True, text=True).stdout.split()
        for f in sorted(parts):
            p = subprocess.Popen(['git', '-C', BACKUP, 'show', f'{c}^:{f}'], stdout=subprocess.PIPE)
            yield from p.stdout
            p.wait()
    for f in sorted(glob.glob(f'{BACKUP}/{MAIN}.parts/*')) + glob.glob(f'{BACKUP}/{MAIN}'):
        yield from open(f, 'rb')
    f = f'{LIVE}/-home-user-fortress/{SESSION}.jsonl'
    if os.path.exists(f):
        yield from open(f, 'rb')

def run_agents(run):
    """{agent id: (label, [transcript files])} of a Workflow run, the fuller copy of backup and live"""
    out = {}
    for root in (BACKUP + '/projects', LIVE):
        for d in glob.glob(f'{root}/*/*/subagents/workflows/{run}'):
            for m in glob.glob(d + '/agent-*.meta.json'):
                a = os.path.basename(m)[:-10]
                j = m[:-10] + '.jsonl'
                files = [j] if os.path.exists(j) else sorted(glob.glob(j + '.parts/*'))
                if not files:
                    continue
                size = sum(os.path.getsize(f) for f in files)
                if a not in out or size > out[a][2]:
                    out[a] = (json.load(open(m)).get('description') or '', files, size)
    return {a: v[:2] for a, v in out.items()}

def calls(files):
    """each tool call of an agent: [start, end or None, tool, input, result text], times as ISO strings"""
    use, order = {}, []
    for f in files:
        for l in open(f, encoding='utf-8', errors='replace'):
            try:
                d = json.loads(l)
            except Exception:
                continue
            c = (d.get('message') or {}).get('content')
            if not isinstance(c, list):
                continue
            for b in c:
                if b.get('type') == 'tool_use' and b['id'] not in use:
                    use[b['id']] = [d['timestamp'], None, b['name'], b['input'], '']
                    order.append(b['id'])
                elif b.get('type') == 'tool_result' and b.get('tool_use_id') in use:
                    x = b.get('content')
                    if isinstance(x, list):
                        x = ' '.join(y.get('text', '') for y in x if isinstance(y, dict))
                    u = use[b['tool_use_id']]
                    if u[1] is None:
                        u[1], u[4] = d['timestamp'], str(x or '')
    return [use[i] for i in order]

def tsv(name):
    rows = []
    for l in open(os.path.join(HERE, name)):
        if l.startswith('#') or not l.strip():
            continue
        rows.append(l.rstrip('\n').split('\t'))
    return rows
