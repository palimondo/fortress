#!/usr/bin/env python3
"""Rewrite every prose citation of a gap-ledger row into its unique form,
R-307, in every tracked file (the curator's decision of 2026-12-01).

It reads the forms in use, measured on the tree (citations.py's header lists
them): "row 307", "Row 82", "rows 306 and 307", "rows 587, 591 and 612", "rows
523 to 525" and "rows 523-525", "rows 544/534", "row-336", "row~774", "rows
(1100, 815)", and a row's "siblings: 25, 305". Each row is written out:
"rows 523 to 525" becomes "R-523, R-524, R-525"; the word goes ("rows 306
and 307" becomes "R-306 and R-307"), but stays with its parenthesis ("rows
(R-1100, R-815)") and in "siblings: R-25, R-305".

It leaves as they stand: the history files (FACTS-history.md,
POSITIONS-history.md, fortress-gap-ledger-history.md, PLAN-history.md), which
keep earlier text; Specification/ and Specification-1.0-frozen/, whose row
citations a later pass removes, and docs/specification/, their HTML, which
tools/spec-html builds from them; the transcripts (a path with a part that
names a transcript, explorations/conversations/, the curator's words
collected under his-words/); in Fortress code (.fss, .fsi) and other code
(.py, .js, .sh, .java, .scala) everything but the comments, so no string
literal changes. It also leaves a citation whose first number is no row of
the ledger, a range that is reversed or wider than 12 rows (a span of the
ledger, such as "rows 640 to 794"), and the form "rows: N", which also counts
("rows: 53 in section 3"); these go in left.tsv.

usage: rewrite-row-citations.py [--root DIR] [--out DIR] [--write] [PATH ...]

  --out DIR   write the dry run's output there: counts.md (the rewrites by
              form and by top-level directory, and what was left), aid.tsv
              (each rewrite where "row" may not mean a gap-ledger row: a
              table, a matrix, another file's rows, a comment of code; file,
              line, why, the line's text), left.tsv (each citation not
              rewritten, and why) and files.tsv (the rewrites per file)
  --write     rewrite the files in place; without it, nothing in the tree changes
  PATH ...    only these tracked files or folders (default: every tracked file)

The rows known are those of explorations/fortress-gap-ledger.md under --root.
The ledger and FACTS.md and POSITIONS.md are written through their tools: each
rewritten row's earlier line goes to the ledger's history, and each rewritten
entry gets a `rewritten` block in its history, so that `ledger.py check --base`
and `record.py check --base` hold. A row that the rewrite would take past a
length limit of the template (a range written out, siblings: R-N) is left,
and listed in left.tsv.
"""

import argparse
import bisect
import collections
import os
import re
import sys

TOOLS = os.path.dirname(os.path.realpath(__file__))
TREE = os.path.dirname(os.path.dirname(os.path.dirname(TOOLS)))
sys.path.insert(0, TOOLS)
import citations as C   # noqa: E402
import ledger as L      # noqa: E402
import record as R      # noqa: E402

TABLE = r'(?:table|tables|matrix|matrices|grid|spreadsheet|csv|tsv|heatmap|chart)'
BEFORE = re.compile(r'\b' + TABLE + r'(?:\'s|’s)?,?[ \t]+(?:[\w-]+[ \t]+){0,2}$', re.I)          # "the table's row 3", "matrix, row 2"
AFTER = re.compile(r'(?:\s*,?\s*col(?:umn)?s?\b|\s+of\s+(?:the\s+|its\s+|this\s+|a\s+)?(?:\w+\s+){0,2}' + TABLE + r'\b)', re.I)
FILE_BEFORE = re.compile(r'([\w.-]+\.(?:md|tsv|csv|txt|html|json|tex|py|js|fss)),\s{0,2}$')
OF_AFTER = re.compile(r'\s+of\s+(?:the\s+|its\s+|this\s+|that\s+|a\s+|an\s+|your\s+)?([\w\'’-]+)')
LEDGER_WORDS = ('ledger', 'gap', 'gap-ledger', "revival's", 'revival’s', "ledger's", 'ledger’s')
# The rewrite's own record, and the two files that define the forms it reads: they quote the old forms.
OWN = ('explorations/coordinator/process-engineering/row-citations/', 'explorations/coordinator/tools/citations.py',
       'explorations/coordinator/tools/rewrite-row-citations.py')
QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”')


CODE_OF = re.compile(r'\s+of\s+`[^`\n]+`')
ROW_ZERO = re.compile(r'\b[Rr]ows? 0\b')
MATRIX = re.compile(r'\bmatri(?:x|ces)\b', re.I)


def doubts(path, text, c, matrix_file=False, code=False):
    """Why "row" may not mean a gap-ledger row at citation c: a table or a matrix named beside it,
    another file named right before it, "row N of" something that is not the ledger, a unit after a number,
    quotation marks around it in a comment of code (the old form itself, quoted),
    or a file that speaks of a matrix's row 0 twice or more, where the ledger is not named right before the citation."""
    out = list(c.notes)
    line_at = text.rfind('\n', 0, c.start) + 1
    line = text[line_at:text.find('\n', c.start) if text.find('\n', c.start) >= 0 else len(text)]
    if code and any(a <= c.start - line_at < b for a, b in (m.span() for m in QUOTED.finditer(line))):
        out.append('quoted in a comment of code: the old form itself?')
    if matrix_file and 'ledger' not in text[max(0, c.start - 25):c.start]:
        out.append('the file speaks of a matrix\'s row 0, and the ledger is not named before it')
    m = CODE_OF.match(text, c.end)
    if m:
        out.append('"%s" after it' % m.group(0).strip())
    before = text[max(0, c.start - 40):c.start].replace('\n', ' ')
    m = BEFORE.search(before)
    if m:
        out.append('"%s" before it' % m.group(0).strip())
    m = AFTER.match(text, c.end)
    if m:
        out.append('"%s" after it' % m.group(0).strip())
    m = FILE_BEFORE.search(before)
    if m and m.group(1) not in ('fortress-gap-ledger.md', 'rows.md'):     # rows.md: a landing's list of ledger rows
        out.append('right after a file name, %s: a row of that file?' % m.group(1))
    m = OF_AFTER.match(text, c.end)
    if m and not m.group(1)[0].isdigit() and m.group(1).lower() not in LEDGER_WORDS:
        out.append('"row N of %s"' % m.group(1))
    return out


def line_of(starts, pos):
    return bisect.bisect_right(starts, pos) - 1


def top_dir(path):
    return path.split('/', 1)[0] if '/' in path else '(root)'


def rewrite_line(line, known):
    """One line with each of its prose row citations written R-N, as the rewrite writes it."""
    out, at = [], 0
    for c in C.parse_rows(line, known):
        if not c.left:
            out += [line[at:c.start], C.rewritten(c, line, known)]
            at = c.end
    return ''.join(out) + line[at:]


def too_long(led, known):
    """{line number: the limits passed} for each ledger row that the rewrite would take past a length limit
    of the template (a range written out, siblings: R-N): such a row is left as it stands."""
    out = {}
    for r in led.rows:
        new = L.Row(r.num, r.lineno, r.section, r.table, rewrite_line(r.line, known))
        if new.line == r.line:
            continue
        over = [name for name, limit in L.LIMITS if len(new.line if name == 'row' else new.get(name)) > limit
                and len(r.line if name == 'row' else r.get(name)) <= limit]
        if over:
            out[r.lineno] = over
    return out


def record_ops(root, f, old, new, R):
    """record.py's ops that write FACTS.md's or POSITIONS.md's entries as new holds them; every changed line
    must be an entry's."""
    kind = 'F' if f.endswith('FACTS.md') else 'P'
    by_line = {e.lineno: e for e in R.RecordFile(kind, f, old).entries if e.key}
    ops = []
    for i, (a, b) in enumerate(zip(old.split('\n'), new.split('\n')), 1):
        if a != b:
            if i not in by_line:
                raise SystemExit('rewrite-row-citations: %s:%d is no entry; nothing of the record written' % (f, i))
            ops.append(R.Op('set', by_line[i].key, b))
    return ops


NOTE = 'its row citations written R-N by rewrite-row-citations.py (the curator\'s decision of 2026-12-01)'


def run(root, paths, out_dir, write):
    ledger_path = os.path.join(root, L.LEDGER_REL)
    led = L.Ledger(ledger_path)
    known = {r.num for r in led.rows}
    long_rows = too_long(led, known)
    record_files = {'%s/%s' % (R.COORD, name) for name in R.FILES.values()}
    staged = {}                     # the ledger's and the record's new texts, written through their tools at the end
    files = C.tracked_files(root)
    if paths:
        want = [p.rstrip('/') for p in paths]
        files = [f for f in files if any(f == p or f.startswith(p + '/') for p in want)]
    by_form, by_dir, by_file = collections.Counter(), collections.Counter(), collections.Counter()
    rows_written = collections.Counter()
    left_form = collections.Counter()
    aid, left = [], []
    skipped = collections.Counter()
    changed = 0
    for f in files:
        path = os.path.join(root, f)
        if not os.path.isfile(path) or os.path.islink(path):
            continue
        text = C.read_text(path)
        if text is None or not re.search(r'[Rr][Oo][Ww]|[Ss]iblings?:', text):
            continue
        spans = [] if f.startswith(OWN) else C.writable(f, text)
        cites = C.parse_rows(text, known)
        if not cites:
            continue
        if spans == []:
            why = 'a history file' if f in C.HISTORIES else 'the specification' if f.startswith(C.SPECIFICATION) \
                else 'the rewrite\'s own record or code' if f.startswith(OWN) else 'a transcript'
            skipped[why] += len(cites)
            continue
        starts = [0] + [m.end() for m in re.finditer('\n', text)]
        lines = text.split('\n')
        matrix_file = len(ROW_ZERO.findall(text)) >= 2 and bool(MATRIX.search(text))
        pieces, at, n = [], 0, 0
        for c in cites:
            i = line_of(starts, c.start)
            if not C.inside(spans, c.start, c.end):
                skipped['a string literal or code outside the comments of %s' % ('Fortress' if f.endswith(C.FORTRESS) else 'other')] += 1
                continue
            if spans is None and any(a <= c.start - starts[i] < b for a, b in C.code_spans(lines[i])):
                c.left = 'inside a code span: quoted text, a command or a search term'
            if f == L.LEDGER_REL and i + 1 in long_rows:
                c.left = 'the row would pass the template\'s %s limit' % ' and '.join(long_rows[i + 1])
            if c.left:
                left.append((f, i + 1, c.left, lines[i]))
                left_form[c.form] += 1
                continue
            new = C.rewritten(c, text, known)
            pieces.append(text[at:c.start])
            pieces.append(new)
            at = c.end
            n += 1
            by_form[c.form] += 1
            by_dir[top_dir(f)] += 1
            rows_written[top_dir(f)] += len([x for x in c.numbers if x in known])
            ds = doubts(f, text, c, matrix_file, spans is not None)
            if ds:
                aid.append((f, i + 1, '; '.join(ds), lines[i]))
        if n:
            pieces.append(text[at:])
            by_file[f] = n
            changed += 1
            if write and (f == L.LEDGER_REL or f in record_files):
                staged[f] = (text, ''.join(pieces))
            elif write:
                L.write_text(path, ''.join(pieces))
    if write:
        write_through_tools(root, staged, led)
    total = sum(by_form.values())
    report = ['<!-- The dry run of rewrite-row-citations.py: the prose citations of gap-ledger rows it rewrites into R-N, by form and by top-level directory, and what it leaves. -->',
              '', '# The rewrite of row citations: counts', '',
              'Tree: `%s`. Rows known: %d (the ledger\'s). Files rewritten: %d. Citations rewritten: %d.' % (
                  root, len(known), changed, total), '',
              '## By form', '', '| form | citations |', '|---|---|']
    report += ['| `%s` | %d |' % kv for kv in by_form.most_common()]
    report += ['', '## By top-level directory', '', '| directory | citations | rows written |', '|---|---|---|']
    report += ['| `%s` | %d | %d |' % (d, k, rows_written[d]) for d, k in by_dir.most_common()]
    report += ['', '## Left as they stand', '', '| why | citations |', '|---|---|']
    report += ['| in %s | %d |' % kv for kv in sorted(skipped.items())]
    lk = collections.Counter(re.sub(r'(:| of \d).*', '', w) for f, n, w, t in left)
    report += ['| %s | %d |' % kv for kv in sorted(lk.items())]
    report += ['', 'Rewrites where "row" may not mean a gap-ledger row (aid.tsv): %d.' % len(aid), '']
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, 'counts.md'), 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(report))
        for name, rows in (('aid.tsv', aid), ('left.tsv', left)):
            with open(os.path.join(out_dir, name), 'w', encoding='utf-8') as fh:
                fh.write('file\tline\twhy\ttext\n')
                for f, n, w, t in rows:
                    fh.write('%s\t%d\t%s\t%s\n' % (f, n, w, C.clip_line(t.replace('\t', ' '), [], 600)))
        with open(os.path.join(out_dir, 'files.tsv'), 'w', encoding='utf-8') as fh:
            fh.write('file\tcitations rewritten\n')
            for f, k in sorted(by_file.items()):
                fh.write('%s\t%d\n' % (f, k))
    print('\n'.join(report[4:]))
    print('rewrite-row-citations: %d citations in %d files %s' % (total, changed, 'rewritten' if write else 'would be rewritten (dry run)'))
    return 0


def write_through_tools(root, staged, led):
    """The ledger's rows through its history (`### Row N`, "citations written R-N", the earlier line), and
    FACTS.md's and POSITIONS.md's entries through record.py (a rewritten block each), so that `ledger.py
    check --base` and `record.py check --base` hold."""
    if L.LEDGER_REL in staged:
        old, new = staged.pop(L.LEDGER_REL)
        new_lines = new.split('\n')
        p = type('P', (), {})()
        p.ledger = os.path.join(root, L.LEDGER_REL)
        p.history = os.path.join(os.path.dirname(p.ledger), L.HISTORY_NAME)
        rows = {r.lineno: r for r in led.rows}
        changes = []
        for i, (a, b) in enumerate(zip(old.split('\n'), new_lines), 1):
            if a != b and i in rows:
                changes.append((rows[i], b, 'its citations written R-N by rewrite-row-citations.py'))
            elif a != b:
                led.lines[i - 1] = b
        with L.Lock(os.path.join(os.path.dirname(p.ledger), L.LOCK_NAME)):
            L.replace_rows(p, led, changes)
        print('the ledger: %d rows rewritten, their earlier lines in %s' % (len(changes), L.HISTORY_NAME))
    if staged:
        rp = R.Paths(root)
        ops = []
        for f, (old, new) in sorted(staged.items()):
            ops += record_ops(root, f, old, new, R)
        R.run_ops(rp, ops, R.Prov(note=NOTE))


def main(argv):
    ap = argparse.ArgumentParser(prog='rewrite-row-citations.py', description=__doc__.split('\n\n')[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__[__doc__.index('usage:'):])
    ap.add_argument('--root', default=TREE)
    ap.add_argument('--out', metavar='DIR')
    ap.add_argument('--write', action='store_true')
    ap.add_argument('paths', nargs='*')
    a = ap.parse_args(argv)
    return run(os.path.abspath(a.root), a.paths, a.out, a.write)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
