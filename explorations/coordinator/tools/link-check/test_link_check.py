#!/usr/bin/env python3
# test_link_check.py: tests link-check.sh on classes made by hand (HandMade.java), one fault at a time.
#
#     python3 explorations/coordinator/tools/link-check/test_link_check.py
#
# For each kind of finding, the class with the fault gives one line under "new:", and the same class without it "new: none".
# So a tool that reads nothing, or that judges nothing, fails here. It needs a built tree, as link-check.sh does
# (LINK_TREE names another), and takes about a minute.
import glob, os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.environ.get('LINK_TREE') or os.path.abspath(os.path.join(HERE, *['..'] * 4))
JAVA = '/usr/lib/jvm/java-25-openjdk-amd64/bin/java'
ASM = [j for j in glob.glob(TREE + '/ProjectFortress/third_party/asm/asm-9*.jar') if 'sources' not in j]

# The line that each fault gives, and the word that its case holds.
FAULTS = {
    'NO METHOD': ('NO METHOD: help of T$Helper, once', 'help(): void of T$Helper, in run of T'),
    'UNION': ('NO METHOD: takeUnion-> of T$Helper, once', 'takeUnion[\\T, X\\]->(java/lang/Object): java/lang/Object of T$Helper, in eitherUnion[\\T, X\\]->Union[\\T, X\\] of T$Box[\\X\\]'),
    'NO FIELD': ('NO FIELD: count of T$Helper, once', 'count: int of T$Helper, in run of T'),
    'NO CLASS': ('NO CLASS: T$Gone, once', 'T$Gone, in run of T'),
    'NO BODY': ('NO BODY: area of T$Shape, once', 'T$Square has no area(): int, which nothing read calls'),
    'PAWN': ('NO BODY: area\u2659 of T$Shape, once', 'T$Square has no area\u2659(): int, called in run of T'),
    'WRONG CALL': ('WRONG CALL: help of T$Helper, once', "a call without an object, of an object's method: help(): void of T$Helper"),
    'NOT ALLOWED': ('NOT ALLOWED: help of T$Helper, once', 'private: help(): void of T$Helper'),
    'CLASS FILE': ('CLASS FILE: count twice in T$Helper, once', 'T$Helper declares count twice'),
    'VERIFIER': ('VERIFIER: pick of T, once', 'pick(int): java/lang/String of T: '),
}


def report(*args):
    p = subprocess.run([HERE + '/link-check.sh', *args], capture_output=True, text=True, encoding='utf-8')
    return p.returncode, p.stdout, p.stderr


class LinkCheck(unittest.TestCase):
    def made(self, folder, *case):
        env = dict(os.environ, LC_ALL='C.UTF-8')
        env.pop('JAVA_TOOL_OPTIONS', None)
        subprocess.run([JAVA, '-cp', ASM[0], HERE + '/HandMade.java', folder, *case], check=True, env=env, stderr=subprocess.DEVNULL)

    def test_each_fault_is_reported_and_its_repair_is_not(self):
        for fault, (line, text) in FAULTS.items():
            with self.subTest(fault), tempfile.TemporaryDirectory() as d:
                self.made(d, fault)
                code, out, err = report(d)
                self.assertEqual((code, err), (0, ''))
                self.assertIn('new: 2\n' if fault == 'NO CLASS' else 'new: 1\n', out)
                self.assertIn('  ' + line + '\n      ' + text, out)
        with tempfile.TemporaryDirectory() as d:
            self.made(d, 'NONE', 'mended')
            code, out, err = report(d)
            self.assertEqual((code, err), (0, ''))
            self.assertIn('new: none\n', out)
            self.assertIn('5 classes read', out)
            self.assertIn('right as it is: 1 abstract methods of a name with \u2659', out)
            self.assertIn('not checked: 1 uses of classes that the class loader makes', out)

    def test_a_known_case_hides_no_other(self):
        """One member that is not there, called by an expected failure (known.tsv, an-XXX-test) and by another class after it."""
        with tempfile.TemporaryDirectory() as d:
            self.made(d, 'BESIDE A KNOWN ONE')
            code, out, err = report('-o', d + '/cases', d)
            self.assertEqual((code, err), (0, ''))
            self.assertIn('new: 1\n  NO METHOD: help of T$Helper, once\n      help(): void of T$Helper, in run of T\n', out)
            self.assertIn('known: an-XXX-test once\n', out)
            with open(d + '/cases', encoding='utf-8') as f:
                self.assertEqual([('an-XXX-test', 'T$Helper.help()V in XXXT.run()V'), ('new', 'T$Helper.help()V in T.run()V')], [(l.split('\t')[0], l.rstrip('\n').split('\t')[3]) for l in f])

    def test_nothing_to_read_is_no_clean_result(self):
        with tempfile.TemporaryDirectory() as d:
            os.mkdir(d + '/bytecode_cache')
            self.assertIn('NOTHING READ', report(d)[1])
            self.assertEqual(2, report(d + '/bytecode_cache')[0])


if __name__ == '__main__':
    unittest.main()
