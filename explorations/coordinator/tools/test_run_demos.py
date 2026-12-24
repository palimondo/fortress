#!/usr/bin/env python3
"""Tests of the demo driver, run-demos.sh, with a stand-in for bin/fortress: python3 -B test_run_demos.py"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
DRIVER = os.path.join(HERE, '../../compile-ladder/rung-team-demos/run-demos.sh')
DEMOS = os.path.join(HERE, '../../../ProjectFortress/demos')
bad = 0


def check(ok, name, *more):
    global bad
    bad += not ok
    print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': ' + ' | '.join(map(str, more))))


root = tempfile.mkdtemp()
at = lambda *p: os.path.join(root, *p)
os.makedirs(at('bin'))
os.makedirs(at('ProjectFortress/demos'))
for f in os.listdir(DEMOS):
    if f.endswith('.fss'):
        open(at('ProjectFortress/demos', f), 'w').close()
# The stand-in: notes its start and its end with its lane, and says or does what a file of its demo's name asks for.
open(at('bin/fortress'), 'w').write('''#!/bin/bash
n=$(basename "$1" .fss) ; echo "start $n $(basename "$FORTRESS_CACHES")" >> %(r)s/log
sleep "${NAP:-0.05}"
echo "end $n x" >> %(r)s/log
[ "$n" != sudoku ] || { echo "a check FAILED" ; exit 0 ; }
[ "$n" != trips ] || exit 3
[ "$n" != lutx ] || exit 124
echo done
''' % {'r': root})
os.chmod(at('bin/fortress'), 0o755)


def run(out, *names, **env):
    if os.path.exists(at('log')):
        os.remove(at('log'))
    r = subprocess.run(['bash', DRIVER, out] + list(names), cwd=root, capture_output=True, text=True, env=dict(os.environ, **env))
    return r.stdout + r.stderr, [l.split() for l in open(at('log'))], [l.rstrip('\n').split('\t') for l in open(at(out, 'summary.tsv'))]


out, log, rows = run('all')
starts = [l[1] for l in log if l[0] == 'start']
check(len(starts) == 52 and len(set(starts)) == 52 and len(rows) == 52, 'the 52 demos, each once', len(starts), sorted(starts))
check(set(starts[:2]) == {'Generator2Demo', 'BiCGSTAB'}, 'the longest start first', starts[:4])
check(out.endswith('demos: 52 run, 49 reached their end\n'), 'the last line counts them', out)
v = {r[0]: r[1:4] for r in rows}
check(v['sudoku'] == ['STOP', 'rc=0', 'fail-in-output'] and v['trips'] == ['STOP', 'rc=3', 'clean'] and v['lutx'][0] == 'LIMIT' and v['mm'][0] == 'END', 'what stopped, what met its limit and what ended', v)
check(sorted(f for f in os.listdir(at('all')) if not f.endswith('.txt')) == ['summary.tsv'], 'no caches, queue or lock is left', os.listdir(at('all')))
out, log, rows = run('some', 'trips', 'mg')
check(sorted(l[1] for l in log if l[0] == 'start') == ['mg', 'trips'] and '2 run, 1 reached' in out, 'only the demos named', out, log)
# With the machine idle but for the stand-ins more than two run at once; never two in one lane.
out, log, rows = run('lanes', *['d%d' % i for i in range(14)], NAP='8')
now, most, lanes, of, clash = 0, 0, set(), {}, []
for what, n, lane in log:
    if what == 'start':
        now += 1
        of[n] = lane
        clash += [n] if lane in lanes else []
        lanes.add(lane)
    else:
        now -= 1
        lanes.discard(of[n])
    most = max(most, now)
idle = os.path.exists('/proc/loadavg') and float(open('/proc/loadavg').read().split()[0]) < os.cpu_count() - 1.5
check(not clash and (2 <= most <= 4) and (most > 2 or not idle), 'two at once, and up to four where processors stand idle: %d here' % most, clash, log)
shutil.rmtree(root)
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
