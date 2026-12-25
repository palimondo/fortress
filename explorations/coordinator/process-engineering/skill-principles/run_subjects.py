#!/usr/bin/env python3
"""run_subjects.py: lets fresh sessions answer a case. Each gets the page that cases.py makes, and nothing else: no tool, no
settings, no skill, an empty folder (sessions.py says how).

  run_subjects.py RUN CASE --model NAME [--effort xhigh] [--times 2] [--versions none,today,new]
                  --today SKILL.md delegating.md --new SKILL.md delegating.md

The answers go to RUN/answers/CASE/VERSION.N.md, the sessions to RUN/subjects/CASE/. What is there already stays, so after a
stop the same command goes on. It ends with a line for each answer, and with exit 1 if one is missing.
"""
import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(HERE + '/../workbench/reading'))
sys.dont_write_bytecode = True
from sessions import Job, Sessions  # noqa: E402


def page(case, paths):
    command = [sys.executable, HERE + '/cases.py', 'text', case]
    if paths:
        command += ['--skill', paths[0], '--part', paths[1]]
    done = subprocess.run(command, capture_output=True, text=True)
    if done.returncode:
        sys.exit('%s: %s' % (case, done.stderr[-800:]))
    return done.stdout


def whole(text):
    """An answer counts if it has some length; a call to a tool cannot be in it, since the session has none."""
    return text, ([] if len(text.strip()) > 80 else ['The answer is empty or too short. Write what you would do next, as asked.'])


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('run'), p.add_argument('case'), p.add_argument('--model', required=True)
    p.add_argument('--effort', default='xhigh'), p.add_argument('--times', type=int, default=2)
    p.add_argument('--versions', default='none,today,new')
    p.add_argument('--today', nargs=2), p.add_argument('--new', nargs=2)
    a = p.parse_args()
    out = '%s/answers/%s' % (a.run, a.case)
    os.makedirs(out, exist_ok=True)
    wanted = [(v, n) for v in a.versions.split(',') for n in range(1, a.times + 1)]
    pages = {v: page(a.case, dict(none=None, today=a.today, new=a.new)[v]) for v in a.versions.split(',')}
    s = Sessions('%s/subjects/%s' % (a.run, a.case), lanes=6)
    answers = s.ask([Job('subject:%s.%d' % (v, n), (a.model, a.effort), pages[v], whole) for v, n in wanted])
    lost = 0
    for (v, n), text in zip(wanted, answers):
        if text is None:
            lost += 1
        else:
            with open('%s/%s.%d.md' % (out, v, n), 'w', encoding='utf-8') as f:
                f.write(text)
        print('%s.%d  %s' % (v, n, 'missing' if text is None else '%d characters' % len(text)))
    return 1 if lost else 0


if __name__ == '__main__':
    sys.exit(main())
