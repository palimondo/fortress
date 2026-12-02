#!/usr/bin/env python3
"""Put back the old text of each replaced row citation that the review marked `revert`.

usage: revert-citations.py --repo WORKTREE --list LIST.jsonl --verdicts DIR_OR_FILE... [--dry-run] [--keep-going]

Verdict files: one line per id, tab-separated, `ID<TAB>keep|revert|unsure<TAB>REASON`; a last line DONE; a
DIR takes every *.tsv in it. An id marked twice with different verdicts stops the script.

Each `revert` is found by the list's file, its line on the branch (new_line) and its column (new_col):
the branch's lines that the new text spans must still read as the list recorded them (new_lines), and the
new text must stand at that column; else the place is refused. The old text goes back, with the line break
that the rewrite removed where the citation ran over two lines ("ledger row" at a line's end, "41" on the
next). A file's places are put back from its end to its start, so that one revert moves no other place.
With a refusal, nothing is written unless --keep-going (then the refused places are left and listed).

The ledger, FACTS.md and POSITIONS.md are edited as text, like any other file. The history block that the
rewrite wrote for a row or an entry stays: it holds the row's or the entry's text before the rewrite, which
is still its earlier text, and `ledger.py check --base` and `record.py check --base` pass with it (tried on
the trial branch). A block whose row or entry is back to its base text exactly is then a block for no
change; --drop-history removes such blocks (only those that the rewrite wrote: the ledger's "its citations
written R-N by rewrite-row-citations.py", the record's "its row citations written R-N").
"""

import argparse
import collections
import glob
import json
import os
import re
import subprocess
import sys

VERDICTS = ('keep', 'revert', 'unsure')
LEDGER = 'explorations/fortress-gap-ledger.md'
LEDGER_HISTORY = 'explorations/fortress-gap-ledger-history.md'
RECORD = {'explorations/coordinator/FACTS.md': 'explorations/coordinator/FACTS-history.md',
          'explorations/coordinator/POSITIONS.md': 'explorations/coordinator/POSITIONS-history.md'}
LEDGER_NOTE = 'its citations written R-N by rewrite-row-citations.py'
RECORD_NOTE = 'rewritten: its row citations written R-N by rewrite-row-citations.py'


def read_verdicts(paths):
    out, where = {}, {}
    files = []
    for p in paths:
        files += sorted(glob.glob(os.path.join(p, '*.tsv'))) if os.path.isdir(p) else [p]
    for f in files:
        for n, line in enumerate(open(f, encoding='utf-8'), 1):
            line = line.rstrip('\n')
            if not line.strip() or line.strip() == 'DONE':
                continue
            parts = line.split('\t')
            if len(parts) < 2 or parts[1].strip() not in VERDICTS:
                raise SystemExit('revert-citations: %s:%d is no verdict line: %r' % (f, n, line[:120]))
            i, v = parts[0].strip(), parts[1].strip()
            if i in out and out[i] != v:
                raise SystemExit('revert-citations: %s is %s in %s and %s in %s:%d' % (i, out[i], where[i], v, f, n))
            out[i], where[i] = v, '%s:%d' % (f, n)
    return out


def starts_of(text):
    return [0] + [m.end() for m in re.finditer('\n', text)]


def git(repo, *args):
    return subprocess.run(['git', '-C', repo] + list(args), check=True, stdout=subprocess.PIPE).stdout.decode('utf-8')


def drop_history(repo, base, touched):
    """Remove the rewrite's history blocks of the rows and entries that are back to their base text."""
    dropped = []
    if LEDGER in touched:
        old = {m.group(1): m.group(0) for m in re.finditer(r'(?m)^\| (\d+) \|.*$', git(repo, 'show', '%s:%s' % (base, LEDGER)))}
        now = {m.group(1): m.group(0) for m in re.finditer(r'(?m)^\| (\d+) \|.*$', open(os.path.join(repo, LEDGER), encoding='utf-8').read())}
        same = {n for n in now if old.get(n) == now[n]}
        hp = os.path.join(repo, LEDGER_HISTORY)
        h = open(hp, encoding='utf-8').read()
        base_len = len(git(repo, 'show', '%s:%s' % (base, LEDGER_HISTORY)))
        head, tail = h[:base_len], h[base_len:]          # the rewrite appended its blocks after the base's text
        blocks = re.split(r'(?=\n### Row \d+\n)', tail)
        keep = []
        for b in blocks:
            m = re.match(r'\n### Row (\d+)\n\n' + re.escape(LEDGER_NOTE) + r'\n', b)
            if m and m.group(1) in same:
                dropped.append('R-' + m.group(1))
                continue
            keep.append(b)
        open(hp, 'w', encoding='utf-8').write(head + ''.join(keep))
    for rec, hist in RECORD.items():
        if rec not in touched:
            continue
        pat = r'(?m)^- ([FP]-\d+) .*$'
        old = {m.group(1): m.group(0) for m in re.finditer(pat, git(repo, 'show', '%s:%s' % (base, rec)))}
        now = {m.group(1): m.group(0) for m in re.finditer(pat, open(os.path.join(repo, rec), encoding='utf-8').read())}
        same = {k for k in now if old.get(k) == now[k]}
        hp = os.path.join(repo, hist)
        h = open(hp, encoding='utf-8').read()
        base_len = len(git(repo, 'show', '%s:%s' % (base, hist)))
        head, tail = h[:base_len], h[base_len:]
        blocks = re.split(r'(?=\n### [FP]-\d+\n)', tail)
        keep = []
        for b in blocks:
            m = re.match(r'\n### ([FP]-\d+)\n\n[^\n]*' + re.escape(RECORD_NOTE), b)
            if m and m.group(1) in same:
                dropped.append(m.group(1))
                continue
            keep.append(b)
        open(hp, 'w', encoding='utf-8').write(head + ''.join(keep))
    return dropped


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True)
    ap.add_argument('--list', required=True)
    ap.add_argument('--verdicts', required=True, nargs='+')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--keep-going', action='store_true')
    ap.add_argument('--drop-history', metavar='BASE', help='the base commit: drop the history blocks of rows and entries back to it')
    a = ap.parse_args(argv)
    verdicts = read_verdicts(a.verdicts)
    recs = {}
    for l in open(a.list, encoding='utf-8'):
        r = json.loads(l)
        recs[r['id']] = r
    unknown = [i for i in verdicts if i not in recs]
    if unknown:
        raise SystemExit('revert-citations: ids not in the list: %s' % ', '.join(unknown[:10]))
    todo = collections.defaultdict(list)
    for i, v in verdicts.items():
        if v == 'revert':
            todo[recs[i]['file']].append(recs[i])
    refused, done, texts = [], [], {}
    for f, rs in sorted(todo.items()):
        path = os.path.join(a.repo, f)
        try:
            text = open(path, encoding='utf-8', newline='').read()
        except OSError as e:
            refused += [(r, 'the file cannot be read: %s' % e) for r in rs]
            continue
        st = starts_of(text)
        lines = text.split('\n')
        ok = []
        for r in rs:
            k = r['new_lines'].count('\n') + 1
            i = r['new_line'] - 1
            if i + k > len(lines) or '\n'.join(lines[i:i + k]) != r['new_lines']:
                refused.append((r, 'line %d no longer reads as the list recorded it' % r['new_line']))
                continue
            off = st[i] + r['new_col']
            if text[off:off + len(r['new'])] != r['new']:
                refused.append((r, 'the new text is not at line %d, column %d' % (r['new_line'], r['new_col'])))
                continue
            ok.append((off, r))
        ok.sort(key=lambda x: -x[0])
        for (o1, r1), (o2, r2) in zip(ok, ok[1:]):
            if o2 + len(r2['new']) > o1:
                raise SystemExit('revert-citations: %s and %s overlap in %s' % (r1['id'], r2['id'], f))
        for off, r in ok:
            text = text[:off] + r['old'] + text[off + len(r['new']):]
            done.append(r)
        texts[path] = text
    for r, why in refused:
        print('refused %s %s:%d (base line %d): %s' % (r['id'], r['file'], r['new_line'], r['old_line'], why))
    if refused and not a.keep_going:
        print('revert-citations: %d refused, nothing written (--keep-going writes the others)' % len(refused))
        return 1
    if not a.dry_run:
        for path, text in texts.items():
            with open(path, 'w', encoding='utf-8', newline='') as fh:
                fh.write(text)
    joined = sum(1 for r in done if '\n' in r['old'] and r['old'].count('\n') != r['new'].count('\n'))
    print('revert-citations: %d places put back in %d files (%d with the line break the rewrite removed), %d refused%s'
          % (len(done), len({r['file'] for r in done}), joined, len(refused), ' (dry run: nothing written)' if a.dry_run else ''))
    if a.drop_history and not a.dry_run:
        touched = {r['file'] for r in done}
        dropped = drop_history(a.repo, a.drop_history, touched)
        print('revert-citations: history blocks dropped for rows and entries back to the base: %s' % (', '.join(dropped) or 'none'))
    return 1 if refused else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
