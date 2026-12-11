#!/usr/bin/env python3
"""Tests of evidence.py's cites.md, over a made-up record and a made-up fortress-repo skill in a temporary git
repository of three commits (the batch's base, its landing and the worktree's head); the tree is not touched.

usage: python3 explorations/coordinator/tools/record-landing/test_evidence.py [-v]
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.realpath(__file__))
TOOLS = os.path.dirname(HERE)
EVIDENCE = os.path.join(HERE, 'evidence.py')
# The worktree's own tools that evidence.py imports or runs, copied into the made-up worktree.
COPIED = ('record.py', 'ledger.py', 'citations.py', 'facts-extract.py', 'facts-extract.sh')
BATCH = '99'
SKILL = '.claude/skills/fortress-repo/'

HEAD = '| # | claim | status | class | spec citation | reproducer | found by | notes / workaround |\n|---|---|---|---|---|---|---|---|\n'


def row(num, claim, status):
    return '| %d | %s (made up for this test) | %s | implementation gap (walk) | silent | none | test_evidence.py | none |\n' % (num, claim, status)


def ledger(status5, claim6):
    return ('# The gap ledger (made up for this test)\n\n## 1. Syntax: made up\n\n' + HEAD
            + row(5, 'a nested subscript fails under walk, at 1 to 2 ns a check and 64 % of a loop', status5)
            + row(6, claim6, 'NEGATIVE-VERIFIED')
            + row(50, 'a row that no commit changes', 'NEGATIVE-VERIFIED')
            + row(55, 'another row that no commit changes', 'NEGATIVE-VERIFIED'))


def facts(f2):
    return ('<!-- FACTS, made up for this test. -->\n\n# Facts\n\n## Execution\n\n'
            '- F-1 **Walk evaluates `alpha-term` in parallel.** Its defect is R-5, "a nested subscript".\n'
            '- F-2 **The compiled path boxes `beta-term`.** %s\n'
            '- F-20 **An entry that no commit changes.** It holds `gamma-term` and cites R-50 and R-55.\n' % f2)


POSITIONS = '<!-- POSITIONS, made up for this test. -->\n\n# Positions\n\n## Rules\n\n- P-1 **A decision.** It rests on F-20.\n'

# The skill at the worktree's head. Each passage names what its words say; the test's assertions name the lines.
SKILL_MD = '\n'.join([
    '# The skill (made up for this test)',                                        # 1
    '',                                                                           # 2
    'A rule that rests on F-2: the compiled path boxes it.',                      # 3 names F-2
    '',                                                                           # 4
    'A rule that rests on F-20 alone, which no commit changed.',                  # 5 names nothing changed
    '']) + '\n'
PART = '\n'.join([
    '# A part (made up for this test)',                                           # 1
    '',                                                                           # 2
    '**A passage on a closed row.** Walk fails at a nested subscript (R-5).',     # 3 names R-5, closed
    '',                                                                           # 4
    '**A passage on rows that no commit changed.** See R-50 and R-55, and xR-5.',  # 5 names nothing changed
    '',                                                                           # 6
    '**A passage in the prose form.** Its defect is row 6 of the ledger.',        # 7 names R-6, rewritten
    '',                                                                           # 8
    '**A passage that shares a term.** Write `beta-term` here.',                  # 9 shares `beta-term` with F-2
    '']) + '\n'
SOURCES = '\n'.join([
    '# Sources of this skill (made up for this test)',                            # 1
    '',                                                                           # 2
    '## revival-changes.md',                                                      # 3
    '',                                                                           # 4
    '- The passage on a closed row: R-5, and F-2.',                               # 5 names F-2 and R-5
    '- The passage on rows that no commit changed: R-50, F-20.',                  # 6 names nothing changed
    '']) + '\n'


def section(text, title):
    """The lines of cites.md under the "## " heading that starts with title, up to the next one."""
    m = re.search(r'^## ' + re.escape(title) + r'[^\n]*\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1) if m else None


class EvidenceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.mkdtemp(prefix='test-evidence-')
        d = cls.dir
        tools = os.path.join(d, 'explorations/coordinator/tools')
        os.makedirs(tools)
        for name in COPIED:
            shutil.copy2(os.path.join(TOOLS, name), tools)
        for rel in ('explorations/reviews/batch-%s-review.md' % BATCH, 'explorations/compile-ladder/climb-batch-%s/RECORD.md' % BATCH):
            cls.put(rel, '# Made up for this test\n\n## Part 4\n\nNothing.\n')
        cls.git('init', '-q')
        cls.commit('base', {
            'explorations/coordinator/FACTS.md': facts('It boxes each number, and pays the check of R-5 at each access.'),
            'explorations/coordinator/POSITIONS.md': POSITIONS,
            'explorations/coordinator/FACTS-history.md': '# FACTS history (made up for this test)\n',
            'explorations/coordinator/POSITIONS-history.md': '# POSITIONS history (made up for this test)\n',
            'explorations/fortress-gap-ledger.md': ledger('NEGATIVE-VERIFIED', 'a reduction cannot be an operand'),
            'explorations/coordinator/PLAN.md': '# Plan (made up for this test)\n\n## Now\n\n- Nothing.\n',
            'explorations/coordinator/review-queue.md': '# The review queue (made up for this test)\n\n## (b) Open\n\n1. An item on F-1.\n',
            'explorations/coordinator/INDEX.md': '# Index (made up for this test)\n\n- `explorations/a.md`: a note on F-1.\n',
            SKILL + 'SKILL.md': SKILL_MD,
            SKILL + 'references/revival-changes.md': PART,
            SKILL + 'references/sources.md': SOURCES,
        })
        cls.base = cls.head()
        # The landing changes F-2, cutting its R-5, and closes R-5; after it, the landing's own steps rewrite R-6's claim.
        cls.commit('landing', {
            'explorations/coordinator/FACTS.md': facts('It boxes each number, also inside a specialised class. No share of its time is measured.'),
            'explorations/fortress-gap-ledger.md': ledger('FIXED', 'a reduction cannot be an operand'),
        })
        cls.landing = cls.head()
        cls.commit('after the landing', {
            'explorations/fortress-gap-ledger.md': ledger('FIXED', 'a reduction is a FlowExpr, so it cannot be an operand'),
        })
        cls.at = cls.head()
        cls.out = os.path.join(d, 'run')
        p = subprocess.run([sys.executable, EVIDENCE, '--root', d, '--batch', BATCH, '--base', cls.base, '--landing', cls.landing,
                            '--at', cls.at, '--out', cls.out], capture_output=True, text=True)
        cls.run_out = p.stdout + p.stderr
        cls.code = p.returncode
        cls.cites = ''
        path = os.path.join(cls.out, 'cites.md')
        if os.path.exists(path):
            with open(path, encoding='utf-8') as f:
                cls.cites = f.read()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.dir)

    @classmethod
    def put(cls, rel, text):
        path = os.path.join(cls.dir, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)

    @classmethod
    def git(cls, *args):
        return subprocess.run(['git', '-C', cls.dir, '-c', 'user.name=test', '-c', 'user.email=test@example.invalid',
                               '-c', 'commit.gpgsign=false'] + list(args), capture_output=True, text=True, check=True).stdout

    @classmethod
    def commit(cls, message, files):
        for rel, text in files.items():
            cls.put(rel, text)
        cls.git('add', '--', *files)
        cls.git('commit', '-q', '--no-verify', '-m', message)

    @classmethod
    def head(cls):
        return cls.git('rev-parse', '--short=9', 'HEAD').strip()

    def test_runs(self):
        self.assertEqual(self.code, 0, self.run_out[-3000:])
        self.assertNotIn('Traceback', self.run_out)

    # ---- the form R-N, matched whole, in the record's own files: what evidence.py read before the skill

    def test_entries_name_rows_whole(self):
        other = section(self.cites, 'Other entries')
        self.assertIsNotNone(other, self.cites)
        self.assertRegex(other, r'(?m)^- F-1 \(FACTS\.md:\d+\) names R-5: ')      # R-5, closed at the landing
        self.assertNotIn('F-20', other)                                            # R-50 and R-55 are not R-5
        self.assertNotRegex(other, r'(?m)^- P-1 ')                                  # F-20 is not F-2

    # ---- the changed entries that name a changed entry or row, now or at the base

    def test_changed_entry_keeps_the_row_it_named_at_the_base(self):
        part = section(self.cites, 'The changed entries that name a changed entry or row')
        self.assertIsNotNone(part, 'no section of the changed entries in cites.md:\n' + self.cites)
        # F-2 named R-5 at the base; the landing cut the name and closed the row: the link to the claim it rested on
        self.assertRegex(part, r'(?m)^- F-2 \(FACTS\.md:\d+\) at the base only, R-5 \(closed as FIXED\): .*It boxes each number, and pays the check of R-5 at each access\.')
        self.assertNotRegex(part, r'(?m)^- F-1 ')                                    # F-1 is not changed: "Other entries" holds it

    def test_claim_of_no_measurement_beside_the_figure_it_named(self):
        part = section(self.cites, 'The claims of no measurement beside a measurement')
        self.assertIsNotNone(part, 'no section of the claims of no measurement in cites.md:\n' + self.cites)
        # F-2 says that its time is not measured; R-5, which it named at the base, holds a figure of the same check
        self.assertRegex(part, r'(?m)^- F-2 \(FACTS\.md:\d+\): .*No share of its time is measured\.$')
        self.assertRegex(part, r'(?m)^  - R-5 \(closed as FIXED\), claim now: .*1 to 2 ns a check and 64 % of a loop')
        self.assertNotRegex(part, r'(?m)^- F-(1|20) ')                               # no claim of no measurement

    # ---- the skill's passages

    def test_skill_passages_name_changed_entries_and_rows(self):
        part = section(self.cites, "The fortress-repo skill's passages")
        self.assertIsNotNone(part, 'no section of the skill in cites.md:\n' + self.cites)
        self.assertRegex(part, r'(?m)^- `SKILL\.md:3` names F-2: A rule that rests on F-2')
        self.assertRegex(part, r'(?m)^- `references/revival-changes\.md:3` names R-5 \(closed as FIXED\): ')
        self.assertRegex(part, r'(?m)^- `references/revival-changes\.md:7` names R-6 \(rewritten: claim\): ')

    def test_skill_numbers_match_whole(self):
        part = section(self.cites, "The fortress-repo skill's passages") or ''
        self.assertNotIn('SKILL.md:5', part)                    # F-20 is not F-2
        self.assertNotIn('revival-changes.md:5', part)          # R-50, R-55 and xR-5 are not R-5

    def test_skill_sources_lines(self):
        part = section(self.cites, "The skill's sources")
        self.assertIsNotNone(part, 'no section of the skill\'s sources.md in cites.md:\n' + self.cites)
        self.assertRegex(part, r'(?m)^- `references/sources\.md:5`, under "revival-changes\.md", names F-2 and R-5 \(closed as FIXED\): ')
        self.assertNotIn('sources.md:6', part)

    def test_skill_passages_that_share_terms(self):
        part = section(self.cites, "The skill's passages that share terms")
        self.assertIsNotNone(part, 'no section of the skill\'s shared terms in cites.md:\n' + self.cites)
        self.assertRegex(part, r'(?m)^- F-2: `references/revival-changes\.md:9` \(`beta-term`\)')
        self.assertNotIn('F-20', part)

    def test_entries_part_stays_last(self):
        # sort.md reads the entries that share terms as "the last part of cites.md"
        heads = re.findall(r'(?m)^## (.*)$', self.cites)
        self.assertTrue(heads and heads[-1].startswith('The entries that share terms'), heads)

    # ---- a replay at a commit whose tools have no citations.py (written on 2026-12-02)

    def test_worktree_without_citations(self):
        old = tempfile.mkdtemp(prefix='test-evidence-old-')
        try:
            wt = os.path.join(old, 'wt')
            shutil.copytree(self.dir, wt, ignore=shutil.ignore_patterns('run', '__pycache__'))
            os.remove(os.path.join(wt, 'explorations/coordinator/tools/citations.py'))
            out = os.path.join(old, 'run')
            p = subprocess.run([sys.executable, EVIDENCE, '--root', wt, '--batch', BATCH, '--base', self.base, '--landing', self.landing,
                                '--at', self.at, '--out', out], capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, (p.stdout + p.stderr)[-3000:])
            with open(os.path.join(out, 'cites.md'), encoding='utf-8') as f:
                self.assertEqual(f.read(), self.cites)
        finally:
            shutil.rmtree(old)


if __name__ == '__main__':
    unittest.main()
