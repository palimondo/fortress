#!/usr/bin/env python3
"""Write his-words.md, page-comments.md and coordinator-words.md from the three lists of passages and the transcripts:
build.py [--check]. With --check it writes nothing and exits 1 if a file on disk differs. Every passage is copied
out of the message or the comment that stands at its time, so a passage whose words are not there stops the run.
Run it as python3 build.py, beside transcript.py; it reads about 700 MB of transcripts, in a minute or two."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import transcript

HEAD = """<!-- The curator's messages on the climb batch workflow from 2026-08-21 to 2026-12-23, in order of time, each with its UTC time, its session and the coordinator's answer in a line or two: the evidence of ../../01-words-and-choices.md, which cites them by their times. Written by build.py from passages.txt and the transcripts; do not edit by hand. -->

# His words on the workflow, in order

The words in the quote blocks are his, copied by a program from the transcripts, with the slips of his dictation left as they stand. `[…]` marks a cut. The line under each is a summary of the coordinator's answer, with the UTC time of that answer; words in quotation marks there are the coordinator's.

Sessions: **A** is `bdff267d-67dc-5bb9-b970-8c3dfaa634b6`, **B** is `fe616d40-a9c6-56d7-9da1-7168a172765d`. `python3 transcript.py show TIME` prints a message whole, with the answer after it; its header says where each month's transcript is.
"""

PAGE = """<!-- The curator's comments on published pages that bear on the climb batch workflow, 2026-10-06 to 2026-11-23, each with its UTC time and the answer in a line or two: the evidence of ../../01-words-and-choices.md. Written by build.py from page-passages.txt and the transcripts; do not edit by hand. -->

# His comments on the pages

The curator reads the skills and other texts as published pages and comments on them there. These comments are no chat messages, so a search of the messages does not find them: they stand in the transcripts only inside the results of the tool that reads a page's comments. All are of session **B**, `fe616d40-a9c6-56d7-9da1-7168a172765d`. `python3 transcript.py comments REGEX` prints them whole. The words in the quote blocks are his, copied by a program.
"""

COORD = """<!-- The coordinating session's own messages to the curator that ../../01-words-and-choices.md quotes, 2026-09-17 to 2026-12-23, each with its UTC time and what it bears on. Written by build.py from coordinator-passages.txt and the transcripts; do not edit by hand. -->

# What the coordinator told him

The words in the quote blocks are the coordinator's, copied by a program. The sessions A and B are those of `his-words.md`, which holds the shorter answers in a line each.
"""

def squash(s): return re.sub(r'\s+', ' ', s)

def blocks(name):
    b = None
    for l in open(os.path.join(H, name), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('#'): continue
        if l[0] == '@':
            if b: yield b
            t, s = l[1:].split('|', 1); b = [t.strip(), s.strip(), [], '']
        elif l[0] == '=': b[2].append(l[1:].strip())
        elif l[0] == '>': b[3] = l[1:].strip()
    if b: yield b

def write(name, passages, head, rows, label='Answer'):
    """rows: (time, session, text) of each message or comment."""
    out, bad, n = [head], 0, 0
    for n, (t, subject, parts, answer) in enumerate(blocks(passages), 1):
        m = [r for r in rows if r[0].startswith(t)]
        if parts != ['ALL']:                # several comments can stand in one minute
            a = squash(parts[0].split('~~')[0]).strip()
            m = [r for r in m if a in squash(r[2])] or m
        if not m: print('NO MESSAGE', t); bad += 1; continue
        full, got, at = squash(m[0][2]).strip(), [], 0
        for p in parts:
            if p == 'ALL': got.append(full); at = len(full); continue
            a, b = [squash(x).strip() for x in p.split('~~')] if '~~' in p else (squash(p), squash(p))
            i = full.find(a, at); j = full.find(b, i) if i >= 0 else -1
            if i < 0 or j < 0: print('NOT FOUND', t, p); bad += 1; continue
            got.append(('[…] ' if i > at else '') + full[i:j + len(b)]); at = j + len(b)
        q = ' '.join(got) + (' […]' if at < len(full) else '')
        out.append(f'\n**{m[0][0][:10]} {m[0][0][11:19]}** · session {m[0][1]} · {subject}\n\n> {q}\n\n{label}: {answer}\n')
    s, f = '\n'.join(out), os.path.join(H, name)
    if bad: sys.exit(f'{name}: {bad} problems, not written')
    if '--check' in sys.argv:
        if open(f, encoding='utf-8').read() != s: sys.exit(f'{name} differs')
    else: open(f, 'w', encoding='utf-8').write(s)
    print(name, n)

if __name__ == '__main__':
    write('his-words.md', 'passages.txt', HEAD, [(t, s, x) for t, s, w, x in transcript.load() if w == 'his'])
    write('page-comments.md', 'page-passages.txt', PAGE, [(t, 'B', x) for t, x in transcript.comments()])
    write('coordinator-words.md', 'coordinator-passages.txt', COORD, [(t, s, x) for t, s, w, x in transcript.load() if w != 'his'],
          'Bears on')
