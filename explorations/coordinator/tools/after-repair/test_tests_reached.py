#!/usr/bin/env python3
"""Tests of tests-reached.py on a small tree: python3 -B test_tests_reached.py"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    'tests/A.fss': 'component A\nimport Helper.{f}\nexport Executable\nend\n',
    'tests/B.fss': '(* import Helper.{f} stands in a comment only *)\ncomponent B\nexport Executable\nend\n',
    'tests/C.fss': 'component C\nexport { C, Executable }\nend\n', 'tests/C.test': 'load_err_contains=x\n',
    'tests/Uses.fss': 'component Uses\nimport api {Other, Second}\nexport Executable\nend\n',
    'test_library/Helper.fss': 'component Helper\nimport Deep.{g}\nexport Helper\nend\n', 'test_library/Helper.fsi': 'api Helper\nend\n',
    'test_library/Deep.fss': 'component Deep\nexport Deep\nend\n', 'test_library/C.fsi': 'api C\nend\n', 'test_library/Second.fsi': 'api Second\nend\n',
    'test_library/Lonely.fss': 'component Lonely\nexport Lonely\nend\n',
    'compiler_tests/P.fss': 'component P\nend\n', 'compiler_tests/PQ.test': '# two\ntests= P Q\ncompile\n', 'compiler_tests/Q.fss': 'component Q\nend\n',
    'compiler_tests/R.fss': 'component R\nend\n', 'compiler_tests/R.test': 'link\nrun\n', 'compiler_tests/S.fss': 'component S\nend\n',
}
CASES = [
    (['tests/A.fss'], 0, {'walk tests/A.fss', 'step7 tests/A.fss'}),
    (['tests/C.test'], 0, {'walk tests/C.fss', 'step7 tests/C.fss'}),
    (['test_library/Deep.fss'], 0, {'walk tests/A.fss', 'step7 tests/A.fss'}),              # through Helper; B names it in a comment
    (['test_library/C.fsi'], 0, {'walk tests/C.fss', 'step7 tests/C.fss'}),                 # the api that C exports
    (['test_library/Second.fsi'], 0, {'walk tests/Uses.fss', 'step7 tests/Uses.fss'}),
    (['compiler_tests/Q.fss'], 0, {'compiled compiler_tests/PQ.test'}),
    (['compiler_tests/R.fss'], 0, {'compiled compiler_tests/R.test'}),                      # no tests= line: its own name
    (['compiler_tests/Deleted.fss', 'tests/Deleted.fss'], 0, set()),
    (['compiler_tests/S.fss'], 1, {'NO-RUN compiler_tests/S.fss'}),
    (['test_library/Lonely.fss'], 1, {'NO-RUN test_library/Lonely.fss'}),
    (['src/X.java', 'tests/A.fss'], 1, {'walk tests/A.fss', 'step7 tests/A.fss', 'NOT-A-TEST src/X.java'}),
]
bad = 0
with tempfile.TemporaryDirectory() as root:
    for f, text in FILES.items():
        p = os.path.join(root, 'ProjectFortress', f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as h:
            h.write(text)
    for paths, code, want in CASES:
        r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'tests-reached.py'), '--paths'] + ['ProjectFortress/' + p for p in paths],
                           capture_output=True, text=True, env=dict(os.environ, TESTS_REACHED_ROOT=root))
        got = {' '.join(l.split('\t')[:2]).replace('ProjectFortress/', '') for l in r.stdout.splitlines() if not l.startswith('FILE')}
        files = [l.split('\t')[1].replace('ProjectFortress/', '') for l in r.stdout.splitlines() if l.startswith('FILE')]
        ok = r.returncode == code and got == want and files == [p for p in paths if not p.startswith('src/')]
        bad += not ok
        print(('ok   ' if ok else 'BAD  ') + ' '.join(paths) + ('' if ok else ': exit %d, %s\n%s' % (r.returncode, sorted(got), r.stderr)))
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
