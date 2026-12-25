#!/usr/bin/env python3
"""reminder_count.py SESSION.jsonl: does the reminder to re-read the curator's words (.claude/hooks/curator-words-reminder.sh) change what the
coordinator does? For each time that it spoke: had the session looked into the talk earlier in that turn, and did it look afterwards? A look is
a shell command that names the workbench, its queries or a transcript. From 7 to 25 December 2026 it spoke 458 times. At 323 of them nobody
had looked before, and 23 looks followed."""
import collections
import json
import re
import sys

LOOK = re.compile(r'workbench\.py|marks\.py|conversation\.py|transcript|\.jsonl|--who curator', re.I)


def main(path):
    events = []
    with open(path, 'rb') as f:
        for line in f:
            if not (b'You wrote to the held list' in line or b'"type":"assistant"' in line or b'"kind":"human"' in line):
                continue
            try:
                d = json.loads(line)
            except ValueError:
                continue
            at, m = d.get('attachment') or {}, d.get('message') or {}
            if d.get('isSidechain'):
                continue
            if d.get('type') == 'assistant':
                events += [('look' if b['name'] == 'Bash' and LOOK.search(json.dumps(b['input'])) else 'call') if b['type'] == 'tool_use' else 'end' if m.get('stop_reason') == 'end_turn' else 'text' for b in m.get('content') or []]
            elif at.get('hookEvent') == 'PostToolUse' and 'You wrote to the held list' in str(at.get('content')):
                events.append('spoke')
            elif ((d if d.get('type') == 'user' else at).get('origin') or {}).get('kind') == 'human':
                events.append('end')
    found, turn = collections.Counter(), []
    for e in events + ['end']:
        if e != 'end':
            turn.append(e)
            continue
        for n, x in enumerate(turn):
            if x == 'spoke':
                found['looked before' if 'look' in turn[:n] else 'had not looked', 'looked after' if 'look' in turn[n:] else 'did not look after'] += 1
        turn = []
    for k, n in sorted(found.items()):
        print('%s, %s: %d' % (*k, n))


if __name__ == '__main__':
    main(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
