#!/usr/bin/env python3
"""Tests of how run.sh comes by the one library, with a stand-in for the compiler: python3 -B test_library.py

The stand-in keeps each component's jar with a record of the build that made it. "right" makes a jar again where the build
has changed, as the caches must (P-211). "stale" keeps whatever lies there."""
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TOP = os.path.abspath(os.path.join(HERE, '../../../..'))
FORTRESS = '''#!/bin/bash
# fortress junit OneLibraryComponents.test
C=$FORTRESS_CACHES ; mkdir -p "$C/bytecode_cache" "$C/analyzed_cache" ; B=$(cat build/implementation.stamp)
for c in AnyType FortressLibrary ; do
    j="$C/bytecode_cache/fortress.$c.jar"
    [ -f "$j" ] && { [ "$(cat "$j")" = "$B" ] || [ -f stale ] ; } && continue
    echo "$B" > "$j" ; echo "$B" > "$C/analyzed_cache/$c-1234.tfs" ; echo "$c" >> made
done
echo "OK (28 tests)"
'''
bad = 0


def tree():
    root = tempfile.mkdtemp()
    put = lambda p, t='', x=False: (os.makedirs(os.path.dirname(os.path.join(root, p)), exist_ok=True), open(os.path.join(root, p), 'w').write(t), x and os.chmod(os.path.join(root, p), 0o755))
    for f in ('run.sh', 'judge.py'):
        os.makedirs(os.path.join(root, 'explorations/coordinator/tools/suite-compiled'), exist_ok=True)
        shutil.copy(os.path.join(HERE, f), os.path.join(root, 'explorations/coordinator/tools/suite-compiled', f))
    for f in os.listdir(HERE):
        if f.endswith('.java'):
            shutil.copy(os.path.join(HERE, f), os.path.join(root, 'explorations/coordinator/tools/suite-compiled', f))
    put('bin/fortress', FORTRESS, True)
    put('explorations/compile-ladder/repair-r1-atomic-static/run-subset.sh', 'OUT=x\n: $((n % 10))\n', True)
    put('ProjectFortress/build/implementation.stamp', 'build 1\n')
    put('ProjectFortress/one_library_tests/OneLibraryComponents.test', '# x\ntests=../LibraryBuiltin/AnyType ../../Library/FortressLibrary\ncompile\n')
    put('list.tsv', '# none\n')
    subprocess.run(['git', 'init', '-q', root], check=True)
    return root, put


def run(root):
    r = subprocess.run(['bash', 'explorations/coordinator/tools/suite-compiled/run.sh', 'list.tsv', '-', 'gate/suite-compiled', 'out'], cwd=root, capture_output=True, text=True)
    made = os.path.join(root, 'ProjectFortress/made')
    n = open(made).read().split() if os.path.exists(made) else []
    if n:
        os.remove(made)
    p = os.path.join(root, 'gate/suite-compiled/one/root/pristine')
    files = sorted(os.path.relpath(os.path.join(w, f), p) for w, _, fs in os.walk(p) for f in fs)
    return r.stdout + r.stderr, n, files


def check(ok, name, *more):
    global bad
    bad += not ok
    print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': ' + ' | '.join(map(str, more))))


LIB = ['analyzed_cache/AnyType-1234.tfs', 'analyzed_cache/FortressLibrary-1234.tfs', 'bytecode_cache/fortress.AnyType.jar', 'bytecode_cache/fortress.FortressLibrary.jar']
root, put = tree()
out, made, files = run(root)
check(made == ['AnyType', 'FortressLibrary'] and files == LIB, 'nothing there: the compiler makes the library', out, made, files)
out, made, files = run(root)
check(made == [] and files == LIB and 'ONE-LIBRARY' not in out, 'the same build again: the compiler is asked and makes nothing', out, made)
time.sleep(1.1)
put('ProjectFortress/build/implementation.stamp', 'build 2\n')
out, made, files = run(root)
check(made == ['AnyType', 'FortressLibrary'] and 'ONE-LIBRARY' not in out, 'another build of the compiler: it makes the library again, with no folder emptied', out, made)
time.sleep(1.1)
put('ProjectFortress/build/implementation.stamp', 'build 3\n')
put('ProjectFortress/stale')
out, made, files = run(root)
check(made == [] and 'ONE-LIBRARY-STALE' in out, 'another build, and caches that give a stale answer: said, and no program runs on it', out, made)
os.remove(os.path.join(root, 'ProjectFortress/stale'))
for f in LIB + ['analyzed_cache/OneLibraryRunX-99.tfs', 'bytecode_cache/OneLibraryRunX.jar', 'analyzed_cache/File-77.tfi', 'bytecode_cache/File.jar', 'global.map', 'nativewrapper_cache/native/X.class']:
    put('gate/onelib-jars/' + f, 'build 3\n')
out, made, files = run(root)
check(made == [] and files == sorted(LIB + ['global.map', 'nativewrapper_cache/native/X.class']), 'the library that the gate\'s step 2 asked for: taken, less the suite\'s own programs, and nothing made', out, made, files)
r = subprocess.run(['bash', 'explorations/coordinator/tools/suite-compiled/run.sh', 'list.tsv', 'NOBASE', 'gate/suite-compiled', 'out'], cwd=root, capture_output=True, text=True)
check(r.returncode == 2 and 'no such base: NOBASE' in r.stderr, 'a base that is no commit: refused, and not a run without the programs of the batch', r.returncode, r.stderr)
shutil.rmtree(root)
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
