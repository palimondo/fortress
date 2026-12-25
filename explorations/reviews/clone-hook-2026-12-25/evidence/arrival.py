#!/usr/bin/env python3
"""What the hook clone-at-arrival.py would have said at each message of the past, for its trial from 2026-12-25 on.

    python3 -I arrival.py <session>.jsonl [<from, UTC> [<end, UTC>]] [--each]

It gives the hook itself each prompt of the coordinating session with the transcript as it stood then, and counts what it
says at the turns that the studies judged due for a clone, at his other messages, and at everything that is not his. The
turns come from turns.py beside it, the due ones from measure.py and from count.py of the study of 2026-12-24. The hook did
not run then, so a turn is what followed without it. --each lists his messages by ID, without their words."""
import collections, importlib.util, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EACH = '--each' in sys.argv
ARGS = [a for a in sys.argv[1:] if a != '--each'] + ['2026-12-22T00:00', '2026-12-25T09:36'][len(sys.argv) - 2 - EACH:]
T, FROM, END = ARGS[:3]
spec = importlib.util.spec_from_file_location('hook', HERE + '/../../../../.claude/hooks/clone-at-arrival.py')
hook = importlib.util.module_from_spec(spec); spec.loader.exec_module(hook)
read = lambda p: open(p).read()
DUE = [d[:11] for d in ' '.join(re.search(r"^DUE = '''(.*?)'''", read(p), re.S | re.M)[1] for p in
       (HERE + '/measure.py', HERE + '/../../copy-practice-2026-12-24/evidence/count.py')).split()]
turns = json.loads(subprocess.run([sys.executable, '-I', HERE + '/turns.py', T, FROM, END, '--json'], capture_output=True, text=True, check=True).stdout)
kind = {}
for u in turns:
    k = ('the boot' if u['boot'] else 'a clone was due' if u['t'][5:16] in DUE and u['looks'] > 2400 else 'a clone was sent' if any(c['clone'] for c in u['calls'])
         else 'two looks and 4K or more, not judged due' if u['nlooks'] > 1 and u['looks'] >= 4000 else 'less reading' if u['calls'] else 'no tool call')
    for n, (ts, i, s) in enumerate(u['said']): kind[i] = (k, n, u)

context, asked, now, rows, other = [], [], '', [], collections.Counter()
for line in open(T, 'rb'):
    line = line.rstrip(b'\n')
    if b'"subtype":"compact_boundary"' in line or b'"content":"<command-name>/clear<' in line: context = []; asked = []; continue
    context.append(line)
    if not re.search(rb'"type":"(user|queued_command)"', line): now = max(now, (re.search(rb'"timestamp":"([^"]+)"', line) or [b'', b''])[1].decode()); continue
    d = json.loads(line); at = d.get('attachment') or {}; ts = d.get('timestamp') or ''
    now = max(now, ts)
    if d.get('type') == 'user': o, c = d.get('origin') or {}, d['message']['content']
    elif at.get('type') == 'queued_command': o, c = at.get('origin') or {}, at.get('prompt') or ''
    else: continue
    if not FROM <= now < END or d.get('isSidechain') or d.get('sourceToolUseID') or not isinstance(c, str) and any(b.get('type') == 'tool_result' for b in c): continue
    prompt = c if isinstance(c, str) else '\n'.join(b.get('text', '') for b in c)
    said = hook.words(prompt, lambda: context[:-1], asked)
    if said: asked.append(now)
    how = ('silent' if not said else 'short' if said == hook.SHORT else 'question' if said == hook.QUESTION else 'case' if 'The last, for' in said else 'count')
    if o.get('kind') == 'human': rows.append((ts, d['uuid'], how, said, at != {}))
    else: other[(o.get('kind') or re.sub(r'\W+', ' ', prompt[:42]).strip(), how)] += 1

table = collections.defaultdict(collections.Counter)
for ts, i, how, said, queued in rows: table[kind.get(i, ('no turn found',))[0]][how] += 1
print(f"{len(rows)} messages of his, {sum(r[4] for r in rows)} of them sent while a turn ran; {sum(r[2] != 'silent' for r in rows)} got the question, "
      f"{', '.join(f'{sum(r[2] == h for r in rows)} {h}' for h in ('short', 'question', 'count', 'case'))}; {sum(len(r[3]) for r in rows) / 4000:.1f}K tokens in all, at 4 characters each")
for k, c in sorted(table.items(), key=lambda x: -sum(x[1].values())): print(f"  {k}: {sum(c.values())}, " + ', '.join(f'{h} {c[h]}' for h in ('silent', 'short', 'question', 'count', 'case') if c[h]))
seen = collections.defaultdict(list)
for ts, i, how, said, queued in rows:
    if i in kind and kind[i][0] == 'a clone was due': seen[kind[i][2]['t']].append((ts, i, how, said))
print(f"\nTURNS IN WHICH A CLONE WAS DUE: {len(seen)}, asked in {sum(any(x[2] != 'silent' for x in v) for v in seen.values())}")
for t, v in seen.items():
    for ts, i, how, said in v: print(f"  {ts[5:16]} {i[:13]} {how}" + (': ' + said[:said.index('What')] if how == 'case' else ''))
print('\nNOT HIS:')
for (k, how), n in other.most_common(): print(f"  {n:4} {k}: {'silent' if how == 'silent' else 'SPOKE'}")
if EACH:
    print('\nEACH MESSAGE OF HIS:')
    for ts, i, how, said, queued in rows: print(f"  {ts[5:16]} {i[:13]} {kind.get(i, ('?',))[0]}: {how}{', queued' if queued else ''}")
