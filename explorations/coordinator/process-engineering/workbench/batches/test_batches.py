#!/usr/bin/env python3
"""Tests of the lens "batches": the script half on small invented texts and on commits of main that no longer change, the checks of a reader's
answer, and the lens as it is stored. Run: python3 -I test_batches.py (some seconds; it reads git and writes nothing)."""
import json, os, subprocess, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import join, read, batches                                                # noqa: E402,E401

JAVA = '''class Gen {
    int count;

    public void forCall(Node n) {
        if (n.big()) {
            emit(n);
        }
        done();
    }

    private String name(
            Node n) { return n.s; }
}
'''
SCALA = '''trait Functionals {
  override def checkCall(e: Expr) = e match {
    case App(f) =>
      def inner(x: Int) = x + 1
      inner(2)
    case _ => e
  }
  def other = 3
}
'''
FSS = '''trait Matrix[\\T, nat n\\]
    opr +(self, other: T): T = do
        a = self
        a end
    getter size(): ZZ32 = n
end
object Unit
end
foo(x: ZZ32): ZZ32 =
    x + 1
'''


class Methods(unittest.TestCase):
    def test_java(self):
        self.assertEqual(join.holders(JAVA, [6, 8], 'java'), {'forCall': 2})
        self.assertEqual(join.holders(JAVA, [12], 'java'), {'name': 1})
        self.assertEqual(join.holders(JAVA, [2], 'java'), {'Gen': 1})

    def test_scala(self):
        self.assertEqual(join.holders(SCALA, [5, 6, 8], 'scala'), {'checkCall': 2, 'other': 1})
        self.assertEqual(join.holders(SCALA, [4], 'scala'), {'inner': 1})

    def test_fortress(self):
        got = join.holders(FSS, [3, 5, 10], 'fss')
        self.assertEqual(sum(got.values()), 3)
        self.assertIn('foo', got)
        self.assertIn('size', got)


class Parts(unittest.TestCase):
    def test_a_file_lies_in_its_part(self):
        S = join.SRC
        for path, want in ((S + 'compiler/codegen/CodeGen.java', 'code generator'), (S + 'scala_src/typechecker/impls/Functionals.scala', 'checker'), (S + 'interpreter/evaluator/Evaluator.java', 'interpreter'),
                           (S + 'runtimeSystem/Naming.java', 'run time'), (S + 'nativeHelpers/simpleIntArith.java', 'run time'), ('Library/FortressLibrary.fss', 'library'), ('ProjectFortress/LibraryBuiltin/FortressBuiltin.fsi', 'library'),
                           ('Library/CompilerLibrary.fss', 'prelude'), ('Specification/basic/traits.tex', 'specification'), ('ProjectFortress/compiler_tests/X.fss', 'tests'), (S + 'compiler/codegen/EntryJUTest.java', 'tests'),
                           (S + 'parser/preparser/PreFortress.rats', 'front end'), (S + 'compiler/disambiguator/TypeDisambiguator.java', 'front end'), (S + 'Shell.java', 'tools'), ('build.xml', 'tools')):
            self.assertEqual(join.part(path), want, path)


class Commits(unittest.TestCase):
    """Rungs whose commits are known from the records by hand."""
    def test_a_rung_finds_its_commit(self):
        B = join.batches()
        for name, want in (('46/M', ['b8a0323de8']), ('24/G', ['c324b841c4']), ('7b/C', ['e2f1aa7e8b']), ('40b/Z', ['5c15ef575c']), ('39c/V', ['e3c1f54137'])):
            b, k = name.split('/')
            got = B[b][k]['commits']
            self.assertTrue(got, name)
            self.assertEqual([h[:9] for h in got], [h[:9] for h in want], name)

    def test_nothing_is_lost(self):
        sys.stdout = open(os.devnull, 'w')
        try:
            bad = join.check()
        finally:
            sys.stdout = sys.__stdout__
        self.assertEqual(bad, [])


class Answers(unittest.TestCase):
    u = {'unit': '46/C', 'commits': ['d53c2829b9'], 'files': {'a/CodeGen.java': [3, 1, {'forTry': 3}]}, 'tests': ['T'], 'title': 't'}
    seen = "closes 322. It takes the place of climb batch 45's rung U, castResult."
    good = dict(short='a try as an argument runs compiled', since='It runs.', effect='runs', seen='compiled', where=[['CodeGen.java', 'forTry', 'nowhere']], topics=['exceptions and exits'], rows=[322],
                earlier=[dict(unit='45', how='replaces', words="the place of climb batch 45's rung U")])

    def ask(self, **k):
        return read.rung_check(self.u, self.seen)(json.dumps({'changes': [dict(self.good, **k)]}))

    def test_a_good_answer(self):
        L, bad = self.ask()
        self.assertEqual(bad, [])
        self.assertEqual(L[0]['where'], [{'file': 'CodeGen.java', 'in': ['forTry']}])          # a method that the diff doesn't touch goes
        self.assertEqual(L[0]['earlier'][0]['unit'], '45/U')                                    # the words name the rung

    def test_a_tie_to_later_work_goes(self):
        u = dict(self.u, unit='31/K', commits=['6df780a7d0'])
        L, bad = read.rung_check(u, self.seen)(json.dumps({'changes': [self.good]}))
        self.assertEqual((L[0]['earlier'], bad), ([], []))

    def test_what_is_refused(self):
        for k in (dict(where=[['Other.java']]), dict(rows=[999]), dict(topics=['weather']), dict(effect='better'), dict(short=' '.join(['w'] * 20)),
                  dict(earlier=[dict(unit='45/U', how='mends', words='a fault that nobody named')]), dict(earlier=[dict(unit='99/Z', how='mends', words='castResult')])):
            self.assertTrue(self.ask(**k)[1], k)


class Stored(unittest.TestCase):
    def setUp(self):
        self.L = batches.Lens()

    def test_every_rung_that_landed_was_read(self):
        self.assertEqual([n for n, (u, d) in self.L.U.items() if read.readable(u) and not u['changes']], [])
        self.assertEqual([b for b, d in self.L.B.items() if not b.startswith('beside') and not d['theme']], [])

    def test_the_lens_is_that_of_main(self):
        U = join.units()
        have = {h for u, d in self.L.U.values() for h in u['commits']}
        late = [h for b, u in U.items() for h in [h for r in u['rungs'].values() for h in r['commits']] + u['beside'] if h not in have]
        if late:
            print('\n%d commits of the original tree are not in the lens yet; read.py --add BATCH' % len(late), file=sys.stderr)

    def test_ties_lead_to_something(self):
        for c in self.L.changes():
            for e in c['earlier']:
                self.assertTrue(not e['unit'] or read.known_unit(e['unit']) and read.when(e['unit']) <= read.join.known(c['u']['commits'][-1])['date'], (c['unit'], e))

    def test_the_commands_answer(self):
        for a, want in ((['31'], 'batch 31'), (['46/M'], 'ClassPlan.java'), (['--file', 'CodeGen.java', '--in', 'evalArg'], '46/A'), (['--row', 'R-1796'], '46/C'), (['--entry', 'P-204'], '46/'), (['--ties', 'mends'], 'mends'),
                        (['--parts', 'interpreter', '--from', '2026-10'], '2026-10'), (['--part', 'checker', 'numeral'], 'numeral'), (['--commit', 'd53c2829b9'], '46/C'), ([], 'batch')):
            r = subprocess.run([sys.executable, join.HERE + 'batches.py', *a], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[-500:])
            self.assertIn(want.replace('batch', '46') if not a else want, r.stdout, a)


if __name__ == '__main__':
    unittest.main()
