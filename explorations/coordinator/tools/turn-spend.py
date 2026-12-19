#!/usr/bin/env python3
# turn-spend.py [--since T] [--until T] [transcript.jsonl]: what each turn of the coordinating session costs the session's own context.
# A turn runs from one prompt to the next. Each message the curator typed starts one, also one typed while a turn ran, which the harness
# queues into that turn (marked "queued"). A check-in (a scheduled task's stored prompt), a subagent's hand-back or a task notification
# starts a turn of its own, marked by its kind, only when it wakes the idle session; one that arrives while a turn runs belongs to that
# turn, and one that wakes no model call is left out (its text reaches the context with the next turn's prompt).
# Per turn: the context (input + cache read + cache write) at its first and last model call, and the growth; what its prompt added before
# the first call, and its last output after the last (the last call's output, and any results that came after it before the next prompt),
# and so what the turn added in all (these telescope: the totals by kind of turn sum to the growth of the span); tokens written to the
# cache; output tokens; cache read; model calls; tool calls; the three tool results that added the most to the context.
# A result's size is the growth of its step: the next call's context minus this call's context and output, split by characters among the
# results and the other content of the step (reminders, hand-backs; a skill's body goes to its Skill call). "~" marks an estimate at 3
# characters a token, where no later call measures the step (the last call, a compaction between, or a step that shrank as thinking dropped).
# T: HH:MM (today, UTC), an ISO date-time (UTC), or "boot": the first turn after the last compaction or /clear, the default.
# The total covers the listed turns, then the turns since boot. Default transcript: the coordinating session's, by CLAUDE_CODE_SESSION_ID
# (fe616d40 if unset); its subagents' transcripts are separate files and are not read.
# Sibling of spend.py, which totals the agents' transcripts and leaves this one out: other input, and a unit (the turn) it has no use for.
import ast, json, os, re, sys
from datetime import datetime, timezone

def ts_of(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))
def k(n): return f"{n/1e6:.2f}M" if abs(n) >= 1e6 else f"{n/1e3:.1f}K"
def sk(n): return ('+' if n >= 0 else '') + k(n)
def words(s, n=100):
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n].rstrip() + '…'
def chars(c):
    if isinstance(c, str): return len(c)
    if isinstance(c, list):
        return sum(4800 if isinstance(x, dict) and x.get('type') == 'image' else
                   len(x.get('text', '')) if isinstance(x, dict) and x.get('type') == 'text' else len(json.dumps(x)) for x in c)
    return len(json.dumps(c)) if c is not None else 0
def text_of(c):
    if isinstance(c, str): return c
    return '\n'.join(x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text')
def images(c): return sum(1 for x in c if isinstance(x, dict) and x.get('type') == 'image') if isinstance(c, list) else 0

def prompt_kind(origin, text):
    if origin == 'human': return 'curator'
    if origin == 'peer': return 'hand-back' if '[Subagent hand-back]' in text else 'peer message'
    if origin in ('task-notification', 'task_notification'):
        if 'queued-remote-notifications' in text: return 'check-in' if 'scheduled trigger' in text else 'notifications'
        return 'task notification'
    return (origin or 'prompt').replace('_', '-')

def first_words(kind, text, nimg):
    if kind == 'curator': return ('[%d image%s] ' % (nimg, 's' if nimg > 1 else '') if nimg else '') + words(text)
    if kind in ('hand-back', 'peer message'):
        m = re.search(r'from="([^"]+)"', text)
        if kind == 'hand-back':     # the report's lines are indented under the harness's frame
            line = next((l for l in text.split('[Subagent hand-back]', 1)[-1].split('\n')[1:] if l.startswith('  ') and l.strip()), '')
        else: line = re.sub(r'</?agent-message[^>]*>', ' ', text.split('<agent-message', 1)[-1].split('>', 1)[-1])
        return f"from {m.group(1) if m else '?'}: " + words(line, 80)
    m = re.search(r'<summary>(.*?)</summary>', text, re.S)
    return words(m.group(1) if m else text, 100)

def describe(inp):
    for key in ('description', 'skill', 'file_path', 'pattern', 'url', 'query', 'prompt', 'command'):
        v = inp.get(key) if isinstance(inp, dict) else None
        if isinstance(v, str) and v:
            return words(os.path.basename(v) if key == 'file_path' else v, 50)
    return ''

def parse(path):
    """Events in file order: ('call', c), ('result', r), ('extra', tool_use_id, chars), ('other', chars), ('prompt', p), ('reset', ts)."""
    ev, calls, tools = [], {}, {}
    for line in open(path, errors='replace'):
        try: r = json.loads(line)
        except Exception: continue
        t, ts = r.get('type'), r.get('timestamp')
        if r.get('isSidechain'): continue
        if t == 'assistant':        # one API call can span several records: one per content block, the same message id
            m = r.get('message') or {}; u = m.get('usage') or {}
            ctx = u.get('input_tokens', 0) + u.get('cache_read_input_tokens', 0) + u.get('cache_creation_input_tokens', 0)
            if not ctx: continue
            c = calls.get(m.get('id'))
            if c is None:
                c = calls[m.get('id')] = {'ctx': ctx, 'cw': u.get('cache_creation_input_tokens', 0), 'cr': u.get('cache_read_input_tokens', 0),
                                          'out': 0, 'stop': None, 'ntools': 0, 'ts': ts, 'end': ts}
                ev.append(('call', c))
            c['out'] = max(c['out'], u.get('output_tokens', 0)); c['stop'] = m.get('stop_reason') or c['stop']; c['end'] = ts
            for b in m.get('content') or []:
                if isinstance(b, dict) and b.get('type') == 'tool_use' and b.get('id') not in tools:
                    tools[b['id']] = (b.get('name', '?'), describe(b.get('input'))); c['ntools'] += 1
        elif t == 'user':
            c = (r.get('message') or {}).get('content')
            o = (r.get('origin') or {}).get('kind') or r.get('turnOrigin')
            if isinstance(c, list) and any(isinstance(x, dict) and x.get('type') == 'tool_result' for x in c):
                for x in c:
                    if not (isinstance(x, dict) and x.get('type') == 'tool_result'): ev.append(('other', chars([x]))); continue
                    name, desc = tools.get(x.get('tool_use_id'), ('?', ''))
                    res = {'tuid': x.get('tool_use_id'), 'name': name, 'desc': desc, 'chars': chars(x.get('content')), 'ts': ts}
                    if name == 'ReadNotifications':     # a check-in's stored prompt
                        m = re.search(r'--- Notification 1 of \d+[^\n]*---\n(.*)', text_of(x.get('content')), re.S)
                        if m: res['body'] = words(m.group(1), 90)
                    ev.append(('result', res))
            elif r.get('sourceToolUseID') and r.get('isMeta'):
                ev.append(('extra', r['sourceToolUseID'], chars(c)))
            elif o and not r.get('isCompactSummary'):
                txt = text_of(c); kind = prompt_kind(o, txt)
                ev.append(('prompt', {'kind': kind, 'ts': ts, 'text': first_words(kind, txt, images(c)), 'queued': False, 'record': True}))
                ev.append(('other', chars(c)))
            else:
                if text_of(c).lstrip().startswith('<command-name>/clear'): ev.append(('reset', ts))
                ev.append(('other', chars(c)))
        elif t == 'system' and r.get('subtype') == 'compact_boundary':
            ev.append(('reset', ts))
        elif t == 'attachment':
            a = r.get('attachment') or {}
            if a.get('type') == 'queued_command' and (a.get('origin') or {}).get('kind') == 'human':
                p = a.get('prompt')
                if isinstance(p, str) and p.startswith("[{'"):
                    try: p = ast.literal_eval(p)
                    except Exception: pass
                ev.append(('prompt', {'kind': 'curator', 'ts': a.get('timestamp') or ts, 'text': first_words('curator', text_of(p), images(p)),
                                      'queued': True, 'record': False}))
                ev.append(('other', chars(p)))
            elif r.get('renderedRole'):
                body = a.get('content') or a.get('text') or a.get('prompt')
                ev.append(('other', chars(body) if body else len(json.dumps(a)) // 2))
    return ev

def turns_of(ev):
    """Split the events into turns; measure each tool result by its step's growth, and the context just before each turn's prompt."""
    turns, cur, resets = [], None, []
    prev, items = None, []          # the last call, and what came after it: result dicts and character counts of other content
    def settle(nxt):
        nonlocal items
        added = nxt['ctx'] - prev['ctx'] - prev['out'] if nxt and prev else None
        total = sum(x['chars'] if isinstance(x, dict) else x for x in items)
        for res in items:
            if not isinstance(res, dict): continue
            if added is not None and added > 0 and total > 0: res['tok'] = added * res['chars'] / total; res['est'] = False
            else: res['tok'] = res['chars'] / 3; res['est'] = True
        done = items; items = []; return done
    byid = {}
    for e in ev:
        if e[0] == 'prompt':
            p = e[1]
            idle = cur is not None and not cur['calls']
            # a prompt that came with the one before it (within 2 s, before any call) joins its turn; a later one replaces a turn that woke no call
            together = idle and p['kind'] != 'curator' and (ts_of(p['ts']) - ts_of(cur['ts'])).total_seconds() <= 2
            if cur is None or p['kind'] == 'curator' or (p['record'] and not together):
                if idle and cur['kind'] != 'curator': turns.pop()
                cur = dict(p, calls=[], results=[], resets=[], last=p['ts'], before=None); turns.append(cur)
        elif e[0] == 'call':
            c = e[1]
            if prev is not None:
                done = settle(c)
                if cur is not None and not cur['calls']:    # the context before this turn's prompt: what the earlier turn left
                    cur['before'] = prev['ctx'] + prev['out'] + sum(x['tok'] for x in done if isinstance(x, dict) and x.get('turn') is not cur)
            prev = c
            if cur is not None: cur['calls'].append(c); cur['last'] = c['end']
        elif e[0] == 'result':
            res = e[1]; byid[res['tuid']] = res; items.append(res)
            if cur is not None:
                res['turn'] = cur; cur['results'].append(res)
                if 'body' in res and cur['kind'] == 'check-in' and not cur.get('stored'): cur['text'] = res['body']; cur['stored'] = True
        elif e[0] == 'extra':       # a skill's body, sent after its Skill call's result: counted in that result
            res = byid.get(e[1])
            if res is not None and any(x is res for x in items): res['chars'] += e[2]
            else: items.append(e[2])
        elif e[0] == 'other':
            items.append(e[1])
        elif e[0] == 'reset':
            settle(None); prev = None; resets.append(e[1])
            if cur is not None: cur['resets'].append(e[1])
    settle(None)
    if cur is not None and not cur['calls'] and cur['kind'] != 'curator': turns.pop()
    turns = [t for t in turns if t['calls'] or t['kind'] == 'curator']
    for t, nxt in zip(turns, turns[1:] + [None]):    # the context the turn leaves: just before the next turn's prompt, else after its last reply
        if t['calls']:
            last = t['calls'][-1]
            t['after'] = nxt['before'] if nxt and nxt['before'] is not None and nxt['calls'] else last['ctx'] + last['out']
    boot = next((t for t in turns if t['calls'] and (not resets or t['ts'] > max(resets))), None)
    if boot: boot['boot'] = True
    return turns, boot

def when(s, now):
    if s == 'boot': return 'boot'
    if re.fullmatch(r'\d{1,2}:\d{2}', s):
        h, mi = map(int, s.split(':')); return now.replace(hour=h, minute=mi, second=0, microsecond=0)
    d = ts_of(s); return d if d.tzinfo else d.replace(tzinfo=timezone.utc)

def label(t): return t['kind'] + (', the boot' if t.get('boot') else '') + (', queued into the running turn' if t['queued'] else '')

def summary(ts, title):
    ts = [t for t in ts if t['calls']]
    if not ts: print(f"{title}: no model call"); return
    by = {}
    for t in ts: by[t['kind']] = by.get(t['kind'], 0) + 1
    print(f"{title}: {len(ts)} turns ({', '.join(f'{n} {kd}' for kd, n in sorted(by.items(), key=lambda x: -x[1]))})")
    calls = [c for t in ts for c in t['calls']]
    print(f"  model calls {len(calls)}; tool calls {sum(c['ntools'] for c in calls)}; cache written {k(sum(c['cw'] for c in calls))};"
          f" output {k(sum(c['out'] for c in calls))}; cache read {k(sum(c['cr'] for c in calls))}")
    inside = [x for t in ts for x in t['resets'] if x > ts[0]['calls'][0]['ts']]    # a compaction inside the span: count from after it
    start = next((i for i, t in enumerate(ts) if t['calls'][0]['ts'] > max(inside)), len(ts)) if inside else 0
    if start == len(ts): print("  context: the span ends with a compaction"); return
    span = ts[start:]
    first = span[0]['before'] if span[0]['before'] is not None else span[0]['calls'][0]['ctx']
    kinds = {}
    for t in span:
        kd = 'boot' if t.get('boot') else t['kind']
        kinds[kd] = kinds.get(kd, 0) + t['after'] - (t['before'] if t['before'] is not None else t['calls'][0]['ctx'])
    where = 'before its first prompt' if span[0]['before'] is not None else 'at its first call'
    note = f", counted from {span[0]['ts'][11:19]}, after a compaction inside the span" if start else ''
    print(f"  context {k(first)} {where} -> {k(span[-1]['after'])} after its last turn ({sk(span[-1]['after'] - first)}{note}),"
          f" by kind of turn: {', '.join(f'{kd} {sk(g)}' for kd, g in sorted(kinds.items(), key=lambda x: -x[1]))}")

def main():
    a = sys.argv[1:]; opt = {}
    while a and a[0] in ('--since', '--until'): opt[a[0]] = a[1]; a = a[2:]
    sid = os.environ.get('CLAUDE_CODE_SESSION_ID') or 'fe616d40-a9c6-56d7-9da1-7168a172765d'
    path = a[0] if a else f"/root/.claude/projects/-home-user-fortress/{sid}.jsonl"
    turns, boot = turns_of(parse(path))
    now = datetime.now(timezone.utc)
    since = when(opt.get('--since', 'boot'), now); until = when(opt['--until'], now) if '--until' in opt else None
    if since == 'boot': since = ts_of(boot['ts']) if boot else datetime.min.replace(tzinfo=timezone.utc)
    shown = [t for t in turns if ts_of(t['ts']) >= since and (until is None or ts_of(t['ts']) < until)]
    print(f"Turns of {os.path.basename(path)[:8]} from {since:%Y-%m-%d %H:%M:%S} UTC" + (f" to {until:%H:%M}" if until else '') +
          ". Context = input + cache read + cache write at a model call; sizes in tokens; ~ = estimated from characters.\n")
    day = None
    for t in shown:
        d = t['ts'][:10]; stamp = t['ts'][11:19] if d == day else f"{d} {t['ts'][11:19]}"; day = d
        print(f"{stamp}  {label(t)}: \"{t['text']}\"")
        cs = t['calls']
        if not cs: print("  no model call\n"); continue
        ran = int((ts_of(t['last']) - ts_of(t['ts'])).total_seconds())
        running = ' (still running)' if t is turns[-1] and cs[-1]['stop'] == 'tool_use' else ''
        comp = ''.join(f"; compacted {'during' if x < cs[-1]['ts'] else 'after'} it at {x[11:19]}" for x in t['resets'] if x > cs[0]['ts'])
        print(f"  context {k(cs[0]['ctx'])} at the first call -> {k(cs[-1]['ctx'])} at the last ({sk(cs[-1]['ctx'] - cs[0]['ctx'])});"
              f" {len(cs)} model calls; {sum(c['ntools'] for c in cs)} tool calls; ran {ran // 60}m{ran % 60:02d}s{running}{comp}")
        pr = f"prompt {sk(cs[0]['ctx'] - t['before'])} before the first call, " if t['before'] is not None else "prompt not measured (no call before it since a compaction), "
        base = t['before'] if t['before'] is not None else cs[0]['ctx']
        print(f"  {pr}last output {sk(t['after'] - cs[-1]['ctx'])} after the last: {sk(t['after'] - base)} to the context in all")
        print(f"  cache written {k(sum(c['cw'] for c in cs))}; output {k(sum(c['out'] for c in cs))}; cache read {k(sum(c['cr'] for c in cs))}")
        top = sorted(t['results'], key=lambda r: -r.get('tok', r['chars'] / 3))[:3]
        if top:
            print("  largest results: " + '; '.join(f"{r['name']} {'~' if r.get('est', True) else ''}{k(r.get('tok', r['chars'] / 3))}"
                                                   + (f" ({r['desc']})" if r['desc'] else '') for r in top))
        print()
    summary(shown, "Total of the turns listed")
    if boot: summary([t for t in turns if ts_of(t['ts']) >= ts_of(boot['ts'])],
                     f"Since the boot at {boot['ts'][11:19]} on {boot['ts'][:10]} (the first turn after the last compaction or /clear)")

if __name__ == '__main__':
    main()
