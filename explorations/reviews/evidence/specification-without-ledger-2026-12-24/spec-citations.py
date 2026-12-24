#!/usr/bin/env python3
"""The citations of Specification/ by line in the live texts, and where each cited line stands after a change of the text.

usage, from the root of a tree:  spec-citations.py OLD [NEW] [--apply]

OLD is a commit before the change, NEW a commit after it (default: the working tree). It prints one line for each citation
whose line moved: file, line, the entry or row, the citation, the new lines. CUT marks a line that the change rewrote or
removed: read the passage and cite its section instead. A citation that was already wrong at OLD stays wrong: the tool moves
lines, it does not judge them.

--apply writes the new lines into the texts outside FACTS.md, POSITIONS.md and the ledger, and never a CUT one. Those three are
written with record.py and ledger.py only.
"""
import os
import re
import subprocess
import sys

args = [a for a in sys.argv[1:] if a != '--apply']
apply = '--apply' in sys.argv
if not args:
    sys.exit(__doc__)
old, new = args[0], args[1] if len(args) > 1 else None

LIVE = ('.claude/skills', 'CLAUDE.md', 'explorations/coordinator/FACTS.md', 'explorations/coordinator/POSITIONS.md',
        'explorations/coordinator/PLAN.md', 'explorations/coordinator/review-queue.md', 'explorations/coordinator/map',
        'explorations/coordinator/batch-roles', 'explorations/fortress-gap-ledger.md', 'ProjectFortress', 'Library', 'SpecData')
BY_TOOL = ('FACTS.md', 'POSITIONS.md', 'fortress-gap-ledger.md')
CITE = re.compile(r'(?<![\w.-])((?:Specification/)?((?:[a-z-]+/)*[\w.-]+\.tex)):(\d+(?:-\d+)?(?:, ?\d+(?:-\d+)?)*)')


def git(*a):
    return subprocess.run(('git',) + a, capture_output=True, check=True).stdout.decode('utf-8', 'replace')


def line_map(path):
    """A function from a line at OLD to its line at NEW, None for a line that the change rewrote; and whether PATH changed."""
    hunks = []
    diff = git('diff', '-U0', old, *([new] if new else []), '--', path)
    for m in re.finditer(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', diff, re.M):
        hunks.append((int(m[1]), int(m[2] or 1), int(m[3]), int(m[4] or 1)))

    def f(n):
        off = 0
        for a, b, c, d in hunks:
            if b == 0:
                if n > a:
                    off = (c + d) - (a + 1)
                continue
            if n < a:
                break
            if n < a + b:
                return None
            off = (c + d) - (a + b)
        return n + off
    return f, bool(hunks)


tex = [p for p in git('ls-tree', '-r', '--name-only', old, 'Specification').split('\n') if p.endswith('.tex')]
by_name = {}
for p in tex:
    by_name.setdefault(os.path.basename(p), []).append(p)
maps = {}
count = cut = 0
for path in [p for p in git('ls-files', *LIVE).split('\n') if p]:
    try:
        text = open(path, encoding='utf-8').read()
    except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
        continue
    if '.tex:' not in text:
        continue
    lines = text.split('\n')
    for i, line in enumerate(lines):
        def moved(m):
            global count, cut
            before = line[max(0, m.start() - 26):m.start()] + m[0]
            if 'Specification-1.0-frozen/' in before or 'Documentation/' in before:
                return m[0]
            full = 'Specification/' + m[2]
            if full not in tex:
                named = by_name.get(os.path.basename(m[2]), [])
                if '/' in m[2] or len(named) != 1:
                    return m[0]
                full = named[0]
            if full not in maps:
                maps[full] = line_map(full)
            f, changed = maps[full]
            if not changed:
                return m[0]
            to = re.sub(r'\d+', lambda n: str(f(int(n[0])) or 'CUT'), m[3])
            if to == m[3]:
                return m[0]
            count += 1
            entry = re.match(r'- ([FP]-\d+)|\| *(\d+) *\|', line)
            tag = (entry[1] or 'R-' + entry[2]) if entry else ''
            print('\t'.join((path, str(i + 1), tag, m[0], '-> ' + to)))
            if 'CUT' in to:
                cut += 1
                return m[0]
            return m[1] + ':' + to
        fresh = CITE.sub(moved, line)
        if apply and fresh != line and not path.endswith(BY_TOOL):
            lines[i] = fresh
    if apply and '\n'.join(lines) != text:
        open(path, 'w', encoding='utf-8').write('\n'.join(lines))
print('%d citations moved, %d of them at a line that the change rewrote' % (count, cut), file=sys.stderr)
