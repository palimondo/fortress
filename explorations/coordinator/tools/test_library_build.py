#!/usr/bin/env python3
"""Tests of library-build.sh and library-same.py, with a stand-in for the compiler: python3 -B test_library_build.py

The stand-in keeps one jar for each component, made from the component's source and the compiler's stamp. It makes a jar
again only if there is none, or if the file "stale" is absent and the jar was made from something else."""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FORTRESS = r'''#!/usr/bin/env python3
import os, sys, zipfile
root = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
one = os.environ.get('FORTRESS_LIBRARY') == 'one'
caches = os.environ.get('FORTRESS_CACHES') or os.path.join(root, 'default_repository', 'caches-one' if one else 'caches')
open(os.path.join(root, 'calls'), 'a').write('%s %s\n' % (os.path.basename(caches), sys.argv[1]))
names = [os.path.basename(sys.argv[2])[:-4]] if sys.argv[1] == 'compile' else 'AnyType FortressBuiltin FortressLibrary RangeInternals NativeArray FlatString String List Stream NatReflect TypeProxy Writer CovariantCollection OneShotFlag'.split()
if os.path.exists(os.path.join(root, 'broken')) and 'CompilerLibrary' in names: sys.exit(1)
read = lambda p: open(p).read() if os.path.exists(p) else ''
os.makedirs(os.path.join(caches, 'bytecode_cache'), exist_ok=True)
for n in names:
    jar = os.path.join(caches, 'bytecode_cache', ('' if n == 'CompilerSystem' else 'fortress.') + n + '.jar')
    text = read(os.path.join(root, 'stamp')) + read(os.path.join(root, 'src', n))
    if os.path.exists(jar) and (os.path.exists(os.path.join(root, 'stale')) or zipfile.ZipFile(jar).read(n + '.class').decode() == text): continue
    with zipfile.ZipFile(jar, 'w') as z:
        z.writestr(n + '.class', text); z.writestr(n + '$1.class', 'x')
if one: print('OK (28 tests)')
'''
bad = 0


def check(ok, name, *more):
    global bad
    bad += not ok
    print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': ' + ' | '.join(map(str, more))))


root = tempfile.mkdtemp()


def put(p, t='', x=False):
    p = os.path.join(root, p)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w').write(t)
    if x:
        os.chmod(p, 0o755)


def build(*args):
    r = subprocess.run(['bash', os.path.join(root, 'explorations/coordinator/tools/library-build.sh')] + list(args), cwd=root, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


for f in ('library-build.sh', 'library-same.py'):
    os.makedirs(os.path.join(root, 'explorations/coordinator/tools'), exist_ok=True)
    shutil.copy(os.path.join(HERE, f), os.path.join(root, 'explorations/coordinator/tools', f))
put('bin/fortress', FORTRESS, True)
put('ProjectFortress/x')
put('stamp', 'compiler 1\n')
kept = lambda d: sorted(os.listdir(os.path.join(root, 'default_repository', d, 'bytecode_cache')))
rc, out = build()
check(rc == 0 and len(kept('caches')) == 5 and len(kept('caches-one')) == 14, 'the incremental build fills the tree\'s two folders', rc, out)
rc, out = build('--from-nothing', 'tmp/x')
check(rc == 0 and 'library prelude: 10 class files compared, 0 differ' in out and 'library one: 28 class files compared, 0 differ' in out, 'the same from nothing: no difference', rc, out)
put('src/List', 'an edit')
build()
rc, out = build('--from-nothing', os.path.join(root, 'tmp/x'))
check(rc == 0, 'after an edit that the caches saw: no difference', rc, out)
put('src/List', 'a second edit')
put('src/CompilerBuiltin', 'an edit')
put('stale')
build()
os.remove(os.path.join(root, 'stale'))
rc, out = build('--from-nothing', 'tmp/x')
check(rc == 1 and 'LIBRARY DIFFERS\tone\tList\tList.class' in out and 'LIBRARY DIFFERS\tprelude\tCompilerBuiltin\tCompilerBuiltin.class' in out and '1 differ' in out, 'after an edit that the caches missed: each class file named', rc, out)
check(len(kept('caches')) == 5 and len(kept('caches-one')) == 14 and len(os.listdir(os.path.join(root, 'tmp/x/one/bytecode_cache'))) == 14, 'and both sets are still there')
os.remove(os.path.join(root, 'default_repository/caches/bytecode_cache/CompilerSystem.jar'))
rc, out = build('--from-nothing', 'tmp/x')
check(rc == 1 and 'NO JAR\tprelude\tCompilerSystem' in out, 'a jar that is not there: said', rc, out)
build()
C = 'default_repository/caches/'
put('ProjectFortress/build/implementation.stamp', 'b2 java 25\n')
for n, stamp in ('Old', 'b1'), ('New', 'b2'):
    put(C + 'analyzed_cache/%s-1.jar' % n)
    put(C + 'analyzed_cache/%s-1.jar.fingerprint' % n, 'unit %s.fss\ncompiler %s java 25\n' % (n, stamp))
    os.symlink('../analyzed_cache/%s-1.jar' % n, os.path.join(root, C, 'bytecode_cache', n + '.jar'))
    os.mkdir(os.path.join(root, C, 'bytecode_cache', n + '.parts'))
    os.symlink('../../analyzed_cache/%s-1.jar' % n, os.path.join(root, C, 'bytecode_cache', n + '.parts', n + '.jar'))
    put(C + 'nativewrapper_cache/native/p/%s.class' % n)
    put(C + 'nativewrapper_cache/native/p/%s.class.fingerprint' % n, 'compiler %s java 25\njava p/%s 1\n' % (stamp, n))
rc, out = build()
wrappers = sorted(os.listdir(os.path.join(root, C, 'nativewrapper_cache/native/p')))
check(rc == 0 and len(kept('caches')) == 7 and 'New.jar' in kept('caches') and 'New.parts' in kept('caches') and wrappers == ['New.class', 'New.class.fingerprint'] and '2 names of another build' in out,
      'names that lead to another build\'s code go, a linked program\'s parts with its name, and this build\'s stay', rc, out, kept('caches'), wrappers)
check(os.path.exists(os.path.join(root, C, 'analyzed_cache/Old-1.jar')), 'and the other build\'s code stays')
put('broken')
rc, out = build()
check(rc == 1 and 'NOT COMPILED: ../Library/CompilerLibrary' in out, 'a component that does not compile: said', rc, out)
rc, out = build('--from-nothing')
check(rc == 2, 'no folder named: the usage', rc, out)
shutil.rmtree(root)
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
