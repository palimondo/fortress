#!/usr/bin/env python3
"""Tests of turn.py on a small tree and on lines that `fortress junit` printed: python3 -B test_turn.py"""
import contextlib, importlib.util, io, os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.realpath(__file__))

# What `fortress junit` printed at 63c7fb2c28 against the one library, without the Java stacks.
OUT = '''. compile compiler_tests/XXXGoneA 
 Saw failure, but did not satisfy compile_err_contains; expected
is not defined
F. compile compiler_tests/XXXGoneB 
 Missing expected failure 
F. link compiler_tests/XXXGoneC  OK (time = 130ms)
. compile compiler_tests/XXXStillE /home/x/ProjectFortress/compiler_tests/XXXStillE.fss:6:15:
    Right-hand side has type String, but declared type is ZZ32.
File XXXStillE.fss has 1 error.

 Saw failure, but did not satisfy compile_err_contains; expected
is not defined
F.F. link compiler_tests/KeyG  OK (time = 212ms)
. run compiler_tests/XXXGoneC (942ms) PASS
Failed to satisfy run_err_contains; expected
oops
F. run compiler_tests/XXXGoneD (647ms) PASS
Did not see expected failure
F. run compiler_tests/XXXWrongF (1216ms) wrong 3
Failed to satisfy run_out_contains; expected
wrong 4
F. run compiler_tests/XXXRenderH (3674ms) REACHED
FAIL: J3/0:any =/= J3/0:one; a stand-in
Failed to satisfy run_err_contains; expected
any =/= one
F. run compiler_tests/KeyG (1364ms) PASS
Passed

Time: 9.794
There were 8 failures:
1) /home/x/ProjectFortress/compiler_tests/KeyG.test(com.sun.fortress.tests.unit_tests.FileTests$1)junit.framework.AssertionFailedError: /home/x/ProjectFortress/compiler_tests/KeyG.test: nothing reads run_out_contians

FAILURES!!!
Tests run: 11,  Failures: 8,  Errors: 0
'''

PROGRAM = 'component %s\n%sexport Executable\nrun(): () = println("PASS")\nend\n'
TREE = {
    'compiler_tests/XXXAlone.fss': PROGRAM % ('XXXAlone', ''), 'compiler_tests/XXXAlone.test': 'tests=XXXAlone\nrun\n',
    'compiler_tests/AloneLink.test': 'tests=XXXAlone\nlink\n',
    'compiler_tests/XXXHelped.fss': PROGRAM % ('XXXHelped', 'import Help.{...}\n'), 'compiler_tests/XXXHelped.test': 'tests=XXXHelped\nrun\n',
    'compiler_tests/Help.fsi': 'api Help\nend\n', 'compiler_tests/Help.fss': 'component Help\nexport Help\nend\n',
    'compiler_tests/XXXSharing.fss': PROGRAM % ('XXXSharing', 'import Both.{...}\n'), 'compiler_tests/XXXSharing.test': 'tests=XXXSharing\nrun\n',
    'compiler_tests/Stays.fss': PROGRAM % ('Stays', 'import Both.{...}\n'), 'compiler_tests/Stays.test': 'tests=Stays\nlink\nrun\n',
    'compiler_tests/Both.fsi': 'api Both\nend\n', 'compiler_tests/Both.fss': 'component Both\nexport Both\nend\n',
    'one_library_tests/Twice.test': 'tests=Twice\nlink\n', 'library_tests/Twice.test': 'tests=Twice\nlink\n',
}


class TurnTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        root = os.path.realpath(self.dir.name)
        for f, text in TREE.items():
            p = os.path.join(root, 'ProjectFortress', f)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'w') as o: o.write(text)
        for c in (['init', '-q'], ['add', '.'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 't']):
            subprocess.run(['git', '-C', root] + c, check=True)
        self.back = os.getcwd(); os.chdir(root)
        spec = importlib.util.spec_from_file_location('turn', HERE + '/turn.py')
        self.turn = importlib.util.module_from_spec(spec); spec.loader.exec_module(self.turn)

    def tearDown(self):
        os.chdir(self.back); self.dir.cleanup()

    def there(self, *files): return [f for f in files if os.path.exists('ProjectFortress/' + f)]

    def said(self, f, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out): f(*args)
        return out.getvalue()

    def test_verdicts(self):
        """A failure that is gone is `gone` too where the test has a key, which then finds nothing to match."""
        got = {k: self.turn.verdict(k, t) for k, t in self.turn.cases(OUT.split('\n')).items()}
        want = {'XXXGoneA': 'gone', 'XXXGoneB': 'gone', 'XXXStillE': 'message'}
        for p, v in want.items(): self.assertEqual(got['compile', 'compiler_tests/' + p], v, p)
        want = {'XXXGoneC': 'gone', 'XXXGoneD': 'gone', 'XXXWrongF': 'message', 'XXXRenderH': 'message', 'KeyG': 'ok'}
        for p, v in want.items(): self.assertEqual(got['run', 'compiler_tests/' + p], v, p)

    def test_every_failure_is_shown(self):
        """An unread key is a failing test without a step or a program."""
        said = self.said(self.turn.failures, OUT)
        self.assertIn('nothing reads run_out_contians', said)
        self.assertIn('8 cases to look at', said)

    def test_a_name_without_its_folder(self):
        self.assertEqual(self.turn.place('XXXAlone.test'), 'compiler_tests/XXXAlone.test')
        self.assertEqual(self.turn.place('ProjectFortress/compiler_tests/XXXAlone.test'), 'compiler_tests/XXXAlone.test')
        for wrong in ('Nowhere.test', 'Twice.test'):
            with self.assertRaises(SystemExit): self.turn.place(wrong)

    def test_promote(self):
        self.said(self.turn.promote, 'XXXAlone.test')
        self.assertEqual(self.there('one_library_tests/Alone.fss', 'one_library_tests/Alone.test', 'compiler_tests/AloneLink.test', 'compiler_tests/XXXAlone.fss'),
                         ['one_library_tests/Alone.fss', 'one_library_tests/Alone.test'])

    def test_promote_takes_what_the_program_imports(self):
        self.said(self.turn.promote, 'XXXHelped.test')
        self.assertEqual(self.there('one_library_tests/Help.fsi', 'one_library_tests/Help.fss', 'compiler_tests/Help.fsi', 'compiler_tests/Help.fss'),
                         ['one_library_tests/Help.fsi', 'one_library_tests/Help.fss'])

    def test_promote_stops_where_another_test_needs_the_import(self):
        with self.assertRaises(SystemExit) as stop: self.turn.promote('XXXSharing.test')
        self.assertIn('compiler_tests/Both.fsi', str(stop.exception))
        self.assertIn('compiler_tests/Stays.test', str(stop.exception))
        self.assertEqual(self.there('compiler_tests/XXXSharing.fss', 'compiler_tests/Both.fsi', 'one_library_tests/Sharing.fss'),
                         ['compiler_tests/XXXSharing.fss', 'compiler_tests/Both.fsi'])


if __name__ == '__main__':
    unittest.main(warnings='ignore')
