#!/usr/bin/env python3
"""Each turn of the coordinating session, for explorations/reviews/clone-hook-2026-12-25.md.

    python3 -I turns.py <session>.jsonl <from, UTC> <end, UTC> [--json]

It runs count.py of the study of 2026-12-24 for its numbers (same turns, same shares), and adds what that one leaves
out: who started the turn, each call, each stop of the hook, each "no-clone:" with its reason, and each clone. It changes
nothing. A turn runs from the first call after a reply without tool calls to the next such reply; boots are marked."""
import contextlib, io, json, os, re, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
JSON = '--json' in sys.argv
T, FROM, END = sys.argv[1:4]
sys.argv = ['count.py', T, END]
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(HERE + '/../../copy-practice-2026-12-24/evidence/count.py')
ctx, outputs, tool, by_tool, copies, text = (g[k] for k in ('ctx', 'outputs', 'tool', 'by_tool', 'copies', 'text'))

def record(s):      # as in the hook of 87dbe68600
    return bool(re.search(r"""(^|[\s'"=:/])(explorations/(coordinator/|\S*\.md\b)|\.claude/skills/)""", s)
                and not re.search(r'\.jsonl|\.log\b|workbench\.py|transcripts', s))


def counts(n, i):   # does the hook count this call?
    if n not in 'Bash Read NotebookEdit Glob Grep WebFetch WebSearch ArtifactComments ArtifactData'.split(): return False
    c = i.get('command') or ''
    if n == 'Bash':
        return not (len(c) > 1000 or record(c) or re.search(r"""coordinator/tools/|batch[0-9]+[a-z]?/check\.sh|workbench\.py (--at|--sum)|\bgit (-C \S+ )?(add|commit|push)\b|<<-?\s*["']?\w""", c))
    return not record(i.get('file_path') or i.get('path') or '')


said, stop, size, ids = {}, {}, {}, {}      # curator's words by time; stops and result sizes by call; uuid by message id
for d in g['lines'](T):
    ts = d.get('timestamp') or ''
    if not FROM <= ts < END: continue
    if d.get('type') == 'assistant': ids.setdefault(d['message']['id'], d['uuid'])
    kind = (d.get('origin') or {}).get('kind') if isinstance(d.get('origin'), dict) else None
    if d.get('type') == 'user' and not isinstance(d['message']['content'], str):
        for b in d['message']['content']:
            if b.get('type') == 'tool_result':
                s = text(b.get('content')); size[b['tool_use_id']] = len(s)
                if b.get('is_error') and re.search('stopped once, as the curator|Stopped with the call', s): stop[b['tool_use_id']] = s
    if d.get('type') == 'user' and kind == 'human': said[ts] = (d['uuid'], text(d['message']['content']))
    at = d.get('attachment') or {}
    if at.get('type') == 'queued_command' and (at.get('origin') or {}).get('kind') == 'human':
        said[ts] = (d['uuid'], ''.join(text(x.get('content')) for x in d.get('rendered') or []) or text(at.get('prompt')))

out = []
for w in g['windows']:
    booted, boot, turn = False, True, None
    for p, c in zip([None] + w[:-1], w):
        if p is None: got, inp = 0, c['inp']
        else: got, inp = ctx(c['u']) - ctx(p['u']) - p['u']['output_tokens'], c['inp']
        chars = sum(x[2] for x in inp) or 1
        turn = turn or dict(t=c['ts'], id=ids.get(next((k for k, v in g['byid'].items() if v is c), ''), '')[:13], boot=boot, said=[], other=[],
                            calls=[], looks=0, nlooks=0, grew=0, commands=0, ctx=ctx(c['u']), reply='')
        for k, ts, n, ref in inp:
            v = got * n / chars
            if k == 'own reading':
                turn['looks'] += v; turn['nlooks'] += 1
                for x in turn['calls']:
                    if x['id'] == ref: x['tok'] = round(v)
            elif k == 'curator':
                if ref != 'image': turn['said'].append((ts, *(said.get(ts) or ('?', '?'))))
            elif k in ('copies: answers', 'workers: reports', 'notices'): turn['other'].append((k, round(v)))
        turn['grew'] += got + c['u']['output_tokens']; turn['commands'] += outputs(c)['own commands and edits']
        for n, ref, s in c['blocks']:
            if n == 'text': turn['reply'] = s
            else:
                i = tool[ref][1]; m = re.search(r'\bno-(?:clone|copy): *(\w[^\n"\']*)', i.get('command', '')) if n == 'Bash' else None
                turn['calls'].append(dict(id=ref, name=n, ts=c['ts'], what=(i.get('description') or i.get('file_path') or i.get('skill') or json.dumps(i, ensure_ascii=False))[:140],
                    clone=ref in by_tool, stop=ref in stop, counts=counts(n, i), own=m and m[1].strip(), tok=0, cmd=i.get('command') or ''))
        booted |= any('positions-facts' in s for n, _, s in c['blocks'] if n != 'text')
        if all(n == 'text' for n, _, _ in c['blocks']):
            turn['end'] = c['ts']
            if turn['t'] >= FROM: out.append(turn)
            if booted: boot = False
            turn = None
    if turn and turn['t'] >= FROM: turn['end'] = w[-1]['ts']; out.append(turn)

if JSON: json.dump(out, sys.stdout, ensure_ascii=False)
else:
    for t in out:
        print(f"\n## {t['t'][5:19]} to {t['end'][11:19]} {t['id']}{' BOOT' if t['boot'] else ''} context {t['ctx'] / 1000:.0f}K, looks {t['nlooks']}, read {t['looks'] / 1000:.1f}K, commands {t['commands'] / 1000:.1f}K, grew {t['grew'] / 1000:.1f}K")
        for ts, u, s in t['said']: print(f"  CURATOR {ts[11:19]} {u[:13]}: {s[:300]!r}")
        for k, v in t['other']: print(f"  {k} {v / 1000:.1f}K")
        for x in t['calls']:
            print(f"  {x['ts'][11:19]} {'CLONE ' if x['clone'] else 'STOP ' if x['stop'] else ''}{x['name']}: {x['what'][:110]} [{x['tok'] / 1000:.1f}K]" + (f"  NO-CLONE: {x['own'][:160]}" if x['own'] else ''))
        print('  REPLY:', re.sub(r'\s+', ' ', t['reply'])[:260])
