#!/usr/bin/env python3
"""record-sweep-2026-12-11.py [--root DIR] [--rev REV] OUT

The driver of the record sweep of 2026-12-11 (record-sweep-2026-12-11.md beside it): it runs the new parts of
the record-landing workflow's evidence script (../evidence.py, commit d8869e320a) over the whole of FACTS and
POSITIONS at REV (HEAD), not over one landing's changed entries. evidence.py takes only a landing's range, so
this driver lifts its functions out of its source by name and runs them with every entry and every row as
"changed". It writes OUT, a Markdown list of the candidates in two parts:

  1. each sentence of an entry that says that something is not measured, not timed, not run, not tested or has
     no share (evidence.py's NOT_MEASURED, widened by those words), beside the sentences with a figure (FIGURE) of
     each entry and row that its entry names: an entry's line, a row's claim, and a closed row's claim as it stood
     before its close (its "closed by" block in the ledger's history), where the close moved the figures out;
  2. each pair of an entry and an entry or row that it names, or that names it, on the same subject: the two
     share terms by the rule of evidence.py's shared() (two terms, one row, or one term that at most three entries
     hold; a term is terms_of's code span of four characters or more, or a row number, and a term that more than
     COMMON entries hold is left out), each with the sentences that hold the shared terms; each entry that
     names a closed row, with the sentences that name it; and each entry that names an open row whose claim has
     changed since the entry's line was last written (git blame of the entry's line, and the row's claim in the
     ledger at that commit), with both claims.

It writes nothing else. Run it from anywhere: python3 record-sweep-2026-12-11.py /tmp/out.md
"""
import argparse
import ast
import collections
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EVIDENCE = os.path.join(os.path.dirname(HERE), 'evidence.py')

ap = argparse.ArgumentParser()
ap.add_argument('out')
ap.add_argument('--root', default=os.path.abspath(os.path.join(HERE, '../../../../..')))
ap.add_argument('--rev', default='HEAD')
A = ap.parse_args()
WT = A.root
sys.path.insert(0, os.path.join(WT, 'explorations/coordinator/tools'))
import record as R      # noqa: E402
import ledger as L      # noqa: E402
import citations        # noqa: E402

COORD = 'explorations/coordinator/'
LEDGER = 'explorations/fortress-gap-ledger.md'
HISTORY = 'explorations/fortress-gap-ledger-history.md'
CLOSED = {'FIXED', 'DUPLICATE', 'RETIRED'}


def show(rel):
    r = subprocess.run(['git', '-C', WT, 'show', '%s:%s' % (A.rev, rel)], capture_output=True, text=True)
    if r.returncode:
        sys.exit('record-sweep: %s is not at %s' % (rel, A.rev))
    return r.stdout


# evidence.py's own functions and patterns, lifted from its source by name, so that the sweep runs its code.
WANT = {'SENTENCE', 'clip', 'sentences_at', 'rows_named', 'entries_named', 'names_of', 'spans_of', 'NOT_MEASURED',
        'FIGURE', 'SPAN', 'COMMON', 'terms_of'}
src = open(EVIDENCE, encoding='utf-8').read()
tree = ast.parse(src)
E = {'re': re, 'R': R, 'L': L, 'citations': citations, 'collections': collections}
for node in tree.body:
    name = node.name if isinstance(node, ast.FunctionDef) else (node.targets[0].id if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name) else None)
    if name in WANT:
        exec(compile(ast.Module([node], []), EVIDENCE, 'exec'), E)
        WANT.discard(name)
if WANT:
    sys.exit('record-sweep: evidence.py has no %s' % ', '.join(sorted(WANT)))

# The record at REV: every entry and every row is "changed", so names_of() finds every pointer and every row.
ENTRIES = collections.OrderedDict()
for k, name in R.FILES.items():
    for e in R.RecordFile(k, name, show(COORD + name)).entries:
        if e.key:
            ENTRIES.setdefault(e.key, (e, name))
ROWS = {r.num: r for r in L.Ledger(LEDGER, show(LEDGER)).rows if r.num is not None}
E['KEYS'] = set(ENTRIES)
E['ROWSET'] = set(ROWS)

# A closed row's claim before its close: its "closed by" block in the ledger's history.
BEFORE = {}
cur, closing = None, False
for ln in show(HISTORY).split('\n'):
    m = re.match(r'### Row (\d+)\s*$', ln)
    if m:
        cur, closing = int(m.group(1)), False
        continue
    if cur is not None and ln.startswith('closed by'):
        closing = True
        continue
    if cur is not None and closing and ln.lstrip().startswith('|'):
        rows, _ = L.rows_file('history', ln)
        if rows and rows[0].num == cur:
            BEFORE[cur] = rows[0].claim
        closing = False

NEG = re.compile(E['NOT_MEASURED'].pattern
                 + r'|\b(?:no|not|never|nor)\b(?:[^.;:]|\.(?=\d)){0,60}?\b(?:run|tested)\b|\buntested\b'
                 + r'|\b(?:no|not|none)\b(?:[^.;:]){0,40}?\bshare\b', re.I)
FIGURE, spans_of, sentences_at, names_of, terms_of = E['FIGURE'], E['spans_of'], E['sentences_at'], E['names_of'], E['terms_of']
COMMON = E['COMMON']


def label(x):
    if x[0] == 'R':
        r = ROWS[int(x[2:])]
        return 'R-%d (%s)' % (r.num, r.status_word)
    return x


def figures(x):
    """The sentences with a figure of entry or row x: an entry's line; a row's claim, and a closed row's claim before its close."""
    if x[0] == 'R':
        num = int(x[2:])
        r = ROWS[num]
        texts = [('claim', r.claim)]
        if r.status_word in CLOSED and num in BEFORE and BEFORE[num] != r.claim:
            texts.append(('claim before its close', BEFORE[num]))
    else:
        texts = [('line', ENTRIES[x][0].line)] if x in ENTRIES else []
    out = []
    for where, t in texts:
        fs = spans_of(FIGURE, t)
        if fs:
            out.append('%s, %s: %s' % (label(x), where, ' | '.join(sentences_at(t, fs))))
    return out


def part1():
    out, bare = [], []
    for k, (e, name) in ENTRIES.items():
        neg = spans_of(NEG, e.line)
        if not neg:
            continue
        named = names_of(e.line, k)
        figs = [f for x in sorted(named, key=lambda x: (x[0] == 'R', R.sort_key(x) if x[0] != 'R' else int(x[2:]))) for f in figures(x)]
        head = '- %s (%s:%d): %s' % (k, name, e.lineno, ' | '.join(sentences_at(e.line, neg)))
        if figs:
            out.append(head)
            out += ['  - %s' % f for f in figs]
        else:
            bare.append(head + ('  [names: %s]' % ', '.join(label(x) for x in sorted(named)) if named else '  [names nothing]'))
    return out, bare


def part2():
    terms = {k: terms_of(e.line) for k, (e, _) in ENTRIES.items()}
    df = collections.Counter(t for ts in terms.values() for t in ts)
    named = {k: names_of(e.line, k) for k, (e, _) in ENTRIES.items()}
    pairs, closed = [], []
    seen = set()
    for k, (e, name) in ENTRIES.items():
        for x in named[k]:
            if x[0] == 'R':
                r = ROWS[int(x[2:])]
                if r.status_word in CLOSED:
                    closed.append('- %s (%s:%d) names R-%d (%s): %s' % (k, name, e.lineno, r.num, r.status_word, ' | '.join(sentences_at(e.line, named[k][x]))))
                continue
            pair = tuple(sorted((k, x), key=R.sort_key))
            if pair in seen or x not in ENTRIES:
                continue
            seen.add(pair)
            a, b = pair
            s = {t for t in terms[a] & terms[b] if df[t] <= COMMON}
            # evidence.py's rule of shared(): two terms, one gap-ledger row, or one term that at most three entries hold
            if not (len(s) >= 2 or any(t.startswith('R-') or df[t] <= 3 for t in s)):
                continue
            la, lb = ENTRIES[a][0].line, ENTRIES[b][0].line
            sa = [m.span() for t in s for m in re.finditer(re.escape(t), la)]
            sb = [m.span() for t in s for m in re.finditer(re.escape(t), lb)]
            pairs.append((a, b, sorted(s), sentences_at(la, sa), sentences_at(lb, sb)))
    return pairs, closed


def part2c():
    """Each entry that names an open row whose claim changed after the commit that last wrote the entry's line."""
    cache, out = {}, []

    def claims_at(c):
        if c not in cache:
            r = subprocess.run(['git', '-C', WT, 'show', '%s:%s' % (c, LEDGER)], capture_output=True, text=True)
            cache[c] = {x.num: x.claim for x in L.Ledger(LEDGER, r.stdout).rows if x.num is not None} if r.returncode == 0 else {}
        return cache[c]

    for k, name in R.FILES.items():
        bl = subprocess.run(['git', '-C', WT, 'blame', '--line-porcelain', A.rev, '--', COORD + name], capture_output=True, text=True).stdout
        commit, lineno, by_line = None, None, {}
        for ln in bl.split('\n'):
            m = re.match(r'^([0-9a-f]{40}) \d+ (\d+)', ln)
            if m:
                commit, lineno = m.group(1), int(m.group(2))
            elif ln.startswith('\t'):
                by_line[lineno] = commit
        for key, (e, nm) in ENTRIES.items():
            if nm != name:
                continue
            seen = set()
            for a, b, num in citations.new_rows(e.line):
                r = ROWS.get(num)
                if r is None or r.status_word in CLOSED or num in seen:
                    continue
                seen.add(num)
                old = claims_at(by_line[e.lineno]).get(num)
                if old is not None and old != r.claim:
                    out += ['- %s (%s:%d, its line last written at %s) names R-%d: %s' % (key, name, e.lineno, by_line[e.lineno][:10], num, ' | '.join(sentences_at(e.line, [(a, b)]))),
                            '  - the claim then: %s' % E['clip'](old, 600), '  - the claim now: %s' % E['clip'](r.claim, 600)]
    return out


p1, bare = part1()
pairs, closed = part2()
drift = part2c()
rev = subprocess.run(['git', '-C', WT, 'rev-parse', '--short=10', A.rev], capture_output=True, text=True).stdout.strip()
out = ['<!-- The candidates of the record sweep of 2026-12-11 at %s, written by record-sweep-2026-12-11.py from evidence.py\'s functions over all of FACTS and POSITIONS. -->' % rev, '',
       '# The candidates of the record sweep at %s' % rev, '',
       '- Entries: %d. Rows: %d, of which %d closed with a claim before the close in the history.' % (len(ENTRIES), len(ROWS), len([n for n in ROWS if ROWS[n].status_word in CLOSED and n in BEFORE])),
       '- Part 1: %d entries with a claim of no measurement, run, test or share beside a figure of what they name; %d more with such a claim and no figure beside it.' % (len([l for l in p1 if l.startswith('- ')]), len(bare)),
       '- Part 2: %d pairs of linked entries that share terms; %d citations of a closed row; %d entries that name an open row whose claim changed since.' % (len(pairs), len(closed), len([l for l in drift if l.startswith('- ')])), '',
       '## 1. The claims of no measurement, run, test or share beside a figure', '']
out += p1 or ['None.']
out += ['', '## 1b. The same claims with no figure beside them', ''] + (bare or ['None.'])
out += ['', '## 2. The linked entries that share a term', '']
for a, b, s, sa, sb in pairs:
    out.append('- %s and %s share %s' % (a, b, ', '.join(s)))
    out.append('  - %s: %s' % (a, ' | '.join(sa)))
    out.append('  - %s: %s' % (b, ' | '.join(sb)))
out += ['', '## 2b. The entries that name a closed row', ''] + (closed or ['None.'])
out += ['', '## 2c. The entries that name an open row whose claim changed since', ''] + (drift or ['None.'])
with open(A.out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(out) + '\n')
print('wrote %s: part 1 %d with figures, %d bare; part 2 %d pairs, %d closed-row citations, %d open rows changed since' % (A.out, len([l for l in p1 if l.startswith('- ')]), len(bare), len(pairs), len(closed), len([l for l in drift if l.startswith('- ')])))
