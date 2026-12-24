#!/usr/bin/env python3
"""The counts of explorations/reviews/copy-practice-2026-12-24.md, from a session's transcript.

    python3 -I count.py <session>.jsonl [<end, UTC, as 2026-12-24T06:45>]

It reads the transcript and the agents' transcripts in <session>/subagents/, and changes nothing. It prints
numbers, times and the launch descriptions of the copies, no other text of the transcript.

Context of a call = input + cache read + cache creation tokens of its usage. Between two calls the context grows
by the first call's output tokens (hidden reasoning included: it stays) and by the new input. The new input's
tokens are exact as a sum. Its parts share the sum by their characters, and so do the parts of an output, at 3.0
characters a token for text and 2.4 for tool calls; the rest of an output is counted as reasoning. The parts are
estimates.
A window runs from a compaction or a /clear to the next one. Its boot ends with the first reply without a tool
call after positions-facts.sh ran. A turn ends with a reply without a tool call.
"""
import collections, glob, json, os, statistics as st, sys

T = sys.argv[1]
END = sys.argv[2] if len(sys.argv) > 2 else '9'
RULE = '2026-12-22T08:01'      # the first boot after the rule landed (07:50)
TEXT, CALL, IMG = 3.0, 2.4, 3900
# Turns after RULE, by the minute of their first reply, that the review judged by hand from their calls:
# a copy was due (two looks or more, 4K tokens or more, for one message of the curator's) ...
DUE = '''12-22T11:12 12-22T15:23 12-23T03:28 12-23T03:31 12-23T03:36 12-23T05:02 12-23T05:12 12-23T08:10 12-23T08:15
12-23T08:31 12-23T08:40 12-23T08:49 12-23T10:59 12-23T14:23 12-23T14:39 12-23T14:46 12-23T15:41 12-23T16:36
12-23T17:00 12-23T19:19 12-24T00:09'''.split()
# ... and workers' results taken into the record by the coordinator.
FILED = '12-22T08:08 12-22T08:19 12-22T09:28 12-22T09:33'.split()


def ctx(u):
    return sum(u.get(k, 0) for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))


def written(u):
    return u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0)


def text(c):
    if isinstance(c, str): return c
    if not isinstance(c, list): return '' if c is None else str(c)
    return '\n'.join(b if isinstance(b, str) else b.get('text', '') if b.get('type') == 'text'
                     else 'I' * IMG if b.get('type') == 'image' else text(b.get('content')) for b in c)


def lines(path):
    for l in open(path, errors='replace'):
        try: yield json.loads(l)
        except ValueError: pass


def agent_calls(path):
    """the usage of each call, the time of the first and of the last line"""
    seen, t = {}, []
    for d in lines(path):
        m = d.get('message') or {}
        if d.get('timestamp'): t.append(d['timestamp'])
        if d.get('type') == 'assistant' and ctx(m.get('usage') or {}): seen[m['id']] = m['usage']
    return list(seen.values()), t[0] if t else '9', t[-1] if t else '9'


copies, workers = {}, {}
for p in glob.glob(T[:-6] + '/subagents/*.meta.json'):
    m = json.load(open(p)); a = os.path.basename(p)[6:-10]
    us, t0, t1 = agent_calls(p[:-10] + '.jsonl')
    if t0 >= END or not us: continue
    d = dict(agent=a, tid=m.get('toolUseId'), desc=m.get('description'), t0=t0, t1=t1)
    if m.get('agentType') == 'fork':      # its first call is the coordinator's launching call
        own = us[1:]
        d.update(work=ctx(own[-1]) + own[-1]['output_tokens'] - ctx(own[0]), written=sum(map(written, own)),
                 read=sum(u['cache_read_input_tokens'] for u in own), start=written(own[0]),
                 biggest=max(map(written, own)), calls=len(own), back=0, prompt=0)
        copies[a] = d
    else:
        d.update(written=sum(map(written, us)), calls=len(us)); workers[a] = d
by_tool = {c['tid']: c for c in copies.values()}

calls, byid, new, tool = [], {}, [], {}
for d in lines(T):
    ty, ts = d.get('type'), d.get('timestamp') or ''
    if ts >= END: continue
    kind = (d.get('origin') or {}).get('kind') if isinstance(d.get('origin'), dict) else None
    if ty == 'assistant':
        m = d['message']; u = m.get('usage') or {}
        if not ctx(u): continue
        c = byid.get(m['id'])
        if not c:
            c = byid[m['id']] = dict(ts=ts, inp=new, blocks=[]); new = []; calls.append(c)
        c['u'] = u
        for b in m['content']:
            if b['type'] == 'text': c['blocks'].append(('text', '', b['text']))
            elif b['type'] == 'tool_use':
                tool[b['id']] = (b['name'], b['input'])
                c['blocks'].append((b['name'], b['id'], json.dumps(b['input'], ensure_ascii=False)))
    elif ty == 'user':
        content = d['message']['content']
        for b in [{'type': 'text', 'text': content}] if isinstance(content, str) else content:
            if b.get('type') == 'tool_result':
                s = text(b.get('content')); n, i = tool.get(b['tool_use_id'], ('?', {}))
                k = ('own reading' if n in ('Bash', 'Read', 'Grep', 'Glob') else 'notices' if n == 'ReadNotifications'
                     else 'copies: answers' if b['tool_use_id'] in by_tool
                     else 'workers: reports' if n == 'Agent' and len(s) > 1500 else 'other tools')
                new.append((k, ts, len(s), b['tool_use_id']))
            else:
                s = text([b])
                a = next((x for x in copies if x in s[:3000]), None) if kind in ('peer', 'task-notification') else None
                k = 'curator' if kind == 'human' else 'copies: answers' if a else 'workers: reports' if kind else 'harness and skills'
                new.append((k, ts, len(s), a if b.get('type') != 'image' else 'image'))
    elif ty == 'attachment':
        at = d['attachment']; s = ''.join(text(x.get('content')) for x in d.get('rendered') or [])
        if not s: continue
        o = (at.get('origin') or {}).get('kind') if at.get('type') == 'queued_command' else None
        a = next((x for x in copies if x in s[:3000]), None) if o in ('peer', 'task-notification') else None
        k = 'curator' if o == 'human' else 'copies: answers' if a else 'workers: reports' if o else 'harness and skills'
        new.append((k, ts, len(s), a))
    elif ty == 'system' and d.get('subtype') == 'compact_boundary': new = []


def outputs(c):
    o, p = c['u']['output_tokens'], collections.Counter()
    for n, i, s in c['blocks']:
        fork = n == 'Agent' and tool[i][1].get('subagent_type') == 'fork'
        k = ('replies' if n == 'text' else 'copies: prompts' if fork else 'workers: briefs' if n in ('Agent', 'Workflow')
             else 'workers: messages' if n == 'SendMessage' else 'own commands and edits')
        p[k] += len(s) / (TEXT if n == 'text' else CALL)
    v = sum(p.values())
    if v > o: return collections.Counter({k: x * o / v for k, x in p.items()})
    p['reasoning'] += o - v
    return p


windows = [[]]
for c in calls:
    if windows[-1] and ctx(c['u']) < 0.7 * ctx(windows[-1][-1]['u']): windows.append([])
    windows[-1].append(c)
W = []
for w in windows:
    for p, c in zip(w, w[1:]):      # what each copy cost this context, also a copy sent during a boot
        got = ctx(c['u']) - ctx(p['u']) - p['u']['output_tokens']; chars = sum(x[2] for x in c['inp']) or 1
        for k, ts, n, ref in c['inp']:
            q = (by_tool.get(ref) or copies.get(ref)) if k == 'copies: answers' else None
            if q: q['back'] += got * n / chars
        for n, ref, s in p['blocks']:
            if ref in by_tool: by_tool[ref]['prompt'] = len(s) / CALL
    booted = False
    for i, c in enumerate(w):
        booted |= any('positions-facts' in s for n, _, s in c['blocks'] if n != 'text')
        if booted and all(n == 'text' for n, _, _ in c['blocks']): break
    else: continue
    parts, turns, turn = collections.Counter(), [], None
    for p, c in zip(w[i:], w[i + 1:]):
        got = ctx(c['u']) - ctx(p['u']) - p['u']['output_tokens']; chars = sum(x[2] for x in c['inp']) or 1
        turn = turn or dict(t=c['ts'], curator=0, looks=[], commands=0, grew=0, copies=0, chars=0)
        for k, ts, n, ref in c['inp']:
            parts[k] += got * n / chars
            if k == 'curator' and ref != 'image': turn['curator'] += 1
            if k == 'own reading': turn['looks'].append(got * n / chars); turn['chars'] += n
        o = outputs(c); parts += o
        turn['commands'] += o['own commands and edits']; turn['grew'] += got + c['u']['output_tokens']
        for n, ref, s in c['blocks']:
            if ref in by_tool: turn['copies'] += 1
        if all(n == 'text' for n, _, _ in c['blocks']): turns.append(turn); turn = None
    if turn: turns.append(turn)
    end = ctx(w[i]['u']) + w[i]['u']['output_tokens']
    W.append(dict(t=w[0]['ts'], t1=w[-1]['ts'], start=ctx(w[0]['u']), boot=end - ctx(w[0]['u']), parts=parts, turns=turns,
                  after=ctx(w[-1]['u']) + w[-1]['u']['output_tokens'] - end))

K = lambda x: f'{x / 1000:.1f}K'
print('WINDOWS: start of the context, boot, growth after it, own reading, curator messages, copies sent')
for w in W:
    print(f"  {w['t'][5:16]} to {w['t1'][5:16]}: {K(w['start'])}, {K(w['boot'])}, {K(w['after'])}, {K(w['parts']['own reading'])},"
          f" {sum(t['curator'] for t in w['turns'])}, {sum(t['copies'] for t in w['turns'])}")
for name, a, b in (('12-06 to 12-14', '', '2026-12-15'), ('12-15 to 12-21', '2026-12-15', '2026-12-22'), ('after the rule', RULE, '9')):
    ws = [w for w in W if a <= w['t'] < b]
    if not ws: continue
    ts = [t for w in ws for t in w['turns']]; cu = [t for t in ts if t['curator']]
    parts = sum((w['parts'] for w in ws), collections.Counter()); total = sum(w['after'] for w in ws)
    msgs = sum(t['curator'] for t in ts)
    big = [t for t in cu if sum(x > 400 for x in t['looks']) > 1 and sum(t['looks']) >= 4000 and not t['copies']]
    print(f"\n{name.upper()}: {len(ws)} windows, boots {K(sum(w['boot'] for w in ws))}, growth after the boots {K(total)};"
          f" {msgs} curator messages, {K(total / msgs)} each")
    print(f"  turns that answer the curator: {len(cu)}; growth {K(st.mean(t['grew'] for t in cu))} mean, {K(st.median(t['grew'] for t in cu))} median;"
          f" own reading {K(st.mean(sum(t['looks']) for t in cu))} mean; with a copy {sum(t['copies'] > 0 for t in cu)};"
          f" two looks and 4K or more, no copy {len(big)}; over 20K characters {sum(t['chars'] > 20000 for t in cu)}")
    for k, v in parts.most_common(): print(f'    {k:24}{K(v):>9} {100 * v / total:5.1f}%')

new_ones = sorted((c for c in copies.values() if c['t0'] >= RULE), key=lambda c: c['t0'])
S = lambda k: sum(c[k] for c in new_ones)
print(f"\nCOPIES after the rule: {len(new_ones)}; work {K(S('work'))}, answers {K(S('back'))}, prompts {K(S('prompt'))}; written {K(S('written'))},"
      f" at the start {K(S('start'))}, largest single write {K(max(c['biggest'] for c in new_ones))}; cached reads {S('read') / 1e6:.0f}M; calls {S('calls')}")
for c in new_ones: print(f"  {c['t0'][5:16]} work {K(c['work']):>7}, back {K(c['back']):>5}, prompt {K(c['prompt']):>5}: {c['desc']}")
late = [w for w in workers.values() if w['t0'] >= RULE]
print(f"\nFRESH WORKERS after the rule, Workflow agents left out: {len(late)}, written {sum(w['written'] for w in late) / 1e6:.1f}M, median {K(st.median(w['written'] for w in late))}")
print(f"COORDINATOR after the rule: written {sum(written(c['u']) for c in calls if c['ts'] >= RULE) / 1e6:.2f}M")
for name, L in (('A COPY WAS DUE', DUE), ('FILED BY THE COORDINATOR', FILED)):
    ts = [t for w in W if w['t'] >= RULE for t in w['turns'] if t['t'][5:16] in L and sum(t['looks']) > 2400]
    print(f"\n{name}: {len(ts)} turns, own reading {K(sum(sum(t['looks']) for t in ts))}, commands {K(sum(t['commands'] for t in ts))}, whole growth {K(sum(t['grew'] for t in ts))}")
    for t in ts: print(f"  {t['t'][5:16]} looks {len(t['looks'])}, read {K(sum(t['looks']))}, grew {K(t['grew'])}")
