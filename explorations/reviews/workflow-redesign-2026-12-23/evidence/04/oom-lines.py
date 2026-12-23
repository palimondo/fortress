#!/usr/bin/env python3
"""Prints each program that the kernel killed for memory, as the agents of one run saw it in dmesg.

  oom-lines.py RUN-FOLDER      RUN-FOLDER holds agent-*.jsonl

One line for each process id: the first time an agent read it, the agent, the kernel's line.
"""
import glob, json, os, re, sys
rx = re.compile(r'(\[\s*\d+\.\d+\]|\[[A-Z][a-z]{2} [^\]]*\])?[^\n"\\]{0,60}Memory cgroup out of memory: Killed process (\d+) \((\w+)\)[^\n"\\]{0,140}')
seen = {}
for f in glob.glob(sys.argv[1] + '/agent-*.jsonl'):
    for l in open(f, errors='replace'):
        if 'Memory cgroup out of memory' not in l: continue
        d = json.loads(l); t = d.get('timestamp', '')
        c = d.get('message', {}).get('content')
        if not isinstance(c, list): continue
        for x in c:
            if x.get('type') != 'tool_result': continue
            y = x.get('content'); s = y if isinstance(y, str) else '\n'.join(z.get('text', '') for z in y or [])
            for m in rx.finditer(s):
                p = m.group(2)
                if p not in seen or t < seen[p][0]: seen[p] = (t, os.path.basename(f)[:-6], m.group(0).strip())
for p, (t, a, s) in sorted(seen.items(), key=lambda k: k[1]): print(t[:19] + 'Z', a, s)
print(len(seen), 'processes')
