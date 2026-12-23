#!/usr/bin/env python3
"""Prints the messages of one transcript between two UTC times, one a paragraph, with their times.

  messages.py FILE FROM TO [REGEX] [user|assistant|result] [LENGTH]

FILE is a session's or an agent's .jsonl. FROM and TO are prefixes of a UTC time, as 2026-12-21T01:00.
`user` prints the typed and injected user messages, `assistant` the text and the commands of the answers,
`result` the output of the tools. LENGTH is the number of characters printed of each (default 900).
Session B's live file is /root/.claude/projects/-home-user-fortress/fe616d40-a9c6-56d7-9da1-7168a172765d.jsonl;
its older parts are in the branch transcripts-blinded, folders *.jsonl.parts/ (evidence/01/transcript.py reads them).
The agents of a batch are in fe616d40-a9c6-56d7-9da1-7168a172765d/subagents/workflows/<run>/agent-*.jsonl beside it.
"""
import json, re, sys
f, a, b = sys.argv[1:4]
rx = re.compile(sys.argv[4], re.I) if len(sys.argv) > 4 else None
who = sys.argv[5] if len(sys.argv) > 5 else 'user'
n = int(sys.argv[6]) if len(sys.argv) > 6 else 900
def text(c):
    if isinstance(c, str): return '' if who == 'result' else c
    out = []
    for x in c or []:
        if who == 'result':
            if x.get('type') == 'tool_result':
                y = x.get('content')
                out.append(y if isinstance(y, str) else ' '.join(z.get('text', '') for z in y or []))
        elif x.get('type') == 'text': out.append(x['text'])
        elif x.get('type') == 'tool_use' and who == 'assistant': out.append('[%s] %s' % (x.get('name'), json.dumps(x.get('input'))))
    return ' '.join(out)
for l in open(f, errors='replace'):
    try: d = json.loads(l)
    except ValueError: continue
    t = d.get('timestamp', '')
    if not (a <= t and t[:len(b)] <= b) or d.get('type') != ('assistant' if who == 'assistant' else 'user'): continue
    s = text(d.get('message', {}).get('content')).strip()
    if not s: continue
    m = rx.search(s) if rx else None
    if rx and not m: continue
    at = max(0, m.start() - n // 3) if m and len(s) > n else 0
    print(t[:19] + 'Z', s[at:at + n].replace('\n', ' '), '\n')
