#!/usr/bin/env python3
"""The curator's typed messages and the coordinator's answers, read from the session transcripts.

  transcript.py extract OUT.json          write every typed message and every answer, in order of time
  transcript.py show TIME [N]             print the curator's message of that UTC time (a prefix such as
                                          2026-09-17T15:10) whole, and the N answers after it (default 1)
  transcript.py find REGEX [FROM] [TO]    print the time and the words around each hit in his messages
  transcript.py comments REGEX            print each comment of his on a published page that holds the words
  transcript.py report ID                 print the launch text and the final report of the worker with that id

The sources, read from the repository's own git and from the live session's file:
  A  bdff267d-67dc-5bb9-b970-8c3dfaa634b6, 2026-08-18 to 2026-09-17: branch origin/transcripts
  B  fe616d40-a9c6-56d7-9da1-7168a172765d, 2026-09-08 to today: branch origin/transcripts-blinded, in three
     folders of its current tree, and, for 2026-11-07 to 2026-12-06, in the commit e7b6ece3f9 of that branch,
     since the current tree does not hold that month
A message counts as his only if the harness marks it as typed, or, before that mark existed, if it carries no
marker of the harness: a hook, a task notification, a summary of a compaction or an agent's message is left out.
His comments on a published page are no messages: they stand in the results of the tool that reads a page's
comments, under "[the user (owner), ... TIME]", and "comments" finds them there.
Set FORTRESS_REPO if the repository is not at /home/user/fortress.
"""
import json, os, re, subprocess, sys

REPO = os.environ.get('FORTRESS_REPO', '/home/user/fortress')
P = 'projects/-home-user-fortress/'
A, B = 'bdff267d-67dc-5bb9-b970-8c3dfaa634b6', 'fe616d40-a9c6-56d7-9da1-7168a172765d'
LIVE = f'/root/.claude/projects/-home-user-fortress/{B}.jsonl'
SOURCES = [('A', 'origin/transcripts', f'{P}{A}.jsonl.parts/'),
           ('B', 'origin/transcripts-blinded', f'{P}{B}.until-2026-10-08T15-41.jsonl.parts/'),
           ('B', 'origin/transcripts-blinded', f'{P}{B}.until-2026-11-07T23-09.jsonl.parts/'),
           ('B', 'e7b6ece3f9', f'{P}{B}.jsonl.parts/'),
           ('B', 'origin/transcripts-blinded', f'{P}{B}.jsonl.parts/')]
NOT_HIS = re.compile(r'^\s*(<system-reminder|<task-notification|<local-command|<command-|\[Request interrupted|'
                     r'This session is being continued|Stop hook feedback|<agent-message|Caveat:|<bash-|<webhook|'
                     r'<wake|<github|<teammate|<cross-session|Another Claude session|\[SYSTEM NOTIFICATION)')

def git(*a):
    return subprocess.run(['git', '-C', REPO, *a], capture_output=True, text=True, check=True).stdout

def lines():
    for s, ref, folder in SOURCES:
        for path in git('ls-tree', '--name-only', ref, folder).split():
            for l in git('show', f'{ref}:{path}').splitlines():
                yield s, l
    if os.path.exists(LIVE):
        for l in open(LIVE):
            yield 'B', l

def text(content):
    if isinstance(content, str):
        return content
    return '\n'.join(x.get('text', '[image]') for x in content if x.get('type') in ('text', 'image'))

def records():
    his, answers, seen = [], [], set()
    for s, l in lines():
        try:
            o = json.loads(l)
        except ValueError:
            continue
        t, ty = o.get('timestamp'), o.get('type')
        if not t or o.get('isSidechain'):
            continue
        if ty == 'assistant':
            for b in o['message'].get('content', []):
                if isinstance(b, dict) and b.get('type') == 'text' and b['text'].strip():
                    k = (t, b['text'][:80])
                    if k not in seen:
                        seen.add(k); answers.append((t, s, 'answer', b['text']))
            continue
        x = None
        if ty == 'user' and not o.get('isMeta') and not o.get('isCompactSummary'):
            if (o.get('origin') or {'kind': 'human'}).get('kind') != 'human':
                continue
            c = o['message']['content']
            if not isinstance(c, str) and any(y.get('type') == 'tool_result' for y in c):
                continue
            x = text(c)
        elif ty == 'attachment' and o.get('attachment', {}).get('type') == 'queued_command':
            a = o['attachment']
            if a.get('commandMode') in (None, 'prompt') and not a.get('isMeta') and \
               (a.get('origin') or {'kind': 'human'}).get('kind') == 'human':
                x = text(a.get('prompt'))
        elif ty == 'queue-operation' and o.get('operation') == 'enqueue' and isinstance(o.get('content'), str):
            x = o['content']
        if x and not NOT_HIS.match(x):
            his.append((t, s, 'his', x))
    his.sort()
    out, day = [], {}
    for r in his:                       # one message can stand twice: when it was queued and when it was read
        k = re.sub(r'\s+', ' ', r[3])[:300]
        if day.get(k) != r[0][:10]:
            day[k] = r[0][:10]; out.append(r)
    return sorted(out + answers)

def comments():
    """(time, text) of each comment of his on a page, from the tool results that hold them, once each."""
    out = {}
    for _, l in lines():
        if 'the user (owner)' not in l:
            continue
        try:
            c = json.loads(l).get('message', {}).get('content')
        except (ValueError, AttributeError):
            continue
        for r in c if isinstance(c, list) else []:
            if r.get('type') != 'tool_result':
                continue
            x = text(r.get('content') or '')
            for m in re.finditer(r'\[the user \(owner\)[^\]]*?(\d{4}-\d\d-\d\dT\d\d:\d\d)[^\]]*\]\n((?:\s+[0-9a-f]{8}\|.*\n?)+)', x):
                body = ' '.join(re.sub(r'^\s+[0-9a-f]{8}\|\s?', '', y) for y in m.group(2).splitlines())
                out.setdefault((m.group(1), re.sub(r'\s+', ' ', body).strip()), 1)
    return sorted(out)

def report(agent):
    """The texts of session B that hold a worker's launch and its final report, by the worker's id."""
    for _, l in lines():
        if agent not in l:
            continue
        o = json.loads(l)
        c = (o.get('message') or {}).get('content')
        if o.get('type') == 'user' and isinstance(c, str) and '[Subagent hand-back]' in c:
            print(f"[{o['timestamp']} final report]\n{c}\n")

def load():
    cache = os.environ.get('TRANSCRIPT_JSON')
    if cache and os.path.exists(cache):
        return [tuple(r) for r in json.load(open(cache))]
    return records()

if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, arg = sys.argv[1:3]
    if cmd == 'comments':
        for t, x in comments():
            if re.search(arg, x, re.I):
                print(f'[{t} page comment] {x}\n')
        sys.exit()
    if cmd == 'report':
        report(arg); sys.exit()
    R = load()
    if cmd == 'extract':
        json.dump(R, open(arg, 'w'), ensure_ascii=False); print(len(R), 'records')
    elif cmd == 'show':
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        for i, r in enumerate(R):
            if r[2] == 'his' and r[0].startswith(arg):
                print(f'[{r[0]} session {r[1]} his]\n{r[3]}\n')
                for q in [q for q in R[i + 1:] if q[2] == 'answer'][:n]:
                    print(f'[{q[0]} answer]\n{q[3]}\n')
                break
    elif cmd == 'find':
        a, b = (sys.argv[3:] + ['', '9'])[:2] if len(sys.argv) > 3 else ('', '9')
        for t, s, w, x in R:
            if w == 'his' and a <= t <= b:
                for m in re.finditer(arg, x, re.I):
                    print(f"[{t[:19]} {s}] {x[max(0, m.start()-150):m.end()+150]!r}")
