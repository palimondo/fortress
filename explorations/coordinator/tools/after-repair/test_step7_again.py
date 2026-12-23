#!/usr/bin/env python3
"""Tests of step7-again.py with a stand-in for step 7's runner: python3 -B test_step7_again.py"""
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER = '''#!/bin/bash
# run.sh <list> - <work> <out>: a program passes under a library if its file holds "pass-<library>"; it needs the clean copy.
mkdir -p "$4"
{ printf '#program\\tlibrary\\tkind\\tverdict\\treason\\n'
  while IFS=$'\\t' read -r p l ; do
      [ -f "$3/$l/root/pristine/$l.jar" ] || continue
      if grep -q "pass-$l" "ProjectFortress/$p" ; then printf '%s\\t%s\\tlisted\\tPASS\\t\\n' "$p" "$l"
      else printf '%s\\t%s\\tlisted\\tFAIL\\trun exit 1\\n' "$p" "$l" ; fi
  done < "$1" ; } > "$4/verdicts.tsv"
exit 1
'''
bad = 0


def case(name, programs, code, list_after, say, libs=('one', 'prelude')):
    global bad
    with tempfile.TemporaryDirectory() as root:
        put = lambda p, t: (os.makedirs(os.path.dirname(os.path.join(root, p)), exist_ok=True), open(os.path.join(root, p), 'w').write(t))
        put('run.sh', RUNNER)
        os.chmod(os.path.join(root, 'run.sh'), 0o755)
        for p, t in {'Listed': 'pass-one', 'Broken': 'x', 'NewOne': 'pass-one pass-prelude', 'NewPre': 'pass-prelude', 'NewBad': 'x', 'Other': 'pass-one'}.items():
            put('ProjectFortress/tests/%s.fss' % p, t)
        for l in libs:
            put('gw/%s/root/pristine/%s.jar' % (l, l), '')
        put('go/list.tsv', '# head\ntests/Broken.fss\tone\ntests/Gone.fss\tone\ntests/Listed.fss\tone\ntests/Other.fss\tone\n')
        put('go/verdicts.tsv', '#program\tlibrary\tkind\tverdict\treason\ntests/Listed.fss\tone\tlisted\tFAIL\told\ntests/Other.fss\tone\tlisted\tPASS\t\n')
        r = subprocess.run([sys.executable, '-B', os.path.join(HERE, 'step7-again.py'), 'gw', 'go', 'w'] + programs, cwd=root, capture_output=True, text=True,
                           env=dict(os.environ, STEP7_RUN=os.path.join(root, 'run.sh')))
        after = [l for l in open(os.path.join(root, 'go/list.tsv')).read().split('\n') if l and not l.startswith('#')]
        verdicts = open(os.path.join(root, 'go/verdicts.tsv')).read()
        ok = r.returncode == code and [l.replace('tests/', '').replace('.fss\t', ' ') for l in after] == list_after and all(x in r.stdout for x in say) \
            and '\told' not in verdicts.replace('Listed.fss\tone\tlisted\tFAIL\told', '' if 'tests/Listed.fss' not in programs else '\told') and 'Other.fss\tone\tlisted\tPASS' in verdicts
        bad += not ok
        print(('ok   ' if ok else 'BAD  ') + name + ('' if ok else ': exit %d, list %s\n%s%s' % (r.returncode, after, r.stdout, r.stderr)))


BASE = ['Broken one', 'Gone one', 'Listed one', 'Other one']
case('a listed program passes: the list stands', ['tests/Listed.fss'], 0, BASE, ['PASS\tone\ttests/Listed.fss'])
case('a listed program fails: red, and it stays on the list', ['ProjectFortress/tests/Broken.fss'], 1, BASE, ['FAIL\tone\ttests/Broken.fss'])
case('new programs join under the library where they pass, the one library first', ['tests/NewOne.fss', 'tests/NewPre.fss'], 0, ['Broken one', 'Gone one', 'Listed one', 'NewOne one', 'NewPre prelude', 'Other one'], ['JOINS\tone', 'JOINS\tprelude'])
case('a new program that fails is counted, not red', ['tests/NewBad.fss'], 0, BASE, ['COUNTED\ttests/NewBad.fss'])
case('a deleted program leaves the list, with no run', ['tests/Gone.fss'], 0, ['Broken one', 'Listed one', 'Other one'], ['GONE\ttests/Gone.fss'])
case('no clean library left by the gate: no verdict, red', ['tests/Listed.fss'], 1, BASE, ['MISSING\ttests/Listed.fss'], libs=())
print('problems: %d' % bad)
sys.exit(1 if bad else 0)
