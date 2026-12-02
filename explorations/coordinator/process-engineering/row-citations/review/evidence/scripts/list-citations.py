#!/usr/bin/env python3
"""List every row citation that the rewrite replaced between a base and a branch.

usage: list-citations.py --repo WORKTREE --base BASE --branch BRANCH --out LIST.jsonl [--tools DIR]

Each place is taken from the diff's hunks (git diff -U0 BASE BRANCH), not by line number alone: within a
hunk, the old lines are parsed with the rewrite's own parser (citations.py, from --tools, by default the
base's copy, read out of git into a temporary folder) on the old file's whole text, and the hunk is walked
left to right: the text between citations must be equal on both sides, and each citation is either
unchanged or written as the rewrite writes it. A hunk that this walk does not explain is listed in
LIST.unexplained.tsv (the history files' appended blocks are expected there).

One JSON object per line, in diff order:
  id          c000001, ...
  file        the path
  old_line    line of the citation's start in the base's file (1-based)
  old_col     its column there (0-based, in characters)
  new_line    line of its start in the branch's file
  new_col     its column there
  old         the old text (may hold a line break the rewrite removed: "ledger row\\n41")
  new         the new text
  new_lines   the branch's lines that the new text spans, joined by \\n (the revert script checks them)
  form        the citation's form, as citations.py names it
  before      up to 200 characters of the old text before the citation
  after       up to 200 characters of the old text after it
"""

import argparse
import bisect
import json
import os
import re
import subprocess
import sys
import tempfile

WINDOW = 200


def git(repo, *args, binary=False):
    out = subprocess.run(['git', '-C', repo] + list(args), check=True, stdout=subprocess.PIPE).stdout
    return out if binary else out.decode('utf-8', 'surrogateescape')


class Blobs:
    """git cat-file --batch, one process for every read."""
    def __init__(self, repo):
        self.p = subprocess.Popen(['git', '-C', repo, 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def text(self, rev, path):
        self.p.stdin.write(('%s:%s\n' % (rev, path)).encode('utf-8', 'surrogateescape'))
        self.p.stdin.flush()
        head = self.p.stdout.readline().decode()
        if head.endswith('missing\n'):
            return None
        size = int(head.split()[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        try:
            return data.decode('utf-8')
        except UnicodeDecodeError:
            return None


def load_tools(repo, base, tools):
    """citations.py and the ledger's known rows, as the rewrite saw them at the base."""
    if tools is None:
        tools = tempfile.mkdtemp(prefix='rowcite-tools-')
        for name in ('citations.py', 'ledger.py'):
            with open(os.path.join(tools, name), 'w', encoding='utf-8') as fh:
                fh.write(git(repo, 'show', '%s:explorations/coordinator/tools/%s' % (base, name)))
    sys.path.insert(0, tools)
    import citations as C
    import ledger as L
    path = os.path.join(tempfile.mkdtemp(prefix='rowcite-ledger-'), 'ledger.md')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(git(repo, 'show', '%s:%s' % (base, L.LEDGER_REL)))
    known = {r.num for r in L.Ledger(path).rows}
    return C, known


HUNK = re.compile(r'^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@')


def hunks(repo, base, branch):
    """{path: [(old_start, old_count, new_start, new_count)]} from git diff -U0."""
    out, cur = {}, None
    p = subprocess.Popen(['git', '-C', repo, 'diff', '-U0', '--no-color', '--no-renames', '--no-ext-diff', base, branch],
                         stdout=subprocess.PIPE)
    for raw in p.stdout:
        line = raw.decode('utf-8', 'surrogateescape')
        if line.startswith('diff --git '):
            cur = None
        elif line.startswith('+++ '):
            path = line[4:].rstrip('\n')
            if path.startswith('"'):
                path = path[1:-1].encode('latin-1', 'backslashreplace').decode('unicode_escape').encode('latin-1').decode('utf-8')
            cur = path[2:] if path.startswith('b/') else None
            if cur:
                out.setdefault(cur, [])
        elif cur and line.startswith('@@'):
            m = HUNK.match(line)
            a, n, b, k = int(m.group(1)), int(m.group(2) or 1), int(m.group(3)), int(m.group(4) or 1)
            out[cur].append((a, n, b, k))
    p.wait()
    return out


def line_starts(text):
    return [0] + [m.end() for m in re.finditer('\n', text)]


def offset(starts, text, line, count):
    """Offset of the start of 1-based line `line` (for count 0, of the line after it), and of the end of its hunk."""
    if count == 0:
        i = line  # an insertion after line `line`: the hunk is empty, at the start of the next line
        at = starts[i] if i < len(starts) else len(text)
        return at, at
    a = starts[line - 1]
    b = starts[line - 1 + count] if line - 1 + count < len(starts) else len(text)
    return a, b


def walk(C, known, old, new, oa, ob, na, nb, cites):
    """The citations of old[oa:ob] that new[na:nb] replaces, as (cite, j) with j the new offset, or None if the
    hunk is not explained by citations alone."""
    i, j, out = oa, na, []
    for c in cites:
        if c.start < oa:
            continue
        if c.start >= ob or c.end > ob:
            break
        lit = old[i:c.start]
        if new[j:j + len(lit)] != lit:
            return None
        j += len(lit)
        i = c.start
        o = old[c.start:c.end]
        rw = C.rewritten(c, old, known)
        if not c.left and rw != o and new.startswith(rw, j) and j + len(rw) <= nb:
            out.append((c, j, rw))
            j += len(rw)
        elif new.startswith(o, j):
            j += len(o)
        else:
            return None
        i = c.end
    if old[i:ob] != new[j:nb]:
        return None
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--base', required=True)
    ap.add_argument('--branch', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--tools')
    a = ap.parse_args(argv)
    base = git(a.repo, 'rev-parse', a.base).strip()
    branch = git(a.repo, 'rev-parse', a.branch).strip()
    C, known = load_tools(a.repo, base, a.tools)
    blobs = Blobs(a.repo)
    hs = hunks(a.repo, base, branch)
    n, unexplained, files_with = 0, [], 0
    with open(a.out, 'w', encoding='utf-8') as fh:
        for path in sorted(hs):
            old, new = blobs.text(base, path), blobs.text(branch, path)
            if old is None or new is None:
                unexplained.append((path, 0, 0, 'added, removed or not text'))
                continue
            cites = C.parse_rows(old, known)
            os_, ns_ = line_starts(old), line_starts(new)
            found = 0
            for (al, ac, bl, bc) in hs[path]:
                oa, ob = offset(os_, old, al, ac)
                na, nb = offset(ns_, new, bl, bc)
                got = walk(C, known, old, new, oa, ob, na, nb, cites)
                if got is None or not got:
                    unexplained.append((path, al, bl, 'hunk -%d,%d +%d,%d not explained by its citations' % (al, ac, bl, bc)))
                    continue
                for c, j, rw in got:
                    n += 1
                    found += 1
                    ol = bisect.bisect_right(os_, c.start) - 1
                    nl = bisect.bisect_right(ns_, j) - 1
                    nl_end = bisect.bisect_right(ns_, j + len(rw)) - 1
                    nlines = new[ns_[nl]:(ns_[nl_end + 1] - 1) if nl_end + 1 < len(ns_) else len(new)]
                    rec = {
                        'id': 'c%06d' % n, 'file': path,
                        'old_line': ol + 1, 'old_col': c.start - os_[ol],
                        'new_line': nl + 1, 'new_col': j - ns_[nl],
                        'old': old[c.start:c.end], 'new': rw, 'new_lines': nlines, 'form': c.form,
                        'before': old[max(0, c.start - WINDOW):c.start], 'after': old[c.end:c.end + WINDOW],
                    }
                    fh.write(json.dumps(rec, ensure_ascii=False) + '\n')
            if found:
                files_with += 1
    with open(a.out + '.unexplained.tsv', 'w', encoding='utf-8') as fh:
        fh.write('file\told_line\tnew_line\twhy\n')
        for row in unexplained:
            fh.write('%s\t%d\t%d\t%s\n' % row)
    print('list-citations: %d citations replaced in %d files, %s..%s; %d hunks unexplained (%s)'
          % (n, files_with, base[:9], branch[:9], len(unexplained), a.out + '.unexplained.tsv'))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
