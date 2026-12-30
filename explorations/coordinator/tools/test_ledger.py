#!/usr/bin/env python3
"""Tests of ledger.py and of facts-extract.py's ledger queries, over a temporary
copy of the gap ledger as it stands at HEAD; the ledger itself is not touched.

usage: python3 explorations/coordinator/tools/test_ledger.py [-v]
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

TOOLS = os.path.dirname(os.path.realpath(__file__))
TREE = os.path.dirname(os.path.dirname(os.path.dirname(TOOLS)))
LEDGER_PY = os.path.join(TOOLS, 'ledger.py')
FACTS_EXTRACT = os.path.join(TOOLS, 'facts-extract.py')
LEDGER_REL = 'explorations/fortress-gap-ledger.md'

sys.path.insert(0, TOOLS)
import ledger  # noqa: E402
import citations  # noqa: E402

BASE_COMMIT = '052a7c3febb9473d053acd4de16a779bbab51412'   # a commit in HEAD's history, for closes
GOOD = ('| ? | a nested subscript `x[i][j]` fails under walk (made up for this test) | NEGATIVE-VERIFIED | '
        'implementation gap (walk) | `basic/operators/precedence.tex`, "Operator Precedence and Associativity" | '
        '`ProjectFortress/tests/XXXAsExpr.fss` | test_ledger.py | none |')


# A section of legacy shapes the ledger held before its rework, appended to the copy by legacy():
# a table of seven columns whose notes are titled "why unsettled", and a row whose cells hold bare pipes.
LEGACY_SECTION = """
## 99. Legacy shapes (made up for this test)

| # | claim | status | class | reproducer | found by | why unsettled |
|---|---|---|---|---|---|---|
| {a} | a legacy row of seven cells (made up for this test) | CONTESTED | implementation gap (walk) | none | test_ledger.py | no reading settles it |

| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |
|---|---|---|---|---|---|---|---|
| {b} | `opr ||(` written with bare pipes (made up for this test) | NEGATIVE-VERIFIED | implementation gap (walk) | silent | none | test_ledger.py | `a||b` |
"""


def failed_rules(out):
    """The rules named by check's failure lines, which read 'WHERE: RULE: DETAIL'."""
    return {m.group(1) for m in re.finditer(r'(?m)^(?:row \S+ \(line \d+\)|\S+): ([a-z-]+): ', out)}


def git(*args):
    return subprocess.run(['git', '-C', TREE] + list(args), capture_output=True, text=True, check=True).stdout


class LedgerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = git('rev-parse', 'HEAD').strip()
        cls.text = git('show', '%s:%s' % (cls.base, LEDGER_REL))
        secs = ledger.Ledger(LEDGER_REL, cls.text).row_sections
        cls.first = secs[0].title                              # "1. Syntax: ...", and its title without the number
        cls.first_bare = re.sub(r'^\d+\.\s*', '', cls.first)
        cls.last = secs[-1].title

    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='test-ledger-')
        self.addCleanup(shutil.rmtree, self.dir)
        os.makedirs(os.path.join(self.dir, 'explorations', 'coordinator'))
        self.path = os.path.join(self.dir, LEDGER_REL)
        self.history = os.path.join(self.dir, 'explorations', 'fortress-gap-ledger-history.md')
        with open(self.path, 'w', encoding='utf-8') as f:
            f.write(self.text)

    def run_tool(self, *args, ok=True):
        p = subprocess.run([sys.executable, LEDGER_PY] + list(args) + ['--ledger', self.path],
                           capture_output=True, text=True)
        self.assertNotIn('Traceback', p.stderr)
        if ok is not None:
            self.assertEqual(p.returncode == 0, ok, 'ledger.py %s: %s%s' % (' '.join(args), p.stdout[-2000:], p.stderr))
        return p

    def read(self):
        with open(self.path, encoding='utf-8') as f:
            return f.read()

    def write(self, text):
        with open(self.path, 'w', encoding='utf-8') as f:
            f.write(text)

    def row_file(self, line):
        path = os.path.join(self.dir, 'row-%d.md' % len(os.listdir(self.dir)))
        with open(path, 'w', encoding='utf-8') as f:
            f.write(line + '\n')
        return path

    def add(self, line=GOOD, section=None):
        p = self.run_tool('add', self.row_file(line), '--section', section or self.first_bare)
        return int(re.match(r'row (\d+)', p.stdout).group(1))

    def set_row(self, n, **cells):
        """A fixture: row n's line in the copy with the named template cells replaced, and no history written."""
        led = ledger.Ledger(self.path)
        r = led.one(n)
        c = r.template_cells()
        for name, value in cells.items():
            c[ledger.CELLS.index(name)] = value
        led.lines[r.lineno - 1] = ledger.join_cells(c)
        self.write(led.text())
        return led.lines[r.lineno - 1]

    def history_text(self):
        with open(self.history, encoding='utf-8') as f:
            return f.read()

    def legacy(self):
        """The copy with LEGACY_SECTION appended; the numbers of its two rows."""
        top = max(r.num for r in ledger.Ledger(self.path).rows)
        self.write(self.read().rstrip('\n') + '\n' + LEGACY_SECTION.format(a=top + 1, b=top + 2))
        return top + 1, top + 2

    # ------------------------------------------------------------ reading today's ledger

    def test_parse(self):
        led = ledger.Ledger(self.path)
        nums = [r.num for r in led.rows]
        self.assertEqual(len(nums), len(set(nums)))
        self.assertEqual(set(nums), set(range(1, max(nums) + 1)) - ledger.VACANT)
        for r in led.rows:
            self.assertEqual(len(r.cells), len(r.table.titles), r.num)
        a, b = self.legacy()
        led = ledger.Ledger(self.path)
        ra = led.one(a)
        self.assertEqual(ra.status, 'CONTESTED')
        self.assertEqual(len(ra.cells), 7)
        self.assertEqual(ra.spec, '')
        self.assertEqual(ra.notes, 'no reading settles it')
        rb = led.one(b)
        self.assertEqual(rb.split, 'lenient')
        self.assertEqual(len(rb.cells), 8)
        self.assertEqual(rb.status_word, 'NEGATIVE-VERIFIED')
        self.assertGreater(len(ledger.split_cells(rb.line)), 8)

    def test_strict_split(self):
        self.assertEqual(ledger.split_cells(r'| 1 | a \| b | c |'), ['1', r'a \| b', 'c'])
        self.assertEqual(ledger.split_cells('| 1 | `opr ||(` | c |'), ['1', '`opr', '', '(`', 'c'])

    def test_check_today(self):
        led = ledger.Ledger(self.path)
        today = ledger.Linter(TREE, {r.num for r in led.rows}).lint_ledger(led)
        p = self.run_tool('check', ok=None)
        self.assertEqual(p.returncode, 1 if today else 0)
        a, b = self.legacy()
        p = self.run_tool('check', ok=False)
        out = p.stdout
        self.assertRegex(out, r'row %d \(line \d+\): cells: 7 cells' % a)
        self.assertRegex(out, r'header: the table at line \d+ \(## 99. Legacy shapes \(made up for this test\)\) has 7 columns')
        pipes = sorted(int(n) for n in re.findall(r'^row (\d+) \(line \d+\): pipe:', out, re.M))
        self.assertEqual(pipes, [b])
        summary = out.strip().split('\n')[-1]
        self.assertTrue(summary.startswith('ledger.py check: fortress-gap-ledger.md, %d rows' % len(ledger.Ledger(self.path).rows)))
        s = self.run_tool('check', '--summary', ok=False).stdout.strip()
        self.assertEqual(s, summary)

    def test_heads_sections(self):
        heads = self.run_tool('heads').stdout.strip('\n').split('\n')   # the last row can end in a tab, where it cites no path
        led = ledger.Ledger(self.path)
        self.assertEqual(len(heads), len(led.rows))
        for h in heads:
            self.assertEqual(len(h.split('\t')), 5, h[:100])
        first = heads[0].split('\t')
        self.assertEqual(int(first[0]), led.rows[0].num)
        self.assertLessEqual(len(first[3]), ledger.HEAD_CLAIM + 2)
        secs = [ln.split('\t') for ln in self.run_tool('sections').stdout.strip().split('\n')]
        self.assertEqual(sum(int(n) for n, t in secs), len(led.rows))
        self.assertIn(self.first, [t for n, t in secs])
        one = self.run_tool('section', self.first_bare).stdout.strip().split('\n')
        self.assertEqual(len(one), dict((t, int(n)) for n, t in secs)[self.first])

    def test_show_find_count(self):
        n = self.add()
        a, b = self.legacy()
        p = self.run_tool('show', str(a))
        self.assertIn('| %d |' % a, p.stdout)
        self.assertIn('why unsettled', p.stdout)
        p = self.run_tool('show', str(a), '--short')
        self.assertTrue(p.stdout.startswith('%d | CONTESTED |' % a))
        self.run_tool('show', '148', ok=False)
        p = self.run_tool('find', 'nested', 'subscript', '--cites', 'XXXAsExpr.fss')
        self.assertRegex(p.stdout, r'(?m)^%d \| ' % n)
        self.assertIn('cites ProjectFortress/tests/XXXAsExpr.fss', p.stdout)
        allrows = self.run_tool('find', 'the', '--all').stdout.count('\n')
        opened = self.run_tool('find', 'the', '--all', '--open').stdout.count('\n')
        self.assertLess(opened, allrows)
        self.assertIn('more rows', self.run_tool('find', 'the').stdout)
        self.run_tool('find', 'zzqqxx-no-such-word', ok=False)
        for f in ledger.PLANS:
            with open(os.path.join(os.path.dirname(self.path), f), 'w', encoding='utf-8') as h:
                h.write('waits: R-%d\n' % n)
        names = lambda out: {int(m) for m in re.findall(r'(?m)^(\d+) \| ', out)}
        rest = names(self.run_tool('find', '--unplanned', '--all').stdout)
        rows = {r.num: r for r in ledger.Ledger(self.path).rows}
        self.assertNotIn(n, rest)
        defects = {m for m, r in rows.items() if r.status_word in ledger.OPEN_DEFECT and not r.klass.startswith(ledger.ON_PURPOSE)}
        self.assertEqual(names(self.run_tool('find', '--defects', '--all').stdout), defects)
        self.assertEqual(rest, defects - {n})
        self.run_tool('find', ok=False)
        p = self.run_tool('count')
        self.assertIn('rows %d' % len(ledger.Ledger(self.path).rows), p.stdout)

    # ------------------------------------------------------------ writing

    def test_add(self):
        before = ledger.Ledger(self.path)
        top = max(r.num for r in before.rows)
        n = self.add()
        self.assertEqual(n, top + 1)
        led = ledger.Ledger(self.path)
        r = led.one(n)
        self.assertEqual(r.section, self.first)
        sec = led.section(self.first_bare)
        self.assertIs(sec.rows[-1], r)
        self.assertEqual(r.lineno, before.section(self.first_bare).rows[-1].lineno + 1)
        self.assertEqual(ledger.Linter(TREE, {x.num for x in led.rows}).lint(r), [])
        self.assertEqual(len(self.read().split('\n')), len(self.text.split('\n')) + 1)
        # The same line again, as when a stop cut the call and it is sent once more: refused, and nothing written.
        text = self.read()
        p = self.run_tool('add', self.row_file(GOOD), '--section', self.last, ok=False)
        self.assertIn('row %d holds this line already' % n, p.stdout + p.stderr)
        self.assertEqual(self.read(), text)
        self.assertEqual(self.add(GOOD.replace('(made up', '(also made up'), section=self.last), top + 2)
        self.assertTrue(os.path.exists(os.path.join(self.dir, 'explorations', '.ledger.lock')))
        self.assertFalse(os.path.exists(self.history))

    def test_add_refused(self):
        text = self.read()
        for bad, rule in ((GOOD.replace('NEGATIVE-VERIFIED', 'NEGATIVE-VERIFIED + POSITIVE-VERIFIED'), 'status'),
                          (GOOD.replace('NEGATIVE-VERIFIED', 'POSITIVE-VERIFIED'), 'status'),    # that something works gets no row
                          (GOOD.replace('implementation gap (walk)', 'implementation gap'), 'class'),
                          (GOOD.replace('(made up', 'with `a || b` (made up'), None),
                          (GOOD.replace('`basic/operators/precedence.tex`', '`basic/operators/precedence.tex:26`'), 'spec-line'),
                          (GOOD.replace('"Operator Precedence and Associativity"', '"No Such Heading"'), 'spec-section'),
                          (GOOD.replace('XXXAsExpr.fss', 'NoSuchTest.fss'), 'reproducer-path'),
                          (GOOD.replace('| none |', '| %s |' % ('x' * 701)), 'notes-length'),
                          (GOOD.replace('| ? |', '| 7 |'), None)):
            p = self.run_tool('add', self.row_file(bad), '--section', self.first_bare, ok=False)
            self.assertEqual(p.returncode, 1, bad)
            if rule:
                self.assertIn('  %s: ' % rule, p.stderr)
        self.run_tool('add', self.row_file(GOOD), '--section', 'No such section', ok=False)
        self.assertEqual(self.read(), text)

    def test_note(self):
        n = self.add()
        old = ledger.Ledger(self.path).one(n).line
        self.run_tool('note', str(n), 'Seen again with `a | b`.')
        r = ledger.Ledger(self.path).one(n)
        self.assertTrue(r.notes.endswith(r'Seen again with `a \| b`.'))
        self.assertEqual(r.split, 'strict')
        with open(self.history, encoding='utf-8') as f:
            hist = f.read()
        self.assertIn('### Row %d\n\nnote added\n\n%s\n' % (n, old), hist)
        self.run_tool('note', str(n), 'x' * 700, ok=False)

    def test_duplicate(self):
        a = self.add()
        b = self.add(GOOD.replace('(made up for this test)', '(made up again)'))
        old_a, old_b = ledger.Ledger(self.path).one(a).line, ledger.Ledger(self.path).one(b).line
        self.run_tool('duplicate', str(b), '--of', str(a), '--add', 'Also met as row %d.' % b)
        led = ledger.Ledger(self.path)
        rb, ra = led.one(b), led.one(a)
        self.assertEqual(rb.status, 'DUPLICATE')
        self.assertEqual(rb.notes, 'duplicate of R-%d; full text: history, R-%d' % (a, b))
        self.assertTrue(ra.notes.endswith('Also met as row %d.' % b))
        with open(self.history, encoding='utf-8') as f:
            hist = f.read()
        self.assertIn(old_a, hist)
        self.assertIn(old_b, hist)
        self.run_tool('duplicate', str(b), '--of', str(a), ok=False)            # already a duplicate
        self.run_tool('duplicate', str(a), '--of', str(b), ok=False)            # pointing at a duplicate
        self.run_tool('note', str(b), 'closed rows are not edited', ok=False)
        # a legacy row becomes a pointer when the cells it lacks are given
        old, _ = self.legacy()
        self.run_tool('duplicate', str(old), '--of', str(a), ok=False)
        self.run_tool('duplicate', str(old), '--of', str(a), '--spec', 'silent')
        self.assertEqual(ledger.Ledger(self.path).one(old).status, 'DUPLICATE')

    def test_close(self):
        n = self.add()
        old = ledger.Ledger(self.path).one(n).line
        base = BASE_COMMIT
        self.run_tool('close', str(n), '--commit', 'deadbeef1', '--test', 'XXXAsExpr.fss', ok=False)
        self.run_tool('close', str(n), '--commit', base, '--test', 'NoSuchTest', ok=False)
        self.run_tool('close', '83', '--commit', base, '--test', 'XXXAsExpr.fss', ok=False)   # CONTESTED
        self.run_tool('close', str(n), '--commit', base, '--test', 'XXXAsExpr.fss')
        r = ledger.Ledger(self.path).one(n)
        self.assertEqual(r.status, 'FIXED')
        self.assertEqual(r.reproducer, '`ProjectFortress/tests/XXXAsExpr.fss`')
        self.assertEqual(r.notes, 'fixed `%s`; full text: history, R-%d' % (base[:9], n))
        with open(self.history, encoding='utf-8') as f:
            self.assertIn('### Row %d\n\nclosed by %s\n\n%s\n' % (n, base[:9], old), f.read())
        self.run_tool('close', str(n), '--commit', base, '--test', 'XXXAsExpr.fss', ok=False)   # already closed

    def test_check_rows(self):
        good = os.path.join(self.dir, 'rows.md')
        with open(good, 'w', encoding='utf-8') as f:
            f.write(GOOD.replace('| ? |', '| 1 |') + '\n\n' + GOOD.replace('| ? |', '| 2 |') + '\n')
        self.run_tool('check', '--rows', good)
        with open(good, 'a', encoding='utf-8') as f:
            f.write(GOOD.replace('| ? |', '| 2 |').replace('| NEGATIVE-VERIFIED |', '| FIXED (soon) |') + '\nprose\n')
        out = self.run_tool('check', '--rows', good, ok=False).stdout
        self.assertIn(': status: ', out)
        self.assertIn('not-a-row', out)
        self.assertIn('row 2 is on 2 lines', out)

    def test_check_base(self):
        self.run_tool('check', '--base', self.base, '--summary', ok=None)      # the template's failures, if any, are the ledger's own
        base_out = self.run_tool('check', '--base', self.base, ok=None).stdout
        self.assertFalse({'base-line', 'base-numbers'} & failed_rules(base_out))
        led = ledger.Ledger(self.path)
        lines = led.lines
        r5, r6, r7 = led.one(5), led.one(6), led.one(7)
        # row 5 rewritten with its earlier line in the history; row 6 moved to section 16 unchanged
        lines[r5.lineno - 1] = GOOD.replace('| ? |', '| 5 |')
        target = led.section('Syntax extension')
        last = target.rows[-1]
        lines.insert(last.lineno, r6.line)
        del lines[r6.lineno - 1]
        self.write('\n'.join(lines))
        ledger.append_history(self.history, [(5, 'rewritten to the template', r5.line)])
        out = self.run_tool('check', '--base', self.base, ok=False).stdout
        self.assertFalse({'base-line', 'base-numbers'} & failed_rules(out))
        self.assertEqual(ledger.Ledger(self.path).one(6).section, target.title)
        # row 7 changed with no history; row 8 gone
        led = ledger.Ledger(self.path)
        lines = led.lines
        lines[led.one(7).lineno - 1] = r7.line.replace('|', '| changed', 2).replace('| changed', '|', 1)
        del lines[led.one(8).lineno - 1]
        self.write('\n'.join(lines))
        out = self.run_tool('check', '--base', self.base, ok=False).stdout
        self.assertRegex(out, r'base-line: row 7 at ')
        self.assertRegex(out, r'base-line: row 8 at ')
        self.assertIn('base-numbers: the row numbers differ from %s: gone 8; new none' % self.base, out)

    # ------------------------------------------------------------ rewrite

    def test_rewrite(self):
        n = self.add()
        old = ledger.Ledger(self.path).one(n).line
        new = GOOD.replace('| ? |', '| %d |' % n).replace('(made up for this test)', 'and so does `x[i]^2` (made up for this test)')
        p = self.run_tool('rewrite', str(n), self.row_file(new))
        self.assertIn('row %d: rewritten' % n, p.stdout)
        r = ledger.Ledger(self.path).one(n)
        self.assertEqual(r.line, new)
        self.assertIn('### Row %d\n\nrewritten\n\n%s\n' % (n, old), self.history_text())
        # the # cell may be ?; the line keeps its place, and each earlier line goes to the history
        newer = GOOD.replace('fails under walk', 'fails under walk and compiled')
        self.run_tool('rewrite', str(n), self.row_file(newer))
        r2 = ledger.Ledger(self.path).one(n)
        self.assertEqual(r2.line, newer.replace('| ? |', '| %d |' % n))
        self.assertEqual(r2.lineno, r.lineno)
        self.assertIn('### Row %d\n\nrewritten\n\n%s\n' % (n, new), self.history_text())
        out = self.run_tool('check', '--base', self.base, ok=None).stdout      # the added row is new: base-numbers only
        self.assertNotIn('base-line', failed_rules(out))
        # refused, and nothing written
        text, hist = self.read(), self.history_text()
        for bad, says in ((GOOD.replace('| ? |', '| %d |' % (n - 1)), 'row %d' % (n - 1)),
                          (GOOD.replace('NEGATIVE-VERIFIED', 'NEGATIVE-VERIFIED + POSITIVE-VERIFIED'), '  status: '),
                          (GOOD.replace('XXXAsExpr.fss', 'NoSuchTest.fss'), '  reproducer-path: '),
                          (GOOD.replace('| NEGATIVE-VERIFIED |', '| FIXED |').replace('| none |', '| fixed `%s` |' % BASE_COMMIT[:9]), 'close'),
                          (GOOD.replace('| NEGATIVE-VERIFIED |', '| DUPLICATE |').replace('| none |', '| duplicate of row 5 |'), 'duplicate'),
                          (r2.line, 'already'),
                          (GOOD + '\n' + GOOD, 'one row line')):
            p = self.run_tool('rewrite', str(n), self.row_file(bad), ok=False)
            self.assertIn(says, p.stderr)
        self.run_tool('rewrite', '99999', self.row_file(GOOD), ok=False)
        self.assertEqual(self.read(), text)
        self.assertEqual(self.history_text(), hist)

    def test_rewrite_closed(self):
        n = self.add()
        self.run_tool('close', str(n), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss')
        fixed = ledger.Ledger(self.path).one(n).line.replace('fails under walk', 'failed under walk')
        self.run_tool('rewrite', str(n), self.row_file(fixed))
        self.assertEqual(ledger.Ledger(self.path).one(n).line, fixed)
        p = self.run_tool('rewrite', str(n), self.row_file(GOOD), ok=False)          # a closed row is not reopened
        self.assertIn('stays FIXED', p.stderr)
        p = self.run_tool('rewrite', str(n), self.row_file(fixed.replace(BASE_COMMIT[:9], 'deadbeef1')), ok=False)
        self.assertIn('deadbeef1', p.stderr)                                         # its commit is checked
        m = self.add()
        self.run_tool('duplicate', str(m), '--of', str(n))
        dup = ledger.Ledger(self.path).one(m).line
        self.run_tool('rewrite', str(m), self.row_file(dup.replace('(made up for this test)', '(made up)')))
        self.assertEqual(ledger.Ledger(self.path).one(m).status, 'DUPLICATE')

    # ------------------------------------------------------------ close: a settled question, a test outside the test folders

    def test_close_contested(self):
        n = self.add(GOOD.replace('| NEGATIVE-VERIFIED |', '| CONTESTED |'))
        p = self.run_tool('close', str(n), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss', ok=False)
        self.assertIn('--settled', p.stderr)
        self.run_tool('close', str(n), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss', '--settled', "the curator's answer to Q1",
                      '--note', 'climb batch 1 rung A')
        r = ledger.Ledger(self.path).one(n)
        self.assertEqual(r.status, 'FIXED')
        self.assertEqual(r.notes, "fixed `%s`; settled by the curator's answer to Q1; climb batch 1 rung A; full text: history, R-%d" % (BASE_COMMIT[:9], n))
        m = self.add()
        p = self.run_tool('close', str(m), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss', '--settled', 'P-1', ok=False)
        self.assertIn('CONTESTED', p.stderr)
        k = self.add(GOOD.replace('| NEGATIVE-VERIFIED | implementation gap (walk) |', '| RETIRED | — |'))
        self.run_tool('close', str(k), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss', '--settled', 'P-1', ok=False)

    def test_close_test_outside_the_test_folders(self):
        n = self.add()
        for bad in ('explorations/coordinator/tools/no_such_test.py', 'explorations/coordinator/FACTS.md', 'NoSuchTest'):
            self.run_tool('close', str(n), '--commit', BASE_COMMIT, '--test', bad, ok=False)
        self.run_tool('close', str(n), '--commit', BASE_COMMIT, '--test', 'explorations/coordinator/tools/test_ledger.py')
        r = ledger.Ledger(self.path).one(n)
        self.assertEqual((r.status, r.reproducer), ('FIXED', '`explorations/coordinator/tools/test_ledger.py`'))
        k = self.add()
        self.run_tool('close', str(k), '--commit', BASE_COMMIT, '--test', 'NoSuchJUTest', ok=False)
        self.run_tool('close', str(k), '--commit', BASE_COMMIT, '--test', 'MethodSizeJUTest')
        r = ledger.Ledger(self.path).one(k)
        self.assertEqual(r.status, 'FIXED')
        self.assertRegex(r.reproducer, r'^`ProjectFortress/src/\S+/MethodSizeJUTest\.java`$')
        m = self.add()
        p = self.run_tool('close', str(m), '--commit', BASE_COMMIT, '--test', 'none', ok=False)
        self.assertIn('--note', p.stderr)
        self.run_tool('close', str(m), '--commit', BASE_COMMIT, '--test', 'none', '--note', 'a change of prose, which no test reads')
        r = ledger.Ledger(self.path).one(m)
        self.assertEqual((r.status, r.reproducer), ('FIXED', 'none'))
        self.assertEqual(r.notes, 'fixed `%s`; a change of prose, which no test reads; full text: history, R-%d' % (BASE_COMMIT[:9], m))

    # ------------------------------------------------------------ note: before the marker, its own cells

    def test_note_before_the_marker(self):
        n = self.add()
        mark = 'full text: history, row %d' % n
        self.set_row(n, notes='Seen first. ' + mark)
        self.run_tool('note', str(n), 'Seen again.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'Seen first. Seen again. ' + mark)
        self.run_tool('note', str(n), 'and seen once more')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'Seen first. Seen again. and seen once more; ' + mark)
        self.set_row(n, notes='A. %s B.' % mark)                       # text after the marker stays after it
        self.run_tool('note', str(n), 'C.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'A. C. %s B.' % mark)
        self.set_row(n, notes='As row 5 says (full text: history, row 5).')   # another row's marker is not this row's
        self.run_tool('note', str(n), 'D.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'As row 5 says (full text: history, row 5). D.')
        self.set_row(n, notes='Seen first. full text: history, R-%d' % n)   # the marker in the form R-N
        self.run_tool('note', str(n), 'Seen again.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'Seen first. Seen again. full text: history, R-%d' % n)
        self.set_row(n, notes='See R-5 (full text: history, R-%d0).' % n)  # a longer number is another row's marker
        self.run_tool('note', str(n), 'F.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'See R-5 (full text: history, R-%d0). F.' % n)
        self.set_row(n, notes='none')                                   # a note replaces notes of none
        self.run_tool('note', str(n), 'E.')
        self.assertEqual(ledger.Ledger(self.path).one(n).notes, 'E.')

    def test_note_lints_only_its_cells(self):
        n = self.add()
        self.set_row(n, spec='`basic/no-such-chapter.tex`, "Nothing"')
        self.assertIn('spec-path', failed_rules(self.run_tool('check', ok=False).stdout))
        self.run_tool('note', str(n), 'A note beside a spec cell that fails.')
        r = ledger.Ledger(self.path).one(n)
        self.assertTrue(r.notes.endswith('A note beside a spec cell that fails.'))
        self.assertEqual(r.spec, '`basic/no-such-chapter.tex`, "Nothing"')
        p = self.run_tool('note', str(n), 'x' * 700, ok=False)                 # the cells it changes are still checked
        self.assertIn('  notes-length: ', p.stderr)
        self.set_row(n, spec='z' * 400, notes='n' * 600)
        p = self.run_tool('note', str(n), 'w' * 60, ok=False)
        self.assertIn('  row-length: ', p.stderr)
        self.assertNotIn('  spec', p.stderr)
        a, b = self.legacy()                                                  # a legacy row keeps its own shape
        self.run_tool('note', str(a), 'Read again.')
        r = ledger.Ledger(self.path).one(a)
        self.assertEqual((len(r.cells), r.notes), (7, 'no reading settles it Read again.'))
        self.run_tool('note', str(b), 'Read again.')
        self.assertEqual(ledger.Ledger(self.path).one(b).split, 'lenient')

    # ------------------------------------------------------------ landing-check

    def clean_copy(self):
        """The copy with each row that fails the template replaced by GOOD under its number, its line in the history."""
        led = ledger.Ledger(self.path)
        lint = ledger.Linter(TREE, {r.num for r in led.rows})
        gone = []
        for r in led.rows:
            if lint.lint(r):
                gone.append((r.num, 'rewritten', r.line))
                led.lines[r.lineno - 1] = GOOD.replace('| ? |', '| %d |' % r.num)
        self.write(led.text())
        if gone:
            ledger.append_history(self.history, gone)

    def test_landing_check_template(self):
        self.clean_copy()
        out = self.run_tool('landing-check', self.base, ok=None).stdout       # HEAD..HEAD: no commit, no diff
        self.assertNotRegex(out, r'(?m)^(?!specification: |ledger.py landing-check: )\S')
        self.set_row(5, spec='`basic/no-such-chapter.tex`, "Nothing"')        # no history written: base-line too
        out = self.run_tool('landing-check', self.base, ok=False).stdout
        self.assertRegex(out, r'(?m)^template: row 5 \(line \d+\): spec-path: ')
        self.assertRegex(out, r'(?m)^template: \S+: base-line: row 5 at ')
        self.assertRegex(out, r'(?m)^ledger.py landing-check: %s\.\.HEAD: \d+ findings \(.*\btemplate 2\)' % self.base[:9])

    def test_landing_check_specification(self):
        """A line of the specification that names the ledger or a row is a finding; a row of an array is none."""
        names = ledger.ledger_names('The checker departs (row~404 of the\nrevival\'s gap ledger), R-87 and NEW-W-1.\n'
                                    'A row vector; row 2 of a matrix; each row\nis pasted; the new-line; rows of four.\n'
                                    'Its rows 1007 and\n1008.\n')
        self.assertEqual(names, {1: ['row~404'], 2: ['ledger', 'R-87', 'NEW-W-1'], 5: ['rows 1007 and 1008']})
        paths = ledger.Paths(argparse.Namespace(root=TREE, ledger=None, history=None))
        self.assertEqual(ledger.specification_names(paths, 'a874948ac'), [])              # the team's last commit
        at_12 = [d for kind, d in ledger.specification_names(paths, '3a84269f7')]          # a landing of the revival
        self.assertIn('Specification/appendices/changes.tex:', ' '.join(at_12))

    def test_landing_check_batch_12(self):
        """Climb batch 12's landing, 7fa767d48..3a84269f7, on the ledger and history as it left them: rung C (054c4bcfd)
        promoted the XXX test of row 642 and said the row was repaired, and the row stayed open."""
        base, end = '7fa767d48', '3a84269f7'
        self.write(git('show', '%s:%s' % (end, LEDGER_REL)))
        with open(self.history, 'w', encoding='utf-8') as f:
            f.write(git('show', '%s:explorations/fortress-gap-ledger-history.md' % end))
        facts = os.path.join(self.dir, 'FACTS.md')
        facts_text = git('show', '%s:explorations/coordinator/FACTS.md' % end)
        with open(facts, 'w', encoding='utf-8') as f:
            f.write(facts_text)
        positions = os.path.join(self.dir, 'POSITIONS.md')
        with open(positions, 'w', encoding='utf-8') as f:
            f.write(git('show', '%s:explorations/coordinator/POSITIONS.md' % end))
        args = ('landing-check', base, '--head', end, '--facts', facts, '--positions', positions)
        out = self.run_tool(*args, ok=False).stdout
        self.assertRegex(out, r'(?m)^xxx-gone: ProjectFortress/compiler_tests/XXXInferResultOnlyLabelBody\.test, deleted: row 642 \(CONTESTED\)')
        self.assertNotRegex(out, r'xxx-gone: .*XXXMethodStaticArgsBoundNamesOther')                # its rows closed in the range
        self.assertRegex(out, r'(?m)^commit-says-fixed: 054c4bcfd .*row 642 \(CONTESTED\)')
        self.assertNotRegex(out, r'commit-says-fixed: .*row (644|651) ')                # closed in the range
        self.assertRegex(out, r'(?m)^template: row 642 \(line \d+\): reproducer-path: ')
        self.assertNotIn('base-', out)                                                   # rows 660 to 670 are new: allowed
        # the gather's FACTS entry for rung C called the row fixed
        self.assertRegex(out, r'(?m)^record: FACTS\.md, "The compiled checker gives a call its expected type.*": row 642 \(CONTESTED\) called fixed: .*rows 560, 627, 642, 644 and 651 fixed')
        self.assertEqual(len(re.findall(r'(?m)^record: ', out)), 1)
        # an entry the range changed that calls the open row fixed, and one that calls a closed row open
        changed = next(ln for ln in facts_text.split('\n') if ln.startswith('- **The one library\'s `narrowToRange`'))
        with open(facts, 'w', encoding='utf-8') as f:
            f.write(facts_text.replace(changed, changed + ' Row 642 is fixed. Row 644 stays open.'))
        out = self.run_tool(*args, ok=False).stdout
        self.assertRegex(out, r'(?m)^record: FACTS\.md, "The one library\'s `narrowToRange`.*": row 642 \(CONTESTED\) called fixed')
        self.assertRegex(out, r'(?m)^record: FACTS\.md, "The one library\'s `narrowToRange`.*": row 644 \(FIXED\) called open')
        # the same in the form R-N
        with open(facts, 'w', encoding='utf-8') as f:
            f.write(facts_text.replace(changed, changed + ' R-642 is fixed. R-644 stays open. R-6420 is fixed.'))
        out = self.run_tool(*args, ok=False).stdout
        self.assertRegex(out, r'(?m)^record: FACTS\.md, "The one library\'s `narrowToRange`.*": row 642 \(CONTESTED\) called fixed: .*R-642 is fixed')
        self.assertRegex(out, r'(?m)^record: FACTS\.md, "The one library\'s `narrowToRange`.*": row 644 \(FIXED\) called open: .*R-644 stays open')
        self.assertNotIn('row 6420', out)
        # an entry the range did not change is not read: from the end of the batch, the entry that calls row 642 fixed is unchanged
        with open(facts, 'w', encoding='utf-8') as f:
            f.write(facts_text)
        out = self.run_tool('landing-check', end, '--head', end, '--facts', facts, '--positions', positions, ok=False).stdout
        self.assertNotRegex(out, r'(?m)^(record|xxx-gone|commit-says-fixed|subject-names-row): ')

    # ------------------------------------------------------------ facts-extract reads through ledger.py

    def facts_extract(self, *queries):
        p = subprocess.run([sys.executable, FACTS_EXTRACT, '--root', self.dir] + list(queries), capture_output=True, text=True)
        self.assertNotIn('Traceback', p.stderr)
        return p

    def test_facts_extract(self):
        for name in ('FACTS.md', 'INDEX.md'):
            open(os.path.join(self.dir, 'explorations', 'coordinator', name), 'w').close()
        led = ledger.Ledger(self.path)
        out = self.facts_extract('ledger:83').stdout
        self.assertIn('fortress-gap-ledger.md:%d\n%s' % (led.one(83).lineno, '\n'.join(led.one(83).header + [led.one(83).line])), out)
        out = self.facts_extract('ledger-find:opr', '--check').stdout
        self.assertRegex(out, r'ledger-find:opr\s+\d+ ledger rows')
        r = next(r for r in led.rows if len(re.findall(r'[A-Za-z]{6,}', r.claim)) >= 3)
        words = re.findall(r'[A-Za-z]{6,}', r.claim)[:3]
        out = self.facts_extract('ledger-find:' + ' '.join(words)).stdout
        self.assertIn('%d | %s | ' % (r.num, r.status), out)
        n = self.add(section=self.last)
        out = self.facts_extract('ledger:%d' % n).stdout
        self.assertIn('## ' + self.last, out)
        self.assertIn('| %d | a nested subscript' % n, out)


    # ------------------------------------------------------------ row citations: R-N and the prose forms (citations.py)

    def write_file(self, rel, text):
        path = os.path.join(self.dir, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
        return path

    def read_file(self, rel):
        with open(os.path.join(self.dir, rel), encoding='utf-8') as f:
            return f.read()

    def test_citation_forms(self):
        known = set(range(1, 1000)) - {148}
        def cites(text):
            return [(c.form, c.numbers, c.left) for c in citations.parse_rows(text, known)]
        self.assertEqual(cites('row 307.'), [('row N', [307], None)])
        self.assertEqual(cites('Row 82, then'), [('Row N', [82], None)])
        self.assertEqual(cites('rows 306 and 307'), [('rows N and M', [306, 307], None)])
        self.assertEqual(cites('rows 587, 591 and 612)'), [('rows N, M, K', [587, 591, 612], None)])
        self.assertEqual(cites('rows 523 to 525;'), [('rows N to M', [523, 524, 525], None)])
        self.assertEqual(cites('rows 523-525'), [('rows N-M', [523, 524, 525], None)])
        self.assertEqual(cites('rows 145 to 150'), [('rows N to M', [145, 146, 147, 148, 149, 150], None)])
        self.assertEqual(cites('rows 544/534'), [('rows N/M', [544, 534], None)])
        self.assertEqual(cites('the row-336 bullet'), [('row-N', [336], None)])
        self.assertEqual(cites('(row~774 of'), [('row~N', [774], None)])
        self.assertEqual(cites('gap-ledger rows (100, 815)'), [('rows (N, M)', [100, 815], None)])
        self.assertEqual(cites('siblings: 25, 305, 307. The'), [('siblings: N, M', [25, 305, 307], None)])
        self.assertEqual(cites('rows 306\nand 307 hold'), [('rows N and M', [306, 307], None)])
        self.assertEqual(cites('row 307 and 761'), [('rows N and M', [307, 761], None)])
        # no row: a length, a thousands comma, a date, a unit, a path, a row of no ledger
        for text in ('row 1129 of 1,200, claim 253', '(row 996, notes 689)', 'notes 664, row 985.', 'Refused: row 1,201',
                     'rows 541 s', 'postmortem-2026-11-30-row-932/REPORT.md', 'row (43)'):
            self.assertEqual(cites(text), [], text)
        self.assertEqual(cites('row 3, 2026-11-30 17:49'), [('row N', [3], None)])
        self.assertEqual(cites('rows 412, 2026-11-30'), [('row N', [412], None)])
        self.assertEqual(cites('row 846, 1095 characters'), [('row N', [846], None)])     # a singular word takes no comma list
        self.assertEqual(cites('rows 306 and 2 others')[0][1], [306])
        self.assertEqual(cites('rows: 53 in section 3'), [('rows: N', [53], 'the colon form, which also counts')])
        self.assertEqual(cites('row 2048')[0][2], 'not a row of the ledger: 2048')
        self.assertTrue(cites('rows 640 to 794')[0][2].startswith('a range of 640 to 794'))
        self.assertEqual(citations.parse_rows('rows 640 to 794')[0].numbers, [640, 794])      # a span: its two ends
        # the new form, written out
        t = 'See rows 523 to 525, rows 306 and 307, Row 82; siblings: 25, 305. Also gap-ledger rows (100, 815).'
        out, at = [], 0
        for c in citations.parse_rows(t, known):
            out += [t[at:c.start], citations.rewritten(c, t, known)]
            at = c.end
        self.assertEqual(''.join(out) + t[at:], 'See R-523, R-524, R-525, R-306 and R-307, R-82; siblings: R-25, R-305. Also gap-ledger rows (R-100, R-815).')
        self.assertEqual(citations.rewritten(citations.parse_rows('rows 145 to 150', known)[0], 'rows 145 to 150', known),
                         'R-145, R-146, R-147, R-149, R-150')                                  # 148 is vacant
        # whole numbers: F-87 is not F-878, R-307 not R-3070; a comma, a full stop or a parenthesis follows a citation
        self.assertEqual(citations.key_spans('F-87, F-878, (F-87). xF-87 F-87-x F-87a', 'F-87'), [(0, 4), (14, 18)])
        self.assertEqual(citations.spans_citing('R-307, R-3070, R-30. row 3070; rows 305 to 308.', 'R-307'), [(0, 5), (31, 46)])
        self.assertEqual(citations.spans_citing('row 30 and rows 30, 31', 'R-3'), [])
        self.assertEqual(citations.rows_cited('siblings: 25, 305. R-307 and rows 523 to 525.', own=305), [25, 307, 523, 524, 525])
        self.assertTrue(citations.contains('f-8', 'see f-8.') and not citations.contains('f-8', 'see f-87'))
        self.assertTrue(citations.contains('row 30', 'row 30.') and not citations.contains('row 30', 'row 307'))
        self.assertTrue(citations.contains('numbers', 'the numbers tower'))

    def test_facts_extract_rows(self):
        for name in ('FACTS.md', 'INDEX.md'):
            open(os.path.join(self.dir, 'explorations', 'coordinator', name), 'w').close()
        n = self.add()
        m = self.add(GOOD.replace('(made up for this test)', '(made up again)'))
        self.set_row(m, notes='siblings: %d. Also R-%d0, a longer number.' % (n, n))
        self.write_file('explorations/notes/a.md', 'Row %d holds it.\nNot row %d0 nor R-%d0 nor R-%d-x.\nR-%d, and (R-%d).\n'
                        'rows %d to %d\n`R-%d` in code\n' % (n, n, n, n, n, n, n - 2, n, n))
        self.write_file('explorations/fortress-gap-ledger-history.md', '### Row %d\n\nrewritten\n\n| %d | old |\n' % (n, n))
        led = ledger.Ledger(self.path)
        out = self.facts_extract('R-%d' % n).stdout
        self.assertIn('fortress-gap-ledger.md:%d\n%s' % (led.one(n).lineno, '\n'.join(led.one(n).header + [led.one(n).line])), out)
        self.assertEqual(self.facts_extract('R-%d' % n).stdout.split('\n')[3:], self.facts_extract('ledger:%d' % n).stdout.split('\n')[3:])
        out = self.facts_extract('R-%d+' % n).stdout
        self.assertIn('pointed to by 1 row (R-%d)' % m, out)
        self.assertIn('fortress-gap-ledger.md:%d\n%s' % (led.one(m).lineno, led.one(m).line), out)
        for k in (1, 3, 4, 5):
            self.assertIn('explorations/notes/a.md:%d: ' % k, out)
        self.assertNotIn('explorations/notes/a.md:2: ', out)
        self.assertIn('cited on 4 lines of 1 other file', out)
        self.assertIn('and on 1 line of the history files and transcripts, not printed', out)
        out = self.facts_extract('R-%d+' % m).stdout
        self.assertIn('points to 1 row (R-%d)' % n, out)
        self.assertNotIn('R-%d0' % n, out.split('\n')[2])
        out = self.facts_extract('history:R-%d' % n).stdout
        self.assertIn('### Row %d\n\nrewritten' % n, out)
        p = self.facts_extract('R-99999', '--check')
        self.assertEqual(p.returncode, 1)
        self.assertIn('no row 99999', p.stdout)
        # a heading that cites a row reads alike in either form, as a history's provenance cites it from before the rewrite
        self.write_file('explorations/notes/h.md', '# A note\n\n## 3. Row 676: where the fix belongs\n\nText.\n\n## 4. R-696: the change\n\nMore.\n')
        for q in ('3. Row 676: where the fix belongs', '3. R-676: where', 'R-696: the change', 'row 696: the change'):
            p = self.facts_extract('doc:explorations/notes/h.md#' + q)
            self.assertEqual(p.returncode, 0, q + p.stdout)
        self.assertEqual(citations.keyed('3. Row 676 and rows 5 to 7: x'), '3. R-676 and R-5, R-6, R-7: x')

    # ------------------------------------------------------------ split

    def split_fixture(self):
        """A row n to split, a row m that cites it, and a file that cites it in four forms and once not."""
        n = self.add()
        m = self.add(GOOD.replace('(made up for this test)', '(made up again)'))
        self.set_row(m, notes='siblings: %d. See R-%d too.' % (n, n))
        self.write_file('explorations/notes/b.md', 'The defect is row %d.\nRows 5 and %d differ.\nNot row %d0.\nrows %d to %d\n' % (
            n, n, n, n - 2, n))
        kept = self.row_file(GOOD.replace('| ? |', '| %d |' % n).replace('(made up for this test)', '(made up, the kept part)'))
        new = self.row_file(GOOD.replace('a nested subscript `x[i][j]` fails', 'a subscript then a superscript fails').replace(
            '(made up for this test)', '(made up, the new part)'))
        return n, m, kept, new

    def test_split(self):
        n, m, kept, new = self.split_fixture()
        k = m + 1
        led = ledger.Ledger(self.path)
        old_n, old_m, lm = led.one(n).line, led.one(m).line, led.one(m).lineno
        before, notes = self.read(), self.read_file('explorations/notes/b.md')
        p = self.run_tool('split', str(n), kept, new, '--dry-run')
        lines = [ln for ln in p.stdout.split('\n') if ln and not ln.startswith('#')]
        self.assertEqual(sorted(lines), sorted(['explorations/fortress-gap-ledger.md:%d keep %d' % (lm, n)] +
                                               ['explorations/notes/b.md:%d keep %d' % (x, n) for x in (1, 2, 4)]))
        self.assertIn('R-%d new' % k, p.stdout)
        self.assertEqual((self.read(), self.read_file('explorations/notes/b.md')), (before, notes))
        self.assertFalse(os.path.exists(self.history))
        # refused, and nothing written: no repoint file; one that misses a citation; a target that is no part; a broken line
        p = self.run_tool('split', str(n), kept, new, ok=False)
        self.assertIn('writes nothing until --repoint FILE', p.stderr)
        full = ['explorations/fortress-gap-ledger.md:%d %d' % (lm, k), 'explorations/notes/b.md:1 R-%d' % k,
                'explorations/notes/b.md:2 keep %d' % n, 'explorations/notes/b.md:4 %d' % k]
        for bad, says in ((full[1:], 'is not judged'), (full[:3] + ['explorations/notes/b.md:4 5'], 'is not a part of the split'),
                          (full + ['explorations/notes/b.md:3 keep %d' % n], 'cites nothing'), (full[:3] + ['b.md:4 to %d' % k], 'refused')):
            p = self.run_tool('split', str(n), kept, new, '--repoint', self.row_file('\n'.join(bad)), ok=False)
            self.assertIn(says, p.stderr)
        p = self.run_tool('split', str(n), kept, self.row_file(GOOD.replace('NEGATIVE-VERIFIED', 'FIXED soon')),
                          '--repoint', self.row_file('\n'.join(full)), ok=False)
        self.assertIn('  status: ', p.stderr)
        gone = GOOD.replace('| NEGATIVE-VERIFIED |', '| FIXED |').replace('| none |', '| fixed `%s` |' % BASE_COMMIT[:9])
        p = self.run_tool('split', str(n), kept, self.row_file(gone), '--repoint', self.row_file('\n'.join(full)), ok=False)
        self.assertIn('would be FIXED: a part of a split is an open row; a part whose gap is gone gets no line', p.stderr)
        self.assertEqual((self.read(), self.read_file('explorations/notes/b.md')), (before, notes))
        self.assertFalse(os.path.exists(self.history))
        # applied
        p = self.run_tool('split', str(n), kept, new, '--repoint', self.row_file('\n'.join(full)))
        self.assertIn('row %d: split; R-%d new' % (n, k), p.stdout)
        self.assertIn('3 citations repointed, 1 kept', p.stdout)
        led = ledger.Ledger(self.path)
        self.assertIn('(made up, the kept part)', led.one(n).line)
        self.assertIn('(made up, the new part)', led.one(k).line)
        self.assertEqual(led.one(k).section, led.one(n).section)
        self.assertEqual(led.one(k).lineno, led.one(m).lineno + 1)
        self.assertEqual(led.one(m).notes, 'siblings: R-%d. See R-%d too.' % (k, k))
        self.assertEqual(self.read_file('explorations/notes/b.md'), 'The defect is R-%d.\nRows 5 and %d differ.\nNot row %d0.\nR-%d, R-%d, R-%d\n' % (
            k, n, n, n - 2, n - 1, k))
        hist = self.history_text()
        self.assertIn('### Row %d\n\nsplit into R-%d and R-%d; this row keeps the part on its new line\n\n%s\n' % (n, n, k, old_n), hist)
        self.assertIn('### Row %d\n\nsplit off R-%d; the line it was split from\n\n%s\n' % (k, n, old_n), hist)
        self.assertIn('### Row %d\n\nits citation of R-%d repointed to R-%d at R-%d\'s split\n\n%s\n' % (m, n, k, n, old_m), hist)
        self.assertNotIn('base-line', failed_rules(self.run_tool('check', '--base', self.base, ok=None).stdout))
        # a closed row is not split
        self.run_tool('close', str(k), '--commit', BASE_COMMIT, '--test', 'XXXAsExpr.fss')
        p = self.run_tool('split', str(k), self.row_file(GOOD), new, '--dry-run', ok=False)
        self.assertIn('a closed row is not split', p.stderr)

    # ------------------------------------------------------------ the rewrite of row citations

    def test_rewrite_row_citations(self):
        files = {
            'explorations/r.md': 'See row 5, rows 6 and 7, rows 8 to 10, Row 12; siblings: 5, 6.\n'
                                 'A `row 5` span stays. Rows: 5 stays. Not row 1,200 nor row 2048. rows 640 to 794.\n'
                                 'The table, row 5 of the matrix.\n',
            'explorations/fortress-gap-ledger-history.md': 'row 5\n',
            'explorations/coordinator/FACTS-history.md': 'row 5\n',
            'Specification/x.tex': 'row~5\n',
            'explorations/conversations/c.md': 'row 5\n',
            'explorations/coordinator/postmortem-x/transcript-index.md': 'row 5\n',
            'ProjectFortress/tests/T.fss': '(* ledger row 5 (* nested row 6 *) *)\nx = "ledger row 5 (* row 5 *)"\n',
            'explorations/t.py': '# row 5\ns = "row 5"  # rows 6 and 7\n',
        }
        for rel, text in files.items():
            self.write_file(rel, text)
        tool = os.path.join(TOOLS, 'rewrite-row-citations.py')
        out_dir = os.path.join(self.dir, 'dry')
        args = [sys.executable, tool, '--root', self.dir] + sorted(files)
        p = subprocess.run(args + ['--out', out_dir], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        for rel, text in files.items():
            self.assertEqual(self.read_file(rel), text)                     # a dry run changes nothing
        counts = self.read_file('dry/counts.md')
        self.assertIn('| `rows N to M` | 1 |', counts)
        self.assertIn('| `siblings: N, M` | 1 |', counts)
        self.assertIn('| `explorations` | 8 | 13 |', counts)                 # r.md 6, t.py 2 comments
        self.assertIn('| `ProjectFortress` | 2 | 2 |', counts)
        self.assertIn('| in a history file | 2 |', counts)
        self.assertIn('| in a transcript | 2 |', counts)
        self.assertIn('| in the specification | 1 |', counts)
        self.assertIn('| inside a code span | 1 |', counts)
        self.assertIn('| the colon form, which also counts | 1 |', counts)
        aid = self.read_file('dry/aid.tsv')
        self.assertRegex(aid, r'explorations/r\.md\t3\t[^\n]*(table|matrix)')
        left = self.read_file('dry/left.tsv')
        self.assertIn('not a row of the ledger: 2048', left)
        self.assertIn('a range of 640 to 794', left)
        p = subprocess.run(args + ['--write'], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.read_file('explorations/r.md'),
                         'See R-5, R-6 and R-7, R-8, R-9, R-10, R-12; siblings: R-5, R-6.\n'
                         'A `row 5` span stays. Rows: 5 stays. Not row 1,200 nor row 2048. rows 640 to 794.\n'
                         'The table, R-5 of the matrix.\n')
        self.assertEqual(self.read_file('ProjectFortress/tests/T.fss'), '(* ledger R-5 (* nested R-6 *) *)\nx = "ledger row 5 (* row 5 *)"\n')
        self.assertEqual(self.read_file('explorations/t.py'), '# R-5\ns = "row 5"  # R-6 and R-7\n')
        for rel in ('explorations/fortress-gap-ledger-history.md', 'explorations/coordinator/FACTS-history.md', 'Specification/x.tex',
                    'explorations/conversations/c.md', 'explorations/coordinator/postmortem-x/transcript-index.md'):
            self.assertEqual(self.read_file(rel), files[rel], rel)

    def test_rewrite_row_citations_ledger(self):
        """The ledger's rows are rewritten through its history, so that check --base holds; a row that the rewrite
        would take past a length limit stays as it is."""
        n = self.add()
        m = self.add(GOOD.replace('(made up for this test)', '(made up again)'))
        self.set_row(n, notes='siblings: 5, 6. As row 7 says; rows 8 to 10 too.')
        long_notes = 'rows 1 to 12. ' + 'x' * (700 - len('rows 1 to 12. ') - 2)
        self.set_row(m, notes=long_notes)
        old_n = ledger.Ledger(self.path).one(n).line
        tool = os.path.join(TOOLS, 'rewrite-row-citations.py')
        p = subprocess.run([sys.executable, tool, '--root', self.dir, '--write', '--out', os.path.join(self.dir, 'dry'), LEDGER_REL],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        led = ledger.Ledger(self.path)
        self.assertEqual(led.one(n).notes, 'siblings: R-5, R-6. As R-7 says; R-8, R-9, R-10 too.')
        self.assertEqual(led.one(m).notes, long_notes)
        self.assertIn('### Row %d\n\nits citations written R-N by rewrite-row-citations.py\n\n%s\n' % (n, old_n), self.history_text())
        self.assertIn("the row would pass the template's notes limit", self.read_file('dry/left.tsv'))
        out = self.run_tool('check', '--base', self.base, ok=None).stdout
        self.assertNotIn('base-line', failed_rules(out))
        self.assertFalse([ln for ln in out.split('\n') if 'row %d ' % n in ln and 'length' in ln])

if __name__ == '__main__':
    unittest.main()
