#!/usr/bin/env python3
"""Each clone since a time: when, how long, its prompt, its work, what came back, its compactions, its largest cache write.

    python3 -I clones.py <session>.jsonl <from, UTC> [<end>]

Work, answer and prompt are counted as in count.py of copy-practice-2026-12-24, but a clone that was compacted on the way
is summed stretch by stretch (count.py gave it a negative number). Prints also each clone's prompt and its last words."""
import glob, json, os, re, sys
T, FROM = sys.argv[1:3]; END = sys.argv[3] if len(sys.argv) > 3 else '9'
ctx = lambda u: sum(u.get(k, 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
rows = []
for p in glob.glob(T[:-6] + '/subagents/*.meta.json'):
    m = json.load(open(p))
    if m.get('agentType') != 'fork': continue
    seen, ts, last, cuts, tools, prompt = {}, [], '', 0, 0, ''
    for l in open(p[:-10] + '.jsonl', errors='replace'):
        try: d = json.loads(l)
        except ValueError: continue
        if d.get('timestamp'): ts.append(d['timestamp'])
        if d.get('subtype') == 'compact_boundary': cuts += 1
        q = d.get('message') or {}
        if d.get('type') == 'assistant':
            if ctx(q.get('usage') or {}): seen[q['id']] = q['usage']
            for b in q['content']:
                if b['type'] == 'text': last = b['text']
                if b['type'] == 'tool_use':
                    tools += b['name'] not in ('SubagentHandback',)
                    if b['name'] == 'SubagentHandback': last = b['input'].get('message', '')
    if not ts or not FROM <= ts[0] < END: continue
    us = list(seen.values())[1:]
    if not us: continue
    work, w0 = 0, us[0]
    for a, b in zip(us, us[1:] + [None]):
        if b is None or ctx(b) < 0.7 * ctx(a): work += ctx(a) + a['output_tokens'] - ctx(w0); w0 = b
    rows.append((ts[0], ts[-1], m, us, work, cuts, tools, last))
prompts = {}
for l in open(T, errors='replace'):
    if '"fork"' not in l: continue
    d = json.loads(l)
    if d.get('type') == 'assistant':
        for b in d['message']['content']:
            if b['type'] == 'tool_use' and b['name'] == 'Agent': prompts[b['id']] = b['input'].get('prompt', '')
for t0, t1, m, us, work, cuts, tools, last in sorted(rows, key=lambda r: r[0]):
    s = lambda t: int(t[11:13]) * 3600 + int(t[14:16]) * 60 + int(t[17:19])
    print(f"\n{t0[5:19]} {(s(t1) - s(t0)) % 86400 / 60:5.1f} min, from {ctx(us[0]) / 1000:.0f}K, work {work / 1000:.0f}K, calls {tools}, answer {len(last)} chars, compactions {cuts}, "
          f"written {sum(u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0) for u in us) / 1000:.0f}K, largest {max(u.get('cache_creation_input_tokens', 0) for u in us) / 1000:.0f}K: {m.get('description')}")
    print('   PROMPT:', re.sub(r'\s+', ' ', prompts.get(m.get('toolUseId'), '?'))[:420])
    print('   BACK:', re.sub(r'\s+', ' ', last)[:500])
