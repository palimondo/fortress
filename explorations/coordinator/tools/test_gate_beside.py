#!/usr/bin/env python3
"""Tests of gate-beside.sh with stand-ins for its six jobs: python3 -B test_gate_beside.py"""
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
root, bad = tempfile.mkdtemp(), 0
at = lambda *p: os.path.join(root, *p)


def put(p, t):
    os.makedirs(os.path.dirname(at(p)), exist_ok=True)
    open(at(p), 'w').write(t)
    os.chmod(at(p), 0o755)


def check(ok, name, *more):
    global bad
    bad += not ok
    print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': ' + ' | '.join(map(str, more))))


def run(*more):
    r = subprocess.run(['bash', at('explorations/coordinator/tools/gate-beside.sh'), 'tmp/g', 'tmp/g/out', '7'] + list(more), cwd=root, capture_output=True, text=True, env=dict(os.environ, GATE='gate'))
    ran = open(at('ran')).read().split() if os.path.exists(at('ran')) else []
    if ran:
        os.remove(at('ran'))
    return r.returncode, r.stdout + r.stderr, ran


T = 'explorations/coordinator/tools/'
os.makedirs(at(T))
shutil.copy(os.path.join(HERE, 'gate-beside.sh'), at(T))
for f, name in (('distance/run.sh', 'distance'), ('library-build.sh', 'nothing'), ('checker-count/run.sh', 'count'), ('mg-compiled.sh', 'mg')):
    put(T + f, '#!/bin/bash\necho %s >> ran\necho "$0 $*" >> args\n[ ! -e fail-%s ] || exit $(cat fail-%s)\n' % (name, name, name))
put(T + 'class-check.py', "import sys\nopen('ran', 'a').write('classes\\n')\nopen('args', 'a').write(' '.join(sys.argv) + '\\n')\n")
put('explorations/compile-ladder/rung-team-demos/run-demos.sh', '''#!/bin/bash
echo demos$# >> ran ; mkdir -p "$1"
if [ $# -eq 1 ] ; then printf 'a\\tEND\\nGenerator2Demo\\tLIMIT\\nb\\tEND\\nc\\tLIMIT\\n' > "$1/summary.tsv" ; echo "demos: 4 run, 2 reached their end"
else shift ; echo "demos: $# run, $# reached their end: $*" ; fi
''')
put('tmp/g/started-gate', '')
time.sleep(1.1)
rc, out, ran = run()
logs = lambda n: open(at('tmp/g', n + '.txt')).read()
check(ran == ['distance', 'nothing', 'count', 'mg', 'classes'] and all(logs(n).endswith('EXIT=0\n') for n in ('distance', 'from-nothing', 'count-run', 'microgpt-compiled', 'class-check-models')), 'the five jobs, one after another, each with its log', out, ran)
check(open(at('args')).read().endswith('class-check.py tmp/g models\n'), 'the classes of the model programs are read last, once these are compiled', open(at('args')).read())
check(out.count('beside\t') == 5 and 'load' in out, 'and each with its seconds and the load', out)
rc, out, ran = run('demos')
check(ran == ['demos1', 'demos3'] and out.count('stands\t') == 5, 'started again after a stop: what has ended stands, and the rest goes on', out, ran)
check('run again: Generator2Demo c' in logs('demos') and '2 run, 2 reached their end' in logs('demos'), 'the demos that met their limit run once more', logs('demos'))
put('fail-count', '137')
os.remove(at('tmp/g/count-run.txt'))
run()
os.remove(at('fail-count'))
check('EXIT=137' in logs('count-run'), 'a job that the system stopped says so', logs('count-run'))
rc, out, ran = run()
check(ran == ['count'], 'and runs again at the next start', out, ran)
put('fail-nothing', '1')
os.remove(at('tmp/g/from-nothing.txt'))
rc, out, ran = run()
check(ran == ['nothing'] and logs('from-nothing').endswith('EXIT=1\n'), 'a difference stops nothing and stays in the log', out, ran)
time.sleep(1.1)
put('tmp/g/started-gate', '')
rc, out, ran = run()
check(len(ran) == 5, 'a second gate runs all of them again', out, ran)
time.sleep(1.1)
put('tmp/g/started-gate', '')
before = logs('distance'), open(at('tmp/g/distance.beside')).read()
rc, out, ran = run('only', 'count-run', 'demos')
check(ran == ['count', 'demos1', 'demos3'] and (logs('distance'), open(at('tmp/g/distance.beside')).read()) == before, 'a gate after a repair runs the jobs that it names, and the others stay', out, ran)
check(open(at('tmp/g/count-run.beside')).read() in out and before[1].startswith('beside\tdistance\texit 0'), 'and the line of each job is kept beside its log', before[1])
rc, out, ran = run('only', 'count')
check(rc == 2 and not ran and 'no such job: count' in out, 'a job that there is not is refused', rc, out, ran)
rc, out, ran = run('only', 'microgpt-compiled')
check(ran == ['mg', 'classes'], 'the classes of the model programs are read whenever these run', out, ran)
time.sleep(1.1)
put('tmp/g/started-gate', '')
put('explorations/coordinator/tools/mg-compiled.sh', '#!/bin/bash\necho mg >> ran\nsleep 3\n')
os.remove(at('tmp/g/microgpt-compiled.txt'))
first = subprocess.Popen(['bash', at(T + 'gate-beside.sh'), 'tmp/g', 'tmp/g/out', '7'], cwd=root, stdout=subprocess.DEVNULL, env=dict(os.environ, GATE='gate'))
time.sleep(1.5)
share = lambda: open('/proc/%s/autogroup' % open(at('tmp/g/beside.pid')).read().strip()).read().split()[-1] if os.path.exists('/proc/self/autogroup') else None
was = share()
full = subprocess.run(['bash', at(T + 'gate-beside.sh'), 'full', 'tmp/g'], cwd=root, capture_output=True, text=True).stdout
check(was is None or (was, share()) == ('19', '0'), 'it runs at the lowest share, and "full" gives it the usual one', was, share(), full)
r = subprocess.run(['bash', at(T + 'gate-beside.sh'), 'tmp/g', 'tmp/g/out', '7'], cwd=root, capture_output=True, text=True, env=dict(os.environ, GATE='gate'))
first.wait()
check(r.returncode == 1 and 'it runs already' in r.stdout, 'it does not start beside itself', r.stdout, r.returncode)
full = subprocess.run(['bash', at(T + 'gate-beside.sh'), 'full', 'tmp/g'], cwd=root, capture_output=True, text=True)
check(full.returncode == 0 and 'nothing of it runs' in full.stdout, '"full" after its end does nothing', full.stdout)
shutil.rmtree(root)
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
