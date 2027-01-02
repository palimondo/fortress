#!/usr/bin/env python3
"""Tries names-gone.py in a small repository of its own: python3 test_names_gone.py, a second; exits 1 on a fault."""
import os
import subprocess
import sys
import tempfile

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'names-gone.py')
faults = []


def check(name, got, wanted):
    print('PASS ' if got == wanted else 'FAIL ', name)
    if got != wanted:
        faults.append(name)
        print('  got    %r\n  wanted %r' % (got, wanted))


with tempfile.TemporaryDirectory() as tree:
    def git(*args):
        return subprocess.run(['git', '-C', tree, '-c', 'user.name=x', '-c', 'user.email=x', *args], capture_output=True, text=True, check=True).stdout.strip()

    def put(path, text):
        os.makedirs(os.path.dirname(os.path.join(tree, path)), exist_ok=True)
        with open(os.path.join(tree, path), 'w') as f:
            f.write(text)

    def commit():
        git('add', '-A')
        git('commit', '-q', '-m', 'x')
        return git('rev-parse', 'HEAD')

    def run(*args):
        r = subprocess.run([sys.executable, TOOL, *args], cwd=tree, capture_output=True, text=True)
        return r.stdout.splitlines() if r.returncode == 0 else r.stderr

    git('init', '-q', '-b', 'main')
    put('explorations/coordinator/FACTS.md', '# Facts\n\n- F-2 **`cellAccess` is one function**, in `VarCodeGen.emitCell`.\n- F-10 **`OldClass` names a file.**\n- F-3 **`choose` has one case, and cellAccess no backticks.**\n'
        '- F-4 **`movedName` stands elsewhere now.**\n- F-5 **`neverThere` was never in the code.**\nSee F-2 `cellAccess`.\n')
    put('ProjectFortress/src/VarCodeGen.java', 'class VarCodeGen { void emitCell() { cellAccess(); choose(); movedName(); } }')
    put('ProjectFortress/src/OldClass.bin', 'cellAccess')
    put('Library/A.fss', 'f() = 1')
    old = commit()
    put('ProjectFortress/src/VarCodeGen.java', 'class VarCodeGen { void emitCell() { } }')
    os.remove(os.path.join(tree, 'ProjectFortress/src/OldClass.bin'))
    put('Library/A.fss', 'f() = movedName')
    put('probe/record.md', '# The probe\n\nF-10 in passing.\n\n## Facts that change\n\n- F-2: a new name\n\n## Rows\n\nF-10\n')
    new = commit()
    check('the entries whose names are gone, a class by its file too, in the order of their numbers', run(old, new), ['F-2 cellAccess', 'F-10 OldClass', '2 entries name something that is gone'])
    check('   and which of them the change has handed over, by its section on facts alone', run(old, new, 'probe/record.md'),
          ['F-2 handed over cellAccess', 'F-10 NOT HANDED OVER OldClass', '2 entries name something that is gone; 1 of them stand in no hand-over'])
    put('explorations/coordinator/FACTS.md', '# Facts\n\n- F-2 **`emitCell` is one function.**\n- F-10 **`OldClass` names a file.**\n')
    check('   and with --now only what the working tree still names', run('--now', old, new), ['F-10 OldClass', '1 entries name something that is gone'])
    git('checkout', '-q', '--', 'explorations')
    check('nothing is gone between a commit and itself', run(old, old), ['0 entries name something that is gone'])
    check('a path that is not there is said, and not passed over', 'git show' in run(old, new, 'probe/none.md'), True)
    check('without commits it prints what it is for', run().startswith('names-gone.py [--now] OLD NEW'), True)
print('%d faults' % len(faults) if faults else 'All right.')
sys.exit(bool(faults))
