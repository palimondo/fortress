#!/usr/bin/env python3
"""Print one item of a transcript verbatim, bounded.

usage: view.py FILE LINE [--chars N] [--offset K] [--find REGEX [--context N]]

FILE is a transcript (a .jsonl file, whole path, or a path relative to
/root/.claude/projects/-home-user-fortress/, or just the name agent-XXXX.jsonl,
which is searched under the subagents folder) or any other file (then LINE is
a text line). LINE is the 1-based number of the JSON line. Each block of the
line is printed in turn with its kind (text, tool_use, tool_result, or the
string content of a user message) and its time. Default bound: 4000 characters.
--offset skips the first K characters of the printed text; --find prints only
the windows around matches of REGEX (--context characters each side, 300).
"""
import argparse, glob, json, os, re, sys

PROJ = '/root/.claude/projects/-home-user-fortress'
REPO = '/home/user/fortress'

def resolve(f):
    for base in ('', PROJ + '/', REPO + '/'):
        if os.path.isfile(base + f):
            return base + f
    hits = glob.glob(PROJ + '/*/subagents/**/' + os.path.basename(f), recursive=True)
    if hits:
        return hits[0]
    sys.exit('file not found: ' + f)

def flat(x):
    if isinstance(x, str):
        return x
    if isinstance(x, list):
        return '\n'.join(flat(y) for y in x)
    if isinstance(x, dict):
        if 'text' in x and isinstance(x['text'], str):
            return x['text']
        return '\n'.join('%s: %s' % (k, flat(v)) for k, v in x.items())
    return str(x)

def blocks(d):
    m = d.get('message')
    if not m:
        return [('record ' + str(d.get('type')), json.dumps(d)[:2000])]
    c = m['content']
    if isinstance(c, str):
        return [('string content of a ' + d['type'] + ' message', c)]
    out = []
    for b in c:
        t = b.get('type')
        if t == 'text':
            out.append(('text', b['text']))
        elif t == 'thinking':
            out.append(('thinking', b.get('thinking', '')))
        elif t == 'tool_use':
            out.append(('tool_use ' + b.get('name', ''), flat(b.get('input'))))
        elif t == 'tool_result':
            out.append(('tool_result', flat(b.get('content'))))
        else:
            out.append((str(t), flat(b)))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('line', type=int)
    ap.add_argument('--chars', type=int, default=4000)
    ap.add_argument('--offset', type=int, default=0)
    ap.add_argument('--find'); ap.add_argument('--context', type=int, default=300)
    a = ap.parse_args()
    p = resolve(a.file)
    with open(p, 'rb') as fh:
        for i, l in enumerate(fh, 1):
            if i == a.line:
                break
        else:
            sys.exit('no such line')
    if not p.endswith('.jsonl'):
        print(l.decode('utf8', 'replace')[a.offset:a.offset + a.chars].rstrip('\n'))
        return
    d = json.loads(l)
    print('## %s line %d  %s  type=%s' % (os.path.basename(p), a.line, d.get('timestamp', ''), d.get('type')))
    budget = a.chars
    for kind, s in blocks(d):
        print('-- %s (%d chars)' % (kind, len(s)))
        if a.find:
            for m in re.finditer(a.find, s, re.I):
                if budget <= 0: break
                w = s[max(0, m.start() - a.context): m.end() + a.context]
                w = w[:budget]; budget -= len(w)
                print('   ...' + w + '...')
            continue
        s2 = s[a.offset:a.offset + budget]
        budget -= len(s2)
        print(s2)
        if len(s) - a.offset > len(s2):
            print('[... %d more chars; use --offset/--chars]' % (len(s) - a.offset - len(s2)))
        if budget <= 0:
            break

main()
