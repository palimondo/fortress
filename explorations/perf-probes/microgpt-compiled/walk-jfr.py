#!/usr/bin/env python3
"""walk-jfr.py <recording.jfr>: the share of a walk run's interpretation that runs under a `do ... also do`.

Walk's Java frames name no Fortress function, so the matrix product cannot be picked out by name.  This
counts, among the execution samples of all threads whose stack holds walk's Evaluator (the program being
interpreted, not the library's analysis before it), those whose stack also holds Evaluator.forDo of a
do-block with several arms run as tasks (TupleTask), and those under Evaluator.forDo at all.  In
microGPT's quick check, the arms of a `do ... also do` come from the library's matrix product (Matrix.mul,
its mm and mma) and from the parallel ranges' split above the grain (RangeInternals' loop and generate),
so the share is an upper bound of the product's share."""
import collections, os, subprocess, sys

JFR = os.path.join(os.environ.get('JAVA_HOME', '/usr/lib/jvm/java-25-openjdk-amd64'), 'bin', 'jfr')
p = subprocess.Popen([JFR, 'print', '--stack-depth', '400', '--events', 'jdk.ExecutionSample', sys.argv[1]],
                     stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, errors='replace',
                     env={k: v for k, v in os.environ.items() if k != 'JAVA_TOOL_OPTIONS'})
n = ev = fordo = task = trunc = 0; frames = None
for line in p.stdout:
    s = line.strip()
    if s == 'stackTrace = [':
        frames = []
    elif frames is not None and s == ']':
        n += 1
        if any('interpreter.evaluator.Evaluator.' in f for f in frames):
            ev += 1
            if any('Evaluator.forDo(' in f for f in frames): fordo += 1
            if any('TupleTask' in f for f in frames): task += 1
        frames = None
    elif frames is not None:
        if s == '...': trunc += 1
        else: frames.append(s)
print(f'{n} execution samples; {ev} under walk\'s Evaluator; of those, {fordo} ({100 * fordo / max(ev, 1):.1f}%) under '
      f'Evaluator.forDo, {task} ({100 * task / max(ev, 1):.1f}%) under a TupleTask; {trunc} stacks cut at 400 frames')
