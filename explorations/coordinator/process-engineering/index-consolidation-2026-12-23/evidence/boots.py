#!/usr/bin/env python3
"""What the coordinating session loaded after each compaction or /clear, 2026-10-08 to 2026-12-23.

  boots.py GROWTH_PY        GROWTH_PY is the index study's growth.py, whose list of transcript sources this uses

For four periods it prints, for the coordinator skill, two parts of it and check-index.sh: the resets of the context
after which it was loaded or run before the next reset, and the resets in all. A reset is a "compact_boundary" event
or a /clear; one with less than five minutes to the next does not count. A part counts as loaded by a Read of it or by
a Bash command that names it, git commands left out."""
import json, re, sys
exec(open(sys.argv[1]).read().split("if __name__ == '__main__':")[0])
ev, seen = [], set()
def scan_lines(lines):
    for l in lines:
        if not any(w in l for w in ('"compact_boundary"', '"Skill"', 'references/record.md', 'references/delegating.md', '/clear', 'check-index')): continue
        try: o = json.loads(l)
        except ValueError: continue
        if o.get('isSidechain') or o.get('uuid') in seen: continue
        seen.add(o.get('uuid')); t = o.get('timestamp') or ''
        if o.get('type') == 'system' and o.get('subtype') == 'compact_boundary': ev.append((t, 'reset')); continue
        c = (o.get('message') or {}).get('content')
        if o.get('type') == 'user' and '<command-name>/clear</command-name>' in (c if isinstance(c, str) else text(c)): ev.append((t, 'reset'))
        if o.get('type') != 'assistant': continue
        for b in c or []:
            if not isinstance(b, dict) or b.get('type') != 'tool_use': continue
            i = b.get('input') or {}; s = (i.get('file_path') or '') + (i.get('command') or '')
            if b['name'] == 'Skill' and i.get('skill') == 'coordinator': ev.append((t, 'the coordinator skill'))
            if b['name'] in ('Read', 'Bash') and not re.search(r'git (diff|log|show|commit|add)', s):
                for p in ('delegating', 'record'):
                    if f'coordinator/references/{p}.md' in s or p == 'delegating' and 'references/delegating.md' in s: ev.append((t, p + '.md'))
            if 'check-index.sh' in s: ev.append((t, 'check-index.sh'))
for s, ref, folder in COORD:
    if s == B:
        for p in git('ls-tree', '--name-only', ref, folder).split(): scan_lines(git('show', f'{ref}:{p}').splitlines())
scan_lines(open(f'{LIVE}/-home-user-fortress/{B}.jsonl', errors='replace'))
ev.sort(); reset = sorted({t for t, k in ev if k == 'reset'})
for w in ('the coordinator skill', 'delegating.md', 'record.md', 'check-index.sh'):
    for a, b in (('2026-10-13T19:22', '2026-10-22T23:11'), ('2026-10-22T23:11', '2026-11-02T22:03'), ('2026-11-02T22:03', '2026-11-16T23:03'), ('2026-11-16T23:03', '2026-12-23T07')):
        n = h = 0
        for j, t in enumerate(reset):
            e = reset[j + 1] if j + 1 < len(reset) else '2027-01-01T00:00:00Z'
            if a <= t < b and ts(e) - ts(t) >= 300: n += 1; h += any(t <= x < e and k == w for x, k in ev)
        print(f'{w}\t{a}\t{b}\t{h} of {n}')
