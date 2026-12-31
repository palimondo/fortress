#!/usr/bin/env python3
"""Tests of class-check.py, the gate's class check: python3 -B test_class_check.py

First with a stand-in for link-check.sh, which answers what the folder's nativewrapper_cache/answer holds. Then with link-check.sh itself,
on classes made by hand in the place of a track's: with a fault planted the step is red and names it, and without the fault it
is not (about half a minute; it needs a built tree, this one or the one that LINK_TREE names). Last, known.tsv and the
tracks against the tree: each line of known.tsv has an open row of the gap ledger."""
import glob
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = os.path.abspath(os.path.join(HERE, *['..'] * 3))
BUILT = os.path.abspath(os.environ.get('LINK_TREE') or TREE)
root, bad = tempfile.mkdtemp(), 0
at = lambda *p: os.path.join(root, *p)
T, L, C = 'explorations/coordinator/tools/', 'tmp/g/', 'ProjectFortress/test-caches/'


def put(p, t):
    os.makedirs(os.path.dirname(at(p)), exist_ok=True)
    with open(at(p), 'w', encoding='utf-8') as f:
        f.write(t)


def check(ok, name, *more):
    global bad
    bad += not ok
    print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': ' + ' | '.join(map(str, more))))


def step(part, **env):
    r = subprocess.run([sys.executable, '-B', at(T + 'class-check.py'), L, part], cwd=root, capture_output=True, text=True, encoding='utf-8', env=dict(os.environ, **env))
    return r.returncode, r.stdout + r.stderr


def folder(p, *names, answer=''):
    """A caches folder with these jars, of which the stand-in says what answer holds. It lies with the wrappers, which are copied with the jars."""
    for n in names:
        put(p + '/bytecode_cache/' + n + '.jar', n)
    put(p + '/nativewrapper_cache/answer', answer)


ONE, PRELUDE = 'fortress.FortressLibrary', 'fortress.CompilerBuiltin'
GONE = 'new\tNO METHOD: help of T$Helper\thelp(): void of T$Helper, in run of T\tT$Helper.help()V in T.run()V\n'
KNOWN = 'R-1\tNO BODY: area of T$Shape\tT$Square has no area(): int\tT$Square : area()I\n'


def tracks():
    folder(C + 'fast-onelibrary', ONE, 'OneTest')
    folder(C + 'fast-compiler', ONE, 'Compiled1')
    folder(C + 'fast-othercompiler', ONE, 'Other1')
    folder(C + 'fast-library', 'Library1')
    folder(C + 'fast-prelude', 'Prelude1')
    put(C + 'fast-compiler/bytecode_cache/%s.jar' % ONE, 'its own')


shutil.copytree(os.path.join(HERE, 'link-check'), at(T + 'link-check'))
shutil.copy(os.path.join(HERE, 'class-check.py'), at(T))
os.rename(at(T + 'link-check/link-check.sh'), at('real'))
put(T + 'link-check/known.tsv', '# rows\nR-1\t^NO BODY: area\nR-2\t^NO CLASS: gone\n')
put(T + 'link-check/link-check.sh', '''#!/bin/bash
echo "$(basename "$PWD") $*" >> %s
table=$2 ; shift 2 ; run= ; [ "$1" != -run ] || { run=$2 ; shift 2 ; }
[ ! -e "$1/nativewrapper_cache/dies" ] || { echo "link-check: it stopped" >&2 ; exit 2 ; }
[ ! -e "$1/nativewrapper_cache/killed" ] || exit 137
[ ! -e "$1/nativewrapper_cache/empty" ] || { echo "NOTHING READ: no class file in what is to be checked." ; exit 0 ; }
[ -z "$run" ] || echo "run of $run: exit $(cat "$1/run" 2>/dev/null || echo 0), last line: total 5 s"
echo "1,234 classes read, objects can be made of 5; 6 calls" ; cp "$1/nativewrapper_cache/answer" "$table"
''' % at('args'))
args = lambda: open(at('args')).read()

folder(L + 'onelib-jars', ONE, 'fortress.FlatString')
folder(L + 'suite-compiled/prelude/root/pristine', PRELUDE, 'fortress.AnyType')
tracks()
rc, out = step('suites')
check(rc == 0 and out.count('CHECKED\t') == 7 and 'NEW' not in out and out.count('1,234 classes\tnew 0\tknown none') == 7, 'the two libraries and the five tracks are read, and with nothing new it is green', rc, out)
check(sorted(os.listdir(at(L + 'class-check/fast-library/bytecode_cache'))) == ['Library1.jar', 'fortress.FlatString.jar', ONE + '.jar']
      and sorted(os.listdir(at(L + 'class-check/fast-prelude/bytecode_cache'))) == ['Prelude1.jar', 'fortress.AnyType.jar', PRELUDE + '.jar']
      and open(at(L + 'class-check/fast-compiler/bytecode_cache/%s.jar' % ONE)).read() == 'its own',
      'what a track did not compile of its library comes from the gate\'s, the prelude for the prelude\'s track alone, and what it did is its own', os.listdir(at(L + 'class-check/fast-library/bytecode_cache')))
check(os.path.exists(at(L + 'class-check/fast-compiler/bytecode_cache/Compiled1.jar')) and os.path.exists(at(C + 'fast-compiler/bytecode_cache/Compiled1.jar')), 'the tracks\' jars stand with the gate\'s logs too', os.listdir(at(C)))

shutil.rmtree(at(C))
put(L + 'class-check/fast-compiler/nativewrapper_cache/answer', KNOWN + KNOWN)      # what the stand-in says of the folder that was copied
rc, out = step('suites')
check(rc == 0 and 'CHECKED\tfast-compiler\t1,234 classes\tnew 0\tknown R-1 2\n' in out, 'run again when testSystem has deleted test-caches: it reads the folders that it kept; and a known finding is told, not red', rc, out)

tracks()
shutil.rmtree(at(C + 'fast-compiler'))
folder(C + 'fast-compiler', ONE, 'Compiled2', answer=KNOWN + GONE + GONE)
put(L + 'onelib-jars/nativewrapper_cache/answer', GONE)
rc, out = step('suites')
check(rc == 1 and out.count('NEW\t') == 1 and 'NEW\tNO METHOD: help of T$Helper\tone-library 1, fast-compiler 2\thelp(): void of T$Helper, in run of T\n' in out, 'a new finding is red, named once, with each folder that has it', rc, out)
check(os.listdir(at(L + 'class-check/fast-compiler/bytecode_cache')) .count('Compiled1.jar') == 0 and 'one-library.tsv' in os.listdir(at(L + 'class-check')), 'a second testFast\'s folder takes the place of the first\'s, and every case stands in a table', os.listdir(at(L + 'class-check')))
put(L + 'onelib-jars/nativewrapper_cache/answer', ''.join(GONE.replace('help of', 'help%d of' % i) for i in range(45)))
rc, out = step('suites')
check(rc == 1 and out.count('NEW\t') == 41 and 'NEW\tand 6 more findings' in out, 'forty findings are named, and the rest counted', rc, out)

folder(L + 'onelib-jars', ONE)
tracks()
shutil.rmtree(at(C + 'fast-library'))           # which the testFast before left, and is not read in its place
os.remove(at(C + 'fast-othercompiler/bytecode_cache/Other1.jar'))
put(C + 'fast-compiler/nativewrapper_cache/dies', '')
put(C + 'fast-onelibrary/nativewrapper_cache/empty', '')
rc, out = step('suites')
check(rc == 1 and out.count('NOT CHECKED\t') == 4 and out.count('testFast left no program in') == 2 and 'fast-compiler\tlink-check: it stopped' in out and 'fast-onelibrary\tNOTHING READ' in out,
      'red too: a track that is missing, one that holds the library alone, a check that fails, and one that reads nothing', rc, out)
put(L + 'onelib-jars/nativewrapper_cache/killed', '')
check('NOT CHECKED\tone-library\tthe system stopped it\n' in step('suites')[1], 'and a reading that the system killed for memory, which it says')
shutil.rmtree(at(L + 'onelib-jars'))
check('NOT CHECKED\tone-library\tno fortress.FortressLibrary.jar in' in step('suites')[1], 'and a library that is not there')

MG = L + 'microgpt-compiled/'
for program, source in (('MicroGptFlatQuick', 'c4/w/src'), ('MicroGptAplQuick', 'apl/x/mg'), ('MicroGptQuick', 'c5/w/src')):
    put(MG + program + '.txt', '== run: exit 0\nrc=0 secs=48 %s link=0\n' % program)
    folder(MG + 'run-%s-Ab1c/caches' % program, ONE, program, answer=KNOWN)
    os.makedirs(at(MG + 'run-%s-Ab1c' % program, source))
os.remove(at('args'))
rc, out = step('models')
check(rc == 0 and out.count('CHECKED\t') == 3 and out.count('\tknown R-1 1\texit 0, last line: total 5 s\n') == 3 and 'src -o' in args() and '-run MicroGptQuick ' in args(), 'the three model programs are run in their own folders, and read', rc, out, args())
check('NOT MET' not in out, 'while a part has not ended, no word on what was not met', out)
put(MG + 'MicroGptQuick.txt', 'rc=1 secs=48 MicroGptQuick link=1 | wall: x\n')
os.remove(at('args'))
rc, out = step('models')
check(rc == 0 and 'NOT RUN\tMicroGptQuick' in out and '-run MicroGptQuick ' not in args() and 'CHECKED\tMicroGptQuick' in out, 'a program that mg-compiled.sh could not run is told, not red, and what it compiled is read', rc, out, args())
put(MG + 'run-MicroGptAplQuick-Ab1c/caches/run', '1')
rc, out = step('models')
check(rc == 1 and 'NOT CHECKED\tMicroGptAplQuick\tthe run that makes the classes failed: exit 1' in out, 'one that ran there and fails here is red', rc, out)
put(MG + 'run-MicroGptAplQuick-Ab1c/caches/run', '137')
check('NOT CHECKED\tMicroGptAplQuick\tthe system stopped it\n' in step('models')[1], 'and one that the system killed for memory, which it says')
shutil.rmtree(at(MG))
rc, out = step('models')
check(rc == 1 and out.count('NOT CHECKED\t') == 3, 'and so are programs that are not there', rc, out)

S7 = L + 'suite-compiled/'
def step7():
    folder(S7 + 'one/root/pristine', ONE)
    for lib, programs in (('one', ['A', 'B']), ('prelude', ['A'])):
        put(S7 + lib + '/subset.txt', ''.join('tests\t%s.fss\n' % x for x in programs))
        for x in programs:
            put(S7 + '%s/root/ladder-caches/analyzed_cache/%s-12.jar' % (lib, x), 'jar of ' + x)
            os.makedirs(at(S7 + '%s/root/ladder-caches/bytecode_cache' % lib), exist_ok=True)
            os.symlink('../analyzed_cache/%s-12.jar' % x, at(S7 + '%s/root/ladder-caches/bytecode_cache/%s.jar' % (lib, x)))
        os.symlink('../analyzed_cache/not-made.jar', at(S7 + '%s/root/ladder-caches/bytecode_cache/%s.jar' % (lib, ONE if lib == 'one' else PRELUDE)))
        put(S7 + '%s/root/ladder-caches/nativewrapper_cache/native/java/lang/Math.class' % lib, 'a wrapper')
    put(L + 'class-check/met-suites.txt', '') ; put(L + 'class-check/met-models.txt', 'R-1\n')
step7()
real = open(at(T + 'link-check/link-check.sh')).read()
put(T + 'link-check/link-check.sh', real.replace('cp "$1/nativewrapper_cache/answer" "$table"', 'cat "$1/nativewrapper_cache/answer" 2>/dev/null > "$table" ; true'))
rc, out = step('step7')
K7 = at(L + 'class-check/step7-one')
check(rc == 0 and out.count('CHECKED\t') == 2 and sorted(os.listdir(K7 + '/bytecode_cache')) == ['A.jar', 'B.jar', ONE + '.jar'] and open(K7 + '/bytecode_cache/B.jar').read() == 'jar of B'
      and open(K7 + '/bytecode_cache/%s.jar' % ONE).read() == ONE and os.path.exists(K7 + '/nativewrapper_cache/native/java/lang/Math.class') and not os.path.exists(at(S7 + 'one/root/ladder-caches')),
      'the programs of step 7 stand with their library, one folder for each library, and what else step 7 kept is gone', rc, out)
check(out.count('NOT MET\t') == 1 and 'NOT MET\tR-2\t' in out, 'the part that ends last tells a line of known.tsv that nothing met, and is not red for it', out)
put(L + 'class-check/step7-one/nativewrapper_cache/answer', GONE)
rc, out = step('step7')
check(rc == 1 and 'NEW\tNO METHOD: help of T$Helper\tstep7-one 1\t' in out, 'run again it reads what it kept, and a new finding is red', rc, out)
step7()
shutil.rmtree(at(S7 + 'prelude/root/ladder-caches'))
shutil.rmtree(at(L + 'class-check/step7-prelude'))
rc, out = step('step7')
check(rc == 1 and out.count('NOT CHECKED\t') == 1 and 'NOT CHECKED\tstep7-prelude\tstep 7 left no program' in out and '\nCHECKED\tstep7-one' in '\n' + out, 'red too: a library whose programs were not kept', rc, out)
put(S7 + 'prelude/subset.txt', '')
rc, out = step('step7')
check(rc == 0 and out.count('CHECKED\t') == 1, 'but not one for which step 7 had no program', rc, out)
folder(L + 'onelib-jars', ONE)
tracks()
step('suites')
check(not os.path.exists(at(L + 'class-check/met-step7.txt')) and not os.path.exists(at(L + 'class-check/met-models.txt')), 'the first part of a second gate forgets what the parts of the first one met')

# The tool itself, on a track with classes made by hand.
if os.path.isdir(BUILT + '/ProjectFortress/build/com'):
    os.replace(at('real'), at(T + 'link-check/link-check.sh'))
    shutil.copy(os.path.join(HERE, 'link-check/known.tsv'), at(T + 'link-check'))
    java, env = '/usr/lib/jvm/java-25-openjdk-amd64/bin/java', dict(os.environ, LC_ALL='C.UTF-8')
    env.pop('JAVA_TOOL_OPTIONS', None)
    asm = [j for j in glob.glob(BUILT + '/ProjectFortress/third_party/asm/asm-9*.jar') if 'sources' not in j][0]

    def by_hand(*case):
        shutil.rmtree(at(L), ignore_errors=True)
        shutil.rmtree(at(C), ignore_errors=True)
        for p, library in [(L + 'onelib-jars', ONE), (L + 'suite-compiled/prelude/root/pristine', PRELUDE), (C + 'fast-prelude', PRELUDE)] + [(C + t, ONE) for t in ('fast-onelibrary', 'fast-compiler', 'fast-othercompiler', 'fast-library')]:
            subprocess.run([java, '-cp', asm, HERE + '/link-check/HandMade.java', at(p)] + (list(case) if p.endswith('fast-library') else ['NONE', 'mended']), check=True, env=env, stderr=subprocess.DEVNULL)
            (shutil.copy if p.startswith(C) else os.rename)(at(p, 'bytecode_cache/T.jar'), at(p, 'bytecode_cache/%s.jar' % library))      # a track's is read after T.jar, whose classes count
        return step('suites', LINK_TREE=BUILT)

    rc, out = by_hand('NO METHOD', 'mended')
    check(rc == 0 and out.count('CHECKED\t') == 7 and 'NEW' not in out, 'classes made by hand, each in order: green', rc, out)
    rc, out = by_hand('NO METHOD')
    check(rc == 1 and out.count('NEW\t') == 1 and 'NEW\tNO METHOD: help of T$Helper\tfast-library 1\thelp(): void of T$Helper, in run of T\n' in out, 'the same with a call of a method that is not there: red, and it is named', rc, out)
else:
    check(False, 'the tool itself was not tried: %s is not built' % BUILT)

spec = importlib.util.spec_from_file_location('class_check', os.path.join(HERE, 'class-check.py'))
class_check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(class_check)
with open(TREE + '/build.xml', encoding='utf-8') as f:
    fast = re.search(r'<target name="testFast".*?</target>', f.read(), re.S).group(0)
check(sorted(re.findall(r'<fastTrack id="(\w+)"', fast)) == sorted([t[5:] for t in class_check.TRACKS] + ['misc']), 'its tracks are those of build.xml\'s testFast', re.findall(r'<fastTrack id="(\w+)"', fast))
status = {}
with open(TREE + '/explorations/fortress-gap-ledger.md', encoding='utf-8') as f:
    for l in f:
        m = re.match(r'\| (\d+) \| ', l)
        if m:
            status['R-' + m.group(1)] = re.split(r'(?<!\\) \| ', l)[2].strip()
with open(os.path.join(HERE, 'link-check/known.tsv'), encoding='utf-8') as f:
    rows = [l.split('\t')[0] for l in f if l.startswith('R-')]
closed = [r + ' ' + status.get(r, 'no such row') for r in rows if status.get(r, 'FIXED') in ('FIXED', 'RETIRED', 'DUPLICATE')]
check(rows and not closed, 'each line of known.tsv has an open row of the gap ledger', closed)
shutil.rmtree(root)
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
