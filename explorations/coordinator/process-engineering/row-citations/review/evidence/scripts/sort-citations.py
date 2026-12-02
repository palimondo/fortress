#!/usr/bin/env python3
"""Sort the replaced row citations into the part that the review reads and the part kept unread.

usage: sort-citations.py --list LIST.jsonl --aid AID.tsv --out SORT.tsv [--seed N] [--sample N]

Reasons, in this order (a citation takes the first that fits; READ = the review reads it):
  code-data   READ  a file that a program reads or runs, or that is code or data: every extension but
                    .md and the record tools' inputs (.apply, .rewrite, .add)
  original    READ  a file of the original tree (outside explorations/, research/, .claude/, CLAUDE.md)
  aid         READ  its file and old line are in the rewrite's own aid.tsv
  sign:NAME   READ  a Markdown or record-input place with a sign of another sense of "row" (SIGNS below)
  sample      READ  a random sample of the rest (--sample, default 400; --seed, default 20261202)
  auto              the rest: kept unread

SORT.tsv: id, reason, file, old_line, old, new (tab-separated, with a header).
"""

import argparse
import collections
import json
import os
import random
import re
import sys

# ---------------------------------------------------------------- the signs, in one list
# (name, scope, pattern). scope: 'window' = the pattern is searched in the old text from W characters before
# the citation to W after it (W is the fourth field, default 200); 'path' = in the file's path; 'file' = a
# test on all the citations of the file; 'numbers' = a test on the rows the citation names.
# Weak signs, measured on the trial and left out: words that also name a part of the ledger's own table
# ("its notes cell", "the spec column", "each has eight columns", "the table's columns", "the ledger's
# table"), and the word "matrix" or a file name ending .tsv or .csv, since Fortress's Matrix type and the
# record's evidence files are ledger topics. A column counts only with a number or with "rows and";
# "table" only within 30 characters, and not as the checker's "trait table" or the ledger's table.
SIGNS = [
    # other numbered lists than the gap ledger: the runs' and the APL work's own gaps.md, and their folders
    ('other-list', 'window', r'gaps\.md|\bapl[ -]gaps?\b|\bAPL (?:ledger|gaps?)\b|\bgap lists?\b|cross-run|merged ledger|\bitem lists?\b', 120),
    ('run-folder', 'path', r'^explorations/(?:apl|apl-probes|run-b|run-b2|run-b2-review-probes|run-c|run-c2|run-c3|run-c4|'
                           r'blinded-fable|gap-ledger-probes|process-records|microgpt-walk|java-baseline|experiment|'
                           r'matrix-ad-probes|compiler-probes)/|^explorations/gap-cross-run\.md$'),
    # a file whose cited rows all lie at 40 or below: it speaks of a short list (a comparison's rows, a
    # matrix's rows, an early run's gaps), not of the ledger of 1,173 rows
    ('short-list-file', 'file', 40),
    # a single small number: rows 1 to 9 of the ledger are few and old; a table's or a list's first rows are not
    ('small-number', 'numbers', 9),
    # a table, a matrix, a grid and their parts, close by
    # (not "trait table", "exception table", "table entry": the checker's and the JVM's tables, ledger topics)
    ('table', 'window', r'(?<!trait )(?<!exception )(?<!exception-)(?<!ledger\'s )\btables?\b(?! entr)(?!\'s columns)', 30),
    # not the word "matrix" alone: Fortress's Matrix type is a ledger topic; a matrix's rows go with these words
    ('matrix', 'window', r'\bgrids?\b|\btranspos(?:e|ed|ing)\b(?!\()|\brow-major|\btensors?\b|\bplanes?\b|\bembeddings?\b|\bmatrix row|\brows? of (?:the |a |its )?matri', 40),
    # a skeptic's own numbered recommendations: "recommended row 1", later opened under another number
    # (not "provisional row 521": a row numbered while its batch ran, a ledger row)
    ('recommended', 'window_before', r'recommend(?:ed|s)?(?: new)? $', 20),
    # a column beside a row number: "row 3, column 2", "row 3 col 4", "rows and columns"
    ('column', 'window', r'(?:,|\band|\bby|×)\s*col(?:umn)?s?\s+\d|\bcol(?:umn)?s?\s+\d+\s*(?:,|and)\s*rows?\b|\brows? and col(?:umn)?s?\b', 40),
    ('data-file', 'window', r'\b(?:spreadsheet|heatmap)\b', 80),
    # the first, last, next or header row: a table's or a list's position
    ('position', 'window', r'\b(?:first|last|next|previous|top|bottom|header|second|third) rows?\b', 40),
    # a file about rows of something else: a comparison, a quiz's pairs, a pressing of rows
    ('row-file', 'path', r'comparison|pairs|-rows-|rows-pressed|four-more-rows|/goldens/|/reference/'),
    # the form described or quoted: "row N" in quotation marks, or the forms named
    ('quoted-form', 'window', r'"[Rr]ows? \d+"|the (?:old |prose )?forms?\b|\bR-N\b|row N\b', 60),
]
TEXT_EXT = ('.md', '.apply', '.rewrite', '.add')
OWN_TREE = ('explorations/', 'research/', '.claude/', 'CLAUDE.md')


def window(r, w):
    return r['before'][-w:] + ' \u27e6' + r['old'] + '\u27e7 ' + r['after'][:w]


def numbers(r):
    return [int(n) for n in re.findall(r'R-(\d+)', r['new'])]


def sign_of(r, file_max):
    for s in SIGNS:
        name, scope = s[0], s[1]
        if scope == 'window':
            w = s[3] if len(s) > 3 else 200
            text = window(r, w)
            m = re.search(s[2], text, re.I)
            if not m:
                continue
            return name
        if scope == 'window_before':
            if re.search(s[2], r['before'][-s[3]:].replace('\n', ' '), re.I):
                return name
            continue
        if scope == 'path' and re.search(s[2], r['file']):
            if name == 'run-folder' and re.search(r'ledger', r['before'][-40:], re.I):
                continue          # "ledger row 66", "gap-ledger row 41": the run names the ledger itself
            return name
        if scope == 'file' and file_max[r['file']] <= s[2]:
            return name
        if scope == 'numbers':
            ns = numbers(r)
            if len(ns) == 1 and ns[0] <= s[2]:
                return name
    return None


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--list', required=True)
    ap.add_argument('--aid', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--seed', type=int, default=20261202)
    ap.add_argument('--sample', type=int, default=400)
    a = ap.parse_args(argv)
    rs = [json.loads(l) for l in open(a.list, encoding='utf-8')]
    aid = set()
    with open(a.aid, encoding='utf-8') as fh:
        next(fh)
        for line in fh:
            f, n = line.split('\t')[:2]
            aid.add((f, int(n)))
    file_max = collections.defaultdict(int)
    for r in rs:
        file_max[r['file']] = max([file_max[r['file']]] + numbers(r))
    reason = {}
    rest = []
    for r in rs:
        ext = os.path.splitext(r['file'])[1]
        if ext not in TEXT_EXT:
            reason[r['id']] = 'code-data'
        elif not r['file'].startswith(OWN_TREE):
            reason[r['id']] = 'original'
        elif (r['file'], r['old_line']) in aid:
            reason[r['id']] = 'aid'
        else:
            s = sign_of(r, file_max)
            if s:
                reason[r['id']] = 'sign:' + s
            else:
                rest.append(r['id'])
    rnd = random.Random(a.seed)
    sample = set(rnd.sample(rest, min(a.sample, len(rest))))
    for i in rest:
        reason[i] = 'sample' if i in sample else 'auto'
    counts = collections.Counter(reason.values())
    with open(a.out, 'w', encoding='utf-8') as fh:
        fh.write('id\treason\tfile\told_line\told\tnew\n')
        for r in rs:
            fh.write('%s\t%s\t%s\t%d\t%s\t%s\n' % (r['id'], reason[r['id']], r['file'], r['old_line'],
                                                   r['old'].replace('\n', '\\n'), r['new'].replace('\n', '\\n')))
    read = sum(v for k, v in counts.items() if k != 'auto')
    print('sort-citations: %d listed, %d read, %d kept unread' % (len(rs), read, counts['auto']))
    for k, v in sorted(counts.items(), key=lambda kv: -kv[1]):
        print('  %-24s %6d' % (k, v))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
