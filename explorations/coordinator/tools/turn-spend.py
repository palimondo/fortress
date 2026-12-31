#!/usr/bin/env python3
# turn-spend.py [--short] [--since T] [--until T] [transcript.jsonl]: what each turn of the coordinating session adds to the session's own context, by source.
# A turn runs from one prompt to the next. Each message the curator typed starts one, also one typed while a turn ran, which the harness
# queues into that turn (tagged "queued"). A check-in (a scheduled task's stored prompt), a subagent's hand-back or a task notification
# starts a turn of its own only when it wakes the idle session; one that arrives while a turn runs belongs to that turn, and one that wakes
# no model call is left out (its text counts in the next turn). What started a turn is only a tag: the context is accounted by source.
# Sources: the curator's text and his images; the coordinator's own output (reasoning, replies and tool calls: each call's output tokens);
# tool results, by tool (a skill's body goes to its Skill call); workers' reports handed back; check-in and notification prompts (a
# check-in's stored prompt arrives as the ReadNotifications result, and counts here); system text the harness adds (reminders, notices,
# command output, framing); and, when the context shrinks between two calls, what the harness dropped (old thinking, cleared results).
# Measure: between two model calls the context (input + cache read + cache write) grows by the first call's output plus what came after it;
# that rest is split among what came, by characters (an image by its estimated tokens: width x height / 750 after the API's resizing).
# "~" marks a source estimated at 3 characters a token (or the part of it so estimated), where no later call measures the step: the last call, a compaction between, or a
# step that shrank (the shrinkage then goes to what the harness dropped). Each item counts in the turn where it arrives, each call's output in the
# call's turn, so a turn's sources sum to what it added, and the turns' to the span's growth.
# Per turn also: the context at its first and last model call and the growth; cache written; output; cache read; model calls; tool calls;
# the three tool results that added the most.
# --short: one line a turn, the largest growth first, and one total: about 40 tokens a turn, where the full form takes 150. It needs no tail.
# T: HH:MM (today, UTC), an ISO date-time (UTC), or "boot": the first turn after the last compaction or /clear, the default.
# The total covers the listed turns, then the turns since boot. Default transcript: the coordinating session's, by CLAUDE_CODE_SESSION_ID
# (fe616d40 if unset); its subagents' transcripts are separate files and are not read.
# Sibling of spend.py, which totals the agents' transcripts and leaves this one out: other input, and a unit (the turn) it has no use for.
import ast, base64, json, math, os, re, struct, sys
from datetime import datetime, timezone

SOURCES = ('curator text', 'curator images', 'own output', 'tool results', "workers' reports", 'check-ins and notifications',
           'system text', 'dropped by the harness')

def ts_of(s): return datetime.fromisoformat(s.replace('Z', '+00:00'))
def k(n): return f"{n/1e6:.2f}M" if abs(n) >= 1e6 else f"{n/1e3:.1f}K"
def sk(n): return ('+' if n >= 0 else '') + k(n)
def words(s, n=100):
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n].rstrip() + '…'

def image_tokens(block):
    """Tokens of an image block: width x height / 750, after the API scales the long edge to 1568 and the area to 1.15 megapixels."""
    w = h = None
    try:
        data = (block.get('source') or {}).get('data') or ''
        raw = base64.b64decode(data[:160000])
        if raw[:8] == b'\x89PNG\r\n\x1a\n': w, h = struct.unpack('>II', raw[16:24])
        elif raw[:6] in (b'GIF87a', b'GIF89a'): w, h = struct.unpack('<HH', raw[6:10])
        elif raw[:2] == b'\xff\xd8':
            i = 2
            while i + 9 < len(raw) and raw[i] == 0xFF:
                mk, n = raw[i + 1], struct.unpack('>H', raw[i + 2:i + 4])[0]
                if 0xC0 <= mk <= 0xCF and mk not in (0xC4, 0xC8, 0xCC): h, w = struct.unpack('>HH', raw[i + 5:i + 9]); break
                i += 2 + n
    except Exception: pass
    if not w or not h: return 1600
    s = min(1.0, 1568 / max(w, h)); w, h = w * s, h * s
    if w * h > 1.15e6: f = math.sqrt(1.15e6 / (w * h)); w, h = w * f, h * f
    return w * h / 750

def weight(c):
    """Characters, or for images 3 characters a token."""
    if isinstance(c, str): return len(c)
    if isinstance(c, list):
        return sum(3 * image_tokens(x) if isinstance(x, dict) and x.get('type') == 'image' else
                   len(x.get('text', '')) if isinstance(x, dict) and x.get('type') == 'text' else len(json.dumps(x)) for x in c)
    return len(json.dumps(c)) if c is not None else 0
def text_of(c):
    if isinstance(c, str): return c
    return '\n'.join(x.get('text', '') for x in c if isinstance(x, dict) and x.get('type') == 'text') if isinstance(c, list) else ''
def image_blocks(c): return [x for x in c if isinstance(x, dict) and x.get('type') == 'image'] if isinstance(c, list) else []

def prompt_kind(origin, text):
    if origin == 'human': return 'curator'
    if origin == 'peer': return 'hand-back' if '[Subagent hand-back]' in text else 'peer message'
    if origin in ('task-notification', 'task_notification'):
        if 'queued-remote-notifications' in text: return 'check-in' if 'scheduled trigger' in text else 'notifications'
        return 'task notification'
    return (origin or 'prompt').replace('_', '-')
def source_of(kind):
    return {'curator': 'curator text', 'hand-back': "workers' reports", 'peer message': "workers' reports", 'check-in': 'check-ins and notifications',
            'notifications': 'check-ins and notifications', 'task notification': 'check-ins and notifications'}.get(kind, 'system text')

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

def prompt_items(ev, kind, c):
    """A prompt's content: the curator's text and images apart, any other prompt under its source."""
    if kind == 'curator':
        ev.append(('item', 'curator text', None, len(text_of(c))))
        imgs = image_blocks(c)
        if imgs: ev.append(('item', 'curator images', None, sum(3 * image_tokens(x) for x in imgs)))
    else: ev.append(('item', source_of(kind), None, weight(c)))

def parse(path):
    """Events in file order: ('call', c), ('result', r), ('extra', tool_use_id, weight), ('item', source, None, weight), ('prompt', p), ('reset', ts)."""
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
                    if not (isinstance(x, dict) and x.get('type') == 'tool_result'): ev.append(('item', 'system text', None, weight([x]))); continue
                    name, desc = tools.get(x.get('tool_use_id'), ('?', ''))
                    res = {'tuid': x.get('tool_use_id'), 'name': name, 'desc': desc, 'w': weight(x.get('content')), 'ts': ts,
                           'source': 'tool results'}
                    if name == 'ReadNotifications':     # a check-in's stored prompt
                        res['source'] = 'check-ins and notifications'
                        m = re.search(r'--- Notification 1 of \d+[^\n]*---\n(.*)', text_of(x.get('content')), re.S)
                        if m: res['body'] = words(m.group(1), 90)
                    ev.append(('result', res))
            elif r.get('sourceToolUseID') and r.get('isMeta'):
                ev.append(('extra', r['sourceToolUseID'], weight(c)))
            elif o and not r.get('isCompactSummary'):
                txt = text_of(c); kind = prompt_kind(o, txt)
                ev.append(('prompt', {'kind': kind, 'ts': ts, 'text': first_words(kind, txt, len(image_blocks(c))), 'queued': False, 'record': True}))
                prompt_items(ev, kind, c)
            else:
                if text_of(c).lstrip().startswith('<command-name>/clear'): ev.append(('reset', ts))
                ev.append(('item', 'system text', None, weight(c)))
        elif t == 'system' and r.get('subtype') == 'compact_boundary':
            ev.append(('reset', ts))
        elif t == 'attachment':
            a = r.get('attachment') or {}
            if a.get('type') == 'queued_command':
                p = a.get('prompt')
                if isinstance(p, str) and p.startswith("[{'"):
                    try: p = ast.literal_eval(p)
                    except Exception: pass
                kind = prompt_kind((a.get('origin') or {}).get('kind'), text_of(p))
                if kind == 'curator':
                    ev.append(('prompt', {'kind': 'curator', 'ts': a.get('timestamp') or ts, 'text': first_words('curator', text_of(p), len(image_blocks(p))),
                                          'queued': True, 'record': False}))
                prompt_items(ev, kind, p)
            elif r.get('renderedRole'):
                body = a.get('content') or a.get('text') or a.get('prompt')
                ev.append(('item', 'system text', None, weight(body) if body else len(json.dumps(a)) // 2))
    return ev

def add(t, src, tok, est=False, tool=None):
    t['src'][src] = t['src'].get(src, 0) + tok
    if est: t['est'][src] = t['est'].get(src, 0) + tok
    if tool: t['tools'][tool] = t['tools'].get(tool, 0) + tok

def turns_of(ev):
    """Split the events into turns, and account each step's growth to its sources and their turns."""
    turns, cur, resets = [], None, []
    prev, items = None, []          # the last call, and what came after it: (turn, source, result or None, weight)
    def settle(nxt, first=False):
        nonlocal items
        added = nxt['ctx'] - prev['ctx'] - prev['out'] if nxt and prev else None
        total = sum(w for _, _, _, w in items)
        measured = added is not None and added > 0 and total > 0
        est_sum = 0
        for t, src, res, w in items:
            tok = added * w / total if measured else w / 3; est_sum += tok
            if res is not None: res['tok'] = tok; res['est'] = not measured
            if t is not None: add(t, src, tok, not measured, res['name'] if res is not None and src == 'tool results' else None)
            if first and t is not None and t is nxt.get('turn'): t['pre'] = t.get('pre', 0) + tok     # its prompt, before its first call
        if added is not None and not measured:      # nothing came to measure, or the context shrank: the rest is framing, or what the harness dropped
            rest = added - est_sum; owner = nxt.get('turn') or prev.get('turn')
            if owner is not None and rest: add(owner, 'dropped by the harness' if rest < 0 else 'system text', rest)
        items = []
    byid = {}
    for e in ev:
        if e[0] == 'prompt':
            p = e[1]
            idle = cur is not None and not cur['calls']
            # a prompt that came with the one before it (within 2 s, before any call) joins its turn; a later one replaces a turn that woke no call
            together = idle and p['kind'] != 'curator' and (ts_of(p['ts']) - ts_of(cur['ts'])).total_seconds() <= 2
            if cur is None or p['kind'] == 'curator' or (p['record'] and not together):
                if idle and cur['kind'] != 'curator':       # its items move to the turn that its successor wakes
                    turns.pop(); old = cur
                else: old = None
                cur = dict(p, calls=[], results=[], resets=[], last=p['ts'], src={}, est={}, tools={}); turns.append(cur)
                if old is not None: items = [(cur if t is old else t, s, r, w) for t, s, r, w in items]
        elif e[0] == 'call':
            c = e[1]; c['turn'] = cur
            if prev is not None: settle(c, cur is not None and not cur['calls'])
            else:           # the first call since a compaction: what came before it is in the context it starts from
                items = []
                if cur is not None and not cur['calls']: cur['unmeasured'] = True
            prev = c
            if cur is not None:
                cur['calls'].append(c); cur['last'] = c['end']; add(cur, 'own output', c['out'])
        elif e[0] == 'result':
            res = e[1]; byid[res['tuid']] = res; items.append((cur, res['source'], res, res['w']))
            if cur is not None:
                cur['results'].append(res)
                if 'body' in res and cur['kind'] == 'check-in' and not cur.get('stored'): cur['text'] = res['body']; cur['stored'] = True
        elif e[0] == 'extra':       # a skill's body, sent after its Skill call's result: counted in that result
            res = byid.get(e[1]); i = next((n for n, x in enumerate(items) if x[2] is res), None) if res is not None else None
            if i is not None: t, s, r, w = items[i]; items[i] = (t, s, r, w + e[2]); res['w'] += e[2]
            else: items.append((cur, 'system text', None, e[2]))
        elif e[0] == 'item':
            items.append((cur, e[1], None, e[3]))
        elif e[0] == 'reset':
            settle(None); prev = None; resets.append(e[1])
            if cur is not None: cur['resets'].append(e[1])
    settle(None)
    if cur is not None and not cur['calls'] and cur['kind'] != 'curator': turns.pop()
    turns = [t for t in turns if t['calls'] or t['kind'] == 'curator']
    boot = next((t for t in turns if t['calls'] and (not resets or t['ts'] > max(resets))), None)
    if boot: boot['boot'] = True
    return turns, boot

def when(s, now):
    if s == 'boot': return 'boot'
    if re.fullmatch(r'\d{1,2}:\d{2}', s):
        h, mi = map(int, s.split(':')); return now.replace(hour=h, minute=mi, second=0, microsecond=0)
    d = ts_of(s); return d if d.tzinfo else d.replace(tzinfo=timezone.utc)

def label(t): return t['kind'] + (', the boot' if t.get('boot') else '') + (', queued into the running turn' if t['queued'] else '')

def by_source(src, est, tools, sep='; '):
    parts = []
    for s in SOURCES:
        if s in src and round(src[s]) != 0:
            e = est.get(s, 0)
            p = f"{s} {'~' if abs(e - src[s]) < 1 else ''}{k(src[s])}"
            if s == 'tool results' and tools:
                top = sorted(tools.items(), key=lambda x: -x[1])
                p += ' (' + ', '.join(f"{n} {k(v)}" for n, v in top[:6]) + (f", {len(top) - 6} more" if len(top) > 6 else '') + ')'
            if abs(e) >= 50 and abs(e - src[s]) >= 1: p += f" (~{k(e)} of it estimated)"
            parts.append(p)
    return sep.join(parts)

def summary(ts, title):
    ts = [t for t in ts if t['calls']]
    if not ts: print(f"{title}: no model call"); return
    by = {}
    for t in ts: by[t['kind']] = by.get(t['kind'], 0) + 1
    print(f"{title}: {len(ts)} turns (started by: {', '.join(f'{kd} {n}' for kd, n in sorted(by.items(), key=lambda x: -x[1]))})")
    calls = [c for t in ts for c in t['calls']]
    print(f"  model calls {len(calls)}; tool calls {sum(c['ntools'] for c in calls)}; cache written {k(sum(c['cw'] for c in calls))};"
          f" output {k(sum(c['out'] for c in calls))}; cache read {k(sum(c['cr'] for c in calls))}")
    inside = [x for t in ts for x in t['resets'] if x > ts[0]['calls'][0]['ts']]    # a compaction inside the span: count from after it
    start = next((i for i, t in enumerate(ts) if t['calls'][0]['ts'] > max(inside)), len(ts)) if inside else 0
    if start == len(ts): print("  context: the span ends with a compaction"); return
    span = ts[start:]
    src, est, tools = {}, {}, {}
    for t in span:
        for s, v in t['src'].items(): src[s] = src.get(s, 0) + v
        for s, v in t['est'].items(): est[s] = est.get(s, 0) + v
        for n, v in t['tools'].items(): tools[n] = tools.get(n, 0) + v
    total = sum(src.values())
    # the context before the span: the first turn's first call less what the turn added before it (its prompt), when that was measured
    first = span[0]['calls'][0]['ctx'] - span[0].get('pre', 0)
    note = f", counted from {span[0]['ts'][11:19]}, after a compaction inside the span" if start else ''
    print(f"  context {k(first)} -> {k(first + total)} ({sk(total)}{note}), by source:")
    print('    ' + by_source(src, est, tools, sep='\n    '))

def main():
    a = sys.argv[1:]; opt = {}
    short = '--short' in a; a = [x for x in a if x != '--short']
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
    if short:
        for t in sorted(shown, key=lambda t: -sum(t['src'].values())):
            top = max(t['results'], key=lambda r: r.get('tok', r['w'] / 3), default=None)
            print(f"{t['ts'][5:16].replace('T', ' ')} {sk(sum(t['src'].values())):>8}  own {k(t['src'].get('own output', 0)):>6}  {label(t)}: {t['text'][:50]!r}"
                  + (f"; largest result {k(top.get('tok', top['w'] / 3))} {top['name']}" if top else ''))
        summary(shown, "Total of the turns listed"); return
    day = None
    for t in shown:
        d = t['ts'][:10]; stamp = t['ts'][11:19] if d == day else f"{d} {t['ts'][11:19]}"; day = d
        print(f"{stamp}  started by {label(t)}: \"{t['text']}\"")
        cs = t['calls']
        if not cs: print("  no model call\n"); continue
        ran = int((ts_of(t['last']) - ts_of(t['ts'])).total_seconds())
        running = ' (still running)' if t is turns[-1] and cs[-1]['stop'] == 'tool_use' else ''
        comp = ''.join(f"; compacted {'during' if x < cs[-1]['ts'] else 'after'} it at {x[11:19]}" for x in t['resets'] if x > cs[0]['ts'])
        print(f"  context {k(cs[0]['ctx'])} at the first call -> {k(cs[-1]['ctx'])} at the last ({sk(cs[-1]['ctx'] - cs[0]['ctx'])});"
              f" {len(cs)} model calls; {sum(c['ntools'] for c in cs)} tool calls; ran {ran // 60}m{ran % 60:02d}s{running}{comp}")
        unmeasured = ' (its prompt not measured: no call before it since a compaction)' if t.get('unmeasured') else ''
        print(f"  added {sk(sum(t['src'].values()))} in all{unmeasured}: {by_source(t['src'], t['est'], t['tools'])}")
        print(f"  cache written {k(sum(c['cw'] for c in cs))}; output {k(sum(c['out'] for c in cs))}; cache read {k(sum(c['cr'] for c in cs))}")
        top = sorted(t['results'], key=lambda r: -r.get('tok', r['w'] / 3))[:3]
        if top:
            print("  largest results: " + '; '.join(f"{r['name']} {'~' if r.get('est', True) else ''}{k(r.get('tok', r['w'] / 3))}"
                                                   + (f" ({r['desc']})" if r['desc'] else '') for r in top))
        print()
    summary(shown, "Total of the turns listed")
    if boot: summary([t for t in turns if ts_of(t['ts']) >= ts_of(boot['ts'])],
                     f"Since the boot at {boot['ts'][11:19]} on {boot['ts'][:10]} (the first turn after the last compaction or /clear)")

if __name__ == '__main__':
    main()
