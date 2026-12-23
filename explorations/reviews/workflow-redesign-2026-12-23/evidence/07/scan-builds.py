"""scan-builds.py <run folder> [width]: which agent of a batch run started which slow build, from the agents' transcripts.

Reads each agent-*.jsonl of a workflow run's folder (subagents/workflows/wf_...) and its .meta.json, which names the role.
For each agent it prints:
  - each Bash call that starts a slow build or stage (START), with its time (UTC) and the build's name, and with a width the
    first <width> characters of the command. A call that a refusal stopped, or that was started twice, is listed each time.
    Here-documents that write no script, commit messages and echoed text are left out: they name builds and start none.
  - each time of a FortressLibrary compile against the one library that a result of the agent shows, once a value: the sign
    that the one library was built, whatever command built it.
Last, a count of each build's starts by role.
"""
import json, sys, glob, re, os, collections
d, width = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0
START = [('compileAll', r'(?:^|[;&(\n]\s*|nice -n \d+ )ant (?:-\S+ )*compileAll'),
         ('library order', r'fortress["\']? compile \S*CompilerBuiltin\.fss|LibraryBuiltin/CompilerBuiltin\.fss[^\n]*(?:do|;)'),
         ('one library, by junit', r'junit(?:\.sh)?[^\n|]*OneLibraryComponents\.test'),
         ('ant testOneLibrary', r'ant testOneLibrary'), ('ant testQuick', r'ant testQuick'), ('ant testFast', r'ant testFast'),
         ('ant testSystem', r'ant testSystem'), ('step 7', r'suite-compiled/run\.sh +\S+ +\S+ +\S+ +\S+'),
         ('count stage', r'checker-count/run\.sh +\S+'), ('distance stage', r'distance/run\.sh +\S+'),
         ('byte oracle', r'oracle\.sh +/?\S+ +\S+ +\S+'), ('compiled microGPT', r'mg-compiled\.sh +\S+ +\S+'),
         ('walk microGPT', r'mg-run\.sh +\S+ +\S+'), ('demos', r'run-demos\.sh +\S+'), ('seed', r'seed-worktree\.sh +/\S+ +/\S+')]
READS = re.compile(r'\s*(?:cd \S+ *(?:&&|;) *)?(grep|cat|sed|head|tail|ls|jq|awk|echo|python3|git (?:log|show|diff|grep))\b')
FL = re.compile(r'Library/FortressLibrary\s+OK \(time = (\d+)ms\)|Library/FortressLibrary took ([\d.]+) sec')
def run_part(cmd):
    # the text that the shell runs: a here-document stays only where it writes a .sh file, and commit messages and echoes go
    cmd = re.sub(r"(?P<head>[^\n]*)<<-?\s*['\"]?(?P<tag>\w+)['\"]?(?P<rest>[^\n]*)\n(?P<body>.*?)\n(?P=tag)(?=\n|$)",
                 lambda m: m['head'] + m['rest'] + '\n' + (m['body'] if re.search(r'\.sh\b', m['head'] + m['rest']) else ''), cmd, flags=re.S)
    cmd = re.sub(r'''-m\s+("(?:[^"\\]|\\.)*"|'[^']*')''', '', cmd, flags=re.S)
    return re.sub(r'''\becho\s+("(?:[^"\\]|\\.)*"|'[^']*')''', '', cmd, flags=re.S)
total = collections.defaultdict(collections.Counter)
def text(c):
    if isinstance(c, str): return c
    return '\n'.join(x.get('text', '') if x.get('type') == 'text' else text(x.get('content', '')) for x in c if isinstance(x, dict)) if isinstance(c, list) else ''
for f in sorted(glob.glob(d + '/agent-*.jsonl'), key=os.path.getmtime):
    try: label = json.load(open(f[:-6] + '.meta.json')).get('description', '?')
    except OSError: label = '?'
    rows, fl = [], []
    for line in open(f, errors='replace'):
        try: o = json.loads(line)
        except ValueError: continue
        c = (o.get('message') or {}).get('content')
        if not isinstance(c, list): continue
        for x in c:
            if x.get('type') == 'tool_use' and x.get('name') == 'Bash':
                cmd = run_part(x['input'].get('command', ''))
                if READS.match(cmd) and 'nohup' not in cmd: continue
                for name, pat in START:
                    if re.search(pat, cmd):
                        rows.append((o['timestamp'][5:16], name, cmd)); total[name][label.split(':')[0]] += 1
            elif x.get('type') == 'tool_result':
                for a, b in FL.findall(text(x.get('content', ''))):
                    v = round(int(a) / 1000) if a else round(float(b))
                    if v not in [s for _, s in fl] and v > 5: fl.append((o['timestamp'][5:16], v))
    print('##', label, os.path.basename(f)[6:14])
    for t, n, cmd in rows: print('  ', t, n, ('| ' + re.sub(r'\s+', ' ', cmd)[:width]) if width else '')
    if fl: print('   FortressLibrary compiled:', ', '.join('%s %d s' % x for x in fl))
print('## starts by role')
for n, _ in START: print('  ', n, dict(total[n]))
