<!-- The coordinator's proposal, not approved: drafts of the five corrections of the record's workflows that the correction map of 2026-12-02 puts first, as commits on the local branch workflow-corrections-draft, which is pushed nowhere and merged nowhere, with every changed word, the tests and their results, the choices taken and the questions for the curator. -->

# The workflow corrections that come first, drafted

These drafts are the coordinator's proposal, not approved. They are five commits on the local branch `workflow-corrections-draft`, in the worktree `/home/user/fortress-workflow-drafts`. The base is `main` at `e0864b6fa`, and the head is `f211abe77`. The branch is pushed nowhere and merged nowhere. Since `e0864b6fa`, `main` has changed none of the drafted files: `git diff --stat e0864b6fa main -- explorations/coordinator/tools/` prints nothing.

Each draft answers an item of `explorations/coordinator/process-engineering/workflow-correction-map-2026-12-02.md` ("the map"). This page holds every changed word. A brief's changed passages are quoted whole, old and new. Code is given as its diff. The paths of the briefs are under `explorations/coordinator/tools/`.

| Draft | The map's item | File | Commit |
|---|---|---|---|
| 1. The citation search reaches the skill | "For the coordinator", first bullet; Part C; Part A, item 11 (the row pattern) | `record-landing/evidence.py`, new `record-landing/test_evidence.py` | `a43a23c45` |
| 2. The sort reads it | Part A, item 11 | `record-landing/sort.md` | `0b32bc7fa` |
| 3. Admission by home | Part B, step 1 | `orientation/admission.md` | `a547372be` |
| 4. The landing's skill fixes | Part B, step 9 | `record-landing/skill-fixes.md` | `f13312077` |
| 5. No cut goes "to the report" | Part A, items 2 and 3 | `record-landing/entries.md`, `check.md`, `judge.md` | `f211abe77` |

Every `test_*.py` under `explorations/coordinator/tools/` passes in the worktree at the head. Each file was run as `cd DIR && python3 -m unittest test_NAME`.

- `checker-count/test_run.py`: 5 tests, OK.
- `distance/test_classify.py`: 13 tests, OK.
- `record-landing/test_evidence.py`: 7 tests, OK.
- `test_ledger.py`: 26 tests, OK.
- `test_record.py`: 28 tests, OK.
- `suite-compiled/test_judge.py`: 10 checks, "0 problem(s)".

No workflow script changed: `record-landing.js` and `orientation.js` are as they were.

## Draft 1. The citation search reaches the skill

**The map's items.**
- "For the coordinator", first bullet: "`evidence.py`'s `cites.md` already finds "row N", "rows N and M" and "rows N to M" in FACTS, POSITIONS, the queue and INDEX. Extend it to the skill's parts and `sources.md`".
- Part C: the three replay tests.
- Part A, item 11: the row pattern, with the form `R-307` and a whole-number match.

**The file.** `record-landing/evidence.py`. It writes the landing's evidence, and `cites.md` is one of its six files.

**The change.** `cites.md` gains three parts. They come after "INDEX lines" and before the entries' shared-terms part, which stays last:

- **"The fortress-repo skill's passages".** Each line of the skill's `SKILL.md` and of its parts under `references/`, at the worktree's head, that names a changed entry or row. Each line gives the part and the line, what it names, each row's change as `rows.md` gives it, and the sentence that names it.
- **"The skill's sources, `references/sources.md`".** Each line of the source map that names a changed entry or row, with the heading that it is under.
- **"The skill's passages that share terms with a changed entry, linked or not".** For each changed entry, the passages of `SKILL.md` and the parts that share one term with it, where at most 15 entries hold the term. At most 10 for each entry.

The row pattern is unchanged. `rows_named` already reads `R-N` through `citations.new_rows`, whose pattern `(?<![\w/?-])R-(\d+)(?!\w|-\w)` (`citations.py:44`) matches a number whole. The tools worker made that change tonight (its report, "Files"). The brief said to change the pattern only if it did not already read the form.

**The test.** `record-landing/test_evidence.py` is new, in the style of `test_ledger.py`. It builds a made-up record and a made-up skill in a temporary git repository of three commits:
- a base;
- a landing that changes F-2 and closes R-5;
- a later commit that rewrites R-6's claim.

Then it runs `evidence.py` and reads `cites.md`.

- **Before the change:** 7 tests, 3 failures. The three are `test_skill_passages_name_changed_entries_and_rows`, `test_skill_passages_that_share_terms` and `test_skill_sources_lines`: `cites.md` had no part on the skill. One of the 4 that passed is `test_entries_name_rows_whole`, which shows the existing whole-number match of `R-N`.
- **After the change:** 7 tests, OK.

**Replays on the record's own history**, with the worktree's tools: `python3 explorations/coordinator/tools/record-landing/evidence.py --root /home/user/fortress-workflow-drafts --batch B --base BASE --landing LANDING --at AT --out DIR`.

- **Test 1, climb batch 36b** (`557de08c7`, `c1e4e3085`, `dcd3f310e`).
  - The skill's passages part lists `references/revival-changes.md:112` by F-324.
  - It also lists `compiler.md:50`, `:51` and `:153` by R-1101, R-1102 and R-1103, each "closed as FIXED".
  - The shared-terms part lists, for F-324: `library.md:23`, `revival-changes.md:57`, `:93`, `:112` (linked) and `:116`. The last three come by `asFloat`, and they are the three passages that the post-batch review named false.
- **Test 3, the correction of 2026-11-30** (`35886fe96^` to `b4ebc0adf`, given as base, landing and head).
  - The skill's passages part lists `references/revival-changes.md:85` and `references/compiler.md:184`, each by "R-307 (rewritten: claim, spec, notes)".
  - The shared-terms part also gives `revival-changes.md:85` for F-129, by `NatParam` and `reflect`.
  - Such a range is not a landing's today (the map, Part C), so the replay names it by hand.
- **Test 2, R-1052 at climb batch 33:** not replayed. The update wrote the passage after that range's head (`77a3dcd55`), and the map says that Part A's extension is not needed for it.
- **The other files:** on the 36b range, the other five evidence files are byte for byte the same as before the change. `cites.md` grew from 19,789 to 28,770 bytes, and the run took 10.5 s, against 11.0 s before.

**The diff of `evidence.py`:**

~~~diff
diff --git a/explorations/coordinator/tools/record-landing/evidence.py b/explorations/coordinator/tools/record-landing/evidence.py
index 83a2164c5..773aacf2b 100755
--- a/explorations/coordinator/tools/record-landing/evidence.py
+++ b/explorations/coordinator/tools/record-landing/evidence.py
@@ -14,8 +14,11 @@ plan.md's stale list is cut:
                sections that it cites, each printed once at the end and cut at SECTION_BYTES
   rows.md      each gap-ledger row that the range opened, closed, rewrote or noted, with its claim
   cites.md     each other entry, review-queue item and INDEX line that names a changed entry or row, with
-               its file, its line and the sentence that names it; then, linked or not, the entries that
-               share terms with each changed entry (code spans and rows), for the sort's search by subject
+               its file, its line and the sentence that names it; each passage of the fortress-repo skill
+               (a line of SKILL.md or of a part under references/) and each line of its references/sources.md
+               that names one, with each row's change; then, linked or not, the skill's passages and the
+               entries that share terms with each changed entry (code spans and rows), for the sort's search
+               by subject, the entries last
   plan.md      PLAN.md's headings, the PLAN lines that the batch added, the other PLAN lines that name
                a changed entry or row, and the lines that look stale at AT: plan-moves.py --stale-at AT, each
                line whose own review-queue item is settled, each list of items that disagrees with the
@@ -394,7 +397,7 @@ def queue_items(text):
 
 
 def cites_md():
-    out = ['<!-- The record-landing workflow\'s evidence of what names a changed entry or row: each other FACTS or POSITIONS entry, review-queue item and INDEX line at %s that names an entry or a gap-ledger row that %s..%s changed, and the entries that share terms with a changed entry, linked or not, written by evidence.py. -->' % (AT, BASE, AT), '',
+    out = ['<!-- The record-landing workflow\'s evidence of what names a changed entry or row: each other FACTS or POSITIONS entry, review-queue item and INDEX line, and each passage of the fortress-repo skill and line of its sources.md, at %s that names an entry or a gap-ledger row that %s..%s changed, and the skill\'s passages and the entries that share terms with a changed entry, linked or not, written by evidence.py. -->' % (AT, BASE, AT), '',
            '# What names a changed entry or row', '',
            'The changed entries are those of `entries.md`, the changed rows those of `rows.md`. PLAN.md\'s lines are in `plan.md`. '
            'Each line below: the file and line, what it names, then each sentence that names it.', '']
@@ -431,7 +434,89 @@ def cites_md():
             out.append('- INDEX.md:%d, `%s`, names %s: %s' % (i, m.group(1) if m else '?', describe(ents, rows), ' | '.join(sentences_at(ln, spans))))
     if not n:
         out.append('None.')
-    return '\n'.join(out + shared())
+    live, terms, links, df = term_index()
+    return '\n'.join(out + skill_parts() + skill_shared(terms, df) + shared(live, terms, links, df))
+
+
+# ---------------------------------------------------------------- the fortress-repo skill
+
+SKILL = '.claude/skills/fortress-repo/'
+SKILL_SOURCES = 'references/sources.md'
+
+
+def skill_files():
+    """The fortress-repo skill's Markdown files at AT, from its folder: SKILL.md, the parts, then sources.md."""
+    r = git('ls-tree', '-r', '--name-only', AT, '--', SKILL)
+    files = [f[len(SKILL):] for f in r.stdout.split('\n') if f.endswith('.md')]
+    return sorted(files, key=lambda f: (f == SKILL_SOURCES, f != 'SKILL.md', f))
+
+
+def describe_rows(ents, rows):
+    """describe(), with each row's change from rows.md: R-5 (closed as FIXED), R-6 (rewritten: claim)."""
+    parts = [', '.join(ents)] if ents else []
+    if rows:
+        parts.append(', '.join('R-%d (%s)' % (n, ROW_CHANGES[n].replace(' (', ': ').rstrip(')')) for n in rows))
+    return ' and '.join(parts)
+
+
+def skill_parts():
+    """cites.md's parts on the skill: each passage of SKILL.md and of a part under references/, and each line of
+    references/sources.md, that names a changed entry or row."""
+    passages, src = [], []
+    for rel in skill_files():
+        head = None
+        for i, ln in enumerate(show(AT, SKILL + rel).split('\n'), 1):
+            if ln.startswith('## '):
+                head = ln[3:].strip()
+            ents, rows, spans = names(ln)
+            if not (ents or rows):
+                continue
+            said = ' | '.join(sentences_at(ln, spans))
+            if rel == SKILL_SOURCES:
+                src.append('- `%s:%d`, under "%s", names %s: %s' % (rel, i, head or 'no heading', describe_rows(ents, rows), said))
+            else:
+                passages.append('- `%s:%d` names %s: %s' % (rel, i, describe_rows(ents, rows), said))
+    return (['', "## The fortress-repo skill's passages", '',
+             'Each passage of the `fortress-repo` skill at %s (`%s`), one line of `SKILL.md` or of a part under `references/`, '
+             'that names a changed entry or row: the part and line, what it names, with each row\'s change as `rows.md` gives it, '
+             'then each sentence that names it.' % (AT, SKILL), '']
+            + (passages or ['None.'])
+            + ['', "## The skill's sources, `references/sources.md`", '',
+               'Each line of the skill\'s source map at %s that names a changed entry or row, under its heading. Under a heading '
+               'that names a part, such as "revival-changes.md", a line gives the sources of that part\'s passages; under a dated '
+               'heading, a line records a change and names its part. The passage that rests on the entry or row is in that part.' % AT, '']
+            + (src or ['None.']))
+
+
+def skill_shared(terms, df):
+    """cites.md's part on the skill's passages that share terms with a changed entry, linked or not."""
+    out = ['', "## The skill's passages that share terms with a changed entry, linked or not", '',
+           'For each entry of `entries.md` that stands at %s: each passage of the skill\'s `SKILL.md` and parts, not '
+           '`references/sources.md`, that shares with it one term that at most %d entries hold, a term as in the last part. '
+           '"linked" marks a passage that names the entry. At most %d for each entry, those with the most shared terms first. '
+           'Search further with `git grep -n -w WORD -- %s`.' % (AT, COMMON, SHARE_MAX, SKILL), '']
+    passages = []
+    for rel in skill_files():
+        if rel != SKILL_SOURCES:
+            for i, ln in enumerate(show(AT, SKILL + rel).split('\n'), 1):
+                ts = terms_of(ln)
+                if ts:
+                    passages.append(('%s:%d' % (rel, i), ts, {k for k, _ in entries_named(ln, KEYS)}))
+    n = 0
+    for k in CHANGED:
+        if k not in terms:
+            continue
+        mine = {t for t in terms[k] if df[t] <= COMMON}
+        hits = [(-len(mine & ts), j, where, sorted(mine & ts), k in named) for j, (where, ts, named) in enumerate(passages) if mine & ts]
+        if not hits:
+            continue
+        n += 1
+        hits.sort()
+        out.append('- %s: %s' % (k, '; '.join('`%s` (%s%s)' % (where, clip(', '.join(s), 160), '; linked' if linked else '')
+                                              for _, _, where, s, linked in hits[:SHARE_MAX])))
+    if not n:
+        out.append('None.')
+    return out
 
 
 # ---------------------------------------------------------------- the entries that share terms, linked or not
@@ -446,11 +531,16 @@ def terms_of(text):
     return {'`%s`' % s.strip() for s in SPAN.findall(text)} | {'R-%d' % n for n, _ in rows_named(text)}
 
 
-def shared():
+def term_index():
+    """(the entries at AT, each entry's terms, each entry's pointers, how many entries hold each term)"""
     live = [e for k, name in R.FILES.items() for e in R.RecordFile(k, name, show(AT, COORD + name)).entries if e.key]
     terms = {e.key: terms_of(e.line) for e in live}
     links = {e.key: {'%s-%s' % (m.group(1), m.group(2)) for m in R.POINTER.finditer(e.line)} for e in live}
     df = collections.Counter(t for ts in terms.values() for t in ts)
+    return live, terms, links, df
+
+
+def shared(live, terms, links, df):
     out = ['', '## The entries that share terms with a changed entry, linked or not', '',
            'For each entry of `entries.md` that stands at %s: each other entry that shares with it two terms, one gap-ledger row, '
            'or one term that at most three entries hold. A term is a code span of four characters or more, or a row that the '
~~~

**The new test, whole:**

~~~python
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
            + row(5, 'a nested subscript fails under walk', status5)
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
            'explorations/coordinator/FACTS.md': facts('It boxes each number.'),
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
        # The landing changes F-2 and closes R-5; after it, the landing's own steps rewrite R-6's claim.
        cls.commit('landing', {
            'explorations/coordinator/FACTS.md': facts('It boxes each number, also inside a specialised class.'),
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


if __name__ == '__main__':
    unittest.main()
~~~

## Draft 2. The sort reads it

**The map's items.**
- Part A, item 11: "Today it stops at the record: "check every other entry that states it" (`sort.md:42`). The three tests need this change."
- "For the coordinator", first bullet: "extend the sort's "made false" search (adjustment 11) to read it."

**The file.** `record-landing/sort.md`, the sorter's brief.

**The change.** Three passages change:
- line 19, the description of `cites.md`, names its new parts;
- line 43 is a new rule, after the "made false" rule of adjustment 11;
- in "For the coordinator", the list of skill sentences names the passages that the new rule finds.

A passage found false goes into `owed.md` by its path. `skills.sh` passes the skill writer each bullet of `owed.md`'s "For the coordinator" that matches `skill|fortress-repo|\.claude/`.

Line 19, old:

> First run the command that your launch message gives. It is `prepare.sh`. It makes the worktree and writes the evidence into the run's folder. Its six files: `entries.md` (each entry that the batch added or changed, its lines at the base and now, its history blocks with who wrote each, and the report sections that it cites); `rows.md` (each row that the batch opened, closed, rewrote or noted); `cites.md` (each other entry, queue item and INDEX line that names a changed entry or row, and, in its last part, the entries that share terms with a changed entry, linked or not); `plan.md` (PLAN's headings, the lines that the batch added, the other lines that name a changed entry or row, and the lines that look stale: a line whose own review-queue item is settled, a list of items that disagrees with the queue, a review finding that a later commit names); `checks.md` (the record's checks at the worktree's head); `sources.md` (the queries that print the review's routing part, its findings and its part for the curator, and the batch record's items for the curator and what it left for the coordinator). Read all six, and print every query of `sources.md`. The last part of `entries.md`, "The cited sections", is the entries writer's: open a section of it only where a change's ground turns on it.

Line 19, new:

> First run the command that your launch message gives. It is `prepare.sh`. It makes the worktree and writes the evidence into the run's folder. Its six files: `entries.md` (each entry that the batch added or changed, its lines at the base and now, its history blocks with who wrote each, and the report sections that it cites); `rows.md` (each row that the batch opened, closed, rewrote or noted); `cites.md` (each other entry, queue item and INDEX line that names a changed entry or row; each passage of the `fortress-repo` skill, and each line of the skill's `references/sources.md`, that names one, with each row's change; the skill's passages that share terms with a changed entry; and, in its last part, the entries that share terms with a changed entry, linked or not); `plan.md` (PLAN's headings, the lines that the batch added, the other lines that name a changed entry or row, and the lines that look stale: a line whose own review-queue item is settled, a list of items that disagrees with the queue, a review finding that a later commit names); `checks.md` (the record's checks at the worktree's head); `sources.md` (the queries that print the review's routing part, its findings and its part for the curator, and the batch record's items for the curator and what it left for the coordinator). Read all six, and print every query of `sources.md`. The last part of `entries.md`, "The cited sections", is the entries writer's: open a section of it only where a change's ground turns on it.

Line 42 is unchanged. After it comes a new line 43:

> - Check the skill in the same way. `cites.md` lists the passages of the `fortress-repo` skill to check: each passage that names a changed entry or row, each passage whose line in the skill's `references/sources.md` names one, and each passage that shares terms with a changed entry. Search the skill further by the subject's words: `git -C WORKTREE grep -n -w 'WORD' -- .claude/skills/fortress-repo/`. A passage is made false when it states what a changed entry or row no longer says, or teaches a defect whose row the range closed. Put each such passage in "For the coordinator": its path and line, as `.claude/skills/fortress-repo/references/revival-changes.md:112`, the words that are false, and the entry or row that makes them false. A passage that stays true gets no line.

Line 51, old:

> End `owed.md` with a section `## For the coordinator`: each change whose home is outside the record, one line each. These are the skill sentences that the batch made false (the review's part on them), the entries for the orientation update, a fault of the batch script or its manual, and any change to the boot note or the held list, which are the coordinator's.

Line 52, new:

> End `owed.md` with a section `## For the coordinator`: each change whose home is outside the record, one line each. These are the skill sentences that the batch made false (the review's part on them, and each passage that your check of the skill found), the entries for the orientation update, a fault of the batch script or its manual, and any change to the boot note or the held list, which are the coordinator's.

**The test.** A brief has no test of its own. The replays of draft 1 show the lines that the new rule reads.

## Draft 3. Admission by home

**The map's item.** Part B, step 1: "in place of the evidence clause, his test with the three homes. A correction for one area: not admitted, and the brief names the part and section. A defect: not admitted, and the brief names its open row, or says that none exists. A passage that rests on a row the landing closed: removed. A defect that any worker can hit and that fails silently: one line, its row and its effect, with the row named in `queue.md` for the next fix batch."

The redesign that the curator took on 2026-12-01 is in `explorations/coordinator/record-consolidation-plan.md`, "Open questions for the recap", question 3.

**The file.** `orientation/admission.md`, the orientation workflow's admission brief in update mode. The brief is rewritten, so it is given whole.

The brief, old:

> <!-- The orientation workflow's admission brief, update mode: which findings of a landing earn a place in the orientation. -->
>
> You decide which findings of a landed batch change the `fortress-repo` skill's orientation, in the Fortress revival repository. Change nothing but your report. Commit nothing. Your standard: `explorations/reviews/revival-record-synthesis.md`, "A small change to the existing process" and "Recovered admission rule, workflow runs and transcript search pointers".
>
> Your launch message names the FACTS and POSITIONS entries the landing added or changed. For each (`explorations/coordinator/tools/facts-extract.sh 'F-N+'` or `'P-N+'`): does it change what a worker must understand or do? Name the default assumption a worker would hold, the correction for revived Fortress, the consequential mistake it prevents, and the evidence of that mistake (a failure on record, the regression quiz, or the pretraining quiz). If the orientation already states it, or an area part owns it, or no worker would act differently, it is not admitted: say where it belongs instead. Read the skill's current orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, before you decide.
>
> Write `admission.md` in your folder: one row per entry, admitted or not, the reason, and for an admitted one the section it changes. Your structured result: the admitted entries, and a summary.

The brief, new:

> <!-- The orientation workflow's admission brief, update mode: which findings of a landing earn a place in the orientation, by their home, and which of its passages the landing makes false or leaves resting on a closed row. -->
>
> You decide which findings of a landed batch change the `fortress-repo` skill's orientation, in the Fortress revival repository. Change nothing but your report. Commit nothing. Your standard is the curator's test: the orientation holds only a correction of the picture of Fortress that a model brings from its pretraining, for workers in every area of the revived repository (his words of 2026-10-21, `explorations/coordinator/postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, "5. How facts reach the worker skill"). Every other finding has a home of its own.
>
> Your launch message names the FACTS and POSITIONS entries the landing added or changed. Read the skill's current orientation, `.claude/skills/fortress-repo/references/revival-changes.md`, before you decide. For each entry (`explorations/coordinator/tools/facts-extract.sh 'F-N+'` or `'P-N+'`), find its home, in this order:
>
> 1. **A defect:** the tree departs from the specification, from a decision of the curator, or from the other path. Not admitted: its home is its ledger row, and fixing it is the work (P-180). Name its open row (`facts-extract.sh 'ledger-find:WORDS'`), or say that none exists. One exception: a defect that a worker in any area can hit, and that fails silently, keeps one line in the orientation, with its row and its effect and no workaround. Name its row for the next fix batch. The line goes when the row closes.
> 2. **A correction for one area** (the interpreter, the compiled path, the library or the specification): not admitted. Its home is that area's part of the skill. Name the part and its section, for the skill writer.
> 3. **A correction of a model's picture of Fortress, for workers in every area:** admitted only with evidence of the mistake. Name the default assumption that a worker would hold, the correction for revived Fortress, the consequential mistake that it prevents, and the evidence of that mistake: a failure on record, the regression quiz, or the pretraining quiz. A worker who hit a defect is evidence of a defect, which home 1 takes. If the orientation already states the correction, or no worker would act differently, it is not admitted.
>
> Then check the orientation's passages that rest on the landing. List them with `git grep -n -w -e 'F-N' -e 'R-M' -- .claude/skills/fortress-repo/references/revival-changes.md`, for each entry of your list and each row that it cites (`facts-extract.sh 'R-M'` gives the row's status):
>
> - A passage that rests on a closed row (`FIXED`, `RETIRED` or `DUPLICATE`), or that teaches a worker to live with a defect, is removed (P-180).
> - A passage that an entry of your list makes false is rewritten by the fewest words that make it true. A one-area passage that is already in the orientation keeps its place: the curator decides each such move after he has seen it.
>
> Write `admission.md` in your folder: one row per entry, with its home (the orientation, a part and its section, or a ledger row), admitted or not, and the reason; for an admitted entry, the section that it changes. Then each passage to remove or rewrite, by its section and its first words, with the entry or row that grounds it. Your structured result: in `admitted`, each entry that changes the orientation, as an admitted correction, a silent defect's line, or the ground of a passage removed or rewritten; and a summary.

**The test.** None of its own. `orientation.js` is unchanged. Its schema for this agent (`admitted`, `summary`) still fits, since `admitted` now also holds the entry that grounds a passage removed or rewritten (Decision 9).

## Draft 4. The landing's skill fixes

**The map's items.**
- Part B, step 9: "In `skill-fixes.md`, a fix to `revival-changes.md` that adds a sentence must pass the admission test. A passage that teaches a workaround is deleted, and its row is named, as `skill-task.md` step 2 already says for a new trap."
- Part C, the R-1052 test: a flag of the cold read became the workaround "Before a compiled program relies on one, write a compiled test of it." (`8952ab629`).

**The file.** `record-landing/skill-fixes.md`, the skill writer's second task at a landing.

Line 9, old:

> - **Fix it** if the passage would send a worker wrong or make it search. Take the fix that the flag proposes, or a better one. Before you state a fact in a fix, check it in its source: the entry (`explorations/coordinator/tools/facts-extract.sh 'F-315'`), the row (`git grep -n '^| 889 ' -- explorations/fortress-gap-ledger.md`) or the code.

Line 9, new:

> - **Fix it** if the passage would send a worker wrong or make it search. Take the fix that the flag proposes, or a better one. Before you state a fact in a fix, check it in its source: the entry (`explorations/coordinator/tools/facts-extract.sh 'F-315'`), the row (`git grep -n '^| 889 ' -- explorations/fortress-gap-ledger.md`) or the code. A fix in `references/revival-changes.md` that adds a sentence must pass the orientation's admission test, its three homes (`explorations/coordinator/tools/orientation/admission.md`): only a correction of a model's picture of Fortress, for workers in every area, with evidence of the mistake. Add no sentence that fails it: name its home in your report, a part and its section or a ledger row.

Line 10 is unchanged. After it comes a new line 11:

> - **Delete** a passage that teaches a worker to live with a defect: a workaround, or a check to make before relying on a construct that a defect can break. Do not turn a flag into such a passage. Name the defect's row in your report, for the coordinator, who plans its fix, or say that no row holds it (P-180: a defect is fixed, not taught as a workaround).

**The test.** None of its own.

## Draft 5. No cut goes "to the report"

**The map's items.** Part A, items 2 and 3:
- Adjustment 2, applied on 2026-11-29 (`daf4ebafe`), sends a cut sentence "to the report section that the entry names".
- Adjustment 3 passes a cut "when the home that its provenance line names holds the cut text".

**The curator's word against them.** The curator's words of 2026-12-01, 06:10:12Z, as the map quotes them: "I'm allergic to your phrasing "goes to the report." Reports are sources for these facts, so it is already in there."

The re-sort's rule that he took (the plan, question 2, "The cut"): "`record.py set` keeps the whole earlier line in the entry's history ... Nothing "goes to the report"".

**The files.** `record-landing/entries.md` (the entries writer), `check.md` (the checker's fidelity class) and `judge.md` (the judge's verdicts).

`entries.md`, line 38, old:

> - Ask questions 3 to 5 of "What an entry is" of every sentence of each FACTS entry that you write. They move a sentence; they do not lose it: to the history, to the report section that the entry names, or to the number of another entry that says it. Only questions 1 and 2 keep a sentence past 600 characters. Detail that belongs in the skill, and that the skill does not hold, goes to your report, for the skill writer.

`entries.md`, line 38, new:

> - Ask questions 3 to 5 of "What an entry is" of every sentence of each FACTS entry that you write. A sentence that they take out is cut, or replaced by the number of another entry that says it. A cut loses nothing: its home is the entry's history, where `record.py` keeps the whole earlier line when `checks.sh` applies your file. The report section that the entry names is the entry's source and holds the detail already, so it is no home for a cut. Only questions 1 and 2 keep a sentence past 600 characters. Detail that belongs in the skill, and that the skill does not hold, goes to your report, for the skill writer.

`check.md`, line 26, old:

> - **fidelity**: by the clarity checker's step 1. The new text says no more and no less than its ground, keeps every condition, and shows no default as the curator's decision. A cut that keeps every condition is not "less": it passes when the home that its provenance line names holds the cut text. The gate's figures in F-53 and F-240 are unchanged. Read the entry's Detail too: a claim that a change extends to the landing's batch needs that batch's figures in the entry and their source in its Detail, or it says more than its evidence. For a POSITIONS change: what the curator decided, where it applies and what it requires are the same before and after. Quote both. The curator's rule of 2026-10-31 lets a sentence that the tree made false change by the fewest words, and no more.

`check.md`, line 26, new:

> - **fidelity**: by the clarity checker's step 1. The new text says no more and no less than its ground, keeps every condition, and shows no default as the curator's decision. A cut that keeps every condition is not "less": its home is the entry's history, where `record.py` keeps the whole earlier line. A report section that the provenance line names is the entry's source, not the home of a cut. The gate's figures in F-53 and F-240 are unchanged. Read the entry's Detail too: a claim that a change extends to the landing's batch needs that batch's figures in the entry and their source in its Detail, or it says more than its evidence. For a POSITIONS change: what the curator decided, where it applies and what it requires are the same before and after. Quote both. The curator's rule of 2026-10-31 lets a sentence that the tree made false change by the fewest words, and no more.

`judge.md`, line 24, old:

> Apply a change when its final text keeps the meaning of its ground, the checks that bear on it pass, and what the cold reader still raises changes no action. Hold it when it says more or less than its ground, drops a condition, or fails a check, and nothing in the folder settles it. A cut is not less than its ground when the home that its provenance line names holds the cut text. Where `check.md` named a failure and the fix round claims to settle it, read the sentence and its source yourself. You do not rewrite a text: you judge it as it stands.

`judge.md`, line 24, new:

> Apply a change when its final text keeps the meaning of its ground, the checks that bear on it pass, and what the cold reader still raises changes no action. Hold it when it says more or less than its ground, drops a condition, or fails a check, and nothing in the folder settles it. A cut that keeps every condition is not less than its ground: its home is the entry's history, where `record.py` keeps the whole earlier line. Where `check.md` named a failure and the fix round claims to settle it, read the sentence and its source yourself. You do not rewrite a text: you judge it as it stands.

**The test.** None of its own.

## Decisions

1. **The row pattern stays.** `evidence.py` already reads `R-N` whole, through `citations.py`'s `ROW_KEY`, since the tools worker's change of tonight. The alternative, a pattern of its own in `evidence.py`, would duplicate the one that every other tool shares. The brief settles this: change it "only if it does not already".

2. **A passage is one line of a skill file.** The parts hold one paragraph or one bullet a line, and the map cites passages by line (L93, L112, L116). A line in a fenced block counts too.

3. **`sources.md` is searched by number, not by quoted title.**
   - Its header says that it names FACTS entries "by their bold title".
   - But at `e0864b6fa` it cites FACTS entries by number 402 times, POSITIONS entries 196 times and rows 712 times.
   - It quotes 148 titles after "FACTS" or "POSITIONS", and only 41 of them still open a title of the record (a script run at `e0864b6fa`).
   - The alternative, matching a quoted title against a changed entry's title at the base and at the head, adds code for those 41 places.
   - No decision of the curator covers this, so I took the smaller change.

4. **For the skill, one shared term that at most 15 entries hold is enough.** For entries, the rule stays: two terms, one row, or one term that at most 3 entries hold.
   - On climb batch 36b's range, the entries' rule finds L112 only, through its number. At `dcd3f310e`, 13 entries hold `asFloat`, and L93 and L116 share no second term with F-324.
   - The map's Part C expects the shared-terms part to find L93 and L116. The pilot's test 1 is that the three `asFloat` passages are flagged (the plan, question 3; his "these tests look good for the pilot", 2026-12-01, 09:1x).
   - The looser rule finds them. Its cost on 36b: 124 passages for the 10 changed entries, cut to 68 by the limit of 10 for each entry.
   - The alternative, the entries' rule, gives fewer lines and misses two of the three passages of test 1.
   - No decision of the curator covers the threshold, so I took the reading that passes his test.

5. **The shared-terms part leaves out `sources.md`.** The source map is the ground of the passages, not a passage, and draft 1 already searches it by number.

6. **The entries' shared-terms part stays last.** `sort.md:41` reads it as "the last part of `cites.md`". A test checks the order.

7. **A row in the skill's parts carries its change**, as "R-5 (closed as FIXED)" or "R-6 (rewritten: claim)". The sorter then sees a passage that rests on a closed row without opening `rows.md`. The record's own parts of `cites.md` keep their form.

8. **The sorter also searches the skill by the subject's words.**
   - The sort already searches FACTS by words beyond `cites.md` (`sort.md:41`). The skill needs the same reach for a passage that shares no term in the form of a code span.
   - A false passage gets no change of kind or home. It is outside the record, and `owed.md`'s "For the coordinator" already holds "the skill sentences that the batch made false".
   - I changed neither the checker's brief nor the judge's: neither reads that section's skill lines today.

9. **Admission's structured result keeps its form.**
   - `orientation.js:56` ends the update when `admitted` is empty. So `admitted` also holds the entry that grounds a passage removed or rewritten.
   - Otherwise, a landing whose only effect on the orientation is a removal would end before the writer runs.
   - The alternative was a field of its own in the schema of `orientation.js`, a change of a workflow script.

10. **Admission's standard is his test of 2026-10-21**, cited from `postmortem-2026-11-24-record-regrowth/HIS-WORDS.md`, "5. How facts reach the worker skill". It replaces the synthesis's two sections, since the map says that the brief "states Astra's test, not his test of 2026-10-21".

11. **A one-area passage already in the orientation keeps its place.**
    - His answer of 2026-11-30, 21:3x (HELD): he decides each move of an area-specific correction "only after seeing, passage by passage, where each would go".
    - So in update mode only a new correction goes to its part.
    - A passage that a changed entry makes false is rewritten in place by the fewest words.

12. **What admission leaves to later steps.**
    - Admission names a defect's row "for the next fix batch" in its own `admission.md`. The map puts the row in the judge's `queue.md` (step 8), which is not drafted.
    - Admission sees a row that the landing closed only through an entry of its list (`'F-N+'` and `R-M`). Rows do not reach the update (the map, Part B, step 0, not drafted).

13. **The admission test in the skill fixes binds `revival-changes.md` only**, as the map's step 9 says. A fix in another part keeps the current rule.

14. **The threshold of 600 stays.**
    - In `entries.md:38`, "Only questions 1 and 2 keep a sentence past 600 characters" is unchanged, and so are `entries.md:48` and `check.md:27`.
    - The brief's item 5 names the home of a cut only.
    - The map reads the threshold as falling with the cut to 600, which was dropped on 2026-11-30. That reading is the question below.

15. **The footer of the commits** is the `fortress-repo` skill's, "Co-Authored-By: Claude". Its committing part requires that footer "whatever footer Claude Code suggests".

## Findings

- **The map's claim about L93 and L116 holds only under Decision 4's rule.** The map's Part C says that L93 and L116 come "through the shared-terms part". Under that part's own rule they do not: at `dcd3f310e`, 13 entries hold `asFloat`, past the bound of 3.
- **`facts-extract.sh 'F-N+'` now prints every tracked file's line that cites the entry.**
  - `--check 'F-324+'` at `e0864b6fa` reports "cited on 630 lines of 250 other files": 433,240 bytes in 17 parts.
  - The admission brief keeps the query. Its agent reads the first part, which holds the entries, unless it asks for more.

## For FACTS

None.

## Commands

- **Replay `evidence.py` on a past range** with the worktree's tools: `python3 explorations/coordinator/tools/record-landing/evidence.py --root WT --batch B --base BASE --landing LANDING --at AT --out DIR`. Any batch works whose review and batch record exist in `WT`, since the batch only names those two files and the queries of `sources.md`.
- **Run the new test:** `python3 explorations/coordinator/tools/record-landing/test_evidence.py -v`.

## Questions for the curator

1. **Does the threshold of 600 for questions 1 and 2 fall now that the cut to 600 is dropped?**
   - **The sources:**
     - Adjustment 2, which he approved on 2026-11-29 and `daf4ebafe` applied: "only questions 1 and 2 keep a sentence past 600".
     - The plan, "The openings": the cut to 600 was dropped on 2026-11-30.
     - The re-sort's rule "The cut", which he took on 2026-12-01 at 06:5x: "what the reader does not need is cut", at any length.
     - The map, Part A, item 2: "My reading: the threshold of 600 for questions 1 and 2 falls with that cut."
   - **(a) It stays.** `entries.md:38`, `entries.md:48` and `check.md:27` keep their sentences on 600. An entry past 600 then keeps only the sentences that questions 1 and 2 keep. This keeps the current behaviour.
   - **(b) It falls.** Three passages go:
     - from `entries.md:38`, the sentence "Only questions 1 and 2 keep a sentence past 600 characters.";
     - from `entries.md:48`, the clause "for an entry over 600 characters, each sentence past the 600 with the decision or the misreading that it prevents";
     - from `check.md:27`, the sentence "A sentence past 600 characters stays only when question 1 or 2 ... keeps it".

     Each sentence then answers to the six questions at any length, and 600 stays only as the check that `record.py` reports.

## The check

An Opus check of the five drafts (overnight step S27, `explorations/coordinator/overnight-2026-12-02/evidence/briefs/27-workflow-drafts-check.md`), on the branch at `f211abe77` against its base `e0864b6fa`. Each draft holds: 5 of 5. Nothing in the drafts was changed.

### What holds for all five

- **The page holds every changed word, as the commits have them.** A script compared each fenced block and each quoted passage of this page with `git show` of the branch. The diff of `evidence.py` (8,831 characters) and the new test (10,804) are equal to `git show --format= a43a23c45 -- .../evidence.py` and `git show a43a23c45:.../test_evidence.py`. Each of the 16 quoted passages of the briefs is found whole in its file, the old one at the base and the new one at the head, at the line that this page names. The two quotes of `admission.md` are the whole file at the base and at the head.
- **No change goes unquoted.** `git show --stat` gives, per commit: `sort.md` 3 insertions and 2 deletions (lines 19, 43 and 51 to 52); `admission.md` 13 and 4 (quoted whole); `skill-fixes.md` 2 and 1 (lines 9 and 11); `entries.md`, `check.md` and `judge.md` 1 and 1 each (lines 38, 26 and 24).
- **Nothing out of scope changed.** `git diff --stat e0864b6fa f211abe77` lists only the seven files of the table above. `record-landing.js`, `orientation.js`, `skills.sh`, `skill-task.md`, the orientation's `write.md` and `preserve.md`, and the places of adjustments 4 to 7, 12, 15 and 16 (`sort.md:32`, `record-clarity/assess.md`, `record-clarity/writer.md`, `judge.md:17`) are as at the base.
- **The curator's rule on the workflows** (held list, 2026-12-01, 07:2x, "correct the workflows that exist, never design anew"): each draft edits an existing brief or tool at the place that the map names; none adds a stage, an agent or a tool.

### Draft 1, `evidence.py` and `test_evidence.py` (`a43a23c45`): holds

- **The map's item.** `cites.md` gains the skill's passages, its `sources.md` lines and the skill's passages that share terms with a changed entry, before the entries' shared-terms part, which stays last as `sort.md:41` reads it. The third part goes past the entries' rule (one term that at most 15 entries hold, not 3); the map's Part C expects L93 and L116 "through the shared-terms part", and this page states the choice as Decision 4 and the finding beside it.
- **The test fails on the base and passes at the head.** The tools folder at `e0864b6fa` (`git archive`), with the head's `test_evidence.py` put beside its `evidence.py`, then `python3 test_evidence.py`:

  ```
  FAIL: test_skill_passages_name_changed_entries_and_rows (__main__.EvidenceTest...)
  FAIL: test_skill_passages_that_share_terms (__main__.EvidenceTest...)
  FAIL: test_skill_sources_lines (__main__.EvidenceTest...)
  Ran 7 tests in 0.796s
  FAILED (failures=3)
  ```

  At the head, in the worktree: `Ran 7 tests in 0.819s`, `OK`. `test_skill_numbers_match_whole` passes on the base only because the base has no skill section, so it shows the whole-number match at the head alone.
- **The tools' tests pass in the worktree at `f211abe77`** (`cd DIR && python3 -m unittest test_NAME`): `checker-count/test_run.py` 5 OK; `distance/test_classify.py` 13 OK; `record-landing/test_evidence.py` 7 OK; `test_ledger.py` 26 OK; `test_record.py` 28 OK; `suite-compiled/test_judge.py` "0 problem(s)".
- **The replay of climb batch 36b** (`557de08c7`, `c1e4e3085`, `dcd3f310e`), run again with the base's and the head's `evidence.py`: `cites.md` is 19,789 bytes and 28,770; `entries.md`, `rows.md`, `plan.md`, `checks.md` and `sources.md` are byte for byte the same (`cmp`). The head's shared-terms part of the skill:

  ```
  - F-324: `references/library.md:23` (`asFloat`); `references/revival-changes.md:57` (`a SEQV b`); `references/revival-changes.md:93` (`asFloat`); `references/revival-changes.md:112` (`asFloat`; linked); `references/revival-changes.md:116` (`asFloat`)
  ```

- **The curator's decisions that it touches.**
  - The row form `R-307`, matched whole, also before a comma or a parenthesis (held list, 2026-12-01, "07:4x to 09:2x", "His point on the tools (09:2x)"): kept. `rows_named` reads it through `citations.py:44`, `ROW_KEY = re.compile(r'(?<![\w/?-])R-(\d+)(?!\w|-\w)')`, at the base; the test's "(R-5)." and "xR-5" cases hold it. Decision 1 leaves the pattern as the brief allows.
  - His point against a script (the same held item, 07:4x: the agents judge, and use the source map with the landing's input): kept. The script lists candidates; the sorter, on Opus, judges each (draft 2).

### Draft 2, `sort.md` (`0b32bc7fa`): holds

- **The map's item.** Adjustment 11's search for what a landing makes false (`sort.md:42`, unchanged) gets a sibling rule for the skill at line 43, which reads the new parts of `cites.md`; line 19 names them, and line 52 names the found passages among "the skill sentences that the batch made false". Nothing else of the sort changes: its weights (`sort.md:32`, adjustment 7) stay.
- **The route.** A found passage goes to "For the coordinator" by its path, as `.claude/skills/fortress-repo/references/revival-changes.md:112`. `skills.sh:47`, `re.compile(r'skill|fortress-repo|\.claude/', re.I)`, passes such a bullet to the skill writer's task, so the draft needs no change of `skills.sh`, which is out of scope.
- **The curator's decisions that it touches.** P-180 ("the `fortress-repo` skill drops each passage that taught a worker to live with one"): the rule counts a passage that teaches a defect whose row the range closed as made false. His point on a closed row (held list, 2026-12-01, 07:4x: "a fix or a removal must reach the input of the skills' rewrite"): this is that route. The sort's rule that it reads no record file of the main tree (`sort.md:21`) stays: the new `git grep` runs in `WORKTREE`.

### Draft 3, `admission.md` (`a547372be`): holds

- **The map's item, Part B, step 1, clause by clause.** "his test with the three homes": the three numbered homes. "A correction for one area: not admitted, and the brief names the part and section": home 2. "A defect: not admitted, and the brief names its open row, or says that none exists": home 1. "A passage that rests on a row the landing closed: removed": the first bullet after the homes. "A defect that any worker can hit and that fails silently: one line, its row and its effect": home 1's exception. The row is named "for the next fix batch" in `admission.md`, not in `queue.md`, which is the judge's; Decision 12 says so.
- **Beyond the step's list, within the brief's standard.** The bullet "A passage that an entry of your list makes false is rewritten by the fewest words" is not in step 1's list; it is the redesign's "removal by source", which the brief names as the standard of this draft (the plan, question 3), and the map's step 3 holds the matching check in `preserve.md`, which is not drafted. The update already rewrote sentences that a landing made false (the plan, question 3: "at climb batch 33 it rewrote three sentences a landing made false").
- **The script.** `orientation.js:56`, `if (!a || !a.admitted.length) return ...`, ends the update on an empty `admitted`; Decision 9 keeps a removal from ending it, with the schema unchanged.
- **The grep.** At the base, `revival-changes.md` cites rows only in the form `R-N`: 31 lines match `R-[0-9]`, and none `rows? [0-9]+`. `facts-extract.sh 'R-307'` resolves a row (`fortress-gap-ledger.md:122`).
- **The curator's decisions that it touches.**
  - The redesign (the plan, question 3, "Taken by him"): admission by home, fork (b)'s one line removed when the row closes, removal by source. Kept, as above.
  - P-180: home 1, and the removal of a passage that teaches a worker to live with a defect. Kept.
  - His answer (3) of 2026-11-30, 21:3x (held list): a one-area correction moves only after he has seen it, passage by passage. Kept: "A one-area passage that is already in the orientation keeps its place".
  - His decision of 2026-11-30, 20:0x (held list): Astra's admission test is in the writer's instructions. Kept in substance: Astra's two clauses, an agent that acts differently and the record that shows the failure, are home 3's "no worker would act differently" and "a failure on record". The brief no longer points to the synthesis's two sections; Decision 10 gives the reason.
  - His objection to cost (held list, 2026-12-01, 07:5x): no agent is added.
- **Note, not a failure.** The orientation's writer changes the part "where `admission.md` there says a landed finding changes what a worker must understand" (`orientation/write.md:7`); it names no removal. The map's step 2 change, "Remove the passages that admission marks", is not drafted, since the brief puts step 1 alone in scope. Until it is, the writer acts on the new list only by reading `admission.md`.

### Draft 4, `skill-fixes.md` (`f13312077`): holds

- **The map's item, Part B, step 9.** "a fix to `revival-changes.md` that adds a sentence must pass the admission test": line 9's added sentences, bound to `revival-changes.md` only (Decision 13). "A passage that teaches a workaround is deleted, and its row is named, as `skill-task.md` step 2 already says for a new trap": the new line 11, whose last words follow `skill-task.md:16` ("name the row in your report, for the coordinator, who plans its fix (P-180: a defect is fixed, not taught as a workaround)"). "Do not turn a flag into such a passage" answers Part C's R-1052 case, `8952ab629`.
- **The curator's decisions that it touches.** P-180: kept. The redesign's admission (the plan, question 3): the fix round now applies it. The round's own limit, "Edit only the files that your first task changed" (`skill-fixes.md:14`), stays.

### Draft 5, `entries.md`, `check.md` and `judge.md` (`f211abe77`): holds

- **The map's items, Part A, items 2 and 3.** No line of the three briefs names a report section as the home of a cut any more: a search of `record-landing/`, `record-clarity/` and `orientation/` for "report section", "to the report" and "provenance line" at the head finds only the evidence's descriptions, the provenance line's `from`, and the clarity briefs' reading of a report as a source. The home is the entry's history: `checks.sh:8` applies the file "with record.py apply", and `record.py`'s header gives each block "the line as it stood before the change".
- **The curator's decisions that it touches.**
  - His words of 2026-12-01, 06:10:12Z (the map, Part A, item 2), and the re-sort's rule "The cut" (the plan, question 2): kept; "The report section that the entry names is the entry's source and holds the detail already, so it is no home for a cut".
  - His rule of 2026-10-31 on the fewest words (`check.md:26`, `judge.md:26`): unchanged.
  - The cut to 600 dropped (held list, 2026-11-30, 21:0x; the plan, "The openings"): the threshold's sentences at `entries.md:38`, `entries.md:48` and `check.md:27` stay as they were. The brief's item 5 names the home of a cut only, and this page puts the threshold to him as its question 1.
  - "Detail that belongs in the skill ... goes to your report, for the skill writer" stays at `entries.md:38`: a hand-over to the skill (adjustment 9), not the home of a cut.
- **`judge.md:24`'s added words** "that keeps every condition" are those of `check.md:26`; without them the sentence would pass every cut, since the history always holds the earlier line.
