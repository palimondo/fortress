#!/usr/bin/env python3
"""briefs.py: what the coordinator's workers were told and what they gave back, for the study of the agreements: the brief is mostly the first
text that is made from the talk.

  briefs.py FILE [--from TIME] [--to TIME]        writes FILE, {agentId: [brief, report]}; what stands there already is kept

A brief is the user's text before the worker's first call. A copy of the coordinator opens with the coordinator's whole context, so its brief is
the prompt of the call that made it. Each is kept to 60,000 characters, each report to 20,000.
"""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cuts as C                 # noqa: E402

W = C.W


def files():
    """{agentId: its transcript}: the live one before the backup's."""
    out = {}
    for root in (os.path.join(W.BACKUP, 'projects'), W.LIVE):
        for own in ('*/*/subagents/agent-*.jsonl', '*/*/subagents/workflows/*/agent-*.jsonl'):
            for p in glob.glob(os.path.join(root, own)):
                out[re.match(r'agent-(\w+)', os.path.basename(p))[1]] = p
    return out


def text_in(content):
    return content if isinstance(content, str) else '\n'.join(b.get('text') or '' for b in content or [] if isinstance(b, dict) and b.get('type') == 'text')


def told(path, fork=None):
    """The brief of a transcript. fork: the description of the call that made a copy."""
    out = []
    with open(path, 'rb') as f:
        for line in f:
            r = json.loads(line)
            content = (r.get('message') or {}).get('content')
            if r.get('type') == 'assistant':
                calls = [b for b in content or [] if isinstance(b, dict) and b.get('type') == 'tool_use']
                if fork is None and calls:
                    break
                for b in calls:
                    if fork is not None and b['name'] == 'Agent' and (b['input'].get('description') or '') == fork:
                        return b['input'].get('prompt') or ''
            elif fork is None and r.get('type') == 'user' and not r.get('isMeta'):
                out.append(text_in(content))
    return re.sub(r'^\[Workflow harness.*?(?=\n  )', '', '\n\n'.join(filter(None, out)), flags=re.S)


def back(path):
    """The last text of a transcript, or what it handed back."""
    with open(path, 'rb') as f:
        f.seek(0, 2)
        f.seek(max(0, f.tell() - 400000))
        lines = f.read().split(b'\n')
    out = ''
    for line in lines:
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get('type') == 'assistant':
            for b in (r.get('message') or {}).get('content') or []:
                if b.get('type') == 'text' and b['text'].strip():
                    out = b['text']
                elif b.get('name') == 'SubagentHandback':
                    out = b['input'].get('message') or out
                elif b.get('name') == 'StructuredOutput':
                    out = json.dumps(b['input'], ensure_ascii=False)
    return out


def main(path, *argv):
    o = C.options(list(argv), to='2100-01-01', **{'from': '2026-08-01'})
    held = json.load(open(path)) if os.path.exists(path) else {}
    where, gone = files(), 0
    for w in W.workers(o['from'], '2026-12-31' if o['to'].startswith('2100') else o['to']):
        a = w.get('agentId')
        if not (w.get('id') and a) or a in held:
            continue
        if a not in where:
            gone += 1
            continue
        held[a] = [told(where[a], (w.get('description') or '') if w.get('agentType') == 'fork' else None)[:60000], back(where[a])[:20000]]
    with open(path, 'w') as f:
        json.dump(held, f, ensure_ascii=False)
    print('%d workers, %d without a brief, %d without a transcript, %d MB' % (len(held), sum(not b for b, _ in held.values()), gone, os.path.getsize(path) // 10 ** 6))


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) > 1 else print(__doc__)
