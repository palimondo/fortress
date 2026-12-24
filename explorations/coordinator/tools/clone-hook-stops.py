#!/usr/bin/env python3
# clone-hook-stops.py [SINCE]: how the hook on clones (.claude/hooks/clone-question.sh) did in the coordinating session since SINCE, a UTC
# time such as 2026-12-24T11:43, or since the last compaction: each stop, the call that it stopped, what came next (a clone, the same call
# again, another call, or the turn's end), and the tokens of results that still came in that turn, estimated at 3 characters a token.
# A stop was worth it where a clone came next; one after which only little came was not. For the curator's question of 2026-12-24, 11:48
# UTC, how the hook does in its first session. Then each turn that passed the hook knowingly, by "no-clone: " in a command, with its reason.
import json, os, re, sys

path = f"/root/.claude/projects/-home-user-fortress/{os.environ.get('CLAUDE_CODE_SESSION_ID') or 'fe616d40-a9c6-56d7-9da1-7168a172765d'}.jsonl"
since = sys.argv[1] if len(sys.argv) > 1 else ''
turn, turns, calls, size, stopped = None, 0, [], {}, set()
for line in open(path):
    d = json.loads(line)
    if d.get('subtype') == 'compact_boundary' and len(sys.argv) < 2: calls, turns = [], 0
    if d.get('type') not in ('user', 'assistant') or d.get('isSidechain') or d.get('timestamp', '') < since: continue
    content = d['message']['content']
    blocks = content if isinstance(content, list) else []
    if d['type'] == 'user':
        results = [b for b in blocks if b.get('type') == 'tool_result']
        if not results and d.get('promptId') != turn: turn = d.get('promptId'); turns += 1
        for b in results:
            text = b.get('content') if isinstance(b.get('content'), str) else json.dumps(b.get('content'))
            size[b['tool_use_id']] = len(text)
            if b.get('is_error') and re.search('[Ss]topped once, as the curator ordered', text): stopped.add(b['tool_use_id'])
    else:
        calls += [(turn, d['timestamp'], b) for b in blocks if b.get('type') == 'tool_use']
count = {}
for i, (turn, ts, b) in enumerate(calls):
    if b['id'] not in stopped: continue
    rest = [c[2] for c in calls[i + 1:] if c[0] == turn]
    nxt = ('nothing' if not rest else 'a clone' if rest[0]['name'] == 'Agent' and rest[0]['input'].get('subagent_type') == 'fork' else
           'the same call' if rest[0]['input'].get('command', rest[0]['input']) == b['input'].get('command', b['input']) else 'another call')
    count[nxt] = count.get(nxt, 0) + 1
    what = re.sub(r'\s+', ' ', b['input'].get('description') or b['input'].get('file_path') or json.dumps(b['input']))[:70]
    print(f"{ts[5:16].replace('T', ' ')}  {b['name']}: {what}  -> {nxt}; {sum(size.get(c['id'], 0) for c in rest) / 3000:.1f}K of results after it")
own = {}
for turn, ts, b in calls:
    m = b['name'] == 'Bash' and re.search(r'\bno-clone: *(\w[^\n"\']*)', b['input'].get('command', ''))
    if m: own.setdefault(turn, (ts, m[1].strip()))
for ts, why in own.values(): print(f"{ts[5:16].replace('T', ' ')}  passed knowingly: {why[:100]}")
print(f"{len(own)} turns passed knowingly; {sum(count.values())} stops in {turns} turns" + ''.join(f"; {n} times {w} came next" for w, n in count.items()))
