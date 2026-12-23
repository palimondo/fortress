"""gate-caches-commands.py <run folder> [width]: what each gate agent of a batch run did with step 7's folders.

Reads the transcripts of the agents whose role is a gate (the .meta.json's description starts with "gate") and prints, with
its UTC time, each Bash command that names suite-compiled, ladder-caches, pristine, onelib-jars or library.txt and does more
than read them, and each result line that holds "OK (14 tests)", "Time:" of that build, or the driver's start and end.
"""
import json, sys, glob, re, os
d, width = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 400
def text(c):
    if isinstance(c, str): return c
    return '\n'.join(x.get('text', '') if x.get('type') == 'text' else text(x.get('content', '')) for x in c if isinstance(x, dict)) if isinstance(c, list) else ''
for f in sorted(glob.glob(d + '/agent-*.jsonl'), key=os.path.getmtime):
    try: label = json.load(open(f[:-6] + '.meta.json')).get('description', '?')
    except OSError: continue
    if not label.startswith('gate'): continue
    print('##', label, os.path.basename(f)[6:14])
    for line in open(f, errors='replace'):
        try: o = json.loads(line)
        except ValueError: continue
        c = (o.get('message') or {}).get('content')
        if not isinstance(c, list): continue
        for x in c:
            if x.get('type') == 'tool_use' and x.get('name') == 'Bash':
                cmd = x['input'].get('command', '')
                if re.search(r'(rm|mv|cp|mkdir)\b[^\n]*(suite-compiled|ladder-caches|pristine|onelib-jars|LOG_DIR|gate-batch)|suite-compiled/run\.sh', cmd):
                    print('  ', o['timestamp'][5:19], '|', re.sub(r'\s+', ' ', cmd)[:width])
